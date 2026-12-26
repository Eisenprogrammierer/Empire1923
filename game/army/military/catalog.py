"""Военная система Империи: округа, подразделения, академии, RPS и бои.

Все сведения о военных округах, типах подразделений, модификаторах,
академиях, правилах размещения, «камне-ножницах-бумаге» и боях живут в
``configs/military.json``; упакованный снимок ``game/defaults/military.json``
служит безопасным фоллбеком. Модуль не зависит от pygame и состояния партии:
он разбирает схему, а операции принимают объект состояния как аргумент.
"""

from __future__ import annotations

from collections.abc import Iterable, Mapping
from typing import TYPE_CHECKING, Any

from game.army.units import UNITS
from game.core.content import load_packaged, load_validated, render
from game.core.validation import (
    boolean,
    integer,
    mapping,
    number,
    require_keys,
    sequence,
    string_sequence,
    text,
)

if TYPE_CHECKING:
    from game.campaign.state import GameState
from game.army.military.models import (
    AcademyDef,
    BattleRules,
    DistrictDef,
    FormationType,
    MilitaryCatalog,
    MilitaryRules,
    MilitaryTab,
    ModifierRules,
    ReadinessRules,
    StatusDef,
    UnitInstance,
)

DEFAULT_MILITARY_DATA: dict[str, Any] = load_packaged("military")

_TOP_KEYS = frozenset(
    {
        "screen",
        "rules",
        "modifiers",
        "readiness",
        "statuses",
        "rps",
        "placement",
        "districts",
        "formations_order",
        "formations",
        "starting_formations",
        "garrisons",
        "academies_order",
        "academies",
        "adjacency",
        "battle",
        "messages",
    }
)
_SCREEN_TEXT_KEYS = (
    "header",
    "subtitle",
    "state_hint",
    "scroll_hint",
    "no_game",
    "district_title",
    "available_title",
    "formations_title",
    "composition_title",
    "types_title",
    "cost_label",
    "personnel_label",
    "power_label",
    "status_label",
    "modifiers_label",
    "no_formations",
    "no_available",
    "no_district",
    "select_type",
    "academies_title",
    "academy_pool",
    "academy_open_label",
    "academy_active_label",
    "academy_open_format",
    "academy_cycle_format",
    "academy_closed_format",
    "academy_upkeep_format",
    "move_label",
    "assign_officer_label",
    "assign_general_label",
    "create_label",
    "create_cost_format",
    "scale_label",
    "district_hint",
    "free_units_format",
    "no_modifiers",
    "formation_line_format",
    "status_line_format",
    "selected_units_label",
    "academy_owned_bonus",
    "battle_title",
    "battle_hint",
    "attack_button",
    "attack_target_format",
    "no_attack_target",
    "composition_sex_format",
    "composition_age_format",
    "share_format",
    "share_separator",
    "profile_format",
    "shares_title",
    "shares_step_label",
    "shares_step_placeholder",
    "shares_preset_sex_label",
    "shares_preset_age_label",
    "share_decrease_label",
    "share_increase_label",
    "composition_base_only",
)
_RULE_KEYS = (
    "squad_staff_size",
    "starting_age",
    "starting_battles",
    "default_district",
    "unknown_district_name",
    "unknown_district_description",
    "max_name_number",
    "formation_name_format",
    "redeploy_money_cost",
    "redeploy_mana_cost",
)
_MODIFIER_KEYS = (
    "order",
    "recruit_max_age",
    "nco_min_age",
    "officer_battles_more_than",
    "general_battles_more_than",
    "labels",
    "descriptions",
    "multipliers",
)
_READINESS_KEYS = frozenset(
    {
        "noncombatant",
        "civilian",
        "militia",
        "recruit",
        "cadre",
        "soldier",
        "warrior",
    }
)
_READINESS_FIELDS = (
    "order",
    "labels",
    "descriptions",
    "weights",
    "army_weight",
    "graduate_weight",
    "battle_weight",
    "warrior_battles_more_than",
)
_FORMATION_KEYS = frozenset(
    {
        "name",
        "description",
        "icon",
        "domain",
        "base",
        "child_type",
        "optimal_min",
        "optimal_max",
        "max_soldiers_per_nco",
        "money_cost",
        "mana_cost",
    }
)
_ACADEMY_KEYS = frozenset(
    {
        "name",
        "description",
        "icon",
        "province",
        "domain",
        "money_cost",
        "mana_cost",
        "upkeep",
        "cycle_turns",
        "officers_per_cycle",
        "generals_per_cycle",
    }
)
_BATTLE_REASON_KEYS = (
    "unknown_province",
    "unknown_formation",
    "unknown_district",
    "not_yours",
    "not_adjacent",
    "same_district",
    "no_attacker",
    "no_defender",
    "not_enough_gold",
    "not_enough_mana",
    "empty_selection",
    "unavailable_unit",
    "wrong_domain",
    "wrong_child",
    "already_assigned",
    "unknown_academy",
    "academy_active",
    "academy_province_missing",
    "no_graduates",
    "no_promotion_target",
    "placement_forbidden",
    "no_valid_district",
    "defender_cannot_attack",
    "wrong_district",
    "move_child_forbidden",
    "invalid_composition",
    "composition_mismatch",
)
_BATTLE_MESSAGE_KEYS = ("won", "lost", "unit_battle_line")
_PLACEMENT_REASON_KEYS = ("land", "small_ship", "capital_ship", "aircraft")
_MESSAGE_KEYS = (
    "formation_created",
    "academy_opened",
    "academy_graduates",
    "officer_assigned",
    "general_assigned",
    "formation_disbanded",
    "formation_moved",
    "academy_upkeep_turn",
)
_DOMAINS = frozenset({"land", "sea", "air"})
_PLACEMENT_KINDS = frozenset({"land", "small_ship", "capital_ship", "aircraft"})
# Названия статусов укомплектованности, которые использует логика.
_STATUS_KEYS = ("insufficient", "optimal", "excess")


def _text_map(raw: Any, keys: Iterable[str], where: str) -> dict[str, str]:
    data = mapping(raw, where)
    values: dict[str, str] = {}
    for key in keys:
        if key not in data:
            raise ValueError(f"{where}: нет поля {key}")
        values[key] = text(data[key], f"{where}.{key}")
    return values


def _parse_screen(raw: Any) -> tuple[dict[str, str], tuple[MilitaryTab, ...], str]:
    data = mapping(raw, "military: screen")
    allowed = set(_SCREEN_TEXT_KEYS) | {"tabs", "initial_tab"}
    unknown = sorted(set(data) - allowed)
    if unknown:
        raise ValueError(f"military: screen: неизвестные поля {', '.join(unknown)}")
    texts: dict[str, str] = {}
    for key in _SCREEN_TEXT_KEYS:
        if key not in data:
            raise ValueError(f"military: screen: нет поля {key}")
        texts[key] = text(data[key], f"military: screen.{key}")
    raw_tabs = sequence(data.get("tabs"), "military: screen.tabs")
    tabs: list[MilitaryTab] = []
    seen: set[str] = set()
    for index, raw_tab in enumerate(raw_tabs):
        where = f"military: screen.tabs[{index}]"
        tab_data = mapping(raw_tab, where)
        require_keys(tab_data, ("key", "title", "icon"), where)
        unknown_tab = sorted(set(tab_data) - {"key", "title", "icon"})
        if unknown_tab:
            raise ValueError(f"{where}: неизвестные поля {', '.join(unknown_tab)}")
        key = text(tab_data["key"], f"{where}.key")
        if key in seen:
            raise ValueError(f"military: вкладка «{key}» повторяется")
        seen.add(key)
        tabs.append(
            MilitaryTab(
                key=key,
                title=text(tab_data["title"], f"{where}.title"),
                icon=text(tab_data["icon"], f"{where}.icon"),
            )
        )
    initial = text(data.get("initial_tab"), "military: screen.initial_tab")
    if initial not in seen:
        raise ValueError(f"military: screen.initial_tab «{initial}» отсутствует")
    return texts, tuple(tabs), initial


def _parse_rules(raw: Any) -> MilitaryRules:
    data = mapping(raw, "military: rules")
    unknown = sorted(set(data) - set(_RULE_KEYS))
    if unknown:
        raise ValueError(f"military: rules: неизвестные поля {', '.join(unknown)}")
    require_keys(data, _RULE_KEYS, "military: rules")
    max_name = integer(
        data["max_name_number"], "military: rules.max_name_number", minimum=1
    )
    return MilitaryRules(
        squad_staff_size=integer(
            data["squad_staff_size"],
            "military: rules.squad_staff_size",
            minimum=1,
        ),
        starting_age=integer(
            data["starting_age"], "military: rules.starting_age", minimum=0
        ),
        starting_battles=integer(
            data["starting_battles"],
            "military: rules.starting_battles",
            minimum=0,
        ),
        default_district=text(
            data["default_district"], "military: rules.default_district"
        ),
        unknown_district_name=text(
            data["unknown_district_name"],
            "military: rules.unknown_district_name",
        ),
        unknown_district_description=text(
            data["unknown_district_description"],
            "military: rules.unknown_district_description",
        ),
        max_name_number=max_name,
        formation_name_format=text(
            data["formation_name_format"],
            "military: rules.formation_name_format",
        ),
        redeploy_money_cost=integer(
            data["redeploy_money_cost"],
            "military: rules.redeploy_money_cost",
            minimum=0,
        ),
        redeploy_mana_cost=integer(
            data["redeploy_mana_cost"],
            "military: rules.redeploy_mana_cost",
            minimum=0,
        ),
    )


def _parse_modifiers(raw: Any) -> ModifierRules:
    data = mapping(raw, "military: modifiers")
    unknown = sorted(set(data) - set(_MODIFIER_KEYS))
    if unknown:
        raise ValueError(
            f"military: modifiers: неизвестные поля {', '.join(unknown)}"
        )
    require_keys(data, _MODIFIER_KEYS, "military: modifiers")
    order = string_sequence(data["order"], "military: modifiers.order")
    if len(order) != len(set(order)):
        raise ValueError("military: modifiers.order: повторы званий")
    if len(order) < 5:
        raise ValueError("military: modifiers.order: нужно пять званий")
    labels = _text_map(data["labels"], order, "military: modifiers.labels")
    descriptions = _text_map(
        data["descriptions"], order, "military: modifiers.descriptions"
    )
    raw_multipliers = mapping(data["multipliers"], "military: modifiers.multipliers")
    if set(raw_multipliers) != set(order):
        raise ValueError("military: modifiers.multipliers: ключи не совпадают с order")
    multipliers = {
        name: number(
            raw_multipliers[name],
            f"military: modifiers.multipliers.{name}",
            minimum=0.01,
        )
        for name in order
    }
    recruit_max_age = integer(
        data["recruit_max_age"], "military: modifiers.recruit_max_age", minimum=0
    )
    nco_min_age = integer(
        data["nco_min_age"], "military: modifiers.nco_min_age", minimum=0
    )
    officer_battles = integer(
        data["officer_battles_more_than"],
        "military: modifiers.officer_battles_more_than",
        minimum=0,
    )
    general_battles = integer(
        data["general_battles_more_than"],
        "military: modifiers.general_battles_more_than",
        minimum=0,
    )
    if nco_min_age <= recruit_max_age:
        raise ValueError(
            "military: modifiers.nco_min_age должен быть больше recruit_max_age"
        )
    if officer_battles < 0 or general_battles <= officer_battles:
        raise ValueError(
            "military: modifiers.general_battles_more_than должен быть больше "
            "officer_battles_more_than"
        )
    return ModifierRules(
        order=tuple(order),
        recruit_max_age=recruit_max_age,
        nco_min_age=nco_min_age,
        officer_battles_more_than=officer_battles,
        general_battles_more_than=general_battles,
        labels=labels,
        descriptions=descriptions,
        multipliers=multipliers,
    )


def _parse_readiness(raw: Any) -> ReadinessRules:
    data = mapping(raw, "military: readiness")
    unknown = sorted(set(data) - set(_READINESS_FIELDS))
    if unknown:
        raise ValueError(
            f"military: readiness: неизвестные поля {', '.join(unknown)}"
        )
    require_keys(data, _READINESS_FIELDS, "military: readiness")
    order = tuple(
        string_sequence(data["order"], "military: readiness.order")
    )
    if len(order) != len(set(order)) or set(order) != _READINESS_KEYS:
        raise ValueError(
            "military: readiness.order: нужно семь категорий боеготовности"
        )
    labels = _text_map(data["labels"], order, "military: readiness.labels")
    descriptions = _text_map(
        data["descriptions"], order, "military: readiness.descriptions"
    )
    weight_keys = [key for key in order if key != "noncombatant"]
    weights_raw = mapping(data["weights"], "military: readiness.weights")
    if set(weights_raw) != set(weight_keys):
        raise ValueError(
            "military: readiness.weights: ключи должны совпадать с order "
            "без noncombatant"
        )
    weights = {
        key: number(
            weights_raw[key],
            f"military: readiness.weights.{key}",
            minimum=0.0,
        )
        for key in weight_keys
    }
    total = sum(weights.values())
    if abs(total - 1.0) > 1e-6:
        raise ValueError(
            f"military: readiness.weights: сумма должна быть 1.0, а не {total}"
        )
    return ReadinessRules(
        order=order,
        labels=labels,
        descriptions=descriptions,
        weights=weights,
        army_weight=number(
            data["army_weight"], "military: readiness.army_weight", minimum=0.0
        ),
        graduate_weight=number(
            data["graduate_weight"],
            "military: readiness.graduate_weight",
            minimum=0.0,
        ),
        battle_weight=number(
            data["battle_weight"],
            "military: readiness.battle_weight",
            minimum=0.0,
        ),
        warrior_battles_more_than=integer(
            data["warrior_battles_more_than"],
            "military: readiness.warrior_battles_more_than",
            minimum=1,
        ),
    )


def _parse_statuses(raw: Any) -> dict[str, StatusDef]:
    data = mapping(raw, "military: statuses")
    statuses: dict[str, StatusDef] = {}
    for key in _STATUS_KEYS:
        if key not in data:
            raise ValueError(f"military: statuses: нет статуса {key}")
    for key, item in data.items():
        where = f"military: statuses.{key}"
        item_data = mapping(item, where)
        require_keys(item_data, ("label", "description", "multiplier"), where)
        unknown = sorted(
            set(item_data) - {"label", "description", "multiplier"}
        )
        if unknown:
            raise ValueError(f"{where}: неизвестные поля {', '.join(unknown)}")
        statuses[key] = StatusDef(
            label=text(item_data["label"], f"{where}.label"),
            description=text(item_data["description"], f"{where}.description"),
            multiplier=number(
                item_data["multiplier"], f"{where}.multiplier", minimum=0.01
            ),
        )
    return statuses


def _parse_placement(raw: Any) -> dict[str, list[str]]:
    data = mapping(raw, "military: placement")
    keys = (
        "land",
        "small_ship",
        "capital_ship",
        "aircraft_land",
        "aircraft_water",
        "aircraft_carriers",
    )
    require_keys(data, keys, "military: placement")
    result: dict[str, list[str]] = {}
    for key in keys:
        result[key] = string_sequence(
            data[key], f"military: placement.{key}"
        )
    return result


def _parse_districts(raw: Any) -> dict[str, DistrictDef]:
    items = sequence(raw, "military: districts")
    districts: dict[str, DistrictDef] = {}
    for index, item in enumerate(items):
        where = f"military: districts[{index}]"
        data = mapping(item, where)
        require_keys(data, ("province", "name", "description"), where)
        unknown = sorted(set(data) - {"province", "name", "description"})
        if unknown:
            raise ValueError(f"{where}: неизвестные поля {', '.join(unknown)}")
        province = text(data["province"], f"{where}.province")
        if province in districts:
            raise ValueError(f"military: округ «{province}» повторяется")
        districts[province] = DistrictDef(
            province=province,
            name=text(data["name"], f"{where}.name"),
            description=text(data["description"], f"{where}.description"),
        )
    return districts


def _parse_formations(
    raw: Any, raw_order: Any
) -> tuple[tuple[str, ...], dict[str, FormationType]]:
    order = string_sequence(raw_order, "military: formations_order")
    if len(order) != len(set(order)):
        raise ValueError("military: formations_order: повторы типов")
    data = mapping(raw, "military: formations")
    if set(data) != set(order):
        raise ValueError(
            "military: formations должны точно совпадать с formations_order"
        )
    formations: dict[str, FormationType] = {}
    for key in order:
        where = f"military: formations.{key}"
        item = mapping(data[key], where)
        unknown = sorted(set(item) - _FORMATION_KEYS)
        if unknown:
            raise ValueError(f"{where}: неизвестные поля {', '.join(unknown)}")
        require_keys(item, _FORMATION_KEYS, where)
        domain = text(item["domain"], f"{where}.domain")
        if domain not in _DOMAINS:
            raise ValueError(f"{where}.domain: неизвестный домен «{domain}»")
        base = boolean(item["base"], f"{where}.base")
        child_type = text(
            item["child_type"], f"{where}.child_type", allow_empty=True
        )
        if base and child_type:
            raise ValueError(f"{where}: базовое подразделение не имеет child_type")
        if not base and not child_type:
            raise ValueError(f"{where}: составному подразделению нужен child_type")
        optimal_min = integer(
            item["optimal_min"], f"{where}.optimal_min", minimum=1
        )
        optimal_max = integer(
            item["optimal_max"], f"{where}.optimal_max", minimum=optimal_min
        )
        money_cost = integer(
            item["money_cost"], f"{where}.money_cost", minimum=0
        )
        mana_cost = integer(item["mana_cost"], f"{where}.mana_cost", minimum=0)
        if money_cost == 0 and mana_cost == 0:
            raise ValueError(
                f"{where}: подразделение должно быть платным (золото или мана)"
            )
        formations[key] = FormationType(
            key=key,
            name=text(item["name"], f"{where}.name"),
            description=text(item["description"], f"{where}.description"),
            icon=text(item["icon"], f"{where}.icon"),
            domain=domain,
            base=base,
            child_type=child_type,
            optimal_min=optimal_min,
            optimal_max=optimal_max,
            max_soldiers_per_nco=integer(
                item["max_soldiers_per_nco"],
                f"{where}.max_soldiers_per_nco",
                minimum=0,
            ),
            money_cost=money_cost,
            mana_cost=mana_cost,
        )
    for key, formation in formations.items():
        if formation.base:
            continue
        if formation.child_type not in formations:
            raise ValueError(
                f"military: formations.{key}.child_type «{formation.child_type}» "
                "не найден"
            )
        if formation.child_type == key:
            raise ValueError(f"military: formations.{key}: циклическая иерархия")
        seen = {key}
        current = formation.child_type
        while current:
            if current in seen:
                raise ValueError(f"military: formations.{key}: циклическая иерархия")
            seen.add(current)
            child = formations.get(current)
            if child is None:
                raise ValueError(
                    f"military: formations.{key}: неизвестный дочерний тип «{current}»"
                )
            current = child.child_type
            if not current:
                break
    return tuple(order), formations


def _parse_formation_specs(
    raw: Any, where: str, formations: Mapping[str, FormationType]
) -> tuple[dict[str, Any], ...]:
    items = sequence(raw, where)
    specs: list[dict[str, Any]] = []
    for index, item in enumerate(items):
        loc = f"{where}[{index}]"
        data = mapping(item, loc)
        require_keys(data, ("type", "province", "name", "units"), loc)
        unknown = sorted(set(data) - {"type", "province", "name", "units"})
        if unknown:
            raise ValueError(f"{loc}: неизвестные поля {', '.join(unknown)}")
        formation_type = text(data["type"], f"{loc}.type")
        if formation_type not in formations:
            raise ValueError(f"{loc}.type: неизвестный тип «{formation_type}»")
        units_data = mapping(data["units"], f"{loc}.units")
        units: dict[str, int] = {}
        for unit_key, amount in units_data.items():
            if unit_key not in UNITS:
                raise ValueError(f"{loc}.units: неизвестная единица «{unit_key}»")
            units[unit_key] = integer(
                amount, f"{loc}.units.{unit_key}", minimum=1
            )
        specs.append(
            {
                "type": formation_type,
                "province": text(data["province"], f"{loc}.province"),
                "name": text(data["name"], f"{loc}.name"),
                "units": units,
            }
        )
    return tuple(specs)


def _parse_academies(
    raw: Any, raw_order: Any
) -> tuple[tuple[str, ...], dict[str, AcademyDef]]:
    order = string_sequence(raw_order, "military: academies_order")
    if len(order) != len(set(order)):
        raise ValueError("military: academies_order: повторы академий")
    data = mapping(raw, "military: academies")
    if set(data) != set(order):
        raise ValueError(
            "military: academies должны точно совпадать с academies_order"
        )
    academies: dict[str, AcademyDef] = {}
    for key in order:
        where = f"military: academies.{key}"
        item = mapping(data[key], where)
        unknown = sorted(set(item) - _ACADEMY_KEYS)
        if unknown:
            raise ValueError(f"{where}: неизвестные поля {', '.join(unknown)}")
        require_keys(item, _ACADEMY_KEYS, where)
        domain = text(item["domain"], f"{where}.domain")
        if domain not in _DOMAINS:
            raise ValueError(f"{where}.domain: неизвестный домен «{domain}»")
        money_cost = integer(
            item["money_cost"], f"{where}.money_cost", minimum=0
        )
        mana_cost = integer(item["mana_cost"], f"{where}.mana_cost", minimum=0)
        if money_cost == 0 and mana_cost == 0:
            raise ValueError(
                f"{where}: академия должна быть платной (золото или мана)"
            )
        officers = integer(
            item["officers_per_cycle"],
            f"{where}.officers_per_cycle",
            minimum=0,
        )
        generals = integer(
            item["generals_per_cycle"],
            f"{where}.generals_per_cycle",
            minimum=0,
        )
        if officers == 0 and generals == 0:
            raise ValueError(f"{where}: академия должна выпускать офицеров")
        academies[key] = AcademyDef(
            key=key,
            name=text(item["name"], f"{where}.name"),
            description=text(item["description"], f"{where}.description"),
            icon=text(item["icon"], f"{where}.icon"),
            province=text(item["province"], f"{where}.province"),
            domain=domain,
            money_cost=money_cost,
            mana_cost=mana_cost,
            upkeep=integer(item["upkeep"], f"{where}.upkeep", minimum=0),
            cycle_turns=integer(
                item["cycle_turns"], f"{where}.cycle_turns", minimum=1
            ),
            officers_per_cycle=officers,
            generals_per_cycle=generals,
        )
    return tuple(order), academies


def _parse_adjacency(raw: Any) -> dict[str, tuple[str, ...]]:
    data = mapping(raw, "military: adjacency")
    result: dict[str, tuple[str, ...]] = {}
    for key, value in data.items():
        result[str(key)] = tuple(
            string_sequence(
                value, f"military: adjacency.{key}", non_empty=False
            )
        )
    return result


def _parse_battle(raw: Any) -> BattleRules:
    data = mapping(raw, "military: battle")
    allowed = {
        "attack_weight",
        "defense_weight",
        "terrain_defense",
        "winner_loss_ratio",
        "loser_loss_ratio",
        "messages",
        "reasons",
        "placement_reasons",
        "battle_rule_note",
    }
    unknown = sorted(set(data) - allowed)
    if unknown:
        raise ValueError(f"military: battle: неизвестные поля {', '.join(unknown)}")
    require_keys(data, allowed, "military: battle")
    terrain_raw = mapping(data["terrain_defense"], "military: battle.terrain_defense")
    terrain_defense = {
        str(key): number(value, f"military: battle.terrain_defense.{key}", minimum=0.0)
        for key, value in terrain_raw.items()
    }
    messages = _text_map(
        data["messages"], _BATTLE_MESSAGE_KEYS, "military: battle.messages"
    )
    reasons = _text_map(
        data["reasons"], _BATTLE_REASON_KEYS, "military: battle.reasons"
    )
    placement_reasons = _text_map(
        data["placement_reasons"],
        _PLACEMENT_REASON_KEYS,
        "military: battle.placement_reasons",
    )
    return BattleRules(
        attack_weight=number(
            data["attack_weight"], "military: battle.attack_weight", minimum=0.01
        ),
        defense_weight=number(
            data["defense_weight"], "military: battle.defense_weight", minimum=0.01
        ),
        terrain_defense=terrain_defense,
        winner_loss_ratio=number(
            data["winner_loss_ratio"],
            "military: battle.winner_loss_ratio",
            minimum=0.0,
            maximum=1.0,
        ),
        loser_loss_ratio=number(
            data["loser_loss_ratio"],
            "military: battle.loser_loss_ratio",
            minimum=0.0,
            maximum=1.0,
        ),
        messages=messages,
        reasons=reasons,
        placement_reasons=placement_reasons,
        battle_rule_note=text(
            data["battle_rule_note"], "military: battle.battle_rule_note"
        ),
    )


def _parse_catalog(data: dict[str, Any]) -> MilitaryCatalog:
    raw = mapping(data, "military")
    unknown = sorted(set(raw) - _TOP_KEYS)
    if unknown:
        raise ValueError(f"military: неизвестные поля {', '.join(unknown)}")
    if "battle" not in raw:
        raise ValueError("military: нет раздела battle")
    screen, tabs, initial_tab = _parse_screen(raw["screen"])
    rules = _parse_rules(raw["rules"])
    modifiers = _parse_modifiers(raw["modifiers"])
    readiness = _parse_readiness(raw["readiness"])
    statuses = _parse_statuses(raw["statuses"])
    rps_raw = mapping(raw["rps"], "military: rps")
    require_keys(
        rps_raw,
        (
            "classes",
            "advantage_multiplier",
            "weakness_multiplier",
            "neutral_multiplier",
        ),
        "military: rps",
    )
    rps_classes = _text_map(
        rps_raw["classes"],
        mapping(rps_raw["classes"], "military: rps.classes").keys(),
        "military: rps.classes",
    )
    placement = _parse_placement(raw["placement"])
    districts = _parse_districts(raw["districts"])
    formations_order, formations = _parse_formations(
        raw["formations"], raw["formations_order"]
    )
    academies_order, academies = _parse_academies(
        raw["academies"], raw["academies_order"]
    )
    adjacency = _parse_adjacency(raw["adjacency"])
    starting = _parse_formation_specs(
        raw["starting_formations"], "military: starting_formations", formations
    )
    garrisons = _parse_formation_specs(
        raw["garrisons"], "military: garrisons", formations
    )
    battle = _parse_battle(raw["battle"])
    messages = _text_map(raw["messages"], _MESSAGE_KEYS, "military: messages")
    return MilitaryCatalog(
        screen=screen,
        tabs=tabs,
        initial_tab=initial_tab,
        rules=rules,
        modifiers=modifiers,
        readiness=readiness,
        statuses=statuses,
        rps_classes=rps_classes,
        advantage_multiplier=number(
            rps_raw["advantage_multiplier"],
            "military: rps.advantage_multiplier",
            minimum=0.01,
        ),
        weakness_multiplier=number(
            rps_raw["weakness_multiplier"],
            "military: rps.weakness_multiplier",
            minimum=0.01,
        ),
        neutral_multiplier=number(
            rps_raw["neutral_multiplier"],
            "military: rps.neutral_multiplier",
            minimum=0.01,
        ),
        placement=placement,
        districts=districts,
        formations_order=formations_order,
        formations=formations,
        academies_order=academies_order,
        academies=academies,
        starting_formations=starting,
        garrisons=garrisons,
        adjacency=adjacency,
        battle=battle,
        messages=messages,
    )


CATALOG: MilitaryCatalog = load_validated(
    "military",
    DEFAULT_MILITARY_DATA,
    _parse_catalog,
    fallback_note="Используются встроенные сведения о военной системе.",
)


# --------------------------------------------------------------- справочники


def district_def(state: GameState | None, key: str) -> DistrictDef:
    """Описание военного округа; для новых провинций — безопасный фоллбек."""

    found = CATALOG.districts.get(key)
    if found is not None:
        return found
    province = state.get_province(key) if state is not None else None
    name = province.name if province is not None else key
    return DistrictDef(
        province=key,
        name=render(CATALOG.rules.unknown_district_name, province=name),
        description=render(
            CATALOG.rules.unknown_district_description, province=name
        ),
    )


def district_name(state: GameState | None, key: str) -> str:
    """Название военного округа для интерфейса и сообщений."""

    return district_def(state, key).name


def modifier_for(instance: UnitInstance) -> str:
    """Звание/модификатор бойца по возрасту, боям и академии."""

    rules = CATALOG.modifiers
    recruit, soldier, nco, officer, general = rules.order[:5]
    if instance.academy >= 2:
        return general
    if instance.academy == 1:
        if instance.battles > rules.general_battles_more_than:
            return general
        return officer
    if instance.age >= rules.nco_min_age:
        if instance.battles > rules.general_battles_more_than:
            return general
        if instance.battles > rules.officer_battles_more_than:
            return officer
        return nco
    if instance.age > rules.recruit_max_age:
        return soldier
    return recruit


def modifier_label(key: str) -> str:
    """Человекочитаемое название звания."""

    return CATALOG.modifiers.labels.get(key, key)


def modifier_multiplier(instance: UnitInstance) -> float:
    """Множитель боевой силы бойца по его званию."""

    return CATALOG.modifiers.multipliers.get(modifier_for(instance), 1.0)


def status_def(key: str) -> StatusDef:
    """Статус укомплектованности по ключу."""

    return CATALOG.statuses.get(key, CATALOG.statuses[_STATUS_KEYS[1]])

