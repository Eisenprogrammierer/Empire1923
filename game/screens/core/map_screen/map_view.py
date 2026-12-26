"""Отрисовка карты провинций: подложка, поселения и военный оверлей.

Выделено из ``game.screens.core.map_screen`` в миксин ``MapScreenMapMixin``:
слои карты, плашки поселений, теги и значки округов.
"""

from __future__ import annotations

import pygame

import game.config as C
from game.campaign.state import Province
from game.mapping import mapview
from game.mapping.map_labels import SettlementPlateLayout
from game.presentation import assets, ui
from game.screens.core.map_screen.base import (
    PROVINCE_ICONS,
    PROVINCE_NEW_ICONS,
    _mix,
    _owner_border,
    _shade,
)
from game.world.mapdata import (
    CAPITAL_ANCHORS,
    LAND_HOLES,
    LAND_SHAPES,
    REGION_SHAPES,
    ROADS,
    SEA_LABELS,
)
from game.world.nations import NATION_ORDER, NATIONS
from game.world.settlements import Settlement


class MapScreenMapMixin:
    """Миксин отрисовки карты и военных округов провинций."""

    def _draw_map(self, surface: pygame.Surface, map_rect: pygame.Rect) -> None:
        parchment = assets.draw_card(
            surface,
            assets.PARCHMENT_MAP,
            map_rect,
            radius=10,
            border=C.BORDER,
            border_width=2,
        )
        if not parchment:
            ui.draw_panel(surface, map_rect, C.MAP_SEA, C.BORDER, radius=10)
        scale, origin = self._map_geometry(map_rect)
        chart = self._chart_rect(map_rect)

        previous_clip = surface.get_clip()
        surface.set_clip(map_rect.inflate(-4, -4))

        selected_province = self._selected()
        selected_owner = (
            selected_province.owner if selected_province is not None else None
        )
        # Основа карты: рисованная подложка из map.json или старая
        # векторная карта как фоллбек, если ассета нет.
        backdrop_drawn = False
        if parchment:
            backdrop_drawn = mapview.draw_backdrop(
                surface,
                chart,
                region_shapes=REGION_SHAPES,
                selected=selected_owner,
                land_shapes=LAND_SHAPES,
                land_holes=LAND_HOLES,
            )
            if not backdrop_drawn:
                mapview.draw_sea(surface, chart, self.app.fonts)
        else:
            inner = map_rect.inflate(-14, -14)
            step = max(40, int(90 * scale))
            for x in range(inner.left, inner.right, step):
                pygame.draw.line(
                    surface, (30, 40, 52), (x, inner.top), (x, inner.bottom), 1
                )
            for y in range(inner.top, inner.bottom, step):
                pygame.draw.line(
                    surface, (30, 40, 52), (inner.left, y), (inner.right, y), 1
                )
        if not backdrop_drawn:
            mapview.draw_land(
                surface,
                chart,
                land_shapes=LAND_SHAPES,
                land_holes=LAND_HOLES,
                region_shapes=REGION_SHAPES,
                tints={key: NATIONS[key].color for key in NATION_ORDER},
                selected=selected_owner,
                order=NATION_ORDER,
            )
            mapview.draw_relief(surface, chart, self.app.fonts)
        if self.state is not None:
            mapview.draw_fog(
                surface,
                chart,
                REGION_SHAPES,
                self.state.fog_by_owner(),
                order=NATION_ORDER,
                land_shapes=LAND_SHAPES,
                land_holes=LAND_HOLES,
            )
        mapview.draw_neatline(surface, chart)
        if parchment and not backdrop_drawn:
            mapview.draw_sea_labels(surface, chart, self.app.fonts, SEA_LABELS)

        centers = {
            key: mapview.point(chart, *CAPITAL_ANCHORS[key])
            for key in NATION_ORDER
            if key in CAPITAL_ANCHORS
        }
        mapview.draw_roads(surface, centers, ROADS, selected=None)
        for center in centers.values():
            pygame.draw.circle(surface, (78, 52, 30), center, 4)
            pygame.draw.circle(surface, (232, 206, 160), center, 2)

        if self.state is None:
            surface.set_clip(previous_clip)
            self._draw_tags(surface, map_rect, parchment)
            return

        plates = self._plate_layout(scale, origin, chart)
        hovered = self._province_at(
            pygame.mouse.get_pos(), plates=plates, chart=chart
        )
        self._hover_key = hovered.key if hovered else None

        settlements = self.visible_settlements()
        marker_clip = map_rect.inflate(-4, -4).inflate(120, 120)
        for settlement in settlements:
            anchor = mapview.point(chart, settlement.nx, settlement.ny)
            if not marker_clip.collidepoint(anchor):
                continue
            plate = plates.get(settlement.key)
            color = _owner_border(settlement.owner)
            if plate is not None and not plate.collidepoint(anchor):
                target = (
                    min(max(anchor[0], plate.left), plate.right),
                    min(max(anchor[1], plate.top), plate.bottom),
                )
                pygame.draw.line(
                    surface,
                    (132, 100, 64) if parchment else (150, 160, 178),
                    anchor,
                    target,
                    1,
                )
            radius = {
                "capital": 5,
                "regional": 4,
                "city": 3,
                "village": 2,
            }.get(settlement.tier, 2)
            if (
                selected_province is not None
                and settlement.province_key == selected_province.key
            ):
                ring = (248, 216, 132) if parchment else C.GOLD
                pygame.draw.circle(surface, ring, anchor, radius + 3, 1)
            pygame.draw.circle(surface, (64, 44, 26), anchor, radius + 1)
            pygame.draw.circle(surface, color, anchor, radius)

        self._draw_military_overlay(
            surface, map_rect, scale, origin, parchment
        )
        for settlement in settlements:
            plate = plates.get(settlement.key)
            if plate is not None:
                self._draw_settlement_plate(
                    surface, settlement, plate, parchment
                )

        surface.set_clip(previous_clip)
        self._draw_tags(surface, map_rect, parchment)

    def _military_formations_by_district(self) -> dict[str, list]:
        """Корневые подразделения по военным округам (один округ — провинция)."""

        if self.state is None:
            return {}
        groups: dict[str, list] = {}
        for formation in self.state.formations:
            if formation.parent_id:
                continue
            groups.setdefault(formation.district, []).append(formation)
        for items in groups.values():
            items.sort(key=lambda item: item.id)
        return groups

    def _draw_military_overlay(
        self,
        surface: pygame.Surface,
        map_rect: pygame.Rect,
        scale: float,
        origin: tuple[int, int],
        parchment: bool,
    ) -> None:
        """Рисует военные округа и расположенные в них подразделения.

        Один округ совпадает с провинцией, поэтому у каждой провинции есть
        значок округа со счётчиком подразделений и подписи формирований.
        Подложка и плашки поселений остаются читаемыми: слой рисуется под
        плашками поселений и обрезается границами карты.
        """

        if self.state is None:
            return
        groups = self._military_formations_by_district()
        count_font = self.app.fonts.get(8, bold=True)
        name_font = self.app.fonts.get(9, bold=True)
        bounds = map_rect.inflate(-4, -4)
        for province in self.state.provinces:
            rect = self._province_rect(province, scale, origin)
            if not rect.colliderect(map_rect.inflate(140, 110)):
                continue
            owner_color = _owner_border(province.owner)
            formations = groups.get(province.key, [])
            count_text = str(len(formations))
            badge_w = 18 + (count_font.size(count_text)[0] + 4 if formations else 0)
            badge_h = 16
            bx = max(
                bounds.left + 2,
                min(bounds.right - badge_w - 2, rect.left + 2),
            )
            by = max(
                bounds.top + 2,
                min(bounds.bottom - badge_h - 2, rect.top + 2),
            )
            badge = pygame.Rect(bx, by, badge_w, badge_h)
            if parchment:
                fill = _mix(owner_color, (246, 232, 206), 0.72)
                border = _shade(owner_color, 0.72)
                text_color = (42, 28, 16)
            else:
                fill = _mix(owner_color, (24, 29, 38), 0.7)
                border = _shade(owner_color, 0.85)
                text_color = C.TEXT
            pygame.draw.rect(surface, fill, badge, border_radius=4)
            pygame.draw.rect(surface, border, badge, width=1, border_radius=4)
            icon_box = pygame.Rect(badge.left + 2, badge.top + 2, 12, 12)
            icon_color = (120, 82, 40) if parchment else C.GOLD
            if assets.draw_icon(
                surface, "skoll/pickelhaube", icon_box, color=icon_color
            ) is None:
                pygame.draw.rect(surface, icon_color, icon_box, width=1)
            if formations:
                ui.draw_text(
                    surface,
                    count_text,
                    count_font,
                    text_color,
                    (icon_box.right + 3, badge.centery),
                    anchor="midleft",
                )
            max_chip_w = max(78, min(190, bounds.right - bx - 4))
            visible = formations[:2]
            for index, formation in enumerate(visible):
                top = badge.bottom + 2 + index * (name_font.get_height() + 1)
                if top + name_font.get_height() > bounds.bottom:
                    break
                label = formation.name
                if index == len(visible) - 1 and len(formations) > len(visible):
                    label = f"{label} +{len(formations) - len(visible)}"
                label = ui.ellipsize(label, name_font, max_chip_w - 10)
                width = min(
                    max_chip_w,
                    name_font.size(label)[0] + 10,
                )
                chip = pygame.Rect(bx, top, width, name_font.get_height() + 1)
                if formation.owner == "player":
                    chip_fill = (
                        (70, 56, 34)
                        if parchment
                        else (48, 44, 34)
                    )
                    chip_border = (198, 156, 84) if parchment else C.GOLD
                else:
                    chip_fill = (
                        (78, 44, 40)
                        if parchment
                        else (48, 30, 34)
                    )
                    chip_border = _shade(owner_color, 0.8)
                pygame.draw.rect(
                    surface, chip_fill, chip, border_radius=3
                )
                pygame.draw.rect(
                    surface, chip_border, chip, width=1, border_radius=3
                )
                ui.draw_text(
                    surface,
                    label,
                    name_font,
                    (246, 230, 202) if parchment else C.TEXT,
                    (chip.left + 5, chip.centery),
                    anchor="midleft",
                )

    def _plate_layout(
        self, scale: float, origin: tuple[int, int], chart: pygame.Rect
    ) -> dict[str, pygame.Rect]:
        """Раскладывает подписи видимых поселений без наложений."""

        if self.state is None:
            return {}
        _ = scale, origin
        map_rect, _log, _side = self._layout()
        bounds = chart.clip(map_rect.inflate(-8, -8))
        layout = SettlementPlateLayout(
            self.app.fonts,
            sea_labels=SEA_LABELS,
            compass=(0.065, 0.60),
            map_rect=map_rect,
        )
        return layout.layout(
            self.visible_settlements(),
            chart=chart,
            bounds=bounds,
            selected_key=self.selected_key,
            style_for=self._plate_style,
        )

    def _draw_settlement_plate(
        self,
        surface: pygame.Surface,
        settlement: Settlement,
        plate: pygame.Rect,
        parchment: bool,
    ) -> None:
        if self.state is None:
            return
        province = self.state.get_province(settlement.province_key)
        if province is None:
            return
        selected = settlement.key == self.selected_key
        hovered = settlement.key == self._hover_key
        owner_color = _owner_border(settlement.owner)
        style = self._plate_style(settlement.tier)

        if parchment:
            mix_ratio = {
                "capital": 0.78,
                "regional": 0.82,
                "city": 0.86,
                "village": 0.90,
            }.get(settlement.tier, 0.86)
            fill = _mix(owner_color, (245, 230, 202), mix_ratio)
            shadow = _mix(owner_color, (140, 106, 70), 0.55)
            text_color = (46, 30, 16)
        else:
            mix_ratio = {
                "capital": 0.72,
                "regional": 0.76,
                "city": 0.80,
                "village": 0.84,
            }.get(settlement.tier, 0.80)
            fill = _mix(owner_color, (24, 29, 38), mix_ratio)
            shadow = (10, 12, 16)
            text_color = C.TEXT

        rendered = style.font.render(settlement.name, True, text_color)
        radius = min(9, plate.height // 2)
        pygame.draw.rect(surface, shadow, plate.move(2, 2), border_radius=radius)
        pygame.draw.rect(surface, fill, plate, border_radius=radius)

        if selected:
            border = (166, 116, 38) if parchment else C.GOLD
            width = 3
            pygame.draw.rect(
                surface,
                (238, 206, 126),
                plate.inflate(4, 4),
                width=1,
                border_radius=radius + 2,
            )
        elif hovered:
            border = (98, 68, 40) if parchment else (208, 200, 172)
            width = 2
        else:
            border = _shade(owner_color, 0.62) if parchment else owner_color
            width = 2 if settlement.tier in ("capital", "regional") else 1
        pygame.draw.rect(surface, border, plate, width=width, border_radius=radius)

        icon_side = max(6, min(style.icon_size, plate.height - 6))
        icon_box = pygame.Rect(
            plate.left + 4,
            plate.centery - icon_side // 2,
            icon_side,
            icon_side,
        )
        new_icon = PROVINCE_NEW_ICONS.get(province.terrain)
        drawn = (
            assets.draw_icon(surface, new_icon, icon_box, color=text_color)
            if new_icon
            else None
        )
        if drawn is None:
            icon_name = PROVINCE_ICONS.get(province.terrain)
            if icon_name:
                ui.draw_tile_or_placeholder(
                    surface,
                    self.app.fonts,
                    icon_name,
                    icon_box,
                    label="?",
                    color=text_color,
                    font_size=6,
                )
        surface.blit(
            rendered,
            rendered.get_rect(midleft=(icon_box.right + 3, plate.centery)),
        )

    def _draw_province_plate(
        self,
        surface: pygame.Surface,
        province: Province,
        plate: pygame.Rect,
        parchment: bool,
    ) -> None:
        if self.state is None:
            return
        settlement = None
        for item in self._all_settlements():
            if item.key == province.key:
                settlement = item
                break
        if settlement is None:
            settlement = Settlement(
                key=province.key,
                name=province.name,
                tier=province.tier,
                owner=province.owner,
                province_key=province.key,
                nx=0.0,
                ny=0.0,
            )
        self._draw_settlement_plate(surface, settlement, plate, parchment)

    def _draw_tags(
        self, surface: pygame.Surface, map_rect: pygame.Rect, parchment: bool
    ) -> None:
        self._tag(
            surface,
            "ПРОВИНЦИИ · ФРОНТЫ И ТЫЛ",
            (map_rect.left + 28, map_rect.top + 24),
            parchment,
        )
        self._tag(
            surface,
            "ЛКМ — выбор · колесо — масштаб · R — сброс",
            (map_rect.right - 28, map_rect.top + 24),
            parchment,
            anchor="topright",
        )

    def _tag(
        self,
        surface: pygame.Surface,
        text: str,
        pos: tuple[int, int],
        parchment: bool,
        anchor: str = "topleft",
    ) -> None:
        font = self.app.fonts.get(11, bold=True)
        if parchment:
            rendered = font.render(text, True, (86, 58, 34))
            rect = rendered.get_rect(**{anchor: pos})
            plate = rect.inflate(14, 6)
            setattr(plate, anchor, getattr(rect, anchor))
            pygame.draw.rect(surface, (244, 228, 200), plate, border_radius=6)
            pygame.draw.rect(
                surface, (160, 122, 78), plate, width=1, border_radius=6
            )
            surface.blit(rendered, rect)
        else:
            rendered = font.render(text, True, C.TEXT_DIM)
            rect = rendered.get_rect(**{anchor: pos})
            plate = rect.inflate(14, 6)
            setattr(plate, anchor, getattr(rect, anchor))
            pygame.draw.rect(surface, (22, 28, 37), plate, border_radius=6)
            pygame.draw.rect(surface, C.BORDER, plate, width=1, border_radius=6)
            surface.blit(rendered, rect)
