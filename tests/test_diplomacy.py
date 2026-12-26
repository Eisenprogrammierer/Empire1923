from __future__ import annotations

from game.diplomacy import (
    GIFT_COST,
    TRADE_COST,
    TRUCE_TURNS,
    actions_for,
    pact_summary,
    perform_action,
    tick_diplomacy,
)
from game.state import TRADE_PACT_INCOME, GameState


def _action(state: GameState, key: str, action_key: str):
    return next(action for action in actions_for(state, key) if action.key == action_key)


def test_diplomacy_actions_are_available_for_each_neighbour():
    state = GameState()
    for key in state.nations:
        actions = actions_for(state, key)
        assert [action.key for action in actions] == [
            "gift",
            "trade",
            "truce",
            "tribute",
        ]
        assert all(action.title for action in actions)
        assert all(action.enabled or action.reason for action in actions)


def test_gift_spends_money_and_improves_relation():
    state = GameState()
    raven = state.nations["raven"]
    money_before = state.metrics.money
    relation_before = raven.relation

    ok, message = perform_action(state, "raven", "gift")

    assert ok, message
    assert state.metrics.money == money_before - GIFT_COST
    assert raven.relation == relation_before + 8
    assert raven.last_interaction
    assert any("подарок" in entry for entry in state.log)


def test_trade_pact_is_one_time_and_pays_each_turn():
    state = GameState()
    state.nations["gallen"].relation = 20
    money_before = state.metrics.money

    ok, message = perform_action(state, "gallen", "trade")

    assert ok, message
    assert state.metrics.money == money_before - TRADE_COST
    assert state.nations["gallen"].trade_pact
    assert "торговый пакт" in pact_summary(state.nations["gallen"])

    money_before = state.metrics.money
    events = tick_diplomacy(state)
    assert state.metrics.money == money_before + TRADE_PACT_INCOME
    assert any("Торговый пакт" in event for event in events)

    duplicate = _action(state, "gallen", "trade")
    assert not duplicate.enabled
    assert "уже заключён" in duplicate.reason


def test_truce_blocks_raids_and_expires():
    state = GameState()
    state.nations["raven"].relation = 10

    ok, message = perform_action(state, "raven", "truce")

    assert ok, message
    raven = state.nations["raven"]
    assert raven.truce_turns == TRUCE_TURNS
    assert "перемирие" in pact_summary(raven)

    for expected in (2, 1, 0):
        events = tick_diplomacy(state)
        assert raven.truce_turns == expected
        assert events
    assert not raven.truce_turns


def test_tribute_requires_army_and_costs_relation():
    state = GameState()
    raven = state.nations["raven"]
    money_before = state.metrics.money
    raven_money_before = raven.money
    relation_before = raven.relation

    action = _action(state, "raven", "tribute")
    assert action.enabled

    ok, message = perform_action(state, "raven", "tribute")

    assert ok, message
    assert state.metrics.money > money_before
    assert raven.money < raven_money_before
    assert raven.relation == relation_before - 12
    assert "контрибуцию" in message.lower()


def test_unaffordable_actions_are_blocked():
    state = GameState()
    state.metrics.money = 0
    for key in state.nations:
        gift = _action(state, key, "gift")
        assert not gift.enabled
        assert "Не хватает золота" in gift.reason


def test_broken_diplomacy_requests_are_rejected():
    state = GameState()
    ok, message = perform_action(state, "raven", "trade")
    assert not ok
    assert message

    ok, message = perform_action(state, "raven", "unknown")
    assert not ok

    ok, message = perform_action(state, "player", "gift")
    assert not ok
