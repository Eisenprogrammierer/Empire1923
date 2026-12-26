"""Инфляция золотых цен: старт, формула, списание и подписи."""

from __future__ import annotations

import copy

import pytest
from game.projects import CATALOG as PROJECTS
from game.projects import DEFAULT_PROJECTS_DATA
from game.state import GameState
from game.units import UNITS

from game import military, projects, rules

CATALOG = military.CATALOG


def _completed_state(count: int = 40) -> tuple[GameState, object]:
    """Партия с ``count`` завершёнными дружественными проектами (0.01 каждый)."""

    state = GameState()
    province = state.player_provinces[0]
    keys = [
        key
        for key, building in PROJECTS.buildings.items()
        if building.target == "self" and key != "windmills"
    ]
    assert len(keys) >= count
    state.projects[province.key] = {
        key: {"turns_left": 0, "target": ""} for key in keys[:count]
    }
    return state, province


def test_inflation_is_zero_on_start_and_multiplier_is_one():
    state = GameState()
    assert state.metrics.money <= PROJECTS.inflation.free_gold
    assert state.metrics.total_manpower == PROJECTS.inflation.free_manpower
    assert projects.completed_project_count(state) == 0
    assert state.inflation_parts() == {
        "gold": 0.0,
        "projects": 0.0,
        "manpower": 0.0,
        "inflation": 0.0,
    }
    assert state.inflation_rate() == 0.0
    assert state.inflation_multiplier() == 1.0
    assert state.inflated_money(120) == 120
    assert state.inflated_price(120, 15) == (120, 15)
    assert state.inflated_money(0) == 0
    windmills = PROJECTS.buildings["windmills"]
    assert projects.cost_text(windmills, state) == "120 золота"
    assert projects.cost_text(windmills) == "120 золота"


def test_gold_excess_drives_inflation_proportionally_to_step():
    rules_ = PROJECTS.inflation
    state = GameState()
    state.metrics.money = rules_.free_gold + 5 * rules_.gold_step
    parts = state.inflation_parts()
    assert parts["gold"] == pytest.approx(5 * rules_.gold_step_rate)
    assert parts["projects"] == 0.0
    assert parts["manpower"] == 0.0
    expected = 5 * rules_.gold_step_rate
    assert state.inflation_rate() == pytest.approx(expected)
    assert state.inflation_multiplier() == pytest.approx(1.0 + expected)
    assert state.inflated_money(120) == round(120 * (1.0 + expected))
    assert state.inflated_price(120, 15) == (
        round(120 * (1.0 + expected)),
        15,
    )


def test_manpower_excess_drives_inflation_and_formula_is_additive():
    rules_ = PROJECTS.inflation
    state, _province = _completed_state(2)
    state.metrics.money = rules_.free_gold + 3 * rules_.gold_step
    state.metrics.manpower["peasants"] += 2 * rules_.manpower_step
    parts = state.inflation_parts()
    assert parts["gold"] == pytest.approx(3 * rules_.gold_step_rate)
    assert parts["projects"] == pytest.approx(2 * rules_.project_rate)
    assert parts["manpower"] == pytest.approx(2 * rules_.manpower_step_rate)
    expected = (
        3 * rules_.gold_step_rate
        + 2 * rules_.project_rate
        + 2 * rules_.manpower_step_rate
    )
    assert parts["inflation"] == pytest.approx(expected)
    assert state.inflation_multiplier() == pytest.approx(1.0 + expected)


def test_inflation_is_capped_and_negative_pressure_is_ignored():
    rules_ = PROJECTS.inflation
    state = GameState()
    state.metrics.money = 1_000_000
    state.metrics.manpower["peasants"] = 0
    parts = state.inflation_parts()
    assert parts["gold"] > rules_.max_inflation
    assert parts["manpower"] == 0.0
    assert parts["inflation"] == pytest.approx(rules_.max_inflation)
    assert state.inflation_multiplier() == pytest.approx(1.0 + rules_.max_inflation)
    assert state.inflated_money(120) == round(
        120 * (1.0 + rules_.max_inflation)
    )


def test_completed_projects_raise_price_block_and_charge_exact_amount():
    state, province = _completed_state(40)
    building = PROJECTS.buildings["windmills"]
    expected_cost = round(building.money_cost * 1.4)
    assert state.inflation_multiplier() == pytest.approx(1.4)
    assert state.inflation_parts()["projects"] == pytest.approx(0.4)
    assert projects.project_price(state, building) == (expected_cost, 0)
    assert projects.cost_text(building, state) == f"{expected_cost} золота"
    assert projects.cost_text(building) == f"{building.money_cost} золота"

    state.metrics.money = expected_cost - 1
    reason = projects.project_block_reason(state, "windmills", province.key)
    assert reason and str(expected_cost) in reason
    ok, message = projects.build_project(state, "windmills", province.key)
    assert not ok and message == reason
    assert state.metrics.money == expected_cost - 1
    assert "windmills" not in state.projects[province.key]

    state.metrics.money = expected_cost
    ok, message = projects.build_project(state, "windmills", province.key)
    assert ok, message
    assert str(expected_cost) in message
    assert state.metrics.money == 0
    assert state.projects[province.key]["windmills"]["turns_left"] == building.build_turns


def test_recruit_uses_inflated_price_for_block_and_charge():
    state, _province = _completed_state(40)
    unit = UNITS["infantry"]
    expected_cost = round(unit.money_cost * 1.4)
    assert state.inflated_price(unit.money_cost, 9) == (expected_cost, 9)

    state.metrics.money = expected_cost - 1
    reason = state.recruit_block_reason("infantry")
    assert reason and str(expected_cost) in reason
    before_count = state.army.get("infantry", 0)
    ok, message = state.recruit("infantry")
    assert not ok and message == reason
    assert state.metrics.money == expected_cost - 1
    assert state.army.get("infantry", 0) == before_count

    state.metrics.money = expected_cost
    count_before = state.army.get("infantry", 0)
    ok, message = state.recruit("infantry")
    assert ok, message
    assert state.metrics.money == 0
    assert state.army.get("infantry", 0) == count_before + 1


def test_development_uses_inflated_price_for_block_and_charge():
    state, province = _completed_state(40)
    base = rules.DEVELOP_COST_BASE * province.development
    expected_cost = round(base * 1.4)
    assert state.develop_cost(province) == expected_cost

    state.metrics.money = expected_cost - 1
    reason = state.build_block_reason(province)
    assert reason and str(expected_cost) in reason
    ok, message = state.develop_province(province.key)
    assert not ok and message == reason
    assert state.metrics.money == expected_cost - 1
    assert province.build_turns_left == 0

    state.metrics.money = expected_cost
    ok, message = state.develop_province(province.key)
    assert ok, message
    assert str(expected_cost) in message
    assert state.metrics.money == 0
    assert province.build_turns_left == rules.DEVELOP_BUILD_TURNS


def test_academy_and_formation_use_inflated_price_for_block_and_charge():
    state, _province = _completed_state(40)

    academy = CATALOG.academies["imperial_academy"]
    academy_cost = round(academy.money_cost * 1.4)
    state.metrics.money = academy_cost - 1
    reason = military.academy_block_reason(state, "imperial_academy")
    assert reason and str(academy_cost) in reason
    ok, message = military.open_academy(state, "imperial_academy")
    assert not ok and message == reason
    assert state.metrics.money == academy_cost - 1
    assert not military.academy_is_active(state, "imperial_academy")

    state.metrics.money = academy_cost
    ok, message = military.open_academy(state, "imperial_academy")
    assert ok, message
    assert state.metrics.money == 0
    assert military.academy_is_active(state, "imperial_academy")

    definition = CATALOG.formations["platoon"]
    formation_cost = round(definition.money_cost * 1.4)
    assert military.formation_cost(definition, state) == f"{formation_cost} золота"
    assert military.formation_cost(definition) == f"{definition.money_cost} золота"

    state.metrics.money = formation_cost - 1
    reason = military.formation_block_reason(
        state, "platoon", "golden_harbor", child_ids=["f1"]
    )
    assert reason and str(formation_cost) in reason
    ok, message = military.create_formation(
        state, "platoon", "golden_harbor", child_ids=["f1"]
    )
    assert not ok and message == reason
    assert state.metrics.money == formation_cost - 1

    state.metrics.money = formation_cost
    ok, message = military.create_formation(
        state, "platoon", "golden_harbor", child_ids=["f1"]
    )
    assert ok, message
    assert state.metrics.money == 0


def test_project_parser_validates_inflation_section():
    missing = copy.deepcopy(DEFAULT_PROJECTS_DATA)
    del missing["inflation"]
    with pytest.raises(ValueError):
        projects._parse_catalog(missing)

    unknown = copy.deepcopy(DEFAULT_PROJECTS_DATA)
    unknown["inflation"]["bonus"] = 1
    with pytest.raises(ValueError, match="неизвестные поля"):
        projects._parse_catalog(unknown)

    zero_step = copy.deepcopy(DEFAULT_PROJECTS_DATA)
    zero_step["inflation"]["gold_step"] = 0
    with pytest.raises(ValueError, match="gold_step"):
        projects._parse_catalog(zero_step)

    negative_rate = copy.deepcopy(DEFAULT_PROJECTS_DATA)
    negative_rate["inflation"]["project_rate"] = -0.01
    with pytest.raises(ValueError, match="project_rate"):
        projects._parse_catalog(negative_rate)

    negative_cap = copy.deepcopy(DEFAULT_PROJECTS_DATA)
    negative_cap["inflation"]["max_inflation"] = -1
    with pytest.raises(ValueError, match="max_inflation"):
        projects._parse_catalog(negative_cap)

    zero_manpower_step = copy.deepcopy(DEFAULT_PROJECTS_DATA)
    zero_manpower_step["inflation"]["manpower_step"] = 0
    with pytest.raises(ValueError, match="manpower_step"):
        projects._parse_catalog(zero_manpower_step)
