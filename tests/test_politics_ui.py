"""Интерфейс суда: статусы указов, решения Верховного Суда и уведомления."""

from __future__ import annotations

import game.config as C
from game.core.content import render
from game.politics.actions import CATALOG
from game.presentation import ui


def _prepare_state(app):
    state = app.state
    state.metrics.money = 10_000.0
    state.metrics.mana = 1_000.0
    return state


def _court_screen(app):
    app.go("institutions")
    screen = app.screens["institutions"]
    screen.select_tab("supreme_court")
    screen.update(0)
    return screen


def _rulings(app):
    """Партия с указом на проверке, отменённым, подтверждённым и законом."""

    state = _prepare_state(app)
    assert state.enact_political_action("press_censorship", "decree")[0]
    assert state.enact_political_action("labor_charter", "decree")[0]
    state.turn = 5
    assert state.review_political_decrees()
    state.turn = 7
    assert state.review_political_decrees()
    assert state.enact_political_action("martial_law", "decree")[0]
    assert state.enact_political_action("land_reform", "law")[0]
    assert state.enact_political_action("industrial_plan", "decree")[0]
    return state


def test_court_tab_lists_statuses_and_judicial_decisions(app, start_game):
    start_game()
    state = _rulings(app)
    screen = _court_screen(app)
    rows = screen._court_rows()
    assert [row["section"] for row in rows] == [
        "on_review",
        "overturned",
        "active_decree",
        "active_decree",
        "active_law",
    ]
    by_name = {str(row["name"]): row for row in rows}
    actions = CATALOG.actions
    court = CATALOG.court
    industrial = by_name[actions["industrial_plan"].name]
    labor = by_name[actions["labor_charter"].name]
    press = by_name[actions["press_censorship"].name]
    martial = by_name[actions["martial_law"].name]
    land = by_name[actions["land_reform"].name]

    assert industrial["status"] == court.status_labels["on_review"]
    assert industrial["detail"] == render(
        court.decision_texts["scheduled"],
        name=actions["industrial_plan"].name,
        turns=actions["industrial_plan"].review_turns,
    )
    assert industrial["icon"] == actions["industrial_plan"].icon

    assert labor["status"] == court.status_labels["overturned"]
    assert labor["detail"] == render(
        court.decision_texts["overturned"],
        name=actions["labor_charter"].name,
    )
    assert state.political_action_section("labor_charter") == "overturned"

    assert press["status"] == court.status_labels["active_decree"]
    assert press["detail"] == render(
        court.decision_texts["upheld"],
        name=actions["press_censorship"].name,
    )

    assert martial["status"] == court.status_labels["active_decree"]
    assert martial["detail"] == render(
        CATALOG.messages["decree_enacted"],
        name=actions["martial_law"].name,
    )
    assert land["status"] == court.status_labels["active_law"]
    assert land["detail"] == render(
        CATALOG.messages["law_enacted"],
        name=actions["land_reform"].name,
    )
    for row in rows:
        for field in ("name", "status", "detail"):
            assert "{" not in str(row[field])
            assert "}" not in str(row[field])


def test_court_tab_draws_statuses_decisions_and_scrolls(
    app, start_game, monkeypatch
):
    start_game()
    _rulings(app)
    screen = _court_screen(app)
    captured: list[str] = []
    original_text = ui.draw_text
    original_fitted = ui.draw_fitted_text

    def spy_text(surface, text, *args, **kwargs):
        captured.append(str(text))
        return original_text(surface, text, *args, **kwargs)

    def spy_fitted(surface, text, *args, **kwargs):
        captured.append(str(text))
        return original_fitted(surface, text, *args, **kwargs)

    monkeypatch.setattr(ui, "draw_text", spy_text)
    monkeypatch.setattr(ui, "draw_fitted_text", spy_fitted)
    assert screen._max_scroll() > 0
    scroll = 0.0
    while True:
        screen.scroll = scroll
        screen.update(0)
        screen.draw(app.surface)
        if scroll >= screen._max_scroll():
            break
        scroll = min(screen._max_scroll(), scroll + 120)

    joined = "\n".join(captured)
    assert CATALOG.screen["court_hint"] in joined
    for row in screen._court_rows():
        assert str(row["name"]) in joined
        assert str(row["status"]) in joined
        assert str(row["detail"]) in joined


def test_court_decision_notification_follows_latest_ruling(
    app, start_game, monkeypatch
):
    start_game()
    state = _prepare_state(app)
    assert state.enact_political_action("press_censorship", "decree")[0]
    assert state.enact_political_action("labor_charter", "decree")[0]

    state.turn = 5
    upheld_text = render(
        CATALOG.court.decision_texts["upheld"],
        name=CATALOG.actions["press_censorship"].name,
    )
    state.reports = list(state.review_political_decrees())
    assert state.reports == [upheld_text]
    app.go("institutions")
    screen = app.screens["institutions"]
    assert screen.notice == upheld_text
    assert screen.current_notice() == (upheld_text, C.OK)

    state.turn = 7
    overturned_text = render(
        CATALOG.court.decision_texts["overturned"],
        name=CATALOG.actions["labor_charter"].name,
    )
    state.reports = list(state.review_political_decrees())
    assert overturned_text in state.reports
    app.go("institutions")
    assert screen.notice == overturned_text
    assert screen.current_notice() == (overturned_text, C.DANGER)

    captured: list[str] = []
    original_text = ui.draw_text

    def spy_text(surface, text, *args, **kwargs):
        captured.append(str(text))
        return original_text(surface, text, *args, **kwargs)

    monkeypatch.setattr(ui, "draw_text", spy_text)
    screen.draw(app.surface)
    assert overturned_text in captured

    screen.on_new_game()
    assert screen.notice == ""
    assert screen._court_notice_signature is None


def test_court_tab_renders_without_state_and_with_empty_docket(
    app, start_game, monkeypatch
):
    screen = app.screens["institutions"]
    assert screen._court_rows() == []
    screen.update(0)
    screen.draw(app.surface)

    start_game()
    app.go("institutions")
    screen.select_tab("supreme_court")
    screen.update(0)
    assert screen._court_rows() == []
    captured: list[str] = []
    original_text = ui.draw_text

    def spy_text(surface, text, *args, **kwargs):
        captured.append(str(text))
        return original_text(surface, text, *args, **kwargs)

    monkeypatch.setattr(ui, "draw_text", spy_text)
    app._draw()
    assert CATALOG.screen["empty"] in captured
