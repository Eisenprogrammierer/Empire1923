# ruff: noqa: F401
"""Экран Министерства обороны: конструктор подразделений и академии.

Публичный фасад пакета: базовое состояние — в ``base.py``, разметка — в
``layout.py``, события — в ``events.py``, отрисовка — в ``draw.py``.
``MilitaryScreen`` собирает миксины по ООП; тексты и параметры — из
``configs/military.json``.
"""

from __future__ import annotations

from game.screens.command.military.base import (
    _SCREEN,
    ACADEMY_BUTTON_W,
    ACADEMY_GAP,
    ACADEMY_ROW_H,
    ACTION_ROW_H,
    ASSIGN_W,
    ATTACK_W,
    BODY_TOP,
    BUTTON_H,
    COLUMN_TOP,
    COMP_AGE_STEP,
    COMP_AGE_Y,
    COMP_BUTTON_GAP,
    COMP_BUTTON_W,
    COMP_GROUP_GAP,
    COMP_HEADER_Y,
    COMP_ROW_H,
    COMP_SEX_Y,
    CREATE_W,
    DETAILS_H,
    DISBAND_W,
    FORMATION_SELECT_W,
    HINT_H,
    LEFT_PANEL_W,
    MOVE_W,
    PRESET_AGE_W,
    PRESET_SEX_W,
    PRESET_TITLE_W,
    RIGHT_GAP,
    ROW_GAP,
    ROW_H,
    SCROLL_STEP,
    SECTION_H,
    SELECTOR_GAP,
    SELECTOR_H,
    SHARE_FIELD_H,
    SHARE_FIELD_W,
    TAB_GAP,
    TAB_H,
    TARGET_W,
    TOGGLE_W,
    TYPE_BUTTON_GAP,
    TYPE_BUTTON_H,
    MilitaryScreenBase,
)
from game.screens.command.military.draw import MilitaryScreenDraw
from game.screens.command.military.events import MilitaryScreenEvents
from game.screens.command.military.layout import MilitaryScreenLayout
from game.screens.core.base import Screen


class MilitaryScreen(
    MilitaryScreenBase,
    MilitaryScreenLayout,
    MilitaryScreenEvents,
    MilitaryScreenDraw,
    Screen,
):
    """Министерство обороны: округа, конструктор и офицерские академии."""

    title = "Оборона"


__all__ = [
    "ACADEMY_BUTTON_W",
    "ACADEMY_GAP",
    "ACADEMY_ROW_H",
    "ACTION_ROW_H",
    "ASSIGN_W",
    "ATTACK_W",
    "BODY_TOP",
    "BUTTON_H",
    "COLUMN_TOP",
    "COMP_AGE_STEP",
    "COMP_AGE_Y",
    "COMP_BUTTON_GAP",
    "COMP_BUTTON_W",
    "COMP_GROUP_GAP",
    "COMP_HEADER_Y",
    "COMP_ROW_H",
    "COMP_SEX_Y",
    "CREATE_W",
    "DETAILS_H",
    "DISBAND_W",
    "FORMATION_SELECT_W",
    "HINT_H",
    "LEFT_PANEL_W",
    "MOVE_W",
    "PRESET_AGE_W",
    "PRESET_SEX_W",
    "PRESET_TITLE_W",
    "RIGHT_GAP",
    "ROW_GAP",
    "ROW_H",
    "SCROLL_STEP",
    "SECTION_H",
    "SELECTOR_GAP",
    "SELECTOR_H",
    "SHARE_FIELD_H",
    "SHARE_FIELD_W",
    "TAB_GAP",
    "TAB_H",
    "TARGET_W",
    "TOGGLE_W",
    "TYPE_BUTTON_GAP",
    "TYPE_BUTTON_H",
    "MilitaryScreen",
]
