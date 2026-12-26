"""Карта мира: Европа 1923 года на пергаменте с гербами держав."""

from __future__ import annotations

import pygame

import game.config as C
from game.mapping import mapview
from game.presentation import assets, ui
from game.screens.core.base import Screen
from game.world.mapdata import (
    CAPITAL_ANCHORS,
    LAND_HOLES,
    LAND_SHAPES,
    REGION_SHAPES,
    ROADS,
    SEA_LABELS,
)
from game.world.nations import FOREIGN_NATION_KEYS, NATION_ORDER, NATIONS

INK = mapview.INK
INK_SOFT = mapview.INK_SOFT


def _shade(color: tuple[int, int, int], factor: float) -> tuple[int, int, int]:
    return mapview.shade(color, factor)


class WorldScreen(Screen):
    """Карта Европы и обзор держав."""

    title = "Карта мира"

    def __init__(self, app) -> None:
        super().__init__(app)
        self.selected = "player"
        self.viewport = mapview.MapViewport(
            wheel_factor=1.18,
            key_zoom_factor=1.2,
            key_pan_step=42,
        )
        self.camera = self.viewport.camera
        content = self.content_rect()
        _map_rect, side = self._layout()
        self.diplomacy_btn = ui.Button(
            (side.left + 18, side.bottom - 62, side.width - 36, 44),
            "Дипломатия",
            self._open_diplomacy,
            accent=True,
            font_size=16,
            icon="delapouite/congress",
        )
        self.nations_btn = ui.Button(
            (side.left + 18, side.bottom - 112, side.width - 36, 40),
            "Все державы",
            lambda: self.app.go("nations"),
            font_size=14,
            icon="delapouite/medieval-pavilion",
        )
        self.map_btn = ui.Button(
            (side.left + 18, side.bottom - 162, side.width - 36, 40),
            "Провинции",
            lambda: self.app.go("map"),
            font_size=14,
            icon="delapouite/village",
        )
        _ = content

    def _layout(self) -> tuple[pygame.Rect, pygame.Rect]:
        content = self.content_rect()
        top = content.top + 62
        height = content.height - 76
        side_w = 310
        map_rect = pygame.Rect(
            content.left + 12,
            top,
            content.width - side_w - 38,
            height,
        )
        side = pygame.Rect(map_rect.right + 14, top, side_w, height)
        return map_rect, side

    # --------------------------------------------------------------- данные

    def on_enter(self) -> None:
        if self.selected not in NATIONS:
            self.selected = "player"
        self._sync_button()

    def on_new_game(self) -> None:
        self.selected = "player"
        self.notice = ""
        self.reset_view()
        self._sync_button()

    def select(self, key: str) -> None:
        """Выбирает державу для карточки на карте мира."""

        if key in NATIONS:
            self.selected = key
            self._sync_button()

    def _sync_button(self) -> None:
        self.diplomacy_btn.label = (
            "Экономика" if self.selected == "player" else "Дипломатия"
        )

    def _open_diplomacy(self) -> None:
        if self.selected == "player":
            self.app.go("economy")
            return
        self.app.screens["diplomacy"].select(self.selected)
        self.app.go("diplomacy")

    # --------------------------------------------------------------- разметка

    def _base_chart_rect(self, map_rect: pygame.Rect) -> pygame.Rect:
        area = pygame.Rect(
            map_rect.left + 6,
            map_rect.top + 56,
            map_rect.width - 12,
            map_rect.height - 150,
        )
        return mapview.fit_chart(area)

    def _chart_rect(self, map_rect: pygame.Rect) -> pygame.Rect:
        return self.camera.chart_rect(self._base_chart_rect(map_rect))

    def zoom_at(
        self,
        factor: float,
        anchor: tuple[int, int] | None = None,
    ) -> None:
        """Масштабирует карту мира относительно точки экрана."""

        map_rect, _side = self._layout()
        base = self._base_chart_rect(map_rect)
        self.camera.zoom_at(factor, anchor, base)

    def pan_by(self, dx: float, dy: float) -> None:
        """Сдвигает карту мира на указанное число пикселей."""

        map_rect, _side = self._layout()
        self.camera.pan_by(dx, dy, self._base_chart_rect(map_rect))

    def reset_view(self) -> None:
        """Сбрасывает масштаб и сдвиг карты мира."""

        self.viewport.reset()

    def _point(self, rect: pygame.Rect, nx: float, ny: float) -> tuple[int, int]:
        return mapview.point(self._chart_rect(rect), nx, ny)

    def _shape(
        self, rect: pygame.Rect, polygon: list[tuple[float, float]]
    ) -> list[tuple[int, int]]:
        return mapview.polygon(self._chart_rect(rect), list(polygon))

    def _polygons(self, rect: pygame.Rect) -> dict[str, list[tuple[int, int]]]:
        chart = self._chart_rect(rect)
        return {
            key: mapview.polygon(chart, list(points))
            for key, points in REGION_SHAPES.items()
        }

    def _marker_rect(self, key: str, rect: pygame.Rect) -> pygame.Rect:
        nx, ny = CAPITAL_ANCHORS.get(key, (0.5, 0.5))
        center = self._point(rect, nx, ny)
        return pygame.Rect(center[0] - 14, center[1] - 14, 28, 28)

    def _region_at(self, pos: tuple[int, int]) -> str | None:
        map_rect, _side = self._layout()
        chart = self._chart_rect(map_rect)
        if not mapview.point_on_land(chart, pos, LAND_SHAPES, LAND_HOLES):
            return None
        polygons = self._polygons(map_rect)
        for key in reversed(NATION_ORDER):
            polygon = polygons.get(key)
            if polygon and mapview.point_in_polygon(pos, polygon):
                return key
        return None

    def _select_at(self, pos: tuple[int, int]) -> None:
        for key in NATION_ORDER:
            map_rect, _side = self._layout()
            if self._marker_rect(key, map_rect).collidepoint(pos):
                self.selected = key
                self._sync_button()
                return
        key = self._region_at(pos)
        if key is not None:
            self.selected = key
            self._sync_button()

    # --------------------------------------------------------------- события

    def handle_event(self, event: pygame.event.Event) -> None:
        if self.handle_buttons(
            event, (self.diplomacy_btn, self.nations_btn, self.map_btn)
        ):
            return
        map_rect, _side = self._layout()
        self.viewport.handle_event(
            event,
            map_rect=map_rect,
            base_chart=self._base_chart_rect(map_rect),
            on_click=self._select_at,
        )

    def update(self, dt: float) -> None:
        has_state = self.state is not None
        self.diplomacy_btn.enabled = has_state
        self.nations_btn.enabled = has_state
        self.map_btn.enabled = has_state
        self.diplomacy_btn.label = (
            "Экономика" if self.selected == "player" else "Дипломатия"
        )

    # ------------------------------------------------------------- отрисовка

    def _draw_header(self, surface: pygame.Surface) -> None:
        content = self.content_rect()
        ui.draw_text(
            surface,
            "Карта мира",
            self.app.fonts.get(26, bold=True),
            C.GOLD,
            (content.left + 16, content.top + 8),
        )
        subtitle = "Альтернативная Европа · границы держав и фронты 1923 года"
        if self.state is not None:
            subtitle = f"Ход {self.state.turn} · {self.state.date_label} · {subtitle}"
        ui.draw_text(
            surface,
            ui.ellipsize(subtitle, self.app.fonts.get(12), content.width - 300),
            self.app.fonts.get(12),
            C.TEXT_DIM,
            (content.left + 16, content.top + 40),
        )

    def _draw_sea(self, surface: pygame.Surface, map_rect: pygame.Rect) -> None:
        """Морская сетка, компас, волны и подписи морей на пергаменте."""

        mapview.draw_sea(surface, self._chart_rect(map_rect), self.app.fonts)

    def _draw_land(
        self, surface: pygame.Surface, map_rect: pygame.Rect
    ) -> dict[str, list[tuple[int, int]]]:
        chart = self._chart_rect(map_rect)
        mapview.draw_land(
            surface,
            chart,
            land_shapes=LAND_SHAPES,
            land_holes=LAND_HOLES,
            region_shapes=REGION_SHAPES,
            tints={key: NATIONS[key].color for key in NATION_ORDER},
            selected=self.selected,
            order=NATION_ORDER,
        )
        return self._polygons(map_rect)

    def _draw_terrain(self, surface: pygame.Surface, map_rect: pygame.Rect) -> None:
        chart = self._chart_rect(map_rect)
        mapview.draw_relief(surface, chart, self.app.fonts)
        mapview.draw_neatline(surface, chart)
        mapview.draw_sea_labels(surface, chart, self.app.fonts, SEA_LABELS)

    def _draw_fog(self, surface: pygame.Surface, map_rect: pygame.Rect) -> None:
        if self.state is None:
            return
        mapview.draw_fog(
            surface,
            self._chart_rect(map_rect),
            REGION_SHAPES,
            self.state.fog_by_owner(),
            order=NATION_ORDER,
            land_shapes=LAND_SHAPES,
            land_holes=LAND_HOLES,
            selected=self.selected,
        )

    def _draw_roads(self, surface: pygame.Surface, map_rect: pygame.Rect) -> None:
        centers = {key: self._marker_rect(key, map_rect).center for key in NATION_ORDER}
        mapview.draw_roads(surface, centers, ROADS, selected=self.selected)

    def _draw_markers(self, surface: pygame.Surface, map_rect: pygame.Rect) -> None:
        label_font = self.app.fonts.get(11, bold=True)
        for key in NATION_ORDER:
            nation = NATIONS[key]
            marker = self._marker_rect(key, map_rect)
            selected = key == self.selected
            center = marker.center
            pygame.draw.circle(surface, (70, 48, 30), center, 14)
            pygame.draw.circle(
                surface,
                (240, 206, 118) if selected else (222, 194, 146),
                center,
                12,
            )
            pygame.draw.circle(
                surface,
                _shade(nation.color, 0.72),
                center,
                10,
            )
            sprite_name = assets.nation_sprite(key, nation.sprite)
            drawn = (
                assets.draw_coat(
                    surface,
                    key,
                    marker.inflate(-8, -8),
                    radius=3,
                    filename=nation.coat,
                )
                is not None
            )
            nation_icon = assets.nation_icon(key, nation.icon)
            if not drawn and nation_icon:
                drawn = (
                    assets.draw_icon(
                        surface,
                        nation_icon,
                        marker.inflate(-10, -10),
                        color=_shade(nation.color, 0.62),
                    )
                    is not None
                )
            if not drawn and sprite_name is not None:
                drawn = assets.draw_gui(surface, sprite_name, marker.inflate(-4, -4)) is not None
            if not drawn:
                ui.draw_placeholder(
                    surface,
                    self.app.fonts,
                    marker.inflate(-4, -4),
                    nation.short[:1],
                    _shade(nation.color, 0.62),
                    10,
                )

            rendered = label_font.render(nation.short, True, INK)
            label_rect = rendered.get_rect(
                midtop=(center[0], marker.bottom + 3)
            )
            plate = label_rect.inflate(10, 4)
            pygame.draw.rect(surface, (241, 223, 192), plate, border_radius=5)
            pygame.draw.rect(
                surface,
                (190, 148, 74) if selected else (146, 112, 76),
                plate,
                width=1,
                border_radius=5,
            )
            surface.blit(rendered, label_rect)

    def _label_plate(
        self,
        surface: pygame.Surface,
        text: str,
        pos: tuple[int, int],
        anchor: str = "topleft",
        color: tuple[int, int, int] = INK,
    ) -> None:
        font = self.app.fonts.get(11, bold=True)
        rendered = font.render(text, True, color)
        rect = rendered.get_rect(**{anchor: pos})
        plate = rect.inflate(14, 6)
        setattr(plate, anchor, getattr(rect, anchor))
        pygame.draw.rect(surface, (244, 228, 200), plate, border_radius=6)
        pygame.draw.rect(surface, (160, 122, 78), plate, width=1, border_radius=6)
        surface.blit(rendered, rect)

    def _draw_parchment_fallback(
        self, surface: pygame.Surface, map_rect: pygame.Rect
    ) -> None:
        ui.draw_panel(surface, map_rect, C.MAP_SEA, C.BORDER, radius=10)
        for x in range(map_rect.left + 20, map_rect.right, 52):
            pygame.draw.line(
                surface, (29, 39, 51), (x, map_rect.top + 8), (x, map_rect.bottom - 8)
            )
        for y in range(map_rect.top + 20, map_rect.bottom, 52):
            pygame.draw.line(
                surface, (29, 39, 51), (map_rect.left + 8, y), (map_rect.right - 8, y)
            )

    def _draw_map(self, surface: pygame.Surface) -> None:
        map_rect, _side = self._layout()
        parchment = assets.draw_card(
            surface,
            assets.PARCHMENT_MAP,
            map_rect,
            radius=10,
            border=C.BORDER,
            border_width=2,
        )
        previous_clip = surface.get_clip()
        surface.set_clip(map_rect.inflate(-4, -4))
        backdrop_drawn = False
        if not parchment:
            self._draw_parchment_fallback(surface, map_rect)
        else:
            backdrop_drawn = mapview.draw_backdrop(
                surface,
                self._chart_rect(map_rect),
                region_shapes=REGION_SHAPES,
                selected=self.selected,
                land_shapes=LAND_SHAPES,
                land_holes=LAND_HOLES,
            )
            if not backdrop_drawn:
                self._draw_sea(surface, map_rect)

        if backdrop_drawn:
            mapview.draw_neatline(surface, self._chart_rect(map_rect))
        else:
            self._draw_land(surface, map_rect)
            self._draw_terrain(surface, map_rect)
        self._draw_fog(surface, map_rect)
        self._draw_roads(surface, map_rect)
        self._draw_markers(surface, map_rect)
        surface.set_clip(previous_clip)

        self._label_plate(
            surface,
            "КАРТА ЕВРОПЫ · ГРАНИЦЫ ДЕРЖАВ",
            (map_rect.left + 14, map_rect.top + 10),
        )
        self._label_plate(
            surface,
            "ЛКМ — выбор · колесо — масштаб · R — сброс",
            (map_rect.right - 14, map_rect.top + 10),
            anchor="topright",
        )

        # Легенда: до пяти держав в строке, с переносом на вторую строку.
        columns = 5
        rows = max(1, (len(NATION_ORDER) + columns - 1) // columns)
        legend_h = 12 + rows * 20
        legend = pygame.Rect(
            map_rect.left + 14,
            map_rect.bottom - legend_h - 12,
            map_rect.width - 28,
            legend_h,
        )
        ui.draw_panel(surface, legend, (22, 28, 37), C.BORDER, radius=8)
        item_w = max(1, (legend.width - 20) // columns)
        short_font = self.app.fonts.get(10, bold=True)
        for index, key in enumerate(NATION_ORDER):
            nation = NATIONS[key]
            row, column = divmod(index, columns)
            item_x = legend.left + 10 + column * item_w
            item_y = legend.top + 6 + row * 20
            sprite_name = assets.nation_sprite(key, nation.sprite)
            icon_rect = pygame.Rect(item_x, item_y, 16, 16)
            drawn = (
                assets.draw_coat(
                    surface,
                    key,
                    icon_rect,
                    radius=2,
                    filename=nation.coat,
                )
                is not None
            )
            nation_icon = assets.nation_icon(key, nation.icon)
            if not drawn and nation_icon:
                drawn = (
                    assets.draw_icon(
                        surface, nation_icon, icon_rect, color=nation.color
                    )
                    is not None
                )
            if not drawn and sprite_name is not None:
                drawn = assets.draw_gui(surface, sprite_name, icon_rect) is not None
            if not drawn:
                ui.draw_placeholder(
                    surface,
                    self.app.fonts,
                    icon_rect,
                    nation.short[:1],
                    _shade(nation.color, 0.72),
                    9,
                )
            ui.draw_text(
                surface,
                ui.ellipsize(nation.short, short_font, item_w - 24),
                short_font,
                C.TEXT if key == self.selected else C.TEXT_DIM,
                (item_x + 21, item_y + 8),
                anchor="midleft",
            )

    def _draw_side(self, surface: pygame.Surface) -> None:
        _map_rect, side = self._layout()
        ui.draw_panel(surface, side, C.PANEL, C.BORDER, radius=10)
        nation = NATIONS[self.selected]
        x = side.left + 18
        width = side.width - 36

        nation_font, nation_text = ui.fit_text_line(
            nation.name,
            self.app.fonts,
            width,
            preferred_size=23,
            min_size=15,
            bold=True,
        )
        ui.draw_text(
            surface,
            nation_text,
            nation_font,
            C.TEXT,
            (x, side.top + 14),
        )
        ui.draw_text(
            surface,
            "ВАША ДЕРЖАВА" if nation.is_player else "СОСЕДНЯЯ ДЕРЖАВА",
            self.app.fonts.get(10, bold=True),
            C.GOLD if nation.is_player else nation.color,
            (x, side.top + 44),
        )
        ui.draw_text(
            surface,
            nation.ruler.display,
            self.app.fonts.get(12),
            C.TEXT_DIM,
            (x, side.top + 62),
        )

        art = pygame.Rect(x, side.top + 88, width, 138)
        card = assets.draw_card(
            surface,
            assets.PARCHMENT_MAP,
            art,
            radius=8,
            border=_shade(nation.color, 0.9),
            border_width=2,
        )
        if not card:
            ui.draw_placeholder(
                surface,
                self.app.fonts,
                art,
                "ГЕРБ ДЕРЖАВЫ",
                nation.color,
                15,
            )
        else:
            halo = pygame.Surface(art.size, pygame.SRCALPHA)
            halo_center = (art.width // 2, art.height // 2 - 8)
            pygame.draw.circle(halo, (*nation.color, 76), halo_center, 52)
            pygame.draw.circle(
                halo, (*_shade(nation.color, 1.25), 165), halo_center, 52, 2
            )
            surface.blit(halo, art.topleft)
            sprite_name = assets.nation_sprite(
                self.selected, nation.sprite
            ) or "shield_player"
            shield_box = pygame.Rect(
                art.centerx - 48, art.centery - 56, 96, 96
            )
            drawn = (
                assets.draw_coat(
                    surface,
                    self.selected,
                    shield_box.inflate(-4, -18),
                    radius=6,
                    border=(96, 66, 38),
                    filename=nation.coat,
                )
                is not None
            )
            nation_icon = assets.nation_icon(self.selected, nation.icon)
            if not drawn and nation_icon:
                drawn = (
                    assets.draw_icon(
                        surface,
                        nation_icon,
                        shield_box.inflate(-18, -18),
                        color=_shade(nation.color, 0.72),
                    )
                    is not None
                )
            if not drawn and assets.draw_gui(surface, sprite_name, shield_box) is not None:
                drawn = True
            if not drawn:
                ui.draw_placeholder(
                    surface,
                    self.app.fonts,
                    shield_box,
                    "ГЕРБ",
                    nation.color,
                    22,
                )
            caption = "ВАШ ГЕРБ" if nation.is_player else "ГЕРБ ДЕРЖАВЫ"
            ui.draw_text(
                surface,
                caption,
                self.app.fonts.get(10, bold=True),
                (96, 66, 38),
                (art.centerx, art.bottom - 10),
                anchor="midbottom",
            )

        y = art.bottom + 14
        if self.state is not None:
            if self.selected == "player":
                stats = [
                    ("Провинций", str(len(self.state.player_provinces))),
                    (
                        "Население",
                        ui.format_number(self.state.nation_population("player")),
                    ),
                    ("Армия", str(self.state.army_power())),
                    ("Казна", ui.format_number(self.state.metrics.money)),
                ]
            elif self.selected in FOREIGN_NATION_KEYS:
                foreign = self.state.nations.get(self.selected)
                stats = [
                    ("Провинций", str(len(self.state.nation_provinces(self.selected)))),
                    ("Население", ui.format_number(self.state.nation_population(self.selected))),
                    ("Армия", f"{self.state.effective_nation_army(self.selected)}" if foreign else "—"),
                    ("Отношение", foreign.relation_label if foreign else "—"),
                ]
            else:
                stats = []
            value_font = self.app.fonts.get(13, bold=True)
            for label, value in stats:
                ui.draw_text(surface, label, self.app.fonts.get(11), C.TEXT_DIM, (x, y))
                ui.draw_text(
                    surface,
                    ui.ellipsize(value, value_font, width - 110),
                    value_font,
                    C.TEXT,
                    (side.right - 18, y),
                    anchor="topright",
                )
                y += 23

            if self.selected != "player":
                foreign = self.state.nations.get(self.selected)
                if foreign is not None:
                    y += 4
                    ui.draw_text(
                        surface,
                        "Договоры: " + (
                            "торговый пакт"
                            if foreign.trade_pact
                            else "нет"
                        ),
                        self.app.fonts.get(11),
                        C.TEXT_DIM,
                        (x, y),
                    )
                    y += 20
                    ui.draw_text(
                        surface,
                        f"Перемирие: {foreign.truce_turns} х."
                        if foreign.truce_turns
                        else "Перемирия нет",
                        self.app.fonts.get(11),
                        C.TEXT_DIM,
                        (x, y),
                    )
                    y += 20

        y = max(y + 8, side.bottom - 280)
        pygame.draw.line(surface, C.BORDER, (x, y), (side.right - 18, y))
        ui.draw_text(
            surface,
            "ЦЕЛЬ",
            self.app.fonts.get(10, bold=True),
            nation.color,
            (x, y + 10),
        )
        ui.draw_fitted_text(
            surface,
            nation.agenda,
            self.app.fonts,
            C.TEXT_DIM,
            pygame.Rect(x, y + 26, width, 46),
            preferred_size=11,
            min_size=8,
            line_gap=2,
        )

        self.map_btn.draw(surface, self.app.fonts)
        self.nations_btn.draw(surface, self.app.fonts)
        self.diplomacy_btn.draw(surface, self.app.fonts)

    def draw(self, surface: pygame.Surface) -> None:
        self._draw_header(surface)
        if self.state is None:
            ui.draw_text(
                surface,
                "Нет активной партии.",
                self.app.fonts.get(20),
                C.TEXT_DIM,
                (C.WIDTH // 2, C.HEIGHT // 2),
                anchor="center",
            )
            return
        self._draw_map(surface)
        self._draw_side(surface)
