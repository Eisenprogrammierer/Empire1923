"""FSM-советник: сценарии из JSON, переходы, условия и контекст державы."""

from __future__ import annotations

import copy
import json

from game import content, fsm
from game.state import STRATEGY_LABELS, GameState


def test_catalog_starts_at_root_and_has_scenarios():
    assert fsm.CATALOG.initial_state == "root"
    assert fsm.CATALOG.greeting
    assert fsm.CATALOG.fallback
    assert {scenario.key for scenario in fsm.CATALOG.scenarios} >= {
        "overview",
        "treasury",
        "fronts",
        "magic",
        "strategy",
        "help",
    }
    assert fsm.CATALOG.screen["header"]


def test_every_state_and_transition_resolves():
    catalog = fsm.CATALOG
    for state_key, state in catalog.states.items():
        context = fsm.build_context(GameState())
        reply = state.reply(context)
        assert reply.strip(), state_key
        assert "{" not in reply, state_key
        for transition in state.transitions:
            assert transition.target in catalog.states, (state_key, transition.target)
    for scenario in catalog.scenarios:
        assert scenario.entry in catalog.states, scenario.key
        assert scenario.label and scenario.keywords
    for transition in catalog.global_transitions:
        assert transition.target in catalog.states


def test_keyword_starts_scenario_and_condition_changes_reply():
    machine = fsm.FiniteStateMachine()
    state = GameState()
    context = fsm.build_context(state)

    reply = machine.handle("Что делать с казной?", context)

    assert machine.state_key == "treasury"
    assert "Казна" in reply
    assert "убыточен" not in reply

    assert context["expenses"] == str(state.total_expenses())
    assert context["ministry_upkeep"] == str(state.funding_upkeep())
    assert context["saving"] == str(state.expense_saving())
    assert context["balance"] == str(state.net_income())

    poor = GameState()
    poor.metrics.money = 5.0
    poor_reply = fsm.FiniteStateMachine().handle(
        "Что делать с казной?", fsm.build_context(poor)
    )
    assert "не хватает даже на содержание армии" in poor_reply


def test_unknown_question_returns_fallback_and_keeps_state():
    machine = fsm.FiniteStateMachine()
    context = fsm.build_context(GameState())
    machine.handle("магия", context)
    current = machine.state_key

    reply = machine.handle("абракадабра без ключевых слов", context)

    assert machine.state_key == current
    assert reply == fsm.CATALOG.fallback


def test_options_offer_scenarios_and_global_return():
    machine = fsm.FiniteStateMachine()
    root_labels = [label for label, _transition in machine.options()]
    assert "Оцени положение Империи." in root_labels
    assert "В начало" not in root_labels

    machine.handle("магия", fsm.build_context(GameState()))
    labels = [label for label, _transition in machine.options()]
    assert "Что применить?" in labels
    assert "В начало" in labels


def test_choose_applies_transition_and_reset_restores_greeting():
    machine = fsm.FiniteStateMachine()
    context = fsm.build_context(GameState())
    machine.handle("магия", context)
    transition = next(
        item for item in machine.state.transitions if item.target == "magic_advice"
    )

    reply = machine.choose(transition, context)
    assert machine.state_key == "magic_advice"
    assert "Маны" in reply

    greeting = machine.reset()
    assert greeting == fsm.CATALOG.greeting
    assert machine.state_key == "root"
    assert machine.is_initial


def test_context_reflects_current_state():
    state = GameState()
    state.strategy["economy"] = 1
    state.strategy_target = "gallen"
    context = fsm.build_context(state)

    assert context["turn"] == "1"
    assert context["nation"] == state.nation_name
    assert context["strategy_orders"] == STRATEGY_LABELS["economy"]
    assert context["diplomacy_target"]
    assert context["money"] == str(round(state.metrics.money))

    depleted = GameState()
    depleted.metrics.mana = 3.0
    machine = fsm.FiniteStateMachine()
    machine.handle("магия", fsm.build_context(depleted))
    advice = machine.handle("что применить?", fsm.build_context(depleted))
    assert "Маны 3" in advice


def test_custom_scenario_from_json_works_without_code_changes(tmp_path):
    data = copy.deepcopy(fsm.DEFAULT_COUNCIL_DATA)
    data["scenarios"].append(
        {
            "key": "custom",
            "label": "Проверить новый сценарий.",
            "entry": "custom_state",
            "keywords": ["тестовая тема"],
            "description": "Сценарий из JSON.",
        }
    )
    data["states"]["custom_state"] = {
        "label": "Новый шаг",
        "lines": ["Ход {turn}, казна {money}. Новый сценарий работает."],
        "transitions": [],
    }
    (tmp_path / "council.json").write_text(
        json.dumps(data, ensure_ascii=False), encoding="utf-8"
    )

    loader = content.ConfigLoader(tmp_path)
    catalog = loader.load_validated(
        "council",
        fsm.DEFAULT_COUNCIL_DATA,
        fsm._parse_catalog,
    )
    machine = fsm.FiniteStateMachine(catalog)
    reply = machine.handle("тестовая тема", fsm.build_context(GameState()))

    assert machine.state_key == "custom_state"
    assert "Новый сценарий работает" in reply
    assert "Ход 1" in reply


def test_invalid_council_json_falls_back_to_snapshot(tmp_path):
    (tmp_path / "council.json").write_text('{"greeting": 5}', encoding="utf-8")
    loader = content.ConfigLoader(tmp_path)
    catalog = loader.load_validated(
        "council",
        fsm.DEFAULT_COUNCIL_DATA,
        fsm._parse_catalog,
    )

    assert loader.warnings()
    assert catalog.greeting == fsm.DEFAULT_COUNCIL_DATA["greeting"]
    assert catalog.initial_state == "root"
