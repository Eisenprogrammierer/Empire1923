"""Экран «Проекты»: стройки в провинциях и наём боевых единиц."""

from __future__ import annotations

import pygame

from game.campaign.state import UNITS
from game.core.content import render
from game.politics import projects
from game.politics.projects import CATALOG, ProjectGroup, build_context
from game.presentation import ui
from game.world import rules as game_rules

_SCREEN = CATALOG.screen
TAB_H = 40
TAB_GAP = 8
BODY_TOP = 110
SELECTOR_H = 34
SELECTOR_GAP = 12
PROVINCE_SELECTOR_W = 430
TARGET_SELECTOR_W = 300
SUMMARY_TOP = 52
SUMMARY_H = 64
SUMMARY_NO_SELECTOR_TOP = 10
VIEW_TOP = 124
VIEW_NO_SELECTOR_TOP = 82
CARD_GAP = 12
BUILDING_CARD_H = 286
UNIT_CARD_H = 262
GROUP_GAP = 22
ACTION_BUTTON_W = 170
ACTION_BUTTON_H = 34
ACTION_BOTTOM_PAD = 12
SCROLL_STEP = 64
UNIT_COLUMNS = 2
QUANTITY_BAR_H = 40
QUANTITY_BAR_GAP = 8
QUANTITY_TOP_INSET = QUANTITY_BAR_H + QUANTITY_BAR_GAP
QUANTITY_LABEL_W = 110
QUANTITY_BUTTON_W = 56
QUANTITY_BUTTON_H = 28
QUANTITY_FIELD_W = 64
QUANTITY_GAP = 6
QUANTITY_PAD = 12



class ProjectsScreenBase:
    """Базовая часть экрана проектов: вкладки, выбор и разметка."""

    def __init__(self, app) -> None:
        super().__init__(app)
        content = self.content_rect()
        self.active_key = CATALOG.initial_tab
        self.scroll = 0.0
        self._content_height = 0.0
        self._dragging_scroll = False
        self.selected_province_key = ""
        self.tab_buttons: list[tuple[str, ui.Button]] = []
        self._build_tabs(content)
        self.body_rect = pygame.Rect(
            content.left,
            content.top + BODY_TOP,
            content.width,
            content.height - BODY_TOP,
        )
        rules = CATALOG.rules
        self.province_button = ui.Button(
            (
                self.body_rect.left + 16,
                self.body_rect.top + 10,
                PROVINCE_SELECTOR_W,
                SELECTOR_H,
            ),
            rules.no_provinces,
            self._cycle_province,
            font_size=13,
            icon="delapouite/village",
        )
        self.target_button = ui.Button(
            (
                self.body_rect.right - 16 - TARGET_SELECTOR_W,
                self.body_rect.top + 10,
                TARGET_SELECTOR_W,
                SELECTOR_H,
            ),
            rules.no_target,
            self._cycle_target,
            font_size=13,
            icon="delapouite/congress",
        )
        self._sync_layout()
        self.quantity_rules = game_rules.RECRUIT_QUANTITY
        self.quantity_rect = pygame.Rect(0, 0, 0, QUANTITY_BAR_H)
        self.quantity_field = ui.InputField(
            (0, 0, QUANTITY_FIELD_W, QUANTITY_BUTTON_H),
            "",
            placeholder=self.quantity_rules.placeholder,
            max_length=max(1, len(str(self.quantity_rules.max))),
            digits_only=True,
            font_size=13,
            on_change=self._on_quantity_change,
            on_submit=self._on_quantity_submit,
        )
        self.quantity_minus = ui.Button(
            (0, 0, QUANTITY_BUTTON_W, QUANTITY_BUTTON_H),
            self.quantity_rules.decrease_label,
            lambda: self._step_quantity(-self.quantity_rules.step),
            font_size=14,
        )
        self.quantity_plus = ui.Button(
            (0, 0, QUANTITY_BUTTON_W, QUANTITY_BUTTON_H),
            self.quantity_rules.increase_label,
            lambda: self._step_quantity(self.quantity_rules.step),
            font_size=14,
        )
        self._position_quantity_controls()
        self.build_buttons: dict[str, ui.Button] = {}
        for key, building in CATALOG.buildings.items():
            self.build_buttons[key] = ui.Button(
                (0, 0, ACTION_BUTTON_W, ACTION_BUTTON_H),
                rules.build_label,
                lambda building_key=key: self._build(building_key),
                accent=True,
                font_size=13,
                icon=building.icon or None,
            )
        self.recruit_buttons: dict[str, ui.Button] = {}
        for key, unit in UNITS.items():
            self.recruit_buttons[key] = ui.Button(
                (0, 0, ACTION_BUTTON_W, ACTION_BUTTON_H),
                rules.recruit_label,
                lambda unit_key=key: self._recruit(unit_key),
                accent=True,
                font_size=13,
                icon=unit.icon or None,
            )
        self._sync_tabs()
        self._sync_quantity_controls()

    def _position_quantity_controls(self) -> None:
        """Размещает строку выбора количества над карточками найма."""

        view = self.view_rect
        self.quantity_rect = pygame.Rect(
            view.left, view.top, view.width, QUANTITY_BAR_H
        )
        control_y = self.quantity_rect.centery - QUANTITY_BUTTON_H // 2
        minus_x = self.quantity_rect.left + QUANTITY_PAD + QUANTITY_LABEL_W
        self.quantity_minus.rect.update(
            minus_x, control_y, QUANTITY_BUTTON_W, QUANTITY_BUTTON_H
        )
        field_x = self.quantity_minus.rect.right + QUANTITY_GAP
        self.quantity_field.rect.update(
            field_x, control_y, QUANTITY_FIELD_W, QUANTITY_BUTTON_H
        )
        plus_x = self.quantity_field.rect.right + QUANTITY_GAP
        self.quantity_plus.rect.update(
            plus_x, control_y, QUANTITY_BUTTON_W, QUANTITY_BUTTON_H
        )

    def _show_quantity(self) -> bool:
        """Нужна ли строка количества на активной вкладке."""

        return CATALOG.tab(self.active_key).kind == "recruitment"

    # --------------------------------------------------------- количество

    def _quantity_buttons(self) -> list[ui.Button]:
        return [self.quantity_minus, self.quantity_plus]

    def recruit_quantity(self) -> int:
        """Текущее количество найма в пределах правил JSON."""

        raw = self.quantity_field.text.strip()
        if not raw.isdigit():
            return self.quantity_rules.default
        value = int(raw)
        return max(
            self.quantity_rules.min,
            min(self.quantity_rules.max, value),
        )

    def set_recruit_quantity(self, count: int) -> None:
        """Программно задаёт количество найма с ограничением диапазона."""

        value = max(
            self.quantity_rules.min,
            min(self.quantity_rules.max, int(count)),
        )
        self.quantity_field.set_text(str(value))
        self._sync_quantity_controls()

    def _normalize_quantity_field(self) -> None:
        raw = self.quantity_field.text.strip()
        if not raw.isdigit():
            self.quantity_field.set_text("")
            return
        self.quantity_field.set_text(str(self.recruit_quantity()))

    def _reset_quantity(self) -> None:
        self.quantity_field.set_text("")
        self.quantity_field.focused = False
        self._sync_quantity_controls()

    def _on_quantity_change(self) -> None:
        self._sync_quantity_controls()

    def _on_quantity_submit(self) -> None:
        self.quantity_field.focused = False
        self._normalize_quantity_field()
        self._sync_quantity_controls()

    def _blur_quantity_field(self) -> None:
        if not self.quantity_field.focused:
            return
        self.quantity_field.focused = False
        self._normalize_quantity_field()
        self._sync_quantity_controls()

    def _step_quantity(self, delta: int) -> None:
        if self.state is None:
            return
        self.set_recruit_quantity(self.recruit_quantity() + delta)

    def _sync_quantity_controls(self) -> None:
        """Включает поле и кнопки шага только на вкладке найма."""

        active = self.state is not None and self._show_quantity()
        self.quantity_field.enabled = active
        if not active:
            self.quantity_field.focused = False
            self.quantity_minus.enabled = False
            self.quantity_plus.enabled = False
            return
        quantity = self.recruit_quantity()
        self.quantity_minus.enabled = quantity > self.quantity_rules.min
        self.quantity_plus.enabled = quantity < self.quantity_rules.max

    @property
    def captures_text(self) -> bool:
        """Перехватывает ли экран цифровые клавиши для поля количества."""

        return self.quantity_field.focused

    def handle_escape(self) -> bool:
        """Снимает фокус с поля количества; иначе ESC открывает паузу."""

        if self.quantity_field.focused:
            self._blur_quantity_field()
            return True
        return False

    def _build_tabs(self, content: pygame.Rect) -> None:
        """Раскладывает вкладки в строку по ширине с учётом подписей и значков."""

        tabs = CATALOG.tabs
        gap_total = TAB_GAP * max(0, len(tabs) - 1)
        font_size = 13
        base: list[int] = []
        for candidate in range(13, 8, -1):
            font_size = candidate
            base = [
                ui.Button.required_width(
                    tab.title,
                    self.app.fonts,
                    font_size=candidate,
                    accent=True,
                    icon=tab.icon or None,
                    height=TAB_H,
                )
                for tab in tabs
            ]
            if sum(base) + gap_total <= content.width:
                break
        extra = max(0, content.width - gap_total - sum(base))
        add, remainder = divmod(extra, max(1, len(base)))
        widths = [
            width + add + (1 if index < remainder else 0)
            for index, width in enumerate(base)
        ]
        x = content.left
        y = content.top + 60
        for tab, width in zip(tabs, widths):
            self.tab_buttons.append(
                (
                    tab.key,
                    ui.Button(
                        (x, y, width, TAB_H),
                        tab.title,
                        lambda key=tab.key: self.select_tab(key),
                        font_size=font_size,
                        icon=tab.icon or None,
                    ),
                )
            )
            x += width + TAB_GAP

    def _context(self) -> dict[str, str]:
        """Показатели партии и счётчики проектов для шаблонов."""

        if self.state is None:
            return {}
        return build_context(self.state)

    def _sync_tabs(self) -> None:
        for key, button in self.tab_buttons:
            button.accent = key == self.active_key

    # --------------------------------------------------------------- выборы

    def _player_provinces(self):
        if self.state is None:
            return []
        return self.state.player_provinces

    def _ensure_selection(self) -> None:
        """Поддерживает корректные выбранные провинцию и державу-цель."""

        if self.state is None:
            return
        provinces = self._player_provinces()
        keys = [province.key for province in provinces]
        if self.selected_province_key not in keys:
            self.selected_province_key = keys[0] if keys else ""
        if self.state.project_target not in self.state.nations:
            self.state.project_target = next(iter(self.state.nations), "")

    def _selected_province(self):
        provinces = self._player_provinces()
        for province in provinces:
            if province.key == self.selected_province_key:
                return province
        return provinces[0] if provinces else None

    def _cycle_province(self) -> None:
        """Переключает выбранную провинцию по кругу."""

        provinces = self._player_provinces()
        if not provinces:
            return
        keys = [province.key for province in provinces]
        index = keys.index(self.selected_province_key) if self.selected_province_key in keys else -1
        self.selected_province_key = keys[(index + 1) % len(keys)]
        self.notice = ""

    def _cycle_target(self) -> None:
        """Переключает державу-цель враждебных проектов по кругу."""

        if self.state is None:
            return
        keys = [nation.key for nation in self.state.foreign_nations]
        if not keys:
            return
        index = keys.index(self.state.project_target) if self.state.project_target in keys else -1
        self.state.project_target = keys[(index + 1) % len(keys)]
        self.notice = ""

    # --------------------------------------------------------------- действия

    def select_tab(self, key: str) -> None:
        """Переключает вкладку, пересчитывает разметку и сбрасывает прокрутку."""

        if key not in CATALOG.tab_keys:
            return
        if key != self.active_key:
            self.active_key = key
            self.scroll = 0.0
            self._dragging_scroll = False
            self._reset_quantity()
        self._sync_layout()
        self._sync_tabs()
        self._sync_quantity_controls()

    def _build(self, building_key: str) -> None:
        """Закладывает выбранный проект в выбранной провинции."""

        if self.state is None:
            return
        self._ensure_selection()
        if not self.selected_province_key:
            self.notify(_SCREEN["empty"], error=True)
            return
        ok, message = projects.build_project(
            self.state, building_key, self.selected_province_key
        )
        self.notify(message, error=not ok)
        self.update(0)

    def _recruit(self, unit_key: str) -> None:
        """Нанимает боевую единицу через общий найм армии."""

        if self.state is None:
            return
        ok, message = self.state.recruit(unit_key, self.recruit_quantity())
        self.notify(message, error=not ok)
        self.update(0)

    def _card_button_rect(self, rect: pygame.Rect) -> pygame.Rect:
        return pygame.Rect(
            rect.right - 16 - ACTION_BUTTON_W,
            rect.bottom - ACTION_BOTTOM_PAD - ACTION_BUTTON_H,
            ACTION_BUTTON_W,
            ACTION_BUTTON_H,
        )

    def _hit_card_button(
        self, pos: tuple[int, int]
    ) -> tuple[str, str] | None:
        """Определяет нажатую кнопку действия на карточке."""

        if not self.view_rect.collidepoint(pos) or self.state is None:
            return None
        if self._show_quantity() and pos[1] < self.quantity_rect.bottom:
            return None
        items, _total = self._layout()
        for item in items:
            kind = item["kind"]
            if kind not in {"building", "unit"}:
                continue
            rect = item["rect"]
            if not rect.colliderect(self.view_rect) or not rect.collidepoint(pos):
                continue
            if self._card_button_rect(rect).collidepoint(pos):
                return str(kind), str(item["key"])
        return None

    def on_enter(self) -> None:
        if self.active_key not in CATALOG.tab_keys:
            self.active_key = CATALOG.initial_tab
        self._ensure_selection()
        self._sync_layout()
        self._sync_tabs()
        self.scroll = max(0.0, min(self._max_scroll(), self.scroll))
        self._reset_quantity()
        self.update(0)

    def on_new_game(self) -> None:
        self.active_key = CATALOG.initial_tab
        self.scroll = 0.0
        self._dragging_scroll = False
        self.selected_province_key = ""
        self.notice = ""
        self._reset_quantity()
        self._sync_layout()
        self._sync_tabs()

    # --------------------------------------------------------------- разметка

    def _show_selectors(self) -> bool:
        """Нужны ли селекторы на активной вкладке."""

        return CATALOG.tab(self.active_key).kind in {"buildings", "actions"}

    def _show_province_selector(self) -> bool:
        """Показывать ли выбор провинции (нужен обоим окнам проектов)."""

        return CATALOG.tab(self.active_key).kind in {"buildings", "actions"}

    def _show_target_selector(self) -> bool:
        """Показывать ли выбор цели: только если в окне есть враждебные проекты."""

        if not self._show_province_selector():
            return False
        return any(
            CATALOG.buildings[key].is_enemy
            for group in CATALOG.groups_for(self.active_key)
            for key in group.buildings
        )

    def _sync_layout(self) -> None:
        """Сдвигает сводку и список вверх, если селекторы скрыты."""

        show_selectors = self._show_selectors()
        summary_top = SUMMARY_TOP if show_selectors else SUMMARY_NO_SELECTOR_TOP
        view_top = VIEW_TOP if show_selectors else VIEW_NO_SELECTOR_TOP
        self.summary_rect = pygame.Rect(
            self.body_rect.left + 16,
            self.body_rect.top + summary_top,
            self.body_rect.width - 32,
            SUMMARY_H,
        )
        self.view_rect = pygame.Rect(
            self.body_rect.left + 16,
            self.body_rect.top + view_top,
            self.body_rect.width - 44,
            self.body_rect.height - view_top - 12,
        )
        if hasattr(self, "quantity_field"):
            self._position_quantity_controls()

    def _scroll_track(self) -> pygame.Rect:
        return pygame.Rect(
            self.body_rect.right - 18,
            self.view_rect.top,
            4,
            self.view_rect.height,
        )

    def _scroll_track_hit(self) -> pygame.Rect:
        return self._scroll_track().inflate(12, 2)

    def _layout(self) -> tuple[list[dict[str, object]], float]:
        """Раскладывает группы, карточки проектов или карточки боевых единиц."""

        tab = CATALOG.tab(self.active_key)
        view = self.view_rect
        items: list[dict[str, object]] = []
        y = 0.0
        if tab.kind in {"buildings", "actions"}:
            context = self._context()
            title_font = self.app.fonts.get(14, bold=True)
            desc_font = self.app.fonts.get(11)
            groups = CATALOG.groups_for(self.active_key)
            for group in groups:
                self._layout_group(
                    group,
                    items,
                    view,
                    context,
                    title_font,
                    desc_font,
                    y,
                )
                rows = self._group_rows(group)
                y += self._group_header_height(
                    group, view, context, title_font, desc_font
                )
                y += rows * BUILDING_CARD_H + max(0, rows - 1) * CARD_GAP
                y += GROUP_GAP
            total = max(0.0, y - GROUP_GAP) if groups else 0.0
            return items, total

        keys = list(UNITS)
        columns = max(1, min(UNIT_COLUMNS, max(1, len(keys))))
        card_w = (view.width - CARD_GAP * (columns - 1)) // columns
        offset = QUANTITY_TOP_INSET if self._show_quantity() else 0
        for index, key in enumerate(keys):
            row, column = divmod(index, columns)
            rect = pygame.Rect(
                view.left + column * (card_w + CARD_GAP),
                int(
                    view.top
                    + offset
                    + row * (UNIT_CARD_H + CARD_GAP)
                    - self.scroll
                ),
                card_w,
                UNIT_CARD_H,
            )
            items.append({"kind": "unit", "key": key, "rect": rect})
        rows = (len(keys) + columns - 1) // columns
        total = (
            offset
            + rows * UNIT_CARD_H
            + max(0, rows - 1) * CARD_GAP
            if keys
            else 0.0
        )
        return items, float(total)

    @staticmethod
    def _group_rows(group: ProjectGroup) -> int:
        columns = max(1, min(group.columns, max(1, len(group.buildings))))
        return (len(group.buildings) + columns - 1) // columns

    def _group_header_height(
        self,
        group: ProjectGroup,
        view: pygame.Rect,
        context: dict[str, str],
        title_font,
        desc_font,
    ) -> float:
        title_h = title_font.get_linesize() + 4
        desc_text = render(group.description, **context)
        desc_h = 0
        if desc_text:
            lines = ui.wrap_text(desc_text, desc_font, view.width - 8)
            desc_h = len(lines) * (desc_font.get_linesize() + 2) - 2
        return float(title_h + desc_h + 6)

    def _layout_group(
        self,
        group: ProjectGroup,
        items: list[dict[str, object]],
        view: pygame.Rect,
        context: dict[str, str],
        title_font,
        desc_font,
        y: float,
    ) -> None:
        title_text = render(group.title, **context)
        desc_text = render(group.description, **context)
        title_h = title_font.get_linesize() + 4
        desc_lines: list[str] = []
        desc_h = 0
        if desc_text:
            desc_lines = ui.wrap_text(desc_text, desc_font, view.width - 8)
            desc_h = len(desc_lines) * (desc_font.get_linesize() + 2) - 2
        items.append(
            {
                "kind": "group",
                "title": title_text,
                "description": desc_text,
                "y": y,
                "title_h": title_h,
                "desc_lines": desc_lines,
                "desc_h": desc_h,
            }
        )
        y += title_h + desc_h + 6
        columns = max(1, min(group.columns, max(1, len(group.buildings))))
        card_w = (view.width - CARD_GAP * (columns - 1)) // columns
        for index, key in enumerate(group.buildings):
            row, column = divmod(index, columns)
            rect = pygame.Rect(
                view.left + column * (card_w + CARD_GAP),
                int(view.top + y + row * (BUILDING_CARD_H + CARD_GAP) - self.scroll),
                card_w,
                BUILDING_CARD_H,
            )
            items.append({"kind": "building", "key": key, "rect": rect})

    def _max_scroll(self) -> float:
        _items, total = self._layout()
        return max(0.0, total - self.view_rect.height)

    def _scroll_to_pos(self, y: int) -> None:
        track = self._scroll_track()
        max_scroll = self._max_scroll()
        if max_scroll <= 0 or track.height <= 0:
            self.scroll = 0.0
            return
        clamped = max(track.top, min(track.bottom, y))
        ratio = (clamped - track.top) / track.height
        self.scroll = max_scroll * ratio
