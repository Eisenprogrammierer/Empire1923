"""Экран решений: динамический перечень действий на текущий ход."""

from __future__ import annotations

import pygame

import game.config as C
from game.politics.decisions import (
    CATEGORY_ORDER,
    Decision,
    available_decisions,
    category_icon,
    execute_decision,
)
from game.presentation import assets, ui
from game.screens.core.base import Screen

ROW_H = 76
ROW_GAP = 7
HEADER_H = 30


class DecisionsScreen(Screen):
    """Динамический список решений на текущий ход."""

    title = "Решения"

    def __init__(self, app) -> None:
        super().__init__(app)
        content = self.content_rect()
        self.list_rect = pygame.Rect(
            content.x + 16,
            content.y + 76,
            content.width - 32,
            content.height - 166,
        )
        self.back_btn = ui.Button(
            (content.right - 500, content.bottom - 58, 220, 46),
            "К совещанию",
            lambda: self.app.go("council"),
            font_size=15,
            icon="delapouite/stairs",
        )
        self.end_btn = ui.Button(
            (content.right - 260, content.bottom - 58, 260, 46),
            "Завершить ход",
            self._end_turn,
            accent=True,
            font_size=17,
            icon="delapouite/tower-flag",
        )
        self.decisions: list[Decision] = []
        self.scroll = 0.0
        self._content_height = 0

    # --------------------------------------------------------------- данные

    def _refresh(self) -> None:
        self.decisions = available_decisions(self.state) if self.state is not None else []

    def on_enter(self) -> None:
        self._refresh()
        self.scroll = 0.0

    def on_new_game(self) -> None:
        self._refresh()
        self.scroll = 0.0
        self.notice = ""

    def _end_turn(self) -> None:
        if self.state is not None:
            self.app.end_turn()

    # --------------------------------------------------------------- разметка

    def _rows(self) -> list[dict[str, object]]:
        rows: list[dict[str, object]] = []
        y = 0
        for category in CATEGORY_ORDER:
            items = [item for item in self.decisions if item.category == category]
            if not items:
                continue
            rows.append({"type": "header", "category": category, "y": y})
            y += HEADER_H
            for decision in items:
                rows.append({"type": "decision", "decision": decision, "y": y})
                y += ROW_H + ROW_GAP
        self._content_height = y
        return rows

    def _max_scroll(self) -> float:
        return max(0.0, self._content_height - self.list_rect.height)

    def _row_rect(self, y: float) -> pygame.Rect:
        return pygame.Rect(
            self.list_rect.left,
            int(self.list_rect.top + y - self.scroll),
            self.list_rect.width,
            ROW_H,
        )

    def _row_button_rect(self, row_rect: pygame.Rect) -> pygame.Rect:
        return pygame.Rect(
            row_rect.right - 166,
            row_rect.centery - 19,
            150,
            38,
        )

    # --------------------------------------------------------------- события

    def handle_event(self, event: pygame.event.Event) -> None:
        if self.handle_buttons(event, (self.back_btn, self.end_btn)):
            return

        if event.type == pygame.MOUSEWHEEL:
            if self.list_rect.collidepoint(pygame.mouse.get_pos()):
                self.scroll = max(
                    0.0,
                    min(self._max_scroll(), self.scroll - event.y * 64),
                )
            return

        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if not self.list_rect.collidepoint(event.pos):
                return
            for row in self._rows():
                if row["type"] != "decision":
                    continue
                row_rect = self._row_rect(float(row["y"]))
                if not row_rect.colliderect(self.list_rect):
                    continue
                button = self._row_button_rect(row_rect)
                if button.collidepoint(event.pos):
                    self._apply(row["decision"])
                    return

    def _apply(self, decision: Decision) -> None:
        if self.state is None:
            return
        ok, message = execute_decision(self.state, decision)
        self.notify(message, error=not ok)
        self._refresh()

    # --------------------------------------------------------------- обновл.

    def update(self, dt: float) -> None:
        self._refresh()
        self._rows()
        self.scroll = min(self.scroll, self._max_scroll())
        has_state = self.state is not None
        self.back_btn.enabled = has_state
        self.end_btn.enabled = has_state

    # -------------------------------------------------------------- отрисовка

    def _draw_header(self, surface: pygame.Surface) -> None:
        content = self.content_rect()
        ui.SectionTitle.draw(
            surface,
            self.app.fonts,
            (content.left + 16, content.top + 16),
            "Решения",
            content.width - 32,
            font_size=17,
            icon="delapouite/tower-flag",
        )
        if self.state is None:
            return
        enabled = sum(1 for decision in self.decisions if decision.enabled)
        ui.draw_text(
            surface,
            (
                f"Ход {self.state.turn} · {self.state.date_label} · "
                f"доступно {enabled} из {len(self.decisions)}"
            ),
            self.app.fonts.get(12),
            C.TEXT_DIM,
            (content.left + 16, content.top + 42),
        )
        ui.draw_text(
            surface,
            "Выберите решения; ход завершится только по кнопке справа.",
            self.app.fonts.get(12),
            C.TEXT_FAINT,
            (content.right - 16, content.top + 42),
            anchor="topright",
        )

    def _draw_decision(self, surface: pygame.Surface, row: dict[str, object]) -> None:
        decision = row["decision"]
        assert isinstance(decision, Decision)
        row_rect = self._row_rect(float(row["y"]))
        hovered = row_rect.collidepoint(pygame.mouse.get_pos())
        fill = C.PANEL_ALT if hovered and decision.enabled else C.PANEL
        ui.draw_panel(surface, row_rect, fill, C.BORDER, radius=8)

        text_x = row_rect.left + 14
        if decision.icon:
            icon_rect = assets.draw_icon(
                surface,
                decision.icon,
                pygame.Rect(row_rect.left + 12, row_rect.top + 11, 24, 24),
                color=C.GOLD if decision.enabled else C.TEXT_FAINT,
            )
            if icon_rect is not None:
                text_x = icon_rect.right + 8
        text_w = row_rect.right - 190 - text_x
        title_color = C.TEXT if decision.enabled else C.TEXT_FAINT
        title_font, title_text = ui.fit_text_line(
            decision.title,
            self.app.fonts,
            text_w,
            preferred_size=15,
            min_size=11,
            bold=True,
        )
        ui.draw_text(
            surface,
            title_text,
            title_font,
            title_color,
            (text_x, row_rect.top + 9),
        )
        detail = decision.reason if not decision.enabled and decision.reason else decision.detail
        detail_color = C.DANGER if not decision.enabled and decision.reason else C.TEXT_DIM
        ui.draw_fitted_text(
            surface,
            detail,
            self.app.fonts,
            detail_color,
            pygame.Rect(text_x, row_rect.top + 33, text_w, ROW_H - 41),
            preferred_size=11,
            min_size=8,
            line_gap=1,
        )
        if decision.cost_text:
            ui.draw_text(
                surface,
                ui.ellipsize(decision.cost_text, self.app.fonts.get(11, bold=True), 150),
                self.app.fonts.get(11, bold=True),
                C.GOLD if decision.enabled else C.TEXT_FAINT,
                (row_rect.right - 178, row_rect.top + 12),
                anchor="topright",
            )

        button = self._row_button_rect(row_rect)
        enabled = decision.enabled
        font = self.app.fonts.get(12, bold=True)
        if enabled:
            hover = button.collidepoint(pygame.mouse.get_pos())
            ui.draw_panel(
                surface,
                button,
                C.GOLD if hover else (52, 58, 40),
                C.GOLD if hover else C.GOLD_DARK,
                radius=7,
            )
            label_color = (28, 24, 16) if hover else C.GOLD
        else:
            ui.draw_panel(surface, button, (31, 35, 45), C.BORDER, radius=7)
            label_color = C.TEXT_FAINT
        ui.draw_text(
            surface,
            "Принять" if enabled else "Недоступно",
            font,
            label_color,
            button.center,
            anchor="center",
        )

    def draw(self, surface: pygame.Surface) -> None:
        content = self.content_rect()
        ui.draw_panel(surface, content, C.PANEL, C.BORDER, radius=10)
        self._draw_header(surface)

        if self.state is None:
            return
        if not self.decisions:
            ui.draw_text(
                surface,
                "Решений нет. Завершите ход.",
                self.app.fonts.get(16),
                C.TEXT_DIM,
                (self.list_rect.centerx, self.list_rect.centery),
                anchor="center",
            )
            return

        old_clip = surface.get_clip()
        surface.set_clip(self.list_rect)
        for row in self._rows():
            if row["type"] == "header":
                header_rect = pygame.Rect(
                    self.list_rect.left,
                    int(self.list_rect.top + float(row["y"]) - self.scroll),
                    self.list_rect.width,
                    HEADER_H,
                )
                if header_rect.bottom < self.list_rect.top or header_rect.top > self.list_rect.bottom:
                    continue
                category = str(row["category"])
                ui.SectionTitle.draw(
                    surface,
                    self.app.fonts,
                    (header_rect.left + 2, header_rect.top + 4),
                    category,
                    header_rect.width - 4,
                    font_size=12,
                    icon=assets.decision_icon(
                        category, category_icon(category)
                    ),
                )
            else:
                row_rect = self._row_rect(float(row["y"]))
                if not row_rect.colliderect(self.list_rect):
                    continue
                self._draw_decision(surface, row)
        surface.set_clip(old_clip)

        if self._content_height > self.list_rect.height:
            ui.draw_text(
                surface,
                "колесо мыши — прокрутка",
                self.app.fonts.get(10),
                C.TEXT_FAINT,
                (self.list_rect.right - 2, self.list_rect.bottom + 4),
                anchor="topright",
            )

        notice = self.current_notice()
        if notice:
            text, color = notice
            ui.draw_wrapped(
                surface,
                text,
                self.app.fonts.get(11),
                color,
                pygame.Rect(content.left + 16, content.bottom - 84, 460, 22),
                line_gap=2,
            )

        self.back_btn.draw(surface, self.app.fonts)
        self.end_btn.draw(surface, self.app.fonts)
