"""Общие фикстуры тестов: изолированные данные, headless pygame, помощники."""

from __future__ import annotations

import os

os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
os.environ.setdefault("SDL_AUDIODRIVER", "dummy")

import pygame
import pytest

from game.app import App


@pytest.fixture()
def data_dir(tmp_path, monkeypatch):
    path = tmp_path / "data"
    monkeypatch.setenv("PEPEL_DATA_DIR", str(path))
    return path


@pytest.fixture()
def app(data_dir):
    application = App()
    yield application
    pygame.quit()


@pytest.fixture()
def click():
    def _click(application: App, pos: tuple[int, int]) -> None:
        pygame.event.post(
            pygame.event.Event(
                pygame.MOUSEBUTTONDOWN,
                {"pos": pos, "button": 1},
            )
        )
        application._handle_events()

    return _click


@pytest.fixture()
def press():
    def _press(application: App, key: int, unicode: str = "") -> None:
        pygame.event.post(
            pygame.event.Event(
                pygame.KEYDOWN,
                {"key": key, "unicode": unicode, "mod": 0},
            )
        )
        application._handle_events()

    return _press


@pytest.fixture()
def finish_story(click):
    """Прокликивает все текущие слайды, пока не откроется другой экран."""

    def _finish(application: App, max_clicks: int = 60) -> None:
        story = application.screens["story"]
        for _ in range(max_clicks):
            if application.current != "story":
                return
            click(application, story.next_btn.rect.center)
        raise AssertionError("слайды не закончились за отведённое число кликов")

    return _finish


@pytest.fixture()
def start_game(app, finish_story):
    """Новая партия с пропуском пролога и докладов — сразу карта."""

    def _start() -> None:
        app.new_game()
        finish_story(app)
        assert app.current == "map"

    return _start
