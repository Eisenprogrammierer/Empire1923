# ruff: noqa: F401
"""Экран карты: фронты и провинции Империи, выбор, хроника, конец хода.

Публичный фасад пакета: база и разметка — в ``base.py``, отрисовка карты и
военного оверлея — в ``map_view.py``, боковая панель и хроника — в
``side.py``. ``MapScreen`` собирает миксины по ООП.
"""

from __future__ import annotations

from game.screens.core.base import Screen
from game.screens.core.map_screen.base import (
    PROVINCE_ICONS,
    PROVINCE_NEW_ICONS,
    TERRAIN_ILLUSTRATIONS,
    MapScreenBase,
    _mix,
    _owner_border,
    _shade,
)
from game.screens.core.map_screen.map_view import MapScreenMapMixin
from game.screens.core.map_screen.side import MapScreenSideMixin


class MapScreen(
    MapScreenBase,
    MapScreenMapMixin,
    MapScreenSideMixin,
    Screen,
):
    """Карта провинций, выбор, хроника и завершение хода."""

    title = "Провинции"


__all__ = ["MapScreen"]
