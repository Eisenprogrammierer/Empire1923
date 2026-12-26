"""Экран держав: карточки игрока и соседей, их правители и состояние."""

from __future__ import annotations

import pygame

import game.config as C
from game.agents.diplomacy import pact_summary
from game.presentation import assets, ui
from game.screens.core.base import Screen
from game.world.nations import NATION_ORDER, NATIONS

CARD_HEIGHT = 300


class NationsScreen(Screen):
    """Карточки держав: правитель, столица, повестка и профиль."""

    title = "Державы"

    def __init__(self, app) -> None:
        super().__init__(app)
        self.scroll = 0

    def _max_scroll(self) -> int:
        content = self.content_rect()
        rows = (len(NATION_ORDER) + 1) // 2
        gap = C.PANEL_GAP
        total = rows * CARD_HEIGHT + max(0, rows - 1) * gap
        return max(0, total - content.height)

    def _cards(self) -> list[tuple[str, pygame.Rect]]:
        content = self.content_rect()
        gap = C.PANEL_GAP
        width = (content.width - gap) // 2
        height = CARD_HEIGHT
        cards: list[tuple[str, pygame.Rect]] = []
        for index, key in enumerate(NATION_ORDER):
            row, column = divmod(index, 2)
            cards.append(
                (
                    key,
                    pygame.Rect(
                        content.x + column * (width + gap),
                        content.y + row * (height + gap) - self.scroll,
                        width,
                        height,
                    ),
                )
            )
        return cards

    def on_enter(self) -> None:
        self.scroll = max(0, min(self._max_scroll(), self.scroll))

    def on_new_game(self) -> None:
        self.scroll = 0
        self.notice = ""

    def handle_event(self, event: pygame.event.Event) -> None:
        if event.type == pygame.MOUSEWHEEL:
            self.scroll = max(
                0, min(self._max_scroll(), self.scroll - int(event.y) * 56)
            )

    def _description_rect(self, rect: pygame.Rect) -> pygame.Rect:
        """Область описания державы в карточке."""

        return pygame.Rect(rect.left + 22, rect.top + 62, rect.width - 44 - 64, 44)

    def _agenda_rect(self, rect: pygame.Rect) -> pygame.Rect:
        """Область цели державы внизу карточки."""

        return pygame.Rect(rect.left + 22, rect.bottom - 44, rect.width - 44, 34)

    def _stats(self, key: str) -> list[tuple[str, str]]:
        if self.state is None:
            return []
        nation = NATIONS[key]
        if nation.is_player:
            population = sum(
                province.population for province in self.state.player_provinces
            )
            return [
                ("Провинций", str(len(self.state.player_provinces))),
                ("Население", ui.format_number(population)),
                ("Доход", f"+{self.state.tax_income_preview()}"),
                ("Армия", str(self.state.army_power())),
                ("Казна", ui.format_number(self.state.metrics.money)),
                ("Резерв", ui.format_number(self.state.metrics.total_manpower)),
            ]
        foreign = self.state.nations.get(key)
        if foreign is None:
            return []
        return [
            ("Провинций", str(len(self.state.nation_provinces(key)))),
            ("Население", ui.format_number(self.state.nation_population(key))),
            ("Доход", f"+{self.state.nation_income(key)}"),
            ("Армия", f"{self.state.effective_nation_army(key)} силы"),
            ("Казна", ui.format_number(foreign.money)),
            ("Стабильность", f"{round(foreign.stability)} / 100"),
        ]

    def _draw_card(self, surface: pygame.Surface, key: str, rect: pygame.Rect) -> None:
        nation = NATIONS[key]
        x = rect.left + 22
        width = rect.width - 44
        ui.draw_panel(surface, rect, C.PANEL, nation.color, radius=12, width=2)
        pygame.draw.rect(
            surface,
            nation.color,
            pygame.Rect(rect.left + 10, rect.top + 14, 5, 38),
            border_radius=3,
        )

        name_font, name_text = ui.fit_text_line(
            nation.name,
            self.app.fonts,
            width - 100,
            preferred_size=21,
            min_size=14,
            bold=True,
        )
        ui.draw_text(
            surface,
            name_text,
            name_font,
            C.TEXT,
            (x, rect.top + 12),
        )
        badge = "ВАША ДЕРЖАВА" if nation.is_player else "ИИ · ШТАБ"
        ui.draw_text(
            surface,
            badge,
            self.app.fonts.get(10, bold=True),
            C.GOLD if nation.is_player else C.TEXT_FAINT,
            (rect.right - 18, rect.top + 18),
            anchor="topright",
        )
        ruler_font, ruler_text = ui.fit_text_line(
            nation.ruler.display,
            self.app.fonts,
            width - 72,
            preferred_size=12,
            min_size=8,
        )
        ui.draw_text(
            surface,
            ruler_text,
            ruler_font,
            nation.color if not nation.is_player else C.GOLD,
            (x, rect.top + 42),
        )

        emblem_box = pygame.Rect(rect.right - 78, rect.top + 48, 58, 42)
        emblem_drawn = (
            assets.draw_coat(
                surface,
                key,
                emblem_box,
                radius=4,
                border=nation.color,
                filename=nation.coat,
            )
            is not None
        )
        nation_icon = assets.nation_icon(key, nation.icon)
        if not emblem_drawn and nation_icon:
            emblem_drawn = (
                assets.draw_icon(
                    surface, nation_icon, emblem_box, color=nation.color
                )
                is not None
            )
        if not emblem_drawn:
            sprite_name = assets.nation_sprite(key, nation.sprite)
            if sprite_name and assets.draw_gui(surface, sprite_name, emblem_box) is not None:
                emblem_drawn = True
        if not emblem_drawn:
            ui.draw_placeholder(
                surface,
                self.app.fonts,
                emblem_box,
                nation.short[:1],
                nation.color,
                16,
            )

        ui.draw_fitted_text(
            surface,
            nation.description,
            self.app.fonts,
            C.TEXT_DIM,
            self._description_rect(rect),
            preferred_size=11,
            min_size=8,
            line_gap=1,
        )

        pygame.draw.line(
            surface, C.BORDER, (x, rect.top + 110), (rect.right - 22, rect.top + 110)
        )

        stats = self._stats(key)
        cell_width = (width - 10) // 2
        label_font = self.app.fonts.get(10)
        value_font = self.app.fonts.get(13, bold=True)
        for index, (label, value) in enumerate(stats):
            column, row = index % 2, index // 2
            cell_x = x + column * (cell_width + 10)
            cell_y = rect.top + 120 + row * 25
            ui.draw_text(surface, label, label_font, C.TEXT_FAINT, (cell_x, cell_y + 2))
            ui.draw_text(
                surface,
                ui.ellipsize(value, value_font, cell_width - 90),
                value_font,
                C.TEXT,
                (cell_x + cell_width, cell_y),
                anchor="topright",
            )

        if self.state is not None and not nation.is_player:
            foreign = self.state.nations.get(key)
            if foreign is not None:
                last = foreign.last_action.rstrip(".") or "пока выжидает"
                pacts = pact_summary(foreign)
                line = f"Отношение: {foreign.relation_label} · Последнее: {last}"
                if pacts != "договоров нет":
                    line = f"Договоры: {pacts} · " + line
                ui.draw_text(
                    surface,
                    ui.ellipsize(line, self.app.fonts.get(10), width),
                    self.app.fonts.get(10),
                    C.TEXT_DIM,
                    (x, rect.bottom - 92),
                )
        elif self.state is not None:
            ui.draw_text(
                surface,
                f"Ход {self.state.turn} · {self.state.date_label}",
                self.app.fonts.get(10),
                C.TEXT_DIM,
                (x, rect.bottom - 92),
            )

        pygame.draw.line(
            surface, C.BORDER, (x, rect.bottom - 72), (rect.right - 22, rect.bottom - 72)
        )
        ui.draw_text(
            surface,
            "ЦЕЛЬ",
            self.app.fonts.get(10, bold=True),
            nation.color,
            (x, rect.bottom - 62),
        )
        ui.draw_fitted_text(
            surface,
            nation.agenda,
            self.app.fonts,
            C.TEXT_DIM,
            self._agenda_rect(rect),
            preferred_size=11,
            min_size=8,
            line_gap=1,
        )

    def draw(self, surface: pygame.Surface) -> None:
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
        content = self.content_rect()
        previous_clip = surface.get_clip()
        surface.set_clip(content)
        try:
            for key, rect in self._cards():
                if rect.bottom < content.top or rect.top > content.bottom:
                    continue
                self._draw_card(surface, key, rect)
        finally:
            surface.set_clip(previous_clip)
        max_scroll = self._max_scroll()
        if max_scroll > 0:
            bar = pygame.Rect(content.right - 5, content.top + 4, 4, content.height - 8)
            pygame.draw.rect(surface, C.BORDER, bar, border_radius=2)
            thumb_h = max(36, int(bar.height * content.height / (content.height + max_scroll)))
            thumb_y = bar.top + int((bar.height - thumb_h) * self.scroll / max_scroll)
            pygame.draw.rect(
                surface, C.GOLD_DARK, pygame.Rect(bar.x, thumb_y, bar.width, thumb_h), border_radius=2
            )
