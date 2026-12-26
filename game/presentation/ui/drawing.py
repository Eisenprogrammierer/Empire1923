"""Графические примитивы: шрифты, панели, штриховка и плейсхолдеры.

Выделено из ``game.presentation.ui``: базовые формы, шрифты с кириллицей и
плоские фоллбеки для отсутствующих ассетов.
"""

from __future__ import annotations

import pygame

import game.config as C
from game.presentation import assets
from game.presentation.ui.data import SPRITE_LABELS


def find_cyrillic_font() -> str | None:
    """Ищет системный шрифт с кириллицей; None → встроенный pygame."""

    try:
        return pygame.font.match_font(
            "dejavusans,liberationsans,notosans,freesans,ptsans,"
            "arial,segoeui,tahoma,helvetica"
        )
    except Exception:  # noqa: BLE001 — шрифты не критичны
        return None


class Fonts:
    """Кэш шрифтов с кириллицей по размеру и начертанию."""

    def __init__(self) -> None:
        """Находит системный шрифт с кириллицей и готовит пустой кэш."""

        self.path = find_cyrillic_font()
        self._cache: dict[tuple[int, bool], pygame.font.Font] = {}

    def get(self, size: int, bold: bool = False) -> pygame.font.Font:
        """Возвращает шрифт, создавая и кэшируя его при первом запросе."""

        key = (size, bold)
        font = self._cache.get(key)
        if font is None:
            font = pygame.font.Font(self.path, size)
            font.set_bold(bold)
            self._cache[key] = font
        return font


def format_number(value: float) -> str:
    """900000 → «900 000», отрицательные значения сохраняют минус."""

    return f"{round(value):,}".replace(",", " ").replace("-", "−")


def draw_panel(
    surface: pygame.Surface,
    rect: pygame.Rect,
    fill: tuple[int, int, int] = C.PANEL,
    border: tuple[int, int, int] = C.BORDER,
    radius: int = C.RADIUS,
    width: int = 1,
) -> None:
    """Рисует панель с заливкой, лёгкой текстурой дерева и рамкой."""

    pygame.draw.rect(surface, fill, rect, border_radius=radius)
    if rect.width > 2 and rect.height > 2:
        assets.draw_grain(surface, rect, radius=radius, alpha=16)
    if width > 0:
        pygame.draw.rect(surface, border, rect, width=width, border_radius=radius)


def draw_hatch(
    surface: pygame.Surface,
    rect: pygame.Rect,
    color: tuple[int, int, int],
    step: int = 16,
) -> None:
    """Диагональная штриховка для плоского фоллбека без ассетов."""

    old_clip = surface.get_clip()
    surface.set_clip(rect.clip(old_clip) if old_clip else rect)
    for x in range(rect.left - rect.height, rect.right, step):
        pygame.draw.line(
            surface, color, (x, rect.bottom), (x + rect.height, rect.top), 1
        )
    surface.set_clip(old_clip)


def draw_placeholder(
    surface: pygame.Surface,
    fonts: Fonts,
    rect: pygame.Rect,
    label: str,
    color: tuple[int, int, int] = C.TEXT_DIM,
    font_size: int | None = None,
) -> None:
    """Плоский фоллбек без ассета: штриховка + подпись по центру."""

    draw_panel(surface, rect, C.PANEL_ALT, C.BORDER_STRONG, radius=8)
    draw_hatch(surface, rect, (46, 52, 66), step=14)
    size = font_size or max(10, min(rect.height // 4, 26))
    font = fonts.get(size, bold=True)
    render = font.render(label, True, color)
    if render.get_width() > rect.width - 12:
        render = pygame.transform.smoothscale(
            render,
            (max(1, rect.width - 12), max(1, int(render.get_height() * (rect.width - 12) / render.get_width()))),
        )
    surface.blit(render, render.get_rect(center=rect.center))




def sprite_label(name: str) -> str:
    """Короткая подпись для плейсхолдера отсутствующего ассета."""

    return SPRITE_LABELS.get(name, "Ассет")


def draw_gui_or_placeholder(
    surface: pygame.Surface,
    fonts: Fonts,
    name: str,
    rect: pygame.Rect | tuple[int, int, int, int],
    *,
    label: str | None = None,
    color: tuple[int, int, int] = C.TEXT_DIM,
    font_size: int | None = None,
) -> pygame.Rect | None:
    """Рисует спрайт интерфейса, а при его отсутствии — плейсхолдер."""

    box = pygame.Rect(rect)
    drawn = assets.draw_gui(surface, name, box)
    if drawn is not None:
        return drawn
    draw_placeholder(
        surface,
        fonts,
        box,
        label if label is not None else sprite_label(name),
        color,
        font_size,
    )
    return None


def draw_tile_or_placeholder(
    surface: pygame.Surface,
    fonts: Fonts,
    name: str,
    rect: pygame.Rect | tuple[int, int, int, int],
    *,
    label: str | None = None,
    color: tuple[int, int, int] = C.TEXT_DIM,
    font_size: int | None = None,
) -> pygame.Rect | None:
    """Рисует спрайт рельефа, а при его отсутствии — плейсхолдер."""

    box = pygame.Rect(rect)
    drawn = assets.draw_tile(surface, name, box)
    if drawn is not None:
        return drawn
    draw_placeholder(
        surface,
        fonts,
        box,
        label if label is not None else sprite_label(name),
        color,
        font_size,
    )
    return None


def draw_scroll_or_placeholder(
    surface: pygame.Surface,
    fonts: Fonts,
    name: str,
    rect: pygame.Rect | tuple[int, int, int, int],
    *,
    label: str | None = None,
    color: tuple[int, int, int] = C.TEXT_DIM,
    font_size: int | None = None,
    anchor: str = "center",
) -> pygame.Rect | None:
    """Рисует свиток/карту/письмо, а при отсутствии файла — плейсхолдер."""

    box = pygame.Rect(rect)
    drawn = assets.draw_scroll(surface, name, box, anchor=anchor)
    if drawn is not None:
        return drawn
    draw_placeholder(
        surface,
        fonts,
        box,
        label if label is not None else sprite_label(name),
        color,
        font_size,
    )
    return None


def draw_icon_or_placeholder(
    surface: pygame.Surface,
    fonts: Fonts,
    name: str,
    rect: pygame.Rect | tuple[int, int, int, int],
    *,
    label: str | None = None,
    color: tuple[int, int, int] = C.TEXT_DIM,
    icon_color: tuple[int, int, int] | None = None,
    font_size: int | None = None,
    anchor: str = "center",
) -> pygame.Rect | None:
    """Рисует новый значок, а при его отсутствии — плоский плейсхолдер."""

    box = pygame.Rect(rect)
    drawn = assets.draw_icon(
        surface,
        name,
        box,
        anchor=anchor,
        color=icon_color if icon_color is not None else color,
    )
    if drawn is not None:
        return drawn
    draw_placeholder(
        surface,
        fonts,
        box,
        label if label is not None else sprite_label(name),
        color,
        font_size,
    )
    return None



def draw_bar(
    surface: pygame.Surface,
    rect: pygame.Rect,
    ratio: float,
    fill_color: tuple[int, int, int],
    background: tuple[int, int, int] = (18, 21, 28),
) -> None:
    """Рисует горизонтальный индикатор с долей ``0..1``."""

    pygame.draw.rect(surface, background, rect, border_radius=rect.height // 2)
    clamped = max(0.0, min(1.0, ratio))
    if clamped > 0:
        inner = pygame.Rect(
            rect.left,
            rect.top,
            max(2, int(rect.width * clamped)),
            rect.height,
        )
        pygame.draw.rect(surface, fill_color, inner, border_radius=rect.height // 2)
    pygame.draw.rect(surface, C.BORDER, rect, width=1, border_radius=rect.height // 2)

