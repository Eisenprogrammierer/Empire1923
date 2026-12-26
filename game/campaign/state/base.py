"""Базовая часть состояния партии: поля, видимость, экономика и армия.

Выделено из ``game.campaign.state`` в миксин ``GameStateBase``. Модели
(провинции, метрики, державы, эффекты) живут в ``models.py``; магия, ход и
сериализация — в соседних миксинах.
"""

from __future__ import annotations

import math
from dataclasses import dataclass, field
from typing import Any

import game.army.military as military_cfg
import game.politics.actions as politics_cfg
import game.politics.institutions as institutions_cfg
import game.politics.laws as laws_cfg
import game.politics.projects as projects_cfg
import game.society.demography as demography_cfg
from game.army.units import UNITS
from game.campaign.spells import SPELLS
from game.campaign.state.models import (
    MANPOWER_LABELS,
    STRATEGY_EFFECTS,
    STRATEGY_KEYS,
    ActiveEffect,
    ForeignNation,
    Metrics,
    PoliticalAct,
    Province,
    date_label_for_turn,
    default_foreign_nations,
    make_provinces,
)
from game.core.content import render
from game.politics.factions.coup import CoupAttempt
from game.world import rules
from game.world.nations import FOREIGN_NATION_KEYS, NATIONS


@dataclass
class GameStateBase:
    """Полное изменяемое состояние партии и основные игровые операции."""

    nation_name: str = NATIONS["player"].name
    turn: int = 1
    tax_rate: float = rules.STARTING_TAX_RATE
    stability: float = 60.0
    metrics: Metrics = field(default_factory=Metrics)
    army: dict[str, int] = field(
        default_factory=lambda: {
            key: rules.STARTING_ARMY.get(key, 0) for key in UNITS
        }
    )
    provinces: list[Province] = field(default_factory=make_provinces)
    log: list[str] = field(default_factory=list)
    reports: list[str] = field(default_factory=list)
    used_spells: set[str] = field(default_factory=set)
    active_effects: list[ActiveEffect] = field(default_factory=list)
    spell_target: str = FOREIGN_NATION_KEYS[0]
    nations: dict[str, ForeignNation] = field(default_factory=default_foreign_nations)
    strategy: dict[str, int] = field(default_factory=lambda: {key: 0 for key in STRATEGY_KEYS})
    strategy_target: str = FOREIGN_NATION_KEYS[0]
    observed_provinces: set[str] = field(default_factory=set)
    institution_funding: dict[str, int] = field(
        default_factory=institutions_cfg.default_funding_levels
    )
    projects: dict[str, dict[str, dict[str, object]]] = field(default_factory=dict)
    project_target: str = FOREIGN_NATION_KEYS[0]
    active_laws: list[laws_cfg.ActiveLaw] = field(
        default_factory=laws_cfg.initial_active_laws
    )
    law_bills: list[laws_cfg.LawBill] = field(default_factory=list)
    active_decrees: list[PoliticalAct] = field(default_factory=list)
    enacted_laws: list[PoliticalAct] = field(default_factory=list)
    review_decrees: list[PoliticalAct] = field(default_factory=list)
    overturned_decrees: list[PoliticalAct] = field(default_factory=list)
    support_people: dict[str, float] = field(
        default_factory=politics_cfg.initial_support_people
    )
    support_institutions: dict[str, float] = field(
        default_factory=politics_cfg.initial_support_institutions
    )
    faction_discontent: dict[str, float] = field(default_factory=dict)
    active_faction_debuffs: list[str] = field(default_factory=list)
    coup_attempted_factions: list[str] = field(default_factory=list)
    last_coup_attempt: CoupAttempt | None = None
    coup_rule_effects: dict[str, float] = field(default_factory=dict)
    military_seeded: bool = False
    unit_instances: list[military_cfg.UnitInstance] = field(default_factory=list)
    formations: list[military_cfg.Formation] = field(default_factory=list)
    officer_pool: dict[str, int] = field(
        default_factory=lambda: {"officer": 0, "general": 0}
    )
    academies: dict[str, dict[str, object]] = field(default_factory=dict)
    battles: list[dict[str, object]] = field(default_factory=list)
    demography: demography_cfg.DemographyState = field(
        default_factory=demography_cfg.DemographyState
    )

    def __post_init__(self) -> None:
        """Достраивает державы, штаб, магию, ведомства, проекты и армию."""

        self.ensure_nations()
        self.ensure_strategy()
        self.ensure_magic()
        self.ensure_observed()
        self.ensure_funding()
        self.ensure_projects()
        self.ensure_politics()
        self.ensure_support()
        self.ensure_demography()
        self.ensure_military()
        if not self.log:
            self.log = list(rules.INITIAL_LOG)
        if not self.reports:
            self.reports = [
                *self._initial_reports(),
                *self.faction_state_report_lines(),
                self.faction_debuff_report_line(),
            ]

    def ensure_magic(self) -> None:
        """Приводит активные чары и цель магии к текущему конфигу."""

        if not isinstance(self.active_effects, (list, tuple)):
            self.active_effects = []
        self.active_effects = [
            effect
            for effect in self.active_effects
            if isinstance(effect, ActiveEffect) and effect.spell in SPELLS
        ]
        if self.spell_target not in FOREIGN_NATION_KEYS:
            self.spell_target = FOREIGN_NATION_KEYS[0]

    def ensure_strategy(self) -> None:
        """Приводит список приказов штаба к набору включённых направлений.

        Старые сохранения с числом пунктов (1–3) мигрируют в активный приказ.
        """

        if not isinstance(self.strategy, dict):
            self.strategy = {}
        cleaned: dict[str, int] = {}
        for key in STRATEGY_KEYS:
            raw = self.strategy.get(key, 0)
            if isinstance(raw, bool) or not isinstance(raw, int):
                raw = 0
            cleaned[key] = 1 if raw > 0 else 0
        self.strategy = cleaned
        if self.strategy_target not in FOREIGN_NATION_KEYS:
            self.strategy_target = FOREIGN_NATION_KEYS[0]

    def ensure_observed(self) -> None:
        """Очищает список разведанных провинций от устаревших ключей."""

        if not isinstance(self.observed_provinces, (set, list, tuple)):
            self.observed_provinces = set()
        known = {province.key for province in self.provinces}
        self.observed_provinces = {
            str(key) for key in self.observed_provinces if str(key) in known
        }

    def ensure_funding(self) -> None:
        """Приводит уровни финансирования ведомств к текущему конфигу.

        Старые сохранения не знали о финансировании: недостающие ведомства
        получают начальный уровень из ``institutions.json``, неизвестные
        ключи отбрасываются, значения ограничиваются допустимым диапазоном.
        """

        if not isinstance(self.institution_funding, dict):
            self.institution_funding = {}
        defaults = institutions_cfg.default_funding_levels()
        cleaned: dict[str, int] = {}
        for key, default in defaults.items():
            raw = self.institution_funding.get(key, default)
            if isinstance(raw, bool) or not isinstance(raw, int):
                raw = default
            cleaned[key] = institutions_cfg.clamp_funding_level(raw)
        self.institution_funding = cleaned

    def ensure_projects(self) -> None:
        """Приводит записи проектов и цель враждебных строек к конфигу.

        Старые сохранения не знали о проектах: они получают пустую карту
        строек, неизвестные ключи отбрасываются, а сроки ограничиваются
        допустимым максимумом.
        """

        keys = {province.key for province in self.provinces}
        self.projects = projects_cfg.normalize_projects(self.projects, keys)
        if (
            not isinstance(self.project_target, str)
            or self.project_target not in FOREIGN_NATION_KEYS
        ):
            self.project_target = FOREIGN_NATION_KEYS[0]

    def ensure_politics(self) -> None:
        """Приводит списки указов и законов к безопасным значениям.

        Старые сохранения не знали о политических актах и получают пустые
        списки по умолчанию. Неизвестные действия, дубликаты и некорректные
        записи отбрасываются; порядок принятых актов сохраняется.
        """

        seen: set[str] = set()
        for attr in (
            "active_decrees",
            "enacted_laws",
            "review_decrees",
            "overturned_decrees",
        ):
            raw = getattr(self, attr)
            if not isinstance(raw, (list, tuple)):
                raw = []
            cleaned: list[PoliticalAct] = []
            for item in raw:
                act: PoliticalAct
                if isinstance(item, PoliticalAct):
                    act = item
                elif isinstance(item, dict):
                    try:
                        act = PoliticalAct.from_dict(item)
                    except ValueError:
                        continue
                else:
                    continue
                if act.action not in politics_cfg.CATALOG.actions:
                    continue
                if act.action in seen:
                    continue
                seen.add(act.action)
                cleaned.append(act)
            setattr(self, attr, cleaned)
        self.active_laws, self.law_bills = laws_cfg.normalize_laws_state(
            self.active_laws, self.law_bills
        )

    # ------------------------------------------------------------ поддержка

    def ensure_support(self) -> None:
        """Приводит шкалы поддержки к ключам JSON и допустимому диапазону.

        Старые сохранения не знали о шкалах и получают стартовые значения.
        Неизвестные категории отбрасываются, отсутствующие и некорректные
        значения заменяются стартовыми, выход за границы ограничивается.
        """

        rules = politics_cfg.CATALOG.support
        for attr, order, factory in (
            (
                "support_people",
                rules.people_order,
                politics_cfg.initial_support_people,
            ),
            (
                "support_institutions",
                rules.institution_order,
                politics_cfg.initial_support_institutions,
            ),
        ):
            raw = getattr(self, attr)
            if not isinstance(raw, dict):
                raw = {}
            initial = factory()
            cleaned: dict[str, float] = {}
            for key in order:
                raw_value = raw.get(key, initial[key])
                value = initial[key]
                if (
                    not isinstance(raw_value, bool)
                    and isinstance(raw_value, (int, float))
                    and math.isfinite(float(raw_value))
                ):
                    value = min(rules.max, max(rules.min, float(raw_value)))
                cleaned[key] = value
            setattr(self, attr, cleaned)
        self.ensure_faction_state()

    def support_value(self, key: str) -> float:
        """Текущее значение шкалы поддержки категории или института."""

        if key in self.support_people:
            return float(self.support_people[key])
        if key in self.support_institutions:
            return float(self.support_institutions[key])
        raise ValueError(f"неизвестная шкала поддержки «{key}»")

    def adjust_support(self, key: str, delta: float) -> float:
        """Сдвигает шкалу поддержки и ограничивает результат диапазоном JSON."""

        if isinstance(delta, bool) or not isinstance(delta, (int, float)):
            raise ValueError("изменение поддержки должно быть числом")
        change = float(delta)
        if not math.isfinite(change):
            raise ValueError("изменение поддержки должно быть конечным числом")
        rules = politics_cfg.CATALOG.support
        if key in self.support_people:
            current = float(self.support_people.get(key, 0.0))
            bucket = self.support_people
        elif key in self.support_institutions:
            current = float(self.support_institutions.get(key, 0.0))
            bucket = self.support_institutions
        else:
            raise ValueError(f"неизвестная шкала поддержки «{key}»")
        value = round(min(rules.max, max(rules.min, current + change)), 6)
        bucket[key] = value
        self.ensure_faction_state()
        return value

    # ------------------------------------------------------------ политика

    def active_political_acts(self) -> list[PoliticalAct]:
        """Все действующие акты: указы, законы и указы на проверке суда.

        Отменённые судом указы не действуют и сюда не входят.
        """

        return [
            *self.active_decrees,
            *self.enacted_laws,
            *self.review_decrees,
        ]

    def political_action_section(self, action_key: str) -> str:
        """Статус действия: ``active_decree``/``active_law``/``on_review``/``overturned`` или ``""``."""

        for section, records in (
            ("active_decree", self.active_decrees),
            ("active_law", self.enacted_laws),
            ("on_review", self.review_decrees),
            ("overturned", self.overturned_decrees),
        ):
            if any(act.action == action_key for act in records):
                return section
        return ""

    def political_rule_effects(self) -> dict[str, float]:
        """Суммарные изменения правил от актов и исходов переворотов."""

        totals: dict[str, float] = {}
        for act in self.active_political_acts():
            definition = politics_cfg.CATALOG.action(act.action)
            if definition is None:
                continue
            for rule, value in definition.rule_effects.items():
                totals[rule] = totals.get(rule, 0.0) + float(value)
        for rule, value in laws_cfg.law_rule_totals(self.active_laws).items():
            if value:
                totals[rule] = totals.get(rule, 0.0) + float(value)
        for rule, value in self.coup_rule_effects.items():
            totals[rule] = totals.get(rule, 0.0) + float(value)
        return {key: totals[key] for key in sorted(totals) if abs(totals[key]) > 1e-12}

    def political_rule_effect(self, rule: str) -> float:
        """Итоговое значение одного правила от актов и переворотов."""

        return self.political_rule_effects().get(rule, 0.0)

    def ensure_military(self) -> None:
        """Приводит военные округа, подразделения и академии к конфигу."""

        military_cfg.ensure_state(self)

    def ensure_demography(self) -> None:
        """Приводит демографию, учёбу и спорт к конфигу и населению."""

        demography_cfg.ensure(self)

    def demography_summary(self) -> dict[str, Any]:
        """Числовые показатели демографии для экранов и проверок."""

        return demography_cfg.summary(self)

    def demography_context(self) -> dict[str, str]:
        """Строковые показатели демографии для шаблонов интерфейса."""

        return demography_cfg.build_context(self)

    def observe_province(self, key: str) -> bool:
        """Отмечает провинцию как дополнительно разведанную."""

        province = self.get_province(key)
        if province is None:
            return False
        self.observed_provinces.add(province.key)
        return True

    def visibility_at(self, key: str) -> float:
        """Частичная наблюдаемость провинции: 0.0 (тьма) … 1.0 (полная).

        Свои земли видны полностью, разведанные и дружественные — лучше,
        остальные остаются в лёгком тумане. Населённые пункты при этом не
        скрываются: туман лишь затемняет детали региона.
        """

        province = self.get_province(key)
        if province is None:
            return 0.0
        if province.owner == "player":
            return 1.0
        if province.key in self.observed_provinces:
            return 0.86
        foreign = self.nations.get(province.owner)
        if foreign is not None and (
            foreign.trade_pact
            or foreign.truce_turns > 0
            or foreign.relation >= 25
        ):
            return 0.65
        return 0.35

    def province_visibility(self, key: str) -> float:
        """Псевдоним :meth:`visibility_at`."""

        return self.visibility_at(key)

    def is_observed(self, key: str, threshold: float = 0.5) -> bool:
        """Достаточно ли провинция наблюдаема для подробных сведений."""

        return self.visibility_at(key) >= threshold

    def fog_by_owner(self) -> dict[str, float]:
        """Средняя наблюдаемость владений каждой державы для отрисовки тумана."""

        levels: dict[str, float] = {}
        for key, nation in NATIONS.items():
            provinces = self.nation_provinces(key)
            if provinces:
                levels[key] = sum(
                    self.visibility_at(province.key) for province in provinces
                ) / len(provinces)
            else:
                levels[key] = 1.0 if nation.is_player else 0.35
        return levels

    @property
    def strategy_spent(self) -> int:
        """Сколько приказов штаба отдано в этом ходу."""

        return sum(1 for key in STRATEGY_KEYS if self.strategy.get(key, 0))

    @property
    def raid_damage_reduction(self) -> float:
        """Доля снижения урона от рейдов: приказы штаба и чары игрока."""

        total = 0.0
        for key in STRATEGY_KEYS:
            if self.strategy.get(key, 0):
                total += float(
                    STRATEGY_EFFECTS.get(key, {}).get("raid_reduction", 0.0)
                )
        total += self._effect_bonus("", "raid_damage_reduction")
        total += projects_cfg.player_effect(self, "raid_reduction")
        return max(0.0, min(1.0, total))

    # ------------------------------------------------------------- магия
    def active_effects_for(self, target: str | None = None) -> list[ActiveEffect]:
        """Активные чары: все или только на выбранную державу/игрока."""

        if target is None:
            return list(self.active_effects)
        return [effect for effect in self.active_effects if effect.target == target]

    def effect_active(self, spell_key: str, target: str | None = None) -> bool:
        """Действует ли уже заклинание (при необходимости — на цели)."""

        return any(
            effect.spell == spell_key
            and (target is None or effect.target == target)
            for effect in self.active_effects
        )

    def _sorcery_resistance(self, target: str) -> float:
        """Доля ослабления враждебной ворожбы, действующая на цель."""

        total = 0.0
        for effect in self.active_effects:
            if effect.target != target:
                continue
            value = effect.modifiers.get("sorcery_resistance")
            if isinstance(value, (int, float)):
                total += float(value)
        return max(0.0, min(1.0, total))

    def _is_hostile_sorcery(self, effect: ActiveEffect) -> bool:
        """Является ли активный эффект враждебной ворожбой."""

        spell = SPELLS.get(effect.spell)
        return spell is not None and spell.category == "sorcery"

    def _attenuate_hostile_sorcery(
        self, effect: ActiveEffect, value: float
    ) -> float:
        """Ослабляет негативный модификатор ворожбы сопротивлением цели."""

        if not self._is_hostile_sorcery(effect) or value >= 0:
            return value
        resistance = self._sorcery_resistance(effect.target)
        return value * (1.0 - resistance)

    def _effect_multiplier(self, target: str, modifier: str) -> float:
        """Произведение множителей одного типа для цели.

        Для собственной державы (``target == ""``) учитываются и
        действующие дебаффы недовольных фракций.
        """

        result = 1.0
        resistance = self._sorcery_resistance(target)
        for effect in self.active_effects:
            if effect.target != target:
                continue
            value = effect.modifiers.get(modifier)
            if not isinstance(value, (int, float)):
                continue
            number_value = float(value)
            if self._is_hostile_sorcery(effect) and 0 <= number_value < 1.0:
                number_value = 1.0 - (1.0 - number_value) * (1.0 - resistance)
            result *= number_value
        if target == "":
            result *= self.faction_effect_multiplier(modifier)
        return result

    def _effect_bonus(self, target: str, modifier: str) -> float:
        """Сумма прибавок одного типа для цели с учётом сопротивления.

        Для собственной державы (``target == ""``) учитываются и
        действующие дебаффы недовольных фракций.
        """

        total = 0.0
        for effect in self.active_effects:
            if effect.target != target:
                continue
            value = effect.modifiers.get(modifier)
            if not isinstance(value, (int, float)):
                continue
            number_value = float(value)
            if number_value < 0:
                number_value = self._attenuate_hostile_sorcery(effect, number_value)
            total += number_value
        if target == "":
            total += self.faction_effect_bonus(modifier)
        return total

    def _initial_reports(self) -> list[str]:
        """Доклады первого хода — вычисляются из стартового состояния."""

        provinces = len(self.player_provinces)
        people = f"{self.metrics.total_manpower:,}".replace(",", " ")
        values = {
            "nation": self.nation_name,
            "money": round(self.metrics.money),
            "tax_percent": round(self.tax_rate * 100),
            "provinces": provinces,
            "army": self.army_power(),
            "mana": round(self.metrics.mana),
            "people": people,
        }
        return [
            render(rules.INITIAL_REPORTS["nation"], **values),
            render(rules.INITIAL_REPORTS["treasury"], **values),
            render(rules.INITIAL_REPORTS["provinces"], **values),
            render(rules.INITIAL_REPORTS["mana"], **values),
        ]

    # ------------------------------------------------------------- свойства
    @property
    def date_label(self) -> str:
        """Дата текущего хода в формате календаря."""

        return date_label_for_turn(self.turn)

    @property
    def player_provinces(self) -> list[Province]:
        """Все провинции игрока."""

        return [province for province in self.provinces if province.is_player]

    @property
    def foreign_nations(self) -> list[ForeignNation]:
        """Соседние державы в порядке, заданном справочником."""

        return [
            self.nations[key]
            for key in FOREIGN_NATION_KEYS
            if key in self.nations
        ]

    def ensure_nations(self) -> None:
        """Достраивает недостающие державы (например, из старых сохранений)."""

        if not isinstance(self.nations, dict):
            self.nations = {}
        defaults = default_foreign_nations()
        for key in FOREIGN_NATION_KEYS:
            current = self.nations.get(key)
            if not isinstance(current, ForeignNation):
                self.nations[key] = defaults[key]
        for key in list(self.nations):
            if key not in FOREIGN_NATION_KEYS:
                del self.nations[key]

    def nation_state(self, key: str) -> ForeignNation | None:
        """Динамическое состояние державы по ключу."""

        return self.nations.get(key)

    def nation_provinces(self, key: str) -> list[Province]:
        """Провинции указанной державы."""

        return [province for province in self.provinces if province.owner == key]

    def nation_population(self, key: str) -> int:
        """Суммарное население державы."""

        return sum(province.population for province in self.nation_provinces(key))

    def nation_income(self, key: str) -> int:
        """Доход державы с учётом развития провинций и чар на неё."""

        base = sum(
            round(
                province.income
                * (1.0 + rules.DEVELOP_INCOME_BONUS * (province.development - 1))
            )
            for province in self.nation_provinces(key)
        )
        target = "" if key == "player" else key
        multiplier = self._effect_multiplier(target, "income_multiplier")
        if key == "player":
            multiplier *= 1.0 + projects_cfg.player_effect(
                self, "income_percent"
            )
        else:
            multiplier *= 1.0 - projects_cfg.enemy_effect(
                self, key, "enemy_income_reduction"
            )
        return max(0, round(base * multiplier))

    def effective_nation_army(self, key: str) -> int:
        """Сила армии державы с учётом дебаффов ворожбы."""

        if key == "player":
            return self.army_power()
        nation = self.nations.get(key)
        if nation is None:
            return 0
        multiplier = self._effect_multiplier(key, "army_multiplier")
        multiplier *= 1.0 - projects_cfg.enemy_effect(
            self, key, "enemy_army_reduction"
        )
        return max(0, round(nation.army * multiplier))

    def strongest_foreign(self) -> ForeignNation | None:
        """Самый опасный сосед: сначала армия, затем население."""

        return max(
            self.foreign_nations,
            key=lambda nation: (
                self.effective_nation_army(nation.key),
                self.nation_population(nation.key),
            ),
            default=None,
        )

    def get_province(self, key: str) -> Province | None:
        """Провинция по ключу или ``None``."""

        for province in self.provinces:
            if province.key == key:
                return province
        return None

    # ------------------------------------------------------------- экономика

    def inflation_parts(self) -> dict[str, float]:
        """Слагаемые инфляции золотых цен и итоговая доля."""

        return projects_cfg.inflation_parts(self)

    def inflation_rate(self) -> float:
        """Текущая инфляция как доля (0.0 — цены без наценки)."""

        return projects_cfg.inflation_rate(self)

    def inflation_multiplier(self) -> float:
        """Множитель золотых цен: ``1.0 + inflation_rate()``."""

        return projects_cfg.inflation_multiplier(self)

    def inflated_money(self, amount: int) -> int:
        """Золотая цена с учётом текущей инфляции."""

        return projects_cfg.inflated_money(self, amount)

    def inflated_price(self, money: int, mana: int) -> tuple[int, int]:
        """Пара ``(золото, мана)`` с инфляцией только по золоту."""

        return projects_cfg.inflated_price(self, money, mana)

    def tax_income_preview(self) -> int:
        """Ожидаемый налоговый сбор при текущей ставке и чарах игрока."""

        base = sum(
            province.tax_income(self.tax_rate) for province in self.player_provinces
        )
        multiplier = self._effect_multiplier("", "income_multiplier")
        multiplier *= max(
            0.0, 1.0 + projects_cfg.player_effect(self, "income_percent")
        )
        multiplier *= max(
            0.0, 1.0 + self.political_rule_effect("income_percent")
        )
        return max(0, round(base * multiplier))

    def army_upkeep(self) -> int:
        """Суммарное содержание армии за ход."""

        return sum(
            UNITS[key].upkeep * count
            for key, count in self.army.items()
            if key in UNITS
        )

    def funding_upkeep(self) -> int:
        """Содержание профинансированных ведомств за ход (до экономии)."""

        return institutions_cfg.funding_upkeep(self.institution_funding)

    def ministry_effects(self) -> dict[str, float]:
        """Суммарные эффекты ведомств при текущих уровнях финансирования."""

        return institutions_cfg.funding_effects(self.institution_funding)

    def ministry_army_bonus(self) -> float:
        """Прибавка к силе армии от военных и промышленных ведомств."""

        return max(0.0, self.ministry_effects().get("army_power_bonus", 0.0))

    def ministry_mana_bonus(self) -> int:
        """Прибавка маны от благополучия народа и престижа державы."""

        return institutions_cfg.funding_mana_bonus(self.institution_funding)

    def expense_reduction_fraction(self) -> float:
        """Доля экономии общих расходов от эффективной работы ведомств."""

        total = institutions_cfg.funding_expense_reduction(self.institution_funding)
        total += projects_cfg.player_effect(self, "expense_reduction")
        total += self.political_rule_effect("expense_reduction")
        return max(0.0, min(1.0, total))

    def academy_upkeep(self) -> int:
        """Содержание действующих военных академий за ход."""

        return military_cfg.academy_upkeep(self)

    def gross_expenses(self) -> int:
        """Армия, ведомства и академии до применения экономии."""

        return self.army_upkeep() + self.funding_upkeep() + self.academy_upkeep()

    def expense_saving(self) -> int:
        """Экономия общих расходов благодаря ведомствам."""

        return round(self.gross_expenses() * self.expense_reduction_fraction())

    def total_expenses(self) -> int:
        """Итоговые расходы за ход: армия, ведомства и экономия."""

        return max(0, self.gross_expenses() - self.expense_saving())

    def net_income(self) -> int:
        """Чистый остаток казны за ход после всех расходов."""

        return self.tax_income_preview() - self.total_expenses()

    def army_power(self) -> int:
        """Суммарная боевая сила армии с учётом ведомств и благословений."""

        base = sum(
            UNITS[key].power
            * count
            * laws_cfg.unit_stat_multiplier(self, key, "power_percent")
            for key, count in self.army.items()
            if key in UNITS
        )
        multiplier = self._effect_multiplier("", "army_power_multiplier")
        ministry = 1.0 + self.ministry_army_bonus()
        projects_bonus = 1.0 + projects_cfg.player_effect(
            self, "army_power_percent"
        )
        politics_bonus = max(
            0.0, 1.0 + self.political_rule_effect("army_power_percent")
        )
        return max(
            0,
            round(
                base * multiplier * ministry * projects_bonus * politics_bonus
            ),
        )

    def mana_regen(self) -> int:
        """Прирост маны за ход от духовенства, чар и ведомств."""

        base = rules.MANA_REGEN_BASE + (
            self.metrics.manpower.get("clergy", 0) // rules.MANA_CLERGY_PER
        ) * rules.MANA_CLERGY_REGEN
        bonus = round(self._effect_bonus("", "mana_regen_bonus"))
        project_bonus = round(projects_cfg.player_effect(self, "mana_regen"))
        politics_bonus = round(self.political_rule_effect("mana_regen"))
        return max(
            0,
            base
            + bonus
            + self.ministry_mana_bonus()
            + project_bonus
            + politics_bonus,
        )

    def develop_cost(self, province: Province) -> int:
        """Стоимость следующего уровня развития провинции с инфляцией."""

        base = rules.DEVELOP_COST_BASE * province.development
        return self.inflated_money(base)

    def build_block_reason(self, province: Province) -> str:
        """Причина запрета развития или пустая строка."""

        if not province.is_player:
            return rules.REASONS["not_yours"]
        if province.development >= rules.DEVELOP_MAX:
            return rules.REASONS["max_development"]
        if province.is_building:
            return rules.REASONS["already_building"]
        cost = self.develop_cost(province)
        if self.metrics.money < cost:
            return render(rules.REASONS["not_enough_gold"], cost=cost)
        return ""

    def develop_province(self, key: str) -> tuple[bool, str]:
        """Начинает стройку следующего уровня и возвращает ``(успех, текст)``.

        Золото списывается сразу, а развитие и прирост населения применяются
        после ``rules.DEVELOP_BUILD_TURNS`` завершений хода. Количество
        одновременных строек не ограничено слотами: строить можно во всех
        провинциях, где хватает казны.
        """

        province = self.get_province(key)
        if province is None:
            return False, rules.REASONS["province_not_found"]
        reason = self.build_block_reason(province)
        if reason:
            return False, reason
        cost = self.develop_cost(province)
        self.metrics.spend_money(cost)
        province.build_turns_left = rules.DEVELOP_BUILD_TURNS
        message = render(
            rules.MESSAGES["develop"],
            province=province.name,
            level=province.target_development,
            cost=cost,
            turns=rules.DEVELOP_BUILD_TURNS,
        )
        self.log.append(message)
        return True, message

    def construction_sites(self) -> list[Province]:
        """Провинции, в которых сейчас идёт строительство."""

        return [province for province in self.provinces if province.is_building]

    def tick_construction(self) -> list[str]:
        """Уменьшает сроки строек на ход и завершает готовые объекты."""

        events: list[str] = []
        for province in self.provinces:
            if not province.is_building:
                continue
            province.build_turns_left -= 1
            if province.build_turns_left > 0:
                continue
            province.development += 1
            province.population += rules.DEVELOP_POPULATION_GAIN
            events.append(
                render(
                    rules.MESSAGES["develop_done"],
                    province=province.name,
                    level=province.development,
                )
            )
        return events

    def set_tax_rate(self, value: float) -> None:
        """Устанавливает ставку налога в допустимых границах."""

        self.tax_rate = min(rules.TAX_MAX, max(rules.TAX_MIN, round(value, 2)))

    # ---------------------------------------------------------------- армия
    @staticmethod
    def _valid_recruit_count(count: object) -> bool:
        """Проверяет, что количество найма — положительное целое число."""

        return isinstance(count, int) and not isinstance(count, bool) and count >= 1

    def _recruit_costs(
        self, unit_key: str, count: int
    ) -> tuple[int, int, dict[str, int]]:
        """Суммарные золото, мана и люди для найма ``count`` единиц."""

        unit = UNITS[unit_key]
        money_cost = self.inflated_money(unit.money_cost) * count
        mana_cost = unit.mana_cost * count
        manpower_cost = {
            kind: amount * count
            for kind, amount in unit.manpower_cost.items()
        }
        return money_cost, mana_cost, manpower_cost

    def recruit_block_reason(self, unit_key: str, count: int = 1) -> str:
        """Причина запрета найма ``count`` единиц или пустая строка."""

        unit = UNITS.get(unit_key)
        if unit is None:
            return rules.REASONS["unknown_unit"]
        if not self._valid_recruit_count(count):
            return rules.REASONS["invalid_quantity"]
        money_cost, mana_cost, manpower_cost = self._recruit_costs(
            unit_key, count
        )
        if self.metrics.money < money_cost:
            return render(rules.REASONS["not_enough_gold"], cost=money_cost)
        if mana_cost and self.metrics.mana < mana_cost:
            return render(rules.REASONS["not_enough_mana"], cost=mana_cost)
        if not self.metrics.has_manpower(manpower_cost):
            missing = ", ".join(
                MANPOWER_LABELS.get(kind, kind)
                for kind, amount in manpower_cost.items()
                if self.metrics.manpower.get(kind, 0) < amount
            )
            return render(rules.REASONS["not_enough_manpower"], missing=missing)
        placement = military_cfg.recruit_placement_reason(self, unit_key)
        if placement:
            return placement
        return ""

    def recruit(self, unit_key: str, count: int = 1) -> tuple[bool, str]:
        """Нанимает ``count`` единиц одной цены и возвращает ``(успех, сообщение)``."""

        unit = UNITS.get(unit_key)
        if unit is None:
            return False, rules.REASONS["unknown_unit"]
        reason = self.recruit_block_reason(unit_key, count)
        if reason:
            return False, reason
        money_cost, mana_cost, manpower_cost = self._recruit_costs(
            unit_key, count
        )
        if money_cost:
            self.metrics.spend_money(money_cost)
        if mana_cost:
            self.metrics.spend_mana(mana_cost)
        self.metrics.take_manpower(manpower_cost)
        self.army[unit_key] = self.army.get(unit_key, 0) + count
        for _index in range(count):
            military_cfg.add_recruited_unit(self, unit_key)
        demography_cfg.refresh_population(self)
        message = render(
            rules.MESSAGES["recruit"],
            unit=unit.name,
            count=self.army[unit_key],
        )
        self.log.append(message)
        return True, message

    def disband(self, unit_key: str) -> tuple[bool, str]:
        """Распускает отряд и возвращает половину людей."""

        unit = UNITS.get(unit_key)
        if unit is None:
            return False, rules.REASONS["unknown_unit"]
        if self.army.get(unit_key, 0) <= 0:
            return False, rules.REASONS["no_unit"]
        self.army[unit_key] -= 1
        military_cfg.remove_promoted_unit(self, unit_key)
        returned = {
            kind: int(amount * 0.5)
            for kind, amount in unit.manpower_cost.items()
            if amount > 0
        }
        self.metrics.add_manpower(returned)
        demography_cfg.refresh_population(self)
        message = render(rules.MESSAGES["disband"], unit=unit.name)
        self.log.append(message)
        return True, message
