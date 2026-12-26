"""Боковая панель, хроника и общая отрисовка экрана провинций.

Выделено из ``game.screens.core.map_screen`` в миксин ``MapScreenSideMixin``:
сведения о выбранной провинции, прогноз, памятка и хроника.
"""

from __future__ import annotations

import pygame

import game.config as C
from game.campaign.state import TERRAIN_FLAVOR
from game.presentation import assets, ui
from game.screens.core.map_screen.base import TERRAIN_ILLUSTRATIONS
from game.world.nations import NATIONS


class MapScreenSideMixin:
    """Миксин боковой панели, хроники и сборки кадра карты."""

    def _draw_side(self, surface: pygame.Surface, side: pygame.Rect) -> None:
        ui.draw_panel(surface, side, C.PANEL, C.BORDER, radius=10)
        x = side.left + 16
        width = side.width - 32
        y = side.top + 14
        ui.SectionTitle.draw(
            surface,
            self.app.fonts,
            (x, y),
            "Провинция",
            width,
            icon="delapouite/village",
        )
        y += 30

        province = self._selected()
        if province is None:
            ui.draw_text(
                surface,
                "Выберите провинцию на карте.",
                self.app.fonts.get(15),
                C.TEXT_DIM,
                (x, y + 8),
            )
            self.end_turn_btn.draw(surface, self.app.fonts)
            return

        name_font, name_text = ui.fit_text_line(
            province.name,
            self.app.fonts,
            width,
            preferred_size=23,
            min_size=15,
            bold=True,
        )
        ui.draw_text(
            surface,
            name_text,
            name_font,
            C.TEXT,
            (x, y),
        )
        y += 31
        owner_line = f"{province.owner_label} · {province.terrain_label}"
        if province.is_building:
            owner_line += f" · стройка {province.build_turns_left} х."
        if not province.is_player:
            foreign = self.state.nations.get(province.owner)
            if foreign is not None:
                owner_line += f" · {foreign.relation_label}"
        owner_font, owner_text = ui.fit_text_line(
            owner_line,
            self.app.fonts,
            width,
            preferred_size=13,
            min_size=9,
        )
        ui.draw_text(
            surface,
            owner_text,
            owner_font,
            C.GOLD if province.is_player else C.TEXT_DIM,
            (x, y),
        )
        y += 25

        art = pygame.Rect(x, y, width, 104)
        card = assets.draw_card(
            surface,
            assets.PAPER_BACKGROUND,
            art,
            radius=8,
            tint=(240, 224, 196),
            border=(146, 110, 64),
            border_width=1,
        )
        if not card:
            ui.draw_placeholder(
                surface,
                self.app.fonts,
                art,
                "ВИД ПРОВИНЦИИ",
                C.TEXT_DIM,
                15,
            )
        else:
            main_sprite, extra_sprite = TERRAIN_ILLUSTRATIONS.get(
                province.terrain, ("hills", "oak")
            )
            if extra_sprite:
                extra_box = pygame.Rect(art.left + 6, art.top + 8, 58, 44)
                if assets.draw_tile(surface, extra_sprite, extra_box) is None:
                    ui.draw_placeholder(
                        surface,
                        self.app.fonts,
                        extra_box,
                        "Рельеф",
                        (96, 66, 38),
                        8,
                    )
            main_box = pygame.Rect(
                art.left + 52, art.top + 4, art.width - 60, art.height - 8
            )
            if assets.draw_tile(surface, main_sprite, main_box) is None:
                ui.draw_placeholder(
                    surface,
                    self.app.fonts,
                    main_box,
                    "РЕЛЬЕФ",
                    (96, 66, 38),
                    14,
                )
        y = art.bottom + 14

        if province.is_player:
            stats = [
                ("Население", ui.format_number(province.population)),
                ("Доход", f"{province.income} золота/ход"),
                ("Развитие", f"уровень {province.development}"),
                (
                    f"Налог при ставке {round(self.state.tax_rate * 100)}%",
                    f"+{province.tax_income(self.state.tax_rate)} золота",
                ),
            ]
        else:
            foreign = self.state.nations.get(province.owner)
            stats = [
                ("Население", ui.format_number(province.population)),
                ("Доход", f"{province.income} золота/ход"),
                ("Развитие", f"уровень {province.development}"),
                ("Армия соседа", f"{self.state.effective_nation_army(province.owner)} силы" if foreign else "неизвестно"),
            ]
        value_font = self.app.fonts.get(14, bold=True)
        label_font = self.app.fonts.get(13)
        for label, value in stats:
            ui.draw_text(surface, label, label_font, C.TEXT_DIM, (x, y))
            ui.draw_text(
                surface,
                value,
                value_font,
                C.TEXT,
                (side.right - 16, y),
                anchor="topright",
            )
            y += 25

        y += 4
        pygame.draw.line(surface, C.BORDER, (x, y), (side.right - 16, y))
        y += 10
        flavor = TERRAIN_FLAVOR.get(province.terrain, "Земля ждёт своего часа.")
        if not province.is_player:
            nation = NATIONS.get(province.owner)
            if nation is not None:
                flavor = f"{nation.ruler.display}. {nation.agenda}"
            else:
                flavor = "Земля вне вашей власти. Пока."
        ui.draw_fitted_text(
            surface,
            flavor,
            self.app.fonts,
            C.TEXT_DIM,
            pygame.Rect(x, y, width, 58),
            preferred_size=12,
            min_size=8,
            line_gap=3,
        )

        memo_y = y + 76
        ui.SectionTitle.draw(
            surface,
            self.app.fonts,
            (x, memo_y),
            "Памятка",
            width,
            font_size=13,
            icon="delapouite/tower-flag",
        )
        memo = (
            "Доклады читаются в начале хода.",
            "После карты — совещание.",
            "Решения выполняются на экране «Решения».",
            "Налоги собираются при завершении хода.",
        )
        memo_font = self.app.fonts.get(11)
        memo_line = memo_y + 24
        for text in memo:
            ui.draw_text(
                surface,
                ui.ellipsize("· " + text, memo_font, width),
                memo_font,
                C.TEXT_FAINT,
                (x, memo_line),
            )
            memo_line += 18

        # Нижний блок: прогноз, уведомление, кнопки
        forecast_y = side.bottom - 210
        ui.draw_text(
            surface,
            f"Налоги: +{self.state.tax_income_preview()} · "
            f"Расходы: −{self.state.total_expenses()}",
            self.app.fonts.get(12),
            C.TEXT_DIM,
            (x, forecast_y),
        )
        ui.draw_text(
            surface,
            f"Мана: +{self.state.mana_regen()} за ход · "
            f"Люди: {ui.format_number(self.state.metrics.total_manpower)}",
            self.app.fonts.get(12),
            C.TEXT_DIM,
            (x, forecast_y + 18),
        )

        notice = self.current_notice()
        if notice:
            text, color = notice
            ui.draw_wrapped(
                surface,
                text,
                self.app.fonts.get(12),
                color,
                pygame.Rect(x, side.bottom - 158, width, 38),
                line_gap=2,
            )

        self.develop_btn.draw(surface, self.app.fonts)
        self.end_turn_btn.draw(surface, self.app.fonts)

    def _draw_log(self, surface: pygame.Surface, log_rect: pygame.Rect) -> None:
        ui.draw_panel(surface, log_rect, C.PANEL, C.BORDER, radius=10)
        ui.SectionTitle.draw(
            surface,
            self.app.fonts,
            (log_rect.left + 16, log_rect.top + 12),
            "Хроника",
            log_rect.width - 32,
            icon="lorc/tattered-banner",
        )
        if self.state is None:
            return
        font = self.app.fonts.get(13)
        y = log_rect.top + 42
        line_height = 23
        visible = max(1, (log_rect.height - 52) // line_height)
        entries = self.state.log[-visible:]
        for index, entry in enumerate(entries):
            newest = index == len(entries) - 1
            color = C.TEXT if newest else C.TEXT_DIM
            prefix = "› " if newest else "· "
            text = ui.ellipsize(
                prefix + entry, font, log_rect.width - 32
            )
            ui.draw_text(surface, text, font, color, (log_rect.left + 16, y))
            y += line_height

    def draw(self, surface: pygame.Surface) -> None:
        map_rect, log_rect, side = self._layout()
        self._draw_map(surface, map_rect)
        self._draw_side(surface, side)
        self._draw_log(surface, log_rect)
