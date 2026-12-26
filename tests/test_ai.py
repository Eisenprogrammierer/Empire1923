from __future__ import annotations

from game.ai import ACTION_ORDER, apply_action, choose_action, evaluate_actions, run_ai_turns
from game.state import GameState


def _action(state: GameState, key: str, action_key: str):
    return next(action for action in evaluate_actions(state, key) if action.key == action_key)


def test_all_actions_are_evaluated_and_sorted_by_score():
    state = GameState()
    actions = evaluate_actions(state, "raven")

    assert {action.key for action in actions} == set(ACTION_ORDER)
    assert [action.score for action in actions] == sorted(
        (action.score for action in actions), reverse=True
    )
    assert all(action.title for action in actions)
    assert all(action.enabled or action.reason for action in actions)


def test_initial_neighbours_choose_expected_first_actions():
    state = GameState()

    assert choose_action(state, "raven").key == "recruit"
    assert choose_action(state, "gallen").key == "develop"
    # Дебаффы фракций снижают стартовую армию игрока, угроза для Ильдоа ниже,
    # поэтому он предпочитает развитие укреплению границ.
    assert choose_action(state, "ildoa").key == "develop"


def test_choice_is_deterministic():
    state = GameState()
    first = evaluate_actions(state, "raven")
    second = evaluate_actions(state, "raven")
    assert first == second
    assert choose_action(state, "raven") == choose_action(state, "raven")


def test_recruit_spends_money_and_adds_troops():
    state = GameState()
    raven = state.nations["raven"]
    money_before = raven.money
    army_before = raven.army

    message = apply_action(state, "raven", _action(state, "raven", "recruit"))

    assert raven.money < money_before
    assert raven.army > army_before
    assert "нанимает войска" in message


def test_develop_raises_development_and_population():
    state = GameState()
    raven = state.nations["raven"]
    province = state.get_province("thorn_pass")
    assert province is not None
    money_before = raven.money
    population_before = province.population

    message = apply_action(state, "raven", _action(state, "raven", "develop"))

    assert province.development == 2
    assert province.population > population_before
    assert raven.money < money_before
    assert province.name in message


def test_tax_and_fortify_change_stability():
    state = GameState()
    raven = state.nations["raven"]
    money_before = raven.money
    stability_before = raven.stability

    apply_action(state, "raven", _action(state, "raven", "tax"))
    assert raven.money > money_before
    assert raven.stability < stability_before

    stability_before = raven.stability
    money_before = raven.money
    apply_action(state, "raven", _action(state, "raven", "fortify"))
    assert raven.stability > stability_before
    assert raven.money < money_before


def test_raid_is_locked_until_neighbour_has_enough_troops():
    state = GameState()
    raid = _action(state, "raven", "raid")
    assert not raid.enabled
    assert "армия" in raid.reason.lower()


def test_raid_can_be_chosen_and_hurts_the_player():
    state = GameState()
    raven = state.nations["raven"]
    raven.army = 200
    raven.relation = -60
    target = state.get_province("golden_harbor")
    assert target is not None
    money_before = state.metrics.money
    population_before = target.population

    action = choose_action(state, "raven")

    assert action is not None
    assert action.key == "raid"
    message = apply_action(state, "raven", action)

    assert state.metrics.money < money_before
    assert target.population < population_before
    assert raven.relation == -68
    assert "рейд" in message.lower()


def test_run_ai_turns_updates_every_neighbour_and_reports_events():
    state = GameState()
    events = run_ai_turns(state)

    assert len(events) >= len(state.foreign_nations)
    for nation in state.foreign_nations:
        assert nation.last_action
        assert nation.last_score > 0
    assert any("Франсуаская Республика" in event for event in events)


def test_end_turn_includes_ai_events_in_reports_and_log():
    state = GameState()
    events = state.end_turn()

    assert any("Франсуаская Республика" in event for event in events)
    assert state.reports == events
    assert any("Франсуаская Республика" in entry for entry in state.log)
    assert events[-1].startswith("Начался ход 2")
