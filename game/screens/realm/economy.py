"""Экран экономики: казна, налоговая ставка, развитие провинций."""

from __future__ import annotations

import pygame

import game.config as C
from game.presentation import assets, ui
from game.screens.core.base import Screen
from game.world import rules


class EconomyScreen(Screen):
    """Казна, налоговая ставка и развитие провинций."""

    title = "Экономика"

    def __init__(self, app) -> None:
        super().__init__(app)
        content = self.content_rect()
        self.left_rect = pygame.Rect(content.x, content.y, 400, content.height)
        self.right_rect = pygame.Rect(
            self.left_rect.right + C.PANEL_GAP,
            content.y,
            content.width - self.left_rect.width - C.PANEL_GAP,
            content.height,
        )
        self.tax_minus = ui.Button(
            (self.left_rect.left + 16, self.left_rect.top + 360, 84, 36),
            f"-{round(rules.TAX_STEP * 100)} %",
            self._lower_tax,
            font_size=16,
        )
        self.tax_plus = ui.Button(
            (self.left_rect.left + 108, self.left_rect.top + 360, 84, 36),
            f"+{round(rules.TAX_STEP * 100)} %",
            self._raise_tax,
            font_size=16,
        )
        self.row_buttons: list[tuple[str, ui.Button]] = []
        self.scroll = 0
        self._rows_signature: tuple[int, int, int] | None = None

    # --------------------------------------------------------------- данные

    def _rows_view(self) -> pygame.Rect:
        """Область прокручиваемого списка провинций (без заголовка и итогов)."""

        panel = self.right_rect
        top = panel.top + 82
        bottom = panel.bottom - 52
        return pygame.Rect(
            panel.left + 16,
            top,
            panel.width - 32,
            max(0, bottom - top),
        )

    def _visible_range(self) -> tuple[int, int]:
        if self.state is None:
            return 0, 0
        capacity = max(1, self._rows_view().height // 58)
        start = min(self.scroll, max(0, len(self.state.provinces) - capacity))
        return start, min(len(self.state.provinces), start + capacity)

    def _max_scroll(self) -> int:
        if self.state is None:
            return 0
        capacity = max(1, self._rows_view().height // 58)
        return max(0, len(self.state.provinces) - capacity)

    def _ensure_rows(self) -> None:
        if self.state is None:
            self.row_buttons = []
            self._rows_signature = None
            return
        start, end = self._visible_range()
        signature = (len(self.state.provinces), start, end)
        if self._rows_signature == signature:
            return
        content = self.right_rect
        buttons: list[tuple[str, ui.Button]] = []
        for offset, index in enumerate(range(start, end)):
            province = self.state.provinces[index]
            y = content.top + 82 + offset * 58 + 10
            rect = pygame.Rect(content.right - 186, y, 170, 32)
            button = ui.Button(
                rect,
                "Развить",
                lambda key=province.key: self._develop(key),
                font_size=13,
                icon="lorc/gears",
            )
            buttons.append((province.key, button))
        self.row_buttons = buttons
        self._rows_signature = signature

    def _develop(self, key: str) -> None:
        if self.state is None:
            return
        ok, message = self.state.develop_province(key)
        self.notify(message, error=not ok)

    def _lower_tax(self) -> None:
        if self.state is not None:
            self.state.set_tax_rate(self.state.tax_rate - rules.TAX_STEP)

    def _raise_tax(self) -> None:
        if self.state is not None:
            self.state.set_tax_rate(self.state.tax_rate + rules.TAX_STEP)

    # --------------------------------------------------------------- события

    def on_enter(self) -> None:
        self._ensure_rows()

    def on_new_game(self) -> None:
        self.scroll = 0
        self.row_buttons = []
        self._rows_signature = None
        self._ensure_rows()
        self.notice = ""

    def handle_event(self, event: pygame.event.Event) -> None:
        if event.type == pygame.MOUSEWHEEL:
            if self.right_rect.collidepoint(pygame.mouse.get_pos()):
                self.scroll = max(
                    0, min(self._max_scroll(), self.scroll - int(event.y))
                )
                self._ensure_rows()
            return
        buttons = [self.tax_minus, self.tax_plus]
        buttons.extend(button for _key, button in self.row_buttons)
        self.handle_buttons(event, buttons)

    def update(self, dt: float) -> None:
        self.scroll = max(0, min(self._max_scroll(), self.scroll))
        self._ensure_rows()
        if self.state is None:
            return
        self.tax_minus.enabled = self.state.tax_rate > rules.TAX_MIN + 1e-6
        self.tax_plus.enabled = self.state.tax_rate < rules.TAX_MAX - 1e-6
        for key, button in self.row_buttons:
            province = self.state.get_province(key)
            if province is None:
                continue
            if not province.is_player:
                button.label = "Чужая"
                button.enabled = False
            elif province.is_building:
                button.label = f"Стройка · {province.build_turns_left} х."
                button.enabled = False
            elif province.development >= rules.DEVELOP_MAX:
                button.label = "Предел"
                button.enabled = False
            else:
                button.label = f"Развить · {self.state.develop_cost(province)}"
                button.enabled = True

    # -------------------------------------------------------------- отрисовка

    def _draw_left(self, surface: pygame.Surface) -> None:
        panel = self.left_rect
        ui.draw_panel(surface, panel, C.PANEL, C.BORDER, radius=10)
        x = panel.left + 16
        width = panel.width - 32
        y = panel.top + 14
        ui.SectionTitle.draw(
            surface, self.app.fonts, (x, y), "Казна", width, icon="delapouite/stockpiles"
        )
        y += 34

        if self.state is None:
            ui.draw_text(
                surface,
                "Нет партии.",
                self.app.fonts.get(15),
                C.TEXT_DIM,
                (x, y),
            )
            return

        money = self.state.metrics.money
        money_color = C.MONEY if money >= 0 else C.DANGER
        money_icon = assets.draw_icon(
            surface,
            "delapouite/stockpiles",
            pygame.Rect(x, y - 2, 42, 42),
            color=money_color,
        )
        money_x = x + 52 if money_icon is not None else x
        ui.draw_text(
            surface,
            ui.format_number(money),
            self.app.fonts.get(46, bold=True),
            money_color,
            (money_x, y),
        )
        ui.draw_text(
            surface,
            "золота в казне",
            self.app.fonts.get(13),
            C.TEXT_DIM,
            (x, y + 54),
        )
        y += 92

        income = self.state.tax_income_preview()
        army_upkeep = self.state.army_upkeep()
        ministry_upkeep = self.state.funding_upkeep()
        saving = self.state.expense_saving()
        net = self.state.net_income()
        rows = [
            ("Налоги провинций", f"+{income}", C.MONEY),
            (
                "Содержание армии",
                f"−{army_upkeep}",
                C.DANGER if army_upkeep else C.TEXT_DIM,
            ),
            (
                "Содержание ведомств",
                f"−{ministry_upkeep}",
                C.DANGER if ministry_upkeep else C.TEXT_DIM,
            ),
            (
                "Экономия ведомств",
                f"+{saving}",
                C.OK if saving else C.TEXT_DIM,
            ),
            (
                "Итого за ход",
                f"{'+' if net >= 0 else ''}{net}",
                C.OK if net >= 0 else C.DANGER,
            ),
        ]
        label_font = self.app.fonts.get(14)
        value_font = self.app.fonts.get(15, bold=True)
        for label, value, color in rows:
            ui.draw_text(surface, label, label_font, C.TEXT_DIM, (x, y))
            ui.draw_text(
                surface, value, value_font, color, (panel.right - 16, y), anchor="topright"
            )
            y += 24

        y += 8
        pygame.draw.line(surface, C.BORDER, (x, y), (panel.right - 16, y))
        y += 10
        ui.SectionTitle.draw(
            surface,
            self.app.fonts,
            (x, y),
            "Налоговая ставка",
            width,
            icon="delapouite/bank",
        )
        y += 30
        percent = round(self.state.tax_rate * 100)
        ui.draw_text(
            surface,
            f"{percent}%",
            self.app.fonts.get(34, bold=True),
            C.GOLD,
            (x, y),
        )
        preview = self.state.tax_income_preview()
        ui.draw_text(
            surface,
            f"сбор: +{preview} золота",
            self.app.fonts.get(13),
            C.TEXT_DIM,
            (x + 92, y + 12),
        )

        bar_rect = pygame.Rect(x + 204, panel.top + 378, width - 204, 12)
        ui.draw_bar(
            surface,
            bar_rect,
            (self.state.tax_rate - rules.TAX_MIN)
            / max(rules.TAX_MAX - rules.TAX_MIN, 1e-6),
            C.GOLD,
        )
        ui.draw_text(
            surface,
            f"{round(rules.TAX_MIN * 100)}%",
            self.app.fonts.get(10),
            C.TEXT_FAINT,
            (x + 204, bar_rect.bottom + 5),
        )
        ui.draw_text(
            surface,
            f"{round(rules.TAX_MAX * 100)}%",
            self.app.fonts.get(10),
            C.TEXT_FAINT,
            (panel.right - 16, bar_rect.bottom + 5),
            anchor="topright",
        )

        # Стройка: список активных объектов без ограничения по количеству.
        build_y = panel.top + 454
        pygame.draw.line(surface, C.BORDER, (x, build_y - 12), (panel.right - 16, build_y - 12))
        ui.SectionTitle.draw(
            surface, self.app.fonts, (x, build_y), "Стройка", width, icon="delapouite/crane"
        )
        self._draw_construction(surface, x, build_y + 32, width, panel.bottom - 12)

    def _draw_construction(
        self,
        surface: pygame.Surface,
        x: int,
        top: int,
        width: int,
        bottom: int,
    ) -> None:
        """Показывает активные стройки и их оставшийся срок."""

        if self.state is None:
            return
        active = self.state.construction_sites()
        if not active:
            ui.draw_fitted_text(
                surface,
                "Строительные бригады свободны. Развивайте провинции в таблице "
                f"справа: стройка занимает {rules.DEVELOP_BUILD_TURNS} х. и идёт "
                "независимо от других.",
                self.app.fonts,
                C.TEXT_FAINT,
                pygame.Rect(x, top, width, max(24, bottom - top)),
                preferred_size=12,
                min_size=9,
                line_gap=2,
            )
            return

        row_height = 42
        gap = 6
        max_rows = max(1, (bottom - top + gap) // (row_height + gap))
        overflow = len(active) > max_rows
        shown = active[: max(1, max_rows - 1)] if overflow else active
        extra = len(active) - len(shown)

        for index, province in enumerate(shown):
            row = pygame.Rect(x, top + index * (row_height + gap), width, row_height)
            ui.draw_panel(surface, row, C.PANEL_ALT, C.BORDER, radius=7)
            title_font, title = ui.fit_text_line(
                province.name,
                self.app.fonts,
                width - 170,
                preferred_size=13,
                min_size=9,
                bold=True,
            )
            ui.draw_text(surface, title, title_font, C.TEXT, (row.left + 10, row.top + 5))
            right_text = (
                f"до ур. {province.target_development} · "
                f"{province.build_turns_left} х."
            )
            ui.draw_text(
                surface,
                right_text,
                self.app.fonts.get(11, bold=True),
                C.GOLD,
                (row.right - 10, row.top + 7),
                anchor="topright",
            )
            total = max(1, rules.DEVELOP_BUILD_TURNS)
            progress = 1.0 - province.build_turns_left / total
            ui.draw_bar(
                surface,
                pygame.Rect(row.left + 10, row.bottom - 12, row.width - 20, 5),
                progress,
                C.GOLD,
            )

        if extra:
            ui.draw_text(
                surface,
                f"Ещё строек: {extra}",
                self.app.fonts.get(11),
                C.TEXT_FAINT,
                (x, top + len(shown) * (row_height + gap) + 2),
            )

    def _draw_right(self, surface: pygame.Surface) -> None:
        panel = self.right_rect
        ui.draw_panel(surface, panel, C.PANEL, C.BORDER, radius=10)
        x = panel.left + 16
        y = panel.top + 14
        ui.SectionTitle.draw(
            surface,
            self.app.fonts,
            (x, y),
            "Провинции",
            panel.width - 32,
            icon="delapouite/village",
        )
        if self.state is None:
            return

        header_font = self.app.fonts.get(11, bold=True)
        headers = [
            ("ПРОВИНЦИЯ", x + 12),
            ("НАС.", x + 210),
            ("ДОХОД", x + 282),
            ("РАЗВ.", x + 342),
            ("НАЛОГ", x + 396),
        ]
        for label, hx in headers:
            ui.draw_text(
                surface,
                label,
                header_font,
                C.TEXT_FAINT,
                (hx, panel.top + 54),
            )

        start, end = self._visible_range()
        for offset, index in enumerate(range(start, end)):
            province = self.state.provinces[index]
            row = pygame.Rect(
                x, panel.top + 82 + offset * 58, panel.width - 32, 52
            )
            ui.draw_panel(surface, row, C.PANEL_ALT, C.BORDER, radius=7)
            ui.draw_text(
                surface,
                ui.ellipsize(
                    province.name,
                    self.app.fonts.get(14, bold=True),
                    196,
                ),
                self.app.fonts.get(14, bold=True),
                C.TEXT,
                (row.left + 12, row.top + 7),
            )
            subtitle = f"{province.owner_label} · {province.terrain_label}"
            if province.is_building:
                subtitle += f" · стройка {province.build_turns_left} х."
            subtitle_font = self.app.fonts.get(10)
            ui.draw_text(
                surface,
                ui.ellipsize(subtitle, subtitle_font, row.width - 196),
                subtitle_font,
                C.GOLD if province.is_player else C.TEXT_FAINT,
                (row.left + 12, row.top + 29),
            )
            cell_font = self.app.fonts.get(13)
            ui.draw_text(
                surface,
                ui.format_number(province.population),
                cell_font,
                C.TEXT_DIM,
                (row.left + 210, row.centery),
                anchor="midleft",
            )
            ui.draw_text(
                surface,
                f"{province.income}",
                cell_font,
                C.MONEY,
                (row.left + 282, row.centery),
                anchor="midleft",
            )
            ui.draw_text(
                surface,
                f"{province.development}",
                cell_font,
                C.TEXT,
                (row.left + 342, row.centery),
                anchor="midleft",
            )
            ui.draw_text(
                surface,
                f"+{province.tax_income(self.state.tax_rate)}",
                cell_font,
                C.MANPOWER,
                (row.left + 396, row.centery),
                anchor="midleft",
            )
            for key, button in self.row_buttons:
                if key == province.key:
                    button.draw(surface, self.app.fonts)

        total_y = panel.bottom - 44
        ui.draw_text(
            surface,
            f"Суммарный сбор при ставке {round(self.state.tax_rate * 100)}%:",
            self.app.fonts.get(13),
            C.TEXT_DIM,
            (x, total_y),
        )
        ui.draw_text(
            surface,
            f"+{self.state.tax_income_preview()} золота",
            self.app.fonts.get(15, bold=True),
            C.MONEY,
            (panel.right - 16, total_y - 1),
            anchor="topright",
        )
        notice = self.current_notice()
        if notice:
            text, color = notice
            ui.draw_text(
                surface,
                ui.ellipsize(text, self.app.fonts.get(12), panel.width - 32),
                self.app.fonts.get(12),
                color,
                (x, panel.bottom - 24),
            )

    def draw(self, surface: pygame.Surface) -> None:
        self._draw_left(surface)
        self._draw_right(surface)
        self.tax_minus.draw(surface, self.app.fonts)
        self.tax_plus.draw(surface, self.app.fonts)
