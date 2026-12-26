"""Отрисовка экрана обороны: конструктор, детали, карточки и академии."""

from __future__ import annotations

import pygame

import game.config as C
from game.army import military
from game.army.military import CATALOG, AcademyDef
from game.army.units import UNITS
from game.core.content import render
from game.politics.projects import price_text
from game.presentation import ui
from game.screens.command.military.base import (
    _SCREEN,
    ACADEMY_BUTTON_W,
    ACADEMY_GAP,
    ACADEMY_ROW_H,
    COMP_HEADER_Y,
    COMP_ROW_H,
    CREATE_W,
    DISBAND_W,
    MOVE_W,
    PRESET_TITLE_W,
    TOGGLE_W,
)
from game.society import demography as demography_cfg


class MilitaryScreenDraw:
    """Миксин отрисовки всех областей экрана обороны."""

    def _draw_header(
        self, surface: pygame.Surface, context: dict[str, str]
    ) -> None:
        """Заголовок, подзаголовок и кнопки вкладок."""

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
        for _key, button in self.tab_buttons:
            button.draw(surface, self.app.fonts)

    def _draw_selectors(self, surface: pygame.Surface) -> None:
        """Округ, цель наступления и кнопка атаки."""

        self.district_button.draw(surface, self.app.fonts)
        self.target_button.draw(surface, self.app.fonts)
        self.attack_button.draw(surface, self.app.fonts)

    def _draw_hint(self, surface: pygame.Surface) -> None:
        """Строка подсказки об округе и правилах боёв."""

        if self.state is None:
            return
        district = self._selected_district()
        province_name = district.name if district is not None else "—"
        district_name = (
            military.district_name(self.state, self.selected_district_key)
            if self.selected_district_key
            else "—"
        )
        left_text = render(
            _SCREEN["district_hint"],
            district=district_name,
            province=province_name,
        )
        font, line = ui.fit_text_line(
            left_text,
            self.app.fonts,
            self.hint_rect.width // 2 - 8,
            preferred_size=11,
            min_size=8,
        )
        ui.draw_text(
            surface,
            line,
            font,
            C.TEXT_FAINT,
            (self.hint_rect.left, self.hint_rect.top),
        )
        font, line = ui.fit_text_line(
            _SCREEN["battle_hint"],
            self.app.fonts,
            self.hint_rect.width // 2 - 8,
            preferred_size=11,
            min_size=8,
        )
        ui.draw_text(
            surface,
            line,
            font,
            C.TEXT_FAINT,
            (self.hint_rect.right, self.hint_rect.top),
            anchor="topright",
        )

    def _draw_types_panel(self, surface: pygame.Surface) -> None:
        """Левая панель со списком типов подразделений."""

        panel = self.left_rect
        ui.draw_panel(surface, panel, C.PANEL_ALT, C.BORDER, radius=10)
        ui.draw_text(
            surface,
            _SCREEN["types_title"].upper(),
            self.app.fonts.get(10, bold=True),
            C.GOLD,
            (panel.left + 12, panel.top + 12),
        )
        for button in self.type_buttons.values():
            button.draw(surface, self.app.fonts)

    def _draw_details(self, surface: pygame.Surface) -> None:
        """Карточка выбранного типа подразделения."""

        rect = self.details_rect
        ui.draw_panel(surface, rect, C.PANEL_ALT, C.BORDER, radius=10)
        definition = self._type_definition()
        if definition is None:
            ui.draw_text(
                surface,
                _SCREEN["select_type"],
                self.app.fonts.get(14),
                C.TEXT_DIM,
                rect.center,
                anchor="center",
            )
            return
        icon_box = pygame.Rect(rect.left + 14, rect.top + 12, 44, 44)
        ui.draw_icon_or_placeholder(
            surface,
            self.app.fonts,
            definition.icon,
            icon_box,
            label=definition.name[:1],
            color=C.GOLD_DARK,
            icon_color=C.GOLD,
            font_size=16,
        )
        text_x = icon_box.right + 12
        text_w = rect.right - 16 - text_x
        font, line = ui.fit_text_line(
            definition.name,
            self.app.fonts,
            text_w,
            preferred_size=17,
            min_size=12,
            bold=True,
        )
        ui.draw_text(surface, line, font, C.TEXT, (text_x, rect.top + 10))
        desc_rect = pygame.Rect(
            text_x, rect.top + 34, text_w, 38
        )
        ui.draw_fitted_text(
            surface,
            definition.description,
            self.app.fonts,
            C.TEXT_DIM,
            desc_rect,
            preferred_size=11,
            min_size=8,
            line_gap=2,
        )
        price = military.formation_cost(definition, self.state)
        facts = [
            (f"{_SCREEN['cost_label']}: {price}", C.GOLD),
            (
                (
                    f"{_SCREEN['status_label']}: "
                    f"{definition.optimal_min}–{definition.optimal_max}"
                ),
                C.TEXT_DIM,
            ),
        ]
        if definition.base:
            facts.append(
                (
                    (
                        f"{_SCREEN['scale_label']}: "
                        f"{CATALOG.rules.squad_staff_size} чел./ед."
                    ),
                    C.TEXT_DIM,
                )
            )
        joined = " · ".join(text for text, _color in facts)
        font, fitted = ui.fit_text_line(
            joined,
            self.app.fonts,
            rect.width - 28,
            preferred_size=11,
            min_size=8,
            bold=True,
        )
        ui.draw_text(
            surface,
            fitted,
            font,
            C.GOLD,
            (rect.left + 14, rect.bottom - 16),
            anchor="midleft",
        )
        if not definition.base:
            note_rect = pygame.Rect(
                rect.left + 14,
                rect.top + COMP_HEADER_Y + 4,
                rect.width - 28,
                72,
            )
            ui.draw_fitted_text(
                surface,
                _SCREEN["composition_base_only"],
                self.app.fonts,
                C.TEXT_DIM,
                note_rect,
                preferred_size=12,
                min_size=9,
                line_gap=2,
            )
            return
        inner_left = rect.left + 14
        header_y = rect.top + COMP_HEADER_Y
        title_font, title_line = ui.fit_text_line(
            _SCREEN["shares_title"],
            self.app.fonts,
            PRESET_TITLE_W - 8,
            preferred_size=11,
            min_size=9,
            bold=True,
        )
        ui.draw_text(
            surface,
            title_line,
            title_font,
            C.GOLD,
            (inner_left, header_y + COMP_ROW_H // 2),
            anchor="midleft",
        )
        field = self.shares_step_field
        ui.draw_text(
            surface,
            _SCREEN["shares_step_label"],
            self.app.fonts.get(11, bold=True),
            C.TEXT_DIM,
            (field.rect.left - 8, field.rect.centery),
            anchor="midright",
        )
        field.draw(surface, self.app.fonts)
        self.sex_button.draw(surface, self.app.fonts)
        self.age_button.draw(surface, self.app.fonts)
        for (kind, key), label_rect in self._share_label_rects.items():
            if kind == "sex":
                labels = demography_cfg.CATALOG.sexes.labels
                shares = self.sex_shares
            else:
                labels = demography_cfg.CATALOG.age_groups.short_labels
                shares = self.age_shares
            caption = render(
                _SCREEN["share_format"],
                label=labels.get(key, key),
                percent=shares.get(key, 0),
            )
            label_font, label_line = ui.fit_text_line(
                caption,
                self.app.fonts,
                label_rect.width,
                preferred_size=11,
                min_size=8,
                bold=True,
            )
            ui.draw_text(
                surface,
                label_line,
                label_font,
                C.TEXT,
                (label_rect.left + 6, label_rect.centery),
                anchor="midleft",
            )
        for button in self.share_buttons.values():
            button.draw(surface, self.app.fonts)

    def _draw_constructor_list(self, surface: pygame.Surface) -> None:
        """Прокручиваемый список подразделений и доступных сил."""

        view = self.list_view_rect
        panel = pygame.Rect(
            self.right_rect.left,
            self.details_rect.bottom + 4,
            self.right_rect.width,
            self.action_rect.top - self.details_rect.bottom - 4,
        )
        ui.draw_panel(surface, panel, C.PANEL, C.BORDER, radius=10)
        previous = surface.get_clip()
        surface.set_clip(view)
        try:
            if not self._items:
                ui.draw_text(
                    surface,
                    _SCREEN["no_district"],
                    self.app.fonts.get(13),
                    C.TEXT_DIM,
                    view.center,
                    anchor="center",
                )
            for item in self._items:
                rect = item.get("rect")
                if not isinstance(rect, pygame.Rect) or not rect.colliderect(view):
                    continue
                kind = item["kind"]
                if kind == "section":
                    ui.SectionTitle.draw(
                        surface,
                        self.app.fonts,
                        (rect.left + 4, rect.top + 4),
                        str(item["title"]),
                        rect.width - 8,
                        font_size=12,
                    )
                elif kind == "note":
                    font, line = ui.fit_text_line(
                        str(item["text"]),
                        self.app.fonts,
                        rect.width - 8,
                        preferred_size=11,
                        min_size=8,
                    )
                    ui.draw_text(
                        surface,
                        line,
                        font,
                        C.TEXT_FAINT,
                        (rect.left + 8, rect.top + 4),
                    )
                elif kind == "formation":
                    self._draw_formation_row(surface, rect, item["formation"])
                elif kind == "unit":
                    self._draw_unit_row(surface, rect, item["instance"])
                elif kind == "child":
                    self._draw_child_row(surface, rect, item["formation"])
            for button in self._visible_constructor_buttons():
                button.draw(surface, self.app.fonts)
        finally:
            surface.set_clip(previous)
        self._draw_scrollbar(
            surface, view, self._constructor_content_height, self.scroll
        )

    def _draw_formation_row(self, surface, rect, formation) -> None:
        """Строка существующего подразделения в округе."""

        pygame.draw.rect(surface, C.PANEL_ALT, rect, border_radius=7)
        pygame.draw.rect(surface, C.BORDER, rect, width=1, border_radius=7)
        status_key = military.formation_status(self.state, formation)
        status = military.status_def(status_key).label
        definition = CATALOG.formations[formation.type]
        text = render(
            _SCREEN["formation_line_format"],
            name=formation.name,
            type=definition.name,
            status=status,
        )
        info = render(
            _SCREEN["status_line_format"],
            status=status,
            personnel=military.formation_personnel(self.state, formation),
            power=military.formation_power(self.state, formation),
        )
        text_w = rect.width - DISBAND_W - MOVE_W - 32
        font, line = ui.fit_text_line(
            text,
            self.app.fonts,
            text_w,
            preferred_size=12,
            min_size=8,
            bold=True,
        )
        ui.draw_text(surface, line, font, C.TEXT, (rect.left + 8, rect.top + 2))
        font, line = ui.fit_text_line(
            info,
            self.app.fonts,
            text_w,
            preferred_size=10,
            min_size=7,
        )
        ui.draw_text(
            surface, line, font, C.TEXT_DIM, (rect.left + 8, rect.top + 17)
        )

    def _draw_unit_row(self, surface, rect, instance) -> None:
        """Строка свободной боевой единицы."""

        pygame.draw.rect(surface, C.PANEL_ALT, rect, border_radius=7)
        pygame.draw.rect(surface, C.BORDER, rect, width=1, border_radius=7)
        unit = UNITS.get(instance.unit_key)
        name = unit.name if unit is not None else instance.unit_key
        modifier = military.modifier_label(military.modifier_for(instance))
        profile = render(
            _SCREEN["profile_format"],
            sex=demography_cfg.CATALOG.sexes.labels.get(
                instance.sex, instance.sex
            ),
            age=demography_cfg.CATALOG.age_groups.short_labels.get(
                instance.age_group, instance.age_group
            ),
            intelligence=demography_cfg.CATALOG.intelligence.labels.get(
                instance.intelligence, instance.intelligence
            ),
            strength=demography_cfg.CATALOG.strength.labels.get(
                instance.strength, instance.strength
            ),
        )
        text_w = rect.width - TOGGLE_W - 24
        font, line = ui.fit_text_line(
            f"{name} · {profile} · {modifier}",
            self.app.fonts,
            text_w,
            preferred_size=11,
            min_size=8,
            bold=True,
        )
        ui.draw_text(surface, line, font, C.TEXT, (rect.left + 8, rect.top + 2))
        if unit is not None:
            rps = f"{unit.advantage or '—'} / {unit.weakness or '—'}"
            font, line = ui.fit_text_line(
                f"{unit.specificity} · {rps}",
                self.app.fonts,
                text_w,
                preferred_size=9,
                min_size=7,
            )
            ui.draw_text(
                surface, line, font, C.TEXT_FAINT, (rect.left + 8, rect.top + 17)
            )

    def _draw_child_row(self, surface, rect, formation) -> None:
        """Строка дочернего подразделения для составного формирования."""

        pygame.draw.rect(surface, C.PANEL_ALT, rect, border_radius=7)
        pygame.draw.rect(surface, C.BORDER, rect, width=1, border_radius=7)
        definition = CATALOG.formations[formation.type]
        status = military.status_def(
            military.formation_status(self.state, formation)
        ).label
        text_w = rect.width - TOGGLE_W - 24
        text = render(
            _SCREEN["formation_line_format"],
            name=formation.name,
            type=definition.name,
            status=status,
        )
        font, line = ui.fit_text_line(
            text,
            self.app.fonts,
            text_w,
            preferred_size=12,
            min_size=8,
            bold=True,
        )
        ui.draw_text(surface, line, font, C.TEXT, (rect.left + 8, rect.top + 2))
        info = render(
            _SCREEN["status_line_format"],
            status=status,
            personnel=military.formation_personnel(self.state, formation),
            power=military.formation_power(self.state, formation),
        )
        font, line = ui.fit_text_line(
            info,
            self.app.fonts,
            text_w,
            preferred_size=10,
            min_size=7,
        )
        ui.draw_text(
            surface, line, font, C.TEXT_DIM, (rect.left + 8, rect.top + 17)
        )

    def _draw_actions(self, surface: pygame.Surface) -> None:
        """Нижняя строка конструктора: выбор, цена и создание."""

        rect = self.action_rect
        selected_count = (
            len(self.selected_units) + len(self.selected_children)
        )
        if self._create_reason:
            note = self._create_reason
            color = C.DANGER if selected_count else C.TEXT_FAINT
        else:
            price = self._create_price_text
            note = render(_SCREEN["create_cost_format"], price=price)
            color = C.GOLD
        note = f"{_SCREEN['selected_units_label']}: {selected_count} · {note}"
        available_w = rect.width - CREATE_W - 16
        font, line = ui.fit_text_line(
            note,
            self.app.fonts,
            available_w,
            preferred_size=11,
            min_size=8,
        )
        ui.draw_text(
            surface,
            line,
            font,
            color,
            (rect.left + 4, rect.centery),
            anchor="midleft",
        )
        self.create_button.draw(surface, self.app.fonts)

    def _draw_scrollbar(
        self,
        surface: pygame.Surface,
        view: pygame.Rect,
        total: float,
        scroll: float,
    ) -> None:
        """Полоса прокрутки списка."""

        max_scroll = max(0.0, total - view.height)
        if max_scroll <= 0 or total <= 0:
            return
        track = pygame.Rect(view.right - 3, view.top, 4, view.height)
        pygame.draw.rect(surface, C.BORDER, track, border_radius=2)
        thumb_h = max(
            28,
            min(track.height, int(track.height * view.height / total)),
        )
        span = max(1, track.height - thumb_h)
        ratio = scroll / max_scroll if max_scroll > 0 else 0.0
        thumb_y = track.top + int(span * ratio)
        pygame.draw.rect(
            surface,
            C.GOLD_DARK,
            pygame.Rect(track.x, thumb_y, track.width, thumb_h),
            border_radius=2,
        )

    def _draw_constructor(self, surface: pygame.Surface) -> None:
        """Отрисовка вкладки «Конструктор»."""

        self._draw_selectors(surface)
        self._draw_hint(surface)
        self._draw_types_panel(surface)
        self._draw_details(surface)
        self._draw_constructor_list(surface)
        self._draw_actions(surface)

    def _draw_academies(self, surface: pygame.Surface) -> None:
        """Отрисовка вкладки «Академии»."""

        if self.state is None:
            return
        self._layout_academies()
        body = self.body_rect
        pool = self.state.officer_pool
        pool_text = render(
            _SCREEN["academy_pool"],
            officers=int(pool.get("officer", 0)),
            generals=int(pool.get("general", 0)),
        )
        font, line = ui.fit_text_line(
            pool_text,
            self.app.fonts,
            body.width - 32,
            preferred_size=13,
            min_size=9,
            bold=True,
        )
        ui.draw_text(
            surface,
            line,
            font,
            C.GOLD,
            (body.left + 16, body.top + 16),
        )
        self.formation_button.draw(surface, self.app.fonts)
        self.assign_officer_button.draw(surface, self.app.fonts)
        self.assign_general_button.draw(surface, self.app.fonts)
        font, line = ui.fit_text_line(
            _SCREEN["academy_owned_bonus"],
            self.app.fonts,
            body.width - 32,
            preferred_size=10,
            min_size=8,
        )
        ui.draw_text(
            surface, line, font, C.TEXT_FAINT, (body.left + 16, body.top + 90)
        )

        view = self.academies_view_rect
        previous = surface.get_clip()
        surface.set_clip(view)
        try:
            for index, key in enumerate(CATALOG.academies_order):
                definition = CATALOG.academies[key]
                top = int(
                    view.top
                    + index * (ACADEMY_ROW_H + ACADEMY_GAP)
                    - self.academy_scroll
                )
                card = pygame.Rect(
                    view.left, top, view.width - 14, ACADEMY_ROW_H
                )
                if not card.colliderect(view):
                    continue
                self._draw_academy_card(surface, card, definition)
            for button in self._visible_academy_buttons():
                button.draw(surface, self.app.fonts)
        finally:
            surface.set_clip(previous)
        self._draw_scrollbar(
            surface,
            view,
            self._academy_content_height,
            self.academy_scroll,
        )

    def _draw_academy_card(
        self, surface: pygame.Surface, rect: pygame.Rect, definition: AcademyDef
    ) -> None:
        """Карточка офицерской академии."""

        ui.draw_panel(surface, rect, C.PANEL_ALT, C.BORDER, radius=9)
        icon_box = pygame.Rect(rect.left + 16, rect.top + 14, 50, 50)
        ui.draw_icon_or_placeholder(
            surface,
            self.app.fonts,
            definition.icon,
            icon_box,
            label=definition.name[:1],
            color=C.GOLD_DARK,
            icon_color=C.GOLD,
            font_size=18,
        )
        text_x = icon_box.right + 14
        button_space = ACADEMY_BUTTON_W + 34
        text_w = rect.right - text_x - button_space
        font, line = ui.fit_text_line(
            definition.name,
            self.app.fonts,
            text_w,
            preferred_size=16,
            min_size=11,
            bold=True,
        )
        ui.draw_text(surface, line, font, C.TEXT, (text_x, rect.top + 12))
        desc_rect = pygame.Rect(text_x, rect.top + 38, text_w, 42)
        ui.draw_fitted_text(
            surface,
            definition.description,
            self.app.fonts,
            C.TEXT_DIM,
            desc_rect,
            preferred_size=11,
            min_size=8,
            line_gap=2,
        )
        active = military.academy_is_active(self.state, definition.key)
        money_cost, mana_cost = (
            self.state.inflated_price(definition.money_cost, definition.mana_cost)
            if self.state is not None
            else (definition.money_cost, definition.mana_cost)
        )
        price = price_text(money_cost, mana_cost)
        if active:
            line1 = render(
                _SCREEN["academy_cycle_format"],
                turns=int(
                    military.academy_state(self.state, definition.key).get(
                        "turns_left", 0
                    )
                ),
                officers=definition.officers_per_cycle,
                generals=definition.generals_per_cycle,
            )
            line2 = render(
                _SCREEN["academy_upkeep_format"],
                upkeep=definition.upkeep,
                cycle=definition.cycle_turns,
            )
        else:
            line1 = render(
                _SCREEN["academy_open_format"],
                price=price,
                upkeep=definition.upkeep,
                cycle=definition.cycle_turns,
            )
            line2 = render(
                _SCREEN["academy_closed_format"],
                cycle=definition.cycle_turns,
                officers=definition.officers_per_cycle,
                generals=definition.generals_per_cycle,
            )
        for offset, text, color in (
            (88, line1, C.GOLD if active else C.TEXT),
            (108, line2, C.TEXT_DIM),
        ):
            font, fitted = ui.fit_text_line(
                text,
                self.app.fonts,
                rect.width - 32,
                preferred_size=11,
                min_size=8,
            )
            ui.draw_text(
                surface,
                fitted,
                font,
                color,
                (rect.left + 16, rect.top + offset),
            )
        button = self.academy_buttons.get(definition.key)
        if button is not None:
            reason = (
                ""
                if active
                else military.academy_block_reason(self.state, definition.key)
            )
            if reason:
                font, fitted = ui.fit_text_line(
                    reason,
                    self.app.fonts,
                    rect.width - ACADEMY_BUTTON_W - 48,
                    preferred_size=10,
                    min_size=8,
                )
                ui.draw_text(
                    surface,
                    fitted,
                    font,
                    C.DANGER,
                    (rect.left + 16, rect.bottom - 26),
                )

    def _draw_notice(self, surface: pygame.Surface) -> None:
        """Временное уведомление о результате действия."""

        notice = self.current_notice()
        if notice is None:
            return
        text, color = notice
        box = pygame.Rect(
            self.body_rect.left + 16,
            self.body_rect.bottom - 42,
            self.body_rect.width - 32,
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
        """Рисует заголовок, вкладки и активное содержимое."""

        context = self._context()
        self._draw_header(surface, context)
        ui.draw_panel(
            surface, self.body_rect, C.PANEL, C.BORDER, radius=10
        )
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
        if self.active_key == "constructor":
            self._draw_constructor(surface)
        else:
            self._draw_academies(surface)
        self._draw_notice(surface)
