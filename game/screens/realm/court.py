"""Панель Верховного Суда: статусы актов и решения суда.

Вынесена из ``game.screens.realm.institutions`` в миксин ``CourtPanelMixin``:
секция показывается на вкладке Верховного Суда, выводит указы на проверке,
отменённые и действующие акты, законы и тексты судебных решений из JSON.
"""

from __future__ import annotations

import pygame

import game.config as C
from game.core.content import render
from game.politics import actions as politics_cfg
from game.presentation import assets, ui

COURT_TAB = "supreme_court"
COURT_HEADER_H = 48
COURT_ROW_H = 64
COURT_ROW_GAP = 6
COURT_EMPTY_H = 40

_STATUS_COLORS = {
    "on_review": C.WARNING,
    "overturned": C.DANGER,
    "active_decree": C.OK,
    "active_law": C.GOLD,
}


class CourtPanelMixin:
    """Секция судебного досье на вкладке Верховного Суда."""

    def _court_rows(self) -> list[dict[str, object]]:
        """Строки досье: акты в порядке проверки, отмены, указов и законов."""

        state = self.state
        if state is None:
            return []
        catalog = politics_cfg.CATALOG
        rows: list[dict[str, object]] = []
        for section, acts in (
            ("on_review", state.review_decrees),
            ("overturned", state.overturned_decrees),
            ("active_decree", state.active_decrees),
            ("active_law", state.enacted_laws),
        ):
            for act in acts:
                definition = act.definition
                if definition is None:
                    continue
                rows.append(
                    {
                        "section": section,
                        "name": definition.name,
                        "icon": definition.icon,
                        "status": catalog.court.status_labels[section],
                        "detail": self._court_detail(
                            section, act, definition, state.turn
                        ),
                    }
                )
        return rows

    @staticmethod
    def _court_detail(
        section: str,
        act,
        definition,
        turn: int,
    ) -> str:
        """Текст статуса и судебного решения для строки досье."""

        catalog = politics_cfg.CATALOG
        if section == "on_review":
            remaining = max(0, act.review_turn - turn)
            return render(
                catalog.court.decision_texts["scheduled"],
                name=definition.name,
                turns=remaining,
            )
        if section == "overturned":
            return render(
                catalog.court.decision_texts["overturned"],
                name=definition.name,
            )
        if section == "active_decree" and definition.unconstitutional_risk > 0:
            return render(
                catalog.court.decision_texts["upheld"],
                name=definition.name,
            )
        key = "decree_enacted" if section == "active_decree" else "law_enacted"
        return render(catalog.messages[key], name=definition.name)

    def _court_layout(
        self,
        items: list[dict[str, object]],
        y: float,
        view: pygame.Rect,
    ) -> tuple[list[dict[str, object]], float]:
        """Добавляет панель суда в конец раскладки активной вкладки."""

        if self.active_key != COURT_TAB:
            return items, y
        rows = self._court_rows()
        if rows:
            height = (
                COURT_HEADER_H
                + len(rows) * COURT_ROW_H
                + (len(rows) - 1) * COURT_ROW_GAP
            )
        else:
            height = COURT_HEADER_H + COURT_EMPTY_H
        items.append(
            {
                "kind": "court_panel",
                "rows": rows,
                "rect": pygame.Rect(
                    view.left,
                    int(view.top + float(y) - self.scroll),
                    view.width,
                    height,
                ),
            }
        )
        return items, float(y) + height

    def _draw_court_panel(
        self,
        surface: pygame.Surface,
        item: dict[str, object],
        view: pygame.Rect,
    ) -> None:
        """Рисует заголовок, подсказку, строки статусов и решений суда."""

        rect = item["rect"]
        if not rect.colliderect(view):
            return
        screen = politics_cfg.CATALOG.screen
        ui.SectionTitle.draw(
            surface,
            self.app.fonts,
            (rect.left, rect.top),
            screen["court_title"],
            rect.width,
            font_size=14,
        )
        hint_font, hint = ui.fit_text_line(
            screen["court_hint"],
            self.app.fonts,
            rect.width,
            preferred_size=11,
            min_size=8,
        )
        ui.draw_text(
            surface,
            hint,
            hint_font,
            C.TEXT_FAINT,
            (rect.left, rect.top + 24),
        )
        rows: list[dict[str, object]] = item["rows"]
        if not rows:
            ui.draw_text(
                surface,
                screen["empty"],
                self.app.fonts.get(12),
                C.TEXT_DIM,
                (rect.left + 4, rect.top + COURT_HEADER_H),
            )
            return
        y = rect.top + COURT_HEADER_H
        for row in rows:
            row_rect = pygame.Rect(rect.left, y, rect.width, COURT_ROW_H)
            section = str(row["section"])
            color = _STATUS_COLORS.get(section, C.TEXT_DIM)
            ui.draw_panel(surface, row_rect, C.PANEL_ALT, C.BORDER, radius=8)
            pygame.draw.rect(
                surface,
                color,
                pygame.Rect(
                    row_rect.left + 1,
                    row_rect.top + 10,
                    3,
                    row_rect.height - 20,
                ),
                border_radius=2,
            )
            text_x = row_rect.left + 14
            icon = str(row["icon"])
            if icon:
                icon_rect = assets.draw_icon(
                    surface,
                    icon,
                    pygame.Rect(row_rect.left + 12, row_rect.top + 12, 26, 26),
                    color=color,
                )
                if icon_rect is not None:
                    text_x = icon_rect.right + 8
            status = str(row["status"])
            status_font = self.app.fonts.get(10, bold=True)
            ui.draw_text(
                surface,
                status,
                status_font,
                color,
                (row_rect.right - 12, row_rect.top + 10),
                anchor="topright",
            )
            title_w = max(
                40,
                row_rect.right - status_font.size(status)[0] - 28 - text_x,
            )
            title_font, title = ui.fit_text_line(
                str(row["name"]),
                self.app.fonts,
                title_w,
                preferred_size=14,
                min_size=9,
                bold=True,
            )
            ui.draw_text(
                surface,
                title,
                title_font,
                C.TEXT,
                (text_x, row_rect.top + 7),
            )
            ui.draw_fitted_text(
                surface,
                str(row["detail"]),
                self.app.fonts,
                C.TEXT_DIM,
                pygame.Rect(
                    row_rect.left + 14,
                    row_rect.top + 30,
                    row_rect.width - 28,
                    row_rect.height - 34,
                ),
                preferred_size=11,
                min_size=8,
                line_gap=1,
            )
            y += COURT_ROW_H + COURT_ROW_GAP

    def _latest_court_decision(self) -> tuple[str, bool] | None:
        """Последнее решение суда из докладов хода и признак отмены."""

        state = self.state
        if state is None:
            return None
        catalog = politics_cfg.CATALOG
        found: list[tuple[int, str, bool]] = []
        for outcome, acts, failed in (
            ("overturned", state.overturned_decrees, True),
            ("upheld", state.active_decrees, False),
        ):
            for act in acts:
                definition = act.definition
                if definition is None:
                    continue
                if outcome == "upheld" and definition.unconstitutional_risk <= 0:
                    continue
                text = render(
                    catalog.court.decision_texts[outcome],
                    name=definition.name,
                )
                for index, report in enumerate(state.reports):
                    if report == text:
                        found.append((index, text, failed))
        if not found:
            return None
        _index, text, failed = max(found, key=lambda entry: entry[0])
        return text, failed

    def _sync_court_notice(self) -> None:
        """Однократно уведомляет о решении суда за последний ход."""

        if self.state is None:
            self._court_notice_signature = None
            return
        latest = self._latest_court_decision()
        signature = (
            self.state.turn,
            latest[0] if latest is not None else "",
        )
        if getattr(self, "_court_notice_signature", None) == signature:
            return
        self._court_notice_signature = signature
        if latest is not None:
            self.notify(latest[0], error=latest[1])
