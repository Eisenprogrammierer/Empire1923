"""Текстовые примитивы: перенос, обрезка, подбор кегля и отрисовка строк.

Выделено из ``game.presentation.ui`` в отдельный модуль без зависимости от
ассетов: экраны и кнопки используют адаптивный текст и точное вписывание.
"""

from __future__ import annotations

from typing import TYPE_CHECKING

import pygame

if TYPE_CHECKING:
    from game.presentation.ui.drawing import Fonts


def draw_text(
    surface: pygame.Surface,
    text: str,
    font: pygame.font.Font,
    color: tuple[int, int, int],
    pos: tuple[int, int],
    anchor: str = "topleft",
) -> pygame.Rect:
    """Рисует текст с выравниванием и возвращает его прямоугольник."""

    render = font.render(text, True, color)
    rect = render.get_rect(**{anchor: pos})
    surface.blit(render, rect)
    return rect


def ellipsize(text: str, font: pygame.font.Font, max_width: int) -> str:
    """Обрезает текст многоточием до ширины ``max_width``."""

    if max_width <= 0 or font.size(text)[0] <= max_width:
        return text
    suffix = "…"
    trimmed = text
    while trimmed and font.size(trimmed + suffix)[0] > max_width:
        trimmed = trimmed[:-1]
    return trimmed + suffix


def wrap_text(text: str, font: pygame.font.Font, max_width: int) -> list[str]:
    """Переносит текст по словам с учётом явных переводов строк."""

    max_width = max(20, max_width)
    lines: list[str] = []
    for paragraph in str(text).split("\n"):
        if not paragraph.strip():
            lines.append("")
            continue
        current = ""
        for word in paragraph.split(" "):
            trial = word if not current else f"{current} {word}"
            if font.size(trial)[0] <= max_width:
                current = trial
                continue
            if current:
                lines.append(current)
                current = ""
            if font.size(word)[0] <= max_width:
                current = word
                continue
            chunk = ""
            for char in word:
                if font.size(chunk + char)[0] <= max_width:
                    chunk += char
                else:
                    if chunk:
                        lines.append(chunk)
                    chunk = char
            current = chunk
        lines.append(current)
    return lines or [""]


class FittedText:
    """Текст, подобранный под прямоугольник: шрифт, строки и межстрочный шаг."""

    def __init__(
        self,
        font: pygame.font.Font,
        font_size: int,
        lines: list[str] | tuple[str, ...],
        line_gap: int,
    ) -> None:
        self.font = font
        self.font_size = font_size
        self.lines = tuple(lines)
        self.line_gap = max(0, line_gap)

    @property
    def line_height(self) -> int:
        """Высота строки вместе с межстрочным интервалом."""

        return self.font.get_linesize() + self.line_gap

    @property
    def width(self) -> int:
        """Ширина самой длинной строки."""

        return max((self.font.size(line)[0] for line in self.lines), default=0)

    @property
    def height(self) -> int:
        """Полная высота блока текста."""

        return self.line_height * len(self.lines) - self.line_gap

    @property
    def is_truncated(self) -> bool:
        """Пришлось ли обрезать последнюю строку многоточием."""

        return bool(self.lines) and self.lines[-1].endswith("…")

    @property
    def text(self) -> str:
        """Собранный обратно текст с переносами строк."""

        return "\n".join(self.lines)

    def draw(
        self,
        surface: pygame.Surface,
        color: tuple[int, int, int],
        rect: pygame.Rect,
    ) -> pygame.Rect:
        """Рисует блок в левом верхнем углу ``rect`` и возвращает его границы."""

        old_clip = surface.get_clip()
        surface.set_clip(rect.clip(old_clip))
        y = rect.top
        try:
            for line in self.lines:
                surface.blit(self.font.render(line, True, color), (rect.left, y))
                y += self.line_height
        finally:
            surface.set_clip(old_clip)
        return pygame.Rect(rect.left, rect.top, self.width, self.height)


def fit_wrapped_text(
    text: str,
    fonts: Fonts,
    max_width: int,
    max_height: int,
    *,
    preferred_size: int = 12,
    min_size: int = 8,
    bold: bool = False,
    line_gap: int = 2,
) -> FittedText:
    """Подбирает размер шрифта и переносит текст, чтобы он целиком влез.

    Сначала пробует ``preferred_size``, затем уменьшает кегль до ``min_size``.
    Если даже минимальный кегль не помещается по высоте, оставляет максимум
    поместившихся строк и аккуратно обрезает последнюю многоточием.
    """

    max_width = max(20, int(max_width))
    max_height = max(1, int(max_height))
    min_size = min(min_size, preferred_size)
    for size in range(preferred_size, min_size - 1, -1):
        font = fonts.get(size, bold=bold)
        lines = wrap_text(text, font, max_width)
        line_height = font.get_linesize() + line_gap
        total = line_height * len(lines) - line_gap
        widest = max((font.size(line)[0] for line in lines), default=0)
        if total <= max_height and widest <= max_width:
            return FittedText(font, size, lines, line_gap)

    font = fonts.get(min_size, bold=bold)
    lines = wrap_text(text, font, max_width)
    line_height = font.get_linesize() + line_gap
    max_lines = max(1, (max_height + line_gap) // line_height)
    visible = lines[:max_lines]
    if len(lines) > max_lines:
        tail = " ".join(lines[max_lines - 1 :]).strip()
        visible[-1] = ellipsize(tail, font, max_width)
    return FittedText(font, min_size, visible, line_gap)


def draw_fitted_text(
    surface: pygame.Surface,
    text: str,
    fonts: Fonts,
    color: tuple[int, int, int],
    rect: pygame.Rect,
    *,
    preferred_size: int = 12,
    min_size: int = 8,
    bold: bool = False,
    line_gap: int = 2,
) -> FittedText:
    """Рисует адаптивный перенесённый текст в ``rect`` без выхода за края."""

    fitted = fit_wrapped_text(
        text,
        fonts,
        rect.width,
        rect.height,
        preferred_size=preferred_size,
        min_size=min_size,
        bold=bold,
        line_gap=line_gap,
    )
    fitted.draw(surface, color, rect)
    return fitted


def fit_text_line(
    text: str,
    fonts: Fonts,
    max_width: int,
    *,
    preferred_size: int = 12,
    min_size: int = 8,
    bold: bool = False,
) -> tuple[pygame.font.Font, str]:
    """Подбирает кегль под одну строку; многоточие — только в крайнем случае."""

    max_width = max(1, int(max_width))
    min_size = min(min_size, preferred_size)
    for size in range(preferred_size, min_size - 1, -1):
        font = fonts.get(size, bold=bold)
        if font.size(text)[0] <= max_width:
            return font, text
    font = fonts.get(min_size, bold=bold)
    return font, ellipsize(text, font, max_width)


def draw_wrapped(
    surface: pygame.Surface,
    text: str,
    font: pygame.font.Font,
    color: tuple[int, int, int],
    rect: pygame.Rect,
    line_gap: int = 2,
) -> int:
    """Рисует перенесённый текст в прямоугольнике и возвращает высоту."""

    line_height = font.get_linesize() + line_gap
    lines = wrap_text(text, font, rect.width)
    y = rect.top
    old_clip = surface.get_clip()
    surface.set_clip(rect)
    for line in lines:
        if y + line_height > rect.bottom + line_height:
            break
        surface.blit(font.render(line, True, color), (rect.left, y))
        y += line_height
    surface.set_clip(old_clip)
    return y - rect.top


