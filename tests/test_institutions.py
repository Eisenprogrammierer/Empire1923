"""Ключевые ведомства Империи: JSON-справочник, вкладки и прокрутка."""

from __future__ import annotations

import copy
import json
import tempfile
from pathlib import Path

import pygame
from game.content import render
from game.institutions import CATALOG, build_context
from game.nations import NATIONS
from game.state import GameState

from game import assets, content, institutions, ui


def _all_rendered_strings(state: GameState | None = None) -> list[str]:
    context = build_context(state) if state is not None else {}
    texts: list[str] = []
    for tab in CATALOG.tabs:
        texts.extend(
            [
                render(tab.title, **context),
                render(tab.subtitle, **context),
                render(tab.summary, **context),
            ]
        )
        for group in tab.groups:
            texts.extend(
                [
                    render(group.title, **context),
                    render(group.description, **context),
                ]
            )
            for card in group.cards:
                rendered = card.rendered(context)
                texts.extend(
                    [
                        str(rendered["name"]),
                        str(rendered["subtitle"]),
                        str(rendered["description"]),
                    ]
                )
                for label, value in rendered["facts"]:
                    texts.extend([str(label), str(value)])
    return texts


def test_catalog_has_required_tabs_groups_and_cards():
    assert CATALOG.tab_keys == (
        "supreme_council",
        "government",
        "supreme_court",
        "prosecutor",
        "synod",
    )
    assert CATALOG.initial_tab == "supreme_council"
    assert set(CATALOG.screen) == {
        "title",
        "header",
        "subtitle",
        "summary_title",
        "state_hint",
        "scroll_hint",
        "empty",
        "no_game",
    }

    council = CATALOG.tab("supreme_council")
    parliament = council.groups[0]
    assert [card.key for card in parliament.cards] == ["reichstag", "reichsrat"]

    government = CATALOG.tab("government")
    assert [group.title for group in government.groups] == [
        "Республиканские министерства",
        "Провинциальные министерства",
    ]
    republican = [card.key for card in government.groups[0].cards]
    provincial = [card.key for card in government.groups[1].cards]
    assert republican == [
        "defense",
        "foreign_affairs",
        "infrastructure",
        "industry",
    ]
    assert provincial == [
        "internal_affairs",
        "justice",
        "finance",
        "healthcare",
        "education",
        "economy",
        "social_welfare",
        "culture",
    ]

    assert [card.key for card in CATALOG.tab("supreme_court").groups[0].cards] == [
        "plenum",
        "cassation",
    ]
    assert [card.key for card in CATALOG.tab("prosecutor").groups[0].cards] == [
        "prosecutor_general",
        "supervision",
    ]
    assert [card.key for card in CATALOG.tab("synod").groups[0].cards] == [
        "holy_synod",
        "clergy",
    ]


def test_all_institution_icons_exist_and_load():
    icons: set[str] = set()
    for tab in CATALOG.tabs:
        if tab.icon:
            icons.add(tab.icon)
        for group in tab.groups:
            for card in group.cards:
                if card.icon:
                    icons.add(card.icon)
    assert icons
    assets.clear_cache()
    try:
        for relative in sorted(icons):
            source = assets.icon(relative)
            assert source is not None, f"не найден значок {relative}"
    finally:
        assets.clear_cache()


def test_templates_render_with_state_and_leave_no_placeholders():
    state = GameState()
    state.metrics.money = 1234.0
    state.metrics.mana = 47.0
    context = build_context(state)
    capital = NATIONS["player"].capital
    assert context["capital"] == "Беррун"
    assert context["turn"] == "1"
    assert context["manpower"]
    assert context["clergy"]
    for value in context.values():
        assert "{" not in value
    texts = _all_rendered_strings(state)
    assert texts
    for text in texts:
        assert text.strip()
        assert "{" not in text, text
        assert "}" not in text, text
    assert "1234" in " ".join(texts)
    assert "Беррун" in " ".join(texts)

    state.provinces = [
        province for province in state.provinces if province.key != capital
    ]
    state.metrics.manpower["clergy"] = 0
    context = build_context(state)
    assert context["capital"] == "—"
    assert context["clergy"] == "0"


def test_custom_tab_and_card_from_json_load_without_code_changes():
    data = copy.deepcopy(institutions.DEFAULT_INSTITUTIONS_DATA)
    data["tabs"].append(
        {
            "key": "test_ministry",
            "title": "Тестовое ведомство",
            "subtitle": "Вкладка из JSON",
            "icon": "lorc/gears",
            "summary": "Ведомство державы {nation}.",
            "groups": [
                {
                    "title": "Отдел",
                    "description": "Группа из JSON.",
                    "columns": 1,
                    "cards": [
                        {
                            "key": "test_card",
                            "name": "Тестовый отдел",
                            "subtitle": "Проверка",
                            "icon": "lorc/gears",
                            "description": "Карточка из JSON.",
                            "facts": [{"label": "Ход", "value": "{turn}"}],
                        }
                    ],
                }
            ],
        }
    )
    with tempfile.TemporaryDirectory() as directory:
        path = Path(directory) / "institutions.json"
        path.write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")
        loader = content.ConfigLoader(Path(directory))
        catalog = loader.load_validated(
            "institutions",
            institutions.DEFAULT_INSTITUTIONS_DATA,
            institutions._parse_catalog,
        )
    assert "test_ministry" in catalog.tab_keys
    tab = catalog.tab("test_ministry")
    assert tab.title == "Тестовое ведомство"
    assert tab.groups[0].cards[0].rendered(build_context(GameState()))["facts"] == [
        ("Ход", "1")
    ]


def test_invalid_institutions_json_falls_back_to_snapshot(tmp_path):
    (tmp_path / "institutions.json").write_text(
        json.dumps({"initial_tab": "missing", "tabs": []}, ensure_ascii=False),
        encoding="utf-8",
    )
    loader = content.ConfigLoader(tmp_path)
    catalog = loader.load_validated(
        "institutions",
        institutions.DEFAULT_INSTITUTIONS_DATA,
        institutions._parse_catalog,
    )
    assert loader.warnings()
    assert catalog.initial_tab == "supreme_council"
    assert catalog.tab_keys == tuple(
        tab["key"] for tab in institutions.DEFAULT_INSTITUTIONS_DATA["tabs"]
    )


def test_duplicate_tabs_and_cards_are_rejected():
    data = copy.deepcopy(institutions.DEFAULT_INSTITUTIONS_DATA)
    data["tabs"].append(copy.deepcopy(data["tabs"][0]))
    try:
        institutions._parse_catalog(data)
    except ValueError as exc:
        assert "повторяется" in str(exc)
    else:
        raise AssertionError("дубликат вкладки должен отклоняться")

    data = copy.deepcopy(institutions.DEFAULT_INSTITUTIONS_DATA)
    card = copy.deepcopy(data["tabs"][0]["groups"][0]["cards"][0])
    data["tabs"][1]["groups"][0]["cards"].append(card)
    try:
        institutions._parse_catalog(data)
    except ValueError as exc:
        assert "повторяется" in str(exc)
    else:
        raise AssertionError("дубликат карточки должен отклоняться")


def test_screen_switches_tabs_by_click_and_renders(app, start_game, click):
    start_game()
    app.go("institutions")
    screen = app.screens["institutions"]
    assert screen.active_key == "supreme_council"
    screen.update(0)
    assert [key for key, _button in screen.tab_buttons] == list(CATALOG.tab_keys)

    government = next(
        button for key, button in screen.tab_buttons if key == "government"
    )
    click(app, government.rect.center)

    assert screen.active_key == "government"
    assert screen.scroll == 0.0
    app._draw()
    assert screen._content_height > screen.view_rect.height
    assert screen._max_scroll() > 0

    synod = next(
        button for key, button in screen.tab_buttons if key == "synod"
    )
    click(app, synod.rect.center)
    assert screen.active_key == "synod"
    assert screen._max_scroll() == 0.0


def test_screen_scrolls_government_cards_to_the_last_row(app, start_game):
    start_game()
    app.go("institutions")
    screen = app.screens["institutions"]
    screen.select_tab("government")

    items, total = screen._layout()
    cards = [item for item in items if item["kind"] == "card"]
    assert len(cards) == 12
    assert total > screen.view_rect.height
    assert not screen.view_rect.contains(cards[-1]["rect"])

    screen.scroll = screen._max_scroll()
    screen.update(0)
    items, _total = screen._layout()
    cards = [item for item in items if item["kind"] == "card"]
    assert screen.view_rect.contains(cards[-1]["rect"])
    app._draw()


def test_screen_mouse_wheel_scrolls_government_tab(
    app, start_game, monkeypatch
):
    start_game()
    app.go("institutions")
    screen = app.screens["institutions"]
    screen.select_tab("government")
    screen.update(0)
    monkeypatch.setattr(
        pygame.mouse, "get_pos", lambda: screen.content_rect().center
    )

    down = pygame.event.Event(pygame.MOUSEWHEEL, {"y": -4})
    screen.handle_event(down)
    assert screen.scroll > 0

    screen.scroll = screen._max_scroll()
    screen.handle_event(down)
    assert screen.scroll == screen._max_scroll()

    up = pygame.event.Event(pygame.MOUSEWHEEL, {"y": 100})
    screen.handle_event(up)
    assert screen.scroll == 0.0


def test_screen_drag_scrollbar_reaches_bottom(app, start_game):
    start_game()
    app.go("institutions")
    screen = app.screens["institutions"]
    screen.select_tab("government")
    track = screen._scroll_track()
    down = pygame.event.Event(
        pygame.MOUSEBUTTONDOWN, {"pos": track.midbottom, "button": 1}
    )
    screen.handle_event(down)
    assert screen.scroll == screen._max_scroll()
    up = pygame.event.Event(
        pygame.MOUSEBUTTONUP, {"pos": track.midbottom, "button": 1}
    )
    screen.handle_event(up)
    assert screen._dragging_scroll is False


def test_screen_renders_without_state(app):
    assert app.state is None
    screen = app.screens["institutions"]
    screen.update(0)
    screen.draw(app.surface)


def test_institution_descriptions_and_summaries_fit_without_truncation(
    app, start_game, monkeypatch
):
    start_game()
    app.go("institutions")
    screen = app.screens["institutions"]
    captured: list[tuple[str, pygame.Rect, ui.FittedText]] = []
    original = ui.draw_fitted_text

    def wrapper(surface, text, fonts, color, rect, **kwargs):
        fitted = original(surface, text, fonts, color, rect, **kwargs)
        captured.append((text, pygame.Rect(rect), fitted))
        return fitted

    monkeypatch.setattr(ui, "draw_fitted_text", wrapper)
    for tab in CATALOG.tabs:
        screen.select_tab(tab.key)
        scroll = 0.0
        while True:
            screen.scroll = scroll
            screen.update(0)
            screen.draw(app.surface)
            if scroll >= screen._max_scroll():
                break
            scroll = min(screen._max_scroll(), scroll + 120)

    rendered_texts = {text for text, _rect, _fitted in captured}
    context = build_context(app.state)
    expected: set[str] = set()
    for tab in CATALOG.tabs:
        expected.add(render(tab.summary, **context))
        for group in tab.groups:
            expected.add(render(group.description, **context))
            for card in group.cards:
                expected.add(str(card.rendered(context)["description"]))
    assert expected <= rendered_texts
    for text, rect, fitted in captured:
        assert not fitted.is_truncated, text[:80]
        assert fitted.height <= rect.height, text[:80]
        assert fitted.width <= rect.width, text[:80]


def test_tab_button_labels_fit_without_ellipsis(app, start_game):
    start_game()
    app.go("institutions")
    screen = app.screens["institutions"]
    screen.update(0)
    for key, button in screen.tab_buttons:
        font = app.fonts.get(button.font_size, bold=button.accent)
        limit = button.available_label_width()
        assert limit > 0, key
        assert ui.ellipsize(button.label, font, limit) == button.label, key
