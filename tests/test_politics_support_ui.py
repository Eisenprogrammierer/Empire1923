"""Экран политики: шкалы поддержки народа и институтов из JSON."""

from __future__ import annotations

import pygame

import game.config as C
from game.core.content import render
from game.politics.actions import CATALOG
from game.presentation import assets, ui
from game.screens.politics.support.screen import PoliticsScreen


def _open_screen(app):
    app.go("politics")
    screen = app.screens["politics"]
    screen.update(0)
    return screen


def _capture_draw(monkeypatch, screen, app):
    texts: list[str] = []
    bars: list[tuple[pygame.Rect, float, tuple[int, int, int]]] = []
    icons: list[str] = []
    original_text = ui.draw_text
    original_bar = ui.draw_bar
    original_icon = assets.draw_icon
    original_section = ui.SectionTitle.draw

    def spy_text(surface, text, *args, **kwargs):
        texts.append(str(text))
        return original_text(surface, text, *args, **kwargs)

    def spy_bar(surface, rect, ratio, fill_color, *args, **kwargs):
        bars.append((pygame.Rect(rect), float(ratio), fill_color))
        return original_bar(surface, rect, ratio, fill_color, *args, **kwargs)

    def spy_icon(surface, name, *args, **kwargs):
        icons.append(str(name))
        return original_icon(surface, name, *args, **kwargs)

    def spy_section(surface, fonts, pos, text, width, *args, **kwargs):
        texts.append(str(text))
        return original_section(
            surface, fonts, pos, text, width, *args, **kwargs
        )

    with monkeypatch.context() as patch:
        patch.setattr(ui, "draw_text", spy_text)
        patch.setattr(ui, "draw_bar", spy_bar)
        patch.setattr(assets, "draw_icon", spy_icon)
        patch.setattr(ui.SectionTitle, "draw", staticmethod(spy_section))
        screen.draw(app.surface)
    return texts, bars, icons


def test_politics_screen_entries_follow_support_json(app, start_game):
    start_game()
    screen = _open_screen(app)
    assert isinstance(screen, PoliticsScreen)
    state = app.state
    support = CATALOG.support
    entries = screen._support_entries()
    assert [(row["section"], row["key"]) for row in entries] == [
        *[("people", key) for key in support.people_order],
        *[("institutions", key) for key in support.institution_order],
    ]

    for row in entries:
        key = str(row["key"])
        if row["section"] == "people":
            assert row["value"] == state.support_people[key]
            assert row["value"] == support.people[key].initial
        else:
            assert row["value"] == state.support_institutions[key]
            assert row["value"] == support.institutions[key].initial

    target = app.state
    target.support_people["workers"] = 42.5
    target.support_institutions["court"] = 73.0
    refreshed = screen._support_entries()
    by_key = {str(row["key"]): row for row in refreshed}
    for key in support.people_order:
        item = support.people[key]
        row = by_key[key]
        assert row["label"] == item.label
        assert row["icon"] == item.icon
        assert row["value_text"] == render(
            support.value_format,
            value=(
                "42.5" if key == "workers" else f"{item.initial:g}"
            ),
            max=f"{support.max:g}",
        )
        assert 0.0 <= float(row["ratio"]) <= 1.0
    for key in support.institution_order:
        item = support.institutions[key]
        row = by_key[key]
        assert row["label"] == item.label
        assert row["icon"] == item.icon
        assert row["value_text"] == render(
            support.value_format,
            value=("73" if key == "court" else f"{item.initial:g}"),
            max=f"{support.max:g}",
        )

    _header, body, rows = screen._layout()
    assert len(rows) == len(entries)
    for row in rows:
        assert body.contains(row["rect"])
    left = [r for r in rows if r["section"] == "people"]
    right = [r for r in rows if r["section"] == "institutions"]
    assert left and right
    assert all(r["rect"].left == left[0]["rect"].left for r in left)
    assert all(r["rect"].left == right[0]["rect"].left for r in right)
    assert right[0]["rect"].left > left[0]["rect"].right


def test_politics_screen_draws_all_labels_values_and_icons(
    app, start_game, monkeypatch
):
    start_game()
    screen = _open_screen(app)
    texts, bars, icons = _capture_draw(monkeypatch, screen, app)

    assert CATALOG.screen["header"] in texts
    assert CATALOG.screen["support_title"] in texts
    assert any(CATALOG.screen["support_hint"] in text for text in texts)
    support = CATALOG.support
    expected_icons = {
        item.icon for item in support.people.values()
    } | {item.icon for item in support.institutions.values()}
    assert expected_icons <= set(icons)
    assert len(bars) == len(support.people_order) + len(
        support.institution_order
    )
    for item in support.people.values():
        assert item.label in texts
    for item in support.institutions.values():
        assert item.label in texts
    for row in screen._support_entries():
        assert str(row["value_text"]) in texts
    assert all(0.0 <= ratio <= 1.0 for _rect, ratio, _color in bars)


def test_politics_screen_updates_after_actions_and_four_year_recalculation(
    app, start_game, monkeypatch
):
    start_game()
    state = app.state
    state.metrics.money = 10_000.0
    state.metrics.mana = 1_000.0
    screen = _open_screen(app)

    ok, message = state.enact_political_action("martial_law", "decree")
    assert ok, message
    entries = {
        str(row["key"]): row for row in screen._support_entries()
    }
    assert entries["army"]["value"] == 65.0
    assert entries["army"]["value_text"] == "65 / 100"
    texts, _bars, _icons = _capture_draw(monkeypatch, screen, app)
    assert "65 / 100" in texts

    for key in CATALOG.support.people_order:
        state.support_people[key] = 80.0
    events = state.recalculate_support()
    assert events
    assert state.support_institutions["supreme_council"] == 53.0
    assert state.support_institutions["government"] == 53.0
    assert state.support_institutions["court"] == 56.0
    assert state.support_institutions["army"] == 65.0
    assert state.support_institutions["synod"] == 58.0

    screen.update(0)
    entries = {
        str(row["key"]): row for row in screen._support_entries()
    }
    assert entries["supreme_council"]["value_text"] == "53 / 100"
    assert entries["government"]["value_text"] == "53 / 100"
    assert entries["court"]["value_text"] == "56 / 100"
    assert entries["army"]["value_text"] == "65 / 100"
    assert entries["synod"]["value_text"] == "58 / 100"
    texts, _bars, _icons = _capture_draw(monkeypatch, screen, app)
    for value_text in ("53 / 100", "56 / 100", "65 / 100"):
        assert value_text in texts


def test_politics_screen_without_state_shows_no_game_and_renders(
    app, monkeypatch
):
    assert app.state is None
    screen = app.screens["politics"]
    assert screen._support_entries() == []
    screen.update(0)
    screen.on_enter()
    screen.on_new_game()

    captured: list[str] = []
    original_text = ui.draw_text

    def spy_text(surface, text, *args, **kwargs):
        captured.append(str(text))
        return original_text(surface, text, *args, **kwargs)

    monkeypatch.setattr(ui, "draw_text", spy_text)
    screen.draw(app.surface)
    assert CATALOG.screen["no_game"] in captured
    assert CATALOG.screen["header"] in captured
    assert CATALOG.support.institutions["court"].label not in captured

    # До старта партии переход на экран политики не открывает его.
    app.go("politics")
    assert app.current == "menu"


def test_politics_screen_is_reachable_by_hotkey_and_renders_headless(
    app, start_game, press, tmp_path, monkeypatch
):
    start_game()
    assert (
        "politics",
        CATALOG.screen["support_title"],
        "P",
    ) in C.NAV_ITEMS
    press(app, pygame.K_p)
    assert app.current == "politics"
    screen = app.screens["politics"]
    screen.update(0)
    screen.draw(app.surface)

    # Без файлов иконок экран рисует подписи-заглушки и не падает.
    monkeypatch.setattr(assets, "ASSETS_DIR", tmp_path / "missing_assets")
    assets.clear_cache()
    try:
        screen.draw(app.surface)
    finally:
        assets.clear_cache()
