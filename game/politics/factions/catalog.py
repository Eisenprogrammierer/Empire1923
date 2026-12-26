"""Проверка разделов фракций и переворота в ``politics.json``.

Модуль не зависит от pygame и от ``game.politics.actions``: разборщики
получают уже проверенные шкалы поддержки и тексты сообщений. Поэтому
``factions`` и ``coup`` можно проверять независимо, а циклический импорт
исключён.
"""

from __future__ import annotations

from collections.abc import Mapping
from dataclasses import dataclass
from typing import Any

from game.core.validation import (
    integer,
    mapping,
    number,
    require_keys,
    sequence,
    string_sequence,
    text,
)

_THRESHOLD_KEYS = ("unrest", "discontent", "extreme")
_FACTIONS_KEYS = (
    "discontent_min",
    "discontent_max",
    "discontent_source",
    "order",
    "thresholds",
    "items",
    "texts",
)
_FACTION_KEYS = ("label", "support_key", "thresholds", "debuffs")
_DEBUFF_KEYS = ("key", "min_discontent", "label", "description", "effects")
_FACTION_TEXT_KEYS = (
    "report_line",
    "report_item",
    "report_none",
    "discontent_report_line",
    "discontent_report_item",
    "coup_risk_report_line",
    "coup_risk_report_none",
    "coup_attempt_report_line",
    "coup_attempt_report_none",
)
_FACTION_EFFECT_BOUNDS = {
    "income_multiplier": (0.0, 5.0),
    "army_power_multiplier": (0.0, 5.0),
    "mana_regen_bonus": (-100.0, 100.0),
    "stability_per_turn": (-100.0, 100.0),
}
_COUP_KEYS = (
    "extreme_discontent",
    "trigger_margin",
    "probability",
    "other_support_weights",
    "success",
    "failure",
)
_PROBABILITY_KEYS = (
    "base",
    "discontent_weight",
    "funding_key",
    "funding_min",
    "funding_max",
    "funding_weight",
    "other_support_weight",
    "min",
    "max",
)
_OUTCOME_KEYS = ("message_key", "support", "rules")
_OUTCOME_RULE_KEYS = frozenset(
    {
        "income_percent",
        "expense_reduction",
        "army_power_percent",
        "mana_regen",
        "stability_per_turn",
        "birth_rate_bonus",
    }
)
_WEIGHT_LIMIT = 10.0


@dataclass(frozen=True)
class FactionThresholds:
    """Пороги недовольства фракции: волнение, недовольство и крайняя мера."""

    unrest: float
    discontent: float
    extreme: float


@dataclass(frozen=True)
class FactionDebuff:
    """Дебафф фракции, включающийся при достижении порога недовольства."""

    key: str
    min_discontent: float
    label: str
    description: str
    effects: dict[str, float]


@dataclass(frozen=True)
class FactionDefinition:
    """Фракция, её шкала поддержки, пороги и лестница дебаффов."""

    key: str
    label: str
    support_key: str
    thresholds: FactionThresholds
    debuffs: tuple[FactionDebuff, ...]


@dataclass(frozen=True)
class FactionTexts:
    """Подписи дебаффов фракций в докладах из ``factions.texts``."""

    report_line: str
    report_item: str
    report_none: str
    discontent_report_line: str
    discontent_report_item: str
    coup_risk_report_line: str
    coup_risk_report_none: str
    coup_attempt_report_line: str
    coup_attempt_report_none: str


@dataclass(frozen=True)
class FactionRules:
    """Все правила недовольства фракций из ``politics.json``."""

    discontent_min: float
    discontent_max: float
    discontent_source: float
    order: tuple[str, ...]
    thresholds: FactionThresholds
    factions: dict[str, FactionDefinition]
    texts: FactionTexts


@dataclass(frozen=True)
class CoupProbabilityRules:
    """Формула вероятности успеха переворота."""

    base: float
    discontent_weight: float
    funding_key: str
    funding_min: int
    funding_max: int
    funding_weight: float
    other_support_weight: float
    min: float
    max: float


@dataclass(frozen=True)
class CoupOutcome:
    """Последствия успешного или провалившегося переворота."""

    message_key: str
    people_support: dict[str, int]
    institution_support: dict[str, int]
    rule_effects: dict[str, float]


@dataclass(frozen=True)
class CoupRules:
    """Крайний порог недовольства, формула переворота и его исходы."""

    extreme_discontent: float
    trigger_margin: float
    probability: CoupProbabilityRules
    other_support_weights: dict[str, float]
    success: CoupOutcome
    failure: CoupOutcome


def _reject_unknown(
    data: Mapping[str, Any], allowed: frozenset[str] | set[str], where: str
) -> None:
    unknown = sorted(set(data) - set(allowed))
    if unknown:
        raise ValueError(f"{where}: неизвестные поля {', '.join(unknown)}")


def _parse_thresholds(
    raw: Any, where: str, minimum: float, maximum: float
) -> FactionThresholds:
    data = mapping(raw, where)
    require_keys(data, _THRESHOLD_KEYS, where)
    _reject_unknown(data, set(_THRESHOLD_KEYS), where)
    values = [
        number(
            data[key],
            f"{where}.{key}",
            minimum=minimum,
            maximum=maximum,
        )
        for key in _THRESHOLD_KEYS
    ]
    unrest, discontent, extreme = values
    if not (unrest < discontent < extreme):
        raise ValueError(
            f"{where}: пороги должны возрастать unrest < discontent < extreme"
        )
    return FactionThresholds(
        unrest=unrest,
        discontent=discontent,
        extreme=extreme,
    )


def _parse_faction_effects(raw: Any, where: str) -> dict[str, float]:
    data = mapping(raw, where)
    effects: dict[str, float] = {}
    for key, value in data.items():
        name = text(key, f"{where}: ключ эффекта")
        if name not in _FACTION_EFFECT_BOUNDS:
            raise ValueError(f"{where}.{name}: неизвестный эффект фракции")
        minimum, maximum = _FACTION_EFFECT_BOUNDS[name]
        effects[name] = number(
            value,
            f"{where}.{name}",
            minimum=minimum,
            maximum=maximum,
        )
    return effects


def parse_factions(raw: Any, where: str, support: Any) -> FactionRules:
    """Проверяет и разбирает раздел ``factions`` из JSON политики."""

    data = mapping(raw, where)
    require_keys(data, _FACTIONS_KEYS, where)
    _reject_unknown(data, set(_FACTIONS_KEYS), where)
    minimum = number(data["discontent_min"], f"{where}.discontent_min")
    maximum = number(data["discontent_max"], f"{where}.discontent_max")
    if not minimum < maximum:
        raise ValueError(f"{where}: discontent_max должен быть больше discontent_min")
    source = number(
        data["discontent_source"],
        f"{where}.discontent_source",
        minimum=minimum,
        maximum=maximum,
    )
    thresholds = _parse_thresholds(
        data["thresholds"], f"{where}.thresholds", minimum, maximum
    )
    order = tuple(string_sequence(data["order"], f"{where}.order"))
    if len(order) != len(set(order)):
        raise ValueError(f"{where}.order: фракции повторяются")
    allowed_support = set(support.people_order)
    if set(order) != allowed_support:
        raise ValueError(
            f"{where}.order: фракции должны соответствовать шкалам поддержки "
            f"({', '.join(support.people_order)})"
        )
    raw_items = mapping(data["items"], f"{where}.items")
    if set(raw_items) != set(order):
        missing = sorted(set(order) - set(raw_items))
        extra = sorted(set(raw_items) - set(order))
        raise ValueError(
            f"{where}.items: состав не совпадает с order "
            f"(нет: {', '.join(missing) or '—'}; лишние: {', '.join(extra) or '—'})"
        )
    factions: dict[str, FactionDefinition] = {}
    debuff_keys: set[str] = set()
    support_keys: set[str] = set()
    for key in order:
        item_where = f"{where}.items.{key}"
        item = mapping(raw_items[key], item_where)
        require_keys(item, _FACTION_KEYS, item_where)
        _reject_unknown(item, set(_FACTION_KEYS), item_where)
        support_key = text(item["support_key"], f"{item_where}.support_key")
        if support_key not in allowed_support:
            raise ValueError(
                f"{item_where}.support_key: неизвестная шкала «{support_key}»"
            )
        if support_key in support_keys:
            raise ValueError(
                f"{item_where}.support_key: шкала «{support_key}» уже используется"
            )
        support_keys.add(support_key)
        faction_thresholds = _parse_thresholds(
            item["thresholds"],
            f"{item_where}.thresholds",
            minimum,
            maximum,
        )
        raw_debuffs = sequence(item["debuffs"], f"{item_where}.debuffs")
        debuffs: list[FactionDebuff] = []
        previous_threshold: float | None = None
        for index, raw_debuff in enumerate(raw_debuffs):
            debuff_where = f"{item_where}.debuffs[{index}]"
            debuff_data = mapping(raw_debuff, debuff_where)
            require_keys(debuff_data, _DEBUFF_KEYS, debuff_where)
            _reject_unknown(debuff_data, set(_DEBUFF_KEYS), debuff_where)
            debuff_key = text(debuff_data["key"], f"{debuff_where}.key")
            if debuff_key in debuff_keys:
                raise ValueError(
                    f"{debuff_where}.key: ключ дебаффа «{debuff_key}» повторяется"
                )
            debuff_keys.add(debuff_key)
            min_discontent = number(
                debuff_data["min_discontent"],
                f"{debuff_where}.min_discontent",
                minimum=minimum,
                maximum=maximum,
            )
            if (
                previous_threshold is not None
                and min_discontent <= previous_threshold
            ):
                raise ValueError(
                    f"{debuff_where}.min_discontent: пороги дебаффов должны "
                    "строго возрастать"
                )
            previous_threshold = min_discontent
            effects = _parse_faction_effects(
                debuff_data["effects"], f"{debuff_where}.effects"
            )
            if not effects:
                raise ValueError(
                    f"{debuff_where}.effects: нужен хотя бы один эффект"
                )
            debuffs.append(
                FactionDebuff(
                    key=debuff_key,
                    min_discontent=min_discontent,
                    label=text(debuff_data["label"], f"{debuff_where}.label"),
                    description=text(
                        debuff_data["description"],
                        f"{debuff_where}.description",
                    ),
                    effects=effects,
                )
            )
        factions[key] = FactionDefinition(
            key=key,
            label=text(item["label"], f"{item_where}.label"),
            support_key=support_key,
            thresholds=faction_thresholds,
            debuffs=tuple(debuffs),
        )
    raw_texts = mapping(data["texts"], f"{where}.texts")
    require_keys(raw_texts, _FACTION_TEXT_KEYS, f"{where}.texts")
    _reject_unknown(raw_texts, set(_FACTION_TEXT_KEYS), f"{where}.texts")
    texts = FactionTexts(
        **{
            key: text(raw_texts[key], f"{where}.texts.{key}")
            for key in _FACTION_TEXT_KEYS
        }
    )
    return FactionRules(
        discontent_min=minimum,
        discontent_max=maximum,
        discontent_source=source,
        order=order,
        thresholds=thresholds,
        factions=factions,
        texts=texts,
    )


def _parse_outcome_support(
    raw: Any,
    where: str,
    support: Any,
    *,
    allow_empty: bool,
) -> tuple[dict[str, int], dict[str, int]]:
    data = mapping(raw, where, non_empty=not allow_empty)
    if not data:
        return {}, {}
    _reject_unknown(data, {"people", "institutions"}, where)
    raw_people = mapping(
        data.get("people", {}), f"{where}.people", non_empty=False
    )
    raw_institutions = mapping(
        data.get("institutions", {}), f"{where}.institutions", non_empty=False
    )
    people: dict[str, int] = {}
    for key, value in raw_people.items():
        if key not in support.people:
            raise ValueError(f"{where}.people.{key}: неизвестная категория")
        people[str(key)] = integer(value, f"{where}.people.{key}")
    institutions: dict[str, int] = {}
    for key, value in raw_institutions.items():
        if key not in support.institutions:
            raise ValueError(f"{where}.institutions.{key}: неизвестный институт")
        institutions[str(key)] = integer(
            value, f"{where}.institutions.{key}"
        )
    if not allow_empty and not people and not institutions:
        raise ValueError(f"{where}: нужен хотя бы один эффект поддержки")
    return people, institutions


def _parse_outcome_rules(raw: Any, where: str) -> dict[str, float]:
    data = mapping(raw, where, non_empty=False)
    rules: dict[str, float] = {}
    for key, value in data.items():
        name = text(key, f"{where}: ключ правила")
        if name not in _OUTCOME_RULE_KEYS:
            raise ValueError(f"{where}.{name}: неизвестное правило переворота")
        rules[name] = number(value, f"{where}.{name}")
    return rules


def _parse_outcome(
    raw: Any,
    where: str,
    support: Any,
    messages: Mapping[str, str],
) -> CoupOutcome:
    data = mapping(raw, where)
    require_keys(data, _OUTCOME_KEYS, where)
    _reject_unknown(data, set(_OUTCOME_KEYS), where)
    message_key = text(data["message_key"], f"{where}.message_key")
    if message_key not in messages:
        raise ValueError(
            f"{where}.message_key: неизвестное сообщение «{message_key}»"
        )
    people, institutions = _parse_outcome_support(
        data["support"],
        f"{where}.support",
        support,
        allow_empty=True,
    )
    rules = _parse_outcome_rules(data["rules"], f"{where}.rules")
    if not people and not institutions and not rules:
        raise ValueError(
            f"{where}: у исхода переворота должен быть хотя бы один эффект"
        )
    return CoupOutcome(
        message_key=message_key,
        people_support=people,
        institution_support=institutions,
        rule_effects=rules,
    )


def _parse_coup_probability(raw: Any, where: str) -> CoupProbabilityRules:
    data = mapping(raw, where)
    require_keys(data, _PROBABILITY_KEYS, where)
    _reject_unknown(data, set(_PROBABILITY_KEYS), where)
    base = number(data["base"], f"{where}.base", minimum=0.0, maximum=1.0)
    discontent_weight = number(
        data["discontent_weight"],
        f"{where}.discontent_weight",
        minimum=0.0,
        maximum=_WEIGHT_LIMIT,
    )
    funding_key = text(data["funding_key"], f"{where}.funding_key")
    from game.politics import institutions as institutions_cfg

    funded = {card.key for card in institutions_cfg.CATALOG.funded_cards()}
    if funding_key not in funded:
        raise ValueError(
            f"{where}.funding_key: неизвестное финансируемое ведомство "
            f"«{funding_key}»"
        )
    funding_rules = institutions_cfg.CATALOG.funding
    funding_min = integer(
        data["funding_min"],
        f"{where}.funding_min",
        minimum=funding_rules.min_level,
        maximum=funding_rules.max_level,
    )
    funding_max = integer(
        data["funding_max"],
        f"{where}.funding_max",
        minimum=funding_rules.min_level,
        maximum=funding_rules.max_level,
    )
    if funding_min >= funding_max:
        raise ValueError(f"{where}: funding_max должен быть больше funding_min")
    funding_weight = number(
        data["funding_weight"],
        f"{where}.funding_weight",
        minimum=-_WEIGHT_LIMIT,
        maximum=_WEIGHT_LIMIT,
    )
    other_support_weight = number(
        data["other_support_weight"],
        f"{where}.other_support_weight",
        minimum=-_WEIGHT_LIMIT,
        maximum=_WEIGHT_LIMIT,
    )
    probability_min = number(
        data["min"], f"{where}.min", minimum=0.0, maximum=1.0
    )
    probability_max = number(
        data["max"], f"{where}.max", minimum=0.0, maximum=1.0
    )
    if probability_min > probability_max:
        raise ValueError(f"{where}: max должен быть не меньше min")
    return CoupProbabilityRules(
        base=base,
        discontent_weight=discontent_weight,
        funding_key=funding_key,
        funding_min=funding_min,
        funding_max=funding_max,
        funding_weight=funding_weight,
        other_support_weight=other_support_weight,
        min=probability_min,
        max=probability_max,
    )


def _parse_other_support_weights(
    raw: Any, where: str, support: Any
) -> dict[str, float]:
    data = mapping(raw, where)
    if set(data) != set(support.people_order):
        missing = sorted(set(support.people_order) - set(data))
        extra = sorted(set(data) - set(support.people_order))
        raise ValueError(
            f"{where}: веса должны быть описаны для всех категорий "
            f"(нет: {', '.join(missing) or '—'}; лишние: {', '.join(extra) or '—'})"
        )
    weights = {
        key: number(
            data[key],
            f"{where}.{key}",
            minimum=0.0,
            maximum=1.0,
        )
        for key in support.people_order
    }
    if abs(sum(weights.values()) - 1.0) > 1e-6:
        raise ValueError(f"{where}: сумма весов должна равняться 1.0")
    return weights


def parse_coup(
    raw: Any,
    where: str,
    support: Any,
    factions: FactionRules,
    messages: Mapping[str, str],
) -> CoupRules:
    """Проверяет и разбирает раздел ``coup`` из JSON политики."""

    data = mapping(raw, where)
    require_keys(data, _COUP_KEYS, where)
    _reject_unknown(data, set(_COUP_KEYS), where)
    extreme = number(
        data["extreme_discontent"],
        f"{where}.extreme_discontent",
        minimum=factions.discontent_min,
        maximum=factions.discontent_max,
    )
    highest_extreme = max(
        (item.thresholds.extreme for item in factions.factions.values()),
        default=factions.thresholds.extreme,
    )
    if extreme < highest_extreme:
        raise ValueError(
            f"{where}.extreme_discontent: порог не может быть ниже крайнего "
            "порога фракций"
        )
    trigger_margin = number(
        data["trigger_margin"],
        f"{where}.trigger_margin",
        minimum=0.0,
        maximum=factions.discontent_max - extreme,
    )
    probability = _parse_coup_probability(
        data["probability"], f"{where}.probability"
    )
    other_support_weights = _parse_other_support_weights(
        data["other_support_weights"],
        f"{where}.other_support_weights",
        support,
    )
    success = _parse_outcome(
        data["success"], f"{where}.success", support, messages
    )
    failure = _parse_outcome(
        data["failure"], f"{where}.failure", support, messages
    )
    return CoupRules(
        extreme_discontent=extreme,
        trigger_margin=trigger_margin,
        probability=probability,
        other_support_weights=other_support_weights,
        success=success,
        failure=failure,
    )
