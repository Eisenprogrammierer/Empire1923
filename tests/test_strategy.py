from __future__ import annotations

import pytest
from game.ai import apply_action, choose_action, evaluate_actions
from game.state import (
    STRATEGY_COSTS,
    STRATEGY_DATA,
    STRATEGY_ECONOMY_GOLD,
    STRATEGY_EFFECTS,
    STRATEGY_KEYS,
    STRATEGY_MAGIC_MANA,
    GameState,
)
from game.strategy import (
    allocate,
    apply_strategy_orders,
    effect_text,
    reset_strategy_orders,
    set_target,
    target_label,
)


def test_orders_toggle_without_budget_limit():
    state = GameState()

    for key in STRATEGY_KEYS:
        assert allocate(state, key, 1)[0]
        assert state.strategy[key] == 1
    assert state.strategy_spent == len(STRATEGY_KEYS)

    ok, message = allocate(state, "economy", 1)
    assert not ok
    assert message == "Ничего не изменилось."

    assert allocate(state, "magic", -1)[0]
    assert state.strategy["magic"] == 0
    assert state.strategy_spent == len(STRATEGY_KEYS) - 1

    ok, message = allocate(state, "magic", -1)
    assert not ok
    assert "приказа" in message


def test_invalid_strategy_requests_are_rejected():
    state = GameState()
    assert not allocate(state, "unknown", 1)[0]
    assert not allocate(state, "economy", 0)[0]
    assert not allocate(state, "economy", -1)[0]
    assert not allocate(state, "economy", 4)[0]
    assert not set_target(state, "player")[0]
    assert not set_target(state, "unknown")[0]


def test_effects_are_described_for_each_direction():
    state = GameState()
    for key in ("economy", "military", "magic", "diplomacy"):
        state.strategy = {item: 0 for item in state.strategy}
        state.strategy[key] = 1
        assert effect_text(state, key)
    state.strategy = {"economy": 1, "military": 1, "magic": 0, "diplomacy": 0}
    assert "25" in effect_text(state, "economy")
    assert "10%" in effect_text(state, "military")


def test_apply_orders_changes_metrics_and_relation():
    state = GameState()
    money_before = state.metrics.money
    mana_before = state.metrics.mana
    relation_before = state.nations["gallen"].relation
    state.strategy = {"economy": 1, "military": 0, "magic": 1, "diplomacy": 1}
    set_target(state, "gallen")

    events = apply_strategy_orders(state)

    assert state.metrics.money == money_before + STRATEGY_ECONOMY_GOLD
    assert state.metrics.mana == mana_before + STRATEGY_MAGIC_MANA
    assert state.nations["gallen"].relation == relation_before + 3
    assert any("интендантство" in event.lower() for event in events)
    assert any("дипломатия" in event.lower() for event in events)
    assert target_label(state) == "Союзное Королевство"


def test_orders_are_reset_after_end_turn():
    state = GameState()
    state.strategy = {"economy": 1, "military": 1, "magic": 1, "diplomacy": 0}

    state.end_turn()

    assert state.strategy == {key: 0 for key in STRATEGY_KEYS}
    reset_strategy_orders(state)
    assert state.strategy_spent == 0


def test_military_orders_reduce_raid_damage():
    state = GameState()
    raven = state.nations["raven"]
    state.strategy = {"economy": 0, "military": 1, "magic": 0, "diplomacy": 0}
    raven.army = 200
    raven.relation = -60
    target = state.get_province("golden_harbor")
    assert target is not None
    population_before = target.population

    action = choose_action(state, "raven")
    assert action is not None and action.key == "raid"
    message = apply_action(state, "raven", action)

    assert state.raid_damage_reduction == pytest.approx(0.1)
    assert target.population < population_before
    assert "Оборона смягчила удар на 10%" in message


def test_truce_disables_ai_raids():
    state = GameState()
    raven = state.nations["raven"]
    raven.army = 200
    raven.relation = -60
    raven.truce_turns = 2

    raid = next(action for action in evaluate_actions(state, "raven") if action.key == "raid")
    assert not raid.enabled
    assert "перемирие" in raid.reason.lower()


def test_strategy_is_serialized_and_legacy_payload_gets_defaults():
    state = GameState()
    state.strategy = {
        key: 1 if key in {"economy", "military", "magic"} else 0
        for key in STRATEGY_KEYS
    }
    state.strategy_target = "gallen"
    payload = state.to_dict()
    restored = GameState.from_dict(payload)
    assert restored.strategy == state.strategy
    assert restored.strategy_target == "gallen"

    legacy_points = state.to_dict()
    legacy_points["strategy"] = {
        "economy": 2,
        "military": 3,
        "magic": 0,
        "diplomacy": 0,
    }
    migrated = GameState.from_dict(legacy_points)
    assert migrated.strategy["economy"] == 1
    assert migrated.strategy["military"] == 1
    assert migrated.strategy["magic"] == 0
    assert set(migrated.strategy) == set(STRATEGY_KEYS)

    del payload["strategy"]
    del payload["strategy_target"]
    legacy = GameState.from_dict(payload)
    assert legacy.strategy == {key: 0 for key in STRATEGY_KEYS}
    assert legacy.strategy_target


@pytest.mark.parametrize(
    "mutator",
    [
        lambda data: data["strategy"].update(economy=4),
        lambda data: data["strategy"].update(economy=-1),
        lambda data: data["strategy"].update(magic="много"),
        lambda data: data.update(strategy_target="player"),
        lambda data: data.update(strategy_target="unknown"),
    ],
)
def test_broken_strategy_payload_is_rejected(mutator):
    payload = GameState().to_dict()
    mutator(payload)
    with pytest.raises(ValueError):
        GameState.from_dict(payload)


def test_expanded_orders_have_unique_icons_and_paid_costs():
    assert len(STRATEGY_KEYS) >= 30
    icons = [STRATEGY_DATA["icons"][key] for key in STRATEGY_KEYS]
    assert len(icons) == len(set(icons))
    for key in STRATEGY_KEYS:
        costs = STRATEGY_COSTS[key]
        assert costs["money_cost"] > 0 or costs["mana_cost"] > 0, key
        assert effect_text(GameState(), key), key


def test_all_orders_apply_and_render_combined_effects():
    state = GameState()
    set_target(state, "gallen")
    money_before = state.metrics.money
    mana_before = state.metrics.mana
    people_before = dict(state.metrics.manpower)
    relation_before = state.nations["gallen"].relation
    state.strategy = {key: 1 for key in STRATEGY_KEYS}

    events = apply_strategy_orders(state)

    assert len(events) == len(STRATEGY_KEYS)
    assert all(event and "{" not in event and "}" not in event for event in events)
    money_gain = sum(
        int(STRATEGY_EFFECTS[key].get("money_per_order", 0))
        for key in STRATEGY_KEYS
    )
    mana_gain = sum(
        int(STRATEGY_EFFECTS[key].get("mana_per_order", 0))
        for key in STRATEGY_KEYS
    )
    assert state.metrics.money == money_before + money_gain
    assert state.metrics.mana == mana_before + mana_gain

    manpower_gain: dict[str, int] = {}
    for key in STRATEGY_KEYS:
        raw = STRATEGY_EFFECTS[key].get("manpower_per_order", {})
        for kind, amount in raw.items():
            manpower_gain[kind] = manpower_gain.get(kind, 0) + int(amount)
    for kind, amount in manpower_gain.items():
        assert state.metrics.manpower[kind] == people_before[kind] + amount

    relation_gain = sum(
        int(STRATEGY_EFFECTS[key].get("relation_per_order", 0))
        for key in STRATEGY_KEYS
    )
    assert state.nations["gallen"].relation == min(
        100, relation_before + relation_gain
    )

    raid = sum(
        float(STRATEGY_EFFECTS[key].get("raid_reduction", 0.0))
        for key in STRATEGY_KEYS
    )
    assert state.raid_damage_reduction == pytest.approx(min(1.0, raid))
