"""Имперские проекты: стройки в провинциях, баффы державы и дебаффы соседей.

Весь каталог проектов — вкладки, группы, здания, цены, сроки, эффекты,
подписи и тексты сообщений — живёт в ``configs/projects.json``; упакованный
снимок ``game/defaults/projects.json`` служит безопасным фоллбеком. Наём
боевых единиц во вкладке «Наём» берётся из ``configs/units.json`` и работает через
обычный найм ``GameState.recruit``.

Каждый проект платный: ``money_cost`` и/или ``mana_cost`` больше нуля.
Здание строится в собственной провинции и после завершения действует
постоянно: дружественные проекты усиливают державу, враждебные — бьют по
выбранной державе-цели (доходу, армии и стабильности). Модуль не зависит
от pygame.
"""

from __future__ import annotations

from collections.abc import Mapping
from dataclasses import dataclass
from typing import Any

import game.world.rules as game_rules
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

DEFAULT_PROJECTS_DATA: dict[str, Any] = load_packaged("projects")

_PLAYER_EFFECTS = frozenset(
    {
        "income_percent",
        "mana_regen",
        "army_power_percent",
        "expense_reduction",
        "raid_reduction",
        "manpower_per_turn",
        "birth_rate_bonus",
        "death_rate_reduction",
        "literacy_bonus",
    }
)
_ENEMY_EFFECTS = frozenset(
    {
        "enemy_income_reduction",
        "enemy_army_reduction",
        "enemy_stability_per_turn",
    }
)
_ALL_EFFECTS = _PLAYER_EFFECTS | _ENEMY_EFFECTS
_NUMERIC_EFFECTS = frozenset(
    {
        "income_percent",
        "mana_regen",
        "army_power_percent",
        "expense_reduction",
        "raid_reduction",
        "enemy_income_reduction",
        "enemy_army_reduction",
        "enemy_stability_per_turn",
        "birth_rate_bonus",
        "death_rate_reduction",
        "literacy_bonus",
    }
)
_TOP_KEYS = frozenset(
    {
        "screen",
        "rules",
        "inflation",
        "messages",
        "reasons",
        "initial_tab",
        "tabs",
        "groups",
        "buildings",
    }
)
_INFLATION_KEYS = (
    "free_gold",
    "free_manpower",
    "gold_step",
    "gold_step_rate",
    "project_rate",
    "manpower_step",
    "manpower_step_rate",
    "max_inflation",
)
_SCREEN_KEYS = (
    "title",
    "header",
    "subtitle",
    "summary_title",
    "state_hint",
    "scroll_hint",
    "empty",
    "no_game",
)
_RULE_KEYS = (
    "build_turns_max",
    "max_income_percent",
    "max_army_power_percent",
    "max_expense_reduction",
    "max_birth_rate_bonus",
    "max_death_rate_reduction",
    "max_literacy_bonus",
    "max_raid_reduction",
    "max_enemy_income_reduction",
    "max_enemy_army_reduction",
    "max_enemy_stability_per_turn",
    "effect_order",
    "effect_labels",
    "effect_formats",
    "effects_separator",
    "cost_money_format",
    "cost_mana_format",
    "cost_both_format",
    "turns_format",
    "price_label",
    "terms_label",
    "effect_label",
    "status_label",
    "target_label",
    "target_fact_format",
    "province_selector_format",
    "target_selector_format",
    "build_label",
    "building_label",
    "built_label",
    "building_note_format",
    "built_note_format",
    "ready_note_label",
    "recruit_label",
    "recruit_price_label",
    "recruit_people_label",
    "recruit_power_label",
    "recruit_upkeep_label",
    "recruit_count_label",
    "recruit_people_format",
    "recruit_power_format",
    "recruit_upkeep_format",
    "recruit_count_format",
    "recruit_ready_label",
    "unit_subtitle",
    "people_separator",
    "no_provinces",
    "no_target",
)
_MESSAGE_KEYS = (
    "build_started",
    "build_started_target",
    "build_done",
    "build_done_target",
    "enemy_stability_tick",
    "project_growth",
)
_REASON_KEYS = (
    "unknown_building",
    "province_not_found",
    "not_yours",
    "already_building",
    "already_built",
    "not_enough_gold",
    "not_enough_mana",
    "no_target",
    "invalid_target",
)
_BUILDING_KEYS = frozenset(
    {
        "key",
        "name",
        "subtitle",
        "icon",
        "description",
        "target",
        "kind",
        "money_cost",
        "mana_cost",
        "build_turns",
        "effects",
    }
)
_GROUP_KEYS = frozenset({"title", "description", "tab", "columns", "buildings"})
_TAB_KEYS = frozenset(
    {"key", "title", "subtitle", "icon", "summary", "hint", "kind"}
)
_TAB_PROJECT_KINDS = {"buildings": "building", "actions": "action"}
_EFFECT_CAPS = {
    "income_percent": "max_income_percent",
    "army_power_percent": "max_army_power_percent",
    "expense_reduction": "max_expense_reduction",
    "birth_rate_bonus": "max_birth_rate_bonus",
    "death_rate_reduction": "max_death_rate_reduction",
    "literacy_bonus": "max_literacy_bonus",
    "raid_reduction": "max_raid_reduction",
    "enemy_income_reduction": "max_enemy_income_reduction",
    "enemy_army_reduction": "max_enemy_army_reduction",
    "enemy_stability_per_turn": "max_enemy_stability_per_turn",
}


@dataclass(frozen=True)
class ProjectRules:
    """Правила, ограничения и шаблоны подписей проектов из JSON."""

    build_turns_max: int
    max_income_percent: float
    max_army_power_percent: float
    max_expense_reduction: float
    max_birth_rate_bonus: float
    max_death_rate_reduction: float
    max_literacy_bonus: float
    max_raid_reduction: float
    max_enemy_income_reduction: float
    max_enemy_army_reduction: float
    max_enemy_stability_per_turn: float
    effect_order: tuple[str, ...]
    effect_labels: dict[str, str]
    effect_formats: dict[str, str]
    effects_separator: str
    cost_money_format: str
    cost_mana_format: str
    cost_both_format: str
    turns_format: str
    price_label: str
    terms_label: str
    effect_label: str
    status_label: str
    target_label: str
    target_fact_format: str
    province_selector_format: str
    target_selector_format: str
    build_label: str
    building_label: str
    built_label: str
    building_note_format: str
    built_note_format: str
    ready_note_label: str
    recruit_label: str
    recruit_price_label: str
    recruit_people_label: str
    recruit_power_label: str
    recruit_upkeep_label: str
    recruit_count_label: str
    recruit_people_format: str
    recruit_power_format: str
    recruit_upkeep_format: str
    recruit_count_format: str
    recruit_ready_label: str
    unit_subtitle: str
    people_separator: str
    no_provinces: str
    no_target: str


@dataclass(frozen=True)
class InflationRules:
    """Параметры инфляции золотых цен из ``projects.json → inflation``."""

    free_gold: float
    free_manpower: int
    gold_step: float
    gold_step_rate: float
    project_rate: float
    manpower_step: int
    manpower_step_rate: float
    max_inflation: float


@dataclass(frozen=True)
class ProjectBuilding:
    """Здание или враждебный проект, который строится в провинции."""

    key: str
    name: str
    subtitle: str
    icon: str
    description: str
    target: str
    kind: str
    money_cost: int
    mana_cost: int
    build_turns: int
    effects: dict[str, Any]

    @property
    def is_enemy(self) -> bool:
        """Направлен ли проект против выбранной державы-цели."""

        return self.target == "enemy"

    @property
    def is_action(self) -> bool:
        """Относится ли проект к окну «Действия», а не «Строения»."""

        return self.kind == "action"


@dataclass(frozen=True)
class ProjectGroup:
    """Группа проектов одного окна (``tab``)."""

    title: str
    description: str
    tab: str
    columns: int
    buildings: tuple[str, ...]


@dataclass(frozen=True)
class ProjectTab:
    """Вкладка экрана проектов: стройки или наём боевых единиц."""

    key: str
    title: str
    subtitle: str
    icon: str
    summary: str
    hint: str
    kind: str


@dataclass(frozen=True)
class ProjectCatalog:
    """Проверенный каталог проектов, правил и шаблонов."""

    screen: dict[str, str]
    rules: ProjectRules
    inflation: InflationRules
    messages: dict[str, str]
    reasons: dict[str, str]
    initial_tab: str
    tabs: tuple[ProjectTab, ...]
    groups: tuple[ProjectGroup, ...]
    buildings: dict[str, ProjectBuilding]

    def tab(self, key: str) -> ProjectTab:
        """Вкладка по ключу."""

        for tab in self.tabs:
            if tab.key == key:
                return tab
        raise KeyError(key)

    @property
    def tab_keys(self) -> tuple[str, ...]:
        """Ключи вкладок в порядке JSON."""

        return tuple(tab.key for tab in self.tabs)

    def tab_of_kind(self, kind: str) -> ProjectTab | None:
        """Первая вкладка указанного вида (``buildings`` / ``actions`` / ``recruitment``)."""

        for tab in self.tabs:
            if tab.kind == kind:
                return tab
        return None

    def groups_for(self, tab_key: str) -> tuple[ProjectGroup, ...]:
        """Группы проектов, привязанные к окну ``tab_key``."""

        return tuple(group for group in self.groups if group.tab == tab_key)


def _parse_screen(raw: Any) -> dict[str, str]:
    data = mapping(raw, "projects: screen")
    require_keys(data, _SCREEN_KEYS, "projects: screen")
    unknown = sorted(set(data) - set(_SCREEN_KEYS))
    if unknown:
        raise ValueError(f"projects: screen: неизвестные поля {', '.join(unknown)}")
    return {key: text(data[key], f"projects: screen.{key}") for key in _SCREEN_KEYS}


def _parse_rules(raw: Any) -> ProjectRules:
    where = "projects: rules"
    data = mapping(raw, where)
    require_keys(data, _RULE_KEYS, where)
    unknown = sorted(set(data) - set(_RULE_KEYS))
    if unknown:
        raise ValueError(f"{where}: неизвестные поля {', '.join(unknown)}")
    effect_order = string_sequence(data["effect_order"], f"{where}.effect_order")
    if len(effect_order) != len(set(effect_order)):
        raise ValueError(f"{where}.effect_order: эффекты повторяются")
    unsupported = sorted(set(effect_order) - _ALL_EFFECTS)
    if unsupported:
        raise ValueError(
            f"{where}.effect_order: неизвестные эффекты {', '.join(unsupported)}"
        )
    labels = mapping(data["effect_labels"], f"{where}.effect_labels")
    formats = mapping(data["effect_formats"], f"{where}.effect_formats")
    for section, name in ((labels, "effect_labels"), (formats, "effect_formats")):
        require_keys(section, effect_order, f"{where}.{name}")
        extra = sorted(set(section) - set(effect_order))
        if extra:
            raise ValueError(f"{where}.{name}: лишние ключи {', '.join(extra)}")
        require_string_values(section, f"{where}.{name}")
    return ProjectRules(
        build_turns_max=integer(data["build_turns_max"], f"{where}.build_turns_max", minimum=1),
        max_income_percent=number(
            data["max_income_percent"], f"{where}.max_income_percent", minimum=0.0, maximum=1.0
        ),
        max_army_power_percent=number(
            data["max_army_power_percent"],
            f"{where}.max_army_power_percent",
            minimum=0.0,
            maximum=1.0,
        ),
        max_expense_reduction=number(
            data["max_expense_reduction"],
            f"{where}.max_expense_reduction",
            minimum=0.0,
            maximum=1.0,
        ),
        max_birth_rate_bonus=number(
            data["max_birth_rate_bonus"],
            f"{where}.max_birth_rate_bonus",
            minimum=0.0,
            maximum=1.0,
        ),
        max_death_rate_reduction=number(
            data["max_death_rate_reduction"],
            f"{where}.max_death_rate_reduction",
            minimum=0.0,
            maximum=1.0,
        ),
        max_literacy_bonus=number(
            data["max_literacy_bonus"],
            f"{where}.max_literacy_bonus",
            minimum=0.0,
            maximum=1.0,
        ),
        max_raid_reduction=number(
            data["max_raid_reduction"], f"{where}.max_raid_reduction", minimum=0.0, maximum=1.0
        ),
        max_enemy_income_reduction=number(
            data["max_enemy_income_reduction"],
            f"{where}.max_enemy_income_reduction",
            minimum=0.0,
            maximum=1.0,
        ),
        max_enemy_army_reduction=number(
            data["max_enemy_army_reduction"],
            f"{where}.max_enemy_army_reduction",
            minimum=0.0,
            maximum=1.0,
        ),
        max_enemy_stability_per_turn=number(
            data["max_enemy_stability_per_turn"],
            f"{where}.max_enemy_stability_per_turn",
            minimum=0.0,
        ),
        effect_order=tuple(effect_order),
        effect_labels={key: str(labels[key]) for key in effect_order},
        effect_formats={key: str(formats[key]) for key in effect_order},
        effects_separator=text(data["effects_separator"], f"{where}.effects_separator"),
        cost_money_format=text(data["cost_money_format"], f"{where}.cost_money_format"),
        cost_mana_format=text(data["cost_mana_format"], f"{where}.cost_mana_format"),
        cost_both_format=text(data["cost_both_format"], f"{where}.cost_both_format"),
        turns_format=text(data["turns_format"], f"{where}.turns_format"),
        price_label=text(data["price_label"], f"{where}.price_label"),
        terms_label=text(data["terms_label"], f"{where}.terms_label"),
        effect_label=text(data["effect_label"], f"{where}.effect_label"),
        status_label=text(data["status_label"], f"{where}.status_label"),
        target_label=text(data["target_label"], f"{where}.target_label"),
        target_fact_format=text(data["target_fact_format"], f"{where}.target_fact_format"),
        province_selector_format=text(
            data["province_selector_format"], f"{where}.province_selector_format"
        ),
        target_selector_format=text(
            data["target_selector_format"], f"{where}.target_selector_format"
        ),
        build_label=text(data["build_label"], f"{where}.build_label"),
        building_label=text(data["building_label"], f"{where}.building_label"),
        built_label=text(data["built_label"], f"{where}.built_label"),
        building_note_format=text(
            data["building_note_format"], f"{where}.building_note_format"
        ),
        built_note_format=text(data["built_note_format"], f"{where}.built_note_format"),
        ready_note_label=text(data["ready_note_label"], f"{where}.ready_note_label"),
        recruit_label=text(data["recruit_label"], f"{where}.recruit_label"),
        recruit_price_label=text(
            data["recruit_price_label"], f"{where}.recruit_price_label"
        ),
        recruit_people_label=text(
            data["recruit_people_label"], f"{where}.recruit_people_label"
        ),
        recruit_power_label=text(
            data["recruit_power_label"], f"{where}.recruit_power_label"
        ),
        recruit_upkeep_label=text(
            data["recruit_upkeep_label"], f"{where}.recruit_upkeep_label"
        ),
        recruit_count_label=text(
            data["recruit_count_label"], f"{where}.recruit_count_label"
        ),
        recruit_people_format=text(
            data["recruit_people_format"], f"{where}.recruit_people_format"
        ),
        recruit_power_format=text(
            data["recruit_power_format"], f"{where}.recruit_power_format"
        ),
        recruit_upkeep_format=text(
            data["recruit_upkeep_format"], f"{where}.recruit_upkeep_format"
        ),
        recruit_count_format=text(
            data["recruit_count_format"], f"{where}.recruit_count_format"
        ),
        recruit_ready_label=text(
            data["recruit_ready_label"], f"{where}.recruit_ready_label"
        ),
        unit_subtitle=text(data["unit_subtitle"], f"{where}.unit_subtitle"),
        people_separator=text(data["people_separator"], f"{where}.people_separator"),
        no_provinces=text(data["no_provinces"], f"{where}.no_provinces"),
        no_target=text(data["no_target"], f"{where}.no_target"),
    )


def _parse_inflation(raw: Any) -> InflationRules:
    where = "projects: inflation"
    data = mapping(raw, where)
    require_keys(data, _INFLATION_KEYS, where)
    unknown = sorted(set(data) - set(_INFLATION_KEYS))
    if unknown:
        raise ValueError(f"{where}: неизвестные поля {', '.join(unknown)}")
    gold_step = number(data["gold_step"], f"{where}.gold_step", minimum=0.0)
    if gold_step <= 0:
        raise ValueError(f"{where}.gold_step должно быть больше 0")
    return InflationRules(
        free_gold=number(data["free_gold"], f"{where}.free_gold", minimum=0.0),
        free_manpower=integer(
            data["free_manpower"], f"{where}.free_manpower", minimum=0
        ),
        gold_step=gold_step,
        gold_step_rate=number(
            data["gold_step_rate"], f"{where}.gold_step_rate", minimum=0.0
        ),
        project_rate=number(
            data["project_rate"], f"{where}.project_rate", minimum=0.0
        ),
        manpower_step=integer(
            data["manpower_step"], f"{where}.manpower_step", minimum=1
        ),
        manpower_step_rate=number(
            data["manpower_step_rate"],
            f"{where}.manpower_step_rate",
            minimum=0.0,
        ),
        max_inflation=number(
            data["max_inflation"],
            f"{where}.max_inflation",
            minimum=0.0,
            maximum=10.0,
        ),
    )


def _parse_text_section(raw: Any, keys: tuple[str, ...], where: str) -> dict[str, str]:
    data = mapping(raw, where)
    require_keys(data, keys, where)
    unknown = sorted(set(data) - set(keys))
    if unknown:
        raise ValueError(f"{where}: неизвестные поля {', '.join(unknown)}")
    return {key: text(data[key], f"{where}.{key}") for key in keys}


def _parse_effects(raw: Any, where: str, *, target: str) -> dict[str, Any]:
    data = mapping(raw, where)
    effects: dict[str, Any] = {}
    for name, value in data.items():
        if name not in _ALL_EFFECTS:
            raise ValueError(f"{where}: неизвестный эффект «{name}»")
        if target == "self" and name not in _PLAYER_EFFECTS:
            raise ValueError(f"{where}: эффект «{name}» допустим только для враждебного проекта")
        if target == "enemy" and name not in _ENEMY_EFFECTS:
            raise ValueError(f"{where}: эффект «{name}» допустим только для дружественного проекта")
        if name == "manpower_per_turn":
            raw_people = mapping(value, f"{where}.{name}", non_empty=False)
            people: dict[str, int] = {}
            for kind, amount in raw_people.items():
                if kind not in game_rules.MANPOWER_ORDER:
                    raise ValueError(f"{where}.{name}: неизвестное сословие «{kind}»")
                parsed = integer(amount, f"{where}.{name}.{kind}", minimum=0)
                if parsed > 0:
                    people[kind] = parsed
            if not people:
                raise ValueError(f"{where}.{name}: нужен хотя бы один прирост людей > 0")
            effects[name] = people
            continue
        if name not in _NUMERIC_EFFECTS:
            raise ValueError(f"{where}: эффект «{name}» не поддерживается")
        parsed = number(value, f"{where}.{name}", minimum=0.0)
        if parsed <= 0:
            raise ValueError(f"{where}.{name}: эффект должен быть больше 0")
        effects[name] = parsed
    if not effects:
        raise ValueError(f"{where}: нужен хотя бы один эффект")
    return effects


def _validate_effect_caps(effects: Mapping[str, Any], rules: ProjectRules, where: str) -> None:
    for name, value in effects.items():
        cap_key = _EFFECT_CAPS.get(name)
        if cap_key is None or name == "manpower_per_turn":
            continue
        cap = float(getattr(rules, cap_key))
        if float(value) > cap:
            raise ValueError(
                f"{where}.{name}: эффект {value} превышает допустимый максимум {cap}"
            )


def _parse_building(
    raw: Any, where: str, rules: ProjectRules
) -> ProjectBuilding:
    data = mapping(raw, where)
    require_keys(data, _BUILDING_KEYS, where)
    unknown = sorted(set(data) - _BUILDING_KEYS)
    if unknown:
        raise ValueError(f"{where}: неизвестные поля {', '.join(unknown)}")
    target = text(data["target"], f"{where}.target")
    if target not in {"self", "enemy"}:
        raise ValueError(f"{where}.target: ожидается «self» или «enemy»")
    kind = text(data["kind"], f"{where}.kind")
    if kind not in {"building", "action"}:
        raise ValueError(f"{where}.kind: ожидается «building» или «action»")
    money_cost = integer(data["money_cost"], f"{where}.money_cost", minimum=0)
    mana_cost = integer(data["mana_cost"], f"{where}.mana_cost", minimum=0)
    if money_cost == 0 and mana_cost == 0:
        raise ValueError(f"{where}: проект должен покупаться за золото или ману")
    build_turns = integer(
        data["build_turns"],
        f"{where}.build_turns",
        minimum=1,
        maximum=rules.build_turns_max,
    )
    effects = _parse_effects(data["effects"], f"{where}.effects", target=target)
    _validate_effect_caps(effects, rules, f"{where}.effects")
    if target == "enemy" and not any(name in _ENEMY_EFFECTS for name in effects):
        raise ValueError(f"{where}.effects: враждебному проекту нужен эффект против врага")
    return ProjectBuilding(
        key=text(data["key"], f"{where}.key"),
        name=text(data["name"], f"{where}.name"),
        subtitle=text(data["subtitle"], f"{where}.subtitle", allow_empty=True),
        icon=text(data["icon"], f"{where}.icon", allow_empty=True),
        description=text(data["description"], f"{where}.description"),
        target=target,
        kind=kind,
        money_cost=money_cost,
        mana_cost=mana_cost,
        build_turns=build_turns,
        effects=effects,
    )


def _parse_catalog(data: dict[str, Any]) -> ProjectCatalog:
    """Разбирает и проверяет JSON-каталог проектов."""

    mapping(data, "projects")
    require_keys(data, sorted(_TOP_KEYS), "projects")
    unknown = sorted(set(data) - _TOP_KEYS)
    if unknown:
        raise ValueError(f"projects: неизвестные поля {', '.join(unknown)}")
    screen = _parse_screen(data["screen"])
    rules = _parse_rules(data["rules"])
    inflation = _parse_inflation(data["inflation"])
    messages = _parse_text_section(data["messages"], _MESSAGE_KEYS, "projects: messages")
    reasons = _parse_text_section(data["reasons"], _REASON_KEYS, "projects: reasons")

    raw_buildings = mapping(data["buildings"], "projects: buildings")
    buildings: dict[str, ProjectBuilding] = {}
    for key, item in raw_buildings.items():
        if not isinstance(key, str) or not key:
            raise ValueError("projects: ключ проекта должен быть строкой")
        building = _parse_building(item, f"projects: buildings.{key}", rules)
        if building.key != key:
            raise ValueError(
                f"projects: buildings.{key}: поле key «{building.key}» не совпадает с ключом"
            )
        buildings[key] = building

    raw_tabs = sequence(data["tabs"], "projects: tabs")
    tabs: list[ProjectTab] = []
    seen_tabs: list[str] = []
    tab_kinds: dict[str, str] = {}
    for index, raw_tab in enumerate(raw_tabs):
        where = f"projects: tabs[{index}]"
        tab_data = mapping(raw_tab, where)
        require_keys(tab_data, _TAB_KEYS - {"hint"}, where)
        unknown = sorted(set(tab_data) - _TAB_KEYS)
        if unknown:
            raise ValueError(f"{where}: неизвестные поля {', '.join(unknown)}")
        key = text(tab_data["key"], f"{where}.key")
        if key in seen_tabs:
            raise ValueError(f"projects: вкладка «{key}» повторяется")
        kind = text(tab_data["kind"], f"{where}.kind")
        if kind not in {"buildings", "actions", "recruitment"}:
            raise ValueError(
                f"{where}.kind: ожидается «buildings», «actions» или «recruitment»"
            )
        seen_tabs.append(key)
        tab_kinds[key] = kind
        tabs.append(
            ProjectTab(
                key=key,
                title=text(tab_data["title"], f"{where}.title"),
                subtitle=text(tab_data["subtitle"], f"{where}.subtitle", allow_empty=True),
                icon=text(tab_data["icon"], f"{where}.icon", allow_empty=True),
                summary=text(tab_data["summary"], f"{where}.summary", allow_empty=True),
                hint=text(
                    tab_data.get("hint", ""),
                    f"{where}.hint",
                    allow_empty=True,
                ),
                kind=kind,
            )
        )

    raw_groups = sequence(data["groups"], "projects: groups")
    groups: list[ProjectGroup] = []
    assigned: list[str] = []
    for index, raw_group in enumerate(raw_groups):
        where = f"projects: groups[{index}]"
        group_data = mapping(raw_group, where)
        require_keys(group_data, _GROUP_KEYS, where)
        unknown = sorted(set(group_data) - _GROUP_KEYS)
        if unknown:
            raise ValueError(f"{where}: неизвестные поля {', '.join(unknown)}")
        tab_key = text(group_data["tab"], f"{where}.tab")
        if tab_key not in tab_kinds:
            raise ValueError(f"{where}.tab: неизвестное окно «{tab_key}»")
        tab_kind = tab_kinds[tab_key]
        expected_kind = _TAB_PROJECT_KINDS.get(tab_kind)
        if expected_kind is None:
            raise ValueError(
                f"{where}.tab: к вкладке найма нельзя привязать группу проектов"
            )
        keys = string_sequence(group_data["buildings"], f"{where}.buildings")
        for key in keys:
            if key not in buildings:
                raise ValueError(f"{where}: неизвестный проект «{key}»")
            if key in assigned:
                raise ValueError(f"projects: проект «{key}» указан в группах повторно")
            if buildings[key].kind != expected_kind:
                raise ValueError(
                    f"{where}: проект «{key}» вида «{buildings[key].kind}» "
                    f"не подходит к окну «{tab_key}»"
                )
            assigned.append(key)
        groups.append(
            ProjectGroup(
                title=text(group_data["title"], f"{where}.title"),
                description=text(group_data["description"], f"{where}.description"),
                tab=tab_key,
                columns=integer(group_data["columns"], f"{where}.columns", minimum=1, maximum=3),
                buildings=tuple(keys),
            )
        )
    if set(assigned) != set(buildings):
        missing = sorted(set(buildings) - set(assigned))
        raise ValueError(
            f"projects: проекты не распределены по группам: {', '.join(missing)}"
        )

    initial_tab = text(data["initial_tab"], "projects: initial_tab")
    if initial_tab not in seen_tabs:
        raise ValueError(f"projects: initial_tab «{initial_tab}» отсутствует в tabs")
    return ProjectCatalog(
        screen=screen,
        rules=rules,
        inflation=inflation,
        messages=messages,
        reasons=reasons,
        initial_tab=initial_tab,
        tabs=tuple(tabs),
        groups=tuple(groups),
        buildings=buildings,
    )


CATALOG = load_validated(
    "projects",
    DEFAULT_PROJECTS_DATA,
    _parse_catalog,
    fallback_note="Используются встроенные сведения о проектах.",
)
