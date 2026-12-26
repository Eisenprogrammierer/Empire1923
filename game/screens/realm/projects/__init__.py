# ruff: noqa: F401
"""Экран «Проекты»: стройки в провинциях и наём боевых единиц.

Публичный фасад пакета: база и разметка — в ``base.py``, события — в
``events.py``, отрисовка — в ``draw.py``. ``ProjectsScreen`` собирает
миксины по ООП.
"""

from __future__ import annotations

from game.screens.core.base import Screen
from game.screens.realm.projects.base import (
    _SCREEN,
    ACTION_BOTTOM_PAD,
    ACTION_BUTTON_H,
    ACTION_BUTTON_W,
    BODY_TOP,
    BUILDING_CARD_H,
    CARD_GAP,
    GROUP_GAP,
    PROVINCE_SELECTOR_W,
    SCROLL_STEP,
    SELECTOR_GAP,
    SELECTOR_H,
    SUMMARY_H,
    SUMMARY_NO_SELECTOR_TOP,
    SUMMARY_TOP,
    TAB_GAP,
    TAB_H,
    TARGET_SELECTOR_W,
    UNIT_CARD_H,
    UNIT_COLUMNS,
    VIEW_NO_SELECTOR_TOP,
    VIEW_TOP,
    ProjectsScreenBase,
)
from game.screens.realm.projects.draw import ProjectsScreenDraw
from game.screens.realm.projects.events import ProjectsScreenEvents


class ProjectsScreen(
    ProjectsScreenBase,
    ProjectsScreenEvents,
    ProjectsScreenDraw,
    Screen,
):
    """Имперские проекты: окна «Строения», «Действия» и «Наём»."""

    title = _SCREEN["title"]


__all__ = ["ProjectsScreen"]
