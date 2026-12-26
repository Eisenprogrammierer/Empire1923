"""Адаптивная отрисовка описаний: перенос, подбор кегля и отсутствие обрезки."""

from __future__ import annotations

import pygame
from game.nations import FOREIGN_NATION_KEYS, NATION_ORDER, NATIONS
from game.projects import CATALOG as PROJECTS
from game.spells import SPELL_CATEGORIES, SPELLS
from game.state import UNITS

from game import ui


def _words(text: str) -> list[str]:
    return " ".join(text.split()).split()


def _assert_fitted(text: str, rect: pygame.Rect, fitted: ui.FittedText) -> None:
    assert not fitted.is_truncated, text[:80]
    assert _words(" ".join(fitted.lines)) == _words(text)
    assert fitted.height <= rect.height, text[:80]
    assert fitted.width <= rect.width, text[:80]


def _capture_draw(monkeypatch, app, callback) -> list[tuple[str, pygame.Rect, ui.FittedText]]:
    captured: list[tuple[str, pygame.Rect, ui.FittedText]] = []
    original = ui.draw_fitted_text

    def wrapper(surface, text, fonts, color, rect, **kwargs):
        fitted = original(surface, text, fonts, color, rect, **kwargs)
        captured.append((text, pygame.Rect(rect), fitted))
        return fitted

    with monkeypatch.context() as patch:
        patch.setattr(ui, "draw_fitted_text", wrapper)
        callback()
    return captured


def test_fit_wrapped_text_shrinks_font_instead_of_truncating():
    pygame.init()
    fonts = ui.Fonts()
    text = " ".join(["Очень длинное описание державы или полка"] * 6)
    fitted = ui.fit_wrapped_text(
        text,
        fonts,
        260,
        120,
        preferred_size=14,
        min_size=8,
        line_gap=2,
    )
    assert fitted.font_size < 14
    assert not fitted.is_truncated
    assert _words(fitted.text) == _words(text)
    assert fitted.width <= 260
    assert fitted.height <= 120


def test_fit_wrapped_text_truncates_only_when_no_space_left():
    pygame.init()
    fonts = ui.Fonts()
    text = " ".join(["слово"] * 200)
    fitted = ui.fit_wrapped_text(
        text,
        fonts,
        120,
        30,
        preferred_size=12,
        min_size=8,
        line_gap=2,
    )
    assert fitted.font_size == 8
    assert fitted.is_truncated
    assert fitted.height <= 30
    assert fitted.width <= 120


def test_fit_text_line_shrinks_long_title_without_ellipsis():
    pygame.init()
    fonts = ui.Fonts()
    font, line = ui.fit_text_line(
        "Франсуаская Республика",
        fonts,
        180,
        preferred_size=23,
        min_size=10,
        bold=True,
    )
    assert "…" not in line
    assert font.size(line)[0] <= 180
    assert font is not fonts.get(23, bold=True)


def test_army_unit_descriptions_and_costs_fit(app, start_game, monkeypatch):
    start_game()
    army = app.screens["army"]

    def draw_army() -> None:
        app.go("army")
        scroll = 0
        while True:
            army.scroll = scroll
            army.update(0)
            army.draw(app.surface)
            if scroll >= army._max_scroll():
                break
            scroll = min(army._max_scroll(), scroll + 102)

    captured = _capture_draw(monkeypatch, app, draw_army)
    rendered = {text: (rect, fitted) for text, rect, fitted in captured}
    for key, unit in UNITS.items():
        row = army.row_rects[key]
        for text, rect in (
            (unit.description, army._description_rect(row)),
            (army._cost_text(key), army._cost_rect(row)),
        ):
            assert text in rendered, text
            rendered_rect, fitted = rendered[text]
            assert rendered_rect.size == rect.size
            _assert_fitted(text, rect, fitted)
    assert not any(fitted.is_truncated for _text, _rect, fitted in captured)


def test_magic_descriptions_fit_while_scrolling(app, start_game, monkeypatch):
    start_game()
    magic = app.screens["magic"]

    def draw_magic() -> None:
        app.go("magic")
        scroll = 0
        while True:
            magic.scroll = scroll
            magic.update(0)
            magic.draw(app.surface)
            if scroll >= magic._max_scroll():
                break
            scroll = min(magic._max_scroll(), scroll + 96)

    captured = _capture_draw(monkeypatch, app, draw_magic)
    rendered = {text for text, _rect, _fitted in captured}
    for spell in SPELLS.values():
        assert spell.description in rendered, spell.key
    for category in SPELL_CATEGORIES.values():
        assert category["description"] in rendered
    assert not any(fitted.is_truncated for _text, _rect, fitted in captured)


def test_project_descriptions_fit_on_all_tabs(app, start_game, monkeypatch):
    start_game()
    screen = app.screens["projects"]

    def draw_tab(tab_key: str) -> None:
        app.go("projects")
        screen.select_tab(tab_key)
        scroll = 0.0
        while True:
            screen.scroll = scroll
            screen.update(0)
            screen.draw(app.surface)
            limit = screen._max_scroll()
            if scroll >= limit:
                break
            scroll = min(limit, scroll + 480)

    for tab_key, project_kind in (
        ("buildings", "building"),
        ("actions", "action"),
    ):
        captured = _capture_draw(
            monkeypatch, app, lambda key=tab_key: draw_tab(key)
        )
        rendered = {text for text, _rect, _fitted in captured}
        for building in PROJECTS.buildings.values():
            if building.kind != project_kind:
                continue
            assert building.description in rendered, building.key
        assert not any(fitted.is_truncated for _text, _rect, fitted in captured)

    recruitment = _capture_draw(
        monkeypatch, app, lambda: draw_tab("recruitment")
    )
    rendered = {text for text, _rect, _fitted in recruitment}
    for key, unit in UNITS.items():
        assert unit.description in rendered, key
    assert not any(fitted.is_truncated for _text, _rect, fitted in recruitment)


def test_nation_descriptions_and_agendas_fit_everywhere(app, start_game, monkeypatch):
    start_game()
    surface = app.surface
    expected_descriptions = {NATIONS[key].description for key in NATION_ORDER}
    expected_agendas = {NATIONS[key].agenda for key in NATION_ORDER}

    # Карточки держав: прокручиваем все ряды.
    nations = app.screens["nations"]
    captured: list[tuple[str, pygame.Rect, ui.FittedText]] = []

    def draw_nations() -> None:
        app.go("nations")
        nations.update(0)
        scroll = 0
        while True:
            nations.scroll = scroll
            nations.draw(surface)
            if scroll >= nations._max_scroll():
                break
            scroll += 56

    captured.extend(_capture_draw(monkeypatch, app, draw_nations))
    rendered_texts = {text for text, _rect, _fitted in captured}
    assert expected_descriptions <= rendered_texts
    assert expected_agendas <= rendered_texts
    for text, rect, fitted in captured:
        _assert_fitted(text, rect, fitted)

    # Дипломатия: описание и цель выбранной державы.
    diplomacy = app.screens["diplomacy"]
    captured = []

    def draw_diplomacy() -> None:
        app.go("diplomacy")
        diplomacy.update(0)
        for key in FOREIGN_NATION_KEYS:
            diplomacy.selected = key
            diplomacy.draw(surface)

    captured.extend(_capture_draw(monkeypatch, app, draw_diplomacy))
    diplomacy_texts = {text for text, _rect, _fitted in captured}
    for key in FOREIGN_NATION_KEYS:
        assert NATIONS[key].description in diplomacy_texts
        assert "Цель державы: " + NATIONS[key].agenda in diplomacy_texts
    for text, rect, fitted in captured:
        _assert_fitted(text, rect, fitted)

    # Карта мира: цель выбранной державы.
    world = app.screens["world"]
    captured = []

    def draw_world() -> None:
        app.go("world")
        world.update(0)
        for key in NATION_ORDER:
            world.selected = key
            world.draw(surface)

    captured.extend(_capture_draw(monkeypatch, app, draw_world))
    world_texts = {text for text, _rect, _fitted in captured}
    assert expected_agendas <= world_texts
    for text, rect, fitted in captured:
        _assert_fitted(text, rect, fitted)
