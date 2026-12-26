"""Переворот фракций: вероятность, исходы, повторные ходы и сохранение."""

from __future__ import annotations

from dataclasses import replace

import pytest

import game.politics.institutions as institutions_cfg
import game.politics.projects as projects_cfg
from game.campaign.state import GameState
from game.core.content import render
from game.politics.actions import CATALOG
from game.politics.factions import (
    CoupAttempt,
    clamp_probability,
    coup_probability,
    coup_roll,
    serialize_coup_state,
)


def _extreme_state(turn: int, faction: str, support: float) -> GameState:
    state = GameState()
    state.turn = turn
    state.support_people[faction] = support
    state.ensure_faction_state()
    return state


def _expected_probability(state: GameState, faction_key: str) -> float:
    rules = CATALOG.coup
    probability = rules.probability
    factions = CATALOG.factions
    support = CATALOG.support

    def fraction(value: float, low: float, high: float) -> float:
        return max(0.0, min(1.0, (float(value) - low) / (high - low)))

    discontent = state.faction_discontent_value(faction_key)
    funding = state.institution_funding.get(
        probability.funding_key, probability.funding_min
    )
    weighted_support = sum(
        weight
        * fraction(
            state.support_people.get(key, support.min),
            support.min,
            support.max,
        )
        for key, weight in rules.other_support_weights.items()
    )
    raw = (
        probability.base
        + probability.discontent_weight
        * fraction(
            discontent, factions.discontent_min, factions.discontent_max
        )
        + probability.funding_weight
        * fraction(funding, probability.funding_min, probability.funding_max)
        + probability.other_support_weight * weighted_support
    )
    return round(max(probability.min, min(probability.max, raw)), 6)


def _tax_with_rule(state: GameState, income_percent: float) -> int:
    base = sum(
        province.tax_income(state.tax_rate)
        for province in state.player_provinces
    )
    multiplier = state._effect_multiplier("", "income_multiplier")
    multiplier *= max(
        0.0,
        1.0 + projects_cfg.player_effect(state, "income_percent"),
    )
    multiplier *= max(0.0, 1.0 + income_percent)
    return max(0, round(base * multiplier))


def _expense_fraction_with_rule(state: GameState, rule_value: float) -> float:
    total = institutions_cfg.funding_expense_reduction(
        state.institution_funding
    )
    total += projects_cfg.player_effect(state, "expense_reduction")
    total += rule_value
    return max(0.0, min(1.0, total))


def _success_payload() -> dict[str, object]:
    state = _extreme_state(5, "officials", 25.0)
    assert state.resolve_coup_if_due()
    return state.to_dict()


def test_coup_probability_formula_uses_funding_and_support_layers():
    state = _extreme_state(5, "workers", 25.0)
    assert state.coup_threshold() == CATALOG.coup.extreme_discontent == 75.0
    assert CATALOG.coup.trigger_margin == 0.0
    assert state.faction_discontent_value("workers") == 75.0
    assert state.extreme_discontent_factions() == ("workers",)
    assert state.coup_trigger_faction() == "workers"

    expected = _expected_probability(state, "workers")
    assert expected == 0.2315
    assert state.coup_probability_for("workers") == pytest.approx(expected)
    assert state.coup_probability_for("workers") == pytest.approx(0.2315)
    assert state.current_coup_risk() == (
        "workers",
        pytest.approx(expected),
    )
    assert state.coup_risk_faction() == "workers"

    calm = GameState()
    assert calm.extreme_discontent_factions() == ()
    assert calm.current_coup_risk() is None
    assert calm.coup_risk_faction() is None
    with pytest.raises(ValueError, match="неизвестная фракция"):
        calm.coup_probability_for("unknown")


def test_coup_probability_depends_on_internal_affairs_and_other_layers():
    state = _extreme_state(5, "workers", 25.0)
    chances: list[float] = []
    for level in range(4):
        state.institution_funding["internal_affairs"] = level
        chance = state.coup_probability_for("workers")
        assert chance == pytest.approx(_expected_probability(state, "workers"))
        chances.append(chance)
    assert chances == pytest.approx([0.2915, 0.2315, 0.1715, 0.1115])
    assert chances == sorted(chances, reverse=True)
    assert chances[0] > chances[-1]

    state.institution_funding["internal_affairs"] = 1
    by_support: list[float] = []
    for level in (0.0, 50.0, 100.0):
        for key in CATALOG.support.people_order:
            if key != "workers":
                state.support_people[key] = level
        state.ensure_faction_state()
        chance = state.coup_probability_for("workers")
        assert chance == pytest.approx(_expected_probability(state, "workers"))
        by_support.append(chance)
    assert by_support == pytest.approx([0.3475, 0.2475, 0.1475])
    assert by_support[0] > by_support[1] > by_support[2]

    # Вклад одного слоя пропорционален его весу из JSON.
    state.support_people["peasants"] = 50.0
    base = state.coup_probability_for("workers")
    before = _expected_probability(state, "workers")
    state.support_people["peasants"] = 100.0
    state.ensure_faction_state()
    assert state.coup_probability_for("workers") == pytest.approx(
        before
        - 0.25
        * CATALOG.coup.other_support_weights["peasants"]
        * ((100.0 - 50.0) / 100.0)
    )
    assert state.coup_probability_for("workers") < base


def test_coup_probability_is_clamped_to_bounds_from_json():
    probability = CATALOG.coup.probability
    assert probability.min == 0.02
    assert probability.max == 0.9
    assert clamp_probability(-5.0, probability) == probability.min
    assert clamp_probability(5.0, probability) == probability.max
    assert clamp_probability(0.5, probability) == 0.5

    zero = replace(
        probability,
        base=0.0,
        discontent_weight=0.0,
        funding_weight=0.0,
        other_support_weight=0.0,
    )
    zero_rules = replace(CATALOG.coup, probability=zero)
    people = {key: 0.0 for key in CATALOG.support.people_order}
    assert (
        coup_probability(
            zero_rules,
            CATALOG.factions,
            CATALOG.support,
            discontent=100.0,
            funding_level=3,
            support_people=people,
        )
        == probability.min
    )

    high = replace(probability, base=0.95)
    high_rules = replace(CATALOG.coup, probability=high)
    assert (
        coup_probability(
            high_rules,
            CATALOG.factions,
            CATALOG.support,
            discontent=100.0,
            funding_level=0,
            support_people=people,
        )
        == high.max
        == probability.max
    )


def test_extreme_threshold_boundary_triggers_coup_only_at_threshold():
    state = GameState()
    assert state.coup_attempted_factions == []
    assert state.last_coup_attempt is None
    assert state.coup_rule_effects == {}
    assert state.current_coup_risk() is None
    assert state.resolve_coup_if_due() == []

    state.support_people["workers"] = 25.01
    state.ensure_faction_state()
    assert state.faction_discontent_value("workers") == pytest.approx(74.99)
    assert state.extreme_discontent_factions() == ()
    assert state.resolve_coup_if_due() == []
    assert state.last_coup_attempt is None

    state.support_people["workers"] = 25.0
    state.ensure_faction_state()
    assert state.faction_discontent_value("workers") == 75.0
    assert state.extreme_discontent_factions() == ("workers",)
    assert state.coup_trigger_faction() == "workers"
    assert state.resolve_coup_if_due()
    assert state.last_coup_attempt is not None


def test_successful_coup_applies_success_outcome_from_json():
    state = _extreme_state(5, "officials", 25.0)
    outcome = CATALOG.coup.success
    faction = CATALOG.factions.factions["officials"]
    before_people = dict(state.support_people)
    before_institutions = dict(state.support_institutions)
    chance = state.coup_probability_for("officials")
    roll = coup_roll("officials", 5)

    assert chance == pytest.approx(0.22275)
    assert roll == pytest.approx(0.006452)
    assert roll < chance
    events = state.resolve_coup_if_due()

    assert events[:2] == [
        render(CATALOG.messages["coup_triggered"], faction=faction.label),
        render(CATALOG.messages[outcome.message_key], faction=faction.label),
    ]
    assert len(events) == 12
    assert all("→" in line for line in events[2:])

    support_rules = CATALOG.support
    for key, delta in outcome.people_support.items():
        expected = max(
            support_rules.min,
            min(support_rules.max, before_people[key] + delta),
        )
        assert state.support_people[key] == pytest.approx(expected)
    for key, delta in outcome.institution_support.items():
        expected = max(
            support_rules.min,
            min(support_rules.max, before_institutions[key] + delta),
        )
        assert state.support_institutions[key] == pytest.approx(expected)

    attempt = state.last_coup_attempt
    assert isinstance(attempt, CoupAttempt)
    assert attempt.faction == "officials"
    assert attempt.turn == 5
    assert attempt.chance == pytest.approx(chance)
    assert attempt.roll == pytest.approx(roll)
    assert attempt.success is True
    assert state.coup_attempted_factions == ["officials"]
    assert state.coup_rule_effects == {
        "income_percent": -0.05,
        "expense_reduction": -0.03,
    }
    assert state.political_rule_effects() == state.coup_rule_effects
    assert state.political_rule_effect("income_percent") == -0.05
    assert state.political_rule_effect("expense_reduction") == -0.03


def test_failed_coup_applies_failure_outcome_from_json():
    state = _extreme_state(2, "workers", 0.0)
    outcome = CATALOG.coup.failure
    faction = CATALOG.factions.factions["workers"]
    before_people = dict(state.support_people)
    before_institutions = dict(state.support_institutions)
    chance = state.coup_probability_for("workers")
    roll = coup_roll("workers", 2)

    assert chance == pytest.approx(0.324)
    assert roll == pytest.approx(0.937441)
    assert roll > CATALOG.coup.probability.max >= chance
    events = state.resolve_coup_if_due()

    assert events[:2] == [
        render(CATALOG.messages["coup_triggered"], faction=faction.label),
        render(CATALOG.messages[outcome.message_key], faction=faction.label),
    ]
    assert all("→" in line for line in events[2:])
    assert not any("Рабочие:" in line for line in events[2:])
    assert len(events) == 12

    support_rules = CATALOG.support
    for key, delta in outcome.people_support.items():
        expected = max(
            support_rules.min,
            min(support_rules.max, before_people[key] + delta),
        )
        assert state.support_people[key] == pytest.approx(expected)
    assert state.support_people["workers"] == 0.0
    for key, delta in outcome.institution_support.items():
        expected = max(
            support_rules.min,
            min(support_rules.max, before_institutions[key] + delta),
        )
        assert state.support_institutions[key] == pytest.approx(expected)

    attempt = state.last_coup_attempt
    assert isinstance(attempt, CoupAttempt)
    assert attempt.faction == "workers"
    assert attempt.turn == 2
    assert attempt.chance == pytest.approx(chance)
    assert attempt.roll == pytest.approx(roll)
    assert attempt.success is False
    assert attempt.roll >= attempt.chance
    assert state.coup_attempted_factions == ["workers"]
    assert state.coup_rule_effects == {"income_percent": 0.02}
    assert state.political_rule_effects() == {"income_percent": 0.02}


def test_coup_rule_effects_change_tax_and_expense_calculations():
    success = _extreme_state(5, "officials", 25.0)
    assert success.resolve_coup_if_due()
    assert success.political_rule_effect("income_percent") == -0.05
    assert success.tax_income_preview() == _tax_with_rule(success, -0.05)
    assert success.tax_income_preview() < _tax_with_rule(success, 0.0)
    assert success.political_rule_effect("expense_reduction") == -0.03
    assert success.expense_reduction_fraction() == pytest.approx(
        _expense_fraction_with_rule(success, -0.03)
    )
    assert success.expense_reduction_fraction() < _expense_fraction_with_rule(
        success, 0.0
    )
    assert success.expense_saving() == round(
        success.gross_expenses() * success.expense_reduction_fraction()
    )

    failure = _extreme_state(2, "workers", 0.0)
    assert failure.resolve_coup_if_due()
    assert failure.political_rule_effect("income_percent") == 0.02
    assert failure.tax_income_preview() == _tax_with_rule(failure, 0.02)
    assert failure.tax_income_preview() > _tax_with_rule(failure, 0.0)
    assert failure.political_rule_effect("expense_reduction") == 0.0


def test_repeated_turns_do_not_reroll_and_recovery_resets_attempt():
    state = _extreme_state(5, "officials", 25.0)
    first_events = state.resolve_coup_if_due()
    assert first_events
    first_attempt = state.last_coup_attempt
    assert first_attempt is not None
    assert first_attempt.success is True
    assert state.coup_attempted_factions == ["officials"]

    assert state.resolve_coup_if_due() == []
    state.turn = 6
    assert state.resolve_coup_if_due() == []
    assert state.last_coup_attempt == first_attempt
    assert state.coup_attempted_factions == ["officials"]

    state.adjust_support("officials", 100.0)
    assert state.support_value("officials") == 100.0
    assert state.coup_attempted_factions == []
    assert state.last_coup_attempt == first_attempt

    state.adjust_support("officials", -95.0)
    assert state.support_value("officials") == pytest.approx(5.0)
    assert state.faction_discontent_value("officials") == pytest.approx(95.0)
    assert state.extreme_discontent_factions() == ("officials",)
    second_events = state.resolve_coup_if_due()
    assert second_events
    second_attempt = state.last_coup_attempt
    assert isinstance(second_attempt, CoupAttempt)
    assert second_attempt.turn == 6
    assert second_attempt.faction == "officials"
    assert second_attempt.roll == pytest.approx(coup_roll("officials", 6))
    assert second_attempt.success == (second_attempt.roll < second_attempt.chance)
    assert state.coup_attempted_factions == ["officials"]


def test_coup_state_roundtrips_and_restored_save_does_not_reroll():
    state = _extreme_state(5, "officials", 25.0)
    events = state.resolve_coup_if_due()
    payload = state.to_dict()
    assert payload["coup"] == serialize_coup_state(
        state.coup_attempted_factions,
        state.last_coup_attempt,
        state.coup_rule_effects,
    )
    assert payload["coup"]["last_attempt"] == {
        "faction": "officials",
        "turn": 5,
        "chance": pytest.approx(0.22275),
        "roll": pytest.approx(0.006452),
        "success": True,
    }

    restored = GameState.from_dict(payload)
    assert restored.to_dict() == payload
    assert restored.coup_attempted_factions == ["officials"]
    assert restored.last_coup_attempt == state.last_coup_attempt
    assert restored.coup_rule_effects == state.coup_rule_effects
    assert restored.political_rule_effects() == state.political_rule_effects()
    assert restored.support_people == state.support_people
    assert restored.support_institutions == state.support_institutions
    assert restored.tax_income_preview() == state.tax_income_preview()
    assert restored.army_power() == state.army_power()
    assert restored.mana_regen() == state.mana_regen()
    assert restored.resolve_coup_if_due() == []
    assert restored.last_coup_attempt == state.last_coup_attempt

    clone = _extreme_state(5, "officials", 25.0)
    assert clone.resolve_coup_if_due() == events
    assert clone.to_dict() == payload

    followed = restored.end_turn()
    trigger_prefix = CATALOG.messages["coup_triggered"].split("{faction}")[0]
    assert all(trigger_prefix not in line for line in followed)
    assert restored.last_coup_attempt == state.last_coup_attempt


def test_old_saves_without_coup_or_factions_get_defaults_and_recompute():
    full = GameState().to_dict()
    legacy = {key: value for key, value in full.items() if key != "coup"}
    restored = GameState.from_dict(legacy)
    assert restored.coup_attempted_factions == []
    assert restored.last_coup_attempt is None
    assert restored.coup_rule_effects == {}
    assert restored.to_dict() == full

    old = GameState().to_dict()
    old.pop("coup")
    old.pop("factions")
    old["turn"] = 2
    old["support"]["people"]["workers"] = 10.0
    restored = GameState.from_dict(old)
    assert restored.turn == 2
    assert restored.coup_attempted_factions == []
    assert restored.last_coup_attempt is None
    assert restored.coup_rule_effects == {}
    assert restored.faction_discontent_value("workers") == 90.0
    assert restored.extreme_discontent_factions() == ("workers",)

    assert restored.resolve_coup_if_due()
    attempt = restored.last_coup_attempt
    assert isinstance(attempt, CoupAttempt)
    assert attempt.faction == "workers"
    assert attempt.turn == 2
    assert attempt.roll == pytest.approx(coup_roll("workers", 2))
    assert attempt.success == (attempt.roll < attempt.chance)
    assert restored.to_dict()["coup"]["last_attempt"]["faction"] == "workers"


@pytest.mark.parametrize(
    ("mutator", "match"),
    [
        (lambda payload: payload.update(coup=[]), "coup"),
        (
            lambda payload: payload["coup"].pop("rule_effects"),
            "только поля",
        ),
        (
            lambda payload: payload["coup"].update(extra=1),
            "только поля",
        ),
        (
            lambda payload: payload["coup"].update(attempted_factions=""),
            "attempted_factions",
        ),
        (
            lambda payload: payload["coup"].update(attempted_factions=[1]),
            "attempted_factions",
        ),
        (
            lambda payload: payload["coup"].update(
                attempted_factions=["officials", "officials"]
            ),
            "повторяются",
        ),
        (
            lambda payload: payload["coup"].update(
                attempted_factions=["unknown"]
            ),
            "неизвестная фракция",
        ),
        (
            lambda payload: payload["coup"].update(last_attempt=[]),
            "last_attempt",
        ),
        (
            lambda payload: payload["coup"]["last_attempt"].update(extra=1),
            "неизвестные поля",
        ),
        (
            lambda payload: payload["coup"]["last_attempt"].pop("roll"),
            "roll",
        ),
        (
            lambda payload: payload["coup"]["last_attempt"].update(
                faction="unknown"
            ),
            "неизвестная фракция",
        ),
        (
            lambda payload: payload["coup"]["last_attempt"].update(turn=0),
            "turn",
        ),
        (
            lambda payload: payload["coup"]["last_attempt"].update(turn=6),
            "позже текущего хода",
        ),
        (
            lambda payload: payload["coup"]["last_attempt"].update(chance=0.0),
            "chance",
        ),
        (
            lambda payload: payload["coup"]["last_attempt"].update(chance=1.0),
            "chance",
        ),
        (
            lambda payload: payload["coup"]["last_attempt"].update(roll=1.0),
            "меньше 1",
        ),
        (
            lambda payload: payload["coup"]["last_attempt"].update(roll=0.5),
            "детерминированным",
        ),
        (
            lambda payload: payload["coup"]["last_attempt"].update(
                success=False
            ),
            "не соответствует броску",
        ),
        (
            lambda payload: payload["coup"].update(last_attempt=None),
            "last_attempt обязателен",
        ),
        (
            lambda payload: payload["coup"].update(rule_effects=[]),
            "rule_effects",
        ),
        (
            lambda payload: payload["coup"]["rule_effects"].update(
                unknown=0.1
            ),
            "неизвестное правило",
        ),
        (
            lambda payload: payload["coup"]["rule_effects"].update(
                income_percent="x"
            ),
            "rule_effects",
        ),
    ],
)
def test_broken_coup_sections_are_rejected_on_load(mutator, match):
    payload = _success_payload()
    mutator(payload)
    with pytest.raises(ValueError, match=match):
        GameState.from_dict(payload)


@pytest.mark.parametrize(
    (
        "start_turn",
        "faction",
        "support",
        "expected_success",
        "expected_rules",
    ),
    [
        (
            4,
            "officials",
            25.0,
            True,
            {"income_percent": -0.05, "expense_reduction": -0.03},
        ),
        (1, "workers", 0.0, False, {"income_percent": 0.02}),
    ],
)
def test_end_turn_resolves_coup_once_logs_and_reports(
    start_turn,
    faction,
    support,
    expected_success,
    expected_rules,
):
    state = _extreme_state(start_turn, faction, support)
    chance_before = state.coup_probability_for(faction)
    expected_attempt_turn = start_turn + 1
    events = state.end_turn()

    attempt = state.last_coup_attempt
    assert isinstance(attempt, CoupAttempt)
    assert attempt.faction == faction
    assert attempt.turn == expected_attempt_turn
    assert attempt.chance == pytest.approx(chance_before)
    assert attempt.roll == pytest.approx(coup_roll(faction, expected_attempt_turn))
    assert attempt.success is expected_success
    assert state.coup_rule_effects == expected_rules
    assert state.political_rule_effects() == expected_rules

    outcome = (
        CATALOG.coup.success if expected_success else CATALOG.coup.failure
    )
    label = CATALOG.factions.factions[faction].label
    triggered = render(CATALOG.messages["coup_triggered"], faction=label)
    resolved = render(CATALOG.messages[outcome.message_key], faction=label)
    assert triggered in events
    assert resolved in events
    assert state.reports == events
    assert triggered in state.log
    assert resolved in state.log

    next_events = state.end_turn()
    assert state.last_coup_attempt == attempt
    assert state.coup_rule_effects == expected_rules
    assert triggered not in next_events
    assert resolved not in next_events
