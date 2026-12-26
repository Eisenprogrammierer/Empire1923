"""Базовый экран и общие помощники."""

from __future__ import annotations

import pygame

import game.config as C


class Screen:
    """Базовый экран: жизненный цикл, уведомления и общие кнопки."""

    show_chrome = True
    captures_text = False
    title = ""

    def __init__(self, app) -> None:
        self.app = app
        self.notice = ""
        self.notice_color: tuple[int, int, int] = C.OK
        self.notice_until = 0

    @property
    def state(self):
        """Текущее состояние партии или ``None`` до её старта."""

        return self.app.state

    def content_rect(self) -> pygame.Rect:
        """Рабочая область окна, общая для всех экранов."""

        return self.app.content_rect()

    # ------------------------------------------------------------- жизненный

    def on_enter(self) -> None:
        """Вызывается при каждом переходе на экран."""

    def on_new_game(self) -> None:
        """Вызывается при старте новой партии."""

    def handle_event(self, event: pygame.event.Event) -> None:
        """Обрабатывает ввод; переопределяется конкретным экраном."""

    def update(self, dt: float) -> None:
        """Обновляет состояние экрана за ``dt`` секунд."""

    def draw(self, surface: pygame.Surface) -> None:
        """Рисует экран на общей поверхности приложения."""

    # ---------------------------------------------------------------- уведомл.

    def notify(self, message: str, *, error: bool = False) -> None:
        """Показывает временное сообщение на экране."""

        self.notice = message
        self.notice_color = C.DANGER if error else C.OK
        self.notice_until = pygame.time.get_ticks() + 6000

    def current_notice(self) -> tuple[str, tuple[int, int, int]] | None:
        """Активное сообщение и его цвет или ``None`` после таймаута."""

        if self.notice and pygame.time.get_ticks() < self.notice_until:
            return self.notice, self.notice_color
        return None

    # ---------------------------------------------------------------- кнопки

    def handle_buttons(self, event: pygame.event.Event, buttons) -> bool:
        """Передаёт событие кнопкам; ``True`` — если одна из них сработала."""

        for button in buttons:
            if button.handle_event(event):
                return True
        return False

    def draw_buttons(self, surface: pygame.Surface, buttons) -> None:
        """Рисует переданные кнопки общим шрифтом приложения."""

        for button in buttons:
            button.draw(surface, self.app.fonts)
