"""Экран демографической статистики: пол, возраст, ум и физическая сила."""

from __future__ import annotations

import pygame

import game.config as C
from game.army import military as military_cfg
from game.core.content import render
from game.presentation import ui
from game.screens.core.base import Screen
from game.society import demography as demography_cfg

_SCREEN = demography_cfg.CATALOG.screen
SUMMARY_H = 124
COLUMN_GAP = 12
HEADER_H = 72
RIGHT_COLUMN_W = 512
CLOSE_W = 160
CLOSE_H = 34
QUALITY_ROW_H = 20
LITERACY_ROW_H = 26
READINESS_ROW_H = 26
RIGHT_PANEL_GAP = 10
POPULATION_PANEL_H = 286
LEFT_PANEL_GAP = 10
TABLE_HEADER_H = 32
TABLE_ROW_H = 56


class DemographyScreen(Screen):
    """Подробная демографическая статистика Империи."""

    title = "Демография"

    def __init__(self, app) -> None:
        """Создаёт экран и кнопку закрытия."""

        super().__init__(app)
        content = self.content_rect()
        self.return_to = "map"
        self.close_button = ui.Button(
            (
                content.right - 16 - CLOSE_W,
                content.top + 12,
                CLOSE_W,
                CLOSE_H,
            ),
            _SCREEN["close_label"],
            self.close,
            font_size=12,
        )

    # ------------------------------------------------------------- жизненный

    def on_enter(self) -> None:
        """Подготавливает экран к показу."""

        self.close_button.enabled = self.state is not None

    def on_new_game(self) -> None:
        """Сбрасывает экран при старте новой партии."""

        self.return_to = "map"
        self.notice = ""

    def update(self, dt: float) -> None:
        """Обновляет доступность кнопки закрытия."""

        self.close_button.enabled = self.state is not None

    def close(self) -> None:
        """Возвращает игрока на экран, с которого открыта статистика."""

        target = self.return_to
        if target in ("", "demography", "menu", "saves"):
            target = "map"
        if self.state is None:
            target = "menu"
        self.app.go(target)

    def handle_escape(self) -> bool:
        """ESC закрывает статистику и возвращает на предыдущий экран."""

        self.close()
        return True

    def handle_event(self, event: pygame.event.Event) -> None:
        """Обрабатывает нажатие кнопки «Закрыть»."""

        if self.state is None:
            return
        self.handle_buttons(event, [self.close_button])

    # ---------------------------------------------------------------- разметка

    def _summary_rect(self, content: pygame.Rect) -> pygame.Rect:
        """Плашка общих показателей под заголовком."""

        return pygame.Rect(
            content.left,
            content.top + HEADER_H,
            content.width,
            SUMMARY_H,
        )

    def _columns(
        self, content: pygame.Rect
    ) -> tuple[pygame.Rect, pygame.Rect, pygame.Rect]:
        """Три колонки: половозрастная таблица, ум и сила."""

        summary = self._summary_rect(content)
        top = summary.bottom + 10
        height = content.bottom - top
        right_x = content.right - RIGHT_COLUMN_W
        left_width = right_x - COLUMN_GAP - content.left
        population = pygame.Rect(content.left, top, left_width, height)
        right_height = (height - COLUMN_GAP) // 2
        intelligence = pygame.Rect(right_x, top, RIGHT_COLUMN_W, right_height)
        strength = pygame.Rect(
            right_x,
            intelligence.bottom + COLUMN_GAP,
            RIGHT_COLUMN_W,
            height - right_height - COLUMN_GAP,
        )
        return population, intelligence, strength

    def _left_panels(
        self, rect: pygame.Rect
    ) -> tuple[pygame.Rect, pygame.Rect]:
        """Делит левую колонку на половозрастную таблицу и грамотность."""

        top = pygame.Rect(rect.left, rect.top, rect.width, POPULATION_PANEL_H)
        bottom = pygame.Rect(
            rect.left,
            top.bottom + LEFT_PANEL_GAP,
            rect.width,
            rect.height - POPULATION_PANEL_H - LEFT_PANEL_GAP,
        )
        return top, bottom

    def _right_panels(
        self, rect: pygame.Rect
    ) -> tuple[pygame.Rect, pygame.Rect, pygame.Rect]:
        """Делит правую колонку на ум, силу и боеготовность."""

        available = rect.height - 2 * RIGHT_PANEL_GAP
        quality_h = int(available * 0.28)
        intelligence = pygame.Rect(rect.left, rect.top, rect.width, quality_h)
        strength = pygame.Rect(
            rect.left,
            intelligence.bottom + RIGHT_PANEL_GAP,
            rect.width,
            quality_h,
        )
        readiness_top = strength.bottom + RIGHT_PANEL_GAP
        readiness = pygame.Rect(
            rect.left,
            readiness_top,
            rect.width,
            rect.bottom - readiness_top,
        )
        return intelligence, strength, readiness

    # --------------------------------------------------------------- отрисовка

    def draw(self, surface: pygame.Surface) -> None:
        """Рисует заголовок, сводку, таблицу и распределения качеств."""

        content = self.content_rect()
        header_font, header_line = ui.fit_text_line(
            _SCREEN["header"],
            self.app.fonts,
            content.width - 32 - CLOSE_W - 16,
            preferred_size=26,
            min_size=18,
            bold=True,
        )
        ui.draw_text(
            surface,
            header_line,
            header_font,
            C.GOLD,
            (content.left + 16, content.top + 4),
        )
        subtitle_font, subtitle_line = ui.fit_text_line(
            _SCREEN["subtitle"],
            self.app.fonts,
            content.width - 32,
            preferred_size=12,
            min_size=9,
        )
        ui.draw_text(
            surface,
            subtitle_line,
            subtitle_font,
            C.TEXT_DIM,
            (content.left + 16, content.top + 38),
        )
        self.close_button.draw(surface, self.app.fonts)
        if self.state is None:
            return
        ui.draw_panel(
            surface,
            self._summary_rect(content),
            C.PANEL_ALT,
            C.BORDER,
            radius=10,
        )
        self._draw_summary(surface, content)
        population, intelligence, strength = self._columns(content)
        population, literacy = self._left_panels(population)
        self._draw_population(surface, population)
        self._draw_literacy(surface, literacy)
        right = pygame.Rect(
            intelligence.left,
            intelligence.top,
            intelligence.width,
            strength.bottom - intelligence.top,
        )
        intelligence, strength, readiness = self._right_panels(right)
        self._draw_quality(surface, intelligence, "intelligence")
        self._draw_quality(surface, strength, "strength")
        self._draw_readiness(surface, readiness)

    def _draw_summary(
        self, surface: pygame.Surface, content: pygame.Rect
    ) -> None:
        """Общие показатели: население, образование, динамика, служба и ведомства."""

        assert self.state is not None
        rect = self._summary_rect(content)
        context = demography_cfg.build_context(self.state)
        ui.draw_text(
            surface,
            _SCREEN["summary_title"],
            self.app.fonts.get(11, bold=True),
            C.GOLD,
            (rect.left + 14, rect.top + 8),
        )
        lines = (
            render(_SCREEN["summary_population_format"], **context),
            render(_SCREEN["summary_education_format"], **context),
            render(_SCREEN["summary_dynamics_format"], **context),
            render(_SCREEN["summary_service_format"], **context),
            render(_SCREEN["summary_funding_format"], **context),
        )
        y = rect.top + 26
        for line in lines:
            font, fitted = ui.fit_text_line(
                line,
                self.app.fonts,
                rect.width - 28,
                preferred_size=12,
                min_size=9,
            )
            ui.draw_text(
                surface, fitted, font, C.TEXT, (rect.left + 14, y)
            )
            y += 18

    def _draw_population(
        self, surface: pygame.Surface, rect: pygame.Rect
    ) -> None:
        """Половозрастная таблица: мужчины и женщины по возрастным группам."""

        assert self.state is not None
        ui.draw_panel(surface, rect, C.PANEL, C.BORDER, radius=10)
        ui.draw_text(
            surface,
            _SCREEN["population_title"],
            self.app.fonts.get(13, bold=True),
            C.GOLD,
            (rect.left + 14, rect.top + 12),
        )
        data = demography_cfg.summary(self.state)
        total = max(1, int(data["total"]))
        ages = demography_cfg.CATALOG.age_groups
        sexes = demography_cfg.CATALOG.sexes
        fmt = demography_cfg.CATALOG.formats
        inner_left = rect.left + 14
        inner_right = rect.right - 14
        label_w = 112
        total_w = 96
        age_w = (inner_right - inner_left - label_w - total_w) // max(
            1, len(ages.order)
        )
        header_y = rect.top + 46
        table_top = header_y + TABLE_HEADER_H
        header_font = self.app.fonts.get(11, bold=True)
        ui.draw_text(
            surface,
            "",
            header_font,
            C.TEXT_DIM,
            (inner_left, header_y),
        )
        for index, age in enumerate(ages.order):
            x = inner_left + label_w + index * age_w + age_w // 2
            ui.draw_text(
                surface,
                ages.short_labels.get(age, age),
                header_font,
                C.TEXT_DIM,
                (x, header_y + TABLE_HEADER_H // 2),
                anchor="center",
            )
        total_x = inner_left + label_w + len(ages.order) * age_w + total_w // 2
        ui.draw_text(
            surface,
            _SCREEN["total_label"],
            header_font,
            C.TEXT_DIM,
            (total_x, header_y + TABLE_HEADER_H // 2),
            anchor="center",
        )
        pygame.draw.line(
            surface,
            C.BORDER,
            (inner_left, table_top - 2),
            (inner_right, table_top - 2),
        )
        rows: list[tuple[str, dict[str, int], bool]] = []
        for sex in sexes.order:
            rows.append(
                (
                    sexes.labels.get(sex, sex),
                    data["sex_age"].get(sex, {}),
                    False,
                )
            )
        age_totals = {
            age: sum(
                int(data["sex_age"].get(sex, {}).get(age, 0))
                for sex in sexes.order
            )
            for age in ages.order
        }
        rows.append((_SCREEN["total_label"], age_totals, True))
        row_font = self.app.fonts.get(12)
        row_bold = self.app.fonts.get(12, bold=True)
        for row_index, (label, values, is_total) in enumerate(rows):
            y = table_top + row_index * TABLE_ROW_H
            if is_total:
                pygame.draw.line(
                    surface,
                    C.BORDER,
                    (inner_left, y),
                    (inner_right, y),
                )
            font = row_bold if is_total else row_font
            color = C.GOLD if is_total else C.TEXT
            ui.draw_text(
                surface,
                label,
                font,
                color,
                (inner_left, y + TABLE_ROW_H // 2),
                anchor="midleft",
            )
            for index, age in enumerate(ages.order):
                value = int(values.get(age, 0))
                center_x = (
                    inner_left + label_w + index * age_w + age_w // 2
                )
                ui.draw_text(
                    surface,
                    demography_cfg.format_value(value, "{value}"),
                    font,
                    color,
                    (center_x, y + 18),
                    anchor="center",
                )
                ui.draw_text(
                    surface,
                    demography_cfg.format_percent(
                        value / total, fmt["percent"]
                    ),
                    self.app.fonts.get(10),
                    C.TEXT_DIM,
                    (center_x, y + 38),
                    anchor="center",
                )
            row_total = sum(int(value) for value in values.values())
            ui.draw_text(
                surface,
                demography_cfg.format_value(row_total, "{value}"),
                font,
                color,
                (total_x, y + 18),
                anchor="center",
            )
            ui.draw_text(
                surface,
                demography_cfg.format_percent(
                    row_total / total, fmt["percent"]
                ),
                self.app.fonts.get(10),
                C.TEXT_DIM,
                (total_x, y + 38),
                anchor="center",
            )
        hint_font, hint_line = ui.fit_text_line(
            _SCREEN["hint"],
            self.app.fonts,
            inner_right - inner_left,
            preferred_size=10,
            min_size=8,
        )
        ui.draw_text(
            surface,
            hint_line,
            hint_font,
            C.TEXT_FAINT,
            (inner_left, rect.bottom - 18),
        )

    def _draw_literacy(
        self, surface: pygame.Surface, rect: pygame.Rect
    ) -> None:
        """Семикатегорийное распределение грамотности населения."""

        assert self.state is not None
        rules = demography_cfg.CATALOG.literacy
        data = demography_cfg.summary(self.state)
        total = max(1, int(data["total"]))
        levels = data["literacy_levels"]
        fmt = demography_cfg.CATALOG.formats
        ui.draw_panel(surface, rect, C.PANEL, C.BORDER, radius=10)
        ui.draw_text(
            surface,
            _SCREEN["literacy_title"],
            self.app.fonts.get(13, bold=True),
            C.GOLD,
            (rect.left + 14, rect.top + 12),
        )
        inner_left = rect.left + 14
        inner_right = rect.right - 14
        value_w = 172
        left_w = inner_right - inner_left - value_w - 12
        row_top = rect.top + 42
        for index, key in enumerate(rules.order):
            y = row_top + index * LITERACY_ROW_H
            if index:
                pygame.draw.line(
                    surface,
                    C.BORDER,
                    (inner_left, y),
                    (inner_right, y),
                )
            value = int(levels.get(key, 0))
            label_font, label_line = ui.fit_text_line(
                rules.labels.get(key, key),
                self.app.fonts,
                left_w,
                preferred_size=11,
                min_size=8,
                bold=True,
            )
            ui.draw_text(
                surface,
                label_line,
                label_font,
                C.TEXT,
                (inner_left, y + 2),
            )
            desc_font, desc_line = ui.fit_text_line(
                rules.descriptions.get(key, ""),
                self.app.fonts,
                left_w,
                preferred_size=9,
                min_size=7,
            )
            ui.draw_text(
                surface,
                desc_line,
                desc_font,
                C.TEXT_DIM,
                (inner_left, y + 14),
            )
            value_text = render(
                _SCREEN["quality_value_format"],
                people=demography_cfg.format_value(value, fmt["people"]),
                percent=demography_cfg.format_percent(
                    value / total, fmt["percent"]
                ),
            )
            value_font, value_line = ui.fit_text_line(
                value_text,
                self.app.fonts,
                value_w,
                preferred_size=10,
                min_size=7,
                bold=True,
            )
            ui.draw_text(
                surface,
                value_line,
                value_font,
                C.GOLD,
                (inner_right, y + LITERACY_ROW_H // 2),
                anchor="midright",
            )

    def _draw_quality(
        self, surface: pygame.Surface, rect: pygame.Rect, kind: str
    ) -> None:
        """Компактная карточка распределения по уму или физической силе."""

        assert self.state is not None
        rules = (
            demography_cfg.CATALOG.intelligence
            if kind == "intelligence"
            else demography_cfg.CATALOG.strength
        )
        data = demography_cfg.summary(self.state)
        total = max(1, int(data["total"]))
        values = data[kind]
        fmt = demography_cfg.CATALOG.formats
        title = (
            _SCREEN["intelligence_title"]
            if kind == "intelligence"
            else _SCREEN["strength_title"]
        )
        ui.draw_panel(surface, rect, C.PANEL, C.BORDER, radius=10)
        ui.draw_text(
            surface,
            title,
            self.app.fonts.get(12, bold=True),
            C.GOLD,
            (rect.left + 14, rect.top + 7),
        )
        inner_left = rect.left + 14
        inner_right = rect.right - 14
        value_w = 164
        label_w = 124
        desc_left = inner_left + label_w + 8
        desc_w = max(40, inner_right - desc_left - value_w - 8)
        row_top = rect.top + 30
        for index, key in enumerate(rules.order):
            y = row_top + index * QUALITY_ROW_H
            if index:
                pygame.draw.line(
                    surface,
                    C.BORDER,
                    (inner_left, y),
                    (inner_right, y),
                )
            value = int(values.get(key, 0))
            label_font, label_line = ui.fit_text_line(
                rules.labels.get(key, key),
                self.app.fonts,
                label_w,
                preferred_size=10,
                min_size=7,
                bold=True,
            )
            ui.draw_text(
                surface,
                label_line,
                label_font,
                C.TEXT,
                (inner_left, y + QUALITY_ROW_H // 2),
                anchor="midleft",
            )
            desc_font, desc_line = ui.fit_text_line(
                rules.descriptions.get(key, ""),
                self.app.fonts,
                desc_w,
                preferred_size=8,
                min_size=6,
            )
            ui.draw_text(
                surface,
                desc_line,
                desc_font,
                C.TEXT_DIM,
                (desc_left, y + QUALITY_ROW_H // 2),
                anchor="midleft",
            )
            value_text = render(
                _SCREEN["quality_value_format"],
                people=demography_cfg.format_value(value, fmt["people"]),
                percent=demography_cfg.format_percent(
                    value / total, fmt["percent"]
                ),
            )
            value_font, value_line = ui.fit_text_line(
                value_text,
                self.app.fonts,
                value_w,
                preferred_size=10,
                min_size=7,
                bold=True,
            )
            ui.draw_text(
                surface,
                value_line,
                value_font,
                C.GOLD,
                (inner_right, y + QUALITY_ROW_H // 2),
                anchor="midright",
            )

    def _draw_readiness(
        self, surface: pygame.Surface, rect: pygame.Rect
    ) -> None:
        """Семь категорий боеготовности населения Империи."""

        assert self.state is not None
        rules = military_cfg.CATALOG.readiness
        data = demography_cfg.summary(self.state)
        total = max(1, int(data["total"]))
        levels = data["readiness_levels"]
        fmt = demography_cfg.CATALOG.formats
        ui.draw_panel(surface, rect, C.PANEL, C.BORDER, radius=10)
        ui.draw_text(
            surface,
            _SCREEN["readiness_title"],
            self.app.fonts.get(12, bold=True),
            C.GOLD,
            (rect.left + 14, rect.top + 7),
        )
        inner_left = rect.left + 14
        inner_right = rect.right - 14
        value_w = 176
        left_w = inner_right - inner_left - value_w - 12
        row_top = rect.top + 32
        for index, key in enumerate(rules.order):
            y = row_top + index * READINESS_ROW_H
            if index:
                pygame.draw.line(
                    surface,
                    C.BORDER,
                    (inner_left, y),
                    (inner_right, y),
                )
            value = int(levels.get(key, 0))
            label_font, label_line = ui.fit_text_line(
                rules.labels.get(key, key),
                self.app.fonts,
                left_w,
                preferred_size=11,
                min_size=8,
                bold=True,
            )
            ui.draw_text(
                surface,
                label_line,
                label_font,
                C.TEXT,
                (inner_left, y + 1),
            )
            desc_font, desc_line = ui.fit_text_line(
                rules.descriptions.get(key, ""),
                self.app.fonts,
                left_w,
                preferred_size=8,
                min_size=6,
            )
            ui.draw_text(
                surface,
                desc_line,
                desc_font,
                C.TEXT_DIM,
                (inner_left, y + 13),
            )
            value_text = render(
                _SCREEN["quality_value_format"],
                people=demography_cfg.format_value(value, fmt["people"]),
                percent=demography_cfg.format_percent(
                    value / total, fmt["percent"]
                ),
            )
            value_font, value_line = ui.fit_text_line(
                value_text,
                self.app.fonts,
                value_w,
                preferred_size=10,
                min_size=7,
                bold=True,
            )
            ui.draw_text(
                surface,
                value_line,
                value_font,
                C.GOLD,
                (inner_right, y + READINESS_ROW_H // 2),
                anchor="midright",
            )
