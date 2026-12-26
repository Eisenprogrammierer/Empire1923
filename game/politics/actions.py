"""Политические действия Империи: указы, законы, суд и шкалы поддержки.

Каталог читает ``configs/politics.json``; упакованный снимок
``game/defaults/politics.json`` служит безопасным фоллбеком. Модуль проверяет
ключи и режимы принятия действий, платные стоимости (золото и/или мана),
риск судебной отмены в диапазоне ``0..1``, сроки проверки Верховным Судом,
уникальность ключей и иконок, а также структуру шкал поддержки и правил суда.
Тексты, цены, риски, пороги и эффекты меняются только правкой JSON. Модуль
не зависит от pygame.
"""

from __future__ import annotations

import hashlib
from collections.abc import Mapping
from dataclasses import dataclass
from typing import TYPE_CHECKING, Any

from game.core.content import load_packaged, load_validated
from game.core.validation import (
    boolean,
    integer,
    mapping,
    number,
    require_keys,
    require_string_values,
    sequence,
    string_sequence,
    text,
)
from game.politics.factions import (
    CoupRules,
    FactionRules,
    parse_coup,
    parse_factions,
)

if TYPE_CHECKING:
    from game.campaign.state import GameState

DEFAULT_POLITICS_DATA: dict[str, Any] = load_packaged("politics")

_MODES = ("decree", "law")
_TOP_KEYS = frozenset(
    {
        "screen",
        "support",
        "factions",
        "actions",
        "court",
        "coup",
        "reasons",
        "messages",
    }
)
_SCREEN_TEXT_KEYS = (
    "header", "subtitle", "summary_title", "state_hint", "scroll_hint",
    "empty", "no_game", "support_title", "factions_title", "actions_title",
    "court_title", "coup_title", "support_hint", "actions_hint",
    "factions_hint", "court_hint", "coup_hint", "support_value_format",
    "support_delta_format", "action_risk_format", "action_decree_label",
    "action_law_label", "actions_count_format", "faction_discontent_format",
    "coup_chance_format", "faction_no_debuff", "coup_risk_none",
    "coup_funding_format", "coup_last_title", "coup_last_none",
    "coup_attempt_format",
)
_SUPPORT_KEYS = (
    "min",
    "max",
    "value_format",
    "delta_format",
    "people_order",
    "people",
    "institution_order",
    "institutions",
    "recalculation",
)
_RECALCULATION_KEYS = (
    "period_turns",
    "period_years",
    "equal_votes",
    "support_threshold",
    "max_shift",
    "shift_divisor",
    "institutions",
    "action_only_institutions",
)
_COURT_KEYS = (
    "review_turns_default",
    "review_turns_min",
    "review_turns_max",
    "decision_salt",
    "decision_precision",
    "risk_min",
    "risk_max",
    "overturn_money_penalty",
    "overturn_support",
    "status_labels",
    "decision_texts",
)
_STATUS_KEYS = ("active_decree", "active_law", "on_review", "overturned")
_DECISION_KEYS = ("scheduled", "upheld", "overturned")
_ACTION_KEYS = frozenset(
    {
        "key",
        "name",
        "description",
        "icon",
        "money_cost",
        "mana_cost",
        "modes",
        "decree_allowed",
        "law_required",
        "unconstitutional_risk",
        "review_turns",
        "effects",
    }
)
_REASON_KEYS = (
    "no_game",
    "unknown_action",
    "not_enough_gold",
    "not_enough_mana",
    "law_only",
    "decree_not_allowed",
    "mode_not_allowed",
    "already_active",
    "on_review",
    "overturned",
    "invalid_mode",
)
_MESSAGE_KEYS = (
    "decree_enacted",
    "law_enacted",
    "decree_review_scheduled",
    "court_upheld",
    "court_overturned",
    "court_penalty",
    "support_changed",
    "four_year_review",
    "coup_triggered",
    "coup_success",
    "coup_failed",
)
_SECTION_ICON_LIMIT = 2


@dataclass(frozen=True)
class SupportCategory:
    """Народная категория на шкале поддержки."""

    key: str
    label: str
    icon: str
    initial: float


@dataclass(frozen=True)
class SupportInstitution:
    """Институт на шкале поддержки и его веса влияния категорий."""

    key: str
    label: str
    icon: str
    initial: float
    elected: bool
    weights: dict[str, float]


@dataclass(frozen=True)
class RecalculationRules:
    """Правила планового пересчёта поддержки выборных институтов."""

    period_turns: int
    period_years: int
    equal_votes: bool
    support_threshold: float
    max_shift: float
    shift_divisor: float
    institutions: tuple[str, ...]
    action_only_institutions: tuple[str, ...]


@dataclass(frozen=True)
class SupportRules:
    """Шкалы поддержки народа и институтов из JSON."""

    min: float
    max: float
    value_format: str
    delta_format: str
    people_order: tuple[str, ...]
    people: dict[str, SupportCategory]
    institution_order: tuple[str, ...]
    institutions: dict[str, SupportInstitution]
    recalculation: RecalculationRules


@dataclass(frozen=True)
class CourtRules:
    """Правила судебной проверки указов и последствий отмены."""

    review_turns_default: int
    review_turns_min: int
    review_turns_max: int
    decision_salt: str
    decision_precision: int
    risk_min: float
    risk_max: float
    overturn_money_penalty: int
    overturn_support_people: dict[str, int]
    overturn_support_institutions: dict[str, int]
    status_labels: dict[str, str]
    decision_texts: dict[str, str]

    def roll(
        self, action_key: str, enacted_turn: int, review_turn: int
    ) -> int:
        """Детерминированный жребий по сохранённым полям акта.

        Не использует ``random`` и не зависит от порядка вызовов: одно и то
        же действие с теми же ходами вступления и проверки всегда даёт один
        результат, в том числе после сохранения и загрузки.
        """

        seed = (
            f"{self.decision_salt}|{action_key}|"
            f"{int(enacted_turn)}|{int(review_turn)}"
        )
        digest = hashlib.sha256(seed.encode("utf-8")).digest()
        return int.from_bytes(digest[:8], "big") % self.decision_precision

    def should_overturn(
        self,
        action_key: str,
        risk: float,
        enacted_turn: int,
        review_turn: int,
    ) -> bool:
        """Признаёт ли суд указ незаконным при риске из JSON."""

        threshold = round(
            max(0.0, min(1.0, float(risk))) * self.decision_precision
        )
        return (
            self.roll(action_key, enacted_turn, review_turn) < threshold
        )


@dataclass(frozen=True)
class PoliticalAction:
    """Политическое действие: цена, режимы принятия, риск и эффекты."""

    key: str
    name: str
    description: str
    icon: str
    money_cost: int
    mana_cost: int
    modes: tuple[str, ...]
    decree_allowed: bool
    law_required: bool
    unconstitutional_risk: float
    review_turns: int
    people_support: dict[str, int]
    institution_support: dict[str, int]
    rule_effects: dict[str, float]


@dataclass(frozen=True)
class PoliticsCatalog:
    """Проверенный справочник политики: экран, поддержка, действия и суд."""

    screen: dict[str, str]
    mode_labels: dict[str, str]
    faction_level_labels: dict[str, str]
    support: SupportRules
    actions: dict[str, PoliticalAction]
    action_order: tuple[str, ...]
    court: CourtRules
    factions: FactionRules
    coup: CoupRules
    reasons: dict[str, str]
    messages: dict[str, str]

    @property
    def action_keys(self) -> tuple[str, ...]:
        """Ключи действий в порядке JSON."""

        return self.action_order

    def action(self, key: str) -> PoliticalAction | None:
        """Действие по ключу или ``None``."""

        return self.actions.get(key)


def _reject_unknown(
    data: Mapping[str, Any], allowed: frozenset[str] | set[str], where: str
) -> None:
    unknown = sorted(set(data) - set(allowed))
    if unknown:
        raise ValueError(f"{where}: неизвестные поля {', '.join(unknown)}")


def _parse_text_section(
    raw: Any,
    keys: tuple[str, ...],
    where: str,
    *,
    strict: bool,
) -> dict[str, str]:
    data = mapping(raw, where)
    require_keys(data, keys, where)
    require_string_values(data, where)
    if strict:
        _reject_unknown(data, set(keys), where)
    return {str(key): str(value) for key, value in data.items()}


_LEVEL_KEYS = ("calm", "unrest", "discontent", "extreme")


def _parse_screen(
    raw: Any,
) -> tuple[dict[str, str], dict[str, str], dict[str, str]]:
    where = "politics: screen"
    data = mapping(raw, where)
    nested = ("mode_labels", "faction_level_labels")
    require_keys(data, (*_SCREEN_TEXT_KEYS, *nested), where)
    _reject_unknown(data, set(_SCREEN_TEXT_KEYS) | set(nested), where)
    screen = {
        key: text(data[key], f"{where}.{key}") for key in _SCREEN_TEXT_KEYS
    }
    labels = _parse_text_section(
        data["mode_labels"], _MODES, f"{where}.mode_labels", strict=True
    )
    levels = _parse_text_section(
        data["faction_level_labels"],
        _LEVEL_KEYS,
        f"{where}.faction_level_labels",
        strict=True,
    )
    return screen, labels, levels


def _parse_support_people(
    raw: Any,
    where: str,
    order: tuple[str, ...],
    minimum: float,
    maximum: float,
) -> dict[str, SupportCategory]:
    data = mapping(raw, where)
    if set(data) != set(order):
        missing = sorted(set(order) - set(data))
        extra = sorted(set(data) - set(order))
        raise ValueError(
            f"{where}: состав не совпадает с people_order "
            f"(нет: {', '.join(missing) or '—'}; лишние: {', '.join(extra) or '—'})"
        )
    people: dict[str, SupportCategory] = {}
    for key in order:
        item_where = f"{where}.{key}"
        item = mapping(data[key], item_where)
        require_keys(item, ("label", "icon", "initial"), item_where)
        _reject_unknown(item, {"label", "icon", "initial"}, item_where)
        people[key] = SupportCategory(
            key=key,
            label=text(item["label"], f"{item_where}.label"),
            icon=text(item["icon"], f"{item_where}.icon"),
            initial=number(
                item["initial"],
                f"{item_where}.initial",
                minimum=minimum,
                maximum=maximum,
            ),
        )
    return people


def _parse_support_institutions(
    raw: Any,
    where: str,
    order: tuple[str, ...],
    people_order: tuple[str, ...],
    minimum: float,
    maximum: float,
) -> dict[str, SupportInstitution]:
    data = mapping(raw, where)
    if set(data) != set(order):
        missing = sorted(set(order) - set(data))
        extra = sorted(set(data) - set(order))
        raise ValueError(
            f"{where}: состав не совпадает с institution_order "
            f"(нет: {', '.join(missing) or '—'}; лишние: {', '.join(extra) or '—'})"
        )
    institutions: dict[str, SupportInstitution] = {}
    for key in order:
        item_where = f"{where}.{key}"
        item = mapping(data[key], item_where)
        keys = ("label", "icon", "initial", "elected", "weights")
        require_keys(item, keys, item_where)
        _reject_unknown(item, set(keys), item_where)
        raw_weights = mapping(item["weights"], f"{item_where}.weights")
        if set(raw_weights) != set(people_order):
            raise ValueError(
                f"{item_where}.weights: должны быть описаны все категории народа"
            )
        weights = {
            category: number(
                raw_weights[category],
                f"{item_where}.weights.{category}",
                minimum=0.0,
            )
            for category in people_order
        }
        if abs(sum(weights.values()) - 1.0) > 1e-6:
            raise ValueError(
                f"{item_where}.weights: сумма весов должна равняться 1.0"
            )
        institutions[key] = SupportInstitution(
            key=key,
            label=text(item["label"], f"{item_where}.label"),
            icon=text(item["icon"], f"{item_where}.icon"),
            initial=number(
                item["initial"],
                f"{item_where}.initial",
                minimum=minimum,
                maximum=maximum,
            ),
            elected=boolean(item["elected"], f"{item_where}.elected"),
            weights=weights,
        )
    return institutions


def _parse_recalculation(
    raw: Any,
    where: str,
    institution_order: tuple[str, ...],
    elected: tuple[str, ...],
    minimum: float,
    maximum: float,
) -> RecalculationRules:
    data = mapping(raw, where)
    require_keys(data, _RECALCULATION_KEYS, where)
    _reject_unknown(data, set(_RECALCULATION_KEYS), where)
    institutions = tuple(
        string_sequence(data["institutions"], f"{where}.institutions")
    )
    action_only = tuple(
        string_sequence(
            data["action_only_institutions"],
            f"{where}.action_only_institutions",
        )
    )
    for label, keys in (
        ("institutions", institutions),
        ("action_only_institutions", action_only),
    ):
        if len(keys) != len(set(keys)):
            raise ValueError(f"{where}.{label}: ключи повторяются")
        unknown = sorted(set(keys) - set(institution_order))
        if unknown:
            raise ValueError(
                f"{where}.{label}: неизвестные институты {', '.join(unknown)}"
            )
    overlap = sorted(set(institutions) & set(action_only))
    if overlap:
        raise ValueError(
            f"{where}: институты не могут одновременно пересчитываться и "
            f"зависеть только от действий: {', '.join(overlap)}"
        )
    if set(institutions) | set(action_only) != set(institution_order):
        raise ValueError(
            f"{where}: каждый институт должен быть либо пересчитываемым, "
            "либо зависеть только от действий"
        )
    if institutions != elected:
        raise ValueError(
            f"{where}.institutions: пересчитываются только выборные "
            f"институты ({', '.join(elected) or '—'})"
        )
    action_only_expected = tuple(
        key for key in institution_order if key not in set(elected)
    )
    if action_only != action_only_expected:
        raise ValueError(
            f"{where}.action_only_institutions: от действий зависят только "
            f"невыборные институты ({', '.join(action_only_expected) or '—'})"
        )
    return RecalculationRules(
        period_turns=integer(
            data["period_turns"], f"{where}.period_turns", minimum=1
        ),
        period_years=integer(
            data["period_years"], f"{where}.period_years", minimum=1
        ),
        equal_votes=boolean(data["equal_votes"], f"{where}.equal_votes"),
        support_threshold=number(
            data["support_threshold"],
            f"{where}.support_threshold",
            minimum=minimum,
            maximum=maximum,
        ),
        max_shift=number(data["max_shift"], f"{where}.max_shift", minimum=0.0),
        shift_divisor=number(
            data["shift_divisor"], f"{where}.shift_divisor", minimum=1e-9
        ),
        institutions=institutions,
        action_only_institutions=action_only,
    )


def _parse_support(raw: Any) -> SupportRules:
    where = "politics: support"
    data = mapping(raw, where)
    require_keys(data, _SUPPORT_KEYS, where)
    _reject_unknown(data, set(_SUPPORT_KEYS), where)
    minimum = number(data["min"], f"{where}.min")
    maximum = number(data["max"], f"{where}.max")
    if not minimum < maximum:
        raise ValueError(f"{where}: max должен быть больше min")
    people_order = tuple(
        string_sequence(data["people_order"], f"{where}.people_order")
    )
    if len(people_order) != len(set(people_order)):
        raise ValueError(f"{where}.people_order: категории повторяются")
    institution_order = tuple(
        string_sequence(
            data["institution_order"], f"{where}.institution_order"
        )
    )
    if len(institution_order) != len(set(institution_order)):
        raise ValueError(f"{where}.institution_order: институты повторяются")
    people = _parse_support_people(
        data["people"],
        f"{where}.people",
        people_order,
        minimum,
        maximum,
    )
    institutions = _parse_support_institutions(
        data["institutions"],
        f"{where}.institutions",
        institution_order,
        people_order,
        minimum,
        maximum,
    )
    elected = tuple(
        key for key in institution_order if institutions[key].elected
    )
    recalculation = _parse_recalculation(
        data["recalculation"],
        f"{where}.recalculation",
        institution_order,
        elected,
        minimum,
        maximum,
    )
    return SupportRules(
        min=minimum,
        max=maximum,
        value_format=text(data["value_format"], f"{where}.value_format"),
        delta_format=text(data["delta_format"], f"{where}.delta_format"),
        people_order=people_order,
        people=people,
        institution_order=institution_order,
        institutions=institutions,
        recalculation=recalculation,
    )


def _parse_support_changes(
    raw: Any,
    where: str,
    support: SupportRules,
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


def _parse_court(raw: Any, support: SupportRules) -> CourtRules:
    where = "politics: court"
    data = mapping(raw, where)
    require_keys(data, _COURT_KEYS, where)
    _reject_unknown(data, set(_COURT_KEYS), where)
    review_min = integer(
        data["review_turns_min"], f"{where}.review_turns_min", minimum=1
    )
    review_max = integer(
        data["review_turns_max"],
        f"{where}.review_turns_max",
        minimum=review_min,
    )
    review_default = integer(
        data["review_turns_default"],
        f"{where}.review_turns_default",
        minimum=review_min,
        maximum=review_max,
    )
    risk_min = number(
        data["risk_min"], f"{where}.risk_min", minimum=0.0, maximum=1.0
    )
    risk_max = number(
        data["risk_max"], f"{where}.risk_max", minimum=0.0, maximum=1.0
    )
    if not risk_min < risk_max:
        raise ValueError(f"{where}: risk_max должен быть больше risk_min")
    people, institutions = _parse_support_changes(
        data["overturn_support"],
        f"{where}.overturn_support",
        support,
        allow_empty=False,
    )
    return CourtRules(
        review_turns_default=review_default,
        review_turns_min=review_min,
        review_turns_max=review_max,
        decision_salt=text(data["decision_salt"], f"{where}.decision_salt"),
        decision_precision=integer(
            data["decision_precision"],
            f"{where}.decision_precision",
            minimum=2,
        ),
        risk_min=risk_min,
        risk_max=risk_max,
        overturn_money_penalty=integer(
            data["overturn_money_penalty"],
            f"{where}.overturn_money_penalty",
            minimum=0,
        ),
        overturn_support_people=people,
        overturn_support_institutions=institutions,
        status_labels=_parse_text_section(
            data["status_labels"],
            _STATUS_KEYS,
            f"{where}.status_labels",
            strict=True,
        ),
        decision_texts=_parse_text_section(
            data["decision_texts"],
            _DECISION_KEYS,
            f"{where}.decision_texts",
            strict=True,
        ),
    )


def _parse_action_effects(
    raw: Any, where: str, support: SupportRules
) -> tuple[dict[str, int], dict[str, int], dict[str, float]]:
    data = mapping(raw, where)
    _reject_unknown(data, {"support", "rules"}, where)
    people: dict[str, int] = {}
    institutions: dict[str, int] = {}
    if "support" in data:
        people, institutions = _parse_support_changes(
            data["support"],
            f"{where}.support",
            support,
            allow_empty=False,
        )
    raw_rules = mapping(data.get("rules", {}), f"{where}.rules", non_empty=False)
    rule_effects: dict[str, float] = {}
    for key, value in raw_rules.items():
        rule_key = text(key, f"{where}.rules: ключ эффекта")
        rule_effects[rule_key] = number(
            value, f"{where}.rules.{rule_key}"
        )
    if not people and not institutions and not rule_effects:
        raise ValueError(f"{where}: нужен хотя бы один эффект")
    return people, institutions, rule_effects


def _parse_action(
    raw: Any,
    where: str,
    support: SupportRules,
    court: CourtRules,
) -> PoliticalAction:
    data = mapping(raw, where)
    require_keys(data, _ACTION_KEYS, where)
    _reject_unknown(data, _ACTION_KEYS, where)
    raw_modes = string_sequence(data["modes"], f"{where}.modes")
    if len(raw_modes) != len(set(raw_modes)):
        raise ValueError(f"{where}.modes: режимы повторяются")
    for mode in raw_modes:
        if mode not in _MODES:
            raise ValueError(f"{where}.modes: неизвестный режим «{mode}»")
    modes = tuple(raw_modes)
    has_decree = "decree" in modes
    decree_allowed = boolean(
        data["decree_allowed"], f"{where}.decree_allowed"
    )
    law_required = boolean(data["law_required"], f"{where}.law_required")
    if decree_allowed != has_decree:
        raise ValueError(
            f"{where}: decree_allowed должен совпадать с режимом «decree»"
        )
    if law_required != (not has_decree):
        raise ValueError(
            f"{where}: law_required допустим только для действия без указа"
        )
    money_cost = integer(
        data["money_cost"], f"{where}.money_cost", minimum=0
    )
    mana_cost = integer(
        data["mana_cost"], f"{where}.mana_cost", minimum=0
    )
    if money_cost == 0 and mana_cost == 0:
        raise ValueError(
            f"{where}: действие должно покупаться за золото или ману"
        )
    risk = number(
        data["unconstitutional_risk"],
        f"{where}.unconstitutional_risk",
        minimum=court.risk_min,
        maximum=court.risk_max,
    )
    review_turns = integer(
        data["review_turns"], f"{where}.review_turns", minimum=0
    )
    if risk > 0:
        if not has_decree:
            raise ValueError(
                f"{where}: риск судебной отмены возможен только для указа"
            )
        if not (
            court.review_turns_min
            <= review_turns
            <= court.review_turns_max
        ):
            raise ValueError(
                f"{where}.review_turns: срок проверки должен быть в диапазоне "
                f"{court.review_turns_min}..{court.review_turns_max}"
            )
    elif review_turns != 0:
        raise ValueError(
            f"{where}.review_turns: при нулевом риске срок проверки равен 0"
        )
    people, institutions, rule_effects = _parse_action_effects(
        data["effects"], f"{where}.effects", support
    )
    return PoliticalAction(
        key=text(data["key"], f"{where}.key"),
        name=text(data["name"], f"{where}.name"),
        description=text(data["description"], f"{where}.description"),
        icon=text(data["icon"], f"{where}.icon"),
        money_cost=money_cost,
        mana_cost=mana_cost,
        modes=modes,
        decree_allowed=decree_allowed,
        law_required=law_required,
        unconstitutional_risk=risk,
        review_turns=review_turns,
        people_support=people,
        institution_support=institutions,
        rule_effects=rule_effects,
    )


def _parse_actions(
    raw: Any, support: SupportRules, court: CourtRules
) -> tuple[dict[str, PoliticalAction], tuple[str, ...]]:
    where = "politics: actions"
    data = mapping(raw, where)
    require_keys(data, ("order", "items"), where)
    _reject_unknown(data, {"order", "items"}, where)
    order = string_sequence(data["order"], f"{where}.order")
    if len(order) != len(set(order)):
        raise ValueError(f"{where}.order: ключи действий повторяются")
    raw_items = sequence(data["items"], f"{where}.items")
    actions: dict[str, PoliticalAction] = {}
    icons: set[str] = set()
    for index, raw_item in enumerate(raw_items):
        item_where = f"{where}.items[{index}]"
        item_data = mapping(raw_item, item_where)
        key = text(item_data.get("key"), f"{item_where}.key")
        if key in actions:
            raise ValueError(f"politics: действие «{key}» повторяется")
        action = _parse_action(
            item_data, f"{where}.items.{key}", support, court
        )
        if action.icon in icons:
            raise ValueError(
                f"politics: иконка действия «{action.icon}» повторяется"
            )
        icons.add(action.icon)
        actions[key] = action
    missing = [key for key in order if key not in actions]
    extra = sorted(set(actions) - set(order))
    if missing or extra:
        raise ValueError(
            f"{where}.order не соответствует items: "
            f"нет в items [{', '.join(missing) or '—'}], "
            f"нет в order [{', '.join(extra) or '—'}]"
        )
    ordered = {key: actions[key] for key in order}
    return ordered, tuple(order)


def _collect_icons(value: Any, counter: dict[str, int]) -> None:
    if isinstance(value, dict):
        for key, item in value.items():
            if key == "icon" and isinstance(item, str) and item:
                counter[item] = counter.get(item, 0) + 1
            elif key in {"icons", "category_icons"} and isinstance(item, dict):
                for icon in item.values():
                    if isinstance(icon, str) and icon:
                        counter[icon] = counter.get(icon, 0) + 1
            else:
                _collect_icons(item, counter)
    elif isinstance(value, list):
        for item in value:
            _collect_icons(item, counter)


def _validate_icon_limits(data: dict[str, Any]) -> None:
    for section in sorted(_TOP_KEYS):
        section_icons: dict[str, int] = {}
        _collect_icons(data[section], section_icons)
        too_many = {
            icon: count
            for icon, count in section_icons.items()
            if count > _SECTION_ICON_LIMIT
        }
        if too_many:
            raise ValueError(
                f"politics: {section}: иконки повторяются сверх лимита "
                f"{_SECTION_ICON_LIMIT}: {too_many}"
            )


def _parse_catalog(data: dict[str, Any]) -> PoliticsCatalog:
    """Разбирает и проверяет JSON-конфиг политики."""

    mapping(data, "politics")
    require_keys(data, _TOP_KEYS, "politics")
    _reject_unknown(data, _TOP_KEYS, "politics")
    _validate_icon_limits(data)
    screen, mode_labels, faction_level_labels = _parse_screen(data["screen"])
    support = _parse_support(data["support"])
    court = _parse_court(data["court"], support)
    actions, action_order = _parse_actions(data["actions"], support, court)
    reasons = _parse_text_section(
        data["reasons"], _REASON_KEYS, "politics: reasons", strict=False
    )
    messages = _parse_text_section(
        data["messages"], _MESSAGE_KEYS, "politics: messages", strict=False
    )
    factions = parse_factions(
        data["factions"], "politics: factions", support
    )
    coup = parse_coup(
        data["coup"],
        "politics: coup",
        support,
        factions,
        messages,
    )
    return PoliticsCatalog(
        screen=screen,
        mode_labels=mode_labels,
        faction_level_labels=faction_level_labels,
        support=support,
        actions=actions,
        action_order=action_order,
        court=court,
        factions=factions,
        coup=coup,
        reasons=reasons,
        messages=messages,
    )


CATALOG = load_validated(
    "politics",
    DEFAULT_POLITICS_DATA,
    _parse_catalog,
    fallback_note="Используются встроенные сведения о политике.",
)


def actions_for_mode(mode: str) -> tuple[PoliticalAction, ...]:
    """Политические действия, доступные в указанном режиме принятия."""

    if mode not in _MODES:
        raise ValueError(f"politics: неизвестный режим «{mode}»")
    if mode == "decree":
        return tuple(
            CATALOG.actions[key]
            for key in CATALOG.action_order
            if CATALOG.actions[key].decree_allowed
        )
    return tuple(
        CATALOG.actions[key]
        for key in CATALOG.action_order
        if "law" in CATALOG.actions[key].modes
    )


def initial_support_people() -> dict[str, float]:
    """Стартовые значения шкал народных категорий из ``politics.json``."""

    support = CATALOG.support
    return {
        key: float(support.people[key].initial)
        for key in support.people_order
    }


def initial_support_institutions() -> dict[str, float]:
    """Стартовые значения шкал институтов из ``politics.json``."""

    support = CATALOG.support
    return {
        key: float(support.institutions[key].initial)
        for key in support.institution_order
    }


def build_context(state: GameState) -> dict[str, str]:
    """Показатели партии и счётчики политики для шаблонов экрана."""

    from game.agents.fsm import build_context as build_council_context

    context = build_council_context(state)
    context["active_actions"] = str(len(state.active_political_acts()))
    context["discontent_factions"] = str(state.discontent_faction_count())
    return context


__all__ = [
    "CATALOG",
    "DEFAULT_POLITICS_DATA",
    "CoupRules",
    "CourtRules",
    "FactionRules",
    "PoliticalAction",
    "PoliticsCatalog",
    "RecalculationRules",
    "SupportCategory",
    "SupportInstitution",
    "SupportRules",
    "actions_for_mode",
    "build_context",
    "initial_support_institutions",
    "initial_support_people",
    "parse_coup",
    "parse_factions",
]
