"""Сериализация и загрузка состояния партии.

Выделено из ``game.campaign.state`` в миксин ``GameStateSerialization``:
``to_dict``/``from_dict`` со строгой проверкой всех разделов сохранения.
"""

from __future__ import annotations

from typing import TYPE_CHECKING

import game.army.military as military_cfg
import game.politics.actions as politics_cfg
import game.politics.institutions as institutions_cfg
import game.politics.laws as laws_cfg
import game.politics.projects as projects_cfg
import game.society.demography as demography_cfg
from game.army.units import UNITS
from game.campaign.spells import SPELLS
from game.campaign.state.models import (
    _LEGACY_STRATEGY_MAX,
    STRATEGY_KEYS,
    ActiveEffect,
    ForeignNation,
    Metrics,
    PoliticalAct,
    Province,
    _json_int,
    _json_number,
    _json_str,
    default_foreign_nations,
    make_provinces,
)
from game.core.validation import mapping, number
from game.politics.factions.coup import (
    serialize_coup_state,
    validate_coup_state,
)
from game.politics.factions.state import (
    active_debuff_for,
    discontent_for_support,
)
from game.world import rules
from game.world.nations import FOREIGN_NATION_KEYS, NATIONS

if TYPE_CHECKING:
    from game.campaign.state import GameState


def _validate_political_act(
    item: object,
    where: str,
    *,
    mode: str,
    section: str,
    turn: int,
) -> PoliticalAct:
    """Строго проверяет одну запись акта по разделу и каталогу политики."""

    if not isinstance(item, dict):
        raise ValueError(f"{where}: ожидался JSON-объект")
    try:
        act = PoliticalAct.from_dict(item)
    except ValueError as exc:
        raise ValueError(f"{where}: {exc}") from exc
    if act.mode != mode:
        raise ValueError(
            f"{where}: режим «{act.mode}» недопустим для раздела {section}"
        )
    definition = politics_cfg.CATALOG.action(act.action)
    if definition is None:
        raise ValueError(f"{where}: неизвестное действие «{act.action}»")
    if mode == "decree" and not definition.decree_allowed:
        raise ValueError(
            f"{where}: действие «{act.action}» нельзя принять указом"
        )
    if mode == "law" and "law" not in definition.modes:
        raise ValueError(
            f"{where}: действие «{act.action}» нельзя принять законом"
        )
    if act.enacted_turn > turn:
        raise ValueError(
            f"{where}: дата вступления {act.enacted_turn} позже текущего хода {turn}"
        )
    if section == "enacted_laws":
        if act.review_turn:
            raise ValueError(
                f"{where}: у закона не может быть даты судебной проверки"
            )
        return act
    if section in ("review_decrees", "overturned_decrees") and (
        definition.unconstitutional_risk <= 0
    ):
        raise ValueError(
            f"{where}: действие «{act.action}» не подлежит судебной проверке"
        )
    if definition.unconstitutional_risk <= 0:
        if act.review_turn:
            raise ValueError(
                f"{where}: у действия «{act.action}» нет судебного риска и проверки"
            )
        return act
    if act.review_turn <= act.enacted_turn:
        raise ValueError(
            f"{where}: дата проверки должна быть позже даты вступления"
        )
    if act.review_turn - act.enacted_turn != definition.review_turns:
        raise ValueError(
            f"{where}: срок проверки должен равняться "
            f"{definition.review_turns} ходам"
        )
    if section == "overturned_decrees" and act.review_turn > turn:
        raise ValueError(
            f"{where}: дата проверки {act.review_turn} позже текущего хода {turn}"
        )
    return act


def _parse_political_acts(
    data: dict[str, object], turn: int
) -> tuple[
    list[PoliticalAct],
    list[PoliticalAct],
    list[PoliticalAct],
    list[PoliticalAct],
]:
    """Разбирает четыре списка политических актов и не допускает дублей."""

    sections = (
        ("active_decrees", "decree"),
        ("enacted_laws", "law"),
        ("review_decrees", "decree"),
        ("overturned_decrees", "decree"),
    )
    result: dict[str, list[PoliticalAct]] = {}
    seen: dict[str, str] = {}
    for name, mode in sections:
        raw = data.get(name, [])
        if not isinstance(raw, list):
            raise ValueError(f"состояние: поле «{name}» должно быть списком")
        acts: list[PoliticalAct] = []
        for index, item in enumerate(raw):
            where = f"состояние: {name}[{index}]"
            act = _validate_political_act(
                item,
                where,
                mode=mode,
                section=name,
                turn=turn,
            )
            previous = seen.get(act.action)
            if previous is not None:
                raise ValueError(
                    f"{where}: действие «{act.action}» уже указано в разделе "
                    f"«{previous}»"
                )
            seen[act.action] = name
            acts.append(act)
        result[name] = acts
    return (
        result["active_decrees"],
        result["enacted_laws"],
        result["review_decrees"],
        result["overturned_decrees"],
    )


def _parse_support_scale(
    raw: object,
    where: str,
    order: tuple[str, ...],
    minimum: float,
    maximum: float,
) -> dict[str, float]:
    """Строго разбирает одну шкалу поддержки из сохранения."""

    data = mapping(raw, where)
    if set(data) != set(order):
        missing = sorted(set(order) - set(data))
        extra = sorted(set(data) - set(order))
        raise ValueError(
            f"{where}: ключи должны совпадать с {', '.join(order)} "
            f"(нет: {', '.join(missing) or '—'}; "
            f"лишние: {', '.join(extra) or '—'})"
        )
    return {
        key: number(
            data[key],
            f"{where}.{key}",
            minimum=minimum,
            maximum=maximum,
        )
        for key in order
    }


def _parse_faction_state(
    raw: object, support_people: dict[str, float]
) -> None:
    """Строго проверяет раздел недовольства и дебаффов фракций в сохранении.

    Расчётные значения сверяются с поддержкой из того же сохранения:
    устаревшие или подменённые дебаффы отклоняются.
    """

    where = "состояние: factions"
    data = mapping(raw, where)
    if set(data) != {"discontent", "debuffs"}:
        raise ValueError(
            f"{where}: должны быть только поля discontent и debuffs"
        )
    rules = politics_cfg.CATALOG.factions
    raw_discontent = mapping(data["discontent"], f"{where}.discontent")
    if set(raw_discontent) != set(rules.order):
        missing = sorted(set(rules.order) - set(raw_discontent))
        extra = sorted(set(raw_discontent) - set(rules.order))
        raise ValueError(
            f"{where}.discontent: ключи должны совпадать с order "
            f"(нет: {', '.join(missing) or '—'}; "
            f"лишние: {', '.join(extra) or '—'})"
        )
    for key in rules.order:
        value = number(
            raw_discontent[key],
            f"{where}.discontent.{key}",
            minimum=rules.discontent_min,
            maximum=rules.discontent_max,
        )
        faction = rules.factions[key]
        expected = discontent_for_support(
            rules, faction, support_people[faction.support_key]
        )
        if abs(value - expected) > 1e-6:
            raise ValueError(
                f"{where}.discontent.{key}: значение не соответствует "
                "шкале поддержки"
            )
    raw_debuffs = data["debuffs"]
    if not isinstance(raw_debuffs, list) or not all(
        isinstance(item, str) for item in raw_debuffs
    ):
        raise ValueError(f"{where}.debuffs: должно быть списком строк")
    if len(raw_debuffs) != len(set(raw_debuffs)):
        raise ValueError(f"{where}.debuffs: ключи дебаффов повторяются")
    expected_debuffs: list[str] = []
    for key in rules.order:
        faction = rules.factions[key]
        support = support_people[faction.support_key]
        value = discontent_for_support(rules, faction, support)
        debuff = active_debuff_for(faction, value)
        if debuff is not None:
            expected_debuffs.append(debuff.key)
    if raw_debuffs != expected_debuffs:
        raise ValueError(
            f"{where}.debuffs: состав не соответствует недовольству фракций"
        )


def _parse_support_state(raw: object) -> tuple[dict[str, float], dict[str, float]]:
    """Строго разбирает раздел шкал поддержки из сохранения."""

    where = "состояние: support"
    data = mapping(raw, where)
    if set(data) != {"people", "institutions"}:
        raise ValueError(
            f"{where}: должны быть только поля people и institutions"
        )
    rules = politics_cfg.CATALOG.support
    people = _parse_support_scale(
        data["people"],
        f"{where}.people",
        rules.people_order,
        rules.min,
        rules.max,
    )
    institutions = _parse_support_scale(
        data["institutions"],
        f"{where}.institutions",
        rules.institution_order,
        rules.min,
        rules.max,
    )
    return people, institutions


class GameStateSerialization:
    """Миксин сохранения и восстановления партии."""

    def to_dict(self) -> dict[str, object]:
        """Полное состояние партии для JSON-сохранения."""

        self.ensure_faction_state()
        return {
            "nation_name": self.nation_name,
            "turn": self.turn,
            "tax_rate": self.tax_rate,
            "stability": round(float(self.stability), 6),
            "metrics": self.metrics.to_dict(),
            "army": {
                key: int(self.army.get(key, 0)) for key in UNITS
            },
            "provinces": [province.to_dict() for province in self.provinces],
            "log": list(self.log),
            "reports": list(self.reports),
            "used_spells": sorted(self.used_spells),
            "active_effects": [
                effect.to_dict() for effect in self.active_effects
            ],
            "spell_target": self.spell_target,
            "nations": {
                key: nation.to_dict()
                for key, nation in self.nations.items()
                if key in FOREIGN_NATION_KEYS
            },
            "strategy": {key: int(self.strategy.get(key, 0)) for key in STRATEGY_KEYS},
            "strategy_target": self.strategy_target,
            "observed_provinces": sorted(self.observed_provinces),
            "institution_funding": {
                key: int(self.institution_funding.get(key, default))
                for key, default in institutions_cfg.default_funding_levels().items()
            },
            "projects": {
                province_key: {
                    building_key: {
                        "turns_left": int(record.get("turns_left", 0)),
                        "target": str(record.get("target", "")),
                    }
                    for building_key, record in sorted(entries.items())
                }
                for province_key, entries in sorted(self.projects.items())
            },
            "project_target": self.project_target,
            "active_laws": [law.to_dict() for law in self.active_laws],
            "law_bills": [bill.to_dict() for bill in self.law_bills],
            "active_decrees": [act.to_dict() for act in self.active_decrees],
            "enacted_laws": [act.to_dict() for act in self.enacted_laws],
            "review_decrees": [act.to_dict() for act in self.review_decrees],
            "overturned_decrees": [
                act.to_dict() for act in self.overturned_decrees
            ],
            "support": {
                "people": {
                    key: round(float(self.support_people.get(key, item.initial)), 6)
                    for key, item in politics_cfg.CATALOG.support.people.items()
                },
                "institutions": {
                    key: round(
                        float(self.support_institutions.get(key, item.initial)), 6
                    )
                    for key, item in politics_cfg.CATALOG.support.institutions.items()
                },
            },
            "factions": {
                "discontent": {
                    key: round(float(self.faction_discontent[key]), 6)
                    for key in politics_cfg.CATALOG.factions.order
                },
                "debuffs": list(self.active_faction_debuffs),
            },
            "coup": serialize_coup_state(
                self.coup_attempted_factions,
                self.last_coup_attempt,
                self.coup_rule_effects,
            ),
            "military": military_cfg.state_to_dict(self),
            "demography": self.demography.to_dict(),
        }

    @classmethod
    def from_dict(cls, data: dict[str, object]) -> GameState:
        """Восстанавливает партию из JSON-словаря.

        Некорректные данные приводят к ``ValueError`` — вызывающий код
        (модуль сохранений) превращает её в понятную ошибку загрузки.
        """

        if not isinstance(data, dict):
            raise ValueError("состояние: ожидался JSON-объект")

        turn = _json_int(data, "turn", minimum=1, where="состояние")
        raw_metrics = data.get("metrics")
        if not isinstance(raw_metrics, dict):
            raise ValueError("состояние: поле «metrics» должно быть объектом")
        metrics = Metrics.from_dict(raw_metrics)

        stability = _json_number(
            data, "stability", default=60.0, where="состояние"
        )
        if not 0.0 <= stability <= 100.0:
            raise ValueError(
                "состояние: стабильность должна быть числом от 0 до 100"
            )

        raw_army = data.get("army", {})
        if not isinstance(raw_army, dict):
            raise ValueError("состояние: поле «army» должно быть словарём")
        army: dict[str, int] = {}
        for key in UNITS:
            value = raw_army.get(key, 0)
            if isinstance(value, bool) or not isinstance(value, int) or value < 0:
                raise ValueError(
                    f"состояние: численность «{key}» должна быть целым числом ≥ 0"
                )
            army[key] = value

        raw_provinces = data.get("provinces")
        if not isinstance(raw_provinces, list) or not raw_provinces:
            raise ValueError("состояние: список провинций пуст или отсутствует")
        provinces = [
            Province.from_dict(item)
            for item in raw_provinces
            if isinstance(item, dict)
        ]
        if len(provinces) != len(raw_provinces):
            raise ValueError("состояние: провинции должны быть JSON-объектами")

        raw_nations = data.get("nations")
        legacy_world = raw_nations is None
        nations = default_foreign_nations()
        if raw_nations is not None:
            if not isinstance(raw_nations, dict):
                raise ValueError("состояние: поле «nations» должно быть объектом")
            for key, item in raw_nations.items():
                if key not in FOREIGN_NATION_KEYS:
                    raise ValueError(f"состояние: неизвестная держава «{key}»")
                nations[key] = ForeignNation.from_dict(key, item)
        if legacy_world:
            # Старые сохранения не знали о новых державах и провинциях.
            existing = {province.key for province in provinces}
            provinces.extend(
                province
                for province in make_provinces()
                if province.key not in existing
            )

        raw_log = data.get("log", [])
        if not isinstance(raw_log, list) or not all(
            isinstance(item, str) for item in raw_log
        ):
            raise ValueError("состояние: поле «log» должно быть списком строк")
        log = [str(item) for item in raw_log][-200:]

        raw_reports = data.get("reports", [])
        if not isinstance(raw_reports, list) or not all(
            isinstance(item, str) for item in raw_reports
        ):
            raise ValueError("состояние: поле «reports» должно быть списком строк")
        reports = [str(item) for item in raw_reports][-40:]

        raw_spells = data.get("used_spells", [])
        if not isinstance(raw_spells, list) or not all(
            isinstance(item, str) for item in raw_spells
        ):
            raise ValueError("состояние: поле «used_spells» должно быть списком строк")
        used_spells = {item for item in raw_spells if item in SPELLS}

        raw_effects = data.get("active_effects", [])
        if not isinstance(raw_effects, list):
            raise ValueError(
                "состояние: поле «active_effects» должно быть списком"
            )
        active_effects: list[ActiveEffect] = []
        for item in raw_effects:
            if not isinstance(item, dict):
                raise ValueError(
                    "состояние: активный эффект должен быть JSON-объектом"
                )
            effect = ActiveEffect.from_dict(item)
            if effect.spell in SPELLS:
                active_effects.append(effect)
        spell_target = data.get("spell_target", FOREIGN_NATION_KEYS[0])
        if (
            not isinstance(spell_target, str)
            or spell_target not in FOREIGN_NATION_KEYS
        ):
            raise ValueError("состояние: неверная цель заклинаний")

        raw_strategy = data.get("strategy", {})
        if not isinstance(raw_strategy, dict):
            raise ValueError("состояние: поле «strategy» должно быть объектом")
        strategy: dict[str, int] = {}
        for key in STRATEGY_KEYS:
            value = raw_strategy.get(key, 0)
            if (
                isinstance(value, bool)
                or not isinstance(value, int)
                or not 0 <= value <= _LEGACY_STRATEGY_MAX
            ):
                raise ValueError(
                    f"состояние: приказ «{key}» должен быть целым числом "
                    f"от 0 до {_LEGACY_STRATEGY_MAX}"
                )
            # Старые сейвы хранили 0–3 пункта; теперь приказ либо включён, либо нет.
            strategy[key] = 1 if value > 0 else 0
        strategy_target = data.get("strategy_target", FOREIGN_NATION_KEYS[0])
        if (
            not isinstance(strategy_target, str)
            or strategy_target not in FOREIGN_NATION_KEYS
        ):
            raise ValueError("состояние: неверная цель дипломатии")

        raw_observed = data.get("observed_provinces", [])
        if not isinstance(raw_observed, list) or not all(
            isinstance(item, str) for item in raw_observed
        ):
            raise ValueError(
                "состояние: поле «observed_provinces» должно быть списком строк"
            )
        observed = set(raw_observed)

        raw_funding = data.get("institution_funding", {})
        if not isinstance(raw_funding, dict):
            raise ValueError(
                "состояние: поле «institution_funding» должно быть объектом"
            )
        funding_defaults = institutions_cfg.default_funding_levels()
        funding_rules = institutions_cfg.CATALOG.funding
        institution_funding: dict[str, int] = {}
        for key, default in funding_defaults.items():
            value = raw_funding.get(key, default)
            if (
                isinstance(value, bool)
                or not isinstance(value, int)
                or not funding_rules.min_level
                <= value
                <= funding_rules.max_level
            ):
                raise ValueError(
                    f"состояние: финансирование «{key}» должно быть целым "
                    f"числом от {funding_rules.min_level} "
                    f"до {funding_rules.max_level}"
                )
            institution_funding[key] = value

        raw_projects = data.get("projects", {})
        projects = projects_cfg.validate_projects(
            raw_projects, {province.key for province in provinces}
        )
        project_target = data.get("project_target", FOREIGN_NATION_KEYS[0])
        if (
            not isinstance(project_target, str)
            or project_target not in FOREIGN_NATION_KEYS
        ):
            raise ValueError("состояние: неверная цель проектов")

        (
            active_decrees,
            enacted_laws,
            review_decrees,
            overturned_decrees,
        ) = _parse_political_acts(data, turn)
        if "active_laws" in data:
            raw_laws = laws_cfg.parse_active_laws(data["active_laws"], turn)
            active_laws = laws_cfg.normalize_active_laws(raw_laws)
            legacy_active = {law.law for law in raw_laws} - {
                law.law for law in active_laws
            }
        else:
            active_laws = laws_cfg.initial_laws_state(turn)[0]
            legacy_active = set()
        if "law_bills" in data:
            law_bills = laws_cfg.parse_law_bills(
                data["law_bills"],
                active_laws,
                turn,
                legacy_active=legacy_active,
            )
        else:
            law_bills = []
        if "support" in data:
            support_people, support_institutions = _parse_support_state(
                data["support"]
            )
        else:
            # Старые сохранения не знали о шкалах поддержки.
            support_people = politics_cfg.initial_support_people()
            support_institutions = politics_cfg.initial_support_institutions()
        if "factions" in data:
            _parse_faction_state(data["factions"], support_people)
        # Отсутствие раздела factions в старом сохранении допустимо:
        # GameState.__post_init__ пересчитает недовольство и дебаффы сам.
        if "coup" in data:
            coup_attempted, coup_last, coup_rules = validate_coup_state(
                data["coup"],
                politics_cfg.CATALOG.coup,
                politics_cfg.CATALOG.factions,
                turn,
            )
        else:
            coup_attempted, coup_last, coup_rules = [], None, {}

        raw_military = data.get("military")
        if raw_military is None:
            military_payload = {
                "seeded": False,
                "unit_instances": [],
                "formations": [],
                "officer_pool": {"officer": 0, "general": 0},
                "academies": {},
                "battles": [],
            }
        else:
            military_payload = military_cfg.validate_state_data(
                raw_military, {province.key for province in provinces}
            )

        raw_demography = data.get("demography")
        if raw_demography is None:
            demography = demography_cfg.initial_state_from_total(
                metrics.total_manpower
            )
        else:
            demography = demography_cfg.validate_state_data(
                raw_demography, total=metrics.total_manpower
            )

        state = cls(
            nation_name=_json_str(
                data,
                "nation_name",
                default=NATIONS["player"].name,
                where="состояние",
            ),
            turn=turn,
            tax_rate=_json_number(
                data,
                "tax_rate",
                default=rules.STARTING_TAX_RATE,
                where="состояние",
            ),
            stability=stability,
            metrics=metrics,
            army=army,
            provinces=provinces,
            log=log,
            reports=reports,
            used_spells=used_spells,
            active_effects=active_effects,
            spell_target=spell_target,
            nations=nations,
            strategy=strategy,
            strategy_target=strategy_target,
            observed_provinces=observed,
            institution_funding=institution_funding,
            projects=projects,
            project_target=project_target,
            active_laws=active_laws,
            law_bills=law_bills,
            active_decrees=active_decrees,
            enacted_laws=enacted_laws,
            review_decrees=review_decrees,
            overturned_decrees=overturned_decrees,
            support_people=support_people,
            support_institutions=support_institutions,
            coup_attempted_factions=coup_attempted,
            last_coup_attempt=coup_last,
            coup_rule_effects=coup_rules,
            military_seeded=military_payload["seeded"],
            unit_instances=military_payload["unit_instances"],
            formations=military_payload["formations"],
            officer_pool=military_payload["officer_pool"],
            academies=military_payload["academies"],
            battles=military_payload["battles"],
            demography=demography,
        )
        state.set_tax_rate(state.tax_rate)
        return state
