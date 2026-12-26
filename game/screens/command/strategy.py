"""Экран оперативно-стратегического планирования (штаб)."""

from __future__ import annotations

import pygame

import game.config as C
from game.agents.diplomacy import pact_summary
from game.campaign.state import STRATEGY_KEYS
from game.politics.strategy import (
    allocate,
    cost_text,
    detail_for,
    effect_text,
    icon_for,
    label_for,
    reset_strategy_orders,
    set_target,
)
from game.presentation import assets, ui
from game.screens.core.base import Screen
from game.world.nations import FOREIGN_NATION_KEYS, NATIONS

ROW_HEIGHT = 90
ROW_GAP = 10


class StrategyScreen(Screen):
    """Приказы штаба: платное включение и отмена направлений."""

    title = "Штаб"

    def __init__(self, app) -> None:
        super().__init__(app)
        self.scroll = 0
        self.left, self.right = self._layout()
        self.rows_viewport = pygame.Rect(
            self.left.left + 14,
            self.left.top + 54,
            self.left.width - 28,
            max(0, self.left.bottom - 66 - (self.left.top + 54)),
        )
        self.reset_btn = ui.Button(
            (self.left.left + 14, self.left.bottom - 52, 190, 40),
            "Сбросить",
            self._reset,
            font_size=14,
            icon="lorc/lever",
        )
        self.decisions_btn = ui.Button(
            (self.left.right - 260, self.left.bottom - 52, 246, 40),
            "К решениям →",
            lambda: self.app.go("decisions"),
            accent=True,
            font_size=15,
            icon="delapouite/tower-flag",
        )

    def _layout(self) -> tuple[pygame.Rect, pygame.Rect]:
        content = self.content_rect()
        top = content.top + 62
        height = content.height - 76
        right_w = 344
        left = pygame.Rect(
            content.left + 12,
            top,
            content.width - right_w - 38,
            height,
        )
        right = pygame.Rect(left.right + 14, top, right_w, height)
        return left, right

    # --------------------------------------------------------------- разметка

    def _row_rects(self) -> list[tuple[str, pygame.Rect, pygame.Rect, pygame.Rect]]:
        result: list[tuple[str, pygame.Rect, pygame.Rect, pygame.Rect]] = []
        for index, key in enumerate(STRATEGY_KEYS):
            row = pygame.Rect(
                self.rows_viewport.left,
                self.rows_viewport.top
                + index * (ROW_HEIGHT + ROW_GAP)
                - int(self.scroll),
                self.rows_viewport.width,
                ROW_HEIGHT,
            )
            toggle = pygame.Rect(row.right - 146, row.top + 14, 132, 34)
            # Два последних элемента сохранены для единого индекса кнопки строки.
            result.append((key, row, toggle, toggle))
        return result

    def _content_height(self) -> int:
        if not STRATEGY_KEYS:
            return 0
        return len(STRATEGY_KEYS) * ROW_HEIGHT + (len(STRATEGY_KEYS) - 1) * ROW_GAP

    def _max_scroll(self) -> int:
        return max(0, self._content_height() - self.rows_viewport.height)

    def _target_rects(self) -> list[tuple[str, pygame.Rect]]:
        x = self.right.left + 18
        width = self.right.width - 36
        top = self.right.top + 64
        result: list[tuple[str, pygame.Rect]] = []
        for index, key in enumerate(FOREIGN_NATION_KEYS):
            result.append(
                (
                    key,
                    pygame.Rect(x, top + index * 28, width, 26),
                )
            )
        return result

    # --------------------------------------------------------------- события

    def on_enter(self) -> None:
        self.scroll = max(0, min(self._max_scroll(), self.scroll))

    def on_new_game(self) -> None:
        self.scroll = 0
        self.notice = ""

    def handle_event(self, event: pygame.event.Event) -> None:
        if event.type == pygame.MOUSEWHEEL:
            if self.left.collidepoint(pygame.mouse.get_pos()):
                self.scroll = max(
                    0,
                    min(
                        self._max_scroll(),
                        self.scroll - int(event.y) * 72,
                    ),
                )
            return
        if self.handle_buttons(event, (self.reset_btn, self.decisions_btn)):
            return
        if event.type != pygame.MOUSEBUTTONDOWN or event.button != 1:
            return
        if self.rows_viewport.collidepoint(event.pos):
            for key, row, first, second in self._row_rects():
                if not row.colliderect(self.rows_viewport):
                    continue
                if first.collidepoint(event.pos) or second.collidepoint(event.pos):
                    self._toggle(key)
                    return
        for key, rect in self._target_rects():
            if rect.collidepoint(event.pos):
                self._choose_target(key)
                return

    def _toggle(self, key: str) -> None:
        if self.state is None:
            return
        active = bool(self.state.strategy.get(key, 0))
        ok, message = allocate(self.state, key, -1 if active else 1)
        self.notify(message, error=not ok)

    def _choose_target(self, key: str) -> None:
        if self.state is None:
            return
        ok, message = set_target(self.state, key)
        if not ok:
            self.notify(message, error=True)

    def _reset(self) -> None:
        if self.state is None:
            return
        # Отмена до конца хода возвращает уплаченное за приказы.
        for key in STRATEGY_KEYS:
            if self.state.strategy.get(key, 0):
                allocate(self.state, key, -1)
        reset_strategy_orders(self.state)
        self.notice = ""

    # -------------------------------------------------------------- обновл.

    def update(self, dt: float) -> None:
        self.scroll = max(0, min(self._max_scroll(), self.scroll))
        has_state = self.state is not None
        self.reset_btn.enabled = has_state
        self.decisions_btn.enabled = has_state

    # ------------------------------------------------------------- отрисовка

    def _draw_header(self, surface: pygame.Surface) -> None:
        content = self.content_rect()
        ui.draw_text(
            surface,
            "Оперативно-стратегическое планирование",
            self.app.fonts.get(24, bold=True),
            C.GOLD,
            (content.left + 16, content.top + 8),
        )
        subtitle = (
            "Штаб · приказы платные и исполняются до действий соседей · "
            "колесо мыши — прокрутка"
        )
        if self.state is not None:
            subtitle = (
                f"Ход {self.state.turn} · {self.state.date_label} · {subtitle}"
            )
        ui.draw_text(
            surface,
            ui.ellipsize(subtitle, self.app.fonts.get(12), content.width - 40),
            self.app.fonts.get(12),
            C.TEXT_DIM,
            (content.left + 16, content.top + 40),
        )

    def _draw_row(
        self,
        surface: pygame.Surface,
        key: str,
        row: pygame.Rect,
        toggle: pygame.Rect,
    ) -> None:
        if self.state is None:
            return
        active = bool(self.state.strategy.get(key, 0))
        fill = C.PANEL_ALT if active else C.PANEL
        border = C.GOLD_DARK if active else C.BORDER
        ui.draw_panel(surface, row, fill, border, radius=9)

        text_x = row.left + 14
        strategy_icon = assets.strategy_icon(key, icon_for(key))
        if strategy_icon:
            icon_rect = assets.draw_icon(
                surface,
                strategy_icon,
                pygame.Rect(row.left + 12, row.top + 12, 26, 26),
                color=C.GOLD if active else C.TEXT_DIM,
            )
            if icon_rect is not None:
                text_x = icon_rect.right + 8
        ui.draw_text(
            surface,
            label_for(key),
            self.app.fonts.get(17, bold=True),
            C.TEXT,
            (text_x, row.top + 10),
        )
        ui.draw_text(
            surface,
            effect_text(self.state, key),
            self.app.fonts.get(11, bold=True),
            C.GOLD if active else C.TEXT_FAINT,
            (text_x, row.top + 32),
        )
        ui.draw_fitted_text(
            surface,
            detail_for(key),
            self.app.fonts,
            C.TEXT_DIM,
            pygame.Rect(
                text_x,
                row.top + 50,
                row.right - 186 - text_x,
                row.height - 56,
            ),
            preferred_size=10,
            min_size=8,
            line_gap=1,
        )
        ui.draw_text(
            surface,
            cost_text(key),
            self.app.fonts.get(11, bold=True),
            C.GOLD if not active else C.TEXT_DIM,
            (row.right - 14, row.top + 54),
            anchor="topright",
        )

        hovered = toggle.collidepoint(pygame.mouse.get_pos())
        ui.draw_panel(
            surface,
            toggle,
            C.GOLD_DARK if active else (C.PANEL_HOVER if hovered else C.PANEL_ALT),
            C.GOLD if active else (C.GOLD_DARK if hovered else C.BORDER),
            radius=7,
        )
        button_font, button_label = ui.fit_text_line(
            "Отменить" if active else "Приказ",
            self.app.fonts,
            toggle.width - 16,
            preferred_size=14,
            min_size=10,
            bold=True,
        )
        ui.draw_text(
            surface,
            button_label,
            button_font,
            C.TEXT,
            toggle.center,
            anchor="center",
        )

    def _draw_left(self, surface: pygame.Surface) -> None:
        ui.draw_panel(surface, self.left, C.PANEL, C.BORDER, radius=10)
        ui.SectionTitle.draw(
            surface,
            self.app.fonts,
            (self.left.left + 14, self.left.top + 4),
            "Приказы штаба",
            self.left.width - 28,
            font_size=14,
            icon="lord-berandas/diagram",
        )
        if self.state is None:
            return
        old_clip = surface.get_clip()
        surface.set_clip(self.rows_viewport)
        for key, row, _first, toggle in self._row_rects():
            if not row.colliderect(self.rows_viewport):
                continue
            self._draw_row(surface, key, row, toggle)
        surface.set_clip(old_clip)
        self.reset_btn.draw(surface, self.app.fonts)
        self.decisions_btn.draw(surface, self.app.fonts)

    def _draw_right(self, surface: pygame.Surface) -> None:
        ui.draw_panel(surface, self.right, C.PANEL, C.BORDER, radius=10)
        x = self.right.left + 18
        width = self.right.width - 36
        ui.SectionTitle.draw(
            surface,
            self.app.fonts,
            (x, self.right.top + 4),
            "Цель дипломатии",
            width,
            font_size=14,
            icon="delapouite/tower-flag",
        )
        if self.state is None:
            return
        ui.draw_text(
            surface,
            "Приказ дипломатии улучшает отношение с этой державой.",
            self.app.fonts.get(10),
            C.TEXT_DIM,
            (x, self.right.top + 34),
        )
        for key, rect in self._target_rects():
            nation = NATIONS[key]
            selected = key == self.state.strategy_target
            hovered = rect.collidepoint(pygame.mouse.get_pos())
            fill = C.PANEL_ALT if selected or hovered else (23, 27, 36)
            ui.draw_panel(
                surface,
                rect,
                fill,
                C.GOLD if selected else C.BORDER,
                radius=7,
                width=2 if selected else 1,
            )
            spread_x = rect.left + 21
            icon_box = pygame.Rect(rect.left + 5, rect.centery - 8, 16, 16)
            icon_rect = assets.draw_coat(
                surface, key, icon_box, radius=2, filename=nation.coat
            )
            nation_icon = assets.nation_icon(key, nation.icon)
            if icon_rect is None and nation_icon:
                icon_rect = assets.draw_icon(
                    surface,
                    nation_icon,
                    icon_box,
                    color=nation.color,
                )
            if icon_rect is not None:
                spread_x = icon_rect.right + 5
            else:
                pygame.draw.circle(surface, nation.color, (rect.left + 11, rect.centery), 4)
            ui.draw_text(
                surface,
                ui.ellipsize(
                    nation.name,
                    self.app.fonts.get(11, bold=selected),
                    rect.right - 50 - spread_x,
                ),
                self.app.fonts.get(11, bold=selected),
                C.TEXT if selected else C.TEXT_DIM,
                (spread_x, rect.centery),
                anchor="midleft",
            )
            if selected:
                ui.draw_text(
                    surface,
                    "цель",
                    self.app.fonts.get(10, bold=True),
                    C.GOLD,
                    (rect.right - 10, rect.centery),
                    anchor="midright",
                )

        targets = self._target_rects()
        forecast_y = (targets[-1][1].bottom if targets else self.right.top + 60) + 18
        ui.SectionTitle.draw(
            surface,
            self.app.fonts,
            (x, forecast_y),
            "Прогноз",
            width,
            font_size=13,
            icon="caro-asercion/astrolabe",
        )
        y = forecast_y + 24
        any_order = False
        for key in STRATEGY_KEYS:
            if self.state.strategy.get(key, 0):
                any_order = True
                ui.draw_text(
                    surface,
                    label_for(key),
                    self.app.fonts.get(10),
                    C.TEXT_DIM,
                    (x, y),
                )
                ui.draw_text(
                    surface,
                    ui.ellipsize(
                        effect_text(self.state, key),
                        self.app.fonts.get(10, bold=True),
                        width - 110,
                    ),
                    self.app.fonts.get(10, bold=True),
                    C.TEXT,
                    (self.right.right - 18, y),
                    anchor="topright",
                )
                y += 18
        if not any_order:
            ui.draw_text(
                surface,
                "Приказов пока нет.",
                self.app.fonts.get(10),
                C.TEXT_FAINT,
                (x, y),
            )
            y += 18

        y = y + 8
        ui.SectionTitle.draw(
            surface,
            self.app.fonts,
            (x, y),
            "Договоры",
            width,
            font_size=13,
            icon="delapouite/congress",
        )
        y += 22
        pacts = [
            foreign
            for foreign in self.state.foreign_nations
            if foreign.trade_pact or foreign.truce_turns
        ]
        if not pacts:
            ui.draw_text(
                surface,
                "Действующих договоров нет.",
                self.app.fonts.get(11),
                C.TEXT_FAINT,
                (x, y),
            )
        else:
            column_w = (width - 10) // 2
            for index, foreign in enumerate(pacts[:4]):
                column, row = divmod(index, 2)
                ui.draw_text(
                    surface,
                    ui.ellipsize(
                        f"{foreign.name}: {pact_summary(foreign)}",
                        self.app.fonts.get(10),
                        column_w,
                    ),
                    self.app.fonts.get(10),
                    C.TEXT_DIM,
                    (x + column * (column_w + 10), y + row * 17),
                )

        notice = self.current_notice()
        if notice:
            ui.draw_text(
                surface,
                ui.ellipsize(notice[0], self.app.fonts.get(11), width),
                self.app.fonts.get(11),
                notice[1],
                (x, self.right.bottom - 26),
            )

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
        self._draw_left(surface)
        self._draw_right(surface)
