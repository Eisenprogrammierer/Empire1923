"""Экран политики: шкалы поддержки, фракции, переворот и их данные из JSON.

Экран ничего не хранит про значения поддержки, недовольства и дебаффов:
подписи, иконки, порядок, форматы и диапазоны берутся из ``politics.json``,
а текущие значения читаются из состояния при каждой отрисовке. Поэтому
действия, судебные отмены, пересчёт поддержки и переворот сразу отражаются
на экране без скрытого состояния.
"""

from __future__ import annotations

import math

import pygame

import game.config as C
from game.core.content import render
from game.politics import actions as politics_cfg
from game.presentation import ui
from game.screens.core.base import Screen

_CATALOG = politics_cfg.CATALOG
_SCREEN = _CATALOG.screen
_SUPPORT = _CATALOG.support
_FACTIONS = _CATALOG.factions
_COUP = _CATALOG.coup

HEADER_H = 68
PANEL_PAD = 16
SUPPORT_HEADER_H = 60
ROW_H = 72
ROW_GAP = 9
COLUMN_GAP = 14
ICON_SIZE = 36
BAR_H = 10
TAB_KEYS = ("support", "factions", "coup")
TAB_H = 32
TAB_GAP = 8
TABS_TOP = 10
TABS_AREA_H = TABS_TOP + TAB_H + 8
SECTION_HEADER_H = 58
FACTION_ROW_H = 124
FACTION_GAP = 10
FACTION_ICON = 34
COUP_RISK_H = 142
COUP_LAST_H = 160
COUP_GAP = 12

_LEVEL_COLORS = {
    "calm": C.OK,
    "unrest": C.WARNING,
    "discontent": C.WARNING,
    "extreme": C.DANGER,
}


def _format_number(value: float) -> str:
    """Число шкалы для подстановки в формат из JSON."""

    rounded = round(float(value), 2)
    if abs(rounded - round(rounded)) < 1e-9:
        return str(round(rounded))
    return f"{rounded:.2f}".rstrip("0").rstrip(".")


def _format_percent(value: float) -> str:
    """Доля ``0..1`` в процентах для подстановки в формат из JSON."""

    return _format_number(float(value) * 100)


def _tab_label(key: str) -> str:
    return {
        "support": _SCREEN["support_title"],
        "factions": _SCREEN["factions_title"],
        "coup": _SCREEN["coup_title"],
    }[key]


class PoliticsScreen(Screen):
    """Экран политики: шкалы поддержки, фракции и переворот."""

    title = _SCREEN["support_title"]

    def __init__(self, app) -> None:
        super().__init__(app)
        self.active_key = "support"
        self.tab_buttons: list[tuple[str, ui.Button]] = []
        self._notice_signature: tuple[object, ...] | None = None
        self._build_tabs()
        self._sync_tabs()

    # --------------------------------------------------------------- вкладки

    def _build_tabs(self) -> None:
        """Создаёт кнопки вкладок по ширине подписей из JSON."""

        body = self._body_rect()
        width_base = 0
        widths: list[int] = []
        for key in TAB_KEYS:
            label = _tab_label(key)
            width = ui.Button.required_width(
                label,
                self.app.fonts,
                font_size=12,
                accent=True,
                height=TAB_H,
            )
            widths.append(width)
            width_base += width
        gap_total = TAB_GAP * (len(TAB_KEYS) - 1)
        extra = max(0, body.width - 2 * PANEL_PAD - gap_total - width_base)
        add, remainder = divmod(extra, len(TAB_KEYS))
        x = body.left + PANEL_PAD
        y = body.top + TABS_TOP
        for index, key in enumerate(TAB_KEYS):
            width = widths[index] + add + (1 if index < remainder else 0)
            self.tab_buttons.append(
                (
                    key,
                    ui.Button(
                        (x, y, width, TAB_H),
                        _tab_label(key),
                        lambda target=key: self.select_tab(target),
                        font_size=12,
                    ),
                )
            )
            x += width + TAB_GAP

    def _sync_tabs(self) -> None:
        has_state = self.state is not None
        for key, button in self.tab_buttons:
            button.accent = has_state and key == self.active_key
            button.enabled = has_state

    def select_tab(self, key: str) -> None:
        """Переключает вкладку политики; без партии вкладки недоступны."""

        if self.state is None or key not in TAB_KEYS:
            return
        self.active_key = key
        self._sync_tabs()

    # --------------------------------------------------------------- данные

    def _body_rect(self) -> pygame.Rect:
        content = self.content_rect()
        return pygame.Rect(
            content.left,
            content.top + HEADER_H,
            content.width,
            content.height - HEADER_H,
        )

    def _support_entries(self) -> list[dict[str, object]]:
        """Текущие строки шкал поддержки в порядке JSON.

        Значения читаются из состояния каждый вызов; неизвестные или
        некорректные значения не ломают отрисовку и заменяются стартовыми.
        """

        state = self.state
        if state is None:
            return []
        support = _SUPPORT
        span = support.max - support.min
        entries: list[dict[str, object]] = []
        sections = (
            (
                "people",
                support.people_order,
                support.people,
                state.support_people,
            ),
            (
                "institutions",
                support.institution_order,
                support.institutions,
                state.support_institutions,
            ),
        )
        for section, order, definitions, values in sections:
            for key in order:
                item = definitions[key]
                raw_value = values.get(key, item.initial) if isinstance(
                    values, dict
                ) else item.initial
                try:
                    value = float(raw_value)
                except (TypeError, ValueError):
                    value = float(item.initial)
                if not math.isfinite(value):
                    value = float(item.initial)
                value = max(support.min, min(support.max, value))
                ratio = (
                    (value - support.min) / span
                    if span > 0
                    else 0.0
                )
                entries.append(
                    {
                        "section": section,
                        "key": key,
                        "label": item.label,
                        "icon": item.icon,
                        "value": value,
                        "value_text": render(
                            support.value_format,
                            value=_format_number(value),
                            max=_format_number(support.max),
                        ),
                        "ratio": max(0.0, min(1.0, ratio)),
                    }
                )
        return entries

    def _faction_entries(self) -> list[dict[str, object]]:
        """Текущее недовольство, ступень и дебафф каждой фракции."""

        state = self.state
        if state is None:
            return []
        rules = _FACTIONS
        span = rules.discontent_max - rules.discontent_min
        maximum = _format_number(rules.discontent_max)
        entries: list[dict[str, object]] = []
        for key in rules.order:
            faction = rules.factions[key]
            discontent = state.faction_discontent_value(key)
            debuff = state.faction_debuff_for(key)
            level = state.faction_level(key)
            ratio = (
                (discontent - rules.discontent_min) / span
                if span > 0
                else 0.0
            )
            support_item = _SUPPORT.people[faction.support_key]
            entries.append(
                {
                    "key": key,
                    "label": faction.label,
                    "icon": support_item.icon,
                    "level": level,
                    "level_label": _CATALOG.faction_level_labels[level],
                    "value": discontent,
                    "value_text": render(
                        _SCREEN["faction_discontent_format"],
                        value=_format_number(discontent),
                        max=maximum,
                    ),
                    "debuff": debuff.label if debuff is not None else "",
                    "debuff_text": (
                        debuff.label
                        if debuff is not None
                        else _SCREEN["faction_no_debuff"]
                    ),
                    "debuff_description": (
                        debuff.description if debuff is not None else ""
                    ),
                    "ratio": max(0.0, min(1.0, ratio)),
                }
            )
        return entries

    def _coup_info(self) -> dict[str, object]:
        """Текущий риск переворота, финансирование МВД и итог попытки."""

        state = self.state
        if state is None:
            return {}
        probability = _COUP.probability
        level = state.institution_funding.get(
            probability.funding_key, probability.funding_min
        )
        info: dict[str, object] = {
            "funding_text": render(
                _SCREEN["coup_funding_format"],
                level=level,
                max=probability.funding_max,
            ),
            "has_risk": False,
            "has_attempt": False,
        }
        risk = state.current_coup_risk()
        if risk is not None:
            faction_key, chance = risk
            info.update(
                {
                    "has_risk": True,
                    "risk_faction": state.faction_definition(
                        faction_key
                    ).label,
                    "risk_chance": _format_percent(chance),
                    "risk_chance_text": render(
                        _SCREEN["coup_chance_format"],
                        percent=_format_percent(chance),
                    ),
                    "risk_ratio": max(0.0, min(1.0, float(chance))),
                    "risk_discontent_text": render(
                        _SCREEN["faction_discontent_format"],
                        value=_format_number(
                            state.faction_discontent_value(faction_key)
                        ),
                        max=_format_number(_FACTIONS.discontent_max),
                    ),
                }
            )
        attempt = state.last_coup_attempt
        if attempt is not None:
            faction = state.faction_definition(attempt.faction)
            outcome = _COUP.success if attempt.success else _COUP.failure
            info.update(
                {
                    "has_attempt": True,
                    "attempt_success": attempt.success,
                    "attempt_outcome": render(
                        _CATALOG.messages[outcome.message_key],
                        faction=faction.label,
                    ),
                    "attempt_meta": render(
                        _SCREEN["coup_attempt_format"],
                        turn=attempt.turn,
                        chance=_format_percent(attempt.chance),
                        roll=_format_percent(attempt.roll),
                    ),
                }
            )
        return info

    # --------------------------------------------------------------- разметка

    def _layout(self) -> tuple[pygame.Rect, pygame.Rect, list[dict[str, object]]]:
        """Возвращает области заголовка, панели и строк поддержки."""

        content = self.content_rect()
        header = pygame.Rect(
            content.left,
            content.top,
            content.width,
            HEADER_H,
        )
        body = self._body_rect()
        entries = self._support_entries()
        column_w = (body.width - 2 * PANEL_PAD - COLUMN_GAP) // 2
        left_x = body.left + PANEL_PAD
        right_x = left_x + column_w + COLUMN_GAP
        rows_top = body.top + TABS_AREA_H + SUPPORT_HEADER_H
        section_rows = {"people": 0, "institutions": 0}
        positioned: list[dict[str, object]] = []
        for entry in entries:
            section = str(entry["section"])
            index = section_rows[section]
            section_rows[section] = index + 1
            x = left_x if section == "people" else right_x
            rect = pygame.Rect(
                x,
                rows_top + index * (ROW_H + ROW_GAP),
                column_w,
                ROW_H,
            )
            positioned.append({**entry, "rect": rect})
        return header, body, positioned

    def _faction_layout(
        self,
    ) -> tuple[pygame.Rect, list[tuple[dict[str, object], pygame.Rect]]]:
        body = self._body_rect()
        column_w = (body.width - 2 * PANEL_PAD - COLUMN_GAP) // 2
        left_x = body.left + PANEL_PAD
        rows_top = body.top + TABS_AREA_H + SECTION_HEADER_H
        cards: list[tuple[dict[str, object], pygame.Rect]] = []
        for index, entry in enumerate(self._faction_entries()):
            row, column = divmod(index, 2)
            rect = pygame.Rect(
                left_x + column * (column_w + COLUMN_GAP),
                rows_top + row * (FACTION_ROW_H + FACTION_GAP),
                column_w,
                FACTION_ROW_H,
            )
            cards.append((entry, rect))
        return body, cards

    def _coup_rects(self) -> tuple[pygame.Rect, pygame.Rect, pygame.Rect]:
        body = self._body_rect()
        width = body.width - 2 * PANEL_PAD
        x = body.left + PANEL_PAD
        top = body.top + TABS_AREA_H + SECTION_HEADER_H
        risk = pygame.Rect(x, top, width, COUP_RISK_H)
        last = pygame.Rect(x, risk.bottom + COUP_GAP, width, COUP_LAST_H)
        return body, risk, last

    def on_enter(self) -> None:
        self._sync_tabs()
        self._sync_notice()

    def on_new_game(self) -> None:
        """Сбрасывает вкладку, уведомление и подписи при старте партии."""

        self.active_key = "support"
        self.notice = ""
        self._notice_signature = None
        self._sync_tabs()

    def _sync_notice(self) -> None:
        """Однократно уведомляет об итоге переворота текущего хода."""

        state = self.state
        if state is None:
            self._notice_signature = None
            return
        attempt = state.last_coup_attempt
        if attempt is None:
            return
        faction = _FACTIONS.factions.get(attempt.faction)
        if faction is None:
            return
        outcome = _COUP.success if attempt.success else _COUP.failure
        text = render(
            _CATALOG.messages[outcome.message_key],
            faction=faction.label,
        )
        if text not in state.reports:
            return
        signature = (
            state.turn,
            attempt.turn,
            attempt.faction,
            attempt.success,
            text,
        )
        if signature == self._notice_signature:
            return
        self._notice_signature = signature
        self.notify(text, error=attempt.success)

    # -------------------------------------------------------------- события

    def handle_event(self, event: pygame.event.Event) -> None:
        buttons = [button for _key, button in self.tab_buttons]
        self.handle_buttons(event, buttons)

    def update(self, dt: float) -> None:
        self._sync_tabs()
        if self.state is not None:
            self._sync_notice()

    # -------------------------------------------------------------- отрисовка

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
            context = politics_cfg.build_context(self.state)
            subtitle = (
                f"{render(_SCREEN['state_hint'], **context)} · {subtitle}"
            )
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

    def _draw_section_heading(
        self,
        surface: pygame.Surface,
        body: pygame.Rect,
        title: str,
        hint: str,
    ) -> None:
        top = body.top + TABS_AREA_H
        ui.SectionTitle.draw(
            surface,
            self.app.fonts,
            (body.left + PANEL_PAD, top + 4),
            title,
            body.width - 2 * PANEL_PAD,
            font_size=15,
        )
        font, line = ui.fit_text_line(
            hint,
            self.app.fonts,
            body.width - 2 * PANEL_PAD,
            preferred_size=12,
            min_size=9,
        )
        ui.draw_text(
            surface,
            line,
            font,
            C.TEXT_FAINT,
            (body.left + PANEL_PAD, top + 32),
        )

    def _draw_row(
        self, surface: pygame.Surface, row: dict[str, object]
    ) -> None:
        rect: pygame.Rect = row["rect"]
        ratio = float(row["ratio"])
        if ratio >= 0.5:
            accent = C.OK
        elif ratio >= 0.25:
            accent = C.WARNING
        else:
            accent = C.DANGER
        ui.draw_panel(surface, rect, C.PANEL_ALT, C.BORDER, radius=9)
        pygame.draw.rect(
            surface,
            accent,
            pygame.Rect(rect.left + 1, rect.top + 12, 3, rect.height - 24),
            border_radius=2,
        )

        icon_box = pygame.Rect(
            rect.left + 12,
            rect.top + (rect.height - ICON_SIZE) // 2,
            ICON_SIZE,
            ICON_SIZE,
        )
        ui.draw_icon_or_placeholder(
            surface,
            self.app.fonts,
            str(row["icon"]),
            icon_box,
            label=str(row["label"])[:1],
            color=C.TEXT_DIM,
            icon_color=accent,
            font_size=13,
        )

        value_font = self.app.fonts.get(13, bold=True)
        value_text = str(row["value_text"])
        value_x = rect.right - 14
        ui.draw_text(
            surface,
            value_text,
            value_font,
            C.TEXT,
            (value_x, rect.top + 12),
            anchor="topright",
        )
        text_x = icon_box.right + 10
        label_width = max(
            24,
            value_x - value_font.size(value_text)[0] - 12 - text_x,
        )
        label_font, label = ui.fit_text_line(
            str(row["label"]),
            self.app.fonts,
            label_width,
            preferred_size=15,
            min_size=10,
            bold=True,
        )
        ui.draw_text(
            surface,
            label,
            label_font,
            C.TEXT,
            (text_x, rect.top + 10),
        )
        bar = pygame.Rect(
            text_x,
            rect.top + 43,
            max(24, rect.right - 14 - text_x),
            BAR_H,
        )
        ui.draw_bar(surface, bar, ratio, accent)

    def _draw_faction_card(
        self,
        surface: pygame.Surface,
        entry: dict[str, object],
        rect: pygame.Rect,
    ) -> None:
        level = str(entry["level"])
        accent = _LEVEL_COLORS.get(level, C.TEXT_DIM)
        ui.draw_panel(surface, rect, C.PANEL_ALT, C.BORDER, radius=9)
        pygame.draw.rect(
            surface,
            accent,
            pygame.Rect(rect.left + 1, rect.top + 12, 3, rect.height - 24),
            border_radius=2,
        )
        icon_box = pygame.Rect(rect.left + 12, rect.top + 12, FACTION_ICON, FACTION_ICON)
        ui.draw_icon_or_placeholder(
            surface,
            self.app.fonts,
            str(entry["icon"]),
            icon_box,
            label=str(entry["label"])[:1],
            color=C.TEXT_DIM,
            icon_color=accent,
            font_size=12,
        )
        text_x = icon_box.right + 10
        text_right = rect.right - 12
        level_text = str(entry["level_label"])
        level_font = self.app.fonts.get(10, bold=True)
        ui.draw_text(
            surface,
            level_text,
            level_font,
            accent,
            (text_right, rect.top + 8),
            anchor="topright",
        )
        label_width = max(
            24,
            text_right - level_font.size(level_text)[0] - 10 - text_x,
        )
        label_font, label = ui.fit_text_line(
            str(entry["label"]),
            self.app.fonts,
            label_width,
            preferred_size=14,
            min_size=10,
            bold=True,
        )
        ui.draw_text(
            surface,
            label,
            label_font,
            C.TEXT,
            (text_x, rect.top + 6),
        )
        ui.draw_text(
            surface,
            str(entry["value_text"]),
            self.app.fonts.get(11),
            C.TEXT_DIM,
            (text_x, rect.top + 26),
        )
        bar = pygame.Rect(text_x, rect.top + 45, max(24, text_right - text_x), 8)
        ui.draw_bar(surface, bar, float(entry["ratio"]), accent)
        has_debuff = bool(entry["debuff"])
        debuff_color = accent if has_debuff else C.TEXT_FAINT
        debuff_font, debuff_line = ui.fit_text_line(
            str(entry["debuff_text"]),
            self.app.fonts,
            max(24, text_right - text_x),
            preferred_size=12,
            min_size=9,
            bold=has_debuff,
        )
        ui.draw_text(
            surface,
            debuff_line,
            debuff_font,
            debuff_color,
            (text_x, rect.top + 62),
        )
        description = str(entry["debuff_description"])
        if has_debuff and description:
            desc_font, desc_line = ui.fit_text_line(
                description,
                self.app.fonts,
                max(24, text_right - text_x),
                preferred_size=10,
                min_size=8,
            )
            ui.draw_text(
                surface,
                desc_line,
                desc_font,
                C.TEXT_FAINT,
                (text_x, rect.top + 84),
            )

    def _draw_notice(
        self, surface: pygame.Surface, body: pygame.Rect
    ) -> None:
        notice = self.current_notice()
        if notice is None:
            return
        text, color = notice
        box = pygame.Rect(
            body.left + PANEL_PAD,
            body.bottom - 38,
            body.width - 2 * PANEL_PAD,
            28,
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

    def _draw_support(self, surface: pygame.Surface, body: pygame.Rect) -> None:
        self._draw_section_heading(
            surface,
            body,
            _SCREEN["support_title"],
            _SCREEN["support_hint"],
        )
        _header, _body, rows = self._layout()
        if not rows:
            ui.draw_text(
                surface,
                _SCREEN["empty"],
                self.app.fonts.get(14),
                C.TEXT_DIM,
                body.center,
                anchor="center",
            )
            return
        previous_clip = surface.get_clip()
        surface.set_clip(body)
        try:
            for row in rows:
                self._draw_row(surface, row)
        finally:
            surface.set_clip(previous_clip)

    def _draw_factions(self, surface: pygame.Surface, body: pygame.Rect) -> None:
        self._draw_section_heading(
            surface,
            body,
            _SCREEN["factions_title"],
            _SCREEN["factions_hint"],
        )
        _body, cards = self._faction_layout()
        if not cards:
            ui.draw_text(
                surface,
                _SCREEN["empty"],
                self.app.fonts.get(14),
                C.TEXT_DIM,
                body.center,
                anchor="center",
            )
            return
        previous_clip = surface.get_clip()
        surface.set_clip(body)
        try:
            for entry, rect in cards:
                self._draw_faction_card(surface, entry, rect)
        finally:
            surface.set_clip(previous_clip)

    def _draw_coup(self, surface: pygame.Surface, body: pygame.Rect) -> None:
        self._draw_section_heading(
            surface,
            body,
            _SCREEN["coup_title"],
            _SCREEN["coup_hint"],
        )
        _body, risk_rect, last_rect = self._coup_rects()
        info = self._coup_info()
        ui.draw_panel(surface, risk_rect, C.PANEL_ALT, C.BORDER, radius=9)
        if info.get("has_risk"):
            accent = C.DANGER
            ui.draw_text(
                surface,
                str(info["risk_faction"]),
                self.app.fonts.get(17, bold=True),
                accent,
                (risk_rect.left + 18, risk_rect.top + 14),
            )
            chance_text = str(info["risk_chance_text"])
            chance_font = self.app.fonts.get(13, bold=True)
            ui.draw_text(
                surface,
                chance_text,
                chance_font,
                C.TEXT,
                (risk_rect.right - 18, risk_rect.top + 16),
                anchor="topright",
            )
            bar = pygame.Rect(
                risk_rect.left + 18,
                risk_rect.top + 54,
                risk_rect.width - 36,
                10,
            )
            ui.draw_bar(surface, bar, float(info["risk_ratio"]), accent)
            ui.draw_text(
                surface,
                str(info["risk_discontent_text"]),
                self.app.fonts.get(12),
                C.TEXT_DIM,
                (risk_rect.left + 18, risk_rect.top + 76),
            )
            ui.draw_text(
                surface,
                str(info["funding_text"]),
                self.app.fonts.get(12),
                C.TEXT_DIM,
                (risk_rect.left + 18, risk_rect.top + 102),
            )
        else:
            ui.draw_text(
                surface,
                _SCREEN["coup_risk_none"],
                self.app.fonts.get(15),
                C.OK,
                risk_rect.center,
                anchor="center",
            )

        ui.draw_panel(surface, last_rect, C.PANEL_ALT, C.BORDER, radius=9)
        ui.draw_text(
            surface,
            _SCREEN["coup_last_title"],
            self.app.fonts.get(13, bold=True),
            C.GOLD,
            (last_rect.left + 18, last_rect.top + 14),
        )
        if info.get("has_attempt"):
            success = bool(info["attempt_success"])
            color = C.DANGER if success else C.OK
            font, outcome = ui.fit_text_line(
                str(info["attempt_outcome"]),
                self.app.fonts,
                last_rect.width - 36,
                preferred_size=16,
                min_size=10,
                bold=True,
            )
            ui.draw_text(
                surface,
                outcome,
                font,
                color,
                (last_rect.left + 18, last_rect.top + 48),
            )
            ui.draw_text(
                surface,
                str(info["attempt_meta"]),
                self.app.fonts.get(12),
                C.TEXT_DIM,
                (last_rect.left + 18, last_rect.top + 82),
            )
        else:
            ui.draw_text(
                surface,
                _SCREEN["coup_last_none"],
                self.app.fonts.get(14),
                C.TEXT_DIM,
                (last_rect.left + 18, last_rect.top + 54),
            )

    def draw(self, surface: pygame.Surface) -> None:
        self._draw_header(surface)
        _header, body, _rows = self._layout()
        ui.draw_panel(surface, body, C.PANEL, C.BORDER, radius=10)
        for _key, button in self.tab_buttons:
            button.draw(surface, self.app.fonts)
        if self.state is None:
            ui.draw_text(
                surface,
                _SCREEN["no_game"],
                self.app.fonts.get(18),
                C.TEXT_DIM,
                body.center,
                anchor="center",
            )
            return
        if self.active_key == "factions":
            self._draw_factions(surface, body)
        elif self.active_key == "coup":
            self._draw_coup(surface, body)
        else:
            self._draw_support(surface, body)
        self._draw_notice(surface, body)
