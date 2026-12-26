"""Принятие политических актов: режимы, стоимость, эффекты, лог и повтор."""

from __future__ import annotations

import copy
import dataclasses

import pytest
from game.spells import SPELLS

from game.campaign.state import GameState, PoliticalAct
from game.core.content import render
from game.politics.actions import (
    CATALOG,
    initial_support_institutions,
    initial_support_people,
)
from game.society import demography_core


def _state(money: float = 1000, mana: float = 100) -> GameState:
    state = GameState()
    state.metrics.money = money
    state.metrics.mana = mana
    return state


def _enact(state: GameState, key: str, mode: str) -> tuple[bool, str]:
    return state.enact_political_action(key, mode)


def _format_number(value: float) -> str:
    rounded = round(float(value), 2)
    if abs(rounded - round(rounded)) < 1e-9:
        return str(round(rounded))
    return f"{rounded:.2f}".rstrip("0").rstrip(".")


def _support_line(label: str, before: float, after: float) -> str:
    rules = CATALOG.support
    delta = after - before
    sign = "+" if delta > 0 else "−"
    return render(
        CATALOG.messages["support_changed"],
        label=label,
        before=render(
            rules.value_format,
            value=_format_number(before),
            max=_format_number(rules.max),
        ),
        after=render(
            rules.value_format,
            value=_format_number(after),
            max=_format_number(rules.max),
        ),
        delta=render(
            rules.delta_format,
            sign=sign,
            delta=_format_number(abs(delta)),
        ),
    )


def test_law_mode_enacts_law_spends_once_and_applies_rule_immediately():
    state = GameState()
    action = CATALOG.actions["land_reform"]
    money_before = state.metrics.money
    mana_before = state.metrics.mana
    birth_before, _ = demography_core.rates_for(state)
    log_before = list(state.log)

    ok, message = _enact(state, "land_reform", "law")

    assert ok
    assert message == render(
        CATALOG.messages["law_enacted"], name=action.name
    )
    assert state.metrics.money == money_before - action.money_cost
    assert state.metrics.mana == mana_before - action.mana_cost
    assert state.enacted_laws == [
        PoliticalAct("land_reform", "law", state.turn, 0)
    ]
    assert state.active_decrees == []
    assert state.review_decrees == []
    changes = [
        _support_line(
            CATALOG.support.people["workers"].label, 55, 59
        ),
        _support_line(
            CATALOG.support.people["peasants"].label, 60, 70
        ),
        _support_line(
            CATALOG.support.people["intelligentsia"].label, 52, 54
        ),
        _support_line(
            CATALOG.support.people["officials"].label, 50, 48
        ),
        _support_line(
            CATALOG.support.institutions["supreme_council"].label, 55, 57
        ),
        _support_line(
            CATALOG.support.institutions["government"].label, 50, 51
        ),
        _support_line(
            CATALOG.support.institutions["court"].label, 56, 57
        ),
    ]
    assert state.log == [*log_before, message, *changes]
    assert state.support_people == {
        "workers": 59.0,
        "peasants": 70.0,
        "intelligentsia": 54.0,
        "military": 64.0,
        "clergy": 58.0,
        "officials": 48.0,
    }
    assert state.support_institutions == {
        "supreme_council": 57.0,
        "government": 51.0,
        "army": 62.0,
        "synod": 58.0,
        "court": 57.0,
    }
    assert state.political_rule_effect("birth_rate_bonus") == pytest.approx(
        0.002
    )
    birth_after, _ = demography_core.rates_for(state)
    assert birth_after == pytest.approx(birth_before + 0.002)


def test_decree_without_risk_enacts_immediately_and_boosts_army():
    state = GameState()
    action = CATALOG.actions["martial_law"]
    money_before = state.metrics.money
    mana_before = state.metrics.mana
    power_before = state.army_power()

    ok, message = _enact(state, "martial_law", "decree")

    assert ok
    assert message == render(
        CATALOG.messages["decree_enacted"], name=action.name
    )
    assert state.metrics.money == money_before - action.money_cost
    assert state.metrics.mana == mana_before - action.mana_cost
    assert state.active_decrees == [
        PoliticalAct("martial_law", "decree", state.turn, 0)
    ]
    assert state.enacted_laws == []
    assert state.review_decrees == []
    assert message in state.log
    assert state.log[-9] == message
    assert state.log[-3:] == [
        _support_line(
            CATALOG.support.institutions["supreme_council"].label, 55, 50
        ),
        _support_line(
            CATALOG.support.institutions["army"].label, 62, 65
        ),
        _support_line(
            CATALOG.support.institutions["court"].label, 56, 53
        ),
    ]
    assert state.support_people["workers"] == 47.0
    assert state.support_people["peasants"] == 56.0
    assert state.support_people["intelligentsia"] == 46.0
    assert state.support_people["military"] == 74.0
    assert state.support_people["officials"] == 54.0
    assert state.support_institutions["supreme_council"] == 50.0
    assert state.support_institutions["court"] == 53.0
    assert state.support_institutions["army"] == 65.0
    assert state.political_action_section("martial_law") == "active_decree"
    assert state.political_rule_effect("army_power_percent") == pytest.approx(
        0.05
    )
    assert state.army_power() > power_before


def test_risky_decree_is_scheduled_for_court_but_effect_is_active_now():
    state = _state()
    state.turn = 7
    action = CATALOG.actions["press_censorship"]
    mana_before = state.metrics.mana

    ok, message = _enact(state, "press_censorship", "decree")

    assert ok
    assert message == render(
        CATALOG.messages["decree_enacted"], name=action.name
    )
    assert state.metrics.mana == mana_before - action.mana_cost
    assert state.active_decrees == []
    assert state.enacted_laws == []
    assert state.review_decrees == [
        PoliticalAct(
            "press_censorship",
            "decree",
            state.turn,
            state.turn + action.review_turns,
        )
    ]
    assert state.review_decrees[0].review_turn == 11
    scheduled = render(
        CATALOG.messages["decree_review_scheduled"],
        name=action.name,
        turns=action.review_turns,
    )
    assert state.log[-1] == scheduled
    assert state.log[-8] == message
    assert state.log[-7:-1] == [
        _support_line(
            CATALOG.support.people["workers"].label, 55, 52
        ),
        _support_line(
            CATALOG.support.people["intelligentsia"].label, 52, 44
        ),
        _support_line(
            CATALOG.support.people["officials"].label, 50, 55
        ),
        _support_line(
            CATALOG.support.institutions["supreme_council"].label, 55, 52
        ),
        _support_line(
            CATALOG.support.institutions["government"].label, 50, 52
        ),
        _support_line(
            CATALOG.support.institutions["court"].label, 56, 54
        ),
    ]
    assert state.support_people["workers"] == 52.0
    assert state.support_people["intelligentsia"] == 44.0
    assert state.support_people["officials"] == 55.0
    assert state.support_institutions["government"] == 52.0
    assert state.support_institutions["supreme_council"] == 52.0
    assert state.support_institutions["court"] == 54.0
    assert state.political_action_section("press_censorship") == "on_review"
    assert state.political_rule_effect("stability_per_turn") == pytest.approx(
        1.0
    )
    assert state.political_rule_effect("stability_per_turn") > 0
    assert [act.action for act in state.active_political_acts()] == [
        "press_censorship"
    ]

    restored = GameState.from_dict(state.to_dict())
    assert restored.review_decrees == state.review_decrees
    assert restored.political_rule_effect("stability_per_turn") == pytest.approx(
        1.0
    )


def test_risky_action_passed_as_law_avoids_review_and_changes_economy():
    state = GameState()
    action = CATALOG.actions["labor_charter"]
    income_before = state.tax_income_preview()
    saving_before = state.expense_reduction_fraction()
    net_before = state.net_income()

    ok, message = _enact(state, "labor_charter", "law")

    assert ok
    assert message == render(
        CATALOG.messages["law_enacted"], name=action.name
    )
    assert state.review_decrees == []
    assert state.active_decrees == []
    assert state.enacted_laws == [
        PoliticalAct("labor_charter", "law", state.turn, 0)
    ]
    assert state.enacted_laws[0].review_turn == 0
    assert state.political_action_section("labor_charter") == "active_law"
    assert state.political_rule_effect("income_percent") == pytest.approx(
        0.02
    )
    assert state.political_rule_effect("expense_reduction") == pytest.approx(
        0.02
    )
    assert state.tax_income_preview() > income_before
    assert state.expense_reduction_fraction() == pytest.approx(
        saving_before + 0.02
    )
    assert state.net_income() > net_before


def test_church_policy_risky_decree_raises_mana_regen_immediately():
    state = GameState()
    action = CATALOG.actions["church_policy"]
    regen_before = state.mana_regen()

    ok, _message = _enact(state, "church_policy", "decree")

    assert ok
    assert state.review_decrees == [
        PoliticalAct(
            "church_policy",
            "decree",
            state.turn,
            state.turn + action.review_turns,
        )
    ]
    # Политика снимает дебафф духовенства (+1 к мане) и даёт правило (+1).
    assert state.faction_debuff_for("clergy") is None
    assert state.mana_regen() == regen_before + 2


def test_action_modes_are_enforced_from_catalog():
    state = GameState()
    reasons = CATALOG.reasons

    assert (
        state.political_action_block_reason("land_reform", "decree")
        == reasons["law_only"]
    )
    assert (
        state.political_action_block_reason("martial_law", "law")
        == reasons["mode_not_allowed"]
    )
    assert (
        state.political_action_block_reason("press_censorship", "decree")
        == ""
    )
    assert (
        state.political_action_block_reason("press_censorship", "law") == ""
    )
    assert state.political_action_block_reason("missing", "law") == (
        reasons["unknown_action"]
    )
    assert state.political_action_block_reason(
        "land_reform", "veto"
    ) == reasons["invalid_mode"]

    snapshot = copy.deepcopy(state.to_dict())
    for key, mode, expected in (
        ("land_reform", "decree", reasons["law_only"]),
        ("martial_law", "law", reasons["mode_not_allowed"]),
        ("missing", "decree", reasons["unknown_action"]),
        ("land_reform", "veto", reasons["invalid_mode"]),
    ):
        ok, message = _enact(state, key, mode)
        assert not ok
        assert message == expected
    assert state.to_dict() == snapshot


def test_decree_not_allowed_reason_for_non_law_action(monkeypatch):
    action = CATALOG.actions["land_reform"]
    variant = dataclasses.replace(action, law_required=False)
    monkeypatch.setitem(CATALOG.actions, "land_reform", variant)
    state = GameState()

    assert (
        state.political_action_block_reason("land_reform", "decree")
        == CATALOG.reasons["decree_not_allowed"]
    )
    ok, message = _enact(state, "land_reform", "decree")
    assert not ok
    assert message == CATALOG.reasons["decree_not_allowed"]


def test_insufficient_funds_are_atomic_and_report_gold_or_mana():
    state = _state(money=1000, mana=10)
    snapshot = copy.deepcopy(state.to_dict())

    ok, message = _enact(state, "press_censorship", "decree")

    assert not ok
    assert message == render(CATALOG.reasons["not_enough_mana"], cost=15)
    assert state.metrics.money == 1000
    assert state.metrics.mana == 10
    assert state.active_decrees == []
    assert state.review_decrees == []
    assert state.enacted_laws == []
    assert state.to_dict() == snapshot

    state = _state(money=179, mana=100)
    ok, message = _enact(state, "martial_law", "decree")
    assert not ok
    assert message == render(CATALOG.reasons["not_enough_gold"], cost=180)
    assert state.metrics.money == 179
    assert state.metrics.mana == 100
    assert state.active_decrees == []

    state = _state(money=100, mana=10)
    ok, message = _enact(state, "martial_law", "decree")
    assert not ok
    assert message == render(CATALOG.reasons["not_enough_gold"], cost=180)
    assert state.metrics.mana == 10
    assert state.active_decrees == []

    state = _state(money=0, mana=0)
    ok, message = _enact(state, "land_reform", "law")
    assert not ok
    assert message == render(CATALOG.reasons["not_enough_gold"], cost=140)
    assert state.metrics.money == 0
    assert state.enacted_laws == []


def test_repeated_adoption_is_rejected_without_spending_or_logging():
    state = GameState()
    ok, _first = _enact(state, "press_censorship", "decree")
    assert ok
    money_after_first = state.metrics.money
    mana_after_first = state.metrics.mana
    log_after_first = list(state.log)

    for mode, expected in (
        ("decree", CATALOG.reasons["on_review"]),
        ("law", CATALOG.reasons["on_review"]),
    ):
        ok, message = _enact(state, "press_censorship", mode)
        assert not ok
        assert message == expected
    assert state.metrics.money == money_after_first
    assert state.metrics.mana == mana_after_first
    assert state.log == log_after_first
    assert len(state.review_decrees) == 1

    state = GameState()
    assert _enact(state, "martial_law", "decree")[0]
    money_after = state.metrics.money
    log_after = list(state.log)
    ok, message = _enact(state, "martial_law", "decree")
    assert not ok
    assert message == CATALOG.reasons["already_active"]
    assert state.metrics.money == money_after
    assert state.log == log_after
    assert len(state.active_decrees) == 1

    state = GameState()
    assert _enact(state, "land_reform", "law")[0]
    ok, message = _enact(state, "land_reform", "law")
    assert not ok
    assert message == CATALOG.reasons["already_active"]
    assert len(state.enacted_laws) == 1

    state = GameState()
    assert _enact(state, "labor_charter", "law")[0]
    ok, message = _enact(state, "labor_charter", "decree")
    assert not ok
    assert message == CATALOG.reasons["already_active"]
    assert state.review_decrees == []
    assert len(state.enacted_laws) == 1


def test_enactment_sequence_is_deterministic_and_roundtrips():
    sequence = (
        ("martial_law", "decree"),
        ("press_censorship", "decree"),
        ("land_reform", "law"),
        ("labor_charter", "law"),
        ("church_policy", "decree"),
    )

    first = _state()
    second = _state()
    for key, mode in sequence:
        assert _enact(first, key, mode)[0]
        assert _enact(second, key, mode)[0]

    assert first.log == second.log
    assert first.to_dict() == second.to_dict()
    assert first.active_decrees == [
        PoliticalAct("martial_law", "decree", 1, 0)
    ]
    assert first.enacted_laws == [
        PoliticalAct("land_reform", "law", 1, 0),
        PoliticalAct("labor_charter", "law", 1, 0),
    ]
    assert first.review_decrees == [
        PoliticalAct("press_censorship", "decree", 1, 5),
        PoliticalAct("church_policy", "decree", 1, 6),
    ]

    restored = GameState.from_dict(first.to_dict())
    assert restored.to_dict() == first.to_dict()
    assert restored.political_rule_effects() == first.political_rule_effects()
    assert restored.political_rule_effect("income_percent") == pytest.approx(
        0.02
    )
    assert restored.political_rule_effect("expense_reduction") == pytest.approx(
        0.02
    )


def test_political_effects_do_not_change_spell_catalog_or_active_spells():
    spells_before = {
        key: (spell.cost, copy.deepcopy(spell.effect))
        for key, spell in SPELLS.items()
    }
    state = _state(money=1000, mana=100)
    assert _enact(state, "martial_law", "decree")[0]
    assert _enact(state, "press_censorship", "decree")[0]
    assert _enact(state, "labor_charter", "law")[0]
    assert state.used_spells == set()
    assert state.active_effects == []

    mana_before = state.metrics.mana
    assert state.spell_block_reason("morning_prayer") == ""
    ok, _message = state.cast_spell("morning_prayer")
    assert ok
    assert state.metrics.mana == mana_before - SPELLS["morning_prayer"].cost
    assert state.used_spells == {"morning_prayer"}
    assert [effect.spell for effect in state.active_effects] == [
        "morning_prayer"
    ]
    spells_after = {
        key: (spell.cost, copy.deepcopy(spell.effect))
        for key, spell in SPELLS.items()
    }
    assert spells_after == spells_before


def test_support_effects_clamp_to_bounds_and_log_actual_delta():
    state = _state()
    state.support_people["workers"] = 99.0
    state.support_people["intelligentsia"] = 3.0
    state.support_people["officials"] = 98.0
    state.support_institutions["supreme_council"] = 2.0
    state.support_institutions["government"] = 99.0
    state.support_institutions["court"] = 1.0
    log_before = list(state.log)

    ok, message = _enact(state, "press_censorship", "decree")

    assert ok
    assert state.support_people["workers"] == 96.0
    assert state.support_people["intelligentsia"] == 0.0
    assert state.support_people["officials"] == 100.0
    assert state.support_institutions["supreme_council"] == 0.0
    assert state.support_institutions["government"] == 100.0
    assert state.support_institutions["court"] == 0.0
    new_log = state.log[len(log_before) :]
    assert new_log[0] == message
    assert new_log[-1] == render(
        CATALOG.messages["decree_review_scheduled"],
        name=CATALOG.actions["press_censorship"].name,
        turns=CATALOG.actions["press_censorship"].review_turns,
    )
    assert new_log[1:-1] == [
        _support_line(
            CATALOG.support.people["workers"].label, 99, 96
        ),
        _support_line(
            CATALOG.support.people["intelligentsia"].label, 3, 0
        ),
        _support_line(
            CATALOG.support.people["officials"].label, 98, 100
        ),
        _support_line(
            CATALOG.support.institutions["supreme_council"].label, 2, 0
        ),
        _support_line(
            CATALOG.support.institutions["government"].label, 99, 100
        ),
        _support_line(
            CATALOG.support.institutions["court"].label, 1, 0
        ),
    ]

    untouched = _state()
    untouched.support_people["workers"] = 0.0
    log_before = list(untouched.log)
    assert _enact(untouched, "martial_law", "decree")[0]
    assert untouched.support_people["workers"] == 0.0
    worker_label = CATALOG.support.people["workers"].label
    assert all(
        worker_label not in line
        for line in untouched.log[len(log_before) :]
    )


def test_support_effects_sum_deterministically_across_actions_and_roundtrip():
    first = _state(money=5000, mana=1000)
    second = _state(money=5000, mana=1000)
    sequence = (
        ("martial_law", "decree"),
        ("land_reform", "law"),
        ("press_censorship", "decree"),
    )

    for key, mode in sequence:
        assert _enact(first, key, mode)[0]
        assert _enact(second, key, mode)[0]

    expected_people = initial_support_people()
    expected_institutions = initial_support_institutions()
    support = CATALOG.support
    for key, mode in sequence:
        action = CATALOG.actions[key]
        for category, delta in action.people_support.items():
            expected_people[category] = min(
                support.max,
                max(support.min, expected_people[category] + delta),
            )
        for institution, delta in action.institution_support.items():
            expected_institutions[institution] = min(
                support.max,
                max(support.min, expected_institutions[institution] + delta),
            )

    assert first.support_people == second.support_people == expected_people
    assert (
        first.support_institutions
        == second.support_institutions
        == expected_institutions
    )
    assert first.support_people == {
        "workers": 48.0,
        "peasants": 66.0,
        "intelligentsia": 40.0,
        "military": 74.0,
        "clergy": 58.0,
        "officials": 57.0,
    }
    assert first.support_institutions == {
        "supreme_council": 49.0,
        "government": 53.0,
        "army": 65.0,
        "synod": 58.0,
        "court": 52.0,
    }
    assert first.log == second.log
    restored = GameState.from_dict(first.to_dict())
    assert restored.support_people == first.support_people
    assert restored.support_institutions == first.support_institutions
    assert restored.to_dict() == first.to_dict()
