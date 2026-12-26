"""Шкалы поддержки политики: старт из JSON, границы, сохранение и миграция."""

from __future__ import annotations

import copy

import pytest

from game.campaign.state import GameState
from game.core.content import render
from game.politics import actions
from game.politics.actions import (
    CATALOG,
    DEFAULT_POLITICS_DATA,
    initial_support_institutions,
    initial_support_people,
)


def _expected_support() -> tuple[dict[str, float], dict[str, float]]:
    return initial_support_people(), initial_support_institutions()


def test_new_game_gets_initial_support_values_from_json():
    state = GameState()
    support = CATALOG.support
    raw = DEFAULT_POLITICS_DATA["support"]
    people, institutions = _expected_support()

    assert list(state.support_people) == list(support.people_order)
    assert list(state.support_institutions) == list(support.institution_order)
    assert state.support_people == people
    assert state.support_institutions == institutions
    assert state.support_people == {
        key: float(raw["people"][key]["initial"])
        for key in support.people_order
    }
    assert state.support_institutions == {
        key: float(raw["institutions"][key]["initial"])
        for key in support.institution_order
    }
    assert all(
        support.min <= value <= support.max
        for value in (*state.support_people.values(), *state.support_institutions.values())
    )
    for key, value in state.support_people.items():
        assert state.support_value(key) == value
    for key, value in state.support_institutions.items():
        assert state.support_value(key) == value

    state.support_people["workers"] = 1.0
    assert GameState().support_people["workers"] == people["workers"]


def test_support_values_are_clamped_and_normalized_to_json_keys():
    state = GameState()
    support = CATALOG.support
    people, _institutions = _expected_support()

    state.support_people = {
        "workers": 150,
        "peasants": -20,
        "intelligentsia": "высокая",
        "military": True,
        "extra": 50,
    }
    state.support_institutions = {
        "court": float("nan"),
        "unknown": 10,
    }
    state.ensure_support()

    assert list(state.support_people) == list(support.people_order)
    assert list(state.support_institutions) == list(support.institution_order)
    assert state.support_people["workers"] == support.max
    assert state.support_people["peasants"] == support.min
    assert state.support_people["intelligentsia"] == people["intelligentsia"]
    assert state.support_people["military"] == people["military"]
    assert "extra" not in state.support_people
    assert "unknown" not in state.support_institutions
    assert state.support_institutions["court"] == _expected_support()[1]["court"]

    constructed = GameState(
        support_people={"workers": 100.5},
        support_institutions={"court": -10.0},
    )
    assert constructed.support_people["workers"] == support.max
    assert constructed.support_institutions["court"] == support.min
    assert set(constructed.support_people) == set(support.people_order)
    assert set(constructed.support_institutions) == set(support.institution_order)


def test_adjust_support_respects_bounds_and_rejects_bad_input():
    state = GameState()
    support = CATALOG.support
    initial_court = state.support_institutions["court"]

    assert state.adjust_support("workers", 10_000) == support.max
    assert state.support_value("workers") == support.max
    assert state.adjust_support("workers", -10_000) == support.min
    assert state.support_value("workers") == support.min
    assert state.adjust_support("court", 7.5) == initial_court + 7.5
    assert state.support_institutions["court"] == initial_court + 7.5

    state.ensure_support()
    assert state.support_people["workers"] == support.min
    assert state.support_institutions["court"] == initial_court + 7.5

    for bad in (True, "5", float("nan"), float("inf")):
        with pytest.raises(ValueError):
            state.adjust_support("workers", bad)
    with pytest.raises(ValueError, match="неизвестная шкала"):
        state.adjust_support("unknown", 1)
    with pytest.raises(ValueError, match="неизвестная шкала"):
        state.support_value("unknown")


def test_support_scales_roundtrip_through_save_payload():
    state = GameState()
    state.support_people["workers"] = 42.5
    state.support_people["officials"] = 0.0
    state.support_institutions["government"] = 87.25
    state.support_institutions["court"] = 100.0

    payload = state.to_dict()
    restored = GameState.from_dict(payload)

    assert payload["support"]["people"]["workers"] == 42.5
    assert payload["support"]["people"]["officials"] == 0.0
    assert payload["support"]["institutions"]["government"] == 87.25
    assert payload["support"]["institutions"]["court"] == 100.0
    assert set(payload["support"]) == {"people", "institutions"}
    assert set(payload["support"]["people"]) == set(CATALOG.support.people_order)
    assert set(payload["support"]["institutions"]) == set(
        CATALOG.support.institution_order
    )
    assert restored.to_dict() == payload
    assert restored.support_people == state.support_people
    assert restored.support_institutions == state.support_institutions


def test_old_save_without_support_section_migrates_to_initial_values():
    payload = GameState().to_dict()
    payload.pop("support")

    restored = GameState.from_dict(payload)
    people, institutions = _expected_support()

    assert restored.support_people == people
    assert restored.support_institutions == institutions
    assert restored.to_dict()["support"] == {
        "people": people,
        "institutions": institutions,
    }


@pytest.mark.parametrize(
    ("mutator", "match"),
    [
        (lambda payload: payload.update(support=None), "объектом"),
        (lambda payload: payload.update(support=[]), "объектом"),
        (
            lambda payload: payload["support"].update(extra={}),
            "people и institutions",
        ),
        (
            lambda payload: payload["support"].pop("institutions"),
            "people и institutions",
        ),
        (
            lambda payload: payload["support"].update(people=[]),
            "объектом",
        ),
        (
            lambda payload: payload["support"]["people"].pop("workers"),
            "ключи",
        ),
        (
            lambda payload: payload["support"]["people"].update(unknown=50),
            "ключи",
        ),
        (
            lambda payload: payload["support"]["institutions"].pop("court"),
            "ключи",
        ),
        (
            lambda payload: payload["support"]["institutions"].update(
                unknown=50
            ),
            "ключи",
        ),
        (
            lambda payload: payload["support"]["people"].update(workers=-1),
            "меньше",
        ),
        (
            lambda payload: payload["support"]["people"].update(workers=101),
            "больше",
        ),
        (
            lambda payload: payload["support"]["people"].update(
                workers="50"
            ),
            "числом",
        ),
        (
            lambda payload: payload["support"]["people"].update(
                workers=True
            ),
            "числом",
        ),
        (
            lambda payload: payload["support"]["institutions"].update(
                court=float("inf")
            ),
            "конечным",
        ),
        (
            lambda payload: payload["support"]["institutions"].update(
                army=float("nan")
            ),
            "конечным",
        ),
    ],
)
def test_broken_support_sections_are_rejected_on_load(mutator, match):
    payload = copy.deepcopy(GameState().to_dict())
    mutator(payload)
    with pytest.raises(ValueError, match=match):
        GameState.from_dict(payload)


def test_support_helpers_match_catalog_defaults():
    people, institutions = _expected_support()
    assert people == {
        key: float(CATALOG.support.people[key].initial)
        for key in CATALOG.support.people_order
    }
    assert institutions == {
        key: float(CATALOG.support.institutions[key].initial)
        for key in CATALOG.support.institution_order
    }
    assert actions.initial_support_people() == people
    assert actions.initial_support_institutions() == institutions


def _set_all_people(state: GameState, value: float) -> None:
    for key in CATALOG.support.people_order:
        state.support_people[key] = value


def test_four_year_recalculation_runs_exactly_every_48_turns():
    state = GameState()
    state.metrics.money = 1_000_000.0
    state.metrics.mana = 1_000.0
    initial = dict(state.support_institutions)
    marker = CATALOG.messages["four_year_review"].split("{summary}")[0]

    for _ in range(47):
        events = state.end_turn()
        assert all(marker not in line for line in events)
    assert state.turn == 48
    assert state.support_institutions == initial

    events = state.end_turn()
    assert state.turn == 49
    assert any(marker in line for line in events)
    assert state.reports == events
    assert any(marker in line for line in state.log)
    first_review = dict(state.support_institutions)
    assert first_review["supreme_council"] == pytest.approx(55.575)
    assert first_review["government"] == pytest.approx(50.485)
    assert first_review["court"] == pytest.approx(56.31)
    assert first_review["army"] == initial["army"] == 62.0
    assert first_review["synod"] == initial["synod"] == 58.0
    assert state.support_people == initial_support_people()

    for _ in range(47):
        events = state.end_turn()
        assert all(marker not in line for line in events)
    assert state.turn == 96
    assert state.support_institutions == first_review

    events = state.end_turn()
    assert state.turn == 97
    assert any(marker in line for line in events)
    assert dict(state.support_institutions) != first_review


def test_four_year_recalculation_grows_shrinks_and_keeps_action_only_scales():
    growing = GameState()
    _set_all_people(growing, 80.0)
    events = growing.recalculate_support()
    assert events[0].startswith(
        CATALOG.messages["four_year_review"].split("{summary}")[0]
    )
    assert growing.support_institutions == {
        "supreme_council": 58.0,
        "government": 53.0,
        "army": 62.0,
        "synod": 58.0,
        "court": 59.0,
    }
    assert events[1:] == [
        render(
            CATALOG.messages["support_changed"],
            label=CATALOG.support.institutions[key].label,
            before=render(
                CATALOG.support.value_format, value=before, max=100
            ),
            after=render(
                CATALOG.support.value_format, value=after, max=100
            ),
            delta="+3",
        )
        for key, before, after in (
            ("supreme_council", 55, 58),
            ("government", 50, 53),
            ("court", 56, 59),
        )
    ]

    shrinking = GameState()
    _set_all_people(shrinking, 20.0)
    shrinking.recalculate_support()
    assert shrinking.support_institutions == {
        "supreme_council": 52.0,
        "government": 47.0,
        "army": 62.0,
        "synod": 58.0,
        "court": 53.0,
    }


def test_four_year_recalculation_uses_equal_votes_with_weights_from_json():
    assert CATALOG.support.recalculation.equal_votes is True
    state = GameState()
    weights = {
        key: CATALOG.support.institutions[key].weights
        for key in CATALOG.support.recalculation.institutions
    }
    assert all(abs(sum(w.values()) - 1.0) < 1e-9 for w in weights.values())

    _set_all_people(state, 80.0)
    uniform_shifts = {
        key: state._institution_support_shift(key)
        for key in weights
    }
    assert uniform_shifts == pytest.approx(
        {key: 3.0 for key in weights}
    )

    state = GameState()
    for category in CATALOG.support.people_order:
        state.support_people[category] = 100.0 if category == "workers" else 0.0
    expected = {
        key: (weights[key]["workers"] * 100.0 - 50.0) / 10.0
        for key in weights
    }
    assert {
        key: state._institution_support_shift(key) for key in weights
    } == pytest.approx(expected)
    assert expected["supreme_council"] == pytest.approx(-2.5)
    assert expected["government"] == pytest.approx(-3.5)
    assert expected["court"] == pytest.approx(-4.0)


def test_four_year_recalculation_clamps_at_bounds_and_logs_actual_result():
    state = GameState()
    _set_all_people(state, 100.0)
    state.support_institutions["supreme_council"] = 98.0
    state.support_institutions["government"] = 100.0
    state.support_institutions["court"] = 10.0

    events = state.recalculate_support()

    assert state.support_institutions["supreme_council"] == 100.0
    assert state.support_institutions["government"] == 100.0
    assert state.support_institutions["court"] == 15.0
    assert any(
        "Верховный Совет: 98 / 100 → 100 / 100 (+2)." == line
        for line in events
    )
    assert not any("Правительство:" in line for line in events)
    assert any(
        "Верховный Суд: 10 / 100 → 15 / 100 (+5)." == line
        for line in events
    )

    state = GameState()
    _set_all_people(state, 0.0)
    state.support_institutions["supreme_council"] = 2.0
    state.support_institutions["government"] = 0.0
    state.support_institutions["court"] = 97.0
    events = state.recalculate_support()
    assert state.support_institutions["supreme_council"] == 0.0
    assert state.support_institutions["government"] == 0.0
    assert state.support_institutions["court"] == 92.0
    assert any(
        "Верховный Совет: 2 / 100 → 0 / 100 (−2)." == line
        for line in events
    )
    assert not any("Правительство:" in line for line in events)

    at_bounds = GameState()
    _set_all_people(at_bounds, 100.0)
    for key in CATALOG.support.recalculation.institutions:
        at_bounds.support_institutions[key] = 100.0
    snapshot = copy.deepcopy(at_bounds.to_dict())
    assert at_bounds.recalculate_support() == []
    assert at_bounds.to_dict() == snapshot


def test_four_year_recalculation_is_deterministic_and_survives_save_load():
    first = GameState()
    first.turn = 48
    second = GameState.from_dict(first.to_dict())
    assert second.to_dict() == first.to_dict()

    first_events = first.end_turn()
    second_events = second.end_turn()

    assert first_events == second_events
    assert first.turn == second.turn == 49
    assert first.support_institutions == second.support_institutions
    assert first.support_people == second.support_people
    assert first.to_dict() == second.to_dict()

    restored = GameState.from_dict(first.to_dict())
    assert restored.to_dict() == first.to_dict()
    assert restored.support_institutions == first.support_institutions
    assert restored.support_people == first.support_people

    follow_first = first.end_turn()
    follow_restored = restored.end_turn()
    assert follow_first == follow_restored
    assert first.to_dict() == restored.to_dict()
    assert first.support_institutions == restored.support_institutions


def test_regular_turns_do_not_recalculate_army_or_synod_support():
    state = GameState()
    state.metrics.money = 1_000_000.0
    state.metrics.mana = 1_000.0
    recalculation = CATALOG.support.recalculation
    assert set(recalculation.action_only_institutions) == {"army", "synod"}
    assert "army" not in recalculation.institutions
    assert "synod" not in recalculation.institutions

    state.support_institutions["army"] = 33.5
    state.support_institutions["synod"] = 77.25
    _set_all_people(state, 100.0)
    snapshot_institutions = dict(state.support_institutions)
    snapshot_people = dict(state.support_people)
    marker = CATALOG.messages["four_year_review"].split("{summary}")[0]

    for _ in range(5):
        events = state.end_turn()
        assert all(marker not in line for line in events)
        assert state.support_institutions == snapshot_institutions
        assert state.support_institutions["army"] == 33.5
        assert state.support_institutions["synod"] == 77.25
        assert state.support_people == snapshot_people


def test_four_year_recalculation_never_changes_army_or_synod():
    state = GameState()
    state.turn = 48
    state.support_institutions["army"] = 33.5
    state.support_institutions["synod"] = 77.25
    _set_all_people(state, 100.0)

    events = state.end_turn()

    assert state.turn == 49
    assert state.support_institutions["army"] == 33.5
    assert state.support_institutions["synod"] == 77.25
    assert state.support_institutions["supreme_council"] == 60.0
    assert state.support_institutions["government"] == 55.0
    assert state.support_institutions["court"] == 61.0
    for key in ("army", "synod"):
        label = CATALOG.support.institutions[key].label
        assert all(label not in line for line in events)

    direct = GameState()
    direct.support_institutions.update(army=81.25, synod=12.5)
    _set_all_people(direct, 0.0)
    direct.recalculate_support()
    assert direct.support_institutions["army"] == 81.25
    assert direct.support_institutions["synod"] == 12.5


def test_player_actions_change_army_and_synod_support_and_it_persists():
    state = GameState()
    state.metrics.money = 5_000.0
    state.metrics.mana = 1_000.0
    assert state.support_institutions["army"] == 62.0
    assert state.support_institutions["synod"] == 58.0

    ok, message = state.enact_political_action("martial_law", "decree")
    assert ok, message
    assert state.support_institutions["army"] == 65.0
    assert state.support_institutions["synod"] == 58.0
    assert render(
        CATALOG.messages["support_changed"],
        label=CATALOG.support.institutions["army"].label,
        before=render(CATALOG.support.value_format, value=62, max=100),
        after=render(CATALOG.support.value_format, value=65, max=100),
        delta="+3",
    ) in state.log

    ok, message = state.enact_political_action("church_policy", "decree")
    assert ok, message
    assert state.support_institutions["army"] == 65.0
    assert state.support_institutions["synod"] == 64.0
    assert render(
        CATALOG.messages["support_changed"],
        label=CATALOG.support.institutions["synod"].label,
        before=render(CATALOG.support.value_format, value=58, max=100),
        after=render(CATALOG.support.value_format, value=64, max=100),
        delta="+6",
    ) in state.log

    restored = GameState.from_dict(state.to_dict())
    assert restored.support_institutions == state.support_institutions
    assert restored.support_institutions["army"] == 65.0
    assert restored.support_institutions["synod"] == 64.0

    elected_before = {
        key: state.support_institutions[key]
        for key in CATALOG.support.recalculation.institutions
    }
    _set_all_people(state, 100.0)
    _set_all_people(restored, 100.0)
    events = state.recalculate_support()
    assert events == restored.recalculate_support()
    assert state.support_institutions["army"] == 65.0
    assert state.support_institutions["synod"] == 64.0
    assert restored.support_institutions["army"] == 65.0
    assert restored.support_institutions["synod"] == 64.0
    for key, before in elected_before.items():
        expected = min(CATALOG.support.max, before + 5.0)
        assert state.support_institutions[key] == expected
    assert state.to_dict() == restored.to_dict()
