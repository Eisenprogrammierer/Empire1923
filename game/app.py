"""Точка входа приложения (совместимый фасад)."""

from __future__ import annotations

from game.presentation import app as _impl

App = _impl.App

__all__ = ["App"]


def __getattr__(name: str):
    """Проксирует остальные атрибуты каноническому модулю."""

    return getattr(_impl, name)


def __dir__() -> list[str]:
    return sorted(set(globals()) | set(dir(_impl)))
