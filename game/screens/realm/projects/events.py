"""События экрана проектов: клики, прокрутка и обновление кнопок.

Выделено из ``game.screens.realm.projects`` в миксин ``ProjectsScreenEvents``.
"""

from __future__ import annotations

import pygame

from game.core.content import render
from game.politics import projects
from game.politics.projects import CATALOG
from game.screens.realm.projects.base import (
    SCROLL_STEP,
)


class ProjectsScreenEvents:
    """Миксин обработки ввода и обновления экрана проектов."""

    def handle_event(self, event: pygame.event.Event) -> None:
        if (
            event.type == pygame.KEYDOWN
            and self.quantity_field.focused
            and self.quantity_field.handle_key(event)
        ):
            return
        buttons = [button for _key, button in self.tab_buttons]
        if self.handle_buttons(event, buttons):
            return
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if self._show_quantity():
                if self.quantity_field.contains(event.pos):
                    self.quantity_field.focused = True
                    return
                if self.quantity_field.focused:
                    self._blur_quantity_field()
                if self.handle_buttons(event, self._quantity_buttons()):
                    return
                if self.quantity_rect.collidepoint(event.pos):
                    return
            selector_buttons = []
            if self._show_province_selector():
                selector_buttons.append(self.province_button)
            if self._show_target_selector():
                selector_buttons.append(self.target_button)
            if selector_buttons and self.handle_buttons(event, selector_buttons):
                self.update(0)
                return
            hit = self._hit_card_button(event.pos)
            if hit is not None:
                kind, key = hit
                if kind == "building":
                    self._build(key)
                else:
                    self._recruit(key)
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
        self._sync_quantity_controls()
        rules = CATALOG.rules
        if self.state is None:
            self.province_button.label = rules.no_provinces
            self.target_button.label = rules.no_target
            self.province_button.enabled = False
            self.target_button.enabled = False
            for button in self.build_buttons.values():
                button.enabled = False
            for button in self.recruit_buttons.values():
                button.enabled = False
            self.scroll = 0.0
            return
        self._ensure_selection()
        province = self._selected_province()
        self.province_button.label = (
            render(rules.province_selector_format, province=province.name)
            if province is not None
            else rules.no_provinces
        )
        self.province_button.enabled = (
            province is not None and self._show_province_selector()
        )
        nation = self.state.nations.get(self.state.project_target)
        self.target_button.label = (
            render(rules.target_selector_format, nation=nation.name)
            if nation is not None
            else rules.no_target
        )
        self.target_button.enabled = (
            nation is not None and self._show_target_selector()
        )
        province_key = province.key if province is not None else ""
        for key in CATALOG.buildings:
            button = self.build_buttons[key]
            status = (
                projects.project_status(self.state, province_key, key)
                if province_key
                else "none"
            )
            reason = (
                projects.project_block_reason(self.state, key, province_key)
                if province_key
                else rules.no_provinces
            )
            if status == "building":
                button.label = rules.building_label
            elif status == "built":
                button.label = rules.built_label
            else:
                button.label = rules.build_label
            button.enabled = not reason
        quantity = self.recruit_quantity()
        for key, button in self.recruit_buttons.items():
            button.label = rules.recruit_label
            button.enabled = (
                self.state.recruit_block_reason(key, quantity) == ""
            )
        self.scroll = max(0.0, min(self._max_scroll(), self.scroll))
