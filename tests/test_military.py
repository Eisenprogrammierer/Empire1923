"""Военная система: округа, конструктор 13 типов, академии, RPS и бои."""

from __future__ import annotations

import copy

import pygame
import pytest
from game.military import CATALOG, Formation, UnitInstance
from game.saves import SAVE_PHASES
from game.state import GameState
from game.units import UNITS

from game import assets, military


def _next_id(state: GameState) -> int:
    return max((item.id for item in state.unit_instances), default=0) + 1


def _unit(
    state: GameState,
    unit_key: str,
    district: str,
    *,
    owner: str = "player",
    age: int = 3,
    battles: int = 0,
    academy: int = 0,
    formation_id: str = "",
) -> UnitInstance:
    instance = UnitInstance(
        id=_next_id(state),
        unit_key=unit_key,
        owner=owner,
        district=district,
        age=age,
        battles=battles,
        academy=academy,
        formation_id=formation_id,
    )
    state.unit_instances.append(instance)
    return instance


def _formation(
    state: GameState,
    formation_type: str,
    district: str,
    *,
    owner: str = "player",
    units: list[UnitInstance] | None = None,
    children: list[Formation] | None = None,
    name: str = "Тестовое подразделение",
) -> Formation:
    used = {item.id for item in state.formations}
    number = len(state.formations) + 1
    while f"test{number}" in used:
        number += 1
    formation = Formation(
        id=f"test{number}",
        type=formation_type,
        name=name,
        owner=owner,
        district=district,
        unit_ids=[item.id for item in units or []],
        child_ids=[item.id for item in children or []],
    )
    for item in units or []:
        item.formation_id = formation.id
    for child in children or []:
        child.parent_id = formation.id
    state.formations.append(formation)
    return formation


def _empty_state() -> GameState:
    state = GameState()
    state.unit_instances = []
    state.formations = []
    state.battles = []
    return state


def _squad_state(*specs: tuple[int, int, int]) -> tuple[GameState, Formation]:
    state = _empty_state()
    units = [
        _unit(
            state,
            "infantry",
            "golden_harbor",
            age=age,
            battles=battles,
            academy=academy,
        )
        for age, battles, academy in specs
    ]
    return state, _formation(state, "squad", "golden_harbor", units=units)


# --------------------------------------------------------------------- контент


def test_military_catalog_has_thirteen_paid_types_and_three_academies():
    assert len(CATALOG.formations) == 13
    assert len(CATALOG.formations_order) == 13
    assert set(CATALOG.formations_order) == {
        "squad",
        "platoon",
        "company",
        "battalion",
        "regiment",
        "brigade",
        "division",
        "corps",
        "army",
        "naval_squadron",
        "naval_fleet",
        "air_squadron",
        "air_fleet",
    }
    assert len(CATALOG.academies) == 3
    assert len(CATALOG.districts) == 18
    for key in CATALOG.formations_order:
        definition = CATALOG.formations[key]
        assert definition.money_cost > 0 or definition.mana_cost > 0, key
        assert assets.icon(definition.icon) is not None, (key, definition.icon)
        assert definition.description.strip()
    for key in CATALOG.academies_order:
        academy = CATALOG.academies[key]
        assert academy.money_cost > 0 or academy.mana_cost > 0, key
        assert assets.icon(academy.icon) is not None, (key, academy.icon)
        assert academy.cycle_turns >= 1
        assert academy.officers_per_cycle + academy.generals_per_cycle > 0
    for key in ("header", "no_game", "create_label", "move_label"):
        assert CATALOG.screen[key].strip(), key


def test_unit_rps_fields_are_complete_and_valid():
    classes = set(CATALOG.rps_classes)
    for key, unit in UNITS.items():
        assert unit.domain in {"land", "sea", "air"}, key
        assert unit.placement in {
            "land",
            "small_ship",
            "capital_ship",
            "aircraft",
        }, key
        assert unit.unit_class in classes, key
        assert unit.attack >= 0 and unit.defense >= 0, key
        assert unit.advantage in classes, key
        assert unit.weakness in classes, key
        assert unit.advantage != unit.weakness, key
        assert unit.specificity.strip(), key


def test_rps_multipliers_use_advantage_weakness_and_neutral():
    attacker = next(unit for unit in UNITS.values() if unit.advantage)
    advantaged = next(
        unit for unit in UNITS.values() if unit.unit_class == attacker.advantage
    )
    weak = next(
        unit for unit in UNITS.values() if unit.unit_class == attacker.weakness
    )
    neutral = next(
        unit
        for unit in UNITS.values()
        if unit.unit_class not in {attacker.advantage, attacker.weakness}
    )
    assert military.rps_multiplier(attacker, advantaged) == pytest.approx(
        CATALOG.advantage_multiplier
    )
    assert military.rps_multiplier(attacker, weak) == pytest.approx(
        CATALOG.weakness_multiplier
    )
    assert military.rps_multiplier(attacker, neutral) == pytest.approx(
        CATALOG.neutral_multiplier
    )


def test_parser_rejects_free_formations_and_academies():
    free_formation = copy.deepcopy(military.DEFAULT_MILITARY_DATA)
    free_formation["formations"]["squad"]["money_cost"] = 0
    free_formation["formations"]["squad"]["mana_cost"] = 0
    with pytest.raises(ValueError, match="платным"):
        military._parse_catalog(free_formation)

    free_academy = copy.deepcopy(military.DEFAULT_MILITARY_DATA)
    free_academy["academies"]["imperial_academy"]["money_cost"] = 0
    free_academy["academies"]["imperial_academy"]["mana_cost"] = 0
    with pytest.raises(ValueError, match="платной"):
        military._parse_catalog(free_academy)


def test_new_military_content_parses_from_json_only():
    data = copy.deepcopy(military.DEFAULT_MILITARY_DATA)
    data["formations"]["test_militia"] = {
        "name": "Ополчение",
        "description": "Новое подразделение из JSON.",
        "icon": "delapouite/barracks",
        "domain": "land",
        "base": True,
        "child_type": "",
        "optimal_min": 4,
        "optimal_max": 7,
        "max_soldiers_per_nco": 5,
        "money_cost": 15,
        "mana_cost": 0,
    }
    data["formations_order"].append("test_militia")
    data["academies"]["test_school"] = {
        "name": "Тестовая академия",
        "description": "Академия из JSON.",
        "icon": "delapouite/black-book",
        "province": "golden_harbor",
        "domain": "land",
        "money_cost": 100,
        "mana_cost": 0,
        "upkeep": 5,
        "cycle_turns": 2,
        "officers_per_cycle": 1,
        "generals_per_cycle": 0,
    }
    data["academies_order"].append("test_school")

    catalog = military._parse_catalog(data)
    assert catalog.formations["test_militia"].money_cost == 15
    assert catalog.formations["test_militia"].name == "Ополчение"
    assert catalog.academies["test_school"].cycle_turns == 2


# ------------------------------------------------------------------ состояние


def test_initial_state_seeds_districts_formations_and_keeps_economy():
    state = GameState()
    assert state.military_seeded is True
    assert state.funding_upkeep() == 91
    assert state.army_upkeep() == 25
    assert state.gross_expenses() == 116
    assert state.total_expenses() == 99
    # Стартовые дебаффы фракций снижают силу армии (×0.97) и прирост маны (−2).
    assert state.army_power() == 69
    assert state.mana_regen() == 16

    player_formations = [
        formation for formation in state.formations if formation.owner == "player"
    ]
    assert len(player_formations) == 1
    start = player_formations[0]
    assert start.type == "squad"
    assert start.district == "golden_harbor"
    assert len(military.formation_units(state, start)) == 5
    assert military.formation_status(state, start) == "optimal"

    enemy_formations = [
        formation for formation in state.formations if formation.owner != "player"
    ]
    assert len(enemy_formations) == 11
    for formation in enemy_formations:
        province = state.get_province(formation.district)
        assert province is not None
        assert formation.owner == province.owner
        assert not province.is_player

    assert state.officer_pool == {"officer": 0, "general": 0}
    for key in CATALOG.academies_order:
        assert state.academies[key] == {"active": False, "turns_left": 0}
    assert state.academy_upkeep() == 0

    restored = GameState.from_dict(state.to_dict())
    assert restored.to_dict() == state.to_dict()


def test_placement_invariants_and_recruitment():
    state = GameState()
    # Малые корабли — только река/озеро/побережье.
    assert military.unit_placement_allowed(state, "torpedo_boats", "silver_ford")
    assert military.unit_placement_allowed(state, "torpedo_boats", "lake_land")
    assert not military.unit_placement_allowed(
        state, "torpedo_boats", "golden_harbor"
    )
    assert not military.unit_placement_allowed(state, "torpedo_boats", "stone_march")
    # Большие корабли и субмарины — только побережье/море/океан.
    assert military.unit_placement_allowed(state, "battleship", "roman_heartland")
    assert military.unit_placement_allowed(state, "submarine", "midnight_woods")
    assert not military.unit_placement_allowed(state, "battleship", "silver_ford")
    assert not military.unit_placement_allowed(state, "submarine", "lake_land")
    assert not military.unit_placement_allowed(state, "carrier", "silver_ford")
    # Авиация — на суше; на воде только при наличии авианосца.
    assert military.unit_placement_allowed(state, "air", "golden_harbor")
    assert not military.unit_placement_allowed(state, "air", "silver_ford")
    _unit(state, "carrier", "silver_ford", age=3)
    assert military.unit_placement_allowed(state, "air", "silver_ford")

    # Найм большой корабля без подходящего округа игрока запрещён.
    money = state.metrics.money
    ok, message = state.recruit("battleship")
    assert not ok
    assert "округа" in message
    assert state.metrics.money == money
    assert state.army.get("battleship", 0) == 0
    assert not any(
        item.unit_key == "battleship" for item in state.unit_instances
    )

    # Малый корабль попадает в подходящий речной округ, авиация — на сушу.
    money = state.metrics.money
    ok, _message = state.recruit("torpedo_boats")
    assert ok
    assert state.metrics.money == money - UNITS["torpedo_boats"].money_cost
    ships = [
        item
        for item in state.unit_instances
        if item.owner == "player"
        and item.unit_key == "torpedo_boats"
        and not item.formation_id
    ]
    assert len(ships) == 1
    assert ships[0].district == "silver_ford"
    assert ships[0].age == 0

    ok, _message = state.recruit("air")
    assert ok
    planes = [
        item
        for item in state.unit_instances
        if item.owner == "player" and item.unit_key == "air" and not item.formation_id
    ]
    assert len(planes) == 1
    assert planes[0].district == "golden_harbor"


def test_modifiers_by_age_battles_and_academy():
    def instance(
        age: int = 0, battles: int = 0, academy: int = 0
    ) -> UnitInstance:
        return UnitInstance(
            id=1,
            unit_key="infantry",
            owner="player",
            district="golden_harbor",
            age=age,
            battles=battles,
            academy=academy,
        )

    assert military.modifier_for(instance(age=0)) == "recruit"
    assert military.modifier_for(instance(age=1)) == "soldier"
    assert military.modifier_for(instance(age=3)) == "nco"
    assert military.modifier_for(instance(age=3, battles=3)) == "nco"
    assert military.modifier_for(instance(age=3, battles=4)) == "officer"
    assert military.modifier_for(instance(age=3, battles=10)) == "officer"
    assert military.modifier_for(instance(age=3, battles=11)) == "general"
    assert military.modifier_for(instance(age=0, academy=1)) == "officer"
    assert (
        military.modifier_for(instance(age=0, battles=11, academy=1))
        == "general"
    )
    assert military.modifier_for(instance(age=0, academy=2)) == "general"
    assert military.modifier_label("officer") == "Офицер"
    multipliers = CATALOG.modifiers.multipliers
    assert multipliers["recruit"] < multipliers["soldier"]
    assert multipliers["soldier"] < multipliers["nco"]
    assert multipliers["nco"] < multipliers["officer"]
    assert multipliers["officer"] < multipliers["general"]
    assert CATALOG.modifiers.descriptions["officer"]
    assert CATALOG.modifiers.descriptions["general"]


def test_squad_status_nco_ratio_and_composite_statuses():
    state, squad = _squad_state((0, 0, 0), (0, 0, 0), (0, 0, 0), (0, 0, 0), (0, 0, 0))
    assert military.formation_status(state, squad) == "insufficient"

    state, squad = _squad_state((3, 0, 0), (3, 0, 0))
    assert military.formation_status(state, squad) == "insufficient"
    assert military.formation_personnel(state, squad) == 20

    state, squad = _squad_state(
        (3, 0, 0), (3, 0, 0), (3, 0, 0), (3, 0, 0), (3, 0, 0)
    )
    assert military.formation_status(state, squad) == "optimal"
    assert military.formation_personnel(state, squad) == 50

    # Один унтер-офицер на четверых солдат — ещё оптимально.
    state, squad = _squad_state(
        (3, 0, 0), (0, 0, 0), (0, 0, 0), (0, 0, 0), (0, 0, 0)
    )
    assert military.formation_status(state, squad) == "optimal"

    # Пятеро солдат на одного унтер-офицера — избыток.
    state, squad = _squad_state(
        (3, 0, 0), (0, 0, 0), (0, 0, 0), (0, 0, 0), (0, 0, 0), (0, 0, 0)
    )
    assert military.formation_status(state, squad) == "excess"

    # Слишком много бойцов даже при унтер-офицерах — избыток.
    state, squad = _squad_state(*([(3, 0, 0)] * 9))
    assert military.formation_status(state, squad) == "excess"

    # Офицер и генерал считаются командными чинами.
    state, squad = _squad_state(
        (3, 0, 0), (3, 0, 0), (3, 0, 0), (3, 0, 0), (0, 0, 1)
    )
    assert military.formation_status(state, squad) == "optimal"

    # Составные подразделения оцениваются по числу дочерних.
    state = _empty_state()
    squads = []
    for index in range(5):
        units = [
            _unit(state, "infantry", "golden_harbor", age=3) for _ in range(5)
        ]
        squads.append(
            _formation(
                state,
                "squad",
                "golden_harbor",
                units=units,
                name=f"Отделение {index + 1}",
            )
        )
    platoon = _formation(
        state, "platoon", "golden_harbor", children=squads[:2]
    )
    assert military.formation_status(state, platoon) == "insufficient"
    platoon.child_ids = [item.id for item in squads[:3]]
    assert military.formation_status(state, platoon) == "optimal"
    platoon.child_ids = [item.id for item in squads]
    assert military.formation_status(state, platoon) == "excess"
    assert military.formation_personnel(state, platoon) == 5 * 50
    assert military.formation_power(state, platoon) == round(
        (
            military.formation_attack(state, platoon)
            + military.formation_defense(state, platoon)
        )
        / 2.0
    )


# ----------------------------------------------------------------- конструктор


def test_constructor_creates_all_thirteen_types_and_charges_prices():
    state = GameState()
    state.metrics.money = 20000
    state.metrics.mana = 5000
    free_land = _unit(state, "infantry", "golden_harbor", age=3)
    free_sea = _unit(state, "torpedo_boats", "silver_ford", age=3)
    free_air = _unit(state, "air", "golden_harbor", age=3)
    created: set[str] = set()

    money_before = state.metrics.money
    mana_before = state.metrics.mana
    squad_cost = state.inflated_money(CATALOG.formations["squad"].money_cost)
    ok, message = military.create_formation(
        state, "squad", "golden_harbor", unit_ids=[free_land.id]
    )
    assert ok, message
    assert state.metrics.money == money_before - squad_cost
    created.add(state.formations[-1].type)
    current_land = state.formations[-1]

    for formation_type in (
        "platoon",
        "company",
        "battalion",
        "regiment",
        "brigade",
        "division",
        "corps",
        "army",
    ):
        money = state.metrics.money
        mana = state.metrics.mana
        definition = CATALOG.formations[formation_type]
        expected_money = state.inflated_money(definition.money_cost)
        ok, message = military.create_formation(
            state,
            formation_type,
            "golden_harbor",
            child_ids=[current_land.id],
        )
        assert ok, message
        assert state.metrics.money == money - expected_money
        assert state.metrics.mana == mana - definition.mana_cost
        current_land = state.formations[-1]
        created.add(current_land.type)

    money = state.metrics.money
    ok, message = military.create_formation(
        state, "naval_squadron", "silver_ford", unit_ids=[free_sea.id]
    )
    assert ok, message
    assert state.metrics.money < money
    created.add(state.formations[-1].type)
    current_sea = state.formations[-1]
    money = state.metrics.money
    ok, message = military.create_formation(
        state, "naval_fleet", "silver_ford", child_ids=[current_sea.id]
    )
    assert ok, message
    assert state.metrics.money < money
    created.add(state.formations[-1].type)

    ok, message = military.create_formation(
        state, "air_squadron", "golden_harbor", unit_ids=[free_air.id]
    )
    assert ok, message
    created.add(state.formations[-1].type)
    current_air = state.formations[-1]
    ok, message = military.create_formation(
        state, "air_fleet", "golden_harbor", child_ids=[current_air.id]
    )
    assert ok, message
    created.add(state.formations[-1].type)

    assert created == set(CATALOG.formations_order)
    assert state.metrics.mana < mana_before

    # Сформированное подразделение находится в своём округе.
    assert current_land.district == "golden_harbor"
    assert current_sea.district == "silver_ford"
    assert current_air.district == "golden_harbor"
    assert all(
        item.formation_id == current_sea.id
        for item in military.formation_units(state, current_sea)
    )


def test_constructor_strict_validation_and_disband():
    state = GameState()
    reasons = CATALOG.battle.reasons
    start = next(item for item in state.formations if item.owner == "player")
    free_unit = _unit(state, "infantry", "golden_harbor", age=3)
    air_unit = _unit(state, "air", "golden_harbor", age=3)

    assert (
        military.formation_block_reason(state, "squad", "golden_harbor")
        == reasons["empty_selection"]
    )
    assert (
        military.formation_block_reason(state, "missing", "golden_harbor")
        == reasons["unknown_formation"]
    )
    assert (
        military.formation_block_reason(state, "squad", "thorn_pass", [free_unit.id])
        == reasons["not_yours"]
    )
    assert (
        military.formation_block_reason(state, "squad", "golden_harbor", [start.unit_ids[0]])
        == reasons["already_assigned"]
    )
    assert reasons["wrong_domain"][:8] in military.formation_block_reason(
        state, "squad", "golden_harbor", [air_unit.id]
    )
    # Дочернее подразделение должно подходить по типу.
    sea_squad = _formation(
        state,
        "naval_squadron",
        "golden_harbor",
        units=[_unit(state, "torpedo_boats", "golden_harbor", age=3)],
    )
    assert reasons["wrong_child"][:8] in military.formation_block_reason(
        state, "platoon", "golden_harbor", child_ids=[sea_squad.id]
    )
    # Пустое составное подразделение запрещено.
    assert (
        military.formation_block_reason(state, "platoon", "golden_harbor")
        == reasons["empty_selection"]
    )

    # Нехватка золота блокирует создание.
    state.metrics.money = 0
    assert reasons["not_enough_gold"][:8] in military.formation_block_reason(
        state, "squad", "golden_harbor", [free_unit.id]
    )
    state.metrics.money = 1000

    # Расформирование возвращает бойцов в округ, но удаляет формирование.
    ok, message = military.disband_formation(state, start.id)
    assert ok and message
    assert all(item.id != start.id for item in state.formations)
    assert all(
        item.formation_id != start.id
        for item in state.unit_instances
    )
    assert len(
        [
            item
            for item in state.unit_instances
            if item.owner == "player"
            and item.district == "golden_harbor"
            and not item.formation_id
        ]
    ) >= 5


def test_redeployment_moves_root_formation_for_a_fee():
    state = GameState()
    start = next(item for item in state.formations if item.owner == "player")
    money = state.metrics.money
    ok, message = military.move_formation(state, start.id, "silver_ford")
    assert ok and message
    assert start.district == "silver_ford"
    assert all(
        item.district == "silver_ford"
        for item in military.formation_units(state, start)
    )
    assert state.metrics.money == money - CATALOG.rules.redeploy_money_cost
    reasons = CATALOG.battle.reasons
    assert military.move_formation(state, start.id, "silver_ford") == (
        False,
        reasons["same_district"],
    )
    assert military.move_formation(state, start.id, "roman_heartland") == (
        False,
        reasons["not_yours"],
    )
    # Соседний свой округ всегда находится, а при нехватке золота перевод закрыт.
    start.district = "golden_harbor"
    assert military.next_redeploy_target(state, start) is not None
    state.metrics.money = 0
    ok, message = military.move_formation(state, start.id, "silver_ford")
    assert not ok and "золота" in message
    # Дочернее подразделение переводить нельзя.
    state.metrics.money = 1000
    child = _formation(
        state,
        "squad",
        "golden_harbor",
        units=[_unit(state, "infantry", "golden_harbor", age=3)],
    )
    parent = _formation(state, "platoon", "golden_harbor", children=[child])
    assert military.move_formation(state, child.id, "silver_ford") == (
        False,
        reasons["move_child_forbidden"],
    )
    assert parent.district == "golden_harbor"


# -------------------------------------------------------------------- академии


def test_academies_open_pay_maintain_graduate_and_assign():
    state = GameState()
    state.metrics.money = 2000
    base_gross = state.gross_expenses()

    ok, message = military.open_academy(state, "imperial_academy")
    assert ok and message
    assert state.metrics.money == 1700
    assert military.academy_is_active(state, "imperial_academy")
    assert military.academy_state(state, "imperial_academy")["turns_left"] == 3
    assert military.academy_upkeep(state) == 12
    assert state.academy_upkeep() == 12
    assert state.gross_expenses() == base_gross + 12
    assert state.total_expenses() == state.gross_expenses() - state.expense_saving()

    # Повторное открытие и нехватка денег запрещены.
    ok, message = military.open_academy(state, "imperial_academy")
    assert not ok and message == CATALOG.battle.reasons["academy_active"]
    state.metrics.money = 0
    ok, message = military.open_academy(state, "naval_academy")
    assert not ok and "золота" in message

    # Содержание платится каждый ход, цикл выпускает офицеров и генералов.
    state.metrics.money = 2000
    for expected in (2, 1):
        state.end_turn()
        assert (
            military.academy_state(state, "imperial_academy")["turns_left"]
            == expected
        )
        assert state.officer_pool == {"officer": 0, "general": 0}
    events = state.end_turn()
    assert state.officer_pool == {"officer": 2, "general": 1}
    assert military.academy_state(state, "imperial_academy")["turns_left"] == 3
    assert any("выпуск" in event for event in events)

    # Вторая академия добавляет только своё содержание.
    money = state.metrics.money
    naval_cost = state.inflated_money(CATALOG.academies["naval_academy"].money_cost)
    ok, _message = military.open_academy(state, "naval_academy")
    assert ok and state.metrics.money == money - naval_cost
    assert military.academy_upkeep(state) == 12 + 14
    assert military.academy_upkeep(state) != 12 + 14 + 13
    air_province = state.get_province("ash_fields")
    assert air_province is not None
    air_province.owner = "raven"
    assert (
        military.academy_block_reason(state, "air_academy")
        == CATALOG.battle.reasons["academy_province_missing"]
    )
    air_province.owner = "player"

    # Назначение выпускников повышает бойцов в подразделении.
    formation = next(item for item in state.formations if item.owner == "player")
    ok, message = military.assign_graduate(state, formation.id, "officer")
    assert ok and message
    assert state.officer_pool == {"officer": 1, "general": 1}
    first = military.formation_units(state, formation)[0]
    assert military.modifier_for(first) == "officer"
    assert "Офицер" in military.formation_modifiers_text(state, formation)
    ok, message = military.assign_graduate(state, formation.id, "general")
    assert ok and message
    assert state.officer_pool == {"officer": 1, "general": 0}
    units = military.formation_units(state, formation)
    assert any(military.modifier_for(item) == "general" for item in units)
    counts = military.formation_modifier_counts(state, formation)
    assert sum(counts.values()) == len(units)
    assert "Генерал" in military.formation_modifiers_text(state, formation)

    # Без выпускников и без подходящего подразделения назначение запрещено.
    state.officer_pool = {"officer": 0, "general": 0}
    ok, message = military.assign_graduate(state, formation.id, "officer")
    assert not ok and message == CATALOG.battle.reasons["no_graduates"]
    state.officer_pool = {"officer": 1, "general": 0}
    ok, message = military.assign_graduate(state, "missing", "officer")
    assert not ok and message == CATALOG.battle.reasons["unknown_formation"]


# ----------------------------------------------------------------------- бои


def test_battle_invariants_and_capture():
    state = GameState()
    reasons = CATALOG.battle.reasons
    start = next(item for item in state.formations if item.owner == "player")
    ok, message = military.move_formation(state, start.id, "silver_ford")
    assert ok, message

    # Обороняющийся не может наступать и быть назначен атакующим.
    assert military.attack_district(state, "obsidian_watch", "silver_ford")[1] == (
        reasons["not_yours"]
    )
    defender = next(
        item
        for item in state.formations
        if item.district == "obsidian_watch" and item.owner != "player"
    )
    assert military.attack_district(
        state, "silver_ford", "obsidian_watch", [defender.id]
    )[1] == reasons["defender_cannot_attack"]

    # Атакующий обязан стоять в исходном округе и принадлежать игроку.
    other = _formation(
        state,
        "squad",
        "golden_harbor",
        units=[_unit(state, "infantry", "golden_harbor", age=3)],
    )
    assert military.attack_district(
        state, "silver_ford", "obsidian_watch", [other.id]
    )[1] == reasons["wrong_district"]
    assert military.attack_district(
        state, "silver_ford", "obsidian_watch", [start.id, start.id]
    )[1] == reasons["already_assigned"]

    # Цель — только соседний вражеский округ.
    assert military.attack_district(
        state, "silver_ford", "roman_heartland", [start.id]
    )[1] == reasons["not_adjacent"]
    assert military.attack_district(
        state, "silver_ford", "golden_harbor"
    )[1] == reasons["same_district"]
    assert military.attack_district(
        state, "silver_ford", "silver_ford"
    )[1] == reasons["same_district"]
    assert military.attack_district(
        state, "missing", "silver_ford"
    )[1] == reasons["unknown_province"]
    assert military.attack_district(
        state, "lake_land", "obsidian_watch"
    )[1] == reasons["no_attacker"]

    # Нет защитников — атака невозможна.
    state.formations = [
        item
        for item in state.formations
        if not (item.district == "thorn_pass" and item.owner != "player")
    ]
    assert military.attack_district(
        state, "silver_ford", "thorn_pass", [start.id]
    )[1] == reasons["no_defender"]

    # Победа: защитники уничтожены, округ переходит игроку, формирования едут туда.
    defender_ids = {
        item.id
        for item in state.formations
        if item.district == "obsidian_watch" and item.owner != "player"
    }
    target = state.get_province("obsidian_watch")
    assert target is not None and not target.is_player
    source_owner = target.owner
    assert source_owner != "player"
    ok, message = military.attack_district(
        state, "silver_ford", "obsidian_watch", [start.id]
    )
    assert ok, message
    assert target.owner == "player"
    assert target.name in message
    assert not any(item.id in defender_ids for item in state.formations)
    assert start.district == "obsidian_watch"
    survivors = military.formation_units(state, start)
    assert survivors
    assert all(item.district == "obsidian_watch" for item in survivors)
    assert all(item.battles == 1 for item in survivors)
    record = state.battles[-1]
    assert record["captured"] is True
    assert record["winner"] == "player"
    assert record["from"] == "silver_ford"
    assert record["to"] == "obsidian_watch"
    assert record["attacker_formations"] == [start.id]
    assert record["defender_formations"]
    assert state.log[-1] == message
    # Занятый округ уже свой — повторно атаковать его нельзя.
    assert military.attack_district(
        state, "obsidian_watch", "silver_ford"
    )[1] == reasons["same_district"]


def test_single_unit_winner_keeps_one_soldier_and_occupies_district():
    state = _empty_state()
    attacker_unit = _unit(
        state, "infantry", "ash_fields", age=3, academy=2
    )
    attacker = _formation(
        state,
        "squad",
        "ash_fields",
        units=[attacker_unit],
        name="Гвардеец",
    )
    defender_unit = _unit(
        state,
        "infantry",
        "east_march",
        owner="russy",
        age=0,
    )
    defender = _formation(
        state,
        "squad",
        "east_march",
        owner="russy",
        units=[defender_unit],
        name="Слабый гарнизон",
    )
    target = state.get_province("east_march")
    assert target is not None and not target.is_player
    ok, message = military.attack_district(
        state, "ash_fields", "east_march", [attacker.id]
    )
    assert ok, message
    assert target.is_player
    assert attacker.id in {item.id for item in state.formations}
    assert defender.id not in {item.id for item in state.formations}
    survivors = military.formation_units(state, attacker)
    assert len(survivors) == 1
    assert survivors[0].district == "east_march"
    assert state.battles[-1]["captured"] is True


def test_defeat_keeps_district_and_inflicts_casualties():
    state = GameState()
    weak_units = [
        _unit(state, "infantry", "silver_ford", age=0) for _ in range(3)
    ]
    weak = _formation(
        state, "squad", "silver_ford", units=weak_units, name="Слабое отделение"
    )
    target = state.get_province("obsidian_watch")
    assert target is not None
    owner_before = target.owner
    defender_formation = next(
        item
        for item in state.formations
        if item.district == "obsidian_watch" and item.owner != "player"
    )
    defender_battles = [
        item.battles
        for item in military.formation_units(state, defender_formation)
    ]

    ok, message = military.attack_district(
        state, "silver_ford", "obsidian_watch", [weak.id]
    )
    assert ok, message
    assert target.owner == owner_before
    assert all(item.id != weak.id for item in state.formations) or weak.unit_ids
    alive = [item for item in weak_units if item in state.unit_instances]
    assert len(alive) < len(weak_units)
    for instance in alive:
        assert instance.district == "silver_ford"
        assert instance.battles == 1
    # Защитники тоже получили боевой опыт и остались в округе.
    current = [
        item.battles
        for item in military.formation_units(state, defender_formation)
    ]
    assert any(item >= previous + 1 for item, previous in zip(current, defender_battles))
    record = state.battles[-1]
    assert record["captured"] is False
    assert record["winner"] == owner_before
    assert state.log[-1] == message


# ---------------------------------------------------------------- сохранения


def test_save_roundtrip_legacy_migration_and_validation():
    state = GameState()
    state.metrics.money = 2000
    ok, _message = military.open_academy(state, "imperial_academy")
    assert ok
    free = _unit(state, "infantry", "golden_harbor", age=0)
    ok, _message = military.create_formation(
        state, "squad", "golden_harbor", unit_ids=[free.id]
    )
    assert ok
    payload = state.to_dict()
    assert "military" in payload
    assert "military" in SAVE_PHASES
    restored = GameState.from_dict(payload)
    assert restored.to_dict() == payload

    # Старое сохранение без военного раздела получает стартовую армию.
    legacy = copy.deepcopy(payload)
    legacy.pop("military")
    migrated = GameState.from_dict(legacy)
    assert migrated.military_seeded is True
    assert any(item.owner == "player" for item in migrated.formations)
    assert migrated.unit_instances

    # Повреждённый военный раздел отвергается понятной ошибкой.
    duplicates = copy.deepcopy(payload)
    duplicates["military"]["instances"][1]["id"] = duplicates["military"][
        "instances"
    ][0]["id"]
    with pytest.raises(ValueError):
        GameState.from_dict(duplicates)
    bad_type = copy.deepcopy(payload)
    bad_type["military"]["formations"][0]["type"] = "неизвестно"
    with pytest.raises(ValueError):
        GameState.from_dict(bad_type)
    bad_flag = copy.deepcopy(payload)
    bad_flag["military"]["seeded"] = "да"
    with pytest.raises(ValueError):
        GameState.from_dict(bad_flag)


# --------------------------------------------------------------------- экран


def test_military_screen_constructor_academies_and_attack(app, start_game, click):
    start_game()
    state = app.state
    assert state is not None
    app.go("institutions")
    institutions = app.screens["institutions"]
    assert "defense" in institutions.action_buttons
    institutions.action_buttons["defense"].on_click()
    assert app.current == "military"
    screen = app.screens["military"]
    assert len(screen.type_buttons) == 13
    assert [key for key, _button in screen.tab_buttons] == ["constructor", "academies"]
    screen.update(0)
    app._draw()

    # Конструктор: покупаем бойца, выбираем его и создаём отделение.
    state.metrics.money = 5000
    ok, _message = state.recruit("infantry")
    assert ok
    screen.selected_district_key = "golden_harbor"
    screen.select_type("squad")
    screen.update(0)
    free = [
        item
        for item in state.unit_instances
        if item.owner == "player"
        and item.unit_key == "infantry"
        and item.district == "golden_harbor"
        and not item.formation_id
    ]
    assert free
    screen.toggle_unit(free[0].id)
    screen.update(0)
    assert screen.create_button.enabled
    money = state.metrics.money
    formations_before = len(state.formations)
    click(app, screen.create_button.rect.center)
    assert len(state.formations) == formations_before + 1
    assert state.metrics.money == money - CATALOG.formations["squad"].money_cost
    app._draw()

    # Перевод выбранного подразделения кнопкой строки.
    start = next(
        item
        for item in state.formations
        if item.owner == "player" and item.id == "f1"
    )
    screen.update(0)
    move_button = screen.move_buttons[start.id]
    assert move_button.enabled
    money = state.metrics.money
    click(app, move_button.rect.center)
    assert start.district != "golden_harbor"
    assert state.metrics.money == money - CATALOG.rules.redeploy_money_cost

    # Вкладка академий: открытие по кнопке и выпуск после цикла.
    screen.select_tab("academies")
    screen.update(0)
    academy_button = screen.academy_buttons["imperial_academy"]
    assert academy_button.enabled
    money = state.metrics.money
    click(app, academy_button.rect.center)
    assert military.academy_is_active(state, "imperial_academy")
    assert state.metrics.money == money - 300
    screen.update(0)
    assert not academy_button.enabled
    assert academy_button.label == CATALOG.screen["academy_active_label"]
    for _ in range(3):
        state.end_turn()
    screen.update(0)
    assert state.officer_pool["officer"] == 2
    officer_button = screen.assign_officer_button
    assert officer_button.enabled
    click(app, officer_button.rect.center)
    assert state.officer_pool["officer"] == 1
    app._draw()

    # Вкладка конструктора: атака соседнего вражеского округа.
    screen.select_tab("constructor")
    state.metrics.money = 5000
    path: list[str] = []
    frontier: dict[str, list[str]] = {start.district: []}
    while frontier:
        next_frontier: dict[str, list[str]] = {}
        for district, route in frontier.items():
            for neighbour in military.adjacent_player_districts(state, district):
                if neighbour.key in frontier or neighbour.key in next_frontier:
                    continue
                next_frontier[neighbour.key] = route + [neighbour.key]
                if neighbour.key == "silver_ford":
                    path = next_frontier[neighbour.key]
        if path:
            break
        frontier = next_frontier
    assert path, start.district
    for next_district in path:
        ok, message = military.move_formation(state, start.id, next_district)
        assert ok, message
    assert start.district == "silver_ford"
    screen.selected_district_key = "silver_ford"
    screen.target_key = ""
    screen.update(0)
    target = screen._selected_target()
    assert target is not None
    assert screen.attack_button.enabled
    click(app, screen.attack_button.rect.center)
    assert target.is_player
    assert state.battles
    app._draw()


def test_map_screen_shows_military_districts_and_formations(app, start_game):
    start_game()
    app.go("map")
    screen = app.screens["map"]
    groups = screen._military_formations_by_district()
    assert "golden_harbor" in groups
    assert any(
        formation.owner == "player"
        for formation in groups["golden_harbor"]
    )
    enemy_districts = [
        district
        for district, formations in groups.items()
        if district != "golden_harbor"
        and any(formation.owner != "player" for formation in formations)
    ]
    assert len(enemy_districts) >= 10
    map_rect, _log, _side = screen._layout()
    base = screen._base_chart_rect(map_rect)
    for zoom in (1.0, 1.5, 2.1, 4.0):
        screen.camera.reset()
        screen.zoom_at(zoom, base.center)
        app._draw()
    assert app.current == "map"


def test_military_screen_handles_missing_game_state(app):
    app.go("military")
    screen = app.screens["military"]
    screen.update(0)
    screen.draw(app.surface)
    assert screen.district_button.enabled is False
    assert screen.create_button.enabled is False
    pygame.event.post(
        pygame.event.Event(pygame.MOUSEBUTTONDOWN, {"pos": (0, 0), "button": 1})
    )
    app._handle_events()


def test_readiness_config_and_unit_transitions():
    rules = CATALOG.readiness
    assert rules.order == (
        "noncombatant",
        "civilian",
        "militia",
        "recruit",
        "cadre",
        "soldier",
        "warrior",
    )
    assert set(rules.labels) == set(rules.order)
    assert set(rules.descriptions) == set(rules.order)
    assert sum(rules.weights.values()) == pytest.approx(1.0)
    assert rules.warrior_battles_more_than > 0

    state = GameState()
    recruit = _unit(state, "infantry", "golden_harbor", age=0)
    assert military.readiness_for(recruit) == "recruit"
    recruit.readiness = "militia"
    assert military.readiness_for(recruit) == "militia"
    recruit.readiness = "cadre"
    assert military.readiness_for(recruit) == "cadre"

    # Первый бой переводит рекрута/ополченца/кадровика в солдаты.
    military.finish_battle_readiness(state, {recruit.id})
    assert recruit.battles == 1
    assert recruit.readiness == "soldier"
    assert military.readiness_for(recruit) == "soldier"

    # Солдат становится воином только после более чем десяти боёв.
    recruit.battles = rules.warrior_battles_more_than
    assert military.readiness_for(recruit) == "soldier"
    recruit.battles = rules.warrior_battles_more_than + 1
    assert military.readiness_for(recruit) == "warrior"

    # Инвалиды и умственно отсталые всегда небоеспособны.
    disabled = _unit(state, "infantry", "golden_harbor", age=3)
    disabled.strength = "disabled"
    disabled.battles = 20
    assert military.readiness_for(disabled) == "noncombatant"
    retarded = _unit(state, "infantry", "golden_harbor", age=3)
    retarded.intelligence = "mentally_retarded"
    assert military.readiness_for(retarded) == "noncombatant"


def test_readiness_distribution_is_deterministic_saved_and_migrated():
    state = GameState()
    summary = state.demography_summary()
    levels = summary["readiness_levels"]
    assert set(levels) == set(CATALOG.readiness.order)
    assert sum(levels.values()) == state.metrics.total_manpower
    assert levels["noncombatant"] > 0
    assert levels["civilian"] > 0
    assert state.demography_summary()["readiness_levels"] == levels
    context = state.demography_context()
    for key in CATALOG.readiness.order:
        assert context[f"readiness_{key}"]
        assert "%" in context[f"share_readiness_{key}"]

    # Способности, выпускники, бои и армия влияют детерминированно.
    state.battles = [{} for _ in range(30)]
    state.officer_pool = {"officer": 12, "general": 4}
    after = state.demography_summary()["readiness_levels"]
    assert after["warrior"] > levels["warrior"]
    assert after["cadre"] > levels["cadre"]

    # Влияние способностей населения на небоеспособных.
    disabled_state = GameState()
    disabled_state.demography.strength["disabled"] += 15000
    boosted = military.readiness_counts(disabled_state)
    assert boosted["noncombatant"] > levels["noncombatant"]

    payload = state.to_dict()
    saved = payload["demography"]["readiness_levels"]
    assert saved == after
    assert all(
        "readiness" in instance
        for instance in payload["military"]["instances"]
    )
    restored = GameState.from_dict(payload)
    assert restored.to_dict() == payload
    assert restored.demography_summary()["readiness_levels"] == saved

    legacy = copy.deepcopy(payload)
    legacy["demography"].pop("readiness_levels")
    for instance in legacy["military"]["instances"]:
        instance.pop("readiness")
    migrated = GameState.from_dict(legacy)
    assert migrated.to_dict()["demography"]["readiness_levels"] == saved

    broken = copy.deepcopy(payload)
    broken["demography"]["readiness_levels"].pop("warrior")
    with pytest.raises(ValueError):
        GameState.from_dict(broken)
    invalid = copy.deepcopy(payload)
    invalid["military"]["instances"][0]["readiness"] = "unknown"
    with pytest.raises(ValueError):
        GameState.from_dict(invalid)
