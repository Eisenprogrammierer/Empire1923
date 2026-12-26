"""Экран совета: разговор с FSM-советником по сценариям из JSON."""

from __future__ import annotations

import pygame

import game.config as C
from game.agents.fsm import CATALOG, FiniteStateMachine, FsmTransition, build_context
from game.core.content import render
from game.presentation import assets, ui
from game.screens.core.base import Screen
from game.world.nations import NATIONS

_SCREEN = CATALOG.screen

MESSAGE_GAP = 10
LABEL_HEIGHT = 14
MESSAGE_BOTTOM_INSET = 8
SCROLL_STEP = 60


class CouncilScreen(Screen):
    """Детерминированный советник: сценарии, переходы и быстрые вопросы."""

    title = "Совет"
    captures_text = True

    def __init__(self, app) -> None:
        super().__init__(app)
        content = self.content_rect()
        right_w = 364
        self.chat_rect = pygame.Rect(
            content.x, content.y, content.width - right_w - C.PANEL_GAP, content.height
        )
        self.side_rect = pygame.Rect(
            self.chat_rect.right + C.PANEL_GAP,
            content.y,
            right_w,
            content.height,
        )
        send_w = 138
        self.input_rect = pygame.Rect(
            self.chat_rect.left + 14,
            self.chat_rect.bottom - 58,
            self.chat_rect.width - 28 - send_w - 8,
            42,
        )
        self.send_btn = ui.Button(
            (
                self.chat_rect.right - 16 - send_w,
                self.input_rect.top,
                send_w,
                42,
            ),
            _SCREEN["send_label"],
            self._send_current,
            accent=True,
            font_size=15,
        )
        self.next_btn = ui.Button(
            (self.chat_rect.right - 16 - 166, self.chat_rect.top + 10, 166, 32),
            _SCREEN["next_label"],
            lambda: self.app.go("decisions"),
            font_size=13,
            icon="delapouite/tower-flag",
        )
        self.reset_btn = ui.Button(
            (self.side_rect.left + 16, self.side_rect.top + 378, right_w - 32, 32),
            _SCREEN["reset_label"],
            self._reset,
            font_size=14,
            icon="lorc/lever",
        )
        self.quick_buttons: list[ui.Button] = []
        self.messages: list[dict[str, str]] = []
        self.input_text = ""
        self.scroll = 0.0
        self._content_height = 0.0
        self._dragging_scroll = False
        self.fsm = FiniteStateMachine()
        self._reset()

    # --------------------------------------------------------------- действия

    def _context(self) -> dict[str, str]:
        """Текущие показатели партии для шаблонов и условий FSM."""

        if self.app.state is None:
            return {}
        return build_context(self.app.state)

    def _reset(self) -> None:
        greeting = self.fsm.reset()
        self.messages = [{"role": "note", "text": greeting}]
        self.input_text = ""
        self.scroll = 0.0
        self._dragging_scroll = False
        self._refresh_options()

    def on_new_game(self) -> None:
        self._reset()

    def _refresh_options(self) -> None:
        options = self.fsm.options()
        self.quick_buttons = []
        x = self.side_rect.left + 16
        width = self.side_rect.width - 32
        for index, (label, transition) in enumerate(options[:6]):
            self.quick_buttons.append(
                ui.Button(
                    (x, self.side_rect.top + 442 + index * 38, width, 32),
                    label,
                    lambda item=transition: self._choose(item),
                    font_size=12,
                )
            )

    def _send_current(self) -> None:
        self._send()

    def _send(self, preset: str | None = None) -> None:
        if self.app.state is None:
            return
        text = (preset if preset is not None else self.input_text).strip()
        if not text:
            return
        if preset is None:
            self.input_text = ""
        self.messages.append({"role": "user", "text": text})
        reply = self.fsm.handle(text, self._context())
        self.messages.append({"role": "assistant", "text": reply})
        self._refresh_options()
        self.scroll = 0.0
        self._dragging_scroll = False

    def _choose(self, transition: FsmTransition) -> None:
        if self.app.state is None:
            return
        label = transition.label or self.fsm.catalog.state(transition.target).label
        self.messages.append({"role": "user", "text": label})
        reply = self.fsm.choose(transition, self._context())
        self.messages.append({"role": "assistant", "text": reply})
        self._refresh_options()
        self.scroll = 0.0
        self._dragging_scroll = False

    # --------------------------------------------------------------- события

    def handle_event(self, event: pygame.event.Event) -> None:
        buttons = [
            self.send_btn,
            self.next_btn,
            self.reset_btn,
            *self.quick_buttons,
        ]
        if self.handle_buttons(event, buttons):
            return

        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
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

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_RETURN:
                self._send()
            elif event.key == pygame.K_BACKSPACE:
                self.input_text = self.input_text[:-1]
            elif event.key == pygame.K_DELETE:
                self.input_text = ""
            elif (
                event.unicode
                and event.unicode.isprintable()
                and event.unicode not in "\t\r\n"
                and len(self.input_text) < 300
            ):
                self.input_text += event.unicode
        elif event.type == pygame.MOUSEWHEEL and self.chat_rect.collidepoint(
            pygame.mouse.get_pos()
        ):
            self.scroll = max(
                0.0,
                min(
                    self._max_scroll(),
                    self.scroll + event.y * SCROLL_STEP,
                ),
            )

    def update(self, dt: float) -> None:
        has_state = self.app.state is not None
        self.send_btn.label = _SCREEN["send_label"]
        self.send_btn.enabled = has_state and bool(self.input_text.strip())
        for button in self.quick_buttons:
            button.enabled = has_state
        self.reset_btn.enabled = has_state
        self.next_btn.enabled = has_state
        self.scroll = max(0.0, min(self._max_scroll(), self.scroll))

    # -------------------------------------------------------------- разметка

    def _messages_view(self) -> pygame.Rect:
        top = self.chat_rect.top + 64
        bottom = self.input_rect.top - 24
        return pygame.Rect(
            self.chat_rect.left + 12,
            top,
            self.chat_rect.width - 24,
            max(40, bottom - top),
        )

    def _layout_messages(self, view: pygame.Rect) -> list[dict[str, object]]:
        max_bubble_w = int(view.width * 0.80)
        entries: list[dict[str, object]] = []
        for message in self.messages:
            role = message["role"]
            text = message["text"]
            if role == "note":
                font = self.app.fonts.get(12)
                lines = ui.wrap_text(text, font, view.width - 42)
                line_h = font.get_linesize() + 2
                bubble_h = len(lines) * line_h + 8
                entries.append(
                    {
                        "role": role,
                        "lines": lines,
                        "font": font,
                        "bubble_w": view.width - 20,
                        "bubble_h": bubble_h,
                        "label": "",
                        "label_h": 0,
                        "height": bubble_h,
                    }
                )
                continue
            if role == "user":
                font = self.app.fonts.get(14)
                label = _SCREEN["role_user"]
            else:
                font = self.app.fonts.get(14)
                label = _SCREEN["role_assistant"]
            lines = ui.wrap_text(text, font, max_bubble_w - 22)
            text_w = max(font.size(line)[0] for line in lines)
            bubble_w = min(max_bubble_w, text_w + 22)
            line_h = font.get_linesize() + 2
            bubble_h = len(lines) * line_h + 14
            entries.append(
                {
                    "role": role,
                    "lines": lines,
                    "font": font,
                    "bubble_w": bubble_w,
                    "bubble_h": bubble_h,
                    "label": label,
                    "label_h": LABEL_HEIGHT,
                    "height": LABEL_HEIGHT + bubble_h,
                }
            )
        return entries

    @staticmethod
    def _entries_height(entries: list[dict[str, object]]) -> float:
        if not entries:
            return 0.0
        return sum(float(entry["height"]) for entry in entries) + MESSAGE_GAP * (
            len(entries) - 1
        )

    def _max_scroll(self) -> float:
        view = self._messages_view()
        total = self._entries_height(self._layout_messages(view))
        visible = max(1, view.height - MESSAGE_BOTTOM_INSET)
        return max(0.0, total - visible)

    def _positioned_messages(
        self, view: pygame.Rect
    ) -> tuple[list[dict[str, object]], float, float]:
        entries = self._layout_messages(view)
        total = self._entries_height(entries)
        visible = max(1, view.height - MESSAGE_BOTTOM_INSET)
        max_scroll = max(0.0, total - visible)
        self.scroll = max(0.0, min(self.scroll, max_scroll))
        if total <= visible:
            y = float(view.top)
        else:
            y = float(view.bottom - MESSAGE_BOTTOM_INSET) - total + self.scroll
        label_font = self.app.fonts.get(10, bold=True)
        positioned: list[dict[str, object]] = []
        for entry in entries:
            role = entry["role"]
            label = str(entry["label"])
            label_h = int(entry["label_h"])
            label_rect = None
            if label:
                width = label_font.size(label)[0]
                height = label_font.get_linesize()
                if role == "user":
                    label_rect = pygame.Rect(
                        view.right - 8 - width, int(y), width, height
                    )
                else:
                    label_rect = pygame.Rect(view.left + 8, int(y), width, height)
            bubble_top = int(y) + label_h
            bubble_w = int(entry["bubble_w"])
            bubble_h = int(entry["bubble_h"])
            if role == "user":
                bubble_x = view.right - 8 - bubble_w
            elif role == "assistant":
                bubble_x = view.left + 8
            else:
                bubble_x = view.left + 8
            bubble = pygame.Rect(bubble_x, bubble_top, bubble_w, bubble_h)
            positioned.append(
                {
                    **entry,
                    "top": y,
                    "label_rect": label_rect,
                    "bubble_rect": bubble,
                }
            )
            y = float(bubble.bottom + MESSAGE_GAP)
        return positioned, total, max_scroll

    def _scroll_track(self, view: pygame.Rect | None = None) -> pygame.Rect:
        area = view if view is not None else self._messages_view()
        return pygame.Rect(
            self.chat_rect.right - 12,
            area.top,
            4,
            area.height - MESSAGE_BOTTOM_INSET,
        )

    def _scroll_track_hit(self) -> pygame.Rect:
        return self._scroll_track().inflate(10, 0)

    def _scroll_to_pos(self, y: int) -> None:
        view = self._messages_view()
        track = self._scroll_track(view)
        max_scroll = self._max_scroll()
        if max_scroll <= 0 or track.height <= 0:
            self.scroll = 0.0
            return
        clamped = max(track.top, min(track.bottom, y))
        ratio = (track.bottom - clamped) / track.height
        self.scroll = max_scroll * ratio

    def _draw_messages(self, surface: pygame.Surface) -> None:
        view = self._messages_view()
        positioned, total, max_scroll = self._positioned_messages(view)
        self._content_height = total
        old_clip = surface.get_clip()
        surface.set_clip(view)
        try:
            for entry in positioned:
                role = entry["role"]
                font = entry["font"]
                lines = entry["lines"]
                label = str(entry["label"])
                label_rect = entry["label_rect"]
                bubble = entry["bubble_rect"]

                if label and label_rect is not None:
                    label_font = self.app.fonts.get(10, bold=True)
                    label_color = C.GOLD if role == "user" else C.MANA
                    ui.draw_text(
                        surface,
                        label,
                        label_font,
                        label_color,
                        label_rect.topleft,
                    )

                if role == "user":
                    fill, border = (45, 54, 74), C.GOLD_DARK
                    text_color = C.TEXT
                elif role == "assistant":
                    fill, border = C.PANEL_ALT, C.BORDER
                    text_color = C.TEXT
                else:  # note
                    fill, border = None, None
                    text_color = C.TEXT_FAINT

                if fill is not None:
                    ui.draw_panel(surface, bubble, fill, border, radius=8)
                    pygame.draw.rect(
                        surface,
                        C.GOLD if role == "user" else C.BORDER,
                        bubble,
                        width=1,
                        border_radius=8,
                    )
                line_y = bubble.top + (8 if fill is not None else 4)
                for line in lines:
                    ui.draw_text(
                        surface,
                        line,
                        font,
                        text_color,
                        (bubble.left + 11, line_y),
                    )
                    line_y += font.get_linesize() + 2
        finally:
            surface.set_clip(old_clip)
        self._draw_scrollbar(surface, view, total, max_scroll)

    def _draw_scrollbar(
        self,
        surface: pygame.Surface,
        view: pygame.Rect,
        total: float,
        max_scroll: float,
    ) -> None:
        if max_scroll <= 0 or total <= 0:
            return
        track = self._scroll_track(view)
        pygame.draw.rect(surface, C.BORDER, track, border_radius=2)
        visible = max(1, view.height - MESSAGE_BOTTOM_INSET)
        thumb_h = max(28, min(track.height, int(track.height * visible / total)))
        span = max(1, track.height - thumb_h)
        ratio = self.scroll / max_scroll if max_scroll > 0 else 0.0
        thumb_y = track.bottom - thumb_h - int(span * ratio)
        pygame.draw.rect(
            surface,
            C.GOLD_DARK,
            pygame.Rect(track.x, thumb_y, track.width, thumb_h),
            border_radius=2,
        )

    def _draw_chat(self, surface: pygame.Surface) -> None:
        panel = self.chat_rect
        ui.draw_panel(surface, panel, C.PANEL, C.BORDER, radius=10)
        ui.SectionTitle.draw(
            surface,
            self.app.fonts,
            (panel.left + 16, panel.top + 14),
            _SCREEN["header"],
            panel.width - 32,
            icon="delapouite/walkie-talkie",
        )
        ui.draw_text(
            surface,
            _SCREEN["subtitle"],
            self.app.fonts.get(10),
            C.MANA,
            (panel.right - 16, panel.top + 46),
            anchor="topright",
        )
        self._draw_messages(surface)

        ui.draw_text(
            surface,
            _SCREEN["input_hint"],
            self.app.fonts.get(10),
            C.TEXT_FAINT,
            (self.input_rect.left, self.input_rect.top - 15),
        )

        ui.draw_panel(
            surface,
            self.input_rect,
            (22, 26, 35),
            C.GOLD_DARK,
            radius=8,
        )
        font = self.app.fonts.get(14)
        if self.input_text:
            shown = self.input_text
            while shown and font.size(shown)[0] > self.input_rect.width - 20:
                shown = shown[1:]
            rendered = font.render(shown, True, C.TEXT)
            surface.blit(
                rendered,
                (
                    self.input_rect.left + 10,
                    self.input_rect.centery - rendered.get_height() // 2,
                ),
            )
            caret_x = self.input_rect.left + 10 + rendered.get_width() + 2
        else:
            ui.draw_text(
                surface,
                _SCREEN["placeholder"],
                font,
                C.TEXT_FAINT,
                (self.input_rect.left + 10, self.input_rect.centery),
                anchor="midleft",
            )
            caret_x = self.input_rect.left + 12
        if (pygame.time.get_ticks() // 500) % 2 == 0:
            pygame.draw.line(
                surface,
                C.GOLD,
                (caret_x, self.input_rect.top + 11),
                (caret_x, self.input_rect.bottom - 11),
                2,
            )

    def _draw_portrait(self, surface: pygame.Surface, panel: pygame.Rect) -> None:
        portrait = pygame.Rect(panel.centerx - 70, panel.top + 40, 140, 140)
        drawn = assets.draw_card(
            surface,
            assets.PARCHMENT_MAP,
            portrait,
            radius=10,
            border=(110, 92, 140),
            border_width=2,
        )
        if not drawn:
            ui.draw_placeholder(
                surface, self.app.fonts, portrait, "ТЕНЬ", C.MANA, 26
            )
            return
        halo = pygame.Surface(portrait.size, pygame.SRCALPHA)
        pygame.draw.circle(
            halo, (*C.MANA, 58), (portrait.width // 2, portrait.height // 2), 54
        )
        surface.blit(halo, portrait.topleft)
        map_box = pygame.Rect(portrait.left + 22, portrait.top + 12, 60, 58)
        ui.draw_scroll_or_placeholder(
            surface,
            self.app.fonts,
            "map.png",
            map_box,
            color=(86, 58, 34),
            font_size=9,
        )
        shield_box = pygame.Rect(portrait.centerx - 31, portrait.top + 28, 62, 66)
        player = NATIONS.get("player")
        shield_drawn = (
            assets.draw_coat(
                surface,
                "player",
                shield_box.inflate(-4, -10),
                radius=5,
                border=(92, 74, 128),
                filename=player.coat if player is not None else "",
            )
            is not None
        )
        if not shield_drawn:
            shield_icon = assets.draw_icon(
                surface,
                assets.nation_icon(
                    "player", player.icon if player is not None else ""
                ),
                shield_box.inflate(-10, -10),
                color=(92, 74, 128),
            )
            shield_drawn = shield_icon is not None
        if not shield_drawn:
            sprite_name = assets.nation_sprite(
                "player", player.sprite if player is not None else ""
            ) or "shield_player"
            if assets.draw_gui(surface, sprite_name, shield_box) is None:
                ui.draw_placeholder(
                    surface,
                    self.app.fonts,
                    shield_box,
                    "Герб",
                    C.MANA,
                    11,
                )
        for index, (rune_icon, rune) in enumerate(
            (
                ("sbed/tesla", "rune_a"),
                ("caro-asercion/orrery", "rune_b"),
            )
        ):
            box = pygame.Rect(
                portrait.left + 12 + index * 92,
                portrait.bottom - 44,
                36,
                36,
            )
            pygame.draw.circle(surface, (48, 46, 74), box.center, 19)
            pygame.draw.circle(surface, C.MANA, box.center, 19, 1)
            rune_box = box.inflate(-10, -10)
            drawn = assets.draw_icon(
                surface, rune_icon, rune_box, color=(190, 208, 255)
            )
            if drawn is None and assets.draw_gui(surface, rune, rune_box) is None:
                ui.draw_placeholder(
                    surface,
                    self.app.fonts,
                    rune_box,
                    ui.sprite_label(rune_icon),
                    C.MANA,
                    7,
                )

    def _draw_side(self, surface: pygame.Surface) -> None:
        panel = self.side_rect
        ui.draw_panel(surface, panel, C.PANEL, C.BORDER, radius=10)
        x = panel.left + 16
        width = panel.width - 32
        ui.SectionTitle.draw(
            surface,
            self.app.fonts,
            (x, panel.top + 14),
            _SCREEN["side_title"],
            width,
            icon="delapouite/walkie-talkie",
        )

        self._draw_portrait(surface, panel)
        ui.draw_text(
            surface,
            _SCREEN["officer_name"],
            self.app.fonts.get(17, bold=True),
            C.TEXT,
            (panel.centerx, panel.top + 188),
            anchor="midtop",
        )
        ui.draw_text(
            surface,
            _SCREEN["officer_rank"],
            self.app.fonts.get(11),
            C.TEXT_FAINT,
            (panel.centerx, panel.top + 210),
            anchor="midtop",
        )

        dot_y = panel.top + 232
        pygame.draw.circle(surface, C.OK, (x + 5, dot_y + 8), 5)
        ui.draw_text(
            surface,
            _SCREEN["side_mode"],
            self.app.fonts.get(13, bold=True),
            C.OK,
            (x + 16, dot_y),
        )
        ui.draw_wrapped(
            surface,
            _SCREEN["side_note"],
            self.app.fonts.get(10),
            C.TEXT_DIM,
            pygame.Rect(x, panel.top + 254, width, 38),
            line_gap=2,
        )

        ui.SectionTitle.draw(
            surface,
            self.app.fonts,
            (x, panel.top + 298),
            _SCREEN["step_title"],
            width,
            icon="lord-berandas/diagram",
        )
        state = self.fsm.state
        ui.draw_text(
            surface,
            ui.ellipsize(
                render(_SCREEN["state_line"], state=state.label),
                self.app.fonts.get(13, bold=True),
                width,
            ),
            self.app.fonts.get(13, bold=True),
            C.TEXT,
            (x, panel.top + 320),
        )
        scenario = CATALOG.scenario_for(self.fsm.state_key)
        description = scenario.description if scenario is not None else ""
        if description:
            ui.draw_wrapped(
                surface,
                description,
                self.app.fonts.get(10),
                C.TEXT_FAINT,
                pygame.Rect(x, panel.top + 342, width, 32),
                line_gap=2,
            )

        self.reset_btn.draw(surface, self.app.fonts)

        ui.SectionTitle.draw(
            surface,
            self.app.fonts,
            (x, panel.top + 420),
            _SCREEN["suggestions_title"],
            width,
            icon="skoll/siren",
        )
        if self.quick_buttons:
            for button in self.quick_buttons:
                button.draw(surface, self.app.fonts)
        else:
            ui.draw_text(
                surface,
                _SCREEN["empty_options"],
                self.app.fonts.get(11),
                C.TEXT_FAINT,
                (x, panel.top + 452),
            )

        ui.draw_wrapped(
            surface,
            _SCREEN["side_note"],
            self.app.fonts.get(10),
            C.TEXT_FAINT,
            pygame.Rect(x, panel.bottom - 46, width, 40),
            line_gap=2,
        )

    def draw(self, surface: pygame.Surface) -> None:
        self._draw_chat(surface)
        self._draw_side(surface)
        self.send_btn.draw(surface, self.app.fonts)
        self.next_btn.draw(surface, self.app.fonts)
