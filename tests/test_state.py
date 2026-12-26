from __future__ import annotations

import pytest
from game.state import (
    FOREIGN_NATION_KEYS,
    UNITS,
    ActiveEffect,
    GameState,
    Metrics,
    date_label_for_turn,
)

from game import rules


def test_initial_metrics_have_exactly_three_fields():
    state = GameState()
    assert set(Metrics.__dataclass_fields__) == {"money", "manpower", "mana"}
    assert isinstance(state.metrics.money, float)
    assert isinstance(state.metrics.mana, float)
    assert set(state.metrics.manpower) == {"peasants", "burghers", "nobles", "clergy"}
    assert state.metrics.total_manpower == sum(state.metrics.manpower.values())


def test_every_unit_requires_people_of_known_estates():
    assert UNITS
    multi_estate = 0
    for key, unit in UNITS.items():
        cost = unit.manpower_cost
        assert cost, key
        assert sum(cost.values()) >= 1, key
        for kind, amount in cost.items():
            assert amount > 0, key
            assert kind in rules.MANPOWER_ORDER, key
        if len(cost) > 1:
            multi_estate += 1
    assert multi_estate >= 1
    assert UNITS["infantry"].manpower_cost == {"peasants": 1}


def test_initial_reports_are_computed_from_state():
    state = GameState()
    assert state.reports
    assert any("900" in line for line in state.reports)
    assert any("налоговая ставка 25%" in line.lower() for line in state.reports)


def test_end_turn_collects_taxes_pays_upkeep_and_sets_reports():
    state = GameState()
    money_before = state.metrics.money
    mana_before = state.metrics.mana
    taxes = state.tax_income_preview()
    expenses = state.total_expenses()
    population_before = dict(state.metrics.manpower)

    events = state.end_turn()

    assert state.turn == 2
    assert state.metrics.money == money_before + taxes - expenses
    assert state.metrics.mana == mana_before + state.mana_regen()
    assert state.reports == events
    assert events[-1].startswith("Начался ход 2")
    for kind, value in population_before.items():
        assert state.metrics.manpower[kind] >= value
    assert state.used_spells == set()


def test_develop_recruit_and_spell_change_state():
    state = GameState()
    province = state.get_province("ash_fields")
    assert province is not None
    money_before = state.metrics.money
    cost = state.develop_cost(province)

    ok, message = state.develop_province(province.key)
    assert ok, message
    assert province.development == 1
    assert province.is_building
    assert province.build_turns_left == rules.DEVELOP_BUILD_TURNS
    assert state.metrics.money == money_before - cost

    infantry_before = state.army["infantry"]
    peasants_before = state.metrics.manpower["peasants"]
    ok, message = state.recruit("infantry")
    assert ok, message
    assert state.army["infantry"] == infantry_before + 1
    assert state.metrics.manpower["peasants"] < peasants_before

    mana_before = state.metrics.mana
    ok, message = state.cast_spell("morning_prayer")
    assert ok, message
    assert state.metrics.mana == mana_before - 12
    assert "morning_prayer" in state.used_spells
    assert state.effect_active("morning_prayer")
    ok, message = state.cast_spell("morning_prayer")
    assert not ok
    assert "действует" in message


def test_construction_takes_turns_and_completes_development():
    state = GameState()
    province = state.get_province("ash_fields")
    assert province is not None
    population_before = province.population

    ok, message = state.develop_province(province.key)
    assert ok, message
    assert province.development == 1
    assert province.build_turns_left == rules.DEVELOP_BUILD_TURNS

    for remaining in range(rules.DEVELOP_BUILD_TURNS - 1, 0, -1):
        events = state.end_turn()
        assert province.development == 1
        assert province.build_turns_left == remaining
        assert not any("завершено" in line for line in events)

    events = state.end_turn()
    assert province.development == 2
    assert province.build_turns_left == 0
    assert not province.is_building
    assert province.population == population_before + rules.DEVELOP_POPULATION_GAIN
    assert any(province.name in line and "завершено" in line for line in events)
    assert any(province.name in line and "завершено" in line for line in state.log)


def test_construction_can_run_in_many_provinces_without_slot_limit():
    state = GameState()
    state.metrics.money = 100_000.0
    targets = list(state.player_provinces)
    assert targets
    started = {province.key: province.development for province in targets}

    for province in targets:
        ok, message = state.develop_province(province.key)
        assert ok, message
        assert province.is_building

    assert len(state.construction_sites()) == len(targets)
    for _ in range(rules.DEVELOP_BUILD_TURNS):
        state.end_turn()
    assert all(
        province.development == started[province.key] + 1
        for province in targets
    )


def test_second_construction_in_same_province_is_blocked():
    state = GameState()
    state.metrics.money = 10_000.0
    province = state.get_province("ash_fields")
    assert province is not None
    ok, _message = state.develop_province(province.key)
    assert ok
    money_after_start = state.metrics.money

    ok, message = state.develop_province(province.key)

    assert not ok
    assert message == rules.REASONS["already_building"]
    assert state.metrics.money == money_after_start
    assert province.build_turns_left == rules.DEVELOP_BUILD_TURNS


def test_tax_rate_is_clamped():
    state = GameState()
    state.set_tax_rate(0.99)
    assert state.tax_rate == 0.40
    state.set_tax_rate(0.01)
    assert state.tax_rate == 0.10


def test_state_serialization_roundtrip_keeps_everything():
    state = GameState()
    state.tax_rate = 0.33
    state.develop_province("ash_fields")
    state.recruit("infantry")
    state.cast_spell("morning_prayer")
    state.spell_target = "gallen"
    state.end_turn()

    payload = state.to_dict()
    restored = GameState.from_dict(payload)

    assert restored.to_dict() == payload
    assert restored.reports == state.reports
    assert restored.log == state.log
    assert restored.used_spells == state.used_spells
    assert restored.active_effects == state.active_effects
    assert restored.spell_target == "gallen"
    assert restored.army == state.army
    province = restored.get_province("ash_fields")
    assert province is not None
    assert province.build_turns_left == state.get_province("ash_fields").build_turns_left


def test_legacy_province_without_construction_field_loads():
    payload = GameState().to_dict()
    for province in payload["provinces"]:
        province.pop("build_turns_left", None)

    restored = GameState.from_dict(payload)

    assert all(province.build_turns_left == 0 for province in restored.provinces)


def test_legacy_save_without_magic_fields_loads():
    payload = GameState().to_dict()
    payload.pop("active_effects")
    payload.pop("spell_target")

    restored = GameState.from_dict(payload)

    assert restored.active_effects == []
    assert restored.spell_target == FOREIGN_NATION_KEYS[0]


@pytest.mark.parametrize(
    "mutator",
    [
        lambda data: data.pop("metrics"),
        lambda data: data["metrics"].update(money="много"),
        lambda data: data["metrics"].pop("manpower"),
        lambda data: data["provinces"].clear(),
        lambda data: data["provinces"][0].update(population=-1),
        lambda data: data["provinces"][0].update(terrain=" lava"),
        lambda data: data["provinces"][0].update(build_turns_left=-1),
        lambda data: data["provinces"][0].update(build_turns_left=99),
        lambda data: data.update(reports="не список"),
        lambda data: data.update(turn=0),
    ],
)
def test_serialization_rejects_broken_payloads(mutator):
    payload = GameState().to_dict()
    mutator(payload)
    with pytest.raises(ValueError):
        GameState.from_dict(payload)


def test_date_label_cycles_years():
    assert date_label_for_turn(1) == "Январь 1923 года"
    assert date_label_for_turn(12) == "Декабрь 1923 года"
    assert date_label_for_turn(13) == "Январь 1924 года"


def _without_faction_debuffs(state: GameState) -> GameState:
    """Поднимает поддержку всех слоёв, чтобы проверять чары без дебаффов."""

    for key in state.support_people:
        state.support_people[key] = 100.0
    return state


def test_living_mana_ritual_resists_hostile_sorcery():
    state = _without_faction_debuffs(GameState())
    state.metrics.mana = 100.0
    base_regen = state.mana_regen()
    base_income = state.tax_income_preview()
    state.active_effects.append(
        ActiveEffect(
            spell="famine_shadow",
            target="",
            turns_left=10,
            modifiers={"income_multiplier": 0.7, "stability_per_turn": -4},
        )
    )
    assert state.tax_income_preview() == round(base_income * 0.7)
    assert state._effect_bonus("", "stability_per_turn") == -4

    ok, message = state.cast_spell("arcane_ritual")
    assert ok, message
    assert state.metrics.mana == 82.0
    assert state.mana_regen() == base_regen
    resisted_income = round(base_income * (1.0 - (1.0 - 0.7) * 0.5))
    assert state.tax_income_preview() == resisted_income
    assert state._effect_bonus("", "stability_per_turn") == -2

    for _ in range(5):
        state.end_turn()
    assert not state.effect_active("arcane_ritual")
    assert state.tax_income_preview() == round(base_income * 0.7)
    assert state._effect_bonus("", "stability_per_turn") == -4


def test_prayer_blessing_changes_income_and_expires():
    state = _without_faction_debuffs(GameState())
    base_income = state.tax_income_preview()
    ok, message = state.cast_spell("morning_prayer")
    assert ok, message
    assert state.tax_income_preview() == round(base_income * 1.2)

    state.end_turn()
    assert state.effect_active("morning_prayer")
    assert state.tax_income_preview() >= round(base_income * 1.2)

    state.end_turn()
    assert not state.effect_active("morning_prayer")
    assert state.tax_income_preview() == base_income


def test_prayer_blesses_army_and_mana_regen():
    state = _without_faction_debuffs(GameState())
    state.institution_funding = {
        key: 0 for key in state.institution_funding
    }
    base_power = state.army_power()
    base_regen = state.mana_regen()

    ok, message = state.cast_spell("battle_blessing")
    assert ok, message
    assert state.army_power() == round(base_power * 1.2)

    ok, message = state.cast_spell("grace_prayer")
    assert ok, message
    assert state.mana_regen() == base_regen + 4


def test_ritual_charges_upkeep_and_keeps_residual_effect():
    state = _without_faction_debuffs(GameState())
    state.metrics.mana = 100.0
    base_regen = state.mana_regen()
    base_income = state.tax_income_preview()
    ok, message = state.cast_spell("abundance_ritual")
    assert ok, message
    assert state.metrics.mana == 80.0
    assert state.tax_income_preview() == round(base_income * 1.3)

    expected = 80.0
    for turns_left in (2, 1):
        expected += state.mana_regen() - 5
        events = state.end_turn()
        assert state.metrics.mana == expected
        effect = next(
            item for item in state.active_effects if item.spell == "abundance_ritual"
        )
        assert effect.turns_left == turns_left
        assert any("Поддержание" in line for line in events)

    assert state.effect_active("abundance_ritual")
    expected += state.mana_regen() - 5
    events = state.end_turn()
    assert state.metrics.mana == expected
    effect = next(
        item for item in state.active_effects if item.spell == "abundance_ritual"
    )
    assert effect.turns_left == 0
    assert effect.residual_left == 2
    assert any("остаточную фазу" in line for line in events)

    for residual in (1, 0):
        expected += state.mana_regen()
        state.end_turn()
        assert state.metrics.mana == expected
        if residual:
            assert state.effect_active("abundance_ritual")
        else:
            assert not state.effect_active("abundance_ritual")
    assert base_regen == state.mana_regen()
    assert state.tax_income_preview() == base_income


def test_ritual_is_interrupted_when_upkeep_cannot_be_paid():
    state = _without_faction_debuffs(GameState())
    state.institution_funding = {
        key: 0 for key in state.institution_funding
    }
    state.metrics.mana = 100.0
    state.metrics.manpower["clergy"] = 0
    assert state.cast_spell("abundance_ritual")[0]
    assert state.cast_spell("steel_ritual")[0]
    state.metrics.mana = 0.0

    events = state.end_turn()

    assert any("не хватает маны на поддержание" in line for line in events)
    assert state.effect_active("abundance_ritual")
    assert not state.effect_active("steel_ritual")


def test_curse_hits_chosen_nation_instantly():
    state = GameState()
    state.spell_target = "gallen"
    gallen = state.nations["gallen"]
    stability_before = gallen.stability
    money_before = gallen.money

    ok, message = state.cast_spell("evil_eye")
    assert ok, message
    assert gallen.name in message
    assert gallen.stability == max(0.0, stability_before - 16)
    assert gallen.money == max(0.0, money_before - 40)
    assert "evil_eye" in state.used_spells
    assert not state.effect_active("evil_eye")

    ok, message = state.cast_spell("evil_eye")
    assert not ok
    assert "уже применено" in message


def test_curse_requires_a_foreign_target():
    state = GameState()
    ok, message = state.cast_spell("evil_eye", target="player")
    assert not ok
    assert "держава-цель" in message
    assert "evil_eye" not in state.used_spells


def test_sorcery_debuffs_enemy_income_and_army_until_expired():
    state = GameState()
    state.metrics.mana = 200.0
    state.spell_target = "gallen"
    gallen = state.nations["gallen"]
    base_income = state.nation_income("gallen")
    base_army = state.effective_nation_army("gallen")
    stability_before = gallen.stability

    ok, message = state.cast_spell("famine_shadow")
    assert ok, message
    assert state.nation_income("gallen") == round(base_income * 0.7)
    state._process_active_effects()
    assert gallen.stability == stability_before - 4

    effect = next(
        item for item in state.active_effects if item.spell == "famine_shadow"
    )
    assert effect.target == "gallen"
    for _ in range(3):
        state._process_active_effects()
        state._tick_active_effects()
    assert state.effect_active("famine_shadow")
    assert effect.turns_left == 0 and effect.residual_left == 2
    assert state.nation_income("gallen") == round(base_income * 0.7)

    for _ in range(2):
        state._tick_active_effects()
    assert not state.effect_active("famine_shadow")
    assert state.nation_income("gallen") == base_income
    assert state.effective_nation_army("gallen") == base_army

    assert state.cast_spell("numbing_sorcery")[0]
    assert state.effective_nation_army("gallen") == round(gallen.army * 0.75)


def test_multiple_recruit_scales_costs_and_adds_all_units():
    state = GameState()
    unit = UNITS["infantry"]
    money_before = state.metrics.money
    peasants_before = state.metrics.manpower["peasants"]
    army_before = state.army.get("infantry", 0)
    instance_ids = {item.id for item in state.unit_instances}

    ok, message = state.recruit("infantry", 3)
    assert ok, message
    assert state.army["infantry"] == army_before + 3
    assert state.metrics.money == money_before - state.inflated_money(unit.money_cost) * 3
    assert (
        state.metrics.manpower["peasants"]
        == peasants_before - unit.manpower_cost["peasants"] * 3
    )
    new_instances = [
        item for item in state.unit_instances if item.id not in instance_ids
    ]
    assert len(new_instances) == 3
    assert all(
        item.unit_key == "infantry" and item.owner == "player"
        for item in new_instances
    )
    assert len({item.id for item in new_instances}) == 3
    assert message

    restored = GameState.from_dict(state.to_dict())
    assert restored.to_dict() == state.to_dict()


def test_multiple_recruit_is_all_or_nothing_and_reports_scaled_costs():
    state = GameState()
    peasants_before = state.metrics.manpower["peasants"]
    army_before = state.army.get("infantry", 0)
    instances_before = len(state.unit_instances)

    state.metrics.money = 329
    reason = state.recruit_block_reason("infantry", 3)
    assert "330" in reason
    ok, message = state.recruit("infantry", 3)
    assert not ok and message == reason
    assert state.metrics.money == 329
    assert state.metrics.manpower["peasants"] == peasants_before
    assert state.army.get("infantry", 0) == army_before
    assert len(state.unit_instances) == instances_before

    state.metrics.money = 1000
    state.metrics.mana = 79
    reason = state.recruit_block_reason("mages", 2)
    assert "80" in reason
    ok, message = state.recruit("mages", 2)
    assert not ok and message == reason
    assert state.metrics.money == 1000
    assert state.metrics.mana == 79
    assert state.army.get("mages", 0) == 0

    state = GameState()
    state.metrics.money = 1000
    needed = UNITS["infantry"].manpower_cost["peasants"] * 3
    state.metrics.manpower["peasants"] = needed - 1
    army_before = state.army.get("infantry", 0)
    instances_before = len(state.unit_instances)
    reason = state.recruit_block_reason("infantry", 3)
    assert rules.MANPOWER_LABELS["peasants"] in reason
    ok, message = state.recruit("infantry", 3)
    assert not ok and message == reason
    assert state.metrics.money == 1000
    assert state.metrics.manpower["peasants"] == needed - 1
    assert state.army.get("infantry", 0) == army_before
    assert len(state.unit_instances) == instances_before


def test_multiple_recruit_rejects_non_positive_and_non_integer_counts():
    for count in (0, -1, True, 1.5, "2"):
        state = GameState()
        money_before = state.metrics.money
        army_before = dict(state.army)
        instances_before = len(state.unit_instances)
        assert state.recruit_block_reason("infantry", count) == rules.REASONS[
            "invalid_quantity"
        ]
        ok, message = state.recruit("infantry", count)
        assert not ok
        assert message == rules.REASONS["invalid_quantity"]
        assert state.metrics.money == money_before
        assert state.army == army_before
        assert len(state.unit_instances) == instances_before
