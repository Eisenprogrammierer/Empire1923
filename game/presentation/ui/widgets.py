"""Виджеты интерфейса: кнопка, поле ввода и заголовок секции.

Выделено из ``game.presentation.ui``: интерактивные элементы с разметкой,
фокусом и отрисовкой через общие примитивы и ассеты.
"""

from __future__ import annotations

from typing import TYPE_CHECKING

import pygame

import game.config as C
from game.presentation import assets
from game.presentation.ui.drawing import draw_panel
from game.presentation.ui.text import draw_text, fit_text_line

if TYPE_CHECKING:
    from game.presentation.ui.drawing import Fonts


class Button:
    """Кнопка с колбэком. Клик срабатывает по нажатию ЛКМ."""

    def __init__(
        self,
        rect: pygame.Rect | tuple[int, int, int, int],
        label: str,
        on_click=None,
        *,
        accent: bool = False,
        enabled: bool = True,
        font_size: int = 17,
        icon: str | None = None,
    ) -> None:
        """Создаёт кнопку с подписью, колбэком и необязательным значком."""

        self.rect = pygame.Rect(rect)
        self.label = label
        self.on_click = on_click
        self.accent = accent
        self.enabled = enabled
        self.font_size = font_size
        self.icon = icon
        self.hovered = False

    def handle_event(self, event: pygame.event.Event) -> bool:
        """Вызывает колбэк по ЛКМ; ``True`` — если кнопка сработала."""

        if not self.enabled:
            return False
        if (
            event.type == pygame.MOUSEBUTTONDOWN
            and event.button == 1
            and self.rect.collidepoint(event.pos)
        ):
            if self.on_click:
                self.on_click()
            return True
        return False

    ICON_GAP = 4
    MIN_FONT_SIZE = 8

    def has_icon(self) -> bool:
        """Есть ли у кнопки реально загружаемый значок."""

        return bool(self.icon and assets.icon(self.icon) is not None)

    def icon_size(self) -> int:
        """Размер значка кнопки по высоте."""

        return max(14, min(20, self.rect.height - 10))

    def available_label_width(self) -> int:
        """Ширина, доступная подписи внутри безопасных полей рамки."""

        left, right, _top, _bottom = assets.button_margins(self.rect.width)
        available = self.rect.width - left - right
        if self.has_icon():
            available -= self.icon_size() + self.ICON_GAP
        return available

    @classmethod
    def required_width(
        cls,
        label: str,
        fonts: Fonts,
        *,
        font_size: int,
        accent: bool = False,
        icon: str | None = None,
        height: int = 32,
    ) -> int:
        """Минимальная ширина кнопки, чтобы подпись и значок не залезали
        на орнамент рамки."""

        font = fonts.get(font_size, bold=accent)
        width = font.size(label)[0]
        extra = 0
        if icon and assets.icon(icon) is not None:
            icon_size = max(14, min(20, height - 10))
            extra = icon_size + cls.ICON_GAP
        compact_margins = assets.BUTTON_MARGINS_COMPACT
        wide_margins = assets.BUTTON_MARGINS_WIDE
        compact_width = width + compact_margins[0] + compact_margins[1] + extra
        if compact_width >= assets.BUTTON_COMPACT_WIDTH:
            return width + wide_margins[0] + wide_margins[1] + extra
        return compact_width

    def draw(
        self,
        surface: pygame.Surface,
        fonts: Fonts,
        mouse_pos: tuple[int, int] | None = None,
    ) -> None:
        """Рисует кнопку с учётом наведения и доступности.

        Подпись и значок размещаются внутри безопасных полей рамки. Если
        подпись не помещается при штатном кегле, она плавно уменьшается;
        многоточие остаётся крайней мерой.
        """

        pos = mouse_pos if mouse_pos is not None else pygame.mouse.get_pos()
        self.hovered = self.enabled and self.rect.collidepoint(pos)
        if assets.draw_button(
            surface,
            self.rect,
            accent=self.accent,
            hovered=self.hovered,
            enabled=self.enabled,
        ):
            if not self.enabled:
                text_color = C.TEXT_FAINT
            elif self.accent:
                text_color = (255, 240, 198) if self.hovered else (246, 222, 160)
            elif self.hovered:
                text_color = C.GOLD
            else:
                text_color = C.TEXT
        else:
            if not self.enabled:
                fill, border, text_color = (31, 35, 45), C.BORDER, C.TEXT_FAINT
            elif self.accent:
                fill = (232, 198, 118) if self.hovered else C.GOLD
                border = (247, 220, 150) if self.hovered else C.GOLD_DARK
                text_color = (28, 24, 16)
            elif self.hovered:
                fill, border, text_color = C.PANEL_HOVER, C.GOLD_DARK, C.TEXT
            else:
                fill, border, text_color = C.PANEL_ALT, C.BORDER, C.TEXT
            draw_panel(surface, self.rect, fill, border, radius=7)

        left, right, _top, _bottom = assets.button_margins(self.rect.width)
        icon_rect: pygame.Rect | None = None
        if self.has_icon():
            size = self.icon_size()
            icon_box = pygame.Rect(
                self.rect.left + left,
                self.rect.centery - size // 2,
                size,
                size,
            )
            icon_rect = assets.draw_icon(
                surface, self.icon, icon_box, color=text_color
            )
        label_left = (
            icon_rect.right + self.ICON_GAP
            if icon_rect is not None
            else self.rect.left + left
        )
        label_right = self.rect.right - right
        label_width = max(1, label_right - label_left)
        font, label = fit_text_line(
            self.label,
            fonts,
            label_width,
            preferred_size=self.font_size,
            min_size=min(self.MIN_FONT_SIZE, self.font_size),
            bold=self.accent,
        )
        label_box = pygame.Rect(
            label_left,
            self.rect.top,
            label_width,
            self.rect.height,
        )
        render = font.render(label, True, text_color)
        surface.blit(render, render.get_rect(center=label_box.center))


class InputField:
    """Небольшое поле ввода для числового шага.

    Экран сам управляет фокусом: клик по полю делает его активным, а
    ``handle_key`` разбирает нажатия клавиш, пока поле в фокусе. Поле умеет
    принимать только цифры (для шагов) и показывает подсказку-плейсхолдер.
    """

    def __init__(
        self,
        rect: pygame.Rect | tuple[int, int, int, int],
        text: str = "",
        *,
        placeholder: str = "",
        max_length: int = 3,
        digits_only: bool = True,
        font_size: int = 13,
        on_change=None,
        on_submit=None,
    ) -> None:
        """Создаёт поле с начальным текстом и ограничениями ввода."""

        self.rect = pygame.Rect(rect)
        self.text = str(text)
        self.placeholder = str(placeholder)
        self.max_length = max(1, int(max_length))
        self.digits_only = bool(digits_only)
        self.font_size = int(font_size)
        self.on_change = on_change
        self.on_submit = on_submit
        self.enabled = True
        self.focused = False

    def contains(self, pos: tuple[int, int]) -> bool:
        """Попадает ли точка внутрь поля."""

        return self.enabled and self.rect.collidepoint(pos)

    def set_text(self, text: str) -> None:
        """Меняет текст без вызова обработчика изменения."""

        self.text = str(text)

    def handle_key(self, event: pygame.event.Event) -> bool:
        """Обрабатывает нажатие клавиши в активном поле."""

        if not self.focused or event.type != pygame.KEYDOWN:
            return False
        if event.key == pygame.K_RETURN:
            if self.on_submit is not None:
                self.on_submit()
            return True
        if event.key == pygame.K_BACKSPACE:
            new_text = self.text[:-1]
        elif event.key == pygame.K_DELETE:
            new_text = ""
        else:
            symbol = event.unicode or ""
            if (
                not symbol
                or not symbol.isprintable()
                or symbol in "\t\r\n"
                or (self.digits_only and not symbol.isdigit())
            ):
                return True
            new_text = self.text + symbol
        new_text = new_text[: self.max_length]
        if new_text != self.text:
            self.text = new_text
            if self.on_change is not None:
                self.on_change()
        return True

    def draw(
        self,
        surface: pygame.Surface,
        fonts: Fonts,
        *,
        color: tuple[int, int, int] = C.TEXT,
    ) -> pygame.Rect:
        """Рисует рамку поля, текст или подсказку и курсор при фокусе."""

        border = C.GOLD if self.focused else C.GOLD_DARK
        draw_panel(surface, self.rect, (22, 26, 35), border, radius=7)
        font = fonts.get(self.font_size)
        shown = self.text
        if shown:
            while shown and font.size(shown)[0] > self.rect.width - 14:
                shown = shown[1:]
            rendered = font.render(shown, True, color)
            surface.blit(
                rendered,
                (
                    self.rect.left + 8,
                    self.rect.centery - rendered.get_height() // 2,
                ),
            )
            caret_x = self.rect.left + 8 + rendered.get_width() + 2
        else:
            if self.placeholder:
                draw_text(
                    surface,
                    self.placeholder,
                    font,
                    C.TEXT_FAINT,
                    (self.rect.left + 8, self.rect.centery),
                    anchor="midleft",
                )
            caret_x = self.rect.left + 9
        if self.focused and (pygame.time.get_ticks() // 500) % 2 == 0:
            pygame.draw.line(
                surface,
                C.GOLD,
                (min(caret_x, self.rect.right - 5), self.rect.top + 7),
                (min(caret_x, self.rect.right - 5), self.rect.bottom - 7),
                2,
            )
        return self.rect


class SectionTitle:
    """Заголовок секции с тонкой линией."""

    @staticmethod
    def draw(
        surface: pygame.Surface,
        fonts: Fonts,
        pos: tuple[int, int],
        text: str,
        width: int,
        color: tuple[int, int, int] = C.GOLD,
        font_size: int = 15,
        icon: str | None = None,
    ) -> int:
        """Рисует заголовок с необязательным значком, линией и возвращает высоту."""

        font = fonts.get(font_size, bold=True)
        render = font.render(text.upper(), True, color)
        x = pos[0]
        icon_rect: pygame.Rect | None = None
        if icon:
            icon_size = max(14, min(20, render.get_height() + 2))
            icon_box = pygame.Rect(
                pos[0],
                pos[1] + (render.get_height() - icon_size) // 2 - 1,
                icon_size,
                icon_size,
            )
            icon_rect = assets.draw_icon(surface, icon, icon_box, color=color)
        if icon_rect is not None:
            x = icon_rect.right + 8
        surface.blit(render, (x, pos[1]))
        line_y = pos[1] + render.get_height() // 2
        line_start = x + render.get_width() + 10
        if line_start < pos[0] + width:
            pygame.draw.line(
                surface,
                C.BORDER,
                (line_start, line_y),
                (pos[0] + width, line_y),
                1,
            )
        return render.get_height()
