"""Экран дипломатии: подарки, пакты, перемирия и требование дани."""

from __future__ import annotations

import pygame

import game.config as C
from game.agents.diplomacy import (
    DiplomacyAction,
    actions_for,
    pact_summary,
    perform_action,
)
from game.agents.diplomacy import action_icon as action_icon_name
from game.presentation import assets, ui
from game.screens.core.base import Screen
from game.world.nations import FOREIGN_NATION_KEYS, NATIONS


class DiplomacyScreen(Screen):
    """Подарки, пакты, перемирия и дань соседям."""

    title = "Дипломатия"

    def __init__(self, app) -> None:
        super().__init__(app)
        self.selected = FOREIGN_NATION_KEYS[0]
        self.scroll = 0
        self.result = ""
        self.result_error = False
        content = self.content_rect()
        self.world_btn = ui.Button(
            (content.right - 344, content.top + 10, 160, 38),
            "Карта мира",
            lambda: self.app.go("world"),
            font_size=14,
            icon="caro-asercion/astrolabe",
        )
        self.nations_btn = ui.Button(
            (content.right - 172, content.top + 10, 160, 38),
            "Державы",
            lambda: self.app.go("nations"),
            font_size=14,
            icon="delapouite/medieval-pavilion",
        )

    # --------------------------------------------------------------- данные

    def select(self, key: str) -> None:
        """Выбирает соседа для дипломатических действий."""

        if key in FOREIGN_NATION_KEYS:
            self.selected = key
            self.result = ""
            self.result_error = False

    def on_enter(self) -> None:
        if self.selected not in FOREIGN_NATION_KEYS:
            self.selected = FOREIGN_NATION_KEYS[0]
        self.scroll = max(0, min(self._max_scroll(), self.scroll))

    def on_new_game(self) -> None:
        self.selected = FOREIGN_NATION_KEYS[0]
        self.scroll = 0
        self.result = ""
        self.result_error = False
        self.notice = ""

    def _nation(self):
        if self.state is None:
            return None
        return self.state.nations.get(self.selected)

    # --------------------------------------------------------------- разметка

    def _layout(self) -> tuple[pygame.Rect, pygame.Rect]:
        content = self.content_rect()
        top = content.top + 64
        height = content.height - 78
        selector = pygame.Rect(content.left + 12, top, 286, height)
        detail = pygame.Rect(
            selector.right + C.PANEL_GAP,
            top,
            content.right - 12 - selector.right - C.PANEL_GAP,
            height,
        )
        return selector, detail

    def _selector_viewport(self) -> pygame.Rect:
        selector, _detail = self._layout()
        return pygame.Rect(
            selector.left + 8,
            selector.top + 30,
            selector.width - 16,
            selector.height - 38,
        )

    def _max_scroll(self) -> int:
        viewport = self._selector_viewport()
        gap = 8
        card_h = 96
        total = len(FOREIGN_NATION_KEYS) * card_h + max(0, len(FOREIGN_NATION_KEYS) - 1) * gap
        return max(0, total - viewport.height)

    def _cards(self) -> list[tuple[str, pygame.Rect]]:
        selector, _detail = self._layout()
        gap = 8
        card_h = 96
        self.scroll = max(0, min(self._max_scroll(), self.scroll))
        cards: list[tuple[str, pygame.Rect]] = []
        for index, key in enumerate(FOREIGN_NATION_KEYS):
            rect = pygame.Rect(
                selector.left + 14,
                selector.top + 34 + index * (card_h + gap) - self.scroll,
                selector.width - 28,
                card_h,
            )
            cards.append((key, rect))
        return cards

    def _description_rect(self, detail: pygame.Rect) -> pygame.Rect:
        """Область описания выбранной державы."""

        return pygame.Rect(detail.left + 22, detail.top + 70, detail.width - 44, 40)

    def _agenda_rect(self, detail: pygame.Rect) -> pygame.Rect:
        """Область цели выбранной державы."""

        return pygame.Rect(detail.left + 22, detail.top + 248, detail.width - 44, 28)

    def _action_rects(self) -> list[tuple[DiplomacyAction, pygame.Rect]]:
        _selector, detail = self._layout()
        actions = actions_for(self.state, self.selected) if self.state is not None else []
        gap = 12
        width = (detail.width - 44 - gap) // 2
        height = 118
        top = detail.top + 300
        result: list[tuple[DiplomacyAction, pygame.Rect]] = []
        for index, action in enumerate(actions):
            row, column = divmod(index, 2)
            result.append(
                (
                    action,
                    pygame.Rect(
                        detail.left + 22 + column * (width + gap),
                        top + row * (height + gap),
                        width,
                        height,
                    ),
                )
            )
        return result

    # --------------------------------------------------------------- события

    def handle_event(self, event: pygame.event.Event) -> None:
        if self.handle_buttons(event, (self.world_btn, self.nations_btn)):
            return
        if event.type == pygame.MOUSEWHEEL:
            selector, _detail = self._layout()
            if selector.collidepoint(pygame.mouse.get_pos()):
                self.scroll = max(
                    0, min(self._max_scroll(), self.scroll - int(event.y) * 48)
                )
            return
        if event.type != pygame.MOUSEBUTTONDOWN or event.button != 1:
            return
        viewport = self._selector_viewport()
        for key, rect in self._cards():
            if not rect.colliderect(viewport):
                continue
            if rect.collidepoint(event.pos):
                self.select(key)
                return
        for action, rect in self._action_rects():
            if rect.collidepoint(event.pos):
                self._apply(action)
                return

    def _apply(self, action: DiplomacyAction) -> None:
        if self.state is None:
            return
        ok, message = perform_action(self.state, self.selected, action.key)
        self.result = message
        self.result_error = not ok
        self.notify(message, error=not ok)

    # -------------------------------------------------------------- обновл.

    def update(self, dt: float) -> None:
        has_state = self.state is not None
        self.world_btn.enabled = has_state
        self.nations_btn.enabled = has_state

    # ------------------------------------------------------------- отрисовка

    def _draw_header(self, surface: pygame.Surface) -> None:
        content = self.content_rect()
        ui.draw_text(
            surface,
            "Дипломатия",
            self.app.fonts.get(26, bold=True),
            C.GOLD,
            (content.left + 16, content.top + 10),
        )
        subtitle = "Посольства, пакты и давление на соседей"
        if self.state is not None:
            subtitle = f"Ход {self.state.turn} · {self.state.date_label} · {subtitle}"
        ui.draw_text(
            surface,
            ui.ellipsize(subtitle, self.app.fonts.get(12), content.width - 400),
            self.app.fonts.get(12),
            C.TEXT_DIM,
            (content.left + 16, content.top + 42),
        )
        self.world_btn.draw(surface, self.app.fonts)
        self.nations_btn.draw(surface, self.app.fonts)

    def _draw_card(self, surface: pygame.Surface, key: str, rect: pygame.Rect) -> None:
        nation = NATIONS[key]
        selected = key == self.selected
        fill = C.PANEL_ALT if selected else C.PANEL
        border = C.GOLD if selected else nation.color
        ui.draw_panel(surface, rect, fill, border, radius=9, width=2 if selected else 1)

        pygame.draw.rect(
            surface,
            nation.color,
            pygame.Rect(rect.left + 10, rect.top + 10, 4, rect.height - 20),
            border_radius=2,
        )
        x = rect.left + 22
        name_font, name_text = ui.fit_text_line(
            nation.name,
            self.app.fonts,
            rect.width - 70,
            preferred_size=14,
            min_size=10,
            bold=True,
        )
        ui.draw_text(
            surface,
            name_text,
            name_font,
            C.TEXT,
            (x, rect.top + 8),
        )
        coat_box = pygame.Rect(rect.right - 42, rect.top + 5, 30, 20)
        if (
            assets.draw_coat(
                surface,
                key,
                coat_box,
                radius=3,
                border=nation.color,
                filename=nation.coat,
            )
            is None
        ):
            nation_icon = assets.nation_icon(key, nation.icon)
            if nation_icon:
                assets.draw_icon(
                    surface,
                    nation_icon,
                    pygame.Rect(rect.right - 32, rect.top + 7, 18, 18),
                    color=nation.color,
                )
        ruler_font, ruler_text = ui.fit_text_line(
            nation.ruler.display,
            self.app.fonts,
            rect.width - 36,
            preferred_size=10,
            min_size=8,
        )
        ui.draw_text(
            surface,
            ruler_text,
            ruler_font,
            nation.color,
            (x, rect.top + 27),
        )

        if self.state is not None:
            foreign = self.state.nations.get(key)
            if foreign is not None:
                relation_y = rect.top + 45
                ui.draw_text(
                    surface,
                    f"Отношение: {foreign.relation_label}",
                    self.app.fonts.get(10),
                    C.TEXT_DIM,
                    (x, relation_y),
                )
                ui.draw_text(
                    surface,
                    f"{foreign.relation:+d}",
                    self.app.fonts.get(11, bold=True),
                    C.OK if foreign.relation >= 0 else C.DANGER,
                    (rect.right - 14, relation_y),
                    anchor="topright",
                )
                bar = pygame.Rect(x, relation_y + 16, rect.width - 36, 5)
                ui.draw_bar(
                    surface,
                    bar,
                    (foreign.relation + 100) / 200,
                    C.OK if foreign.relation >= 0 else C.DANGER,
                )
                pact_font, pact_text = ui.fit_text_line(
                    pact_summary(foreign),
                    self.app.fonts,
                    rect.width - 36,
                    preferred_size=10,
                    min_size=8,
                )
                ui.draw_text(
                    surface,
                    pact_text,
                    pact_font,
                    C.TEXT_FAINT,
                    (x, rect.bottom - 21),
                )

    def _draw_selector(self, surface: pygame.Surface) -> None:
        selector, _detail = self._layout()
        ui.draw_panel(surface, selector, C.PANEL, C.BORDER, radius=10)
        ui.SectionTitle.draw(
            surface,
            self.app.fonts,
            (selector.left + 14, selector.top + 2),
            "Державы",
            selector.width - 28,
            icon="delapouite/medieval-pavilion",
        )
        viewport = self._selector_viewport()
        previous_clip = surface.get_clip()
        surface.set_clip(viewport)
        try:
            for key, rect in self._cards():
                if rect.bottom < viewport.top or rect.top > viewport.bottom:
                    continue
                self._draw_card(surface, key, rect)
        finally:
            surface.set_clip(previous_clip)
        max_scroll = self._max_scroll()
        if max_scroll > 0:
            bar = pygame.Rect(selector.right - 8, viewport.top + 4, 4, viewport.height - 8)
            pygame.draw.rect(surface, C.BORDER, bar, border_radius=2)
            thumb_h = max(
                32, int(bar.height * viewport.height / (viewport.height + max_scroll))
            )
            thumb_y = bar.top + int((bar.height - thumb_h) * self.scroll / max_scroll)
            pygame.draw.rect(
                surface,
                C.GOLD_DARK,
                pygame.Rect(bar.x, thumb_y, bar.width, thumb_h),
                border_radius=2,
            )

    def _stat_cell(
        self,
        surface: pygame.Surface,
        rect: pygame.Rect,
        label: str,
        value: str,
    ) -> None:
        ui.draw_panel(surface, rect, C.PANEL_ALT, C.BORDER, radius=8)
        ui.draw_text(
            surface,
            label,
            self.app.fonts.get(10),
            C.TEXT_FAINT,
            (rect.left + 10, rect.top + 7),
        )
        ui.draw_text(
            surface,
            ui.ellipsize(value, self.app.fonts.get(14, bold=True), rect.width - 20),
            self.app.fonts.get(14, bold=True),
            C.TEXT,
            (rect.left + 10, rect.top + 23),
        )

    def _draw_detail(self, surface: pygame.Surface) -> None:
        _selector, detail = self._layout()
        ui.draw_panel(surface, detail, C.PANEL, C.BORDER, radius=10)
        nation = NATIONS[self.selected]
        foreign = self._nation()
        x = detail.left + 22
        width = detail.width - 44

        emblem_box = pygame.Rect(x, detail.top + 10, 40, 40)
        title_x = x
        title_width = width - 180
        emblem_drawn = (
            assets.draw_coat(
                surface,
                self.selected,
                emblem_box,
                radius=4,
                border=nation.color,
                filename=nation.coat,
            )
            is not None
        )
        nation_icon = assets.nation_icon(self.selected, nation.icon)
        if not emblem_drawn and nation_icon:
            emblem_drawn = (
                assets.draw_icon(
                    surface, nation_icon, emblem_box, color=nation.color
                )
                is not None
            )
        if not emblem_drawn:
            sprite_name = assets.nation_sprite(self.selected, nation.sprite)
            if sprite_name and assets.draw_gui(surface, sprite_name, emblem_box) is not None:
                emblem_drawn = True
        if not emblem_drawn:
            ui.draw_placeholder(
                surface,
                self.app.fonts,
                emblem_box,
                nation.short[:1],
                nation.color,
                18,
            )
        if emblem_drawn:
            title_x = emblem_box.right + 12
            title_width = width - 228
        title_font, title_text = ui.fit_text_line(
            nation.name,
            self.app.fonts,
            title_width,
            preferred_size=27,
            min_size=17,
            bold=True,
        )
        ui.draw_text(
            surface,
            title_text,
            title_font,
            C.TEXT,
            (title_x, detail.top + 14),
        )
        ui.draw_text(
            surface,
            f"ИИ · {nation.short}",
            self.app.fonts.get(11, bold=True),
            nation.color,
            (detail.right - 22, detail.top + 22),
            anchor="topright",
        )
        ui.draw_text(
            surface,
            nation.ruler.display,
            self.app.fonts.get(13),
            C.GOLD,
            (title_x, detail.top + 48),
        )
        ui.draw_fitted_text(
            surface,
            nation.description,
            self.app.fonts,
            C.TEXT_DIM,
            self._description_rect(detail),
            preferred_size=12,
            min_size=9,
            line_gap=2,
        )

        if self.state is None or foreign is None:
            ui.draw_text(
                surface,
                "Нет данных о державе.",
                self.app.fonts.get(15),
                C.TEXT_DIM,
                (x, detail.top + 120),
            )
            return

        relation_y = detail.top + 116
        ui.draw_text(
            surface,
            f"Отношение: {foreign.relation_label} ({foreign.relation:+d})",
            self.app.fonts.get(12, bold=True),
            C.OK if foreign.relation >= 0 else C.DANGER,
            (x, relation_y),
        )
        ui.draw_text(
            surface,
            f"Договоры: {pact_summary(foreign)}",
            self.app.fonts.get(11),
            C.TEXT_DIM,
            (detail.right - 22, relation_y + 1),
            anchor="topright",
        )
        ui.draw_bar(
            surface,
            pygame.Rect(x, relation_y + 21, width, 8),
            (foreign.relation + 100) / 200,
            C.OK if foreign.relation >= 0 else C.DANGER,
        )

        gap = 10
        cell_w = (width - gap * 3) // 4
        stats = [
            ("Армия", f"{self.state.effective_nation_army(self.selected)}"),
            ("Казна", ui.format_number(foreign.money)),
            ("Стабильность", f"{round(foreign.stability)}"),
            ("Провинций", str(len(self.state.nation_provinces(self.selected)))),
        ]
        for index, (label, value) in enumerate(stats):
            self._stat_cell(
                surface,
                pygame.Rect(x + index * (cell_w + gap), detail.top + 164, cell_w, 50),
                label,
                value,
            )

        last = foreign.last_action.rstrip(".") or "пока выжидает"
        interaction = foreign.last_interaction or "контактов не было"
        ui.draw_text(
            surface,
            ui.ellipsize(
                f"Последнее действие: {last} · Дипломатия: {interaction}",
                self.app.fonts.get(11),
                width,
            ),
            self.app.fonts.get(11),
            C.TEXT_FAINT,
            (x, detail.top + 226),
        )
        ui.draw_fitted_text(
            surface,
            "Цель державы: " + nation.agenda,
            self.app.fonts,
            C.TEXT_DIM,
            self._agenda_rect(detail),
            preferred_size=11,
            min_size=8,
            line_gap=1,
        )

        ui.SectionTitle.draw(
            surface,
            self.app.fonts,
            (x, detail.top + 278),
            "Действия",
            width,
            font_size=13,
            icon="delapouite/tower-flag",
        )

        for action, rect in self._action_rects():
            hovered = rect.collidepoint(pygame.mouse.get_pos())
            enabled = action.enabled
            fill = C.PANEL_ALT if hovered and enabled else C.PANEL
            border = C.GOLD_DARK if enabled else C.BORDER
            ui.draw_panel(surface, rect, fill, border, radius=8)
            title_color = C.TEXT if enabled else C.TEXT_FAINT
            action_icon = assets.diplomacy_icon(
                action.key, action_icon_name(action.key)
            )
            title_offset = 12
            if action_icon:
                icon_rect = assets.draw_icon(
                    surface,
                    action_icon,
                    pygame.Rect(rect.left + 10, rect.top + 9, 18, 18),
                    color=C.GOLD if enabled else C.TEXT_FAINT,
                )
                if icon_rect is not None:
                    title_offset = 12 + (icon_rect.right - rect.left) - 10 + 4
            action_font, action_title = ui.fit_text_line(
                action.title,
                self.app.fonts,
                rect.width - title_offset - 100,
                preferred_size=15,
                min_size=11,
                bold=True,
            )
            ui.draw_text(
                surface,
                action_title,
                action_font,
                title_color,
                (rect.left + title_offset, rect.top + 9),
            )
            ui.draw_text(
                surface,
                action.cost_text,
                self.app.fonts.get(10, bold=True),
                C.GOLD if enabled else C.TEXT_FAINT,
                (rect.right - 12, rect.top + 12),
                anchor="topright",
            )
            detail_text = action.detail if enabled else (action.reason or action.detail)
            detail_color = C.TEXT_DIM if enabled else C.DANGER
            ui.draw_fitted_text(
                surface,
                detail_text,
                self.app.fonts,
                detail_color,
                pygame.Rect(rect.left + 12, rect.top + 34, rect.width - 24, 52),
                preferred_size=10,
                min_size=8,
                line_gap=1,
            )
            status = "Доступно" if enabled else "Недоступно"
            ui.draw_text(
                surface,
                status,
                self.app.fonts.get(10, bold=True),
                C.OK if enabled else C.TEXT_FAINT,
                (rect.left + 12, rect.bottom - 22),
            )

        notice = self.result
        if notice:
            ui.draw_text(
                surface,
                ui.ellipsize(notice, self.app.fonts.get(11), width),
                self.app.fonts.get(11),
                C.DANGER if self.result_error else C.OK,
                (x, detail.bottom - 30),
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
        self._draw_selector(surface)
        self._draw_detail(surface)
