"""Отрисовка экрана проектов: карточки, шапка, полосы прокрутки.

Выделено из ``game.screens.realm.projects`` в миксин ``ProjectsScreenDraw``.
"""

from __future__ import annotations

import pygame

import game.config as C
from game.campaign.state import MANPOWER_LABELS, UNITS
from game.core.content import render
from game.politics import projects
from game.politics.projects import CATALOG, ProjectBuilding
from game.presentation import ui
from game.screens.realm.projects.base import (
    _SCREEN,
)


class ProjectsScreenDraw:
    """Миксин отрисовки вкладок, групп и карточек проектов."""

    def _draw_header(self, surface: pygame.Surface, context: dict[str, str]) -> None:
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
        for _key, button in self.tab_buttons:
            button.draw(surface, self.app.fonts)

    def _draw_selectors(self, surface: pygame.Surface) -> None:
        if self._show_province_selector():
            self.province_button.draw(surface, self.app.fonts)
        if self._show_target_selector():
            self.target_button.draw(surface, self.app.fonts)

    def _draw_summary(
        self,
        surface: pygame.Surface,
        tab,
        context: dict[str, str],
    ) -> None:
        box = self.summary_rect
        ui.draw_text(
            surface,
            _SCREEN["summary_title"].upper(),
            self.app.fonts.get(10, bold=True),
            C.GOLD,
            (box.left, box.top),
        )
        ui.draw_text(
            surface,
            tab.hint or _SCREEN["scroll_hint"],
            self.app.fonts.get(10),
            C.TEXT_FAINT,
            (box.right, box.top),
            anchor="topright",
        )
        text_rect = pygame.Rect(
            box.left, box.top + 22, box.width, box.height - 22
        )
        ui.draw_fitted_text(
            surface,
            render(tab.summary, **context),
            self.app.fonts,
            C.TEXT,
            text_rect,
            preferred_size=11,
            min_size=8,
            line_gap=2,
        )
        pygame.draw.line(
            surface,
            C.BORDER,
            (self.body_rect.left + 16, self.view_rect.top - 10),
            (self.body_rect.right - 16, self.view_rect.top - 10),
        )

    def _draw_group(
        self,
        surface: pygame.Surface,
        item: dict[str, object],
        view: pygame.Rect,
    ) -> None:
        y = int(view.top + float(item["y"]) - self.scroll)
        title_h = int(item["title_h"])
        if y + title_h > view.bottom or y < view.top - 80:
            return
        ui.SectionTitle.draw(
            surface,
            self.app.fonts,
            (view.left, y),
            str(item["title"]),
            view.width - 8,
            font_size=14,
        )
        desc_h = int(item["desc_h"])
        if desc_h > 0:
            desc_rect = pygame.Rect(
                view.left, y + title_h, view.width - 8, desc_h
            )
            ui.draw_fitted_text(
                surface,
                str(item["description"]),
                self.app.fonts,
                C.TEXT_DIM,
                desc_rect,
                preferred_size=11,
                min_size=9,
                line_gap=2,
            )

    def _draw_fact(
        self,
        surface: pygame.Surface,
        rect: pygame.Rect,
        y: int,
        label: str,
        value: str,
        *,
        value_color: tuple[int, int, int] = C.TEXT,
    ) -> None:
        label_font = self.app.fonts.get(10)
        ui.draw_text(
            surface,
            label,
            label_font,
            C.TEXT_FAINT,
            (rect.left + 16, y),
        )
        available = max(
            30,
            rect.width - 32 - label_font.size(label)[0] - 12,
        )
        value_font, value_text = ui.fit_text_line(
            value,
            self.app.fonts,
            available,
            preferred_size=11,
            min_size=8,
            bold=True,
        )
        ui.draw_text(
            surface,
            value_text,
            value_font,
            value_color,
            (rect.right - 16, y - 1),
            anchor="topright",
        )

    def _draw_card_header(
        self,
        surface: pygame.Surface,
        rect: pygame.Rect,
        icon: str,
        name: str,
        subtitle: str,
    ) -> None:
        hovered = rect.collidepoint(pygame.mouse.get_pos())
        ui.draw_panel(
            surface,
            rect,
            C.PANEL_ALT if hovered else C.PANEL,
            C.BORDER_STRONG if hovered else C.BORDER,
            radius=9,
        )
        pygame.draw.rect(
            surface,
            C.GOLD,
            pygame.Rect(rect.left + 8, rect.top + 12, 3, 36),
            border_radius=2,
        )
        icon_box = pygame.Rect(rect.left + 18, rect.top + 12, 36, 36)
        ui.draw_icon_or_placeholder(
            surface,
            self.app.fonts,
            icon,
            icon_box,
            label=name[:1],
            color=C.GOLD_DARK,
            icon_color=C.GOLD,
            font_size=14,
        )
        text_x = icon_box.right + 10
        text_w = max(40, rect.right - 14 - text_x)
        name_font, name_text = ui.fit_text_line(
            name,
            self.app.fonts,
            text_w,
            preferred_size=15,
            min_size=10,
            bold=True,
        )
        ui.draw_text(surface, name_text, name_font, C.TEXT, (text_x, rect.top + 8))
        if subtitle:
            sub_font, sub_text = ui.fit_text_line(
                subtitle,
                self.app.fonts,
                text_w,
                preferred_size=10,
                min_size=8,
            )
            ui.draw_text(
                surface,
                sub_text,
                sub_font,
                C.TEXT_FAINT,
                (text_x, rect.top + 30),
            )

    def _draw_action_row(
        self,
        surface: pygame.Surface,
        rect: pygame.Rect,
        button: ui.Button,
        note: str,
        note_color: tuple[int, int, int],
        separator_y: int,
    ) -> None:
        pygame.draw.line(
            surface,
            C.BORDER,
            (rect.left + 16, separator_y),
            (rect.right - 16, separator_y),
        )
        button.rect = self._card_button_rect(rect)
        button.draw(surface, self.app.fonts)
        note_w = button.rect.left - 10 - (rect.left + 16)
        if note and note_w > 40:
            font, line = ui.fit_text_line(
                note,
                self.app.fonts,
                note_w,
                preferred_size=11,
                min_size=8,
            )
            ui.draw_text(
                surface,
                line,
                font,
                note_color,
                (rect.left + 16, button.rect.centery),
                anchor="midleft",
            )

    def _building_status(self, building: ProjectBuilding, province) -> tuple[str, str]:
        """Строка состояния проекта в выбранной провинции и её цвет."""

        rules = CATALOG.rules
        if self.state is None or province is None:
            return rules.no_provinces, C.TEXT_FAINT
        status = projects.project_status(
            self.state, province.key, building.key
        )
        record = projects.building_record(
            self.state, province.key, building.key
        )
        if status == "building" and record is not None:
            return (
                render(
                    rules.building_note_format,
                    turns=int(record.get("turns_left", 0)),
                    province=province.name,
                ),
                C.WARNING,
            )
        if status == "built":
            return render(rules.built_note_format, province=province.name), C.OK
        return rules.ready_note_label, C.TEXT_DIM

    def _draw_building_card(
        self, surface: pygame.Surface, building: ProjectBuilding, rect: pygame.Rect
    ) -> None:
        rules = CATALOG.rules
        self._draw_card_header(
            surface, rect, building.icon, building.name, building.subtitle
        )
        desc_rect = pygame.Rect(
            rect.left + 16, rect.top + 54, rect.width - 32, 54
        )
        ui.draw_fitted_text(
            surface,
            building.description,
            self.app.fonts,
            C.TEXT_DIM,
            desc_rect,
            preferred_size=11,
            min_size=9,
            line_gap=2,
        )
        pygame.draw.line(
            surface,
            C.BORDER,
            (rect.left + 16, rect.top + 112),
            (rect.right - 16, rect.top + 112),
        )
        facts: list[tuple[str, str, tuple[int, int, int]]] = [
            (
                rules.price_label,
                projects.cost_text(building, self.state),
                C.MONEY,
            ),
            (rules.terms_label, projects.turns_text(building), C.TEXT),
            (rules.effect_label, projects.effect_text(building), C.TEXT),
        ]
        if building.is_enemy and self.state is not None:
            nation = self.state.nations.get(self.state.project_target)
            target_name = nation.name if nation is not None else rules.no_target
            facts.append(
                (
                    rules.target_label,
                    render(rules.target_fact_format, nation=target_name),
                    C.WARNING,
                )
            )
        status_text, status_color = self._building_status(
            building, self._selected_province()
        )
        facts.append((rules.status_label, status_text, status_color))
        for index, (label, value, color) in enumerate(facts):
            self._draw_fact(
                surface,
                rect,
                rect.top + 120 + index * 18,
                label,
                value,
                value_color=color,
            )
        button = self.build_buttons[building.key]
        province_key = self.selected_province_key
        reason = (
            projects.project_block_reason(
                self.state, building.key, province_key
            )
            if self.state is not None and province_key
            else rules.no_provinces
        )
        status = (
            projects.project_status(self.state, province_key, building.key)
            if self.state is not None and province_key
            else "none"
        )
        if status in {"building", "built"}:
            note = status_text
            note_color = status_color
        elif reason:
            note = reason
            note_color = C.DANGER
        else:
            note = projects.cost_text(building, self.state)
            note_color = C.TEXT_DIM
        self._draw_action_row(
            surface,
            rect,
            button,
            note,
            note_color,
            rect.top + 232,
        )

    def _unit_people_text(self, unit, count: int = 1) -> str:
        return CATALOG.rules.people_separator.join(
            f"{amount * count} {MANPOWER_LABELS.get(kind, kind).lower()}"
            for kind, amount in unit.manpower_cost.items()
            if amount > 0
        )

    def _draw_unit_card(
        self, surface: pygame.Surface, key: str, rect: pygame.Rect
    ) -> None:
        rules = CATALOG.rules
        unit = UNITS[key]
        self._draw_card_header(
            surface, rect, unit.icon, unit.name, rules.unit_subtitle
        )
        desc_rect = pygame.Rect(
            rect.left + 16, rect.top + 54, rect.width - 32, 46
        )
        ui.draw_fitted_text(
            surface,
            unit.description,
            self.app.fonts,
            C.TEXT_DIM,
            desc_rect,
            preferred_size=11,
            min_size=9,
            line_gap=2,
        )
        pygame.draw.line(
            surface,
            C.BORDER,
            (rect.left + 16, rect.top + 106),
            (rect.right - 16, rect.top + 106),
        )
        quantity = self.recruit_quantity()
        count = self.state.army.get(key, 0) if self.state is not None else 0
        if self.state is not None:
            money_cost, mana_cost = self.state.inflated_price(
                unit.money_cost, unit.mana_cost
            )
        else:
            money_cost, mana_cost = unit.money_cost, unit.mana_cost
        money_cost *= quantity
        mana_cost *= quantity
        facts = [
            (
                rules.recruit_price_label,
                projects.price_text(money_cost, mana_cost),
                C.MONEY,
            ),
            (
                rules.recruit_people_label,
                render(
                    rules.recruit_people_format,
                    people=self._unit_people_text(unit, quantity),
                ),
                C.MANPOWER,
            ),
            (
                rules.recruit_power_label,
                render(
                    rules.recruit_power_format,
                    power=unit.power * quantity,
                ),
                C.TEXT,
            ),
            (
                rules.recruit_upkeep_label,
                render(
                    rules.recruit_upkeep_format,
                    upkeep=unit.upkeep * quantity,
                ),
                C.DANGER,
            ),
            (
                rules.recruit_count_label,
                render(rules.recruit_count_format, count=count),
                C.GOLD,
            ),
        ]
        for index, (label, value, color) in enumerate(facts):
            self._draw_fact(
                surface,
                rect,
                rect.top + 114 + index * 18,
                label,
                value,
                value_color=color,
            )
        button = self.recruit_buttons[key]
        reason = (
            self.state.recruit_block_reason(key, quantity)
            if self.state is not None
            else rules.no_game
        )
        if reason:
            note = reason
            note_color = C.DANGER
        else:
            note = rules.recruit_ready_label
            note_color = C.OK
        self._draw_action_row(
            surface,
            rect,
            button,
            note,
            note_color,
            rect.top + 206,
        )

    def _draw_quantity_bar(self, surface: pygame.Surface) -> None:
        """Рисует строку выбора количества найма и подсказку масштаба."""

        quantity_rules = self.quantity_rules
        bar = self.quantity_rect
        ui.draw_panel(surface, bar, C.PANEL_ALT, C.BORDER, radius=8)
        label_w = max(20, self.quantity_minus.rect.left - bar.left - 18)
        label_font, label = ui.fit_text_line(
            quantity_rules.label,
            self.app.fonts,
            label_w,
            preferred_size=12,
            min_size=9,
            bold=True,
        )
        ui.draw_text(
            surface,
            label,
            label_font,
            C.TEXT_DIM,
            (bar.left + 10, bar.centery),
            anchor="midleft",
        )
        self.quantity_minus.draw(surface, self.app.fonts)
        self.quantity_field.draw(surface, self.app.fonts)
        self.quantity_plus.draw(surface, self.app.fonts)
        hint_left = self.quantity_plus.rect.right + 12
        hint_rect = pygame.Rect(
            hint_left,
            bar.top,
            max(0, bar.right - 10 - hint_left),
            bar.height,
        )
        if hint_rect.width < 20:
            return
        hint = render(
            quantity_rules.scale_hint_format,
            count=self.recruit_quantity(),
        )
        hint_font, hint_line = ui.fit_text_line(
            hint,
            self.app.fonts,
            hint_rect.width,
            preferred_size=11,
            min_size=8,
        )
        ui.draw_text(
            surface,
            hint_line,
            hint_font,
            C.TEXT_DIM,
            (hint_rect.left, bar.centery),
            anchor="midleft",
        )

    def _draw_scrollbar(self, surface: pygame.Surface, total: float) -> None:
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
            self.body_rect.left + 16,
            self.body_rect.bottom - 42,
            self.body_rect.width - 44,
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
        context = self._context()
        self._draw_header(surface, context)
        ui.draw_panel(surface, self.body_rect, C.PANEL, C.BORDER, radius=10)
        if self.state is None:
            ui.draw_text(
                surface,
                _SCREEN["no_game"],
                self.app.fonts.get(18),
                C.TEXT_DIM,
                self.body_rect.center,
                anchor="center",
            )
            return
        tab = CATALOG.tab(self.active_key)
        if self._show_selectors():
            self._draw_selectors(surface)
        self._draw_summary(surface, tab, context)
        items, total = self._layout()
        self._content_height = total
        view = self.view_rect
        if not items:
            ui.draw_text(
                surface,
                _SCREEN["empty"],
                self.app.fonts.get(14),
                C.TEXT_DIM,
                view.center,
                anchor="center",
            )
            return
        previous_clip = surface.get_clip()
        surface.set_clip(view)
        try:
            for item in items:
                kind = item["kind"]
                if kind == "group":
                    self._draw_group(surface, item, view)
                    continue
                rect = item["rect"]
                if not rect.colliderect(view):
                    continue
                if kind == "building":
                    self._draw_building_card(
                        surface, CATALOG.buildings[str(item["key"])], rect
                    )
                else:
                    self._draw_unit_card(surface, str(item["key"]), rect)
        finally:
            surface.set_clip(previous_clip)
        if self._show_quantity():
            self._draw_quantity_bar(surface)
        self._draw_scrollbar(surface, total)
        self._draw_notice(surface)
