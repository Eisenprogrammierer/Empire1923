"""Демография, распределения способностей, учёба, спорт и пропорции в армии."""

from __future__ import annotations

import copy

import pygame
import pytest
from game.demography import (
    CATALOG,
    cycle_preset,
    gaussian_probabilities,
    normalize_shares,
    quota_counts,
)
from game.institutions import CATALOG as INSTITUTIONS
from game.institutions import build_context as inst_context
from game.military import CATALOG as MILITARY
from game.state import GameState

from game.politics.laws import ActiveLaw


def test_demography_config_covers_age_sex_quality_and_education():
    assert CATALOG.age_groups.order == ("children", "young", "middle", "old")
    assert CATALOG.sexes.order == ("male", "female")
    assert CATALOG.age_groups.min_age == {
        "children": 0,
        "young": 18,
        "middle": 35,
        "old": 55,
    }
    assert "children" not in CATALOG.age_groups.military_allowed
    assert CATALOG.intelligence.order == (
        "mentally_retarded",
        "stupid",
        "average",
        "smart",
        "genius",
    )
    assert CATALOG.strength.order == (
        "disabled",
        "weak",
        "average",
        "strong",
        "champions",
    )
    for rules in (CATALOG.intelligence, CATALOG.strength):
        probabilities = gaussian_probabilities(rules)
        assert sum(probabilities.values()) == pytest.approx(1.0)
        assert probabilities["average"] == max(probabilities.values())
        assert probabilities[rules.order[3]] > probabilities[rules.order[4]]
        assert rules.gaussian.sigma > 0
        assert len(rules.gaussian.thresholds) == len(rules.order) - 1


def test_initial_demography_matches_population_and_age_sex_groups():
    state = GameState()
    summary = state.demography_summary()
    assert summary["total"] == state.metrics.total_manpower
    assert summary["total"] == state.nation_population("player") == 134_000_000
    assert state.demography_context()["population"] == "134 000 000 чел."
    assert set(summary["sex_age"]) == {"male", "female"}
    for sex in ("male", "female"):
        assert set(summary["sex_age"][sex]) == {
            "children",
            "young",
            "middle",
            "old",
        }
    ages = summary["sex_age"]
    assert sum(sum(groups.values()) for groups in ages.values()) == summary["total"]
    assert summary["intelligence"]["average"] > 0
    assert summary["strength"]["champions"] > 0
    assert summary["students"] > 0
    assert summary["athletes"] > 0
    assert 0 < summary["literacy"] <= 1


def test_initial_natural_growth_matches_rates_and_is_positive():
    state = GameState()
    summary = state.demography_summary()
    context = state.demography_context()
    assert summary["birth_rate"] > summary["death_rate"]
    assert summary["births"] == round(summary["total"] * summary["birth_rate"])
    assert summary["deaths"] == min(
        summary["total"], round(summary["total"] * summary["death_rate"])
    )
    assert summary["natural_growth"] == summary["births"] - summary["deaths"] > 0
    assert (
        context["natural_growth"]
        == f"+{summary['natural_growth']:,}".replace(",", " ")
    )
    assert context["births"].startswith(f"{summary['births']:,}".replace(",", " "))


def test_natural_growth_recomputes_without_turn_when_funding_changes():
    state = GameState()
    for key in state.institution_funding:
        state.institution_funding[key] = 0
    low = state.demography_summary()
    assert low["births"] > low["deaths"]
    assert low["natural_growth"] == low["births"] - low["deaths"] > 0
    assert low["natural_growth"] == round(
        low["total"] * (low["birth_rate"] - low["death_rate"])
    ) or abs(
        low["natural_growth"]
        - round(low["total"] * (low["birth_rate"] - low["death_rate"]))
    ) <= 1

    state.institution_funding["social_welfare"] = 3
    state.institution_funding["healthcare"] = 3
    state.institution_funding["education"] = 3
    high = state.demography_summary()
    assert high["birth_rate"] > low["birth_rate"]
    assert high["death_rate"] < low["death_rate"]
    assert high["births"] == round(high["total"] * high["birth_rate"])
    assert high["deaths"] == round(high["total"] * high["death_rate"])
    assert high["natural_growth"] == high["births"] - high["deaths"]
    assert high["natural_growth"] > low["natural_growth"] > 0

    # После хода показатели остаются согласованными с новым населением.
    state.end_turn()
    after = state.demography_summary()
    assert after["natural_growth"] == after["births"] - after["deaths"]
    assert after["natural_growth"] == round(
        after["total"] * (after["birth_rate"] - after["death_rate"])
    ) or abs(
        after["natural_growth"]
        - round(after["total"] * (after["birth_rate"] - after["death_rate"]))
    ) <= 1


def test_zero_population_has_zero_natural_growth():
    state = GameState()
    state.metrics.manpower = {key: 0 for key in state.metrics.manpower}
    summary = state.demography_summary()
    assert summary["total"] == 0
    assert summary["births"] == 0
    assert summary["deaths"] == 0
    assert summary["natural_growth"] == 0


def test_demography_tick_reports_births_deaths_and_updates_manpower():
    state = GameState()
    before = state.demography_summary()["total"]
    events = state.end_turn()
    after = state.metrics.total_manpower
    assert state.demography.total == after
    assert after != before
    tick_events = [event for event in events if event.startswith("Демография")]
    assert len(tick_events) == 1
    assert "{" not in tick_events[0]
    education_events = [event for event in events if event.startswith("Учёба")]
    assert len(education_events) == 1
    assert "{" not in education_events[0]


def test_funding_changes_demography_and_education_metrics():
    state = GameState()
    for key in state.institution_funding:
        state.institution_funding[key] = 0
    low = state.demography_summary()
    low_context = state.demography_context()
    state.institution_funding["social_welfare"] = 3
    state.institution_funding["education"] = 3
    state.institution_funding["healthcare"] = 3
    high = state.demography_summary()
    high_context = state.demography_context()
    assert high["birth_rate"] > low["birth_rate"]
    assert high["death_rate"] < low["death_rate"]
    assert high["students"] > low["students"]
    assert high["athletes"] > low["athletes"]
    assert high["study"] > low["study"]
    assert high["sport"] > low["sport"]
    assert high_context["birth_rate_value"] != low_context["birth_rate_value"]
    assert high_context["death_rate_value"] != low_context["death_rate_value"]
    # Грамотность растёт за ход тем быстрее, чем лучше финансируется образование.
    state.end_turn()
    high_after = state.demography_summary()
    assert high_after["literacy"] > low["literacy"]


def test_demography_save_roundtrip_and_legacy_migration():
    state = GameState()
    state.end_turn()
    payload = state.to_dict()
    assert "demography" in payload
    restored = GameState.from_dict(payload)
    assert restored.to_dict() == payload
    assert restored.demography.total == state.demography.total

    legacy = copy.deepcopy(payload)
    legacy.pop("demography")
    migrated = GameState.from_dict(legacy)
    assert migrated.demography.total == migrated.metrics.total_manpower
    assert migrated.to_dict()["demography"]["sex_age"]

    broken = copy.deepcopy(payload)
    broken["demography"]["literacy"] = "много"
    with pytest.raises(ValueError):
        GameState.from_dict(broken)


def test_composition_shares_validate_cycle_and_quota():
    assert normalize_shares(None, "sex") == {"male": 100, "female": 0}
    assert normalize_shares({"male": 70, "female": 30}, "sex") == {
        "male": 70,
        "female": 30,
    }
    with pytest.raises(ValueError):
        normalize_shares({"male": 60, "female": 30}, "sex")
    with pytest.raises(ValueError):
        normalize_shares({"male": -1, "female": 101}, "sex")
    first = normalize_shares(None, "age")
    second = cycle_preset(first, "age")
    assert second != first
    assert sum(second.values()) == 100
    assert quota_counts(3, {"male": 70, "female": 30}, "sex") == {
        "male": 2,
        "female": 1,
    }
    assert sum(
        quota_counts(5, {"young": 50, "middle": 30, "old": 20}, "age").values()
    ) == 5


def test_recruits_and_formations_carry_sex_age_and_qualities():
    state = GameState()
    state.metrics.money = 5000
    ok, _message = state.recruit("infantry")
    assert ok
    recruit = next(
        item
        for item in state.unit_instances
        if item.owner == "player"
        and item.unit_key == "infantry"
        and not item.formation_id
    )
    assert recruit.sex in CATALOG.sexes.order
    assert recruit.age_group in CATALOG.age_groups.military_allowed
    assert recruit.intelligence in CATALOG.intelligence.order
    assert recruit.strength in CATALOG.strength.order

    # Пропорции передаются в формирование и проверяются при явном выборе.
    make = recruit
    make.sex = "male"
    make.age_group = "young"
    second = copy.deepcopy(make)
    second.id = max(item.id for item in state.unit_instances) + 1
    second.sex = "female"
    second.age_group = "middle"
    state.unit_instances.append(second)
    ok, message = state.recruit("nonexistent")
    assert not ok

    from game import military

    ok, reason = military.create_formation(
        state,
        "squad",
        "golden_harbor",
        unit_ids=[make.id, second.id],
        sex_shares={"male": 100, "female": 0},
        age_shares={"young": 50, "middle": 50, "old": 0},
    )
    assert not ok
    assert reason == MILITARY.battle.reasons["composition_mismatch"]
    ok, message = military.create_formation(
        state,
        "squad",
        "golden_harbor",
        unit_ids=[make.id, second.id],
        sex_shares={"male": 50, "female": 50},
        age_shares={"young": 50, "middle": 50, "old": 0},
    )
    assert ok, message
    formation = state.formations[-1]
    assert formation.sex_shares == {"male": 50, "female": 50}
    assert formation.age_shares == {"young": 50, "middle": 50, "old": 0}
    restored = GameState.from_dict(state.to_dict())
    loaded = next(item for item in restored.formations if item.id == formation.id)
    assert loaded.sex_shares == formation.sex_shares
    assert loaded.age_shares == formation.age_shares


def test_institution_stats_show_demography_education_and_sport():
    state = GameState()
    context = inst_context(state)
    for key in (
        "population",
        "birth_rate",
        "death_rate",
        "natural_growth",
        "literacy",
        "students",
        "athletes",
        "study_progress",
        "sport_progress",
    ):
        assert context[key] and "{" not in context[key], key
    for card_key in ("education", "healthcare", "social_welfare"):
        card = INSTITUTIONS.card(card_key)
        assert card is not None and card.stats
        rendered = card.rendered(context)
        assert rendered["stats"]
        for label, value in rendered["stats"]:
            assert label and value
            assert "{" not in label and "{" not in value
    welfare_labels = {
        label for label, _value in INSTITUTIONS.card("social_welfare").rendered(context)["stats"]
    }
    assert "Рождаемость" in welfare_labels
    assert "Смертность" in welfare_labels
    assert "Естественное движение" in welfare_labels
    education_labels = {
        label for label, _value in INSTITUTIONS.card("education").rendered(context)["stats"]
    }
    assert "Грамотность" in education_labels
    assert "Спортсмены" in education_labels


def test_military_screen_composition_controls_change_proportions(app, start_game):
    start_game()
    app.go("military")
    screen = app.screens["military"]
    screen.update(0)
    before = dict(screen.sex_shares)
    screen.cycle_sex_shares()
    assert screen.sex_shares != before
    assert screen.composition_touched is True
    screen.adjust_age_share("middle", 10)
    assert sum(screen.age_shares.values()) == 100
    screen.set_composition(
        sex_shares={"male": 50, "female": 50},
        age_shares={"young": 40, "middle": 40, "old": 20},
    )
    assert screen.sex_shares == {"male": 50, "female": 50}
    screen.update(0)
    screen.draw(app.surface)
    app._draw()


def test_military_composition_step_field_changes_shares(app, start_game, click, press):
    start_game()
    app.go("military")
    screen = app.screens["military"]
    screen.select_type("squad")
    screen.update(0)
    baseline = dict(screen.age_shares)

    click(app, screen.shares_step_field.rect.center)
    assert screen.captures_text is True
    press(app, pygame.K_2, "2")
    press(app, pygame.K_0, "0")
    assert screen.shares_step() == 20

    click(app, screen.share_buttons[("age", "old", "up")].rect.center)
    assert screen.age_shares["old"] == baseline["old"] + 20
    assert sum(screen.age_shares.values()) == 100
    assert screen.composition_touched is True
    screen.update(0)
    screen.draw(app.surface)

    click(app, screen.share_buttons[("sex", "female", "up")].rect.center)
    assert screen.sex_shares["female"] == 20
    assert sum(screen.sex_shares.values()) == 100

    click(app, screen.shares_step_field.rect.center)
    assert screen.captures_text is True
    assert screen.handle_escape() is True
    assert screen.shares_step_field.focused is False
    assert screen.captures_text is False


def test_military_composition_controls_disabled_for_composite_types(app, start_game):
    start_game()
    app.go("military")
    screen = app.screens["military"]
    screen.select_type("squad")
    screen.update(0)
    assert screen.sex_button.enabled is True
    assert all(button.enabled for button in screen.share_buttons.values())

    screen.select_type("platoon")
    screen.update(0)
    assert screen.sex_button.enabled is False
    assert screen.age_button.enabled is False
    assert all(not button.enabled for button in screen.share_buttons.values())
    screen.draw(app.surface)


def test_demography_screen_opens_from_manpower_chip_and_closes(
    app, start_game, click, press
):
    start_game()
    app.go("map")
    chip = next(chip for chip in app._metric_chips() if chip[0] == "manpower")
    click(app, chip[1].center)
    assert app.current == "demography"
    screen = app.screens["demography"]
    screen.update(0)
    assert screen.close_button.enabled is True
    app._draw()

    summary = app.state.demography_summary()
    context = app.state.demography_context()
    assert str(summary["total"]) not in ("", "0")
    assert context["population"].startswith(
        f"{summary['total']:,}".replace(",", " ")
    )
    assert len(screen._columns(screen.content_rect())) == 3

    click(app, screen.close_button.rect.center)
    assert app.current == "map"

    click(app, next(c for c in app._metric_chips() if c[0] == "manpower")[1].center)
    assert app.current == "demography"
    press(app, pygame.K_ESCAPE)
    assert app.current == "map"


def test_education_funding_and_development_drive_demography_without_turn():
    state = GameState()
    state.institution_funding = {
        key: 0 for key in state.institution_funding
    }
    low = state.demography_summary()
    low_context = state.demography_context()
    assert state.turn == 1

    state.institution_funding["education"] = 3
    educated = state.demography_summary()
    assert educated["birth_rate"] > low["birth_rate"]
    assert educated["death_rate"] < low["death_rate"]
    assert educated["literacy"] > low["literacy"]
    assert educated["births"] > low["births"]
    assert educated["deaths"] < low["deaths"]
    assert educated["natural_growth"] != low["natural_growth"]
    assert educated["students"] > low["students"]
    assert state.turn == 1

    for province in state.player_provinces:
        province.development = 4
    developed = state.demography_summary()
    developed_context = state.demography_context()
    assert developed["birth_rate"] > educated["birth_rate"]
    assert developed["death_rate"] < educated["death_rate"]
    assert developed["literacy"] > educated["literacy"]
    assert developed["natural_growth"] > educated["natural_growth"]
    assert developed["development"] == pytest.approx(4.0)
    assert developed_context["birth_rate_value"] != low_context["birth_rate_value"]
    assert state.turn == 1


def test_completed_projects_boost_births_reduce_deaths_and_raise_literacy():
    state = GameState()
    province = state.player_provinces[0]
    before = state.demography_summary()
    before_context = state.demography_context()

    state.projects[province.key] = {
        "water_towers": {"turns_left": 0, "target": ""},
        "workers_housing": {"turns_left": 0, "target": ""},
        "imperial_museum": {"turns_left": 0, "target": ""},
    }
    after = state.demography_summary()
    after_context = state.demography_context()
    assert state.projects[province.key]["water_towers"]["turns_left"] == 0
    assert after["birth_rate"] == pytest.approx(
        before["birth_rate"] + 0.0004 + 0.0006
    )
    assert after["death_rate"] == pytest.approx(
        before["death_rate"] - 0.0004 - 0.0004
    )
    assert after["literacy"] == pytest.approx(
        min(
            CATALOG.education.max_literacy,
            before["literacy"] + 0.03,
        )
    )
    assert after["births"] >= before["births"]
    assert after["natural_growth"] > before["natural_growth"]
    assert after_context["natural_growth"] != before_context["natural_growth"]
    assert state.turn == 1


def test_demography_effect_text_and_bounds_for_new_project_effects():
    from game.projects import DEFAULT_PROJECTS_DATA

    from game import projects

    for effect in (
        "birth_rate_bonus",
        "death_rate_reduction",
        "literacy_bonus",
    ):
        building = next(
            item
            for item in projects.CATALOG.buildings.values()
            if item.target == "self" and effect in item.effects
        )
        text = projects.effect_text(building)
        assert text and "{" not in text
        label = projects.CATALOG.rules.effect_labels[effect]
        assert label in text

    too_much = copy.deepcopy(DEFAULT_PROJECTS_DATA)
    too_much["buildings"]["imperial_museum"]["effects"]["literacy_bonus"] = 0.5
    with pytest.raises(ValueError, match="превышает"):
        projects._parse_catalog(too_much)

    enemy_demography = copy.deepcopy(DEFAULT_PROJECTS_DATA)
    enemy_demography["buildings"]["annexation_plans"]["effects"] = {
        "birth_rate_bonus": 0.001
    }
    with pytest.raises(ValueError):
        projects._parse_catalog(enemy_demography)


def test_literacy_categories_are_deterministic_and_follow_conditions():
    assert CATALOG.literacy.order == (
        "illiterate",
        "minimal",
        "general",
        "secondary",
        "special",
        "higher",
        "academic",
    )
    assert sum(CATALOG.literacy.weights.values()) == pytest.approx(1.0)
    assert set(CATALOG.literacy.labels) == set(CATALOG.literacy.order)
    assert set(CATALOG.literacy.descriptions) == set(CATALOG.literacy.order)

    state = GameState()
    for key in state.institution_funding:
        state.institution_funding[key] = 0
    low = state.demography_summary()
    low_levels = low["literacy_levels"]
    assert set(low_levels) == set(CATALOG.literacy.order)
    assert sum(low_levels.values()) == low["total"]
    assert low_levels["illiterate"] > low_levels["academic"] > 0
    assert state.demography_summary()["literacy_levels"] == low_levels

    state.institution_funding["education"] = 3
    educated = state.demography_summary()
    educated_levels = educated["literacy_levels"]
    assert sum(educated_levels.values()) == educated["total"]
    assert educated_levels["illiterate"] < low_levels["illiterate"]
    assert educated_levels["higher"] > low_levels["higher"]
    assert educated_levels["academic"] > low_levels["academic"]

    province = state.player_provinces[0]
    for item in state.player_provinces:
        item.development = 5
    developed = state.demography_summary()
    developed_levels = developed["literacy_levels"]
    assert developed_levels["illiterate"] < educated_levels["illiterate"]
    assert developed_levels["special"] > educated_levels["special"]

    state.projects[province.key] = {
        "imperial_museum": {"turns_left": 0, "target": ""},
    }
    projected = state.demography_summary()
    projected_levels = projected["literacy_levels"]
    assert sum(projected_levels.values()) == projected["total"]
    assert projected_levels["illiterate"] < developed_levels["illiterate"]
    assert projected_levels["higher"] > developed_levels["higher"]
    assert state.turn == 1

    context = state.demography_context()
    for key in CATALOG.literacy.order:
        assert context[f"literacy_{key}"]
        assert "%" in context[f"share_literacy_{key}"]


def test_literacy_levels_are_saved_and_migrate_legacy_demography():
    state = GameState()
    state.end_turn()
    state.demography_summary()
    payload = state.to_dict()
    saved_levels = payload["demography"]["literacy_levels"]
    assert set(saved_levels) == set(CATALOG.literacy.order)
    assert sum(saved_levels.values()) == state.demography.total
    restored = GameState.from_dict(payload)
    assert restored.to_dict() == payload
    assert restored.demography_summary()["literacy_levels"] == saved_levels

    legacy = copy.deepcopy(payload)
    legacy["demography"].pop("literacy_levels")
    migrated = GameState.from_dict(legacy)
    assert migrated.to_dict()["demography"]["literacy_levels"] == saved_levels

    broken = copy.deepcopy(payload)
    broken["demography"]["literacy_levels"].pop("academic")
    with pytest.raises(ValueError):
        GameState.from_dict(broken)

    negative = copy.deepcopy(payload)
    negative["demography"]["literacy_levels"]["academic"] = -1
    with pytest.raises(ValueError):
        GameState.from_dict(negative)


def test_education_institution_shows_literacy_categories():
    state = GameState()
    context = inst_context(state)
    rendered = INSTITUTIONS.card("education").rendered(context)["stats"]
    by_label = dict(rendered)
    for label in (
        "Безграмотные",
        "Минимально грамотные",
        "Общее образование",
        "Среднее образование",
        "Специальное образование",
        "Высшее образование",
        "Учёная степень",
    ):
        assert label in by_label
        assert "%" not in by_label[label] and "{" not in by_label[label]


def test_demography_service_config_and_initial_stats():
    service = CATALOG.service
    assert service.min_age_limit == 16
    assert service.base_min_age == 18
    assert service.max_age_limit == 60
    assert service.disabled_category in CATALOG.strength.order
    assert service.unfit_intelligence_category in CATALOG.intelligence.order
    assert 0 < service.base_min_age < service.max_age_limit

    state = GameState()
    summary = state.demography_summary()
    context = state.demography_context()
    total = summary["total"]
    disabled = summary["strength"][service.disabled_category]
    retarded = summary["intelligence"][service.unfit_intelligence_category]
    assert summary["disabled"] == disabled > 0
    assert summary["disabled_share"] == pytest.approx(disabled / total, abs=1e-6)
    expected_share = disabled / total + retarded / total - (
        disabled / total
    ) * (retarded / total)
    assert summary["unfit_share"] == pytest.approx(expected_share, abs=1e-5)
    assert summary["unfit"] == round(total * expected_share)
    assert 0 < summary["fit_for_service"] < total
    assert summary["fit_share"] == pytest.approx(
        summary["fit_for_service"] / total, abs=1e-5
    )
    assert summary["conscription_age"] == service.base_min_age
    assert context["disabled"].startswith(
        f"{disabled:,}".replace(",", " ")
    )
    assert context["unfit"].startswith(
        f"{summary['unfit']:,}".replace(",", " ")
    )
    assert context["fit_for_service"].startswith(
        f"{summary['fit_for_service']:,}".replace(",", " ")
    )
    assert context["disabled_share"].endswith("%")
    assert context["unfit_share"].endswith("%")
    assert context["fit_share"].endswith("%")
    assert context["conscription_age"] == str(service.base_min_age)
    template = CATALOG.screen["summary_service_format"]
    rendered = template.format(**context)
    assert "{" not in rendered
    assert context["fit_for_service"] in rendered
    assert context["fit_share"] in rendered
    assert context["disabled"] in rendered
    assert context["conscription_age"] in rendered


def test_eugenic_and_risky_laws_change_disabled_unfit_and_service():
    base = GameState()
    base_summary = base.demography_summary()

    eugenic = GameState()
    eugenic.active_laws = [ActiveLaw("eugenic_selection", 1)]
    summary = eugenic.demography_summary()
    assert summary["disabled"] < base_summary["disabled"]
    assert summary["disabled_share"] < base_summary["disabled_share"]
    assert summary["unfit"] < base_summary["unfit"]
    assert summary["unfit_share"] < base_summary["unfit_share"]
    assert summary["fit_for_service"] > base_summary["fit_for_service"]
    assert summary["fit_share"] > base_summary["fit_share"]
    assert summary["conscription_age"] == base_summary["conscription_age"]

    risky = GameState()
    risky.active_laws = [ActiveLaw("glider_landing", 1)]
    summary = risky.demography_summary()
    assert summary["disabled"] > base_summary["disabled"]
    assert summary["disabled_share"] > base_summary["disabled_share"]
    assert summary["unfit"] > base_summary["unfit"]
    assert summary["fit_for_service"] < base_summary["fit_for_service"]
    assert summary["fit_share"] < base_summary["fit_share"]

    younger = GameState()
    younger.active_laws = [ActiveLaw("conscription_act", 1)]
    summary = younger.demography_summary()
    assert summary["conscription_age"] == (
        CATALOG.service.base_min_age - 1
    )
    assert summary["fit_for_service"] > base_summary["fit_for_service"]
    context = younger.demography_context()
    assert context["conscription_age"] == "17"

    older = GameState()
    older.active_laws = [ActiveLaw("frontier_militia", 1)]
    summary = older.demography_summary()
    assert summary["conscription_age"] == (
        CATALOG.service.base_min_age + 2
    )
    assert summary["fit_for_service"] < base_summary["fit_for_service"]
    assert summary["fit_share"] < base_summary["fit_share"]


def test_law_effects_on_rates_literacy_development_and_life_quality():
    base = GameState()
    base.active_laws = []
    base_summary = base.demography_summary()

    protection = GameState()
    protection.active_laws = [ActiveLaw("child_protection", 1)]
    summary = protection.demography_summary()
    assert summary["birth_rate"] == pytest.approx(
        base_summary["birth_rate"] + 0.002
    )
    assert summary["death_rate"] == pytest.approx(
        base_summary["death_rate"] - 0.0004
    )
    assert summary["disabled"] < base_summary["disabled"]
    assert summary["fit_for_service"] > base_summary["fit_for_service"]

    risky = GameState()
    risky.active_laws = [ActiveLaw("glider_landing", 1)]
    assert risky.demography_summary()["death_rate"] == pytest.approx(
        base_summary["death_rate"] + 0.0003
    )

    parishes = GameState()
    parishes.active_laws = [ActiveLaw("public_parishes", 1)]
    summary = parishes.demography_summary()
    assert summary["literacy"] > base_summary["literacy"]
    assert summary["literacy_levels"]["illiterate"] < (
        base_summary["literacy_levels"]["illiterate"]
    )
    assert summary["development"] == pytest.approx(
        base_summary["development"] + 0.05
    )

    works = GameState()
    works.active_laws = [ActiveLaw("public_works", 1)]
    summary = works.demography_summary()
    assert summary["development"] == pytest.approx(
        base_summary["development"] + 0.2
    )
    assert summary["literacy"] > base_summary["literacy"]
    assert summary["death_rate"] < base_summary["death_rate"]
    assert summary["birth_rate"] > base_summary["birth_rate"]

    mobility = GameState()
    mobility.active_laws = [ActiveLaw("social_mobility", 1)]
    summary = mobility.demography_summary()
    assert summary["literacy"] > base_summary["literacy"]
    assert summary["development"] == pytest.approx(
        base_summary["development"] + 0.1
    )


def test_service_stats_are_saved_validated_and_migrate_legacy_saves():
    state = GameState()
    state.active_laws = [ActiveLaw("conscription_act", 1)]
    state.end_turn()
    summary = state.demography_summary()
    payload = state.to_dict()
    saved = payload["demography"]
    for key in (
        "disabled_share",
        "unfit_share",
        "unfit",
        "fit_for_service",
        "fit_share",
        "conscription_age",
    ):
        assert key in saved
    assert saved["conscription_age"] == 17
    assert saved["fit_for_service"] == summary["fit_for_service"]
    restored = GameState.from_dict(payload)
    assert restored.to_dict() == payload
    loaded = restored.demography_summary()
    for key in (
        "disabled_share",
        "unfit_share",
        "unfit",
        "fit_for_service",
        "fit_share",
        "conscription_age",
    ):
        assert loaded[key] == summary[key]

    legacy = copy.deepcopy(payload)
    for key in (
        "disabled_share",
        "unfit_share",
        "unfit",
        "fit_for_service",
        "fit_share",
        "conscription_age",
    ):
        legacy["demography"].pop(key)
    migrated = GameState.from_dict(legacy)
    assert migrated.to_dict()["demography"] == saved
    migrated_summary = migrated.demography_summary()
    assert migrated_summary["fit_for_service"] == summary["fit_for_service"]

    for key, value in (
        ("disabled_share", 1.5),
        ("unfit_share", "много"),
        ("unfit", -1),
        ("fit_for_service", 1.5),
        ("fit_share", -0.1),
        ("conscription_age", 10),
    ):
        broken = copy.deepcopy(payload)
        broken["demography"][key] = value
        with pytest.raises(ValueError):
            GameState.from_dict(broken)
