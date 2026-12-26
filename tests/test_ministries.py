"""Финансирование ведомств: уровни, решения, ежеходное содержание и эффекты."""

from __future__ import annotations

import copy

import pygame
import pytest
from game.decisions import available_decisions, execute_decision
from game.institutions import CATALOG, default_funding_levels
from game.state import GameState

from game import decisions as decisions_cfg
from game import institutions


def _funding_levels(state: GameState, level: int) -> None:
    state.institution_funding = {
        key: level for key in state.institution_funding
    }


def _decision(state: GameState, key: str):
    return next(
        item for item in available_decisions(state) if item.key == key
    )


def test_every_institution_is_fundable_and_has_paid_content():
    funded = CATALOG.funded_cards()
    assert len(funded) == sum(
        len(group.cards)
        for tab in CATALOG.tabs
        for group in tab.groups
    )
    rules = CATALOG.funding
    for card in funded:
        assert card.funding is not None, card.key
        assert card.funding.upkeep > 0, card.key
        assert card.funding.effects, card.key
        assert set(card.funding.effects) <= set(rules.effect_order), card.key
        assert rules.min_level <= default_funding_levels()[card.key] <= rules.max_level
    assert institutions.funding_upkeep(default_funding_levels()) > 0
    assert institutions.funding_effect_text(
        funded[0], rules.initial_level
    )
    assert decisions_cfg._FUNDING["money_cost"] > 0 or (
        decisions_cfg._FUNDING["mana_cost"] > 0
    )


def test_funding_rules_and_card_parser_reject_free_or_empty_data():
    invalid_rules = copy.deepcopy(institutions.DEFAULT_INSTITUTIONS_DATA)
    invalid_rules["funding"]["max_expense_reduction"] = 2.0
    with pytest.raises(ValueError):
        institutions._parse_catalog(invalid_rules)

    invalid_card = copy.deepcopy(institutions.DEFAULT_INSTITUTIONS_DATA)
    invalid_card["tabs"][1]["groups"][0]["cards"][0]["funding"] = {
        "upkeep": 1,
        "effects": {"wellbeing": 0},
    }
    with pytest.raises(ValueError, match="хотя бы один эффект"):
        institutions._parse_catalog(invalid_card)

    invalid_decisions = copy.deepcopy(decisions_cfg.DEFAULT_DECISIONS)
    invalid_decisions["funding"]["money_cost"] = 0
    invalid_decisions["funding"]["mana_cost"] = 0
    with pytest.raises(ValueError, match="платным"):
        decisions_cfg._parse_decisions(invalid_decisions)


def test_card_rendered_adds_funding_and_effect_facts():
    card = CATALOG.card("defense")
    assert card is not None and card.funding is not None
    rules = CATALOG.funding
    rendered = card.rendered({}, funding_level=2)
    labels = [label for label, _value in rendered["facts"]]
    assert rules.funding_label in labels
    assert rules.effect_label in labels
    funding_fact = dict(rendered["facts"])[rules.funding_label]
    assert "2" in funding_fact
    assert str(card.funding.upkeep * 2) in funding_fact
    effect_fact = dict(rendered["facts"])[rules.effect_label]
    assert "Сила армии" in effect_fact

    free = card.rendered({}, funding_level=0)
    free_facts = dict(free["facts"])
    assert free_facts[rules.funding_label] == rules.free_label
    assert free_facts[rules.effect_label] == rules.no_effect_label


def test_funding_decisions_increase_and_decrease_level_for_a_fee():
    state = GameState()
    cost = int(decisions_cfg._FUNDING["money_cost"])
    initial = state.institution_funding["defense"]

    up = _decision(state, "funding:defense:up")
    assert "Уровень" in up.detail and "каждый ход" in up.detail
    assert up.cost_text

    money_before = state.metrics.money
    ok, message = execute_decision(state, up)
    assert ok, message
    assert state.institution_funding["defense"] == initial + 1
    assert state.metrics.money == money_before - cost
    assert message in state.log[-1]

    down = _decision(state, "funding:defense:down")
    money_before = state.metrics.money
    ok, message = execute_decision(state, down)
    assert ok, message
    assert state.institution_funding["defense"] == initial
    assert state.metrics.money == money_before - cost
    assert message in state.log[-1]


def test_funding_decisions_stop_at_bounds_and_recheck_affordability():
    state = GameState()
    rules = CATALOG.funding
    state.institution_funding["defense"] = rules.max_level
    keys = {item.key for item in available_decisions(state)}
    assert "funding:defense:up" not in keys
    assert "funding:defense:down" in keys

    state.institution_funding["defense"] = rules.min_level
    keys = {item.key for item in available_decisions(state)}
    assert "funding:defense:up" in keys
    assert "funding:defense:down" not in keys

    # Устаревшее решение, принятое до изменения уровня, не проходит границу.
    state.institution_funding["defense"] = rules.max_level - 1
    stale_up = _decision(state, "funding:defense:up")
    assert execute_decision(state, stale_up)[0]
    state.institution_funding["defense"] = rules.max_level
    ok, message = execute_decision(state, stale_up)
    assert not ok
    assert message == decisions_cfg._FUNDING["max_reason"]

    state.institution_funding["defense"] = rules.min_level + 1
    stale_down = _decision(state, "funding:defense:down")
    assert execute_decision(state, stale_down)[0]
    state.institution_funding["defense"] = rules.min_level
    ok, message = execute_decision(state, stale_down)
    assert not ok
    assert message == decisions_cfg._FUNDING["min_reason"]


def test_funding_decisions_require_money_and_are_disabled_when_poor():
    state = GameState()
    state.metrics.money = 0
    funding_decisions = [
        item for item in available_decisions(state) if item.action == "funding"
    ]
    assert funding_decisions
    for decision in funding_decisions:
        assert not decision.enabled
        assert decision.reason
        assert decision.cost_text


def test_end_turn_charges_ministry_upkeep_every_turn_and_reports_it():
    state = GameState()
    upkeep = state.funding_upkeep()
    assert upkeep > 0
    for _ in range(2):
        money_before = state.metrics.money
        expected = state.tax_income_preview() - state.total_expenses()
        events = state.end_turn()
        assert state.metrics.money == money_before + expected
        assert any("Содержание ведомств" in line for line in events)
        assert any(str(upkeep) in line for line in events)

    # Увеличение финансирования повышает ежемесячное содержание.
    state.metrics.money = 5000.0
    decision = _decision(state, "funding:defense:up")
    assert execute_decision(state, decision)[0]
    assert state.funding_upkeep() == upkeep + (
        CATALOG.card("defense").funding.upkeep
    )


def test_ministries_affect_army_mana_and_expenses_from_json_rules():
    state = GameState()
    _funding_levels(state, 0)
    base_army = state.army_power()
    base_mana = state.mana_regen()
    base_gross = state.gross_expenses()
    assert state.funding_upkeep() == 0
    assert state.ministry_mana_bonus() == 0
    assert state.expense_saving() == 0
    assert state.total_expenses() == base_gross

    rules = CATALOG.funding
    state.institution_funding["defense"] = rules.max_level
    state.institution_funding["foreign_affairs"] = rules.max_level
    state.institution_funding["infrastructure"] = rules.max_level
    state.ensure_funding()

    effects = state.ministry_effects()
    assert effects["army_power_bonus"] > 0
    assert effects["wellbeing"] > 0
    assert effects["prestige"] > 0
    assert effects["expense_reduction"] > 0
    assert state.army_power() > base_army
    assert state.mana_regen() > base_mana
    assert state.ministry_mana_bonus() == round(
        effects["wellbeing"] * rules.mana_per_wellbeing
        + effects["prestige"] * rules.mana_per_prestige
    )
    assert state.funding_upkeep() > 0
    assert state.gross_expenses() == state.army_upkeep() + state.funding_upkeep()
    assert state.expense_reduction_fraction() <= rules.max_expense_reduction
    assert state.expense_saving() == round(
        state.gross_expenses() * state.expense_reduction_fraction()
    )
    assert state.total_expenses() == state.gross_expenses() - state.expense_saving()
    assert state.total_expenses() < state.gross_expenses()
    assert state.net_income() == state.tax_income_preview() - state.total_expenses()


def test_expense_reduction_is_capped_by_json_rule(monkeypatch):
    import dataclasses

    state = GameState()
    state.institution_funding = {
        key: CATALOG.funding.max_level for key in state.institution_funding
    }
    capped = dataclasses.replace(
        CATALOG, funding=dataclasses.replace(CATALOG.funding, max_expense_reduction=0.05)
    )
    monkeypatch.setattr(institutions, "CATALOG", capped)
    assert state.ministry_effects()["expense_reduction"] > 0.05
    assert state.expense_reduction_fraction() == pytest.approx(0.05)


def test_funding_roundtrip_legacy_defaults_and_validation():
    state = GameState()
    state.institution_funding["culture"] = CATALOG.funding.max_level
    payload = state.to_dict()
    restored = GameState.from_dict(payload)
    assert restored.institution_funding == state.institution_funding
    assert restored.to_dict() == payload

    legacy = GameState().to_dict()
    legacy.pop("institution_funding")
    restored_legacy = GameState.from_dict(legacy)
    assert restored_legacy.institution_funding == default_funding_levels()

    broken = GameState().to_dict()
    broken["institution_funding"]["defense"] = 99
    with pytest.raises(ValueError, match="финансирование"):
        GameState.from_dict(broken)
    broken = GameState().to_dict()
    broken["institution_funding"]["defense"] = True
    with pytest.raises(ValueError, match="финансирование"):
        GameState.from_dict(broken)
    broken = GameState().to_dict()
    broken["institution_funding"] = []
    with pytest.raises(ValueError, match="institution_funding"):
        GameState.from_dict(broken)


def test_ensure_funding_clamps_values_and_drops_unknown_keys():
    state = GameState()
    state.institution_funding = {
        "defense": 99,
        "culture": -5,
        "unknown": 2,
    }
    state.ensure_funding()
    assert state.institution_funding["defense"] == CATALOG.funding.max_level
    assert state.institution_funding["culture"] == CATALOG.funding.min_level
    assert "unknown" not in state.institution_funding
    assert set(state.institution_funding) == set(default_funding_levels())


def test_institutions_screen_has_direct_funding_buttons(app, start_game, click):
    start_game()
    app.go("institutions")
    screen = app.screens["institutions"]
    screen.update(0)
    assert len(screen.funding_buttons) == 2 * len(CATALOG.funded_cards())
    for key, button in screen.funding_buttons.items():
        assert button.label in (
            CATALOG.funding.decrease_label,
            CATALOG.funding.increase_label,
        ), key

    screen.select_tab("government")
    screen.update(0)
    state = app.state
    assert state is not None
    items, _total = screen._layout()
    defense = next(
        item
        for item in items
        if item["kind"] == "card" and item["card"].key == "defense"
    )
    down_rect, up_rect = screen._funding_button_rects(defense["rect"])
    assert screen.view_rect.contains(up_rect)
    assert screen.view_rect.contains(down_rect)

    cost = int(decisions_cfg._FUNDING["money_cost"])
    level = state.institution_funding["defense"]
    money = state.metrics.money
    click(app, up_rect.center)
    assert state.institution_funding["defense"] == level + 1
    assert state.metrics.money == money - cost
    assert state.to_dict()["institution_funding"]["defense"] == level + 1
    assert screen.current_notice() is not None

    screen.update(0)
    items, _total = screen._layout()
    defense = next(
        item
        for item in items
        if item["kind"] == "card" and item["card"].key == "defense"
    )
    down_rect, _up_rect = screen._funding_button_rects(defense["rect"])
    money = state.metrics.money
    click(app, down_rect.center)
    assert state.institution_funding["defense"] == level
    assert state.metrics.money == money - cost


def test_institutions_funding_buttons_respect_bounds_and_empty_treasury(
    app, start_game, click
):
    start_game()
    app.go("institutions")
    screen = app.screens["institutions"]
    screen.select_tab("government")
    screen.update(0)
    state = app.state
    assert state is not None

    state.institution_funding["defense"] = CATALOG.funding.max_level
    screen.update(0)
    assert screen.funding_buttons[("defense", "up")].enabled is False
    assert screen.funding_buttons[("defense", "down")].enabled is True

    items, _total = screen._layout()
    defense = next(
        item
        for item in items
        if item["kind"] == "card" and item["card"].key == "defense"
    )
    _down_rect, up_rect = screen._funding_button_rects(defense["rect"])
    click(app, up_rect.center)
    assert state.institution_funding["defense"] == CATALOG.funding.max_level

    state.metrics.money = 0.0
    state.institution_funding["defense"] = 1
    screen.update(0)
    assert screen.funding_buttons[("defense", "up")].enabled is False
    assert screen.funding_buttons[("defense", "down")].enabled is False
    click(app, up_rect.center)
    assert state.institution_funding["defense"] == 1
    notice = screen.current_notice()
    assert notice is not None and notice[0]


def test_funding_screen_step_field_allows_multi_level_change(
    app, start_game, click, press
):
    start_game()
    app.go("institutions")
    screen = app.screens["institutions"]
    screen.select_tab("government")
    screen.update(0)
    state = app.state
    assert state is not None
    rules = CATALOG.funding

    click(app, screen.funding_step_field.rect.center)
    assert screen.captures_text is True
    press(app, pygame.K_2, "2")
    assert screen.funding_step() == 2
    assert screen._funding_decisions["funding:defense:up"].amount == 2.0
    assert screen._funding_decisions["funding:defense:up"].cost_text

    state.institution_funding["defense"] = rules.initial_level
    state.metrics.money = 1000.0
    screen.update(0)
    items, _total = screen._layout()
    defense = next(
        item
        for item in items
        if item["kind"] == "card" and item["card"].key == "defense"
    )
    _down_rect, up_rect = screen._funding_button_rects(defense["rect"])
    base_cost = int(decisions_cfg._FUNDING["money_cost"])
    click(app, up_rect.center)
    assert state.institution_funding["defense"] == rules.initial_level + 2
    assert state.metrics.money == 1000.0 - base_cost * 2
    assert screen.current_notice() is not None

    # У границы диапазона шаг уменьшается до оставшегося числа уровней.
    state.institution_funding["defense"] = rules.max_level - 1
    screen.update(0)
    decision = screen._funding_decisions["funding:defense:up"]
    assert decision.amount == 1.0
    assert decision.enabled

    # Ввод шага вне диапазона ограничивается правилами JSON.
    screen.set_funding_step(99)
    assert screen.funding_step() == rules.step_max
    screen.set_funding_step(0)
    assert screen.funding_step() == rules.step_min

    click(app, screen.funding_step_field.rect.center)
    assert screen.handle_escape() is True
    assert screen.captures_text is False
