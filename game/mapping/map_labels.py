"""Раскладка подписей населённых пунктов на карте провинций.

Экран передаёт видимые поселения, шрифты и стили плашек, а этот модуль
отвечает только за поиск свободных мест. Так алгоритм можно тестировать
отдельно от pygame-экрана и не держать его в одном методе с отрисовкой.
"""

from __future__ import annotations

from collections.abc import Callable, Iterable, Sequence
from dataclasses import dataclass

import pygame

from game.mapping.mapview import LOD_LEVELS, point
from game.world.settlements import Settlement

SeaLabel = tuple[str, float, float]


@dataclass(frozen=True)
class PlateStyle:
    """Размеры и шрифт одной плашки населённого пункта."""

    font: pygame.font.Font
    height: int
    icon_size: int
    padding: int


class SettlementPlateLayout:
    """Ищет непересекающиеся позиции плашек вокруг якорей поселений."""

    _OFFSETS = tuple(
        (dx, dy)
        for dx in range(-44, 45, 8)
        for dy in range(-28, 29, 7)
    )
    _FALLBACK_OFFSETS = tuple(
        (dx, dy)
        for dx in range(-96, 97, 12)
        for dy in range(-64, 65, 10)
    )

    def __init__(
        self,
        fonts,
        *,
        sea_labels: Sequence[SeaLabel],
        compass: tuple[float, float],
        map_rect: pygame.Rect,
    ) -> None:
        """Создаёт раскладчик и кэширует шрифты служебных подписей."""

        self.fonts = fonts
        self.sea_labels = sea_labels
        self.compass = compass
        self.map_rect = map_rect
        self._tag_font = fonts.get(11, bold=True)
        self._sea_font = fonts.get(10, bold=True)

    def layout(
        self,
        settlements: Iterable[Settlement],
        *,
        chart: pygame.Rect,
        bounds: pygame.Rect,
        selected_key: str | None,
        style_for: Callable[[str], PlateStyle],
    ) -> dict[str, pygame.Rect]:
        """Возвращает плашки, которые помещаются без наложений."""

        if bounds.width < 40 or bounds.height < 30:
            return {}

        reserved = self._reserved_rects(chart, bounds)
        placed: list[pygame.Rect] = []
        result: dict[str, pygame.Rect] = {}
        visible = [
            settlement
            for settlement in settlements
            if bounds.inflate(90, 90).collidepoint(
                point(chart, settlement.nx, settlement.ny)
            )
        ]
        visible.sort(key=lambda item: self._sort_key(item, selected_key, style_for))

        offsets = sorted(self._OFFSETS, key=self._offset_key)
        fallback_offsets = sorted(self._FALLBACK_OFFSETS, key=self._offset_key)
        for settlement in visible:
            anchor = point(chart, settlement.nx, settlement.ny)
            style = style_for(settlement.tier)
            width = style.font.size(settlement.name)[0] + style.padding
            chosen = self._find_plate(
                anchor,
                width,
                style.height,
                offsets,
                bounds,
                placed,
                reserved,
            )
            if (
                chosen is None
                and settlement.key == selected_key
                and width <= bounds.width
                and style.height <= bounds.height
            ):
                chosen = self._find_plate(
                    anchor,
                    width,
                    style.height,
                    fallback_offsets,
                    bounds,
                    placed,
                    reserved,
                )
                if chosen is None:
                    chosen = self._scan_plate(
                        width,
                        style.height,
                        bounds,
                        placed,
                        reserved,
                    )
            if chosen is None:
                continue
            placed.append(chosen)
            result[settlement.key] = chosen
        return result

    @staticmethod
    def _offset_key(offset: tuple[int, int]) -> tuple[float, int, int]:
        dx, dy = offset
        return ((dx**2 + dy**2) ** 0.5, abs(dy), abs(dx))

    @staticmethod
    def _sort_key(
        settlement: Settlement,
        selected_key: str | None,
        style_for: Callable[[str], PlateStyle],
    ) -> tuple[int, int, int]:
        rank = (
            LOD_LEVELS.index(settlement.tier)
            if settlement.tier in LOD_LEVELS
            else 2
        )
        style = style_for(settlement.tier)
        return (
            0 if settlement.key == selected_key else 1,
            rank,
            -style.font.size(settlement.name)[0],
        )

    def _reserved_rects(
        self, chart: pygame.Rect, bounds: pygame.Rect
    ) -> list[pygame.Rect]:
        reserved: list[pygame.Rect] = []
        for text, nx, ny in self.sea_labels:
            center = point(chart, nx, ny)
            if not bounds.inflate(160, 160).collidepoint(center):
                continue
            rendered = self._sea_font.render(text, True, (128, 96, 64))
            reserved.append(rendered.get_rect(center=center).inflate(12, 8))
        compass = point(chart, *self.compass)
        if bounds.inflate(240, 240).collidepoint(compass):
            radius = max(18, int(min(chart.width, chart.height) * 0.075))
            reserved.append(
                pygame.Rect(
                    compass[0] - radius - 4,
                    compass[1] - radius - 16,
                    radius * 2 + 8,
                    radius * 2 + 24,
                )
            )
        left_tag = self._tag_font.render(
            "ПРОВИНЦИИ · ФРОНТЫ И ТЫЛ", True, (86, 58, 34)
        )
        reserved.append(
            left_tag.get_rect(
                topleft=(self.map_rect.left + 28, self.map_rect.top + 24)
            ).inflate(18, 10)
        )
        right_tag = self._tag_font.render(
            "ЛКМ — выбор · колесо — масштаб · R — сброс",
            True,
            (86, 58, 34),
        )
        reserved.append(
            right_tag.get_rect(
                topright=(self.map_rect.right - 28, self.map_rect.top + 24)
            ).inflate(18, 10)
        )
        return reserved

    def _find_plate(
        self,
        anchor: tuple[int, int],
        width: int,
        height: int,
        offsets: Iterable[tuple[int, int]],
        bounds: pygame.Rect,
        placed: list[pygame.Rect],
        reserved: list[pygame.Rect],
    ) -> pygame.Rect | None:
        for dx, dy in offsets:
            candidate = pygame.Rect(0, 0, width, height)
            candidate.center = (anchor[0] + dx, anchor[1] + dy)
            if self._fits(candidate, bounds, placed, reserved):
                return candidate
        return None

    def _scan_plate(
        self,
        width: int,
        height: int,
        bounds: pygame.Rect,
        placed: list[pygame.Rect],
        reserved: list[pygame.Rect],
    ) -> pygame.Rect | None:
        for y in range(bounds.top, bounds.bottom - height + 1, 8):
            for x in range(bounds.left, bounds.right - width + 1, 12):
                candidate = pygame.Rect(x, y, width, height)
                if self._fits(candidate, bounds, placed, reserved):
                    return candidate
        return None

    @staticmethod
    def _fits(
        candidate: pygame.Rect,
        bounds: pygame.Rect,
        placed: list[pygame.Rect],
        reserved: list[pygame.Rect],
    ) -> bool:
        if not bounds.contains(candidate):
            return False
        if any(
            candidate.inflate(4, 4).colliderect(other) for other in placed
        ):
            return False
        return not any(
            candidate.inflate(2, 2).colliderect(other) for other in reserved
        )
