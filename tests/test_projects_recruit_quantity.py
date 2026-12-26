"""Вкладка «Наём» экрана «Проекты»: поле количества и множественный найм."""

from __future__ import annotations

import pygame

from game import rules, ui
from game.army.units import UNITS
from game.politics import projects
from game.politics.projects import CATALOG


def _open_recruitment(app, start_game):
    start_game()
    app.go("projects")
    screen = app.screens["projects"]
    screen.select_tab("recruitment")
    screen.update(0)
    return screen


def _unit_item(screen, key: str):
    items, _total = screen._layout()
    return next(
        item
        for item in items
        if item["kind"] == "unit" and item["key"] == key
    )


def _drawn_texts(app, screen) -> list[str]:
    captured: list[str] = []
    original = ui.draw_text

    def wrapper(surface, text, *args, **kwargs):
        captured.append(str(text))
        return original(surface, text, *args, **kwargs)

    ui.draw_text = wrapper
    try:
        screen.draw(app.surface)
    finally:
        ui.draw_text = original
    return captured


def test_projects_quantity_disabled_without_game_and_on_other_tabs(app):
    app.go("projects")
    screen = app.screens["projects"]
    screen.update(0)
    assert screen._show_quantity() is False
    assert screen.quantity_field.enabled is False
    assert screen.quantity_minus.enabled is False
    assert screen.quantity_plus.enabled is False
    screen.draw(app.surface)

    screen.select_tab("recruitment")
    screen.update(0)
    assert screen._show_quantity() is True
    assert screen.quantity_field.enabled is False
    assert screen.quantity_minus.enabled is False
    assert screen.quantity_plus.enabled is False
    assert screen.captures_text is False
    screen.draw(app.surface)


def test_projects_quantity_controls_field_steps_and_escape(
    app, start_game, click, press
):
    screen = _open_recruitment(app, start_game)
    q = screen.quantity_rules
    assert q == rules.RECRUIT_QUANTITY
    assert screen.quantity_field.placeholder == q.placeholder
    assert screen.recruit_quantity() == q.default
    assert screen.quantity_field.enabled is True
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
    assert screen.quantity_field.focused is False
    click(app, screen.quantity_minus.rect.center)
    assert screen.quantity_field.text == "3"
    assert screen.recruit_quantity() == 3

    screen.set_recruit_quantity(q.max + 10)
    assert screen.recruit_quantity() == q.max
    assert screen.quantity_field.text == str(q.max)
    assert screen.quantity_plus.enabled is False
    assert screen.quantity_minus.enabled is True

    screen.set_recruit_quantity(0)
    assert screen.recruit_quantity() == q.min
    assert screen.quantity_field.text == str(q.min)
    assert screen.quantity_minus.enabled is False
    assert screen.quantity_plus.enabled is True

    click(app, screen.quantity_field.rect.center)
    screen.quantity_field.set_text("0")
    click(app, (screen.quantity_rect.left + 6, screen.quantity_rect.centery))
    assert screen.quantity_field.focused is False
    assert screen.quantity_field.text == str(q.min)
    assert screen.captures_text is False

    click(app, screen.quantity_field.rect.center)
    assert screen.captures_text is True
    press(app, pygame.K_ESCAPE)
    assert screen.quantity_field.focused is False
    assert screen.captures_text is False
    assert app.paused is False


def test_projects_recruit_multiple_from_ui_scales_cost_people_and_instances(
    app, start_game, click
):
    screen = _open_recruitment(app, start_game)
    state = app.state
    assert state is not None
    screen.set_recruit_quantity(3)
    screen.update(0)

    item = _unit_item(screen, "infantry")
    recruit_rect = screen._card_button_rect(item["rect"])
    assert screen.view_rect.collidepoint(recruit_rect.center)
    assert recruit_rect.top > screen.quantity_rect.bottom
    assert screen.recruit_buttons["infantry"].enabled is True

    money_before = state.metrics.money
    peasants_before = state.metrics.manpower["peasants"]
    infantry_before = state.army.get("infantry", 0)
    instances_before = len(state.unit_instances)
    expected_cost = 3 * projects.inflated_money(
        state, UNITS["infantry"].money_cost
    )
    click(app, recruit_rect.center)
    assert state.army["infantry"] == infantry_before + 3
    assert state.metrics.money == money_before - expected_cost
    assert (
        state.metrics.manpower["peasants"]
        == peasants_before - UNITS["infantry"].manpower_cost["peasants"] * 3
    )
    assert len(state.unit_instances) == instances_before + 3
    assert screen.current_notice() is not None

    # Нехватка средств для выбранного количества блокирует найм атомарно.
    state.metrics.money = 329
    screen.update(0)
    assert screen.recruit_buttons["infantry"].enabled is False
    assert "330" in state.recruit_block_reason("infantry", 3)
    money = state.metrics.money
    count = state.army.get("infantry", 0)
    click(app, recruit_rect.center)
    assert state.metrics.money == money
    assert state.army.get("infantry", 0) == count
    screen._recruit("infantry")
    assert state.army.get("infantry", 0) == count


def test_projects_recruit_cards_show_scaled_facts_and_reason(
    app, start_game, click
):
    screen = _open_recruitment(app, start_game)
    state = app.state
    assert state is not None
    screen.set_recruit_quantity(3)
    screen.update(0)

    texts = _drawn_texts(app, screen)
    assert projects.price_text(330, 0) in texts
    assert (
        f"{UNITS['infantry'].manpower_cost['peasants'] * 3} крестьяне" in texts
    )
    assert "30 силы" in texts
    assert "12 зол./ход" in texts
    assert "В строю: 4" in texts
    reason = state.recruit_block_reason("mages", 3)
    assert reason and "120" in reason
    assert reason in texts
    assert screen.recruit_buttons["mages"].enabled is False

    # Инфляция входит в цену за всё выбранное количество.
    state.metrics.money = 10000
    screen.set_recruit_quantity(2)
    screen.update(0)
    unit = UNITS["infantry"]
    single = projects.inflated_money(state, unit.money_cost)
    assert single > unit.money_cost
    texts = _drawn_texts(app, screen)
    assert projects.price_text(single * 2, 0) in texts
    assert (
        f"{UNITS['infantry'].manpower_cost['peasants'] * 2} крестьяне" in texts
    )
    assert "8 зол./ход" in texts
    assert screen.recruit_buttons["infantry"].enabled is True

    before = state.metrics.money
    screen._recruit("infantry")
    assert state.metrics.money == before - single * 2


def test_projects_quantity_click_on_bar_does_not_recruit_and_resets(
    app, start_game, click
):
    screen = _open_recruitment(app, start_game)
    state = app.state
    assert state is not None
    screen.set_recruit_quantity(2)
    screen.update(0)
    count = state.army.get("infantry", 0)
    click(app, screen.quantity_rect.center)
    assert state.army.get("infantry", 0) == count

    click(app, screen.quantity_field.rect.center)
    assert screen.quantity_field.focused is True
    app.go("map")
    app.go("projects")
    assert screen.quantity_field.text == ""
    assert screen.quantity_field.focused is False
    assert screen.captures_text is False
    screen.select_tab("recruitment")
    assert screen.recruit_quantity() == screen.quantity_rules.default

    screen.set_recruit_quantity(7)
    click(app, screen.quantity_field.rect.center)
    app.new_game()
    assert screen.active_key == CATALOG.initial_tab
    assert screen.scroll == 0.0
    assert screen.quantity_field.text == ""
    assert screen.quantity_field.focused is False
    assert screen.recruit_quantity() == screen.quantity_rules.default


def test_projects_quantity_headless_render_with_focus_and_scroll(
    app, start_game, click
):
    screen = _open_recruitment(app, start_game)
    screen.set_recruit_quantity(5)
    click(app, screen.quantity_field.rect.center)
    assert screen.captures_text is True
    screen.update(0)
    screen.draw(app.surface)
    screen.scroll = screen._max_scroll()
    screen.update(0)
    screen.draw(app.surface)
    assert screen.scroll == screen._max_scroll()
    assert screen.captures_text is True
