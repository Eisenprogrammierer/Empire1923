"""Базовые правила мира: календарь, налоги, развитие, мана и доклады.

Значения загружаются из ``configs/rules.json``; упакованный снимок
``game/defaults/rules.json`` — фоллбек, если конфига нет. Ключи текстовых
секций (``initial_reports``, ``turn_events``, ``messages``, ``reasons``)
читаются кодом состояния и потому обязательны; их тексты задаются JSON.
Модуль не импортирует pygame.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any

from game.core.content import load_packaged, load_validated, render
from game.core.validation import (
    integer,
    mapping,
    number,
    require_keys,
    require_string_values,
    string_sequence,
    text,
)

DEFAULT_RULES: dict[str, Any] = load_packaged("rules")


@dataclass(frozen=True)
class RecruitQuantityRules:
    """Параметры поля количества найма на экране армии."""

    label: str
    placeholder: str
    min: int
    max: int
    step: int
    default: int
    decrease_label: str
    increase_label: str
    scale_hint_format: str


@dataclass(frozen=True)
class ArmyScreenRules:
    """Подписи, форматы и иконки экрана армии из ``rules.json``."""

    title: str
    units_title: str
    units_icon: str
    manpower_title: str
    manpower_icon: str
    scroll_hint: str
    camp_title: str
    manpower_unit: str
    manpower_note: str
    recruit_label: str
    disband_label: str
    summary_power: str
    summary_upkeep: str
    summary_regiments: str
    summary_power_format: str
    summary_upkeep_format: str
    poster_title: str
    poster_line_1: str
    poster_line_2: str
    poster_emblem_fallback: str
    cost_gold_format: str
    cost_mana_format: str
    cost_manpower_format: str
    cost_upkeep_format: str
    cost_price_separator: str
    cost_parts_separator: str


def _strict_section(raw: Any, keys: tuple[str, ...], where: str) -> dict[str, Any]:
    data = mapping(raw, where)
    require_keys(data, keys, where)
    unknown = sorted(set(data) - set(keys))
    if unknown:
        raise ValueError(f"{where}: неизвестные поля {unknown}")
    return data


def _parse_army_screen(raw: Any) -> ArmyScreenRules:
    where = "rules: army.screen"
    keys = (
        "title",
        "units",
        "manpower",
        "scroll_hint",
        "camp_title",
        "manpower_unit",
        "manpower_note",
        "recruit_label",
        "disband_label",
        "summary",
        "poster",
        "cost",
    )
    data = _strict_section(raw, keys, where)
    units = _strict_section(data["units"], ("title", "icon"), f"{where}.units")
    manpower = _strict_section(
        data["manpower"], ("title", "icon"), f"{where}.manpower"
    )
    summary = _strict_section(
        data["summary"],
        ("power", "upkeep", "regiments", "power_format", "upkeep_format"),
        f"{where}.summary",
    )
    poster = _strict_section(
        data["poster"],
        ("title", "line_1", "line_2", "emblem_fallback"),
        f"{where}.poster",
    )
    cost = _strict_section(
        data["cost"],
        (
            "gold_format",
            "mana_format",
            "manpower_format",
            "upkeep_format",
            "price_separator",
            "parts_separator",
        ),
        f"{where}.cost",
    )

    def value(section: dict[str, Any], key: str, path: str) -> str:
        return text(section[key], path)

    return ArmyScreenRules(
        title=value(data, "title", f"{where}.title"),
        units_title=value(units, "title", f"{where}.units.title"),
        units_icon=value(units, "icon", f"{where}.units.icon"),
        manpower_title=value(manpower, "title", f"{where}.manpower.title"),
        manpower_icon=value(manpower, "icon", f"{where}.manpower.icon"),
        scroll_hint=value(data, "scroll_hint", f"{where}.scroll_hint"),
        camp_title=value(data, "camp_title", f"{where}.camp_title"),
        manpower_unit=value(data, "manpower_unit", f"{where}.manpower_unit"),
        manpower_note=value(data, "manpower_note", f"{where}.manpower_note"),
        recruit_label=value(data, "recruit_label", f"{where}.recruit_label"),
        disband_label=value(data, "disband_label", f"{where}.disband_label"),
        summary_power=value(summary, "power", f"{where}.summary.power"),
        summary_upkeep=value(summary, "upkeep", f"{where}.summary.upkeep"),
        summary_regiments=value(
            summary, "regiments", f"{where}.summary.regiments"
        ),
        summary_power_format=value(
            summary, "power_format", f"{where}.summary.power_format"
        ),
        summary_upkeep_format=value(
            summary, "upkeep_format", f"{where}.summary.upkeep_format"
        ),
        poster_title=value(poster, "title", f"{where}.poster.title"),
        poster_line_1=value(poster, "line_1", f"{where}.poster.line_1"),
        poster_line_2=value(poster, "line_2", f"{where}.poster.line_2"),
        poster_emblem_fallback=value(
            poster, "emblem_fallback", f"{where}.poster.emblem_fallback"
        ),
        cost_gold_format=value(cost, "gold_format", f"{where}.cost.gold_format"),
        cost_mana_format=value(cost, "mana_format", f"{where}.cost.mana_format"),
        cost_manpower_format=value(
            cost, "manpower_format", f"{where}.cost.manpower_format"
        ),
        cost_upkeep_format=value(
            cost, "upkeep_format", f"{where}.cost.upkeep_format"
        ),
        cost_price_separator=value(
            cost, "price_separator", f"{where}.cost.price_separator"
        ),
        cost_parts_separator=value(
            cost, "parts_separator", f"{where}.cost.parts_separator"
        ),
    )


def _parse_rules(data: dict[str, Any]) -> dict[str, Any]:
    calendar = mapping(data.get("calendar"), "rules: calendar")
    string_sequence(calendar.get("months"), "rules: calendar.months")
    text(calendar.get("date_format"), "rules: calendar.date_format")
    if "start_year" in calendar:
        integer(calendar.get("start_year"), "rules: calendar.start_year", minimum=1)

    metrics = mapping(data.get("metrics"), "rules: metrics")
    number(metrics.get("starting_money"), "rules: metrics.starting_money", minimum=0)
    number(metrics.get("starting_mana"), "rules: metrics.starting_mana", minimum=0)
    number(
        metrics.get("starting_tax_rate"),
        "rules: metrics.starting_tax_rate",
        minimum=0,
        maximum=1,
    )

    manpower = mapping(data.get("manpower"), "rules: manpower")
    order = string_sequence(manpower.get("order"), "rules: manpower.order")
    labels = mapping(manpower.get("labels"), "rules: manpower.labels")
    starting = mapping(manpower.get("starting"), "rules: manpower.starting")
    growth = mapping(manpower.get("growth"), "rules: manpower.growth")
    for kind in order:
        if kind not in labels or kind not in starting or kind not in growth:
            raise ValueError(f"rules: сословие «{kind}» описано не полностью")
        text(labels[kind], f"rules: manpower.labels.{kind}")
        integer(starting[kind], f"rules: manpower.starting.{kind}", minimum=0)
        number(growth[kind], f"rules: manpower.growth.{kind}", minimum=0)

    terrain = mapping(data.get("terrain"), "rules: terrain")
    terrain_labels = mapping(terrain.get("labels"), "rules: terrain.labels")
    flavor = mapping(terrain.get("flavor"), "rules: terrain.flavor")
    if set(terrain_labels) != set(flavor):
        raise ValueError("rules: terrain.labels и terrain.flavor должны совпадать")
    require_string_values(terrain_labels, "rules: terrain.labels")
    require_string_values(flavor, "rules: terrain.flavor")

    tax = mapping(data.get("tax"), "rules: tax")
    tax_min = number(tax.get("min"), "rules: tax.min", minimum=0)
    tax_max = number(tax.get("max"), "rules: tax.max", minimum=0)
    number(tax.get("step"), "rules: tax.step", minimum=0)
    if not tax_min < tax_max <= 1:
        raise ValueError("rules: нужны 0 ≤ tax.min < tax.max ≤ 1")

    development = mapping(data.get("development"), "rules: development")
    integer(development.get("max"), "rules: development.max", minimum=1)
    integer(development.get("cost_base"), "rules: development.cost_base", minimum=0)
    integer(
        development.get("build_turns"),
        "rules: development.build_turns",
        minimum=1,
    )
    number(
        development.get("income_bonus"), "rules: development.income_bonus", minimum=0
    )
    integer(
        development.get("population_gain"),
        "rules: development.population_gain",
        minimum=0,
    )

    mana = mapping(data.get("mana"), "rules: mana")
    integer(mana.get("base_regen"), "rules: mana.base_regen", minimum=0)
    integer(mana.get("clergy_per"), "rules: mana.clergy_per", minimum=1)
    integer(mana.get("clergy_regen"), "rules: mana.clergy_regen", minimum=0)

    army = mapping(data.get("army"), "rules: army")
    starting_army = mapping(army.get("starting"), "rules: army.starting")
    for key, value in starting_army.items():
        integer(value, f"rules: army.starting.{key}", minimum=0)
    recruit = mapping(
        army.get("recruit_quantity"), "rules: army.recruit_quantity"
    )
    rq_min = integer(
        recruit.get("min"), "rules: army.recruit_quantity.min", minimum=1
    )
    rq_max = integer(
        recruit.get("max"), "rules: army.recruit_quantity.max", minimum=1
    )
    if rq_max < rq_min:
        raise ValueError("rules: army.recruit_quantity: max меньше min")
    integer(
        recruit.get("step"), "rules: army.recruit_quantity.step", minimum=1
    )
    integer(
        recruit.get("default"),
        "rules: army.recruit_quantity.default",
        minimum=rq_min,
        maximum=rq_max,
    )
    for key in (
        "label",
        "placeholder",
        "decrease_label",
        "increase_label",
        "scale_hint_format",
    ):
        text(recruit.get(key), f"rules: army.recruit_quantity.{key}")
    _parse_army_screen(army.get("screen"))

    economy = mapping(data.get("economy"), "rules: economy")
    integer(
        economy.get("trade_pact_income"),
        "rules: economy.trade_pact_income",
        minimum=0,
    )

    texts = {}
    for key in ("initial_reports", "turn_events", "messages", "reasons"):
        texts[key] = mapping(data.get(key), f"rules: {key}")
        require_string_values(texts[key], f"rules: {key}")
    require_keys(
        texts["initial_reports"],
        ("nation", "treasury", "provinces", "mana"),
        "rules: initial_reports",
    )
    require_keys(
        texts["turn_events"],
        (
            "taxes",
            "upkeep",
            "ministry_upkeep",
            "expense_saving",
            "mana",
            "ministry_mana",
            "growth",
            "new_turn",
        ),
        "rules: turn_events",
    )
    require_keys(
        texts["messages"],
        ("develop", "develop_done", "recruit", "disband"),
        "rules: messages",
    )
    require_keys(
        texts["reasons"],
        (
            "not_yours",
            "max_development",
            "already_building",
            "not_enough_gold",
            "province_not_found",
            "unknown_unit",
            "not_enough_mana",
            "not_enough_manpower",
            "no_unit",
            "unknown_spell",
            "spell_used",
            "spell_active",
            "spell_no_target",
            "invalid_quantity",
        ),
        "rules: reasons",
    )
    settlements = mapping(data.get("settlements"), "rules: settlements")
    tiers = string_sequence(settlements.get("tiers"), "rules: settlements.tiers")
    if len(tiers) != len(set(tiers)):
        raise ValueError("rules: settlements.tiers не должен повторяться")

    log = string_sequence(data.get("initial_log"), "rules: initial_log", non_empty=False)
    if not all(item.strip() for item in log):
        raise ValueError("rules: initial_log не может содержать пустые строки")

    return data


RULES = load_validated("rules", DEFAULT_RULES, _parse_rules)

MONTHS: tuple[str, ...] = tuple(RULES["calendar"]["months"])
DATE_FORMAT: str = RULES["calendar"]["date_format"]
START_YEAR: int = int(RULES["calendar"].get("start_year", 1923))
STARTING_MONEY: float = float(RULES["metrics"]["starting_money"])
STARTING_MANA: float = float(RULES["metrics"]["starting_mana"])
STARTING_TAX_RATE: float = float(RULES["metrics"]["starting_tax_rate"])

MANPOWER_ORDER: tuple[str, ...] = tuple(RULES["manpower"]["order"])
MANPOWER_LABELS: dict[str, str] = {
    kind: str(RULES["manpower"]["labels"][kind]) for kind in MANPOWER_ORDER
}
MANPOWER_START: dict[str, int] = {
    kind: int(RULES["manpower"]["starting"][kind]) for kind in MANPOWER_ORDER
}
MANPOWER_GROWTH: dict[str, float] = {
    kind: float(RULES["manpower"]["growth"][kind]) for kind in MANPOWER_ORDER
}

TERRAIN_LABELS: dict[str, str] = {
    str(key): str(value) for key, value in RULES["terrain"]["labels"].items()
}
TERRAIN_FLAVOR: dict[str, str] = {
    str(key): str(value) for key, value in RULES["terrain"]["flavor"].items()
}
SETTLEMENT_TIERS: tuple[str, ...] = tuple(RULES["settlements"]["tiers"])

TAX_MIN: float = float(RULES["tax"]["min"])
TAX_MAX: float = float(RULES["tax"]["max"])
TAX_STEP: float = float(RULES["tax"]["step"])

DEVELOP_MAX: int = int(RULES["development"]["max"])
DEVELOP_COST_BASE: int = int(RULES["development"]["cost_base"])
DEVELOP_BUILD_TURNS: int = int(RULES["development"]["build_turns"])
DEVELOP_INCOME_BONUS: float = float(RULES["development"]["income_bonus"])
DEVELOP_POPULATION_GAIN: int = int(RULES["development"]["population_gain"])

MANA_REGEN_BASE: int = int(RULES["mana"]["base_regen"])
MANA_CLERGY_PER: int = int(RULES["mana"]["clergy_per"])
MANA_CLERGY_REGEN: int = int(RULES["mana"]["clergy_regen"])

STARTING_ARMY: dict[str, int] = {
    str(key): int(value) for key, value in RULES["army"]["starting"].items()
}
_RECRUIT_QUANTITY = RULES["army"]["recruit_quantity"]
RECRUIT_QUANTITY = RecruitQuantityRules(
    label=str(_RECRUIT_QUANTITY["label"]),
    placeholder=str(_RECRUIT_QUANTITY["placeholder"]),
    min=int(_RECRUIT_QUANTITY["min"]),
    max=int(_RECRUIT_QUANTITY["max"]),
    step=int(_RECRUIT_QUANTITY["step"]),
    default=int(_RECRUIT_QUANTITY["default"]),
    decrease_label=str(_RECRUIT_QUANTITY["decrease_label"]),
    increase_label=str(_RECRUIT_QUANTITY["increase_label"]),
    scale_hint_format=str(_RECRUIT_QUANTITY["scale_hint_format"]),
)
ARMY_SCREEN = _parse_army_screen(RULES["army"]["screen"])
TRADE_PACT_INCOME: int = int(RULES["economy"]["trade_pact_income"])

INITIAL_LOG: tuple[str, ...] = tuple(RULES["initial_log"])
INITIAL_REPORTS: dict[str, str] = {
    str(key): str(value) for key, value in RULES["initial_reports"].items()
}
TURN_EVENTS: dict[str, str] = {
    str(key): str(value) for key, value in RULES["turn_events"].items()
}
MESSAGES: dict[str, str] = {
    str(key): str(value) for key, value in RULES["messages"].items()
}
REASONS: dict[str, str] = {
    str(key): str(value) for key, value in RULES["reasons"].items()
}


def date_label_for_turn(turn: int) -> str:
    """Дата хода по календарю Империи, начиная с января 1923 года."""

    month = MONTHS[(turn - 1) % len(MONTHS)]
    year = START_YEAR + (turn - 1) // len(MONTHS)
    return render(DATE_FORMAT, month=month, year=year)
