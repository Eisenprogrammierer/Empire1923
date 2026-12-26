"""Экран «Законы»: разделы законопроектов и действующих законов.

Публичный фасад пакета: разметка и данные — в ``base.py``, события — в
``events.py``, отрисовка — в ``draw.py``. ``LawsScreen`` собирает миксины
по ООП; весь текст берётся из ``configs/laws.json``.
"""

from __future__ import annotations

from game.screens.core.base import Screen
from game.screens.politics.laws.base import (
    _SCREEN,
    MODE_ACTIVE,
    MODE_BILLS,
    LawsScreenBase,
)
from game.screens.politics.laws.draw import LawsScreenDraw
from game.screens.politics.laws.events import LawsScreenEvents


class LawsScreen(
    LawsScreenBase,
    LawsScreenEvents,
    LawsScreenDraw,
    Screen,
):
    """Имперские законы: три раздела и два списка — проекты и действующие."""

    title = _SCREEN["header"]


__all__ = ["MODE_ACTIVE", "MODE_BILLS", "LawsScreen"]
