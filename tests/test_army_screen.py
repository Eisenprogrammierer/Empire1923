"""Экран армии: множественный найм, ввод количества и подсказки."""

from __future__ import annotations

import copy
import json
from pathlib import Path

import pygame
import pytest

from game import content, rules, ui
from game.army.units import UNITS
from game.screens.realm.army import ArmyScreen


def _assert_fits(app, button: ui.Button, where: str) -> None:
    font = app.fonts.get(button.font_size, bold=button.accent)
    limit = button.available_label_width()
    assert limit > 0, where
    assert ui.ellipsize(button.label, font, limit) == button.label, where


def test_army_quantity_controls_initial_state_and_disabled_without_game(app):
    screen = app.screens["army"]
    screen.update(0)
    assert screen.quantity_rules == rules.RECRUIT_QUANTITY
    assert screen.quantity_field.placeholder == rules.RECRUIT_QUANTITY.placeholder
    assert screen.recruit_quantity() == rules.RECRUIT_QUANTITY.default
    assert screen.quantity_field.enabled is False
    assert screen.captures_text is False
    assert all(not button.enabled for button in screen.buttons)
    screen.draw(app.surface)

    for button in (
        screen.quantity_minus,
        screen.quantity_plus,
        *screen.recruit_buttons.values(),
        *screen.disband_buttons.values(),
    ):
        _assert_fits(app, button, button.label)


def test_army_quantity_field_steps_clamps_blur_and_escape(app, start_game, click, press):
    start_game()
    app.go("army")
    screen = app.screens["army"]
    rules_q = screen.quantity_rules
    screen.update(0)

    assert screen.quantity_minus.label == rules_q.decrease_label
    assert screen.quantity_plus.label == rules_q.increase_label
    assert screen.quantity_minus.enabled is False
    assert screen.quantity_plus.enabled is True

    click(app, screen.quantity_field.rect.center)
    assert screen.captures_text is True
    assert screen.quantity_field.focused is True
    press(app, pygame.K_3, "3")
    assert screen.quantity_field.text == "3"
    assert screen.recruit_quantity() == 3
    press(app, pygame.K_a, "a")
    assert screen.quantity_field.text == "3"

    click(app, screen.quantity_plus.rect.center)
    assert screen.quantity_field.text == "4"
    assert screen.recruit_quantity() == 4
    assert screen.quantity_field.focused is False
    click(app, screen.quantity_minus.rect.center)
    assert screen.quantity_field.text == "3"
    assert screen.recruit_quantity() == 3

    screen.set_recruit_quantity(rules_q.max + 10)
    assert screen.recruit_quantity() == rules_q.max
    assert screen.quantity_field.text == str(rules_q.max)
    assert screen.quantity_plus.enabled is False
    assert screen.quantity_minus.enabled is True

    screen.set_recruit_quantity(0)
    assert screen.recruit_quantity() == rules_q.min
    assert screen.quantity_field.text == str(rules_q.min)
    assert screen.quantity_minus.enabled is False
    assert screen.quantity_plus.enabled is True

    click(app, screen.quantity_field.rect.center)
    screen.quantity_field.set_text("")
    pass_q = pygame.event.Event(pygame.KEYDOWN, {"key": pygame.K_0, "unicode": "0"})
    screen.handle_event(pass_q)
    assert screen.quantity_field.text == "0"
    assert screen.recruit_quantity() == rules_q.min
    click(app, (screen.left_rect.right - 10, screen.left_rect.top + 10))
    assert screen.quantity_field.focused is False
    assert screen.quantity_field.text == str(rules_q.min)

    click(app, screen.quantity_field.rect.center)
    assert screen.captures_text is True
    press(app, pygame.K_ESCAPE)
    assert screen.quantity_field.focused is False
    assert screen.captures_text is False
    assert app.paused is False


def test_army_multiple_recruit_from_ui_scales_price_reason_and_units(
    app, start_game, click
):
    start_game()
    state = app.state
    assert state is not None
    app.go("army")
    screen = app.screens["army"]
    screen.set_recruit_quantity(3)
    screen.update(0)

    unit = UNITS["infantry"]
    cost = screen._cost_text("infantry", 3)
    assert "330 зол." in cost
    assert f"{unit.manpower_cost['peasants'] * 3} крестьяне" in cost
    assert "содержание 12" in cost
    assert screen.recruit_buttons["infantry"].enabled is True

    assert screen.recruit_buttons["mages"].enabled is False
    assert "120" in screen._recruit_reason("mages")

    money_before = state.metrics.money
    peasants_before = state.metrics.manpower["peasants"]
    infantry_before = state.army.get("infantry", 0)
    instances_before = len(state.unit_instances)
    click(app, screen.recruit_buttons["infantry"].rect.center)
    assert state.army["infantry"] == infantry_before + 3
    assert state.metrics.money == money_before - 330
    assert (
        state.metrics.manpower["peasants"]
        == peasants_before - unit.manpower_cost["peasants"] * 3
    )
    assert len(state.unit_instances) == instances_before + 3
    assert screen.current_notice() is not None

    state.metrics.money = 329
    screen.update(0)
    assert screen.recruit_buttons["infantry"].enabled is False
    assert "330" in screen._recruit_reason("infantry")
    money = state.metrics.money
    count = state.army.get("infantry", 0)
    click(app, screen.recruit_buttons["infantry"].rect.center)
    assert state.metrics.money == money
    assert state.army.get("infantry", 0) == count
    app._draw()

    # Стоимость в интерфейсе всегда пересчитывается от текущего количества.
    state.metrics.money = 5000
    screen.set_recruit_quantity(2)
    screen.update(0)
    assert "220 зол." in screen._cost_text("infantry")
    assert (
        f"{unit.manpower_cost['peasants'] * 2} крестьяне"
        in screen._cost_text("infantry")
    )
    assert screen.recruit_buttons["infantry"].enabled is True


def test_army_quantity_resets_on_enter_and_new_game(app, start_game, click):
    start_game()
    app.go("army")
    screen = app.screens["army"]
    screen.set_recruit_quantity(5)
    click(app, screen.quantity_field.rect.center)
    assert screen.quantity_field.focused is True

    app.go("map")
    app.go("army")
    assert screen.quantity_field.text == ""
    assert screen.quantity_field.focused is False
    assert screen.recruit_quantity() == screen.quantity_rules.default
    assert screen.captures_text is False

    screen.set_recruit_quantity(7)
    click(app, screen.quantity_field.rect.center)
    app.new_game()
    assert screen.quantity_field.text == ""
    assert screen.quantity_field.focused is False
    assert screen.scroll == 0
    assert screen.recruit_quantity() == screen.quantity_rules.default


def test_army_cost_text_still_matches_single_unit_by_default(app):
    screen = app.screens["army"]
    unit = UNITS["infantry"]
    text = screen._cost_text("infantry")
    assert f"{unit.money_cost} зол." in text
    assert f"{unit.manpower_cost['peasants']} крестьяне" in text
    assert f"содержание {unit.upkeep}" in text


def test_army_quantity_headless_render_with_focus_and_selected_count(
    app, start_game, click
):
    start_game()
    app.go("army")
    screen = app.screens["army"]
    screen.set_recruit_quantity(4)
    click(app, screen.quantity_field.rect.center)
    assert screen.captures_text is True
    screen.update(0)
    app._draw()
    screen.scroll = screen._max_scroll()
    screen.update(0)
    app._draw()
    assert screen.scroll == screen._max_scroll()


def test_army_screen_texts_are_loaded_from_rules_json():
    root = Path(__file__).resolve().parent.parent
    shipped = json.loads(
        (root / "configs" / "rules.json").read_text(encoding="utf-8")
    )
    snapshot = json.loads(
        (root / "game" / "defaults" / "rules.json").read_text(encoding="utf-8")
    )
    screen = shipped["army"]["screen"]
    assert shipped == snapshot
    assert rules.ARMY_SCREEN.title == screen["title"] == ArmyScreen.title
    assert rules.ARMY_SCREEN.units_title == screen["units"]["title"]
    assert rules.ARMY_SCREEN.units_icon == screen["units"]["icon"]
    assert rules.ARMY_SCREEN.manpower_title == screen["manpower"]["title"]
    assert rules.ARMY_SCREEN.manpower_icon == screen["manpower"]["icon"]
    assert rules.ARMY_SCREEN.recruit_label == screen["recruit_label"]
    assert rules.ARMY_SCREEN.disband_label == screen["disband_label"]
    assert rules.ARMY_SCREEN.summary_power == screen["summary"]["power"]
    assert rules.ARMY_SCREEN.summary_upkeep_format == screen["summary"]["upkeep_format"]
    assert rules.ARMY_SCREEN.poster_title == screen["poster"]["title"]
    assert rules.ARMY_SCREEN.cost_gold_format == screen["cost"]["gold_format"]
    assert rules.ARMY_SCREEN.cost_upkeep_format == screen["cost"]["upkeep_format"]

    raw = copy.deepcopy(rules.DEFAULT_RULES)
    raw["army"]["screen"]["title"] = ""
    with pytest.raises(ValueError, match="army.screen.title"):
        rules._parse_rules(raw)

    raw = copy.deepcopy(rules.DEFAULT_RULES)
    raw["army"]["screen"]["units"]["extra"] = "лишнее"
    with pytest.raises(ValueError, match="неизвестные поля"):
        rules._parse_rules(raw)

    raw = copy.deepcopy(rules.DEFAULT_RULES)
    del raw["army"]["screen"]["poster"]["line_2"]
    with pytest.raises(ValueError, match="line_2"):
        rules._parse_rules(raw)


def test_invalid_army_screen_config_falls_back_to_snapshot(tmp_path):
    (tmp_path / "rules.json").write_text(
        json.dumps(
            {"army": {"screen": {"title": "   "}}}, ensure_ascii=False
        ),
        encoding="utf-8",
    )
    loader = content.ConfigLoader(tmp_path)
    loaded = loader.load_validated("rules", rules.DEFAULT_RULES, rules._parse_rules)
    assert loader.warnings()
    assert loaded["army"]["screen"]["title"] == (
        rules.DEFAULT_RULES["army"]["screen"]["title"]
    )
    assert loaded["army"]["screen"]["units"]["icon"] == (
        rules.ARMY_SCREEN.units_icon
    )
