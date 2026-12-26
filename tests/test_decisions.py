from __future__ import annotations

from dataclasses import replace

from game import rules
from game.decisions import (
    _PURCHASE_ITEMS,
    CATEGORY_ORDER,
    available_decisions,
    enabled_decisions,
    execute_decision,
)
from game.state import GameState


def _by_key(state: GameState, key: str):
    return next(decision for decision in available_decisions(state) if decision.key == key)


def test_decisions_cover_all_categories_and_have_unique_keys():
    state = GameState()
    decisions = available_decisions(state)
    assert {decision.category for decision in decisions} == set(CATEGORY_ORDER)
    keys = [decision.key for decision in decisions]
    assert len(keys) == len(set(keys))
    assert enabled_decisions(state)
    assert any(decision.action == "recruit" for decision in decisions)
    assert any(decision.action == "develop" for decision in decisions)
    assert any(decision.action == "spell" for decision in decisions)
    assert any(decision.action == "funding" for decision in decisions)


def test_execute_tax_decision_changes_rate_and_logs():
    state = GameState()
    decision = _by_key(state, "tax_up")
    before = state.tax_rate

    ok, message = execute_decision(state, decision)

    assert ok
    assert state.tax_rate == round(before + 0.05, 2)
    assert message in state.log[-1]


def test_execute_develop_spends_money():
    state = GameState()
    decision = _by_key(state, "develop:ash_fields")
    province = state.get_province("ash_fields")
    assert province is not None
    money_before = state.metrics.money
    cost = state.develop_cost(province)
    assert "Срок:" in decision.detail

    ok, _message = execute_decision(state, decision)

    assert ok
    assert province.development == 1
    assert province.build_turns_left == rules.DEVELOP_BUILD_TURNS
    assert state.metrics.money == money_before - cost


def test_develop_decision_is_disabled_while_building_and_ready_after():
    state = GameState()
    state.metrics.money = 10_000.0
    decision = _by_key(state, "develop:ash_fields")
    assert execute_decision(state, decision)[0]

    busy = _by_key(state, "develop:ash_fields")
    assert not busy.enabled
    assert busy.reason == rules.REASONS["already_building"]

    for _ in range(rules.DEVELOP_BUILD_TURNS):
        state.end_turn()
    ready = _by_key(state, "develop:ash_fields")
    assert ready.enabled
    assert state.get_province("ash_fields").development == 2


def test_empty_treasury_disables_expensive_decisions():
    state = GameState()
    state.metrics.money = 0
    state.metrics.mana = 0
    decisions = available_decisions(state)
    for decision in decisions:
        if decision.action in {"develop", "recruit", "tax", "funding", "purchase"}:
            assert not decision.enabled
            assert decision.reason


def test_execute_spell_marks_it_used():
    state = GameState()
    decision = _by_key(state, "spell:morning_prayer")
    ok, _message = execute_decision(state, decision)
    assert ok
    assert "morning_prayer" in state.used_spells
    assert state.effect_active("morning_prayer")

    ok, message = execute_decision(state, decision)
    assert not ok
    assert "действует" in message


def test_tax_decisions_respect_bounds():
    state = GameState()
    state.set_tax_rate(0.40)
    keys = {decision.key for decision in available_decisions(state)}
    assert "tax_up" not in keys
    assert "tax_down" in keys

    state.set_tax_rate(0.10)
    keys = {decision.key for decision in available_decisions(state)}
    assert "tax_up" in keys
    assert "tax_down" not in keys


def test_unknown_action_is_rejected():
    state = GameState()
    decision = replace(_by_key(state, "tax_up"), action="unknown")
    ok, message = execute_decision(state, decision)
    assert not ok
    assert "Неизвестное" in message


def test_expanded_decrees_have_unique_icons_and_prices():
    assert len(_PURCHASE_ITEMS) >= 43
    icons = [item["icon"] for item in _PURCHASE_ITEMS]
    assert len(icons) == len(set(icons))
    for item in _PURCHASE_ITEMS:
        assert item["money_cost"] > 0 or item["mana_cost"] > 0, item["key"]
        assert item["message"]


def test_new_decrees_apply_manpower_money_mana_and_sabotage():
    state = GameState()
    start_money = state.metrics.money
    start_people = dict(state.metrics.manpower)
    ok, message = execute_decision(
        state, _by_key(state, "purchase:peasant_levy")
    )
    assert ok
    assert "4200" in message
    assert state.metrics.money == start_money - 80
    assert state.metrics.manpower["peasants"] == start_people["peasants"] + 4200
    assert state.metrics.manpower["burghers"] == start_people["burghers"] + 120

    state = GameState()
    start_money, start_mana = state.metrics.money, state.metrics.mana
    ok, _message = execute_decision(state, _by_key(state, "purchase:gold_coinage"))
    assert ok
    assert state.metrics.money == start_money + 170
    assert state.metrics.mana == start_mana - 24

    state = GameState()
    start_money = state.metrics.money
    target = max(
        (province for province in state.provinces if not province.is_player),
        key=lambda province: province.income,
    )
    before_population = target.population
    ok, message = execute_decision(state, _by_key(state, "purchase:night_raid"))
    assert ok
    assert target.population == before_population - 2000
    assert target.name in message
    assert state.metrics.money == start_money - 105 + 75


def test_all_decrees_execute_and_render_messages():
    state = GameState()
    state.metrics.money = 1_000_000
    state.metrics.mana = 1_000_000
    decrees = [
        decision
        for decision in available_decisions(state)
        if decision.action == "purchase"
    ]
    assert len(decrees) == len(_PURCHASE_ITEMS)
    for decision in decrees:
        ok, message = execute_decision(state, decision)
        assert ok, decision.key
        assert message and "{" not in message and "}" not in message, decision.key
