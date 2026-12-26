"""Экран ключевых ведомств: вкладки, сводка и карточки учреждений."""

from __future__ import annotations

import pygame

import game.config as C
from game.core.content import render
from game.politics.decisions import Decision, available_decisions, execute_decision
from game.politics.institutions import CATALOG, InstitutionCard, build_context
from game.presentation import ui
from game.screens.core.base import Screen
from game.screens.realm.court import COURT_TAB, CourtPanelMixin

_SCREEN = CATALOG.screen
TAB_H = 40
TAB_GAP = 8
BODY_TOP = 110
CARD_H = 272
CARD_GAP = 12
CARD_DESC_H = 54
CARD_ROWS_TOP = 120
CARD_ROW_H = 18
CARD_BOTTOM_PAD = 12
FUNDING_ROWS = 2
FUNDING_BUTTON_W = 136
FUNDING_BUTTON_H = 34
FUNDING_BUTTON_GAP = 8
ACTION_BUTTON_W = 168
ACTION_BUTTON_H = 34
STEP_FIELD_W = 64
STEP_FIELD_H = 28
GROUP_GAP = 24
SCROLL_STEP = 64


class InstitutionsScreen(CourtPanelMixin, Screen):
    """Ключевые ведомства Империи: вкладки сверху и карточки внутри."""

    title = _SCREEN["title"]

    def __init__(self, app) -> None:
        super().__init__(app)
        content = self.content_rect()
        self.active_key = CATALOG.initial_tab
        self.scroll = 0.0
        self._content_height = 0.0
        self._dragging_scroll = False
        self.tab_buttons: list[tuple[str, ui.Button]] = []
        self._build_tabs(content)
        self.body_rect = pygame.Rect(
            content.left,
            content.top + BODY_TOP,
            content.width,
            content.height - BODY_TOP,
        )
        self.summary_rect = pygame.Rect(
            self.body_rect.left + 16,
            self.body_rect.top + 12,
            self.body_rect.width - 32,
            76,
        )
        self.view_rect = pygame.Rect(
            self.body_rect.left + 16,
            self.body_rect.top + 100,
            self.body_rect.width - 44,
            self.body_rect.height - 114,
        )
        rules = CATALOG.funding
        self.funding_step_field = ui.InputField(
            (
                self.summary_rect.right - 14 - STEP_FIELD_W,
                self.summary_rect.top + 36,
                STEP_FIELD_W,
                STEP_FIELD_H,
            ),
            "",
            placeholder=rules.step_placeholder,
            max_length=max(1, len(str(rules.step_max))),
            digits_only=True,
            font_size=12,
            on_change=self._on_funding_step_change,
            on_submit=self._on_funding_step_submit,
        )
        self.funding_buttons: dict[tuple[str, str], ui.Button] = {}
        for card in CATALOG.funded_cards():
            for action, label in (
                ("down", rules.decrease_label),
                ("up", rules.increase_label),
            ):
                self.funding_buttons[(card.key, action)] = ui.Button(
                    (0, 0, FUNDING_BUTTON_W, FUNDING_BUTTON_H),
                    label,
                    lambda key=card.key, step=action: self._change_funding(
                        key, step
                    ),
                    font_size=13,
                )
        self.action_buttons: dict[str, ui.Button] = {}
        for tab in CATALOG.tabs:
            for group in tab.groups:
                for card in group.cards:
                    if not card.action:
                        continue
                    self.action_buttons[card.key] = ui.Button(
                        (0, 0, ACTION_BUTTON_W, ACTION_BUTTON_H),
                        card.action_label,
                        lambda target=card.action: self._open_action(target),
                        font_size=11,
                    )
        self._funding_decisions: dict[str, Decision] = {}
        self._funding_signature: tuple | None = None
        self._sync_tabs()
        self._refresh_funding()

    def _build_tabs(self, content: pygame.Rect) -> None:
        """Раскладывает вкладки в одну строку по ширине подписей.

        Ширина каждой вкладки считается с учётом безопасных полей рамки,
        значка и шрифта активной вкладки (жирного). Если все подписи не
        помещаются в строку, кегль вкладок уменьшается до минимального.
        """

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
        """Показатели партии для шаблонов ведомств."""

        if self.state is None:
            return {}
        return build_context(self.state)

    def _sync_tabs(self) -> None:
        for key, button in self.tab_buttons:
            button.accent = key == self.active_key

    @property
    def captures_text(self) -> bool:
        """Перехватывает ли экран цифровые клавиши для поля шага."""

        return self.funding_step_field.focused

    def handle_escape(self) -> bool:
        """Снимает фокус с поля шага; иначе ESC открывает паузу."""

        if self.funding_step_field.focused:
            self.funding_step_field.focused = False
            return True
        return False

    # --------------------------------------------------------------- действия

    def select_tab(self, key: str) -> None:
        """Переключает вкладку ведомства и сбрасывает прокрутку."""

        if key not in CATALOG.tab_keys:
            return
        if key != self.active_key:
            self.active_key = key
            self.scroll = 0.0
            self._dragging_scroll = False
        self._sync_tabs()

    def funding_step(self) -> int:
        """Шаг финансирования из поля ввода в пределах правил JSON."""

        rules = CATALOG.funding
        raw = self.funding_step_field.text.strip()
        if not raw.isdigit():
            return rules.step_default
        value = int(raw)
        return max(rules.step_min, min(rules.step_max, value))

    def set_funding_step(self, step: int) -> None:
        """Программно задаёт шаг финансирования и обновляет решения."""

        rules = CATALOG.funding
        value = max(rules.step_min, min(rules.step_max, int(step)))
        self.funding_step_field.set_text(str(value))
        if self.state is not None:
            self._refresh_funding()

    def _on_funding_step_change(self) -> None:
        """Пересобирает решения при редактировании поля шага."""

        if self.state is not None:
            self._refresh_funding()

    def _on_funding_step_submit(self) -> None:
        """Завершает ввод шага по Enter."""

        self.funding_step_field.focused = False

    def _current_funding_signature(self) -> tuple | None:
        """Подпись показателей, от которых зависит доступность решений."""

        if self.state is None:
            return None
        return (
            self.state.metrics.money,
            self.state.metrics.mana,
            tuple(sorted(self.state.institution_funding.items())),
            self.funding_step(),
        )

    def _sync_funding_buttons(self) -> None:
        """Включает кнопки финансирования, доступные при текущей казне."""

        for (card_key, action), button in self.funding_buttons.items():
            decision = self._funding_decisions.get(
                f"funding:{card_key}:{action}"
            )
            button.enabled = decision is not None and decision.enabled

    def _refresh_funding(self) -> None:
        """Пересобирает платные решения о финансировании для кнопок карточек."""

        self._funding_decisions = {}
        if self.state is not None:
            self._funding_decisions = {
                decision.key: decision
                for decision in available_decisions(
                    self.state, funding_step=self.funding_step()
                )
                if decision.action == "funding"
            }
        self._funding_signature = self._current_funding_signature()
        self._sync_funding_buttons()

    def _change_funding(self, card_key: str, action: str) -> None:
        """Меняет финансирование ведомства кнопкой на его карточке."""

        if self.state is None:
            return
        if self._current_funding_signature() != self._funding_signature:
            self._refresh_funding()
        decision = self._funding_decisions.get(f"funding:{card_key}:{action}")
        if decision is None:
            self._refresh_funding()
            decision = self._funding_decisions.get(
                f"funding:{card_key}:{action}"
            )
        if decision is None:
            return
        ok, message = execute_decision(self.state, decision)
        self.notify(message, error=not ok)
        self._refresh_funding()

    def _open_action(self, target: str) -> None:
        """Открывает связанный экран (например, военный конструктор)."""

        if self.state is None or not target:
            return
        self.app.go(target)

    @staticmethod
    def _card_height(card: InstitutionCard) -> int:
        """Высота карточки с учётом её фактов и статистики."""

        rows = len(card.facts) + len(card.stats)
        if card.funding is not None:
            rows += FUNDING_ROWS
        needed = CARD_ROWS_TOP + rows * CARD_ROW_H + 6 + 10 + FUNDING_BUTTON_H + CARD_BOTTOM_PAD
        return max(CARD_H, needed)

    @staticmethod
    def _card_rows(
        card: InstitutionCard, rendered: dict[str, object]
    ) -> list[tuple[str, str, bool]]:
        """Строки карточки: факты, статистика, затем финансирование."""

        base_count = len(card.facts)
        facts = list(rendered["facts"])
        rows = [
            (str(label), str(value), False)
            for label, value in facts[:base_count]
        ]
        rows.extend(
            (str(label), str(value), True)
            for label, value in rendered.get("stats", [])
        )
        rows.extend(
            (str(label), str(value), False)
            for label, value in facts[base_count:]
        )
        return rows

    def _action_button_rect(self, rect: pygame.Rect) -> pygame.Rect:
        """Прямоугольник кнопки перехода на связанный экран."""

        return pygame.Rect(
            rect.left + 16,
            rect.bottom - CARD_BOTTOM_PAD - ACTION_BUTTON_H,
            ACTION_BUTTON_W,
            ACTION_BUTTON_H,
        )

    def _hit_action_button(self, pos: tuple[int, int]) -> str | None:
        """Определяет, какая кнопка перехода нажата на карточке."""

        if not self.view_rect.collidepoint(pos):
            return None
        items, _total = self._layout()
        for item in items:
            if item["kind"] != "card":
                continue
            card: InstitutionCard = item["card"]
            if not card.action:
                continue
            rect = item["rect"]
            if not rect.colliderect(self.view_rect) or not rect.collidepoint(pos):
                continue
            if self._action_button_rect(rect).collidepoint(pos):
                return card.action
        return None

    def _funding_button_rects(
        self, rect: pygame.Rect
    ) -> tuple[pygame.Rect, pygame.Rect]:
        """Прямоугольники кнопок «уменьшить» и «увеличить» на карточке."""

        up = pygame.Rect(
            rect.right - 16 - FUNDING_BUTTON_W,
            rect.bottom - CARD_BOTTOM_PAD - FUNDING_BUTTON_H,
            FUNDING_BUTTON_W,
            FUNDING_BUTTON_H,
        )
        down = pygame.Rect(
            up.left - FUNDING_BUTTON_GAP - FUNDING_BUTTON_W,
            up.top,
            FUNDING_BUTTON_W,
            FUNDING_BUTTON_H,
        )
        return down, up

    def _hit_funding_button(
        self, pos: tuple[int, int]
    ) -> tuple[str, str] | None:
        """Определяет, какая кнопка финансирования нажата."""

        if not self.view_rect.collidepoint(pos):
            return None
        items, _total = self._layout()
        for item in items:
            if item["kind"] != "card":
                continue
            rect = item["rect"]
            if not rect.colliderect(self.view_rect) or not rect.collidepoint(pos):
                continue
            card = item["card"]
            if card.funding is None:
                continue
            down_rect, up_rect = self._funding_button_rects(rect)
            if up_rect.collidepoint(pos):
                return card.key, "up"
            if down_rect.collidepoint(pos):
                return card.key, "down"
        return None

    def on_enter(self) -> None:
        if self.active_key not in CATALOG.tab_keys:
            self.active_key = CATALOG.initial_tab
        self.funding_step_field.focused = False
        self._sync_tabs()
        self.scroll = max(0.0, min(self._max_scroll(), self.scroll))
        self._refresh_funding()
        self._sync_court_notice()

    def on_new_game(self) -> None:
        self.active_key = CATALOG.initial_tab
        self.scroll = 0.0
        self._dragging_scroll = False
        self.notice = ""
        self._court_notice_signature = None
        self.funding_step_field.set_text("")
        self.funding_step_field.focused = False
        self._sync_tabs()
        self._refresh_funding()

    # --------------------------------------------------------------- разметка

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
        """Раскладывает группы и карточки активной вкладки."""

        tab = CATALOG.tab(self.active_key)
        view = self.view_rect
        context = self._context()
        title_font = self.app.fonts.get(14, bold=True)
        desc_font = self.app.fonts.get(11)
        items: list[dict[str, object]] = []
        y = 0.0
        for group in tab.groups:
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
            columns = max(1, min(group.columns, max(1, len(group.cards))))
            card_w = (view.width - CARD_GAP * (columns - 1)) // columns
            rows = (len(group.cards) + columns - 1) // columns
            row_heights = [
                max(
                    self._card_height(card)
                    for card in group.cards[row * columns : (row + 1) * columns]
                )
                for row in range(rows)
            ]
            row_tops: list[int] = []
            offset = 0
            for height in row_heights:
                row_tops.append(offset)
                offset += height + CARD_GAP
            for index, card in enumerate(group.cards):
                row, column = divmod(index, columns)
                card_h = self._card_height(card)
                rect = pygame.Rect(
                    view.left + column * (card_w + CARD_GAP),
                    int(view.top + y + row_tops[row] - self.scroll),
                    card_w,
                    card_h,
                )
                items.append({"kind": "card", "card": card, "rect": rect})
            y += sum(row_heights) + max(0, rows - 1) * CARD_GAP
            y += GROUP_GAP
        if self.active_key == COURT_TAB:
            items, y = self._court_layout(items, y, view)
            total = max(0.0, y)
        else:
            total = max(0.0, y - GROUP_GAP) if tab.groups else 0.0
        return items, total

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

    # --------------------------------------------------------------- события

    def handle_event(self, event: pygame.event.Event) -> None:
        if (
            event.type == pygame.KEYDOWN
            and self.funding_step_field.focused
            and self.funding_step_field.handle_key(event)
        ):
            return
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if self.funding_step_field.contains(event.pos):
                self.funding_step_field.focused = True
                return
            if self.funding_step_field.focused:
                self.funding_step_field.focused = False
        buttons = [button for _key, button in self.tab_buttons]
        if self.handle_buttons(event, buttons):
            return
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            action = self._hit_action_button(event.pos)
            if action is not None:
                self._open_action(action)
                return
            hit = self._hit_funding_button(event.pos)
            if hit is not None:
                self._change_funding(*hit)
                return
            if self._max_scroll() > 0 and self._scroll_track_hit().collidepoint(
                event.pos
            ):
                self._dragging_scroll = True
                self._scroll_to_pos(event.pos[1])
                return
        elif event.type == pygame.MOUSEMOTION and self._dragging_scroll:
            self._scroll_to_pos(event.pos[1])
            return
        elif event.type == pygame.MOUSEBUTTONUP and event.button == 1:
            self._dragging_scroll = False
        elif (
            event.type == pygame.MOUSEWHEEL
            and self.content_rect().collidepoint(pygame.mouse.get_pos())
        ):
            self.scroll = max(
                0.0,
                min(
                    self._max_scroll(),
                    self.scroll - event.y * SCROLL_STEP,
                ),
            )

    def update(self, dt: float) -> None:
        self._sync_tabs()
        self.funding_step_field.enabled = self.state is not None
        if not self.funding_step_field.enabled:
            self.funding_step_field.focused = False
        for button in self.action_buttons.values():
            button.enabled = self.state is not None
        if self._current_funding_signature() != self._funding_signature:
            self._refresh_funding()
        self.scroll = max(0.0, min(self._max_scroll(), self.scroll))

    # -------------------------------------------------------------- отрисовка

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
            _SCREEN["scroll_hint"],
            self.app.fonts.get(10),
            C.TEXT_FAINT,
            (box.right, box.top),
            anchor="topright",
        )
        text_rect = pygame.Rect(
            box.left, box.top + 22, box.width - 236, box.height - 22
        )
        ui.draw_fitted_text(
            surface,
            render(tab.summary, **context),
            self.app.fonts,
            C.TEXT,
            text_rect,
            preferred_size=12,
            min_size=9,
            line_gap=2,
        )
        if self.state is not None:
            rules = CATALOG.funding
            field = self.funding_step_field
            ui.draw_text(
                surface,
                rules.step_label,
                self.app.fonts.get(11, bold=True),
                C.TEXT_DIM,
                (field.rect.left - 8, field.rect.centery),
                anchor="midright",
            )
            field.draw(surface, self.app.fonts)
        pygame.draw.line(
            surface,
            C.BORDER,
            (self.body_rect.left + 16, self.body_rect.top + 94),
            (self.body_rect.right - 16, self.body_rect.top + 94),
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

    def _draw_funding_controls(
        self,
        surface: pygame.Surface,
        card: InstitutionCard,
        rect: pygame.Rect,
    ) -> None:
        """Рисует кнопки изменения финансирования и цену шага на карточке."""

        rules = CATALOG.funding
        down_rect, up_rect = self._funding_button_rects(rect)
        rects = {"down": down_rect, "up": up_rect}
        for action in ("down", "up"):
            button = self.funding_buttons.get((card.key, action))
            if button is None:
                continue
            button.rect = rects[action]
            button.draw(surface, self.app.fonts)

        decisions = (
            self._funding_decisions.get(f"funding:{card.key}:down"),
            self._funding_decisions.get(f"funding:{card.key}:up"),
        )
        available = [
            item for item in decisions if item is not None and item.enabled
        ]
        reason = ""
        if not available:
            for decision in decisions:
                if decision is not None and decision.reason:
                    reason = decision.reason
                    break
        cost_text = ""
        for decision in (*available, *decisions):
            if decision is not None and decision.cost_text:
                cost_text = decision.cost_text
                break
        if reason:
            note = reason
            note_color = C.DANGER
        elif cost_text:
            note = render(rules.step_cost_format, cost=cost_text)
            note_color = C.TEXT_DIM
        else:
            note = ""
            note_color = C.TEXT_FAINT
        note_w = down_rect.left - 10 - (rect.left + 16)
        if card.action:
            note = ""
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
                (rect.left + 16, down_rect.centery),
                anchor="midleft",
            )

    def _draw_card(
        self,
        surface: pygame.Surface,
        card: InstitutionCard,
        rendered: dict[str, object],
        rect: pygame.Rect,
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
        name = str(rendered["name"])
        ui.draw_icon_or_placeholder(
            surface,
            self.app.fonts,
            str(rendered["icon"]),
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
        ui.draw_text(
            surface,
            name_text,
            name_font,
            C.TEXT,
            (text_x, rect.top + 8),
        )
        subtitle = str(rendered["subtitle"])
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

        desc_rect = pygame.Rect(
            rect.left + 16,
            rect.top + 54,
            rect.width - 32,
            CARD_DESC_H,
        )
        ui.draw_fitted_text(
            surface,
            str(rendered["description"]),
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
            (rect.left + 16, rect.top + 113),
            (rect.right - 16, rect.top + 113),
        )
        label_font = self.app.fonts.get(10)
        rows = self._card_rows(card, rendered)
        for index, (label, value, is_stat) in enumerate(rows):
            fy = rect.top + CARD_ROWS_TOP + index * CARD_ROW_H
            ui.draw_text(
                surface,
                label,
                label_font,
                C.GOLD_DARK if is_stat else C.TEXT_FAINT,
                (rect.left + 16, fy),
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
                C.TEXT,
                (rect.right - 16, fy - 1),
                anchor="topright",
            )

        if card.funding is not None:
            line_y = rect.bottom - CARD_BOTTOM_PAD - FUNDING_BUTTON_H - 8
            pygame.draw.line(
                surface,
                C.BORDER,
                (rect.left + 16, line_y),
                (rect.right - 16, line_y),
            )
            self._draw_funding_controls(surface, card, rect)
        if card.action:
            button = self.action_buttons.get(card.key)
            if button is not None:
                button.rect = self._action_button_rect(rect)
                button.enabled = self.state is not None
                button.draw(surface, self.app.fonts)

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
        """Показывает временное уведомление о смене финансирования."""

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
        tab = CATALOG.tab(self.active_key)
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
                if item["kind"] == "group":
                    self._draw_group(surface, item, view)
                    continue
                if item["kind"] == "court_panel":
                    self._draw_court_panel(surface, item, view)
                    continue
                rect = item["rect"]
                if not rect.colliderect(view):
                    continue
                card = item["card"]
                level = None
                if self.state is not None and card.funding is not None:
                    level = self.state.institution_funding.get(
                        card.key, CATALOG.funding.initial_level
                    )
                rendered = card.rendered(context, funding_level=level)
                self._draw_card(surface, card, rendered, rect)
        finally:
            surface.set_clip(previous_clip)
        self._draw_scrollbar(surface, total)
        self._draw_notice(surface)
