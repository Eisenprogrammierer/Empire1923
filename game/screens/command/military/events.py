"""События экрана обороны: выбор, клики, клавиатура и шаг пропорций."""

from __future__ import annotations

import pygame

from game.army import military
from game.army.military import CATALOG
from game.core.content import render
from game.screens.command.military.base import (
    _SCREEN,
    SCROLL_STEP,
)
from game.society import demography as demography_cfg


class MilitaryScreenEvents:
    """Миксин обновления и обработки событий экрана обороны."""

    def on_enter(self) -> None:
        """Обновляет выбор при входе на экран."""

        if self.active_key not in CATALOG.tab_keys:
            self.active_key = CATALOG.initial_tab
        self.shares_step_field.focused = False
        self._sync_tabs()
        self.update(0)

    def on_new_game(self) -> None:
        """Сбрасывает выбор и прокрутку для новой партии."""

        self.active_key = CATALOG.initial_tab
        self.scroll = 0.0
        self.academy_scroll = 0.0
        self._dragging_scroll = False
        self.selected_district_key = ""
        self.target_key = ""
        self.selected_type = CATALOG.formations_order[0]
        self.selected_units.clear()
        self.selected_children.clear()
        self.sex_shares = demography_cfg.default_shares("sex")
        self.age_shares = demography_cfg.default_shares("age")
        self.composition_touched = False
        self.shares_step_field.set_text("")
        self.shares_step_field.focused = False
        self.assignment_formation_id = ""
        self.notice = ""
        self._sync_tabs()
        self.update(0)

    def update(self, dt: float) -> None:
        """Синхронизирует подписи, доступность кнопок и разметку."""

        self._sync_tabs()
        if self.state is None:
            self.district_button.label = _SCREEN["no_district"]
            self.target_button.label = _SCREEN["no_attack_target"]
            self.formation_button.label = _SCREEN["no_formations"]
            self._sync_composition_labels()
            self.shares_step_field.enabled = False
            self.shares_step_field.focused = False
            for button in (
                [self.district_button, self.target_button, self.attack_button,
                 self.create_button, self.formation_button,
                 self.sex_button, self.age_button,
                 self.assign_officer_button, self.assign_general_button]
                + list(self.type_buttons.values())
                + list(self.academy_buttons.values())
                + list(self.disband_buttons.values())
                + list(self.share_buttons.values())
            ):
                button.enabled = False
            self._layout_constructor()
            self._layout_academies()
            return

        district_keys = self._district_keys()
        if self.selected_district_key not in district_keys:
            preferred = CATALOG.rules.default_district
            self.selected_district_key = (
                preferred if preferred in district_keys
                else (district_keys[0] if district_keys else "")
            )
            self.target_key = ""
            self.selected_units.clear()
            self.selected_children.clear()
        if self.selected_type not in CATALOG.formations:
            self.selected_type = (
                CATALOG.formations_order[0]
                if CATALOG.formations_order
                else ""
            )

        district = self._selected_district()
        if district is not None:
            district_label = military.district_name(
                self.state, self.selected_district_key
            )
            self._set_button_label(self.district_button, district_label)
        else:
            self._set_button_label(
                self.district_button, _SCREEN["no_district"]
            )
        self.district_button.enabled = bool(district_keys)

        target = self._selected_target()
        if target is not None:
            self._set_button_label(
                self.target_button,
                render(_SCREEN["attack_target_format"], province=target.name),
            )
        else:
            self._set_button_label(
                self.target_button, _SCREEN["no_attack_target"]
            )
        self.target_button.enabled = bool(self._targets())
        self.attack_button.enabled = target is not None

        definition = self._type_definition()
        self._sync_composition_labels()
        composition_enabled = (
            self.state is not None
            and definition is not None
            and definition.base
        )
        self.sex_button.enabled = composition_enabled
        self.age_button.enabled = composition_enabled
        self.shares_step_field.enabled = composition_enabled
        if not composition_enabled:
            self.shares_step_field.focused = False
        for button in self.share_buttons.values():
            button.enabled = composition_enabled
        for key, button in self.type_buttons.items():
            button.enabled = True
            button.accent = key == self.selected_type
            button.label = CATALOG.formations[key].name

        # Чистим выбор от исчезнувших сил.
        if definition is not None and definition.base:
            free_ids = {instance.id for instance in self._free_units()}
            self.selected_units &= free_ids
            self.selected_children.clear()
        elif definition is not None:
            child_ids = {formation.id for formation in self._child_formations()}
            self.selected_children &= child_ids
            self.selected_units.clear()
        else:
            self.selected_units.clear()
            self.selected_children.clear()

        if definition is not None and self.selected_district_key:
            unit_ids = list(self.selected_units) if definition.base else None
            child_ids = (
                list(self.selected_children) if not definition.base else None
            )
            self._create_reason = military.formation_block_reason(
                self.state,
                self.selected_type,
                self.selected_district_key,
                unit_ids=unit_ids,
                child_ids=child_ids,
                sex_shares=(
                    self.sex_shares if self.composition_touched else None
                ),
                age_shares=(
                    self.age_shares if self.composition_touched else None
                ),
            )
            self._create_price_text = military.formation_cost(
                definition, self.state
            )
        else:
            self._create_reason = (
                _SCREEN["no_district"]
                if not self.selected_district_key
                else _SCREEN["select_type"]
            )
            self._create_price_text = ""
        self.create_button.enabled = self._create_reason == ""
        self._set_button_label(
            self.create_button, _SCREEN["create_label"]
        )

        formation = self._selected_assignment_formation()
        if formation is not None:
            self._set_button_label(self.formation_button, formation.name)
        else:
            self._set_button_label(
                self.formation_button, _SCREEN["no_formations"]
            )
        self.formation_button.enabled = formation is not None

        pool = self.state.officer_pool
        self.assign_officer_button.label = _SCREEN["assign_officer_label"]
        self.assign_general_button.label = _SCREEN["assign_general_label"]
        self.assign_officer_button.enabled = (
            formation is not None and pool.get("officer", 0) > 0
        )
        self.assign_general_button.enabled = (
            formation is not None and pool.get("general", 0) > 0
        )
        self._set_button_label(
            self.assign_officer_button, _SCREEN["assign_officer_label"]
        )
        self._set_button_label(
            self.assign_general_button, _SCREEN["assign_general_label"]
        )

        for key, button in self.academy_buttons.items():
            active = military.academy_is_active(self.state, key)
            if active:
                button.accent = True
                label = _SCREEN["academy_active_label"]
            else:
                button.accent = True
                label = _SCREEN["academy_open_label"]
            self._set_button_label(button, label)
            button.enabled = (
                not active
                and military.academy_block_reason(self.state, key) == ""
            )
        for button in self.disband_buttons.values():
            button.enabled = True
        for formation_id, button in self.move_buttons.items():
            formation = next(
                (
                    item
                    for item in self.state.formations
                    if item.id == formation_id
                ),
                None,
            )
            button.enabled = (
                formation is not None
                and military.next_redeploy_target(self.state, formation)
                is not None
            )
        for button in self.select_unit_buttons.values():
            button.enabled = True
        for button in self.select_child_buttons.values():
            button.enabled = True

        self._layout_constructor()
        self._layout_academies()
        self.scroll = max(0.0, min(self._max_scroll(), self.scroll))
        self.academy_scroll = max(
            0.0, min(self._max_scroll(), self.academy_scroll)
        )

    # --------------------------------------------------------------- события

    def handle_event(self, event: pygame.event.Event) -> None:
        """Обрабатывает клики по вкладкам, кнопкам и прокрутку списков."""

        if (
            event.type == pygame.KEYDOWN
            and self.shares_step_field.focused
            and self.shares_step_field.handle_key(event)
        ):
            return
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if (
                self.active_key == "constructor"
                and self.shares_step_field.contains(event.pos)
            ):
                self.shares_step_field.focused = True
                return
            if self.shares_step_field.focused:
                self.shares_step_field.focused = False
        if self.handle_buttons(
            event, [button for _key, button in self.tab_buttons]
        ):
            return
        if self.active_key == "constructor":
            self._handle_constructor_event(event)
        else:
            self._handle_academies_event(event)

    def _handle_constructor_event(self, event: pygame.event.Event) -> None:
        """События вкладки «Конструктор»."""

        self._layout_constructor()
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if self.handle_buttons(
                event,
                [
                    self.district_button,
                    self.target_button,
                    self.attack_button,
                    self.create_button,
                    self.sex_button,
                    self.age_button,
                    *self.share_buttons.values(),
                    *self.type_buttons.values(),
                ],
            ):
                return
            if self.list_view_rect.collidepoint(event.pos):
                if self.handle_buttons(
                    event, self._visible_constructor_buttons()
                ):
                    return
                if (
                    self._max_scroll() > 0
                    and self._scroll_track_hit().collidepoint(event.pos)
                ):
                    self._dragging_scroll = True
                    self._scroll_to_pos(event.pos[1])
            return
        if event.type == pygame.MOUSEMOTION and self._dragging_scroll:
            self._scroll_to_pos(event.pos[1])
            return
        if event.type == pygame.MOUSEBUTTONUP and event.button == 1:
            self._dragging_scroll = False
            return
        if (
            event.type == pygame.MOUSEWHEEL
            and self.body_rect.collidepoint(pygame.mouse.get_pos())
        ):
            self.scroll = max(
                0.0,
                min(
                    self._max_scroll(),
                    self.scroll - event.y * SCROLL_STEP,
                ),
            )

    def _handle_academies_event(self, event: pygame.event.Event) -> None:
        """События вкладки «Академии»."""

        self._layout_academies()
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if self.handle_buttons(
                event,
                [
                    self.formation_button,
                    self.assign_officer_button,
                    self.assign_general_button,
                ],
            ):
                return
            if self.academies_view_rect.collidepoint(event.pos):
                if self.handle_buttons(event, self._visible_academy_buttons()):
                    return
                if (
                    self._max_scroll() > 0
                    and self._scroll_track_hit().collidepoint(event.pos)
                ):
                    self._dragging_scroll = True
                    self._scroll_to_pos(event.pos[1])
            return
        if event.type == pygame.MOUSEMOTION and self._dragging_scroll:
            self._scroll_to_pos(event.pos[1])
            return
        if event.type == pygame.MOUSEBUTTONUP and event.button == 1:
            self._dragging_scroll = False
            return
        if (
            event.type == pygame.MOUSEWHEEL
            and self.body_rect.collidepoint(pygame.mouse.get_pos())
        ):
            self.academy_scroll = max(
                0.0,
                min(
                    self._max_scroll(),
                    self.academy_scroll - event.y * SCROLL_STEP,
                ),
            )
