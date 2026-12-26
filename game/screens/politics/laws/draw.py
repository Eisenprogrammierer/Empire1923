"""Отрисовка экрана законов: шапка, вкладки, карточки и прокрутка."""

from __future__ import annotations

import pygame

import game.config as C
import game.politics.laws as laws_cfg
from game.core.content import render
from game.presentation import ui
from game.screens.politics.laws.base import (
    _SCREEN,
    BODY_PAD,
    CARD_PAD,
    HINT_TOP,
    LIST_HINT_TOP,
    MODE_ACTIVE,
)


class LawsScreenDraw:
    """Миксин отрисовки экрана законов."""

    def _draw_header(self, surface: pygame.Surface) -> None:
        content = self.content_rect()
        ui.draw_text(
            surface,
            _SCREEN["header"],
            self.app.fonts.get(26, bold=True),
            C.GOLD,
            (content.left + 16, content.top + 4),
        )
        subtitle = _SCREEN["subtitle"]
        if self.state is not None:
            context = laws_cfg.build_context(self.state)
            subtitle = f"{render(_SCREEN['state_hint'], **context)} · {subtitle}"
        font, line = ui.fit_text_line(
            subtitle,
            self.app.fonts,
            content.width - 32,
            preferred_size=12,
            min_size=9,
        )
        ui.draw_text(
            surface,
            line,
            font,
            C.TEXT_DIM,
            (content.left + 16, content.top + 38),
        )

    def _draw_top_hints(self, surface: pygame.Surface) -> None:
        body = self.body_rect
        width = body.width - 2 * BODY_PAD
        x = body.left + BODY_PAD
        y = body.top + HINT_TOP
        tabs_font = self.app.fonts.get(10, bold=True)
        tabs_hint = _SCREEN["tabs_hint"]
        tabs_w = tabs_font.size(tabs_hint)[0]
        ui.draw_text(
            surface,
            tabs_hint,
            tabs_font,
            C.TEXT_FAINT,
            (x + width, y),
            anchor="topright",
        )
        section_font, section_line = ui.fit_text_line(
            _SCREEN["section_hint"],
            self.app.fonts,
            max(24, width - tabs_w - 16),
            preferred_size=11,
            min_size=8,
        )
        ui.draw_text(
            surface,
            section_line,
            section_font,
            C.TEXT_DIM,
            (x, y),
        )

    def _draw_list_heading(
        self, surface: pygame.Surface, count: int
    ) -> None:
        body = self.body_rect
        width = body.width - 2 * BODY_PAD
        x = body.left + BODY_PAD
        y = body.top + LIST_HINT_TOP
        active_mode = self.active_mode == MODE_ACTIVE
        count_template = _SCREEN[
            "active_count_format" if active_mode else "bills_count_format"
        ]
        count_text = render(count_template, count=count)
        count_font = self.app.fonts.get(11, bold=True)
        count_w = count_font.size(count_text)[0]
        ui.draw_text(
            surface,
            count_text,
            count_font,
            C.GOLD,
            (x + width, y),
            anchor="topright",
        )
        hint = _SCREEN["active_hint" if active_mode else "bills_hint"]
        hint_font, hint_line = ui.fit_text_line(
            hint,
            self.app.fonts,
            max(24, width - count_w - 16),
            preferred_size=11,
            min_size=8,
        )
        ui.draw_text(
            surface,
            hint_line,
            hint_font,
            C.TEXT_FAINT,
            (x, y),
        )
        pygame.draw.line(
            surface,
            C.BORDER,
            (body.left + BODY_PAD, self.view_rect.top - 6),
            (body.right - BODY_PAD, self.view_rect.top - 6),
        )

    def _draw_card(
        self, surface: pygame.Surface, item: dict[str, object]
    ) -> None:
        rect: pygame.Rect = item["rect"]  # type: ignore[assignment]
        button_rect: pygame.Rect = item["button_rect"]  # type: ignore[assignment]
        active_mode = item["mode"] == MODE_ACTIVE
        accent = C.OK if active_mode else C.GOLD
        ui.draw_panel(surface, rect, C.PANEL_ALT, C.BORDER, radius=9)
        pygame.draw.rect(
            surface,
            accent,
            pygame.Rect(rect.left + 1, rect.top + 12, 3, rect.height - 24),
            border_radius=2,
        )
        law = item["law"]
        icon_box = pygame.Rect(rect.left + CARD_PAD, rect.top + 12, 44, 44)
        ui.draw_icon_or_placeholder(
            surface,
            self.app.fonts,
            law.icon,
            icon_box,
            label=str(item["name"])[:1],
            color=C.TEXT_DIM,
            icon_color=accent,
            font_size=14,
        )
        text_left = icon_box.right + 12
        text_right = rect.right - CARD_PAD
        badge = str(item["badge"])
        badge_font = self.app.fonts.get(10, bold=True)
        badge_w = badge_font.size(badge)[0]
        ui.draw_text(
            surface,
            badge,
            badge_font,
            accent,
            (text_right, rect.top + 11),
            anchor="topright",
        )
        name_font, name_line = ui.fit_text_line(
            str(item["name"]),
            self.app.fonts,
            max(24, text_right - badge_w - 12 - text_left),
            preferred_size=15,
            min_size=10,
            bold=True,
        )
        ui.draw_text(
            surface,
            name_line,
            name_font,
            C.TEXT,
            (text_left, rect.top + 8),
        )
        summary_font, summary_line = ui.fit_text_line(
            str(item["summary"]),
            self.app.fonts,
            max(24, text_right - text_left),
            preferred_size=11,
            min_size=8,
        )
        ui.draw_text(
            surface,
            summary_line,
            summary_font,
            C.TEXT_DIM,
            (text_left, rect.top + 30),
        )
        description_rect = pygame.Rect(
            text_left, rect.top + 48, max(24, text_right - text_left), 32
        )
        ui.draw_fitted_text(
            surface,
            str(item["description"]),
            self.app.fonts,
            C.TEXT_FAINT,
            description_rect,
            preferred_size=11,
            min_size=9,
            line_gap=1,
        )
        ui.draw_text(
            surface,
            str(item["effect_title"]),
            self.app.fonts.get(10, bold=True),
            C.GOLD,
            (text_left, rect.top + 84),
        )
        effect_font, effect_line = ui.fit_text_line(
            str(item["effect_text"]),
            self.app.fonts,
            max(24, text_right - text_left),
            preferred_size=11,
            min_size=8,
        )
        ui.draw_text(
            surface,
            effect_line,
            effect_font,
            C.TEXT,
            (text_left, rect.top + 99),
        )
        risk_text = str(item["risk_text"])
        risk_font, risk_line = ui.fit_text_line(
            risk_text,
            self.app.fonts,
            max(24, text_right - text_left),
            preferred_size=11,
            min_size=8,
        )
        risk_w = risk_font.size(risk_line)[0]
        ui.draw_text(
            surface,
            risk_line,
            risk_font,
            C.WARNING,
            (text_right, rect.top + 117),
            anchor="topright",
        )
        cost_font, cost_line = ui.fit_text_line(
            str(item["cost_text"]),
            self.app.fonts,
            max(24, text_right - text_left - risk_w - 12),
            preferred_size=11,
            min_size=8,
        )
        ui.draw_text(
            surface,
            cost_line,
            cost_font,
            C.MONEY,
            (text_left, rect.top + 117),
        )
        note = str(item["note"])
        if note:
            note_width = max(24, button_rect.left - 10 - text_left)
            note_font, note_line = ui.fit_text_line(
                note,
                self.app.fonts,
                note_width,
                preferred_size=11,
                min_size=8,
            )
            ui.draw_text(
                surface,
                note_line,
                note_font,
                item["note_color"],
                (text_left, button_rect.centery),
                anchor="midleft",
            )
        button: ui.Button = item["button"]  # type: ignore[assignment]
        button.rect = button_rect
        button.enabled = bool(item["enabled"])
        button.draw(surface, self.app.fonts)

    def _draw_scrollbar(
        self, surface: pygame.Surface, total: float
    ) -> None:
        max_scroll = max(0.0, total - self.view_rect.height)
        if max_scroll <= 0 or total <= 0:
            return
        track = self._scroll_track()
        pygame.draw.rect(surface, C.BORDER, track, border_radius=2)
        thumb_h = max(
            28,
            min(
                track.height,
                int(track.height * self.view_rect.height / total),
            ),
        )
        span = max(1, track.height - thumb_h)
        ratio = self.scroll / max_scroll if max_scroll > 0 else 0.0
        thumb_y = track.top + int(span * ratio)
        pygame.draw.rect(
            surface,
            C.GOLD_DARK,
            pygame.Rect(track.x, thumb_y, track.width, thumb_h),
            border_radius=2,
        )

    def _draw_notice(self, surface: pygame.Surface) -> None:
        notice = self.current_notice()
        if notice is None:
            return
        text, color = notice
        box = pygame.Rect(
            self.body_rect.left + BODY_PAD,
            self.body_rect.bottom - 42,
            self.body_rect.width - 2 * BODY_PAD,
            32,
        )
        ui.draw_panel(surface, box, C.PANEL_ALT, color, radius=8)
        font, line = ui.fit_text_line(
            text,
            self.app.fonts,
            box.width - 24,
            preferred_size=12,
            min_size=9,
            bold=True,
        )
        ui.draw_text(surface, line, font, color, box.center, anchor="center")

    def draw(self, surface: pygame.Surface) -> None:
        self._draw_header(surface)
        ui.draw_panel(surface, self.body_rect, C.PANEL, C.BORDER, radius=10)
        self._draw_top_hints(surface)
        for _key, button in self.section_buttons:
            button.draw(surface, self.app.fonts)
        for _mode, button in self.mode_buttons:
            button.draw(surface, self.app.fonts)
        if self.state is None:
            ui.draw_text(
                surface,
                _SCREEN["no_game"],
                self.app.fonts.get(18),
                C.TEXT_DIM,
                self.view_rect.center,
                anchor="center",
            )
            return
        items, total = self._layout()
        max_scroll = max(0.0, total - self.view_rect.height)
        if self.scroll > max_scroll:
            self.scroll = max_scroll
            items, total = self._layout()
        self._draw_list_heading(surface, len(items))
        view = self.view_rect
        if not items:
            empty = _SCREEN[
                "empty_active" if self.active_mode == MODE_ACTIVE else "empty_bills"
            ]
            ui.draw_text(
                surface,
                empty,
                self.app.fonts.get(14),
                C.TEXT_DIM,
                view.center,
                anchor="center",
            )
            self._draw_notice(surface)
            return
        previous_clip = surface.get_clip()
        surface.set_clip(view)
        try:
            for item in items:
                rect: pygame.Rect = item["rect"]  # type: ignore[assignment]
                if rect.colliderect(view):
                    self._draw_card(surface, item)
        finally:
            surface.set_clip(previous_clip)
        self._draw_scrollbar(surface, total)
        self._draw_notice(surface)
