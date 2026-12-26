"""События экрана законов: клики, прокрутка, выбор раздела и режима."""

from __future__ import annotations

import pygame

from game.screens.politics.laws.base import (
    _CATALOG,
    MODE_BILLS,
    MODES,
    SCROLL_STEP,
)


class LawsScreenEvents:
    """Миксин обработки ввода экрана законов."""

    def _submit(self, law_key: str, action: str) -> None:
        if self.state is None:
            return
        if action == "repeal":
            ok, message = self.state.repeal_law(law_key)
        else:
            ok, message = self.state.propose_law(law_key)
        self.notify(message, error=not ok)
        self.update(0)

    def _propose(self, law_key: str) -> None:
        self._submit(law_key, "enact")

    def _repeal(self, law_key: str) -> None:
        self._submit(law_key, "repeal")

    def handle_event(self, event: pygame.event.Event) -> None:
        buttons = [
            button for _key, button in self.section_buttons
        ] + [button for _mode, button in self.mode_buttons]
        if self.handle_buttons(event, buttons):
            return
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            hit = self._hit_card_button(event.pos)
            if hit is not None:
                action, law_key = hit
                self._submit(law_key, action)
                return
            if (
                self._max_scroll() > 0
                and self._scroll_track_hit().collidepoint(event.pos)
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

    def on_enter(self) -> None:
        if self.active_section not in _CATALOG.sections:
            self.active_section = _CATALOG.section_order[0]
        if self.active_mode not in MODES:
            self.active_mode = MODE_BILLS
        self.scroll = max(0.0, min(self._max_scroll(), self.scroll))
        self.update(0)

    def on_new_game(self) -> None:
        """Сбрасывает раздел, режим, прокрутку и уведомление."""

        self.active_section = _CATALOG.section_order[0]
        self.active_mode = MODE_BILLS
        self.scroll = 0.0
        self._dragging_scroll = False
        self.notice = ""
        self.update(0)

    def update(self, dt: float) -> None:
        self._sync_tabs()
        if self.state is None:
            self.scroll = 0.0
            self._dragging_scroll = False
            self._disable_action_buttons()
            return
        self.scroll = max(0.0, min(self._max_scroll(), self.scroll))
        self._layout()
