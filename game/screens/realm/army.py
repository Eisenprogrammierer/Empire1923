"""Экран армии: найм, роспуск, людские ресурсы."""

from __future__ import annotations

import pygame

import game.config as C
from game.campaign.state import MANPOWER_LABELS, MANPOWER_ORDER, UNITS
from game.core.content import render
from game.presentation import assets, ui
from game.screens.core.base import Screen
from game.world import rules
from game.world.nations import NATIONS

MANPOWER_COLORS = {
    "peasants": (146, 196, 152),
    "burghers": (112, 156, 245),
    "nobles": (214, 178, 96),
    "clergy": (176, 148, 214),
}

UNIT_FALLBACK_SPRITES = {
    "infantry": "unit_infantry",
    "cavalry": "unit_cavalry",
    "artillery": "unit_artillery",
    "mages": "unit_mages",
}

ROW_HEIGHT = 112
ROW_STEP = 122
SUMMARY_HEIGHT = 84
CAMP_HEIGHT = 132
RECRUIT_W = 104
DISBAND_W = 124
BUTTON_GAP = 8
BUTTON_RIGHT_PAD = 12
BUTTONS_RESERVED_W = RECRUIT_W + DISBAND_W + BUTTON_GAP + BUTTON_RIGHT_PAD + 8
QUANTITY_BAR_TOP = 44
QUANTITY_BAR_H = 38
QUANTITY_LABEL_W = 100
QUANTITY_BUTTON_W = 52
QUANTITY_BUTTON_H = 28
QUANTITY_FIELD_W = 56
QUANTITY_GAP = 6
ROWS_TOP = 90


class ArmyScreen(Screen):
    """Экран армии: гарнизон, найм, роспуск и людские ресурсы."""

    title = rules.ARMY_SCREEN.title

    def __init__(self, app) -> None:
        super().__init__(app)
        content = self.content_rect()
        left_w = int(content.width * 0.62)
        self.left_rect = pygame.Rect(content.x, content.y, left_w, content.height)
        self.right_rect = pygame.Rect(
            self.left_rect.right + C.PANEL_GAP,
            content.y,
            content.width - left_w - C.PANEL_GAP,
            content.height,
        )
        self.row_rects: dict[str, pygame.Rect] = {}
        self.buttons: list[ui.Button] = []
        self.scroll = 0
        self._unit_keys = list(UNITS)
        self.camp_rect = pygame.Rect(
            self.left_rect.left,
            self.left_rect.bottom - CAMP_HEIGHT,
            self.left_rect.width,
            CAMP_HEIGHT,
        )
        self.summary_rect = pygame.Rect(
            self.left_rect.left,
            self.camp_rect.top - 8 - SUMMARY_HEIGHT,
            self.left_rect.width,
            SUMMARY_HEIGHT,
        )
        rows_top = self.left_rect.top + ROWS_TOP
        self.rows_viewport = pygame.Rect(
            self.left_rect.left,
            rows_top,
            self.left_rect.width,
            max(0, self.summary_rect.top - 6 - rows_top),
        )
        self.quantity_rules = rules.RECRUIT_QUANTITY
        self.quantity_rect = pygame.Rect(
            self.left_rect.left + 12,
            self.left_rect.top + QUANTITY_BAR_TOP,
            self.left_rect.width - 24,
            QUANTITY_BAR_H,
        )
        control_y = self.quantity_rect.top + (
            self.quantity_rect.height - QUANTITY_BUTTON_H
        ) // 2
        minus_rect = pygame.Rect(
            self.quantity_rect.left + QUANTITY_LABEL_W,
            control_y,
            QUANTITY_BUTTON_W,
            QUANTITY_BUTTON_H,
        )
        field_rect = pygame.Rect(
            minus_rect.right + QUANTITY_GAP,
            control_y,
            QUANTITY_FIELD_W,
            QUANTITY_BUTTON_H,
        )
        plus_rect = pygame.Rect(
            field_rect.right + QUANTITY_GAP,
            control_y,
            QUANTITY_BUTTON_W,
            QUANTITY_BUTTON_H,
        )
        self.quantity_field = ui.InputField(
            field_rect,
            "",
            placeholder=self.quantity_rules.placeholder,
            max_length=max(1, len(str(self.quantity_rules.max))),
            digits_only=True,
            font_size=13,
            on_change=self._on_quantity_change,
            on_submit=self._on_quantity_submit,
        )
        self.quantity_minus = ui.Button(
            minus_rect,
            self.quantity_rules.decrease_label,
            lambda: self._step_quantity(-self.quantity_rules.step),
            font_size=14,
        )
        self.quantity_plus = ui.Button(
            plus_rect,
            self.quantity_rules.increase_label,
            lambda: self._step_quantity(self.quantity_rules.step),
            font_size=14,
        )
        self.buttons.extend([self.quantity_minus, self.quantity_plus])
        self.recruit_buttons: dict[str, ui.Button] = {}
        self.disband_buttons: dict[str, ui.Button] = {}
        for index, key in enumerate(self._unit_keys):
            row = self._row_rect(index)
            self.row_rects[key] = row
            disband = ui.Button(
                self._button_rect(row, "disband"),
                rules.ARMY_SCREEN.disband_label,
                lambda unit=key: self._disband(unit),
                font_size=13,
            )
            recruit = ui.Button(
                self._button_rect(row, "recruit"),
                rules.ARMY_SCREEN.recruit_label,
                lambda unit=key: self._recruit(unit),
                accent=True,
                font_size=13,
            )
            self.buttons.extend([recruit, disband])
            self.recruit_buttons[key] = recruit
            self.disband_buttons[key] = disband
        self._layout_rows()
        self._sync_controls()

    @staticmethod
    def _button_rect(row: pygame.Rect, kind: str) -> pygame.Rect:
        """Прямоугольник кнопки «Нанять» или «Распустить» в строке единицы."""

        disband = pygame.Rect(
            row.right - BUTTON_RIGHT_PAD - DISBAND_W,
            row.bottom - 40,
            DISBAND_W,
            28,
        )
        if kind == "disband":
            return disband
        return pygame.Rect(
            disband.left - BUTTON_GAP - RECRUIT_W,
            disband.top,
            RECRUIT_W,
            28,
        )

    def _row_rect(self, index: int) -> pygame.Rect:
        """Строка боевой единицы с учётом текущей прокрутки."""

        return pygame.Rect(
            self.left_rect.left,
            self.rows_viewport.top + index * ROW_STEP - int(self.scroll),
            self.left_rect.width,
            ROW_HEIGHT,
        )

    def _content_height(self) -> int:
        if not self._unit_keys:
            return 0
        return len(self._unit_keys) * ROW_STEP - (ROW_STEP - ROW_HEIGHT)

    def _max_scroll(self) -> int:
        return max(0, self._content_height() - self.rows_viewport.height)

    def _layout_rows(self) -> None:
        """Пересчитывает позиции строк и кнопок после прокрутки."""

        for index, key in enumerate(self._unit_keys):
            row = self._row_rect(index)
            self.row_rects[key] = row
            self.recruit_buttons[key].rect = self._button_rect(row, "recruit")
            self.disband_buttons[key].rect = self._button_rect(row, "disband")

    def _visible_keys(self) -> list[str]:
        return [
            key
            for key in self._unit_keys
            if self.row_rects[key].colliderect(self.rows_viewport)
        ]

    def _visible_buttons(self) -> list[ui.Button]:
        buttons: list[ui.Button] = []
        for key in self._visible_keys():
            buttons.append(self.recruit_buttons[key])
            buttons.append(self.disband_buttons[key])
        return buttons

    def _description_rect(self, row: pygame.Rect) -> pygame.Rect:
        """Область описания юнита слева от кнопок и счётчика."""

        return pygame.Rect(
            row.left + 84,
            row.top + 30,
            row.width - 84 - BUTTONS_RESERVED_W,
            27,
        )

    def _cost_rect(self, row: pygame.Rect) -> pygame.Rect:
        """Область строки стоимости под описанием юнита."""

        return pygame.Rect(
            row.left + 84,
            row.top + 59,
            row.width - 84 - BUTTONS_RESERVED_W,
            27,
        )

    def _reason_rect(self, row: pygame.Rect) -> pygame.Rect:
        """Область причины запрета найма под строкой стоимости."""

        return pygame.Rect(
            row.left + 84,
            row.top + 86,
            row.width - 84 - BUTTONS_RESERVED_W,
            18,
        )

    def _cost_text(self, key: str, count: int | None = None) -> str:
        """Строка суммарной цены, людских ресурсов и содержания для ``count``."""

        if count is None:
            count = self.recruit_quantity()
        unit = UNITS[key]
        screen = rules.ARMY_SCREEN
        manpower_text = ", ".join(
            render(
                screen.cost_manpower_format,
                amount=amount * count,
                label=MANPOWER_LABELS.get(kind, kind).lower(),
            )
            for kind, amount in unit.manpower_cost.items()
        )
        money_cost = (
            self.state.inflated_money(unit.money_cost) * count
            if self.state is not None
            else unit.money_cost * count
        )
        mana_cost = unit.mana_cost * count
        parts: list[str] = []
        if money_cost:
            parts.append(render(screen.cost_gold_format, amount=money_cost))
        if mana_cost:
            parts.append(render(screen.cost_mana_format, amount=mana_cost))
        price = screen.cost_price_separator.join(parts)
        upkeep = render(screen.cost_upkeep_format, upkeep=unit.upkeep * count)
        return screen.cost_parts_separator.join(
            part for part in (price, manpower_text, upkeep) if part
        )

    def _recruit_reason(self, key: str) -> str:
        """Причина запрета найма выбранного количества единиц."""

        if self.state is None:
            return ""
        return self.state.recruit_block_reason(key, self.recruit_quantity())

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
        self._sync_controls()

    def _normalize_quantity_field(self) -> None:
        raw = self.quantity_field.text.strip()
        if not raw.isdigit():
            self.quantity_field.set_text("")
            return
        self.quantity_field.set_text(str(self.recruit_quantity()))

    def _on_quantity_change(self) -> None:
        self._sync_controls()

    def _on_quantity_submit(self) -> None:
        self.quantity_field.focused = False
        self._normalize_quantity_field()
        self._sync_controls()

    def _blur_quantity_field(self) -> None:
        if not self.quantity_field.focused:
            return
        self.quantity_field.focused = False
        self._normalize_quantity_field()
        self._sync_controls()

    def _step_quantity(self, delta: int) -> None:
        if self.state is None:
            return
        self.set_recruit_quantity(self.recruit_quantity() + delta)

    def _sync_controls(self) -> None:
        """Включает и выключает кнопки по текущему количеству и средствам."""

        self.quantity_field.enabled = self.state is not None
        if self.state is None:
            self.quantity_field.focused = False
            for button in self.buttons:
                button.enabled = False
            return
        quantity = self.recruit_quantity()
        self.quantity_minus.enabled = quantity > self.quantity_rules.min
        self.quantity_plus.enabled = quantity < self.quantity_rules.max
        for key in self._unit_keys:
            self.recruit_buttons[key].enabled = (
                self.state.recruit_block_reason(key, quantity) == ""
            )
            self.disband_buttons[key].enabled = (
                self.state.army.get(key, 0) > 0
            )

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

    # --------------------------------------------------------------- действия

    def _recruit(self, key: str) -> None:
        if self.state is None:
            return
        ok, message = self.state.recruit(key, self.recruit_quantity())
        self.notify(message, error=not ok)
        self._sync_controls()

    def _disband(self, key: str) -> None:
        if self.state is None:
            return
        ok, message = self.state.disband(key)
        self.notify(message, error=not ok)
        self._sync_controls()

    def handle_event(self, event: pygame.event.Event) -> None:
        if (
            event.type == pygame.KEYDOWN
            and self.quantity_field.focused
            and self.quantity_field.handle_key(event)
        ):
            return
        if event.type == pygame.MOUSEWHEEL:
            if self.left_rect.collidepoint(pygame.mouse.get_pos()):
                self.scroll = max(
                    0,
                    min(
                        self._max_scroll(),
                        self.scroll - int(event.y) * 72,
                    ),
                )
                self._layout_rows()
            return
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if self.quantity_field.contains(event.pos):
                self.quantity_field.focused = True
                return
            if self.quantity_field.focused:
                self._blur_quantity_field()
            if self.handle_buttons(event, self._quantity_buttons()):
                return
            if not self.rows_viewport.collidepoint(event.pos):
                return
            if self.handle_buttons(event, self._visible_buttons()):
                return

    def on_enter(self) -> None:
        self.quantity_field.set_text("")
        self.quantity_field.focused = False
        self._sync_controls()

    def on_new_game(self) -> None:
        self.scroll = 0
        self.quantity_field.set_text("")
        self.quantity_field.focused = False
        self._layout_rows()
        self._sync_controls()
        self.notice = ""

    def update(self, dt: float) -> None:
        self.scroll = max(0, min(self._max_scroll(), self.scroll))
        self._layout_rows()
        self._sync_controls()

    # -------------------------------------------------------------- отрисовка

    def _draw_rows(self, surface: pygame.Surface) -> None:
        ui.draw_panel(surface, self.left_rect, C.PANEL, C.BORDER, radius=10)
        ui.SectionTitle.draw(
            surface,
            self.app.fonts,
            (self.left_rect.left + 16, self.left_rect.top + 14),
            rules.ARMY_SCREEN.units_title,
            self.left_rect.width - 32,
            icon=rules.ARMY_SCREEN.units_icon,
        )
        if self._max_scroll() > 0:
            ui.draw_text(
                surface,
                rules.ARMY_SCREEN.scroll_hint,
                self.app.fonts.get(10),
                C.TEXT_FAINT,
                (self.left_rect.right - 16, self.left_rect.top + 18),
                anchor="topright",
            )
        self._draw_quantity_bar(surface)
        if self.state is None:
            return
        quantity = self.recruit_quantity()
        old_clip = surface.get_clip()
        surface.set_clip(self.rows_viewport)
        for key in self._visible_keys():
            unit = UNITS[key]
            row = self.row_rects[key]
            pygame.draw.rect(surface, C.PANEL_ALT, row, border_radius=8)
            pygame.draw.rect(surface, C.BORDER, row, width=1, border_radius=8)

            icon = pygame.Rect(row.left + 12, row.top + 16, 58, 58)
            plaque_drawn = assets.draw_gui(surface, "wood_plaque", icon) is not None
            if not plaque_drawn:
                ui.draw_panel(surface, icon, C.PANEL_ALT, C.BORDER, radius=8)
            icon_drawn = False
            new_icon = assets.unit_icon(key, unit.icon)
            if new_icon:
                icon_drawn = (
                    assets.draw_icon(
                        surface,
                        new_icon,
                        icon.inflate(-22, -22),
                        color=(242, 214, 150),
                    )
                    is not None
                )
            if not icon_drawn:
                unit_sprite = UNIT_FALLBACK_SPRITES.get(key)
                if plaque_drawn and unit_sprite:
                    icon_drawn = (
                        assets.draw_gui(surface, unit_sprite, icon.inflate(-6, -6))
                        is not None
                    )
            if not icon_drawn:
                ui.draw_placeholder(
                    surface, self.app.fonts, icon, unit.short, C.TEXT_DIM, 22
                )
            ui.draw_text(
                surface,
                unit.name,
                self.app.fonts.get(18, bold=True),
                C.TEXT,
                (row.left + 84, row.top + 8),
            )
            ui.draw_fitted_text(
                surface,
                unit.description,
                self.app.fonts,
                C.TEXT_DIM,
                self._description_rect(row),
                preferred_size=11,
                min_size=8,
                line_gap=1,
            )
            reason = self._recruit_reason(key)
            affordable = reason == ""
            ui.draw_fitted_text(
                surface,
                self._cost_text(key, quantity),
                self.app.fonts,
                C.MANPOWER if affordable else C.TEXT_FAINT,
                self._cost_rect(row),
                preferred_size=11,
                min_size=8,
                line_gap=1,
            )
            if reason:
                reason_font, reason_line = ui.fit_text_line(
                    reason,
                    self.app.fonts,
                    self._reason_rect(row).width,
                    preferred_size=10,
                    min_size=8,
                )
                ui.draw_text(
                    surface,
                    reason_line,
                    reason_font,
                    C.DANGER,
                    (self._reason_rect(row).left, self._reason_rect(row).centery),
                    anchor="midleft",
                )

            count = self.state.army.get(key, 0)
            ui.draw_text(
                surface,
                f"× {count}",
                self.app.fonts.get(21, bold=True),
                C.GOLD if count else C.TEXT_FAINT,
                (row.right - 16, row.top + 12),
                anchor="topright",
            )

        for button in self._visible_buttons():
            button.draw(surface, self.app.fonts)
        surface.set_clip(old_clip)

        self._draw_summary(surface)
        if not self._draw_camp(surface, self.camp_rect):
            ui.draw_placeholder(
                surface,
                self.app.fonts,
                self.camp_rect,
                rules.ARMY_SCREEN.camp_title,
                C.TEXT_FAINT,
                16,
            )

    def _draw_quantity_bar(self, surface: pygame.Surface) -> None:
        """Рисует строку выбора количества найма и подсказку масштаба."""

        bar = self.quantity_rect
        ui.draw_panel(surface, bar, C.PANEL_ALT, C.BORDER, radius=8)
        label_w = max(20, self.quantity_minus.rect.left - bar.left - 18)
        label_font, label = ui.fit_text_line(
            self.quantity_rules.label,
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
        hint_rect = pygame.Rect(
            self.quantity_plus.rect.right + 12,
            bar.top,
            max(0, bar.right - 10 - self.quantity_plus.rect.right - 12),
            bar.height,
        )
        if hint_rect.width < 20:
            return
        hint = render(
            self.quantity_rules.scale_hint_format,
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

    def _camp_layout(
        self, strip: pygame.Rect
    ) -> tuple[list[tuple[str, pygame.Rect]], int]:
        """Раскладывает значки боевых единиц в лагере и считает не поместившиеся.

        В лагере показываются только реально нанятые боевые единицы (по убыванию
        численности). Если их много, кружки уменьшаются до 20 px, а
        оставшиеся единицы сворачиваются в счётчик ``+N`` в последнем кружке.
        """

        if self.state is None or strip.width <= 0:
            return [], 0
        field_units = [
            key for key in self._unit_keys if self.state.army.get(key, 0) > 0
        ]
        if not field_units:
            return [], 0
        field_units.sort(
            key=lambda key: (
                -self.state.army.get(key, 0),
                self._unit_keys.index(key),
            )
        )
        count = len(field_units)
        icon_size = 36
        gap = 10
        while icon_size > 20:
            required = count * icon_size + (count - 1) * gap
            if required <= strip.width:
                break
            icon_size -= 2
            gap = max(4, min(10, icon_size // 3))
        gap = max(4, min(10, icon_size // 3))
        capacity = max(1, (strip.width + gap) // (icon_size + gap))
        overflow = 0
        shown = field_units
        if count > capacity:
            overflow = count - max(1, capacity - 1)
            shown = field_units[: max(1, capacity - 1)]
        total = len(shown) * icon_size + max(0, len(shown) - 1) * gap
        start = strip.centerx - total // 2
        y = strip.top + (strip.height - icon_size) // 2
        placed = [
            (
                key,
                pygame.Rect(
                    start + index * (icon_size + gap), y, icon_size, icon_size
                ),
            )
            for index, key in enumerate(shown)
        ]
        return placed, overflow

    def _draw_camp(self, surface: pygame.Surface, camp: pygame.Rect) -> bool:
        """Панно полевого лагеря на пергаменте; ``False``, если ассета нет."""

        if camp.width < 120 or camp.height < 60:
            return False
        card = assets.draw_card(
            surface, assets.PARCHMENT_MAP, camp, radius=8,
            border=C.BORDER, border_width=1,
        )
        if not card:
            return False
        side_w = min(170, max(80, camp.width // 4))
        camp_left = pygame.Rect(
            camp.left + 12, camp.top + 6, side_w, camp.height - 12
        )
        camp_right = pygame.Rect(
            camp.right - side_w - 12, camp.top + 6, side_w, camp.height - 12
        )
        for sprite_name, box in (("mountain_range", camp_left), ("pines", camp_right)):
            if assets.draw_tile(surface, sprite_name, box) is None:
                ui.draw_placeholder(
                    surface,
                    self.app.fonts,
                    box,
                    ui.sprite_label(sprite_name),
                    (96, 66, 38),
                    11,
                )

        strip = pygame.Rect(
            camp_left.right + 6,
            camp.top + 6,
            max(0, camp_right.left - camp_left.right - 12),
            38,
        )
        placed, overflow = self._camp_layout(strip)
        icon_size = placed[0][1].width if placed else 0
        for index, (key, box) in enumerate(placed):
            radius = max(1, box.width // 2)
            pygame.draw.circle(surface, (238, 218, 186), box.center, radius)
            pygame.draw.circle(surface, (146, 110, 64), box.center, radius, 1)
            if overflow and index == len(placed) - 1:
                continue
            icon_name = assets.unit_icon(key, UNITS[key].icon)
            drawn = False
            if icon_name:
                drawn = (
                    assets.draw_icon(
                        surface,
                        icon_name,
                        box.inflate(-icon_size // 3, -icon_size // 3),
                        color=(86, 58, 34),
                    )
                    is not None
                )
            if not drawn:
                fallback = UNIT_FALLBACK_SPRITES.get(key, icon_name)
                if fallback and assets.draw_gui(surface, fallback, box.inflate(-4, -4)) is not None:
                    drawn = True
            if not drawn:
                ui.draw_placeholder(
                    surface,
                    self.app.fonts,
                    box.inflate(-4, -4),
                    ui.sprite_label(icon_name or key),
                    (96, 66, 38),
                    8,
                )
        if overflow and placed:
            badge = placed[-1][1]
            ui.draw_text(
                surface,
                f"+{overflow}",
                self.app.fonts.get(max(8, icon_size // 3), bold=True),
                (86, 58, 34),
                badge.center,
                anchor="center",
            )

        houses_box = pygame.Rect(camp.centerx - 75, camp.top + 52, 150, 42)
        if assets.draw_tile(surface, "houses", houses_box) is None:
            ui.draw_placeholder(
                surface, self.app.fonts, houses_box,
                ui.sprite_label("houses"), (96, 66, 38), 10,
            )

        font = self.app.fonts.get(12, bold=True)
        rendered = font.render(
            rules.ARMY_SCREEN.camp_title, True, (246, 228, 190)
        )
        label_rect = rendered.get_rect(midbottom=(camp.centerx, camp.bottom - 11))
        plate = label_rect.inflate(20, 8)
        pygame.draw.rect(surface, (54, 37, 24), plate, border_radius=7)
        pygame.draw.rect(surface, C.GOLD_DARK, plate, width=1, border_radius=7)
        surface.blit(rendered, label_rect)
        return True

    def _draw_summary(self, surface: pygame.Surface) -> None:
        summary = self.summary_rect
        ui.draw_panel(surface, summary, C.PANEL, C.BORDER, radius=10)
        power = self.state.army_power()
        ministry_bonus = round(self.state.ministry_army_bonus() * 100)
        screen = rules.ARMY_SCREEN
        power_text = (
            render(screen.summary_power_format, power=power, bonus=ministry_bonus)
            if ministry_bonus
            else str(power)
        )
        values = [
            (screen.summary_power, power_text, C.TEXT),
            (
                screen.summary_upkeep,
                render(
                    screen.summary_upkeep_format,
                    upkeep=self.state.army_upkeep(),
                ),
                C.DANGER,
            ),
            (
                screen.summary_regiments,
                f"{sum(self.state.army.values())}",
                C.GOLD,
            ),
        ]
        cell_w = summary.width // 3
        for index, (label, value, color) in enumerate(values):
            cx = summary.left + index * cell_w + cell_w // 2
            ui.draw_text(
                surface,
                label,
                self.app.fonts.get(10, bold=True),
                C.TEXT_FAINT,
                (cx, summary.top + 22),
                anchor="center",
            )
            ui.draw_text(
                surface,
                value,
                self.app.fonts.get(20, bold=True),
                color,
                (cx, summary.top + 48),
                anchor="center",
            )

    def _draw_manpower(self, surface: pygame.Surface) -> None:
        panel = self.right_rect
        ui.draw_panel(surface, panel, C.PANEL, C.BORDER, radius=10)
        x = panel.left + 16
        width = panel.width - 32
        y = panel.top + 14
        ui.SectionTitle.draw(
            surface,
            self.app.fonts,
            (x, y),
            rules.ARMY_SCREEN.manpower_title,
            width,
            icon=rules.ARMY_SCREEN.manpower_icon,
        )
        if self.state is None:
            return
        y += 32
        ui.draw_text(
            surface,
            ui.format_number(self.state.metrics.total_manpower),
            self.app.fonts.get(30, bold=True),
            C.MANPOWER,
            (x, y),
        )
        ui.draw_text(
            surface,
            rules.ARMY_SCREEN.manpower_unit,
            self.app.fonts.get(13),
            C.TEXT_DIM,
            (x + self.app.fonts.get(30, bold=True).size(
                ui.format_number(self.state.metrics.total_manpower)
            )[0] + 8, y + 14),
        )
        y += 46

        values = self.state.metrics.manpower
        largest = max(1, max(values.values())) if values else 1
        for kind in MANPOWER_ORDER:
            value = values.get(kind, 0)
            label = MANPOWER_LABELS[kind]
            ui.draw_text(
                surface,
                label,
                self.app.fonts.get(14),
                C.TEXT,
                (x, y),
            )
            ui.draw_text(
                surface,
                ui.format_number(value),
                self.app.fonts.get(14, bold=True),
                MANPOWER_COLORS[kind],
                (panel.right - 16, y),
                anchor="topright",
            )
            bar = pygame.Rect(x, y + 24, width, 8)
            ui.draw_bar(surface, bar, value / largest, MANPOWER_COLORS[kind])
            y += 46

        y += 4
        pygame.draw.line(surface, C.BORDER, (x, y), (panel.right - 16, y))
        y += 14
        poster = pygame.Rect(x, y, width, 130)
        poster_drawn = assets.draw_card(
            surface,
            assets.PAPER_BACKGROUND,
            poster,
            radius=8,
            tint=(240, 224, 196),
            border=(146, 110, 64),
            border_width=1,
        )
        if not poster_drawn:
            ui.draw_placeholder(
                surface,
                self.app.fonts,
                poster,
                rules.ARMY_SCREEN.poster_title,
                C.TEXT_DIM,
                16,
            )
        else:
            shield_box = pygame.Rect(poster.left + 14, poster.top + 14, 66, 70)
            player = NATIONS.get("player")
            poster_drawn = (
                assets.draw_coat(
                    surface,
                    "player",
                    shield_box.inflate(-4, -10),
                    radius=4,
                    border=(86, 58, 34),
                    filename=player.coat if player is not None else "",
                )
                is not None
            )
            if not poster_drawn:
                poster_emblem = assets.draw_icon(
                    surface,
                    assets.nation_icon(
                        "player", player.icon if player is not None else ""
                    ),
                    shield_box.inflate(-8, -8),
                    color=(86, 58, 34),
                )
                poster_drawn = poster_emblem is not None
            if not poster_drawn:
                sprite_name = assets.nation_sprite(
                    "player", player.sprite if player is not None else ""
                ) or "shield_player"
                if assets.draw_gui(surface, sprite_name, shield_box) is None:
                    ui.draw_placeholder(
                        surface,
                        self.app.fonts,
                        shield_box,
                        rules.ARMY_SCREEN.poster_emblem_fallback,
                        (86, 58, 34),
                        11,
                    )
            ui.draw_text(
                surface,
                rules.ARMY_SCREEN.poster_title,
                self.app.fonts.get(16, bold=True),
                (72, 46, 26),
                (poster.left + 92, poster.top + 18),
            )
            ui.draw_text(
                surface,
                rules.ARMY_SCREEN.poster_line_1,
                self.app.fonts.get(12),
                (100, 72, 44),
                (poster.left + 92, poster.top + 46),
            )
            ui.draw_text(
                surface,
                rules.ARMY_SCREEN.poster_line_2,
                self.app.fonts.get(12),
                (100, 72, 44),
                (poster.left + 92, poster.top + 64),
            )
            houses_box = pygame.Rect(
                poster.right - 126, poster.bottom - 42, 112, 30
            )
            if assets.draw_tile(surface, "houses", houses_box) is None:
                ui.draw_placeholder(
                    surface,
                    self.app.fonts,
                    houses_box,
                    ui.sprite_label("houses"),
                    (86, 58, 34),
                    9,
                )
        y = poster.bottom + 16
        ui.draw_wrapped(
            surface,
            rules.ARMY_SCREEN.manpower_note,
            self.app.fonts.get(12),
            C.TEXT_FAINT,
            pygame.Rect(x, y, width, 62),
            line_gap=3,
        )

        notice = self.current_notice()
        if notice:
            text, color = notice
            ui.draw_wrapped(
                surface,
                text,
                self.app.fonts.get(12),
                color,
                pygame.Rect(x, panel.top + 514, width, 42),
                line_gap=2,
            )

    def draw(self, surface: pygame.Surface) -> None:
        self._draw_rows(surface)
        self._draw_manpower(surface)
