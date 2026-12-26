"""Законы Империи: строгий разбор JSON, модели и загрузка каталога.

Весь контент экрана «Законы» — подписи, разделы, законопроекты, цены,
риски, сроки рассмотрения, эффекты, связи (``excludes``/``requires``/
``complements``), причины отказа и сообщения — живёт в
``configs/laws.json``. Упакованный снимок ``game/defaults/laws.json``
служит безопасным фоллбеком. Модуль не зависит от pygame.
"""

from __future__ import annotations

from collections.abc import Mapping
from dataclasses import dataclass
from typing import Any

import game.politics.actions as politics_cfg
from game.army.units import UNITS
from game.core.content import load_packaged, load_validated
from game.core.validation import (
    integer,
    mapping,
    number,
    require_keys,
    require_string_values,
    sequence,
    string_sequence,
    text,
)
from game.politics.laws.consequences import (
    EffectStrength,
    OneTimeEffects,
    parse_effect_strength,
    parse_one_time_effects,
)

DEFAULT_LAWS_DATA: dict[str, Any] = load_packaged("laws")

_TOP_KEYS = frozenset(
    {
        "screen",
        "relations",
        "sections",
        "laws",
        "initial_active",
        "reasons",
        "messages",
    }
)
_SCREEN_KEYS = (
    "header",
    "topbar_label",
    "topbar_icon",
    "subtitle",
    "section_hint",
    "state_hint",
    "scroll_hint",
    "tabs_hint",
    "bills_title",
    "active_title",
    "bills_hint",
    "active_hint",
    "empty_bills",
    "empty_active",
    "no_game",
    "bills_count_format",
    "active_count_format",
    "bill_cost_format",
    "repeal_cost_format",
    "cost_money_format",
    "cost_mana_format",
    "cost_both_format",
    "risk_format",
    "repeal_risk_format",
    "pending_enact_format",
    "pending_repeal_format",
    "pending_due_format",
    "active_since_format",
    "bill_badge",
    "repeal_badge",
    "active_badge",
    "effects_title",
    "bill_action_label",
    "repeal_action_label",
)
_RELATIONS_KEYS = (
    "excludes_label",
    "requires_label",
    "complements_label",
    "excludes_hint",
    "requires_hint",
    "complements_hint",
    "symmetry_rule",
    "self_reference_rule",
    "unknown_key_rule",
)
_SECTION_KEYS = ("label", "tab", "description", "icon")
_LAW_KEYS = frozenset(
    {
        "key",
        "section",
        "name",
        "summary",
        "description",
        "icon",
        "money_cost",
        "mana_cost",
        "introduction_risk",
        "review_turns",
        "repeal_money_cost",
        "repeal_mana_cost",
        "repeal_risk",
        "repeal_review_turns",
        "effect_text",
        "effects",
        "excludes",
        "requires",
        "complements",
    }
)
_EFFECT_KEYS = frozenset(
    {"rules", "unit_modifiers", "on_enact", "on_repeal", "strength"}
)
_EFFECT_REQUIRED_KEYS = (
    "rules",
    "unit_modifiers",
    "on_enact",
    "on_repeal",
    "strength",
)
_RULE_BOUNDS: dict[str, tuple[float, float]] = {
    "income_percent": (-1.0, 1.0),
    "expense_reduction": (-1.0, 1.0),
    "birth_rate_bonus": (-0.1, 0.1),
    "death_rate_reduction": (-0.05, 0.05),
    "literacy_bonus": (-0.25, 0.25),
    "development_bonus": (-1.0, 1.0),
    "disabled_share_delta": (-0.3, 0.3),
    "conscription_age_delta": (-5.0, 10.0),
    "fit_share_bonus": (-0.3, 0.3),
    "mana_regen": (-100.0, 100.0),
    "army_power_percent": (-1.0, 5.0),
    "manpower_growth_percent": (-1.0, 5.0),
}
_UNIT_MODIFIER_BOUNDS: dict[str, tuple[float, float]] = {
    "attack_percent": (-1.0, 5.0),
    "defense_percent": (-1.0, 5.0),
    "power_percent": (-1.0, 5.0),
}
_REASON_KEYS = (
    "unknown_law",
    "already_active",
    "not_active",
    "already_pending",
    "not_enough_gold",
    "not_enough_mana",
    "invalid_action",
    "conflict",
    "conflict_pending",
    "missing_required",
)
_MESSAGE_KEYS = (
    "bill_submitted",
    "repeal_submitted",
    "bill_adopted",
    "bill_rejected",
    "repeal_adopted",
    "repeal_rejected",
    "bill_rejected_conflict",
    "bill_rejected_required",
    "bill_adopted_complement",
)
_BILL_KINDS = ("enact", "repeal")
_SECTION_ICON_LIMIT = 2


@dataclass
class LawBill:
    """Законопроект на рассмотрении Верховного Совета.

    ``kind`` — ``enact`` (принятие закона) или ``repeal`` (отмена
    действующего закона). Решение Совета наступает на ходе
    ``decision_turn``; до него законопроект хранится в состоянии партии.
    """

    law: str
    kind: str
    proposed_turn: int
    decision_turn: int

    def __post_init__(self) -> None:
        self.law = str(self.law)
        self.kind = str(self.kind)
        if self.kind not in _BILL_KINDS:
            raise ValueError(f"законопроект: неизвестный вид «{self.kind}»")
        if isinstance(self.proposed_turn, bool) or not isinstance(
            self.proposed_turn, int
        ):
            raise ValueError("законопроект: ход внесения должен быть целым")
        if isinstance(self.decision_turn, bool) or not isinstance(
            self.decision_turn, int
        ):
            raise ValueError("законопроект: ход решения должен быть целым")
        if self.proposed_turn < 1:
            raise ValueError("законопроект: ход внесения должен быть ≥ 1")
        if self.decision_turn <= self.proposed_turn:
            raise ValueError(
                "законопроект: ход решения должен быть позже хода внесения"
            )

    @property
    def action(self) -> str:
        """Псевдоним ключа закона для совместимости с политическими актами."""

        return self.law

    @property
    def is_repeal(self) -> bool:
        """Является ли законопроект отменой действующего закона."""

        return self.kind == "repeal"

    def to_dict(self) -> dict[str, object]:
        """Законопроект в формате сохранения."""

        return {
            "law": self.law,
            "kind": self.kind,
            "proposed_turn": self.proposed_turn,
            "decision_turn": self.decision_turn,
        }

    @classmethod
    def from_dict(cls, data: dict[str, object]) -> LawBill:
        """Строго восстанавливает законопроект из JSON-словаря."""

        where = "законопроект"
        if not isinstance(data, dict):
            raise ValueError(f"{where}: ожидался JSON-объект")
        allowed = {"law", "kind", "proposed_turn", "decision_turn"}
        unknown = sorted(set(data) - allowed)
        if unknown:
            raise ValueError(f"{where}: неизвестные поля {', '.join(unknown)}")
        require_keys(data, ("law", "kind", "proposed_turn", "decision_turn"), where)
        return cls(
            law=text(data["law"], f"{where}.law"),
            kind=text(data["kind"], f"{where}.kind"),
            proposed_turn=integer(
                data["proposed_turn"], f"{where}.proposed_turn", minimum=1
            ),
            decision_turn=integer(
                data["decision_turn"], f"{where}.decision_turn", minimum=2
            ),
        )


@dataclass
class ActiveLaw:
    """Действующий закон, ход вступления и прогресс силы эффекта."""

    law: str
    enacted_turn: int
    turns_active: int = 1

    def __post_init__(self) -> None:
        self.law = str(self.law)
        if isinstance(self.enacted_turn, bool) or not isinstance(
            self.enacted_turn, int
        ):
            raise ValueError("действующий закон: ход вступления должен быть целым")
        if self.enacted_turn < 1:
            raise ValueError("действующий закон: ход вступления должен быть ≥ 1")
        if isinstance(self.turns_active, bool) or not isinstance(
            self.turns_active, int
        ):
            raise ValueError("действующий закон: число ходов действия должно быть целым")
        if self.turns_active < 1:
            raise ValueError("действующий закон: число ходов действия должно быть ≥ 1")

    @property
    def action(self) -> str:
        """Псевдоним ключа закона."""

        return self.law

    def effect_scale(self) -> float:
        """Текущий множитель постоянных эффектов закона."""

        definition = CATALOG.law(self.law)
        if definition is None:
            return 1.0
        return definition.effect_scale(self.turns_active)

    def to_dict(self) -> dict[str, object]:
        """Действующий закон в формате сохранения."""

        return {
            "law": self.law,
            "enacted_turn": self.enacted_turn,
            "turns_active": self.turns_active,
        }

    @classmethod
    def from_dict(cls, data: dict[str, object]) -> ActiveLaw:
        """Строго восстанавливает действующий закон из JSON-словаря."""

        where = "действующий закон"
        if not isinstance(data, dict):
            raise ValueError(f"{where}: ожидался JSON-объект")
        allowed = {"law", "enacted_turn", "turns_active"}
        unknown = sorted(set(data) - allowed)
        if unknown:
            raise ValueError(f"{where}: неизвестные поля {', '.join(unknown)}")
        require_keys(data, ("law", "enacted_turn"), where)
        raw_turns = data.get("turns_active", 1)
        return cls(
            law=text(data["law"], f"{where}.law"),
            enacted_turn=integer(
                data["enacted_turn"], f"{where}.enacted_turn", minimum=1
            ),
            turns_active=integer(
                raw_turns, f"{where}.turns_active", minimum=1
            ),
        )


LawAct = ActiveLaw


@dataclass(frozen=True)
class LawSection:
    """Раздел законов: экономический, военный или социальный."""

    key: str
    label: str
    tab: str
    description: str
    icon: str


@dataclass(frozen=True)
class LawDefinition:
    """Закон: раздел, цены, риски, сроки, эффекты и тексты из JSON."""

    key: str
    section: str
    name: str
    summary: str
    description: str
    icon: str
    money_cost: int
    mana_cost: int
    introduction_risk: float
    review_turns: int
    repeal_money_cost: int
    repeal_mana_cost: int
    repeal_risk: float
    repeal_review_turns: int
    effect_text: str
    rule_effects: dict[str, float]
    unit_modifiers: dict[str, dict[str, float]]
    on_enact: OneTimeEffects
    on_repeal: OneTimeEffects
    strength: EffectStrength
    excludes: tuple[str, ...] = ()
    requires: tuple[str, ...] = ()
    complements: tuple[str, ...] = ()

    def has_effects(self) -> bool:
        """Есть ли у закона хотя бы один числовой эффект."""

        return bool(
            self.rule_effects
            or self.unit_modifiers
            or not self.on_enact.is_empty()
            or not self.on_repeal.is_empty()
        )

    def effect_scale(self, turns_active: int) -> float:
        """Множитель постоянных эффектов на ходе действия (с 1)."""

        return self.strength.multiplier(turns_active)

    def conflicts_with(self, other: str) -> bool:
        """Взаимоисключает ли закон другой закон."""

        return other in self.excludes

    def needs(self, other: str) -> bool:
        """Требует ли закон другой действующий закон."""

        return other in self.requires

    def synergizes_with(self, other: str) -> bool:
        """Дополняет ли закон другой закон."""

        return other in self.complements


@dataclass(frozen=True)
class LawsCatalog:
    """Проверенный справочник законов, разделов, причин и сообщений."""

    screen: dict[str, str]
    relations: dict[str, str]
    sections: dict[str, LawSection]
    section_order: tuple[str, ...]
    laws: dict[str, LawDefinition]
    law_order: tuple[str, ...]
    initial_active: tuple[str, ...]
    reasons: dict[str, str]
    messages: dict[str, str]

    @property
    def law_keys(self) -> tuple[str, ...]:
        """Ключи законов в порядке JSON."""

        return self.law_order

    def law(self, key: str) -> LawDefinition | None:
        """Закон по ключу или ``None``."""

        return self.laws.get(key)

    def section(self, key: str) -> LawSection | None:
        """Раздел по ключу или ``None``."""

        return self.sections.get(key)

    def laws_in_section(self, section_key: str) -> tuple[LawDefinition, ...]:
        """Законы указанного раздела в порядке JSON."""

        return tuple(
            self.laws[key]
            for key in self.law_order
            if self.laws[key].section == section_key
        )

    def initial_active_keys(self) -> tuple[str, ...]:
        """Ключи законов, действующих со старта партии."""

        return self.initial_active


def _reject_unknown(
    data: Mapping[str, Any], allowed: frozenset[str] | set[str], where: str
) -> None:
    unknown = sorted(set(data) - set(allowed))
    if unknown:
        raise ValueError(f"{where}: неизвестные поля {', '.join(unknown)}")


def _parse_text_section(
    raw: Any, keys: tuple[str, ...], where: str
) -> dict[str, str]:
    data = mapping(raw, where)
    _reject_unknown(data, set(keys), where)
    require_keys(data, keys, where)
    require_string_values(data, where)
    return {str(key): str(value) for key, value in data.items()}


def _parse_screen(raw: Any) -> dict[str, str]:
    return _parse_text_section(raw, _SCREEN_KEYS, "laws: screen")


def _parse_relations(raw: Any) -> dict[str, str]:
    return _parse_text_section(raw, _RELATIONS_KEYS, "laws: relations")


def _parse_relation_list(
    raw: Any, where: str, law_key: str
) -> tuple[str, ...]:
    items = tuple(
        string_sequence(raw, where, non_empty=False)
    )
    if len(items) != len(set(items)):
        raise ValueError(f"{where}: ключи повторяются")
    if law_key in items:
        raise ValueError(
            f"{where}: закон «{law_key}» не может ссылаться сам на себя"
        )
    return items


def _validate_relations(laws: Mapping[str, LawDefinition]) -> None:
    """Проверяет неизвестные ключи, симметрию и отсутствие противоречий."""

    for key, law in laws.items():
        for required in law.requires:
            if required not in laws:
                raise ValueError(
                    f"laws: {key}.requires: неизвестный закон «{required}»"
                )
        for relation in ("excludes", "complements"):
            for other in getattr(law, relation):
                if other not in laws:
                    raise ValueError(
                        f"laws: {key}.{relation}: неизвестный закон «{other}»"
                    )
                if key not in getattr(laws[other], relation):
                    raise ValueError(
                        f"laws: {relation} несимметрична: "
                        f"«{key}» → «{other}»"
                    )
        overlap = sorted(set(law.excludes) & set(law.requires))
        if overlap:
            raise ValueError(
                f"laws: {key}: закон одновременно исключает и требует "
                f"«{overlap[0]}»"
            )
        overlap = sorted(set(law.excludes) & set(law.complements))
        if overlap:
            raise ValueError(
                f"laws: {key}: закон одновременно исключает и дополняет "
                f"«{overlap[0]}»"
            )
    _check_requires_cycles(laws)


def _check_requires_cycles(laws: Mapping[str, LawDefinition]) -> None:
    """Запрещает циклические зависимости ``requires``."""

    status: dict[str, int] = {}
    stack: list[str] = []

    def visit(key: str) -> None:
        status[key] = 1
        stack.append(key)
        for dependency in laws[key].requires:
            mark = status.get(dependency, 0)
            if mark == 0:
                visit(dependency)
            elif mark == 1:
                start = stack.index(dependency)
                cycle = " → ".join(stack[start:] + [dependency])
                raise ValueError(
                    f"laws: requires: циклическая зависимость {cycle}"
                )
        stack.pop()
        status[key] = 2

    for key in laws:
        if status.get(key, 0) == 0:
            visit(key)


def _validate_initial_relations(
    initial: tuple[str, ...], laws: Mapping[str, LawDefinition]
) -> None:
    """Стартовые законы должны быть совместимы и обеспечены требованиями."""

    active = set(initial)
    for key in initial:
        law = laws[key]
        for required in law.requires:
            if required not in active:
                raise ValueError(
                    f"laws: initial_active: для «{key}» нужен закон "
                    f"«{required}»"
                )
        for other in law.excludes:
            if other in active:
                raise ValueError(
                    f"laws: initial_active: законы «{key}» и «{other}» "
                    "взаимоисключают друг друга"
                )


def _parse_sections(
    raw: Any,
) -> tuple[dict[str, LawSection], tuple[str, ...]]:
    where = "laws: sections"
    data = mapping(raw, where)
    _reject_unknown(data, {"order", "items"}, where)
    require_keys(data, ("order", "items"), where)
    order = tuple(string_sequence(data["order"], f"{where}.order"))
    if len(order) != len(set(order)):
        raise ValueError(f"{where}.order: разделы повторяются")
    items = mapping(data["items"], f"{where}.items")
    if set(items) != set(order):
        missing = sorted(set(order) - set(items))
        extra = sorted(set(items) - set(order))
        raise ValueError(
            f"{where}.items: состав не совпадает с order "
            f"(нет: {', '.join(missing) or '—'}; "
            f"лишние: {', '.join(extra) or '—'})"
        )
    sections: dict[str, LawSection] = {}
    for key in order:
        item_where = f"{where}.items.{key}"
        item = mapping(items[key], item_where)
        _reject_unknown(item, set(_SECTION_KEYS), item_where)
        require_keys(item, _SECTION_KEYS, item_where)
        sections[key] = LawSection(
            key=key,
            label=text(item["label"], f"{item_where}.label"),
            tab=text(item["tab"], f"{item_where}.tab"),
            description=text(item["description"], f"{item_where}.description"),
            icon=text(item["icon"], f"{item_where}.icon"),
        )
    return sections, order


def _parse_review_period(
    risk: float,
    review_turns: int,
    where: str,
) -> None:
    court = politics_cfg.CATALOG.court
    if risk > 0:
        if not (
            court.review_turns_min
            <= review_turns
            <= court.review_turns_max
        ):
            raise ValueError(
                f"{where}: срок рассмотрения должен быть в диапазоне "
                f"{court.review_turns_min}..{court.review_turns_max}"
            )
    elif review_turns != 0:
        raise ValueError(
            f"{where}: при нулевом риске срок рассмотрения равен 0"
        )


def _parse_effects(
    raw: Any, where: str
) -> tuple[
    dict[str, float],
    dict[str, dict[str, float]],
    OneTimeEffects,
    OneTimeEffects,
    EffectStrength,
]:
    data = mapping(raw, where)
    _reject_unknown(data, _EFFECT_KEYS, where)
    require_keys(data, _EFFECT_REQUIRED_KEYS, where)
    raw_rules = mapping(data["rules"], f"{where}.rules", non_empty=False)
    rules: dict[str, float] = {}
    for key, value in raw_rules.items():
        if key not in _RULE_BOUNDS:
            raise ValueError(f"{where}.rules.{key}: неизвестное правило")
        minimum, maximum = _RULE_BOUNDS[key]
        rules[str(key)] = number(
            value,
            f"{where}.rules.{key}",
            minimum=minimum,
            maximum=maximum,
        )
    raw_modifiers = mapping(
        data["unit_modifiers"], f"{where}.unit_modifiers", non_empty=False
    )
    modifiers: dict[str, dict[str, float]] = {}
    for unit_key, raw_stats in raw_modifiers.items():
        if unit_key not in UNITS:
            raise ValueError(
                f"{where}.unit_modifiers.{unit_key}: неизвестная боевая единица"
            )
        stats = mapping(
            raw_stats, f"{where}.unit_modifiers.{unit_key}", non_empty=False
        )
        if not stats:
            raise ValueError(
                f"{where}.unit_modifiers.{unit_key}: нужен хотя бы один модификатор"
            )
        parsed: dict[str, float] = {}
        for stat, value in stats.items():
            if stat not in _UNIT_MODIFIER_BOUNDS:
                raise ValueError(
                    f"{where}.unit_modifiers.{unit_key}.{stat}: "
                    "неизвестный модификатор"
                )
            minimum, maximum = _UNIT_MODIFIER_BOUNDS[stat]
            parsed[str(stat)] = number(
                value,
                f"{where}.unit_modifiers.{unit_key}.{stat}",
                minimum=minimum,
                maximum=maximum,
            )
        modifiers[str(unit_key)] = parsed
    on_enact = parse_one_time_effects(data["on_enact"], f"{where}.on_enact")
    on_repeal = parse_one_time_effects(data["on_repeal"], f"{where}.on_repeal")
    strength = parse_effect_strength(data["strength"], f"{where}.strength")
    if (
        not rules
        and not modifiers
        and on_enact.is_empty()
        and on_repeal.is_empty()
    ):
        raise ValueError(f"{where}: нужен хотя бы один эффект закона")
    return rules, modifiers, on_enact, on_repeal, strength


def _parse_law(
    raw: Any,
    where: str,
    section_order: tuple[str, ...],
) -> LawDefinition:
    data = mapping(raw, where)
    _reject_unknown(data, _LAW_KEYS, where)
    require_keys(data, _LAW_KEYS, where)
    section = text(data["section"], f"{where}.section")
    if section not in section_order:
        raise ValueError(f"{where}.section: неизвестный раздел «{section}»")
    money_cost = integer(data["money_cost"], f"{where}.money_cost", minimum=0)
    mana_cost = integer(data["mana_cost"], f"{where}.mana_cost", minimum=0)
    if money_cost == 0 and mana_cost == 0:
        raise ValueError(
            f"{where}: внесение законопроекта должно стоить золото или ману"
        )
    repeal_money = integer(
        data["repeal_money_cost"], f"{where}.repeal_money_cost", minimum=0
    )
    repeal_mana = integer(
        data["repeal_mana_cost"], f"{where}.repeal_mana_cost", minimum=0
    )
    if repeal_money == 0 and repeal_mana == 0:
        raise ValueError(
            f"{where}: отмена закона должна стоить золото или ману"
        )
    risk = number(
        data["introduction_risk"],
        f"{where}.introduction_risk",
        minimum=0.0,
        maximum=1.0,
    )
    review_turns = integer(
        data["review_turns"], f"{where}.review_turns", minimum=0
    )
    _parse_review_period(risk, review_turns, f"{where}.introduction")
    repeal_risk = number(
        data["repeal_risk"],
        f"{where}.repeal_risk",
        minimum=0.0,
        maximum=1.0,
    )
    repeal_turns = integer(
        data["repeal_review_turns"],
        f"{where}.repeal_review_turns",
        minimum=0,
    )
    _parse_review_period(repeal_risk, repeal_turns, f"{where}.repeal")
    rules, modifiers, on_enact, on_repeal, strength = _parse_effects(
        data["effects"], f"{where}.effects"
    )
    law_key = text(data["key"], f"{where}.key")
    excludes = _parse_relation_list(
        data["excludes"], f"{where}.excludes", law_key
    )
    requires = _parse_relation_list(
        data["requires"], f"{where}.requires", law_key
    )
    complements = _parse_relation_list(
        data["complements"], f"{where}.complements", law_key
    )
    return LawDefinition(
        key=law_key,
        section=section,
        name=text(data["name"], f"{where}.name"),
        summary=text(data["summary"], f"{where}.summary"),
        description=text(data["description"], f"{where}.description"),
        icon=text(data["icon"], f"{where}.icon"),
        money_cost=money_cost,
        mana_cost=mana_cost,
        introduction_risk=risk,
        review_turns=review_turns,
        repeal_money_cost=repeal_money,
        repeal_mana_cost=repeal_mana,
        repeal_risk=repeal_risk,
        repeal_review_turns=repeal_turns,
        effect_text=text(data["effect_text"], f"{where}.effect_text"),
        rule_effects=rules,
        unit_modifiers=modifiers,
        on_enact=on_enact,
        on_repeal=on_repeal,
        strength=strength,
        excludes=excludes,
        requires=requires,
        complements=complements,
    )


def _parse_laws(
    raw: Any,
    section_order: tuple[str, ...],
) -> tuple[dict[str, LawDefinition], tuple[str, ...]]:
    where = "laws: laws"
    data = mapping(raw, where)
    _reject_unknown(data, {"order", "items"}, where)
    require_keys(data, ("order", "items"), where)
    order = tuple(string_sequence(data["order"], f"{where}.order"))
    if len(order) != len(set(order)):
        raise ValueError(f"{where}.order: ключи законов повторяются")
    raw_items = sequence(data["items"], f"{where}.items")
    laws: dict[str, LawDefinition] = {}
    for index, raw_item in enumerate(raw_items):
        item_where = f"{where}.items[{index}]"
        item_data = mapping(raw_item, item_where)
        key = text(item_data.get("key"), f"{item_where}.key")
        if key in laws:
            raise ValueError(f"laws: закон «{key}» повторяется")
        laws[key] = _parse_law(
            item_data, f"{where}.items.{key}", section_order
        )
    missing = [key for key in order if key not in laws]
    extra = sorted(set(laws) - set(order))
    if missing or extra:
        raise ValueError(
            f"{where}.order не соответствует items: "
            f"нет в items [{', '.join(missing) or '—'}], "
            f"нет в order [{', '.join(extra) or '—'}]"
        )
    ordered = {key: laws[key] for key in order}
    _validate_relations(ordered)
    return ordered, tuple(order)


def _parse_initial_active(
    raw: Any, law_order: tuple[str, ...]
) -> tuple[str, ...]:
    initial = tuple(
        string_sequence(raw, "laws: initial_active", non_empty=False)
    )
    if len(initial) != len(set(initial)):
        raise ValueError("laws: initial_active: ключи законов повторяются")
    for key in initial:
        if key not in law_order:
            raise ValueError(
                f"laws: initial_active: неизвестный закон «{key}»"
            )
    return initial


def _collect_icons(
    data: dict[str, Any],
    sections: dict[str, LawSection],
    laws: dict[str, LawDefinition],
) -> None:
    """Проверяет лимит повторов иконок в каждом разделе."""

    by_section: dict[str, dict[str, int]] = {
        key: {} for key in sections
    }
    for section_key, section in sections.items():
        counts = by_section[section_key]
        counts[section.icon] = counts.get(section.icon, 0) + 1
    for law in laws.values():
        counts = by_section[law.section]
        counts[law.icon] = counts.get(law.icon, 0) + 1
    for section_key, counts in by_section.items():
        too_many = {
            icon: count
            for icon, count in counts.items()
            if count > _SECTION_ICON_LIMIT
        }
        if too_many:
            raise ValueError(
                f"laws: {section_key}: иконки повторяются сверх лимита "
                f"{_SECTION_ICON_LIMIT}: {too_many}"
            )
    _ = data


def _parse_catalog(data: dict[str, Any]) -> LawsCatalog:
    """Разбирает и строго проверяет JSON-конфиг законов."""

    _ = mapping(data, "laws")
    require_keys(data, _TOP_KEYS, "laws")
    _reject_unknown(data, _TOP_KEYS, "laws")
    screen = _parse_screen(data["screen"])
    relations = _parse_relations(data["relations"])
    sections, section_order = _parse_sections(data["sections"])
    laws, law_order = _parse_laws(data["laws"], section_order)
    _collect_icons(data, sections, laws)
    initial_active = _parse_initial_active(data["initial_active"], law_order)
    _validate_initial_relations(initial_active, laws)
    reasons = _parse_text_section(
        data["reasons"], _REASON_KEYS, "laws: reasons"
    )
    messages = _parse_text_section(
        data["messages"], _MESSAGE_KEYS, "laws: messages"
    )
    return LawsCatalog(
        screen=screen,
        relations=relations,
        sections=sections,
        section_order=section_order,
        laws=laws,
        law_order=law_order,
        initial_active=initial_active,
        reasons=reasons,
        messages=messages,
    )


CATALOG = load_validated(
    "laws",
    DEFAULT_LAWS_DATA,
    _parse_catalog,
    fallback_note="Используются встроенные сведения о законах.",
)


def initial_active_law_keys() -> tuple[str, ...]:
    """Ключи законов, действующих со старта новой партии."""

    return CATALOG.initial_active


def initial_active_laws(turn: int = 1) -> list[ActiveLaw]:
    """Стартовые действующие законы для состояния новой партии."""

    enacted = max(1, int(turn))
    return [ActiveLaw(key, enacted, 1) for key in CATALOG.initial_active]


def build_context(state: Any) -> dict[str, str]:
    """Показатели партии и счётчики законов для шаблонов экрана."""

    from game.agents.fsm import build_context as build_council_context

    context = build_council_context(state)
    context["active_laws"] = str(len(state.active_laws))
    context["pending_bills"] = str(len(state.law_bills))
    return context


__all__ = [
    "CATALOG",
    "DEFAULT_LAWS_DATA",
    "ActiveLaw",
    "EffectStrength",
    "LawAct",
    "LawBill",
    "LawDefinition",
    "LawSection",
    "LawsCatalog",
    "OneTimeEffects",
    "_parse_catalog",
    "build_context",
    "initial_active_law_keys",
    "initial_active_laws",
]
