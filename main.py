"""Точка входа: запуск прототипа гранд-стратегии."""

from __future__ import annotations

import pygame

from game.app import App


def main() -> None:
    """Запускает приложение и корректно обрабатывает Ctrl+C."""

    if not getattr(pygame, "IS_CE", False):
        print(
            "Внимание: обнаружен обычный pygame. Проект рассчитан на pygame-ce "
            "(pip install pygame-ce); часть возможностей SCALED/FULLSCREEN "
            "может работать иначе."
        )
    app = App()
    try:
        app.run()
    except KeyboardInterrupt:
        # App.run освобождает ресурсы в finally; здесь только гасим traceback.
        pass


if __name__ == "__main__":
    main()
