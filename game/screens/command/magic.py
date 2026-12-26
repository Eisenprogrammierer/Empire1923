"""Экран магии: пул маны, цель, активные чары и карточки заклинаний."""

from __future__ import annotations

import pygame

import game.config as C
from game.campaign.spells import (
    SPELL_CATEGORIES,
    SPELL_CATEGORY_ORDER,
    SPELL_TEXTS,
    SPELLS,
    active_spell_status,
    category_icon,
    category_label,
    set_spell_target,
    spell_meta_text,
    spell_target_label,
    spells_by_category,
)
from game.core.content import render
from game.presentation import assets, ui
from game.screens.core.base import Screen
from game.world.nations import FOREIGN_NATION_KEYS, NATIONS, nation_name

MANA_VISUAL_CAP = 200
CARD_HEIGHT = 168
ITEM_GAP = 10
CATEGORY_HEADER_H = 58
ACTIVE_LIMIT = 6


class MagicScreen(Screen):
    """Мана, выбор цели, активные чары и заклинания по категориям."""

    title = "Магия"

    def __init__(self, app) -> None:
        super().__init__(app)
        content = self.content_rect()
        left_w = 380
        self.left_rect = pygame.Rect(content.x, content.y, left_w, content.height)
        self.right_rect = pygame.Rect(
            self.left_rect.right + C.PANEL_GAP,
            content.y,
            content.width - left_w - C.PANEL_GAP,
            content.height,
        )
        self.cards_viewport = pygame.Rect(
            self.right_rect.left + 16,
            self.right_rect.top + 48,
            self.right_rect.width - 32,
            max(0, self.right_rect.height - 94),
        )
        self._items: list[tuple[str, str, int, int]] = self._build_items()
        self._spell_keys = [
            key for kind, key, _y, _height in self._items if kind == "spell"
        ]
        self.card_rects: dict[str, pygame.Rect] = {}
        self.category_rects: dict[str, pygame.Rect] = {}
        self.buttons: list[ui.Button] = []
        self.cast_buttons: dict[str, ui.Button] = {}
        self.target_rects: dict[str, pygame.Rect] = self._target_rects()
        self.scroll = 0
        for key in self._spell_keys:
            card = pygame.Rect(0, 0, self.right_rect.width - 32, CARD_HEIGHT)
            self.card_rects[key] = card
            button = ui.Button(
                (card.right - 146, card.bottom - 48, 130, 32),
                "Применить",
                lambda spell=key: self._cast(spell),
                accent=True,
                font_size=14,
            )
            self.cast_buttons[key] = button
            self.buttons.append(button)
        self._layout_cards()

    # ------------------------------------------------------------- разметка

    def _build_items(self) -> list[tuple[str, str, int, int]]:
        """Последовательность заголовков категорий и карточек заклинаний."""

        items: list[tuple[str, str, int, int]] = []
        y = 0
        for category in SPELL_CATEGORY_ORDER:
            keys = [spell.key for spell in spells_by_category(category)]
            if not keys:
                continue
            items.append(("category", category, y, CATEGORY_HEADER_H))
            y += CATEGORY_HEADER_H + ITEM_GAP
            for key in keys:
                items.append(("spell", key, y, CARD_HEIGHT))
                y += CARD_HEIGHT + ITEM_GAP
        return items

    def _target_rects(self) -> dict[str, pygame.Rect]:
        """Строки выбора державы-цели на левой панели."""

        x = self.left_rect.left + 16
        width = self.left_rect.width - 32
        top = self.left_rect.top + 238
        return {
            key: pygame.Rect(x, top + index * 26, width, 24)
            for index, key in enumerate(FOREIGN_NATION_KEYS)
        }

    def _card_rect_at(self, y: int, height: int) -> pygame.Rect:
        """Прямоугольник элемента списка с учётом прокрутки."""

        return pygame.Rect(
            self.cards_viewport.left,
            self.cards_viewport.top + y - int(self.scroll),
            self.cards_viewport.width,
            height,
        )

    def _content_height(self) -> int:
        if not self._items:
            return 0
        _kind, _key, y, height = self._items[-1]
        return y + height

    def _max_scroll(self) -> int:
        return max(0, self._content_height() - self.cards_viewport.height)

    def _layout_cards(self) -> None:
        """Пересчитывает позиции карточек, заголовков и кнопок."""

        for kind, key, y, height in self._items:
            rect = self._card_rect_at(y, height)
            if kind == "spell":
                self.card_rects[key] = rect
                self.cast_buttons[key].rect.topleft = (
                    rect.right - 146,
                    rect.bottom - 48,
                )
            else:
                self.category_rects[key] = rect

    def _visible_keys(self) -> list[str]:
        return [
            key
            for key in self._spell_keys
            if self.card_rects[key].colliderect(self.cards_viewport)
        ]

    def _visible_buttons(self) -> list[ui.Button]:
        return [self.cast_buttons[key] for key in self._visible_keys()]

    # --------------------------------------------------------------- действия

    def _cast(self, key: str) -> None:
        if self.state is None:
            return
        ok, message = self.state.cast_spell(key)
        self.notify(message, error=not ok)

    def _select_target(self, key: str) -> None:
        if self.state is None:
            return
        ok, message = set_spell_target(self.state, key)
        self.notify(message, error=not ok)

    def handle_event(self, event: pygame.event.Event) -> None:
        if event.type == pygame.MOUSEWHEEL:
            if self.right_rect.collidepoint(pygame.mouse.get_pos()):
                self.scroll = max(
                    0,
                    min(
                        self._max_scroll(),
                        self.scroll - int(event.y) * 96,
                    ),
                )
                self._layout_cards()
            return
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            for key, rect in self.target_rects.items():
                if rect.collidepoint(event.pos):
                    self._select_target(key)
                    return
            if not self.cards_viewport.collidepoint(event.pos):
                return
            self.handle_buttons(event, self._visible_buttons())

    def on_enter(self) -> None:
        self.scroll = max(0, min(self._max_scroll(), self.scroll))
        self._layout_cards()

    def on_new_game(self) -> None:
        self.scroll = 0
        self._layout_cards()
        self.notice = ""

    def update(self, dt: float) -> None:
        self.scroll = max(0, min(self._max_scroll(), self.scroll))
        self._layout_cards()
        if self.state is None:
            for button in self.buttons:
                button.enabled = False
            return
        for key, button in self.cast_buttons.items():
            active = self.state.effect_active(key)
            used = key in self.state.used_spells
            if active:
                button.label = "Действует"
                button.enabled = False
            elif used:
                button.label = "Применено"
                button.enabled = False
            else:
                button.label = "Применить"
                button.enabled = True

    # -------------------------------------------------------------- отрисовка

    def _draw_left(self, surface: pygame.Surface) -> None:
        panel = self.left_rect
        ui.draw_panel(surface, panel, C.PANEL, C.BORDER, radius=10)
        x = panel.left + 16
        width = panel.width - 32
        y = panel.top + 14
        ui.SectionTitle.draw(
            surface, self.app.fonts, (x, y), "Мана", width, icon="sbed/tesla"
        )
        if self.state is None:
            return
        y += 34
        mana_icon = assets.draw_icon(
            surface,
            "sbed/tesla",
            pygame.Rect(x, y - 2, 44, 44),
            color=C.MANA,
        )
        mana_x = x + 54 if mana_icon is not None else x
        ui.draw_text(
            surface,
            ui.format_number(self.state.metrics.mana),
            self.app.fonts.get(42, bold=True),
            C.MANA,
            (mana_x, y),
        )
        ui.draw_text(
            surface,
            "единиц маны",
            self.app.fonts.get(12),
            C.TEXT_DIM,
            (x, y + 48),
        )
        regen = self.state.mana_regen()
        ministry_mana = self.state.ministry_mana_bonus()
        regen_text = f"+{regen} в начале каждого хода"
        if ministry_mana:
            regen_text += f" · ведомства +{ministry_mana}"
        regen_font, regen_text = ui.fit_text_line(
            regen_text,
            self.app.fonts,
            width,
            preferred_size=12,
            min_size=9,
        )
        ui.draw_text(
            surface,
            regen_text,
            regen_font,
            C.OK,
            (x, y + 68),
        )
        bar = pygame.Rect(x, y + 92, width, 12)
        ui.draw_bar(
            surface,
            bar,
            self.state.metrics.mana / MANA_VISUAL_CAP,
            C.MANA,
        )
        ui.draw_text(
            surface,
            "0",
            self.app.fonts.get(9),
            C.TEXT_FAINT,
            (bar.left, bar.bottom + 2),
        )
        ui.draw_text(
            surface,
            f"{MANA_VISUAL_CAP} (шкала)",
            self.app.fonts.get(9),
            C.TEXT_FAINT,
            (bar.right, bar.bottom + 2),
            anchor="topright",
        )

        # Цель проклятий и ворожбы.
        targets_title_y = panel.top + 190
        ui.SectionTitle.draw(
            surface,
            self.app.fonts,
            (x, targets_title_y),
            "Цель заклятий",
            width,
            font_size=13,
            icon="delapouite/tower-flag",
        )
        ui.draw_text(
            surface,
            f"Выбрано: {spell_target_label(self.state)}",
            self.app.fonts.get(10),
            C.TEXT_DIM,
            (x, targets_title_y + 23),
        )
        for key, rect in self.target_rects.items():
            nation = NATIONS[key]
            selected = key == self.state.spell_target
            hovered = rect.collidepoint(pygame.mouse.get_pos())
            fill = C.PANEL_ALT if selected or hovered else (23, 27, 36)
            ui.draw_panel(
                surface,
                rect,
                fill,
                C.GOLD if selected else C.BORDER,
                radius=6,
                width=2 if selected else 1,
            )
            icon_box = pygame.Rect(rect.left + 5, rect.centery - 8, 16, 16)
            icon_rect = assets.draw_coat(
                surface, key, icon_box, radius=2, filename=nation.coat
            )
            text_x = rect.left + 10
            if icon_rect is not None:
                text_x = icon_rect.right + 6
            else:
                nation_icon = assets.nation_icon(key, nation.icon)
                if nation_icon:
                    drawn = assets.draw_icon(
                        surface, nation_icon, icon_box, color=nation.color
                    )
                    if drawn is not None:
                        text_x = drawn.right + 6
            ui.draw_text(
                surface,
                ui.ellipsize(
                    nation.name,
                    self.app.fonts.get(10, bold=selected),
                    rect.width - (text_x - rect.left) - 42,
                ),
                self.app.fonts.get(10, bold=selected),
                C.TEXT if selected else C.TEXT_DIM,
                (text_x, rect.centery),
                anchor="midleft",
            )
            if selected:
                ui.draw_text(
                    surface,
                    "цель",
                    self.app.fonts.get(9, bold=True),
                    C.GOLD,
                    (rect.right - 8, rect.centery),
                    anchor="midright",
                )

        # Активные чары.
        active_top = panel.top + 448
        ui.SectionTitle.draw(
            surface,
            self.app.fonts,
            (x, active_top - 24),
            "Активные чары",
            width,
            font_size=13,
            icon="caro-asercion/orrery",
        )
        effects = self.state.active_effects
        if not effects:
            ui.draw_text(
                surface,
                SPELL_TEXTS["active_empty"],
                self.app.fonts.get(10),
                C.TEXT_FAINT,
                (x, active_top + 2),
            )
            return
        limit = ACTIVE_LIMIT if len(effects) <= ACTIVE_LIMIT else ACTIVE_LIMIT - 1
        for index, effect in enumerate(effects[:limit]):
            spell = SPELLS.get(effect.spell)
            name = spell.name if spell is not None else effect.spell
            if effect.target:
                name = f"{name} → {nation_name(effect.target)}"
            row_y = active_top + index * 38
            ui.draw_text(
                surface,
                ui.ellipsize(name, self.app.fonts.get(11, bold=True), width),
                self.app.fonts.get(11, bold=True),
                C.MANA if not effect.target else C.DANGER,
                (x, row_y),
            )
            status = active_spell_status(effect)
            ui.draw_text(
                surface,
                ui.ellipsize(status, self.app.fonts.get(10), width),
                self.app.fonts.get(10),
                C.TEXT_DIM,
                (x, row_y + 16),
            )
        if len(effects) > ACTIVE_LIMIT:
            more = render(
                SPELL_TEXTS["active_more"],
                count=len(effects) - limit,
            )
            ui.draw_text(
                surface,
                more,
                self.app.fonts.get(10),
                C.TEXT_FAINT,
                (x, active_top + limit * 38 + 2),
            )

    def _draw_category_header(
        self, surface: pygame.Surface, category: str, rect: pygame.Rect
    ) -> None:
        icon = assets.spell_icon(category, category_icon(category))
        text_x = rect.left + 2
        if icon:
            icon_rect = assets.draw_icon(
                surface,
                icon,
                pygame.Rect(rect.left, rect.top + 8, 26, 26),
                color=C.GOLD,
            )
            if icon_rect is not None:
                text_x = icon_rect.right + 8
        ui.draw_text(
            surface,
            category_label(category),
            self.app.fonts.get(15, bold=True),
            C.GOLD,
            (text_x, rect.top + 4),
        )
        description = SPELL_CATEGORIES.get(category, {}).get("description", "")
        if description:
            ui.draw_fitted_text(
                surface,
                description,
                self.app.fonts,
                C.TEXT_DIM,
                pygame.Rect(
                    text_x,
                    rect.top + 26,
                    rect.right - text_x - 4,
                    rect.height - 28,
                ),
                preferred_size=10,
                min_size=8,
                line_gap=1,
            )

    def _draw_card(
        self, surface: pygame.Surface, key: str, card: pygame.Rect
    ) -> None:
        if self.state is None:
            return
        spell = SPELLS[key]
        active = self.state.effect_active(key)
        used = key in self.state.used_spells
        target = self.state.nations.get(self.state.spell_target)
        target_name = target.name if target is not None else ""
        affordable = self.state.metrics.mana >= spell.cost
        reason = self.state.spell_block_reason(key)
        draw_card = pygame.Rect(card.left, card.top, card.width, card.height)

        fill = (30, 34, 46)
        if active:
            fill = (28, 32, 50)
        elif used:
            fill = (26, 29, 37)
        if active:
            border = C.MANA
        elif affordable and not used:
            border = C.GOLD_DARK
        else:
            border = C.BORDER
        ui.draw_panel(surface, draw_card, fill, border, radius=9)

        rune = pygame.Rect(card.left + 14, card.top + 16, 58, 58)
        rune_border = C.MANA if active else (
            C.GOLD_DARK if affordable and not used else (112, 88, 62)
        )
        rune_drawn = assets.draw_card(
            surface,
            assets.PAPER_BACKGROUND,
            rune,
            radius=8,
            tint=(232, 216, 190) if not used else (200, 190, 176),
            border=rune_border,
            border_width=1,
        )
        rune_icon = "rune_a"
        if not rune_drawn:
            ui.draw_placeholder(
                surface,
                self.app.fonts,
                rune,
                spell.name[0],
                C.MANA if not used else C.TEXT_FAINT,
                22,
            )
        else:
            glow = pygame.Surface(rune.size, pygame.SRCALPHA)
            glow_color = C.MANA if not used else C.TEXT_FAINT
            pygame.draw.circle(
                glow,
                (*glow_color, 56),
                (rune.width // 2, rune.height // 2),
                22,
            )
            surface.blit(glow, rune.topleft)
            rune_box = rune.inflate(-10, -10)
            spell_icon = assets.spell_icon(key, spell.icon) or rune_icon
            rune_color = (52, 54, 104) if not used else (120, 114, 108)
            drawn = assets.draw_icon(
                surface,
                spell_icon,
                rune_box,
                color=rune_color if not active else C.MANA,
            )
            if drawn is None and assets.draw_gui(
                surface, rune_icon, rune_box
            ) is None:
                ui.draw_placeholder(
                    surface,
                    self.app.fonts,
                    rune_box,
                    spell.name[0],
                    glow_color,
                    20,
                )

        text_x = rune.right + 16
        title_width = card.right - 112 - text_x
        title_font, title_text = ui.fit_text_line(
            spell.name,
            self.app.fonts,
            max(40, title_width),
            preferred_size=19,
            min_size=11,
            bold=True,
        )
        ui.draw_text(
            surface,
            title_text,
            title_font,
            C.TEXT if not used else C.TEXT_DIM,
            (text_x, card.top + 12),
        )
        cost_color = C.MANA if affordable and not used else C.DANGER
        if used or active:
            cost_color = C.TEXT_DIM
        ui.draw_text(
            surface,
            f"{spell.cost} маны",
            self.app.fonts.get(13, bold=True),
            cost_color,
            (card.right - 16, card.top + 14),
            anchor="topright",
        )
        ui.draw_fitted_text(
            surface,
            spell.description,
            self.app.fonts,
            C.TEXT_DIM,
            pygame.Rect(text_x, card.top + 40, card.right - 16 - text_x, 52),
            preferred_size=12,
            min_size=8,
            line_gap=2,
        )
        meta = spell_meta_text(
            spell,
            target_name if spell.hits_enemy else "",
        )
        ui.draw_text(
            surface,
            ui.ellipsize(meta, self.app.fonts.get(10), card.right - 32),
            self.app.fonts.get(10),
            C.MANA if active else C.TEXT_FAINT,
            (card.left + 16, card.top + 98),
        )

        status = ""
        status_color = C.TEXT_FAINT
        if active:
            effect = next(
                (
                    item
                    for item in self.state.active_effects
                    if item.spell == key
                ),
                None,
            )
            if effect is not None:
                status = active_spell_status(effect)
            status_color = C.MANA
        elif used:
            status = "уже применено в этом ходу"
        elif reason and not affordable:
            status = "не хватает маны"
            status_color = C.DANGER
        elif reason:
            status = reason
            status_color = C.DANGER
        if status:
            status_width = max(80, card.right - 160 - text_x)
            ui.draw_text(
                surface,
                ui.ellipsize(status, self.app.fonts.get(10), status_width),
                self.app.fonts.get(10),
                status_color,
                (text_x, card.bottom - 32),
            )

    def _draw_right(self, surface: pygame.Surface) -> None:
        panel = self.right_rect
        ui.draw_panel(surface, panel, C.PANEL, C.BORDER, radius=10)
        ui.SectionTitle.draw(
            surface,
            self.app.fonts,
            (panel.left + 16, panel.top + 14),
            "Заклинания",
            panel.width - 32,
            icon="caro-asercion/orrery",
        )
        if self.state is None:
            return
        if self._max_scroll() > 0:
            ui.draw_text(
                surface,
                "колесо мыши — прокрутка",
                self.app.fonts.get(10),
                C.TEXT_FAINT,
                (panel.right - 16, panel.top + 18),
                anchor="topright",
            )

        old_clip = surface.get_clip()
        surface.set_clip(self.cards_viewport)
        for kind, key, y, height in self._items:
            rect = self._card_rect_at(y, height)
            if not rect.colliderect(self.cards_viewport):
                continue
            if kind == "category":
                self._draw_category_header(surface, key, rect)
            else:
                self._draw_card(surface, key, rect)
        for key in self._visible_keys():
            self.cast_buttons[key].draw(surface, self.app.fonts)
        surface.set_clip(old_clip)

        notice = self.current_notice()
        if notice:
            text, color = notice
            ui.draw_wrapped(
                surface,
                text,
                self.app.fonts.get(12),
                color,
                pygame.Rect(panel.left + 16, panel.bottom - 40, panel.width - 32, 26),
                line_gap=2,
            )

    def draw(self, surface: pygame.Surface) -> None:
        self._draw_left(surface)
        self._draw_right(surface)
