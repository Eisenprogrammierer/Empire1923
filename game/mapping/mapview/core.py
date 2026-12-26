"""Камера и навигация карты: масштаб, сдвиг и уровни детализации.

Выделено из ``game.mapping.mapview``: константы палитры, пороги LOD,
``MapCamera`` и ``MapViewport`` без отрисовки.
"""

from __future__ import annotations

from collections.abc import Callable

import pygame

from game.mapping.mapview.geometry import point
from game.world import rules

INK = (78, 52, 30)
INK_SOFT = (116, 84, 54)
LAND_FILL = (236, 214, 177)
LAND_SHADOW = (172, 134, 96)
LAND_OUTLINE = (99, 68, 40)
SEA_GRID = (211, 179, 139)
RIVER_COLOR = (86, 108, 122)
RIVER_LIGHT = (154, 172, 176)
WAVE_COLOR = (141, 108, 76)

# LOD населённых пунктов: порог масштаба для каждого уровня.
LOD_LEVELS = tuple(rules.SETTLEMENT_TIERS)
LOD_THRESHOLDS = (1.0, 1.5, 2.1, 2.8)
LOD_ZOOM = {
    level: threshold for level, threshold in zip(LOD_LEVELS, LOD_THRESHOLDS)
}
LOD_ZOOM_THRESHOLDS = LOD_THRESHOLDS
MAX_ZOOM = 10.0


def lod_level_for_zoom(zoom: float) -> int:
    """Индекс максимального видимого уровня LOD (0 — только столицы)."""

    level = 0
    for index, threshold in enumerate(LOD_THRESHOLDS):
        if zoom + 1e-9 >= threshold:
            level = index
    return level


def visible_tiers(zoom: float) -> tuple[str, ...]:
    """Какие уровни населённых пунктов показывать при данном масштабе."""

    return LOD_LEVELS[: lod_level_for_zoom(zoom) + 1]


def settlement_visible(province_or_tier, zoom: float) -> bool:
    """Попадает ли населённый пункт в текущий уровень детализации."""

    tier = (
        province_or_tier
        if isinstance(province_or_tier, str)
        else getattr(province_or_tier, "tier", "city")
    )
    try:
        rank = LOD_LEVELS.index(tier)
    except ValueError:
        rank = 2
    return rank <= lod_level_for_zoom(zoom)


def visible_provinces(provinces, zoom: float) -> list:
    """Провинции, чьи населённые пункты видны при масштабе ``zoom``."""

    return [
        province
        for province in provinces
        if settlement_visible(getattr(province, "tier", "city"), zoom)
    ]


def visible_settlements(settlements, zoom: float) -> list:
    """Синоним :func:`visible_provinces` для списка поселений/провинций."""

    return [
        settlement
        for settlement in settlements
        if settlement_visible(
            settlement
            if isinstance(settlement, str)
            else getattr(settlement, "tier", "city"),
            zoom,
        )
    ]


class MapCamera:
    """Камера карты: масштаб и сдвиг в нормализованных координатах мира."""

    def __init__(
        self,
        zoom: float = 1.0,
        center_x: float = 0.5,
        center_y: float = 0.5,
        *,
        min_zoom: float = 1.0,
        max_zoom: float = 10.0,
    ) -> None:
        """Создаёт камеру и зажимает стартовые масштаб и центр в допустимые границы."""

        self.min_zoom = min_zoom
        self.max_zoom = max_zoom
        self.zoom = max(min_zoom, min(max_zoom, float(zoom)))
        self.center_x = float(center_x)
        self.center_y = float(center_y)
        self.clamp()

    def reset(self) -> None:
        """Возвращает исходный масштаб и центрирование."""

        self.zoom = self.min_zoom
        self.center_x = 0.5
        self.center_y = 0.5

    def clamp(self) -> None:
        """Не даёт камере выйти за пределы карты."""

        self.zoom = max(self.min_zoom, min(self.max_zoom, float(self.zoom)))
        half = 0.5 / self.zoom
        self.center_x = max(half, min(1.0 - half, self.center_x))
        self.center_y = max(half, min(1.0 - half, self.center_y))

    def chart_rect(self, base_chart: pygame.Rect) -> pygame.Rect:
        """Прямоугольник всей карты на экране с учётом камеры."""

        if abs(self.zoom - 1.0) < 1e-9 and abs(self.center_x - 0.5) < 1e-9 and abs(self.center_y - 0.5) < 1e-9:
            return base_chart.copy()
        width = max(1, round(base_chart.width * self.zoom))
        height = max(1, round(base_chart.height * self.zoom))
        left = round(base_chart.centerx - self.center_x * width)
        top = round(base_chart.centery - self.center_y * height)
        return pygame.Rect(left, top, width, height)

    def world_to_screen(
        self, base_chart: pygame.Rect, nx: float, ny: float
    ) -> tuple[int, int]:
        """Переводит нормализованные координаты мира в пиксели экрана."""

        return point(self.chart_rect(base_chart), nx, ny)

    def screen_to_world(
        self, base_chart: pygame.Rect, pos: tuple[int, int]
    ) -> tuple[float, float]:
        """Переводит пиксель экрана в нормализованные координаты 0…1."""

        chart = self.chart_rect(base_chart)
        return (
            (pos[0] - chart.left) / max(1, chart.width),
            (pos[1] - chart.top) / max(1, chart.height),
        )

    def zoom_at(
        self,
        factor: float,
        anchor: tuple[int, int] | None,
        base_chart: pygame.Rect,
    ) -> None:
        """Меняет масштаб в ``factor`` раз, сохраняя точку под курсором."""

        if factor <= 0:
            return
        if anchor is None:
            anchor = base_chart.center
        world_x, world_y = self.screen_to_world(base_chart, anchor)
        self.zoom = max(self.min_zoom, min(self.max_zoom, self.zoom * factor))
        self.center_x = world_x - (anchor[0] - base_chart.centerx) / max(
            1, base_chart.width * self.zoom
        )
        self.center_y = world_y - (anchor[1] - base_chart.centery) / max(
            1, base_chart.height * self.zoom
        )
        self.clamp()

    def zoom_by(self, factor: float, base_chart: pygame.Rect) -> None:
        """Масштабирование относительно центра карты."""

        self.zoom_at(factor, base_chart.center, base_chart)

    def pan_by(self, dx: float, dy: float, base_chart: pygame.Rect) -> None:
        """Сдвигает видимую область на ``dx``/``dy`` пикселей экрана."""

        if self.zoom <= 1.0:
            self.center_x = 0.5
            self.center_y = 0.5
            return
        self.center_x -= dx / max(1, base_chart.width * self.zoom)
        self.center_y -= dy / max(1, base_chart.height * self.zoom)
        self.clamp()


class MapViewport:
    """Камера карты и навигация мышью/клавиатурой для экранов карты.

    Класс отделяет повторяющуюся обработку колеса, перетаскивания и
    горячих клавиш от экранов. Экран передаёт свой прямоугольник карты,
    базовую геометрию и необязательный обработчик левого клика.
    """

    def __init__(
        self,
        camera: MapCamera | None = None,
        *,
        wheel_factor: float = 1.18,
        key_zoom_factor: float = 1.25,
        key_pan_step: int = 48,
    ) -> None:
        """Создаёт навигатор; коэффициенты задают шаг колеса и клавиш."""

        self.camera = camera if camera is not None else MapCamera()
        self.wheel_factor = wheel_factor
        self.key_zoom_factor = key_zoom_factor
        self.key_pan_step = key_pan_step
        self._drag_button: int | None = None
        self._drag_last: tuple[int, int] | None = None

    def reset(self) -> None:
        """Сбрасывает камеру и состояние перетаскивания."""

        self.camera.reset()
        self._drag_button = None
        self._drag_last = None

    def zoom_at(
        self,
        factor: float,
        anchor: tuple[int, int] | None,
        base_chart: pygame.Rect,
    ) -> None:
        """Масштабирует камеру относительно точки экрана."""

        self.camera.zoom_at(factor, anchor, base_chart)

    def pan_by(self, dx: float, dy: float, base_chart: pygame.Rect) -> None:
        """Сдвигает камеру на указанное число пикселей."""

        self.camera.pan_by(dx, dy, base_chart)

    @staticmethod
    def _event_position(event: pygame.event.Event) -> tuple[int, int]:
        position = getattr(event, "pos", None)
        if position is None:
            position = pygame.mouse.get_pos()
        return int(position[0]), int(position[1])

    def handle_event(
        self,
        event: pygame.event.Event,
        *,
        map_rect: pygame.Rect,
        base_chart: pygame.Rect,
        on_click: Callable[[tuple[int, int]], None] | None = None,
    ) -> bool:
        """Обрабатывает навигацию; ``True`` — событие поглощено."""

        if event.type == pygame.MOUSEWHEEL:
            delta = getattr(event, "y", 0)
            if not delta:
                return False
            position = self._event_position(event)
            if not map_rect.collidepoint(position):
                position = map_rect.center
            self.camera.zoom_at(
                self.wheel_factor**delta,
                position,
                base_chart,
            )
            return True

        if event.type == pygame.MOUSEBUTTONDOWN:
            position = self._event_position(event)
            if event.button not in (1, 2, 3) or not map_rect.collidepoint(
                position
            ):
                return False
            if event.button == 1 and on_click is not None:
                on_click(position)
            if event.button == 3:
                self.reset()
                return True
            self._drag_button = event.button
            self._drag_last = position
            return True

        if event.type == pygame.MOUSEMOTION:
            if self._drag_button is None or self._drag_last is None:
                return False
            position = self._event_position(event)
            dx = position[0] - self._drag_last[0]
            dy = position[1] - self._drag_last[1]
            self._drag_last = position
            if dx or dy:
                self.camera.pan_by(dx, dy, base_chart)
            return True

        if event.type == pygame.MOUSEBUTTONUP:
            had_drag = self._drag_button is not None
            self._drag_button = None
            self._drag_last = None
            return had_drag

        if event.type == pygame.KEYDOWN:
            return self._handle_key(event.key, base_chart)

        return False

    def _handle_key(self, key: int, base_chart: pygame.Rect) -> bool:
        if key in (pygame.K_r, pygame.K_HOME):
            self.reset()
        elif key in (pygame.K_EQUALS, pygame.K_PLUS, pygame.K_KP_PLUS):
            self.camera.zoom_by(self.key_zoom_factor, base_chart)
        elif key in (pygame.K_MINUS, pygame.K_KP_MINUS):
            self.camera.zoom_by(1 / self.key_zoom_factor, base_chart)
        elif key == pygame.K_LEFT:
            self.camera.pan_by(self.key_pan_step, 0, base_chart)
        elif key == pygame.K_RIGHT:
            self.camera.pan_by(-self.key_pan_step, 0, base_chart)
        elif key == pygame.K_UP:
            self.camera.pan_by(0, self.key_pan_step, base_chart)
        elif key == pygame.K_DOWN:
            self.camera.pan_by(0, -self.key_pan_step, base_chart)
        else:
            return False
        return True
