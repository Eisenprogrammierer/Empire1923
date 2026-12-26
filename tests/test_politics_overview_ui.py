"""Экран политики 5.4: фракции, переворот, доклады, уведомления и вкладки."""

from __future__ import annotations

import copy

import pygame
import pytest

import game.config as C
from game.campaign.state import GameState
from game.campaign.story import report_slides
from game.core.content import render
from game.politics import actions as politics_cfg
from game.politics.actions import CATALOG, DEFAULT_POLITICS_DATA
from game.presentation import assets, ui
from game.screens.politics.support.screen import PoliticsScreen

_SCREEN = CATALOG.screen
_FACTIONS = CATALOG.factions


def _open_politics(app):
    app.go("politics")
    screen = app.screens["politics"]
    screen.update(0)
    return screen


def _tab_button(screen, key):
    return next(button for name, button in screen.tab_buttons if name == key)


def _click_button(screen, button):
    screen.handle_event(
        pygame.event.Event(
            pygame.MOUSEBUTTONDOWN,
            {"pos": button.rect.center, "button": 1},
        )
    )


def _capture_draw(monkeypatch, screen, app):
    texts: list[str] = []
    bars: list[tuple[pygame.Rect, float]] = []
    icons: list[str] = []
    original_text = ui.draw_text
    original_bar = ui.draw_bar
    original_icon = assets.draw_icon
    original_section = ui.SectionTitle.draw

    def spy_text(surface, text, *args, **kwargs):
        texts.append(str(text))
        return original_text(surface, text, *args, **kwargs)

    def spy_bar(surface, rect, ratio, fill_color, *args, **kwargs):
        bars.append((pygame.Rect(rect), float(ratio)))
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


def test_faction_entries_update_from_support_and_level_thresholds(app, start_game):
    start_game()
    state = app.state
    screen = _open_politics(app)
    entries = screen._faction_entries()
    assert [entry["key"] for entry in entries] == list(_FACTIONS.order)
    for entry in entries:
        key = str(entry["key"])
        faction = _FACTIONS.factions[key]
        debuff = state.faction_debuff_for(key)
        level = state.faction_level(key)
        assert entry["label"] == faction.label
        assert entry["icon"] == CATALOG.support.people[faction.support_key].icon
        assert entry["value"] == state.faction_discontent_value(key)
        assert entry["value_text"] == render(
            _SCREEN["faction_discontent_format"],
            value=str(round(entry["value"])),
            max=str(round(_FACTIONS.discontent_max)),
        )
        assert entry["level"] == level
        assert entry["level_label"] == CATALOG.faction_level_labels[level]
        assert entry["debuff"] == (debuff.label if debuff else "")
        assert entry["debuff_description"] == (
            debuff.description if debuff else ""
        )
        assert entry["debuff_text"] == (
            debuff.label if debuff else _SCREEN["faction_no_debuff"]
        )
        assert 0.0 <= float(entry["ratio"]) <= 1.0

    for key in state.support_people:
        state.support_people[key] = 70.0
    state.ensure_faction_state()
    calm = {str(entry["key"]): entry for entry in screen._faction_entries()}
    assert all(entry["level"] == "calm" for entry in calm.values())
    assert all(entry["debuff"] == "" for entry in calm.values())
    assert all(
        entry["debuff_text"] == _SCREEN["faction_no_debuff"]
        for entry in calm.values()
    )
    assert calm["workers"]["value_text"] == "Недовольство: 30 / 100"

    state.support_people["officials"] = 25.0
    state.ensure_faction_state()
    extreme = {str(entry["key"]): entry for entry in screen._faction_entries()}
    assert extreme["officials"]["level"] == "extreme"
    assert extreme["officials"]["level_label"] == "Крайнее недовольство"
    assert extreme["officials"]["value"] == 75.0
    assert extreme["officials"]["debuff"] == "Развал аппарата"
    assert extreme["officials"]["ratio"] == 0.75


def test_factions_tab_draws_cards_debuffs_and_icons(app, start_game, monkeypatch):
    start_game()
    screen = _open_politics(app)
    factions_button = _tab_button(screen, "factions")
    _click_button(screen, factions_button)
    assert screen.active_key == "factions"
    assert factions_button.accent is True

    body, cards = screen._faction_layout()
    assert len(cards) == len(_FACTIONS.order)
    assert all(body.contains(rect) for _entry, rect in cards)
    for index, (_entry, rect) in enumerate(cards):
        row, column = divmod(index, 2)
        assert rect.width > 0 and rect.height > 0
        assert column in (0, 1)
        assert row in (0, 1, 2)
    assert cards[0][1].left != cards[1][1].left
    assert cards[0][1].top == cards[1][1].top
    assert cards[2][1].top > cards[0][1].top
    assert cards[2][1].top == cards[3][1].top

    texts, bars, icons = _capture_draw(monkeypatch, screen, app)
    assert _SCREEN["factions_title"] in texts
    assert any(_SCREEN["factions_hint"] in text for text in texts)
    expected_icons: set[str] = set()
    for entry in screen._faction_entries():
        assert str(entry["label"]) in texts
        assert str(entry["value_text"]) in texts
        assert str(entry["level_label"]) in texts
        assert str(entry["debuff_text"]) in texts
        expected_icons.add(str(entry["icon"]))
    assert expected_icons <= set(icons)
    assert len(bars) == len(_FACTIONS.order)
    assert all(0.0 <= ratio <= 1.0 for _rect, ratio in bars)
    assert not any("{" in text or "}" in text for text in texts)


def test_factions_tab_empty_list_and_no_state_are_safe(app, start_game, monkeypatch):
    screen = app.screens["politics"]
    assert app.state is None
    screen.update(0)
    for _key, button in screen.tab_buttons:
        assert button.enabled is False
    screen.select_tab("factions")
    assert screen.active_key == "support"
    _click_button(screen, _tab_button(screen, "coup"))
    assert screen.active_key == "support"
    texts, _bars, _icons = _capture_draw(monkeypatch, screen, app)
    assert _SCREEN["no_game"] in texts

    start_game()
    screen = _open_politics(app)
    monkeypatch.setattr(screen, "_faction_entries", list)
    screen.select_tab("factions")
    texts, _bars, _icons = _capture_draw(monkeypatch, screen, app)
    assert _SCREEN["factions_title"] in texts
    assert _SCREEN["empty"] in texts

    screen.select_tab("support")
    monkeypatch.setattr(screen, "_support_entries", list)
    texts, _bars, _icons = _capture_draw(monkeypatch, screen, app)
    assert _SCREEN["empty"] in texts

    app.state = None
    screen.update(0)
    assert all(not button.enabled for _key, button in screen.tab_buttons)


def test_coup_tab_shows_risk_funding_and_last_attempt(app, start_game, monkeypatch):
    start_game()
    state = app.state
    screen = _open_politics(app)
    info = screen._coup_info()
    assert info["has_risk"] is False
    assert info["has_attempt"] is False
    assert info["funding_text"] == "Финансирование МВД: 1 / 3"

    screen.select_tab("coup")
    texts, _bars, _icons = _capture_draw(monkeypatch, screen, app)
    assert _SCREEN["coup_title"] in texts
    assert any(_SCREEN["coup_hint"] in text for text in texts)
    assert _SCREEN["coup_risk_none"] in texts
    assert _SCREEN["coup_last_none"] in texts

    state.turn = 4
    state.support_people["officials"] = 25.0
    state.ensure_faction_state()
    info = screen._coup_info()
    chance = state.coup_probability_for("officials")
    assert info["has_risk"] is True
    assert info["risk_faction"] == "Чиновничество"
    assert info["risk_chance_text"] == render(
        _SCREEN["coup_chance_format"],
        percent=f"{chance * 100:.2f}".rstrip("0").rstrip("."),
    )
    assert info["risk_discontent_text"] == "Недовольство: 75 / 100"
    texts, _bars, _icons = _capture_draw(monkeypatch, screen, app)
    assert "Чиновничество" in texts
    assert info["risk_chance_text"] in texts
    assert info["risk_discontent_text"] in texts
    assert info["funding_text"] in texts

    state.institution_funding["internal_affairs"] = 2
    info = screen._coup_info()
    assert info["funding_text"] == "Финансирование МВД: 2 / 3"
    assert state.coup_probability_for("officials") < chance

    events = state.resolve_coup_if_due()
    assert events
    attempt = state.last_coup_attempt
    assert attempt is not None and attempt.success is True
    info = screen._coup_info()
    outcome = CATALOG.coup.success
    assert info["has_attempt"] is True
    assert info["attempt_success"] is True
    assert info["attempt_outcome"] == render(
        CATALOG.messages[outcome.message_key],
        faction="Чиновничество",
    )
    assert f"Ход {attempt.turn}" in str(info["attempt_meta"])
    assert f"шанс {attempt.chance * 100:.2f}".rstrip("0").rstrip(".") in str(
        info["attempt_meta"]
    )
    texts, _bars, _icons = _capture_draw(monkeypatch, screen, app)
    assert info["attempt_outcome"] in texts
    assert info["attempt_meta"] in texts


def test_coup_notification_and_reports_after_successful_end_turn(
    app, start_game, monkeypatch
):
    start_game()
    state = app.state
    state.support_people["officials"] = 25.0
    state.turn = 4
    state.ensure_faction_state()
    state.end_turn()
    attempt = state.last_coup_attempt
    assert attempt is not None and attempt.success is True
    outcome_text = render(
        CATALOG.messages[CATALOG.coup.success.message_key],
        faction="Чиновничество",
    )
    assert state.faction_discontent_report_line() in state.reports
    assert state.faction_coup_risk_report_line() in state.reports
    assert state.coup_attempt_report_line() in state.reports
    assert outcome_text in state.coup_attempt_report_line()
    assert "Угроза переворота: Чиновничество" in state.faction_coup_risk_report_line()
    assert "(1 МВД)" in state.faction_coup_risk_report_line()
    assert "ход 5" in state.coup_attempt_report_line()
    chronicle = report_slides(state)[0]
    for line in state.reports:
        assert line in chronicle.text

    app.go("politics")
    screen = app.screens["politics"]
    assert isinstance(screen, PoliticsScreen)
    assert screen.current_notice() == (outcome_text, C.DANGER)
    texts, _bars, _icons = _capture_draw(monkeypatch, screen, app)
    assert outcome_text in texts

    screen.notice = ""
    screen.on_enter()
    assert screen.notice == ""
    screen.on_new_game()
    assert screen.active_key == "support"
    assert screen.notice == ""
    assert screen._notice_signature is None


def test_failed_coup_reports_and_notification_use_ok_color(
    app, start_game, monkeypatch
):
    start_game()
    state = app.state
    state.support_people["workers"] = 0.0
    state.turn = 1
    state.ensure_faction_state()
    state.end_turn()
    attempt = state.last_coup_attempt
    assert attempt is not None
    assert attempt.faction == "workers"
    assert attempt.success is False
    outcome_text = render(
        CATALOG.messages[CATALOG.coup.failure.message_key],
        faction="Рабочие",
    )
    assert outcome_text in state.coup_attempt_report_line()
    assert state.coup_attempt_report_line() in state.reports

    app.go("politics")
    screen = app.screens["politics"]
    assert screen.current_notice() == (outcome_text, C.OK)
    screen.select_tab("coup")
    texts, _bars, _icons = _capture_draw(monkeypatch, screen, app)
    assert outcome_text in texts
    info = screen._coup_info()
    assert info["has_attempt"] is True
    assert info["attempt_success"] is False
    assert info["attempt_outcome"] == outcome_text


def test_faction_reports_defaults_extreme_and_save_roundtrip():
    state = GameState()
    assert state.faction_discontent_report_line() == (
        "Недовольство фракций: Рабочие — 45 / 100; Крестьяне — 40 / 100; "
        "Интеллигенция — 48 / 100; Военные — 36 / 100; "
        "Духовенство — 42 / 100; Чиновничество — 50 / 100."
    )
    assert state.faction_coup_risk_report_line() == (
        _FACTIONS.texts.coup_risk_report_none
    )
    assert state.coup_attempt_report_line() == (
        _FACTIONS.texts.coup_attempt_report_none
    )
    expected_lines = state.faction_state_report_lines()
    assert expected_lines == [
        state.faction_discontent_report_line(),
        state.faction_coup_risk_report_line(),
        state.coup_attempt_report_line(),
    ]
    debuff_line = state.faction_debuff_report_line()
    assert state.reports[-4:-1] == expected_lines
    assert state.reports[-1] == debuff_line

    state.turn = 5
    state.support_people["officials"] = 25.0
    state.institution_funding["internal_affairs"] = 1
    state.ensure_faction_state()
    chance = state.coup_probability_for("officials")
    assert state.faction_coup_risk_report_line() == render(
        _FACTIONS.texts.coup_risk_report_line,
        faction="Чиновничество",
        percent=f"{chance * 100:.2f}".rstrip("0").rstrip("."),
        level=1,
    )
    assert state.resolve_coup_if_due()
    attempt = state.last_coup_attempt
    assert attempt is not None
    outcome_text = render(
        CATALOG.messages[
            (
                CATALOG.coup.success
                if attempt.success
                else CATALOG.coup.failure
            ).message_key
        ],
        faction="Чиновничество",
    )
    attempt_line = state.coup_attempt_report_line()
    assert outcome_text in attempt_line
    assert f"(ход {attempt.turn})" in attempt_line
    restored = GameState.from_dict(state.to_dict())
    assert restored.faction_state_report_lines() == state.faction_state_report_lines()
    assert restored.coup_attempt_report_line() == attempt_line


def test_tab_buttons_switch_accessibility_and_labels_fit(app, start_game):
    start_game()
    screen = _open_politics(app)
    assert [key for key, _button in screen.tab_buttons] == [
        "support",
        "factions",
        "coup",
    ]
    assert [button.label for _key, button in screen.tab_buttons] == [
        _SCREEN["support_title"],
        _SCREEN["factions_title"],
        _SCREEN["coup_title"],
    ]
    for key, button in screen.tab_buttons:
        assert button.enabled is True
        assert button.accent is (key == "support")
        for accent in (False, True):
            button.accent = accent
            font = app.fonts.get(button.font_size, bold=accent)
            limit = button.available_label_width()
            assert limit > 0
            assert ui.ellipsize(button.label, font, limit) == button.label
        button.accent = key == "support"

    _click_button(screen, _tab_button(screen, "factions"))
    assert screen.active_key == "factions"
    assert _tab_button(screen, "factions").accent is True
    _click_button(screen, _tab_button(screen, "coup"))
    assert screen.active_key == "coup"
    _click_button(screen, _tab_button(screen, "support"))
    assert screen.active_key == "support"
    screen.select_tab("unknown")
    assert screen.active_key == "support"
    screen.on_new_game()
    assert screen.active_key == "support"


def test_all_politics_tabs_render_without_state_assets_and_placeholders(
    app, start_game, monkeypatch, tmp_path
):
    start_game()
    state = app.state
    state.support_people["workers"] = 0.0
    state.turn = 1
    state.ensure_faction_state()
    state.resolve_coup_if_due()
    screen = _open_politics(app)
    for key in ("support", "factions", "coup"):
        screen.select_tab(key)
        texts, _bars, _icons = _capture_draw(monkeypatch, screen, app)
        assert not any("{" in text or "}" in text for text in texts)
    monkeypatch.setattr(assets, "ASSETS_DIR", tmp_path / "missing_assets")
    assets.clear_cache()
    try:
        for key in ("support", "factions", "coup"):
            screen.select_tab(key)
            screen.draw(app.surface)
    finally:
        assets.clear_cache()


def test_new_screen_and_report_texts_are_parsed_and_validated():
    raw = DEFAULT_POLITICS_DATA["screen"]
    assert CATALOG.faction_level_labels == raw["faction_level_labels"]
    for key in (
        "faction_no_debuff",
        "coup_risk_none",
        "coup_funding_format",
        "coup_last_title",
        "coup_last_none",
        "coup_attempt_format",
    ):
        assert CATALOG.screen[key] == raw[key]
    assert _FACTIONS.texts.coup_attempt_report_line == (
        DEFAULT_POLITICS_DATA["factions"]["texts"]["coup_attempt_report_line"]
    )
    assert _FACTIONS.texts.coup_attempt_report_none == (
        DEFAULT_POLITICS_DATA["factions"]["texts"]["coup_attempt_report_none"]
    )

    data = copy.deepcopy(DEFAULT_POLITICS_DATA)
    data["screen"]["faction_level_labels"].pop("extreme")
    with pytest.raises(ValueError, match="extreme"):
        politics_cfg._parse_catalog(data)

    data = copy.deepcopy(DEFAULT_POLITICS_DATA)
    data["screen"]["faction_level_labels"]["ghost"] = "Призрак"
    with pytest.raises(ValueError, match="ghost"):
        politics_cfg._parse_catalog(data)

    data = copy.deepcopy(DEFAULT_POLITICS_DATA)
    data["screen"]["coup_attempt_format"] = ""
    with pytest.raises(ValueError, match="coup_attempt_format"):
        politics_cfg._parse_catalog(data)
