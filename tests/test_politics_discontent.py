"""Недовольство фракций, дебаффы и их влияние на состояние партии."""

from __future__ import annotations

import copy

import pytest

from game.army.units import UNITS
from game.campaign.state import GameState
from game.politics.actions import CATALOG, DEFAULT_POLITICS_DATA, build_context
from game.politics.factions.state import discontent_for_support


def _calm_state() -> GameState:
    """Состояние без активных дебаффов фракций."""

    state = GameState()
    for key in state.support_people:
        state.support_people[key] = 70.0
    state.ensure_faction_state()
    return state


def _base_tax(state: GameState) -> int:
    return sum(province.tax_income(state.tax_rate) for province in state.player_provinces)


def _base_army(state: GameState) -> int:
    return sum(
        UNITS[key].power * count
        for key, count in state.army.items()
        if key in UNITS
    )


def test_factions_texts_are_loaded_from_json():
    raw = DEFAULT_POLITICS_DATA["factions"]["texts"]
    texts = CATALOG.factions.texts
    assert texts.report_line == raw["report_line"]
    assert texts.report_item == raw["report_item"]
    assert texts.report_none == raw["report_none"]
    assert "{debuffs}" in texts.report_line
    assert "{faction}" in texts.report_item and "{debuff}" in texts.report_item


def test_discontent_is_derived_from_support_and_clamped():
    rules = CATALOG.factions
    faction = rules.factions["workers"]
    assert discontent_for_support(rules, faction, 70.0) == 30.0
    assert discontent_for_support(rules, faction, -20.0) == rules.discontent_max
    assert discontent_for_support(rules, faction, 150.0) == rules.discontent_min

    state = GameState()
    expected = {
        "workers": 45.0,
        "peasants": 40.0,
        "intelligentsia": 48.0,
        "military": 36.0,
        "clergy": 42.0,
        "officials": 50.0,
    }
    assert state.faction_discontents() == expected
    assert state.faction_discontent == expected
    for key, value in expected.items():
        assert state.faction_discontent_value(key) == value
        # Недовольство = источник из JSON минус шкала поддержки той же фракции.
        support = state.support_value(rules.factions[key].support_key)
        assert value == rules.discontent_source - support

    state.support_people["workers"] = 140.0
    state.ensure_faction_state()
    assert state.faction_discontent_value("workers") == 0.0
    assert state.faction_discontent["workers"] == 0.0
    state.support_people["workers"] = -20.0
    state.ensure_faction_state()
    assert state.faction_discontent_value("workers") == 100.0

    with pytest.raises(ValueError, match="неизвестная фракция"):
        state.faction_discontent_value("unknown")


def test_faction_levels_and_debuff_thresholds_follow_json():
    rules = CATALOG.factions
    state = _calm_state()
    thresholds = rules.factions["workers"].thresholds
    assert (
        rules.discontent_min
        <= thresholds.unrest
        < thresholds.discontent
        < thresholds.extreme
        <= rules.discontent_max
    )

    cases = [
        (70.0, "calm", None),
        (65.0, "unrest", "workers_unrest"),
        (50.0, "unrest", "workers_unrest"),
        (46.0, "unrest", "workers_unrest"),
        (45.0, "discontent", "workers_strike"),
        (25.0, "extreme", "workers_strike"),
        (0.0, "extreme", "workers_strike"),
    ]
    for support, level, debuff_key in cases:
        state.support_people["workers"] = support
        state.ensure_faction_state()
        assert state.faction_level("workers") == level
        debuff = state.faction_debuff_for("workers")
        assert (debuff.key if debuff is not None else None) == debuff_key
        assert state.faction_discontent_value("workers") == 100.0 - support

    assert thresholds.unrest == 35.0
    assert thresholds.discontent == 55.0
    assert thresholds.extreme == 75.0


def test_active_debuff_is_highest_tier_only():
    state = _calm_state()
    state.adjust_support("workers", -25)  # 70 → 45, недовольство 55
    debuff = state.faction_debuff_for("workers")
    assert debuff is not None
    assert debuff.key == "workers_strike"
    assert state.faction_effect_multiplier("income_multiplier") == pytest.approx(
        0.93
    )
    assert state.faction_effect_multiplier(
        "army_power_multiplier"
    ) == pytest.approx(0.98)
    # Первая ступень (0.97) не складывается со второй.
    assert 0.97 not in (debuff.effects.get("income_multiplier"),)


def test_start_debuffs_reduce_income_army_and_mana():
    calm = _calm_state()
    assert calm.active_faction_debuffs == []
    assert calm.tax_income_preview() == _base_tax(calm)
    calm_army = calm.army_power()
    calm_mana = calm.mana_regen()

    state = GameState()
    assert state.active_faction_debuffs == [
        "workers_unrest",
        "peasant_unrest",
        "intelligentsia_discontent",
        "officer_discontent",
        "clergy_discontent",
        "bureaucratic_sabotage",
    ]
    income_multiplier = 0.97 * 0.98 * 0.96
    assert state.faction_effect_multiplier(
        "income_multiplier"
    ) == pytest.approx(income_multiplier)
    assert state.faction_effect_multiplier(
        "army_power_multiplier"
    ) == pytest.approx(0.97)
    assert state.faction_effect_bonus("mana_regen_bonus") == pytest.approx(-2.0)

    assert state.tax_income_preview() == round(
        _base_tax(state) * income_multiplier
    )
    assert state.tax_income_preview() < calm.tax_income_preview()
    expected_army = round(
        _base_army(state)
        * (1.0 + state.ministry_army_bonus())
        * 0.97
    )
    assert state.army_power() == expected_army
    assert state.army_power() < calm_army
    assert state.mana_regen() == calm_mana - 2


def test_income_debuff_changes_tax_and_player_nation_income():
    calm = _calm_state()
    base_tax = _base_tax(calm)
    calm_player_income = calm.nation_income("player")
    foreign_income = calm.nation_income("raven")

    state = _calm_state()
    state.adjust_support("workers", -5)  # 70 → 65, недовольство 35
    assert state.faction_debuff_for("workers").key == "workers_unrest"
    assert state.faction_effect_multiplier(
        "income_multiplier"
    ) == pytest.approx(0.97)
    assert state.tax_income_preview() == round(base_tax * 0.97)
    assert state.tax_income_preview() == 155
    assert state.nation_income("player") == round(calm_player_income * 0.97)
    # Дебаффы фракций касаются только собственной державы.
    assert state.nation_income("raven") == foreign_income


def test_stronger_income_debuffs_multiply_and_stack_across_factions():
    calm = _calm_state()
    base_tax = _base_tax(calm)
    state = _calm_state()
    state.adjust_support("workers", -25)  # 45, workers_strike ×0.93
    assert state.faction_debuff_for("workers").key == "workers_strike"
    assert state.tax_income_preview() == round(base_tax * 0.93)
    assert state.tax_income_preview() == 149

    state.adjust_support("officials", -25)  # 45, administrative_collapse ×0.9
    assert state.faction_debuff_for("officials").key == "administrative_collapse"
    assert state.faction_effect_multiplier(
        "income_multiplier"
    ) == pytest.approx(0.93 * 0.9)
    assert state.tax_income_preview() == round(base_tax * 0.93 * 0.9)


def test_army_power_multiplier_debuff_applies_and_scales_by_tier():
    calm = _calm_state()
    base_army = _base_army(calm)
    state = _calm_state()
    state.adjust_support("military", -5)  # 70 → 65, officer_discontent ×0.97
    assert state.faction_debuff_for("military").key == "officer_discontent"
    assert state.faction_effect_multiplier(
        "army_power_multiplier"
    ) == pytest.approx(0.97)
    expected = round(base_army * (1.0 + state.ministry_army_bonus()) * 0.97)
    assert state.army_power() == expected
    assert state.army_power() < calm.army_power()

    state.adjust_support("military", -20)  # 45, mutiny_threat ×0.93 и −1 стабильности
    assert state.faction_debuff_for("military").key == "mutiny_threat"
    assert state.faction_effect_multiplier(
        "army_power_multiplier"
    ) == pytest.approx(0.93)
    expected = round(base_army * (1.0 + state.ministry_army_bonus()) * 0.93)
    assert state.army_power() == expected
    assert state.faction_effect_bonus("stability_per_turn") == -1.0
    assert state.political_stability_per_turn() == -1.0
    assert state._effect_bonus("", "stability_per_turn") == -1.0


def test_stability_debuff_combines_with_political_rule_effect():
    state = _calm_state()
    state.adjust_support("military", -25)  # 45, недовольство 55
    assert state.faction_debuff_for("military").key == "mutiny_threat"
    assert state.political_stability_per_turn() == -1.0

    ok, _message = state.enact_political_action("press_censorship", "law")
    assert ok
    assert state.political_rule_effect("stability_per_turn") == pytest.approx(
        1.0
    )
    assert state.political_stability_per_turn() == pytest.approx(0.0)


def test_mana_regen_bonus_debuff_changes_mana_and_second_tier_income():
    calm = _calm_state()
    state = _calm_state()
    state.adjust_support("intelligentsia", -20)  # 70 → 50
    assert state.faction_debuff_for("intelligentsia").key == (
        "intelligentsia_discontent"
    )
    assert state.faction_effect_bonus("mana_regen_bonus") == -1.0
    assert state.mana_regen() == calm.mana_regen() - 1

    state.adjust_support("intelligentsia", -5)  # 45, academic_exodus
    assert state.faction_debuff_for("intelligentsia").key == "academic_exodus"
    assert state.faction_effect_bonus("mana_regen_bonus") == -2.0
    assert state.mana_regen() == calm.mana_regen() - 2
    assert state.faction_effect_multiplier(
        "income_multiplier"
    ) == pytest.approx(0.97)
    assert state.tax_income_preview() == round(_base_tax(state) * 0.97)

    officials = _calm_state()
    officials.adjust_support("officials", -25)  # 45, administrative_collapse
    assert officials.faction_debuff_for("officials").key == (
        "administrative_collapse"
    )
    assert officials.faction_effect_bonus("mana_regen_bonus") == -1.0
    assert officials.mana_regen() == calm.mana_regen() - 1


def test_debuffs_are_removed_when_support_recovers():
    state = GameState()
    assert state.faction_debuff_for("workers").key == "workers_unrest"
    income = state.tax_income_preview()
    army = state.army_power()
    mana = state.mana_regen()

    state.adjust_support("workers", 100.0)  # 55 → 100, недовольство 0
    assert state.support_value("workers") == 100.0
    assert state.faction_discontent_value("workers") == 0.0
    assert state.faction_debuff_for("workers") is None
    assert "workers_unrest" not in state.active_faction_debuffs
    assert state.faction_discontent["workers"] == 0.0
    assert state.tax_income_preview() > income

    for key in state.support_people:
        state.adjust_support(key, 100.0)
    assert state.active_faction_debuffs == []
    assert state.faction_debuffs() == ()
    assert state.faction_debuff_entries() == []
    assert state.faction_effect_multiplier("income_multiplier") == 1.0
    assert state.faction_effect_multiplier("army_power_multiplier") == 1.0
    assert state.faction_effect_bonus("mana_regen_bonus") == 0.0
    assert state.tax_income_preview() > income
    assert state.army_power() > army
    assert state.mana_regen() > mana
    assert state.faction_debuff_report_line() == CATALOG.factions.texts.report_none


def test_adjusted_support_revives_debuff_when_crossing_threshold():
    state = _calm_state()
    state.adjust_support("workers", -4.0)  # 66, недовольство 34 — спокойно
    assert state.faction_debuff_for("workers") is None
    assert state.active_faction_debuffs == []
    state.adjust_support("workers", -1.0)  # 65, недовольство 35 — первая ступень
    assert state.faction_debuff_for("workers").key == "workers_unrest"
    state.adjust_support("workers", -20.0)  # 45, недовольство 55 — вторая ступень
    assert state.faction_debuff_for("workers").key == "workers_strike"
    state.adjust_support("workers", 25.0)  # 70, снова спокойно
    assert state.faction_debuff_for("workers") is None


def test_discontent_count_and_context_use_threshold_from_json():
    state = GameState()
    assert state.discontent_faction_count() == 0
    assert build_context(state)["discontent_factions"] == "0"

    state.adjust_support("workers", -11.0)  # 55 → 44, недовольство 56
    assert state.faction_discontent_value("workers") == pytest.approx(56.0)
    assert state.discontent_faction_count() == 1
    assert build_context(state)["discontent_factions"] == "1"

    state.adjust_support("workers", 2.0)  # 46, недовольство 54 < 55
    assert state.discontent_faction_count() == 0
    assert build_context(state)["discontent_factions"] == "0"

    state.adjust_support("workers", -1.0)  # 45, недовольство 55 == порог
    assert state.discontent_faction_count() == 1

    state.adjust_support("officials", -5.0)  # 50 → 45, недовольство 55
    assert state.discontent_faction_count() == 2
    assert build_context(state)["discontent_factions"] == "2"
    threshold = CATALOG.factions.thresholds.discontent
    assert threshold == 55.0


def test_faction_section_roundtrips_through_save_payload():
    state = GameState()
    state.adjust_support("workers", -20.0)  # 35 → workers_strike
    state.adjust_support("officials", -10.0)  # 40 → administrative_collapse
    state.adjust_support("military", -30.0)  # 34 → mutiny_threat
    payload = state.to_dict()

    factions = payload["factions"]
    assert set(factions) == {"discontent", "debuffs"}
    assert set(factions["discontent"]) == set(CATALOG.factions.order)
    assert factions["discontent"]["workers"] == pytest.approx(65.0)
    assert factions["discontent"]["officials"] == pytest.approx(60.0)
    assert factions["discontent"]["military"] == pytest.approx(66.0)
    assert factions["debuffs"] == [
        debuff.key for debuff in state.faction_debuffs()
    ]

    restored = GameState.from_dict(payload)
    assert restored.to_dict() == payload
    assert restored.faction_discontents() == state.faction_discontents()
    assert restored.faction_discontent == state.faction_discontent
    assert restored.active_faction_debuffs == state.active_faction_debuffs
    assert [d.key for d in restored.faction_debuffs()] == [
        d.key for d in state.faction_debuffs()
    ]
    assert restored.tax_income_preview() == state.tax_income_preview()
    assert restored.army_power() == state.army_power()
    assert restored.mana_regen() == state.mana_regen()
    assert restored.faction_debuff_report_line() == (
        state.faction_debuff_report_line()
    )


def test_to_dict_recomputes_stored_faction_state_from_support():
    state = GameState()
    state.support_people["workers"] = 100.0
    state.support_people["military"] = 100.0
    # Поля синхронизируются при сериализации, как и при adjust_support.
    assert "workers_unrest" in state.active_faction_debuffs
    payload = state.to_dict()
    assert state.faction_discontent["workers"] == 0.0
    assert state.faction_discontent["military"] == 0.0
    assert "workers_unrest" not in state.active_faction_debuffs
    assert payload["factions"]["discontent"]["workers"] == 0.0
    assert "workers_unrest" not in payload["factions"]["debuffs"]


def test_old_save_without_factions_section_recomputes_debuffs():
    state = _calm_state()
    state.adjust_support("workers", -5.0)  # 65 → workers_unrest
    payload = state.to_dict()
    legacy = copy.deepcopy(payload)
    legacy.pop("factions")

    restored = GameState.from_dict(legacy)
    assert restored.to_dict() == payload
    assert restored.faction_debuff_for("workers").key == "workers_unrest"
    assert restored.faction_discontent_value("workers") == 35.0
    assert restored.tax_income_preview() == state.tax_income_preview()
    assert restored.faction_debuff_report_line() == (
        state.faction_debuff_report_line()
    )


def test_old_save_with_custom_support_and_without_factions_gets_debuffs():
    payload = GameState().to_dict()
    payload.pop("factions")
    payload["support"]["people"]["military"] = 40.0
    restored = GameState.from_dict(payload)
    assert restored.faction_discontent_value("military") == 60.0
    assert restored.faction_debuff_for("military").key == "mutiny_threat"
    assert restored.faction_discontent["military"] == 60.0
    assert "mutiny_threat" in restored.active_faction_debuffs
    assert restored.to_dict()["factions"] == {
        "discontent": {
            "workers": 45.0,
            "peasants": 40.0,
            "intelligentsia": 48.0,
            "military": 60.0,
            "clergy": 42.0,
            "officials": 50.0,
        },
        "debuffs": [
            "workers_unrest",
            "peasant_unrest",
            "intelligentsia_discontent",
            "mutiny_threat",
            "clergy_discontent",
            "bureaucratic_sabotage",
        ],
    }


@pytest.mark.parametrize(
    ("mutator", "match"),
    [
        (lambda payload: payload.update(factions=[]), "factions"),
        (
            lambda payload: payload["factions"].pop("debuffs"),
            "только поля discontent и debuffs",
        ),
        (
            lambda payload: payload["factions"].update(extra=1),
            "только поля discontent и debuffs",
        ),
        (
            lambda payload: payload["factions"]["discontent"].pop("workers"),
            "order",
        ),
        (
            lambda payload: payload["factions"]["discontent"].update(ghost=1.0),
            "order",
        ),
        (
            lambda payload: payload["factions"]["discontent"].update(workers=10.0),
            "не соответствует шкале поддержки",
        ),
        (
            lambda payload: payload["factions"]["discontent"].update(
                workers=150.0
            ),
            "discontent.workers",
        ),
        (
            lambda payload: payload["factions"]["discontent"].update(workers="45"),
            "discontent.workers",
        ),
        (
            lambda payload: payload["factions"]["discontent"].update(workers=True),
            "discontent.workers",
        ),
        (
            lambda payload: payload["factions"].update(debuffs=""),
            "списком строк",
        ),
        (
            lambda payload: payload["factions"].update(debuffs=[1]),
            "списком строк",
        ),
        (
            lambda payload: payload["factions"].update(
                debuffs=["workers_unrest", "workers_unrest"]
            ),
            "повторяются",
        ),
        (
            lambda payload: payload["factions"].update(debuffs=[]),
            "состав не соответствует",
        ),
        (
            lambda payload: payload["factions"].update(
                debuffs=["workers_unrest"]
            ),
            "состав не соответствует",
        ),
        (
            lambda payload: payload["support"]["people"].update(workers=70.0),
            "не соответствует шкале поддержки",
        ),
    ],
)
def test_broken_faction_sections_are_rejected_on_load(mutator, match):
    payload = GameState().to_dict()
    mutator(payload)
    with pytest.raises(ValueError, match=match):
        GameState.from_dict(payload)


def test_initial_and_turn_reports_show_active_faction_debuffs():
    state = GameState()
    line = state.faction_debuff_report_line()
    assert line == (
        "Дебаффы недовольных фракций: Рабочие — Рабочее брожение; "
        "Крестьяне — Крестьянское недовольство; "
        "Интеллигенция — Критика властей; "
        "Военные — Ропот офицеров; "
        "Духовенство — Церковное недовольство; "
        "Чиновничество — Сарафанное сопротивление."
    )
    assert state.reports[-1] == line

    events = state.end_turn()
    assert line in events
    assert state.reports == events
    assert state.reports[-2] == line

    calm = _calm_state()
    calm_line = calm.faction_debuff_report_line()
    assert calm_line == CATALOG.factions.texts.report_none
    calm_events = calm.end_turn()
    assert calm_line in calm_events
    assert calm.reports == calm_events
