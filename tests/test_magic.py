"""Заклинания: четыре категории, валидация конфига и выбор цели."""

from __future__ import annotations

import copy

import pytest
from game.spells import (
    DEFAULT_SPELLS_DATA,
    SPELL_CATEGORIES,
    SPELL_CATEGORY_ORDER,
    SPELLS,
    _parse_catalog,
    active_spell_status,
    set_spell_target,
    spell_cost_text,
    spell_duration_text,
    spell_meta_text,
    spells_by_category,
)
from game.state import GameState


def test_all_four_categories_are_present_and_ordered():
    assert SPELL_CATEGORY_ORDER == ("prayer", "ritual", "curse", "sorcery")
    for category in SPELL_CATEGORY_ORDER:
        assert SPELL_CATEGORIES[category]["label"]
        assert SPELL_CATEGORIES[category]["description"]
        assert spells_by_category(category), category
    assert all(spell.cost > 0 for spell in SPELLS.values())


def test_spell_texts_are_built_from_config():
    state = GameState()
    state.spell_target = "gallen"
    prayer = SPELLS["morning_prayer"]
    assert "12" in spell_cost_text(prayer)
    assert "2" in spell_duration_text(prayer)
    assert "2" in spell_meta_text(prayer)

    curse = SPELLS["evil_eye"]
    meta = spell_meta_text(curse, state.nations["gallen"].name)
    assert state.nations["gallen"].name in meta

    ritual = SPELLS["abundance_ritual"]
    ok, _message = state.cast_spell(ritual.key)
    assert ok
    effect = state.active_effects[0]
    assert active_spell_status(effect)
    assert "5" in spell_duration_text(ritual)


def test_new_spell_is_added_through_json_only():
    data = copy.deepcopy(DEFAULT_SPELLS_DATA)
    data["spells"]["custom_prayer"] = {
        "name": "Молитва урожая",
        "category": "prayer",
        "cost": 9,
        "duration": 2,
        "description": "Поля дают больше зерна.",
        "effect_text": "+15% к сбору налогов",
        "icon": "lorc/sunrise",
        "effect": {"modifiers": {"income_multiplier": 1.15}},
    }

    catalog = _parse_catalog(data)

    spell = catalog.spells["custom_prayer"]
    assert spell.category == "prayer"
    assert spell.duration == 2
    assert spell.effect["modifiers"]["income_multiplier"] == 1.15
    assert spell.icon == "lorc/sunrise"


def _broken(mutator):
    data = copy.deepcopy(DEFAULT_SPELLS_DATA)
    mutator(data["spells"])
    return data


@pytest.mark.parametrize(
    ("mutator", "message"),
    [
        (
            lambda spells: spells["morning_prayer"].update(duration=0),
            "молитва должна длиться",
        ),
        (
            lambda spells: spells["morning_prayer"].update(upkeep=3),
            "у молитвы нет поддержания",
        ),
        (
            lambda spells: spells["abundance_ritual"].update(upkeep=0),
            "должен тратить ману",
        ),
        (
            lambda spells: spells["abundance_ritual"].update(residual_turns=0),
            "остаточный эффект",
        ),
        (
            lambda spells: spells["evil_eye"].update(
                effect={"modifiers": {"income_multiplier": 0.9}}
            ),
            "мгновенно давать дебафф",
        ),
        (
            lambda spells: spells["famine_shadow"].update(upkeep=0),
            "должна тратить ману",
        ),
        (
            lambda spells: spells["famine_shadow"].update(
                effect={"modifiers": {"unknown": 1.0}}
            ),
            "неизвестные поля",
        ),
        (
            lambda spells: spells["evil_eye"].update(category="chaos"),
            "неизвестная категория",
        ),
        (
            lambda spells: spells["morning_prayer"].update(
                effect={"instant": {"money": -10}}
            ),
            "instant допустим только",
        ),
    ],
)
def test_parser_rejects_broken_spell_definitions(mutator, message):
    with pytest.raises(ValueError, match=message):
        _parse_catalog(_broken(mutator))


def test_living_mana_ritual_resists_sorcery_instead_of_adding_mana():
    ritual = SPELLS["arcane_ritual"]
    assert ritual.category == "ritual"
    assert ritual.upkeep > 0
    assert ritual.residual_turns > 0
    assert ritual.effect["modifiers"] == {"sorcery_resistance": 0.5}
    assert "mana_regen_bonus" not in ritual.effect["modifiers"]


def test_spell_target_changes_only_to_known_foreign_nation():
    state = GameState()
    ok, message = set_spell_target(state, "gallen")
    assert ok
    assert state.spell_target == "gallen"
    assert state.nations["gallen"].name in message

    ok, _message = set_spell_target(state, "unknown")
    assert not ok
    assert state.spell_target == "gallen"


def test_expanded_spells_fill_all_four_categories():
    assert len(SPELLS) >= 60
    for category in SPELL_CATEGORY_ORDER:
        assert len(spells_by_category(category)) >= 13, category
    for key, spell in SPELLS.items():
        assert spell.cost > 0, key
        assert spell.icon, key


def test_new_prayers_and_rituals_apply_combined_modifiers():
    state = GameState()
    base_income = state.tax_income_preview()
    base_regen = state.mana_regen()
    ok, message = state.cast_spell("pilgrim_prayer")
    assert ok
    assert "Молитва паломников" in message
    assert state.effect_active("pilgrim_prayer")
    assert state.tax_income_preview() > base_income
    assert state.mana_regen() == base_regen + 3

    state = GameState()
    base_power = state.army_power()
    ok, _message = state.cast_spell("battle_hymn")
    assert ok
    assert state.army_power() > base_power

    state = GameState()
    ok, _message = state.cast_spell("warding_prayer")
    assert ok
    assert state._sorcery_resistance("") == pytest.approx(0.3)

    state = GameState()
    base_income = state.tax_income_preview()
    ok, _message = state.cast_spell("golden_rite")
    assert ok
    ritual = SPELLS["golden_rite"]
    effect = state.active_effects[0]
    assert effect.upkeep == ritual.upkeep > 0
    assert effect.residual_turns == ritual.residual_turns > 0
    assert state.tax_income_preview() > base_income
    assert state.mana_regen() > GameState().mana_regen()


def test_new_curses_and_sorceries_apply_effects():
    state = GameState()
    state.spell_target = "gallen"
    target = state.nations["gallen"]
    target.army = 300
    target.money = 500.0
    target.stability = 50.0
    ok, message = state.cast_spell("plague_breath")
    assert ok
    assert "Дыхание мора" in message
    assert target.army == 240
    assert target.money == pytest.approx(430.0)
    assert target.stability == pytest.approx(45.0)

    state = GameState()
    state.spell_target = "gallen"
    target = state.nations["gallen"]
    target.army = 1000
    before_income = state.nation_income("gallen")
    assert before_income > 0
    ok, message = state.cast_spell("iron_plague")
    assert ok
    assert "Железная чума" in message
    assert state.effective_nation_army("gallen") == round(1000 * 0.65)
    assert state.nation_income("gallen") == round(before_income * 0.9)


def test_every_spell_casts_and_renders_its_message():
    for key in SPELLS:
        state = GameState()
        state.metrics.mana = 100000
        state.spell_target = "gallen"
        target = state.nations["gallen"]
        target.army = 10000
        target.money = 10000.0
        target.stability = 100.0
        ok, message = state.cast_spell(key, "gallen")
        assert ok, key
        assert message and "{" not in message and "}" not in message, key
