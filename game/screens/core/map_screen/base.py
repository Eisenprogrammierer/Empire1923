"""Экран карты: фронты и провинции Империи, выбор, хроника, конец хода."""

from __future__ import annotations

import pygame

import game.config as C
from game.campaign.state import Province
from game.mapping import mapview
from game.mapping.map_labels import PlateStyle
from game.presentation import ui
from game.world import rules
from game.world.mapdata import (
    CANVAS_H,
    CANVAS_W,
)
from game.world.nations import NATIONS
from game.world.settlements import Settlement, build_settlements


def _owner_border(owner: str) -> tuple[int, int, int]:
    nation = NATIONS.get(owner)
    return nation.color if nation is not None else C.BORDER


def _shade(color: tuple[int, int, int], factor: float) -> tuple[int, int, int]:
    return tuple(max(0, min(255, int(channel * factor))) for channel in color)


def _mix(
    first: tuple[int, int, int],
    second: tuple[int, int, int],
    ratio: float,
) -> tuple[int, int, int]:
    return tuple(
        max(0, min(255, int(first[index] * (1 - ratio) + second[index] * ratio)))
        for index in range(3)
    )


PROVINCE_ICONS = {
    "plains": "hills_low",
    "forest": "oak",
    "mountains": "mountain_small",
    "coast": "houses",
    "lake": "lake_small",
    "river": "bridge1",
}

# Новые значки рельефа из assets/icons; старые тайлы остаются фоллбеком.
PROVINCE_NEW_ICONS = {
    "plains": "delapouite/hill-fort",
    "mountains": "delapouite/sverd-i-fjell",
    "coast": "delapouite/lighthouse",
    "river": "caro-asercion/water-mill",
}

TERRAIN_ILLUSTRATIONS = {
    "plains": ("hills", "oak"),
    "forest": ("forest", "pines"),
    "mountains": ("mountain_range", "mountain_mid"),
    "coast": ("lake_mid", "houses"),
    "lake": ("lake_big", "lake_small"),
    "river": ("river_right", "oak"),
}


class MapScreenBase:
    """Карта провинций, выбор, хроника и завершение хода."""

    title = "Провинции"

    def __init__(self, app) -> None:
        super().__init__(app)
        self.selected_key: str | None = None
        self._hover_key: str | None = None
        self.viewport = mapview.MapViewport(
            wheel_factor=1.18,
            key_zoom_factor=1.25,
            key_pan_step=48,
        )
        self.camera = self.viewport.camera
        self._settlements_cache: list[Settlement] | None = None
        self._settlements_state = None
        _map_rect, _log_rect, side = self._layout()
        button_w = side.width - 32
        self.end_turn_btn = ui.Button(
            (side.left + 16, side.bottom - 64, button_w, 48),
            "К совещанию →",
            lambda: self.app.go("council"),
            accent=True,
            font_size=18,
            icon="delapouite/tower-flag",
        )
        self.develop_btn = ui.Button(
            (side.left + 16, side.bottom - 116, button_w, 40),
            "Развить",
            self._develop_selected,
            font_size=15,
            icon="lorc/gears",
        )

    # --------------------------------------------------------------- разметка

    def _layout(self) -> tuple[pygame.Rect, pygame.Rect, pygame.Rect]:
        content = self.content_rect()
        left_w = int(content.width * 0.66)
        map_h = int(content.height * 0.62)
        map_rect = pygame.Rect(content.x, content.y, left_w, map_h)
        log_rect = pygame.Rect(
            content.x,
            map_rect.bottom + C.PANEL_GAP,
            left_w,
            content.height - map_h - C.PANEL_GAP,
        )
        side = pygame.Rect(
            map_rect.right + C.PANEL_GAP,
            content.y,
            content.width - left_w - C.PANEL_GAP,
            content.height,
        )
        return map_rect, log_rect, side

    def _base_map_geometry(
        self, map_rect: pygame.Rect
    ) -> tuple[float, tuple[int, int]]:
        inner = map_rect.inflate(-24, -24)
        scale = min(inner.width / CANVAS_W, inner.height / CANVAS_H)
        width = int(CANVAS_W * scale)
        height = int(CANVAS_H * scale)
        origin = (
            inner.centerx - width // 2,
            inner.centery - height // 2,
        )
        return scale, origin

    def _base_chart_rect(self, map_rect: pygame.Rect) -> pygame.Rect:
        scale, origin = self._base_map_geometry(map_rect)
        return pygame.Rect(
            origin[0],
            origin[1],
            int(CANVAS_W * scale),
            int(CANVAS_H * scale),
        )

    def _map_geometry(
        self, map_rect: pygame.Rect
    ) -> tuple[float, tuple[int, int]]:
        chart = self._chart_rect(map_rect)
        return chart.width / CANVAS_W, (chart.left, chart.top)

    def _chart_rect(self, map_rect: pygame.Rect) -> pygame.Rect:
        return self.camera.chart_rect(self._base_chart_rect(map_rect))

    def _all_settlements(self) -> list[Settlement]:
        """Все населённые пункты карты: центры провинций и малые города."""

        if self.state is None:
            return []
        if (
            self._settlements_cache is None
            or self._settlements_state is not self.state
        ):
            self._settlements_cache = build_settlements(self.state.provinces)
            self._settlements_state = self.state
        return self._settlements_cache

    def visible_settlements(self) -> list[Settlement]:
        """Населённые пункты, попадающие в текущий уровень LOD."""

        return mapview.visible_settlements(
            self._all_settlements(), self.camera.zoom
        )

    def _plate_style(self, tier: str) -> PlateStyle:
        """Шрифт, высота, размер значка и горизонтальные поля плашки."""

        if tier == "capital":
            return PlateStyle(self.app.fonts.get(10, bold=True), 26, 14, 32)
        if tier == "regional":
            return PlateStyle(self.app.fonts.get(10, bold=True), 23, 12, 28)
        if tier == "city":
            return PlateStyle(self.app.fonts.get(9, bold=True), 21, 10, 23)
        return PlateStyle(self.app.fonts.get(9, bold=True), 19, 8, 20)

    def _visible_provinces(self) -> list[Province]:
        """Провинции, населённые пункты которых видны на текущем LOD."""

        if self.state is None:
            return []
        return mapview.visible_provinces(self.state.provinces, self.camera.zoom)

    def visible_provinces(self) -> list[Province]:
        """Публичный псевдоним для тестов и внешних виджетов карты."""

        return self._visible_provinces()

    def zoom_at(
        self,
        factor: float,
        anchor: tuple[int, int] | None = None,
    ) -> None:
        """Масштабирует карту провинций относительно точки экрана."""

        map_rect, _log_rect, _side = self._layout()
        base = self._base_chart_rect(map_rect)
        self.camera.zoom_at(factor, anchor, base)

    def pan_by(self, dx: float, dy: float) -> None:
        """Сдвигает карту провинций на указанное число пикселей."""

        map_rect, _log_rect, _side = self._layout()
        self.camera.pan_by(dx, dy, self._base_chart_rect(map_rect))

    def reset_view(self) -> None:
        """Сбрасывает масштаб и сдвиг карты."""

        self.viewport.reset()

    def _province_rect(
        self, province: Province, scale: float, origin: tuple[int, int]
    ) -> pygame.Rect:
        return pygame.Rect(
            int(origin[0] + province.x * scale),
            int(origin[1] + province.y * scale),
            int(province.w * scale),
            int(province.h * scale),
        )

    # --------------------------------------------------------------- события

    def _selected(self) -> Province | None:
        if self.state is None or not self.selected_key:
            return None
        return self.state.get_province(self.selected_key)

    def _province_at(
        self,
        pos: tuple[int, int],
        *,
        plates: dict[str, pygame.Rect] | None = None,
        chart: pygame.Rect | None = None,
    ) -> Province | None:
        if self.state is None:
            return None
        map_rect, _log, _side = self._layout()
        if not map_rect.collidepoint(pos):
            return None
        scale, origin = self._map_geometry(map_rect)
        if chart is None:
            chart = self._chart_rect(map_rect)
        if plates is None:
            plates = self._plate_layout(scale, origin, chart)
        by_key = {
            settlement.key: settlement
            for settlement in self._all_settlements()
        }
        for key, plate in reversed(list(plates.items())):
            if not plate.collidepoint(pos):
                continue
            settlement = by_key.get(key)
            province_key = settlement.province_key if settlement else key
            province = self.state.get_province(province_key)
            if province is not None:
                return province
        for province in reversed(self.state.provinces):
            if self._province_rect(province, scale, origin).collidepoint(pos):
                return province
        return None

    def _select_at(self, pos: tuple[int, int]) -> None:
        """Выбирает провинцию по клику на плашку или прямоугольник."""

        province = self._province_at(pos)
        if province is not None:
            self.selected_key = province.key

    def handle_event(self, event: pygame.event.Event) -> None:
        if self.handle_buttons(event, (self.develop_btn, self.end_turn_btn)):
            return
        map_rect, _log_rect, _side = self._layout()
        self.viewport.handle_event(
            event,
            map_rect=map_rect,
            base_chart=self._base_chart_rect(map_rect),
            on_click=self._select_at,
        )

    def _develop_selected(self) -> None:
        province = self._selected()
        if province is None or self.state is None:
            return
        ok, message = self.state.develop_province(province.key)
        self.notify(message, error=not ok)

    def on_enter(self) -> None:
        self._ensure_selection()

    def on_new_game(self) -> None:
        self.selected_key = None
        self._settlements_cache = None
        self._settlements_state = None
        self.reset_view()
        self._ensure_selection()
        self.notice = ""

    def _ensure_selection(self) -> None:
        if self.state is None:
            self.selected_key = None
            return
        if self.selected_key and self.state.get_province(self.selected_key):
            return
        provinces = self.state.player_provinces or self.state.provinces
        capitals = [
            province
            for province in provinces
            if getattr(province, "tier", "") == "capital"
        ]
        chosen = capitals[0] if capitals else (provinces[0] if provinces else None)
        self.selected_key = chosen.key if chosen is not None else None

    # -------------------------------------------------------------- обновл.

    def update(self, dt: float) -> None:
        province = self._selected()
        if self.state is None or province is None:
            self.develop_btn.enabled = False
            self.end_turn_btn.enabled = False
            return
        self.end_turn_btn.enabled = True
        if not province.is_player:
            self.develop_btn.label = "Чужая земля"
            self.develop_btn.enabled = False
        elif province.is_building:
            self.develop_btn.label = f"Стройка · {province.build_turns_left} х."
            self.develop_btn.enabled = False
        elif province.development >= rules.DEVELOP_MAX:
            self.develop_btn.label = "Предел развития"
            self.develop_btn.enabled = False
        else:
            cost = self.state.develop_cost(province)
            self.develop_btn.label = f"Развить · {cost} золота"
            self.develop_btn.enabled = True
