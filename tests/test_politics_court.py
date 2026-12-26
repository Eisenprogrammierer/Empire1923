"""Верховный Суд: правила из JSON, детерминизм, сроки и отмена указов."""

from __future__ import annotations

import copy

import pytest

from game.campaign.state import GameState, PoliticalAct
from game.core.content import render
from game.politics import actions
from game.politics.actions import CATALOG, DEFAULT_POLITICS_DATA


def _data() -> dict:
    return copy.deepcopy(DEFAULT_POLITICS_DATA)


def _state(money: float = 1000, mana: float = 100) -> GameState:
    state = GameState()
    state.metrics.money = money
    state.metrics.mana = mana
    return state


def test_court_rules_are_parsed_from_json_with_texts_and_consequences():
    court = CATALOG.court
    raw = DEFAULT_POLITICS_DATA["court"]
    assert court.review_turns_default == raw["review_turns_default"] == 5
    assert court.review_turns_min == raw["review_turns_min"] == 1
    assert court.review_turns_max == raw["review_turns_max"] == 12
    assert court.decision_salt == raw["decision_salt"]
    assert court.decision_precision == raw["decision_precision"] == 1_000_000
    assert court.risk_min == 0.0 and court.risk_max == 1.0
    assert court.overturn_money_penalty == raw["overturn_money_penalty"] == 35
    assert court.overturn_support_people == raw["overturn_support"]["people"]
    assert (
        court.overturn_support_institutions
        == raw["overturn_support"]["institutions"]
    )
    assert set(court.status_labels) == {
        "active_decree",
        "active_law",
        "on_review",
        "overturned",
    }
    assert set(court.decision_texts) == {"scheduled", "upheld", "overturned"}
    assert {key: court.decision_texts[key] for key in court.decision_texts} == (
        raw["decision_texts"]
    )


def test_court_rules_validation_rejects_broken_fields():
    data = _data()
    data["court"]["decision_precision"] = 1
    with pytest.raises(ValueError, match="decision_precision"):
        actions._parse_catalog(data)

    data = _data()
    data["court"]["decision_salt"] = ""
    with pytest.raises(ValueError, match="decision_salt"):
        actions._parse_catalog(data)

    data = _data()
    data["court"]["overturn_money_penalty"] = -1
    with pytest.raises(ValueError, match="overturn_money_penalty"):
        actions._parse_catalog(data)

    data = _data()
    del data["court"]["decision_salt"]
    with pytest.raises(ValueError, match="decision_salt"):
        actions._parse_catalog(data)

    data = _data()
    del data["court"]["status_labels"]["overturned"]
    with pytest.raises(ValueError, match="overturned"):
        actions._parse_catalog(data)

    data = _data()
    data["court"]["decision_texts"]["upheld"] = ""
    with pytest.raises(ValueError, match="upheld"):
        actions._parse_catalog(data)

    data = _data()
    data["court"]["overturn_support"]["institutions"]["unknown"] = 1
    with pytest.raises(ValueError, match="институт"):
        actions._parse_catalog(data)


def test_deterministic_roll_depends_only_on_saved_fields_and_risk():
    court = CATALOG.court
    roll = court.roll("press_censorship", 1, 5)
    assert roll == court.roll("press_censorship", 1, 5)
    assert 0 <= roll < court.decision_precision
    outcomes = {
        court.roll(key, enacted, review)
        for key in CATALOG.actions
        for enacted in (1, 2, 7)
        for review in (5, 8, 12)
    }
    assert len(outcomes) > 1
    assert court.roll("press_censorship", 1, 5) != court.roll(
        "press_censorship", 2, 5
    )

    assert not court.should_overturn("press_censorship", 0.0, 1, 5)
    assert court.should_overturn("press_censorship", 1.0, 1, 5)
    assert not court.should_overturn("press_censorship", -5.0, 1, 5)
    assert court.should_overturn("press_censorship", 5.0, 1, 5)

    exact = roll / court.decision_precision
    assert not court.should_overturn("press_censorship", exact, 1, 5)
    assert court.should_overturn(
        "press_censorship", (roll + 1) / court.decision_precision, 1, 5
    )
    assert court.should_overturn("press_censorship", exact, 1, 5) is (
        roll < round(exact * court.decision_precision)
    )


def test_review_keeps_pending_until_due_and_upheld_moves_to_active():
    state = _state()
    action = CATALOG.actions["press_censorship"]
    assert state.enact_political_action("press_censorship", "decree")[0]
    act = state.review_decrees[0]
    assert act.review_turn == 5

    state.turn = 4
    assert state.review_political_decrees() == []
    assert state.review_decrees == [act]
    assert state.active_decrees == []

    state.turn = 5
    events = state.review_political_decrees()
    assert events == [
        render(CATALOG.court.decision_texts["upheld"], name=action.name)
    ]
    assert state.review_decrees == []
    assert state.active_decrees == [act]
    assert state.enacted_laws == []
    assert state.political_action_section("press_censorship") == "active_decree"
    assert state.political_rule_effect("stability_per_turn") == pytest.approx(
        1.0
    )
    assert state.review_political_decrees() == []


def test_overturned_decree_moves_to_status_removes_effect_and_pays_penalty():
    state = _state()
    action = CATALOG.actions["labor_charter"]
    income_before = state.tax_income_preview()
    saving_before = state.expense_reduction_fraction()
    assert state.enact_political_action("labor_charter", "decree")[0]
    act = state.review_decrees[0]
    assert act.review_turn == 7
    money_before_review = state.metrics.money
    assert money_before_review == pytest.approx(1000 - action.money_cost)
    assert state.tax_income_preview() > income_before
    assert state.expense_reduction_fraction() == pytest.approx(
        saving_before + 0.02
    )

    state.turn = 7
    events = state.review_political_decrees()
    decision = render(
        CATALOG.court.decision_texts["overturned"], name=action.name
    )
    penalty = render(
        CATALOG.messages["court_penalty"],
        money=CATALOG.court.overturn_money_penalty,
    )
    assert events[0] == decision
    assert events[-1] == penalty
    assert len(events) == 9
    assert "Рабочие: 65 / 100 → 53 / 100 (−12)." in events
    assert state.support_people == {
        "workers": 53.0,
        "peasants": 58.0,
        "intelligentsia": 54.0,
        "military": 64.0,
        "clergy": 58.0,
        "officials": 49.0,
    }
    assert state.support_institutions == {
        "supreme_council": 53.0,
        "government": 48.0,
        "army": 62.0,
        "synod": 58.0,
        "court": 59.0,
    }
    assert state.review_decrees == []
    assert state.active_decrees == []
    assert state.enacted_laws == []
    assert state.overturned_decrees == [act]
    assert state.active_political_acts() == []
    assert state.metrics.money == pytest.approx(
        money_before_review - CATALOG.court.overturn_money_penalty
    )
    assert state.political_action_section("labor_charter") == "overturned"
    assert state.political_rule_effect("income_percent") == 0.0
    assert state.political_rule_effect("expense_reduction") == 0.0
    assert state.tax_income_preview() == income_before
    assert state.expense_reduction_fraction() == pytest.approx(saving_before)

    snapshot = copy.deepcopy(state.to_dict())
    log_before = list(state.log)
    assert state.review_political_decrees() == []
    assert state.to_dict() == snapshot
    for mode in ("decree", "law"):
        ok, message = state.enact_political_action("labor_charter", mode)
        assert not ok
        assert message == CATALOG.reasons["overturned"]
    assert state.to_dict() == snapshot
    assert state.log == log_before


def test_law_with_risk_is_never_reviewed_or_overturned():
    state = _state()
    assert state.enact_political_action("labor_charter", "law")[0]
    assert state.review_decrees == []
    income = state.tax_income_preview()
    state.turn = 100
    assert state.review_political_decrees() == []
    assert state.tax_income_preview() == income
    assert state.political_rule_effect("income_percent") == pytest.approx(0.02)
    assert state.enacted_laws == [
        PoliticalAct("labor_charter", "law", 1, 0)
    ]
    assert state.overturned_decrees == []


def test_overturn_penalty_is_capped_by_treasury_and_never_repeats():
    state = _state()
    assert state.enact_political_action("labor_charter", "decree")[0]
    state.metrics.money = 10.0
    state.turn = 7
    events = state.review_political_decrees()
    assert events[-1] == render(
        CATALOG.messages["court_penalty"], money=10
    )
    assert state.metrics.money == 0.0
    assert state.political_action_section("labor_charter") == "overturned"
    snapshot = copy.deepcopy(state.to_dict())
    assert state.review_political_decrees() == []
    assert state.to_dict() == snapshot

    empty = _state()
    assert empty.enact_political_action("church_policy", "decree")[0]
    empty.metrics.money = 0.0
    empty.turn = 6
    events = empty.review_political_decrees()
    assert events[0] == render(
        CATALOG.court.decision_texts["overturned"],
        name=CATALOG.actions["church_policy"].name,
    )
    assert len(events) == 10
    assert not any("казна" in event for event in events)
    assert empty.support_people["workers"] == 53.0
    assert empty.support_people["peasants"] == 58.0
    assert empty.support_people["intelligentsia"] == 54.0
    assert empty.support_people["clergy"] == 58.0
    assert empty.support_people["officials"] == 49.0
    assert empty.support_institutions["supreme_council"] == 53.0
    assert empty.support_institutions["government"] == 48.0
    assert empty.support_institutions["synod"] == 58.0
    assert empty.support_institutions["court"] == 59.0
    assert empty.metrics.money == 0.0
    assert empty.overturned_decrees
    assert empty.review_political_decrees() == []


def test_overturn_keeps_other_active_acts_and_laws_intact():
    state = _state(money=5000, mana=1000)
    assert state.enact_political_action("martial_law", "decree")[0]
    assert state.enact_political_action("land_reform", "law")[0]
    assert state.enact_political_action("labor_charter", "decree")[0]
    martial = next(a for a in state.active_decrees if a.action == "martial_law")
    land = next(a for a in state.enacted_laws if a.action == "land_reform")
    labor = next(a for a in state.review_decrees if a.action == "labor_charter")

    state.turn = 7
    events = state.review_political_decrees()
    assert render(
        CATALOG.court.decision_texts["overturned"],
        name=CATALOG.actions["labor_charter"].name,
    ) in events
    assert state.active_decrees == [martial]
    assert state.enacted_laws == [land]
    assert state.overturned_decrees == [labor]
    effects = state.political_rule_effects()
    assert effects["army_power_percent"] == pytest.approx(0.05)
    assert effects["birth_rate_bonus"] == pytest.approx(0.002)
    assert "income_percent" not in effects
    assert "expense_reduction" not in effects

    restored = GameState.from_dict(state.to_dict())
    assert restored.to_dict() == state.to_dict()
    assert restored.active_decrees == state.active_decrees
    assert restored.enacted_laws == state.enacted_laws
    assert restored.overturned_decrees == state.overturned_decrees
    assert restored.political_rule_effects() == effects


def test_court_decision_is_reproducible_after_save_and_load():
    state = _state()
    assert state.enact_political_action("labor_charter", "decree")[0]
    restored = GameState.from_dict(state.to_dict())
    assert restored.review_decrees == state.review_decrees
    state.turn = 7
    restored.turn = 7

    events = state.review_political_decrees()
    assert events == restored.review_political_decrees()
    assert len(events) == 9
    assert state.overturned_decrees == restored.overturned_decrees
    assert state.support_people == restored.support_people
    assert state.support_institutions == restored.support_institutions
    assert state.to_dict() == restored.to_dict()
    reloaded = GameState.from_dict(restored.to_dict())
    assert reloaded.review_decrees == []
    assert reloaded.overturned_decrees == state.overturned_decrees
    money = reloaded.metrics.money
    assert reloaded.review_political_decrees() == []
    assert reloaded.metrics.money == money
    assert reloaded.to_dict() == state.to_dict()


def test_end_turn_logs_and_reports_due_court_decision():
    state = _state(money=10_000, mana=100)
    action = CATALOG.actions["labor_charter"]
    assert state.enact_political_action("labor_charter", "decree")[0]
    state.turn = 5
    earlier = state.end_turn()
    assert state.turn == 6
    assert state.review_decrees
    decision = render(
        CATALOG.court.decision_texts["overturned"], name=action.name
    )
    penalty = render(
        CATALOG.messages["court_penalty"],
        money=CATALOG.court.overturn_money_penalty,
    )
    assert decision not in earlier
    assert penalty not in earlier
    assert decision not in state.log

    events = state.end_turn()
    assert state.turn == 7
    assert decision in events
    assert penalty in events
    assert state.reports == events
    assert decision in state.reports
    assert penalty in state.reports
    assert decision in state.log
    assert penalty in state.log
    assert any("Рабочие: 65 / 100 → 53 / 100" in line for line in events)
    assert state.support_people["workers"] == 53.0
    assert state.review_decrees == []
    assert state.political_action_section("labor_charter") == "overturned"
    assert state.political_rule_effect("income_percent") == 0.0
    assert state.political_rule_effect("expense_reduction") == 0.0


def _overturned_state() -> GameState:
    state = _state()
    assert state.enact_political_action("labor_charter", "decree")[0]
    state.turn = 7
    state.review_political_decrees()
    assert state.overturned_decrees
    return state


def test_overturned_list_serialization_migration_and_validation():
    state = _overturned_state()
    payload = state.to_dict()
    assert payload["overturned_decrees"] == [
        {
            "action": "labor_charter",
            "mode": "decree",
            "enacted_turn": 1,
            "review_turn": 7,
        }
    ]
    restored = GameState.from_dict(payload)
    assert restored.to_dict() == payload

    legacy = copy.deepcopy(payload)
    del legacy["overturned_decrees"]
    migrated = GameState.from_dict(legacy)
    assert migrated.overturned_decrees == []
    assert migrated.to_dict()["overturned_decrees"] == []

    broken = copy.deepcopy(payload)
    broken["overturned_decrees"] = {}
    with pytest.raises(ValueError, match="списком"):
        GameState.from_dict(broken)

    broken = copy.deepcopy(payload)
    broken["overturned_decrees"][0]["action"] = "martial_law"
    with pytest.raises(ValueError, match="не подлежит"):
        GameState.from_dict(broken)

    broken = copy.deepcopy(payload)
    broken["overturned_decrees"][0]["mode"] = "law"
    with pytest.raises(ValueError, match="режим"):
        GameState.from_dict(broken)

    broken = copy.deepcopy(payload)
    broken["overturned_decrees"][0]["action"] = "land_reform"
    with pytest.raises(ValueError, match="указом"):
        GameState.from_dict(broken)

    broken = copy.deepcopy(payload)
    broken["overturned_decrees"][0]["review_turn"] = 8
    with pytest.raises(ValueError, match="равняться"):
        GameState.from_dict(broken)

    broken = copy.deepcopy(payload)
    broken["overturned_decrees"][0]["enacted_turn"] = 3
    broken["overturned_decrees"][0]["review_turn"] = 9
    with pytest.raises(ValueError, match="позже текущего хода"):
        GameState.from_dict(broken)

    broken = copy.deepcopy(payload)
    broken["active_decrees"] = [copy.deepcopy(payload["overturned_decrees"][0])]
    with pytest.raises(ValueError, match="уже указано"):
        GameState.from_dict(broken)
