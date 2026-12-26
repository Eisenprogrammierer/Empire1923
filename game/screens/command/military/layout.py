"""Разметка экрана обороны: кнопки, прокрутка и видимые элементы."""

from __future__ import annotations

import pygame

from game.army import military
from game.army.military import CATALOG
from game.presentation import ui
from game.screens.command.military.base import (
    _SCREEN,
    ACADEMY_BUTTON_W,
    ACADEMY_GAP,
    ACADEMY_ROW_H,
    BUTTON_H,
    DISBAND_W,
    MOVE_W,
    ROW_GAP,
    ROW_H,
    SECTION_H,
    TOGGLE_W,
    TYPE_BUTTON_GAP,
    TYPE_BUTTON_H,
)


class MilitaryScreenLayout:
    """Миксин разметки и прокрутки конструктора и академий."""

    def _layout_static_buttons(self) -> None:
        """Ставит на места кнопки типов, вкладок и назначения."""

        for index, key in enumerate(CATALOG.formations_order):
            button = self.type_buttons[key]
            button.rect = pygame.Rect(
                self.left_rect.left + 12,
                self.left_rect.top + 34 + index * (TYPE_BUTTON_H + TYPE_BUTTON_GAP),
                self.left_rect.width - 24,
                TYPE_BUTTON_H,
            )
            button.accent = key == self.selected_type

    def _sync_dynamic_buttons(self) -> None:
        """Создаёт и обновляет кнопки строк подразделений и бойцов."""

        formation_ids = {item.id for item in self._formations_in_district()}
        for formation_id in list(self.disband_buttons):
            if formation_id not in formation_ids:
                del self.disband_buttons[formation_id]
        for formation_id in formation_ids:
            if formation_id not in self.disband_buttons:
                self.disband_buttons[formation_id] = ui.Button(
                    (0, 0, DISBAND_W, BUTTON_H),
                    "Расформировать",
                    lambda target=formation_id: self._disband(target),
                    font_size=11,
                )

        for formation_id in list(self.move_buttons):
            if formation_id not in formation_ids:
                del self.move_buttons[formation_id]
        for formation_id in formation_ids:
            if formation_id not in self.move_buttons:
                self.move_buttons[formation_id] = ui.Button(
                    (0, 0, MOVE_W, BUTTON_H),
                    _SCREEN["move_label"],
                    lambda target=formation_id: self._move_formation(target),
                    font_size=11,
                )
            self._set_button_label(
                self.move_buttons[formation_id], _SCREEN["move_label"]
            )

        unit_ids = {instance.id for instance in self._free_units()}
        for instance_id in list(self.select_unit_buttons):
            if instance_id not in unit_ids:
                del self.select_unit_buttons[instance_id]
        for instance_id in unit_ids:
            if instance_id not in self.select_unit_buttons:
                self.select_unit_buttons[instance_id] = ui.Button(
                    (0, 0, TOGGLE_W, BUTTON_H),
                    "Выбрать",
                    lambda target=instance_id: self.toggle_unit(target),
                    font_size=11,
                )
            button = self.select_unit_buttons[instance_id]
            button.label = (
                "Убрать" if instance_id in self.selected_units else "Выбрать"
            )

        child_ids = {item.id for item in self._child_formations()}
        for child_id in list(self.select_child_buttons):
            if child_id not in child_ids:
                del self.select_child_buttons[child_id]
        for child_id in child_ids:
            if child_id not in self.select_child_buttons:
                self.select_child_buttons[child_id] = ui.Button(
                    (0, 0, TOGGLE_W, BUTTON_H),
                    "Выбрать",
                    lambda target=child_id: self.toggle_child(target),
                    font_size=11,
                )
            button = self.select_child_buttons[child_id]
            button.label = (
                "Убрать" if child_id in self.selected_children else "Выбрать"
            )

    def _disband(self, formation_id: str) -> None:
        """Расформировывает подразделение выбранного округа."""

        if self.state is None:
            return
        ok, message = military.disband_formation(self.state, formation_id)
        self.notify(message, error=not ok)
        if ok:
            self.scroll = 0.0

    def _move_formation(self, formation_id: str) -> None:
        """Переводит подразделение в следующий соседний свой округ."""

        if self.state is None:
            return
        formation = next(
            (
                item
                for item in self.state.formations
                if item.id == formation_id
            ),
            None,
        )
        if formation is None:
            return
        target = military.next_redeploy_target(self.state, formation)
        if target is None:
            self.notify(
                military.CATALOG.battle.reasons["not_adjacent"], error=True
            )
            return
        ok, message = military.move_formation(
            self.state, formation_id, target.key
        )
        self.notify(message, error=not ok)
        if ok:
            self.scroll = 0.0

    def _constructor_items(self) -> list[dict[str, object]]:
        """Список строк прокручиваемой области конструктора."""

        if self.state is None:
            return []
        items: list[dict[str, object]] = []
        y = 0.0
        items.append(
            {
                "kind": "section",
                "title": _SCREEN["formations_title"],
                "y": y,
                "height": SECTION_H,
            }
        )
        y += SECTION_H
        formations = self._formations_in_district()
        if not formations:
            items.append(
                {
                    "kind": "note",
                    "text": _SCREEN["no_formations"],
                    "y": y,
                    "height": SECTION_H,
                }
            )
            y += SECTION_H
        for formation in formations:
            items.append(
                {
                    "kind": "formation",
                    "formation": formation,
                    "y": y,
                    "height": ROW_H,
                }
            )
            y += ROW_H + ROW_GAP
        y += 6
        definition = self._type_definition()
        if definition is not None:
            title = (
                _SCREEN["available_title"]
                if definition.base
                else _SCREEN["composition_title"]
            )
            items.append(
                {"kind": "section", "title": title, "y": y, "height": SECTION_H}
            )
            y += SECTION_H
            if definition.base:
                units = self._free_units()
                if not units:
                    items.append(
                        {
                            "kind": "note",
                            "text": _SCREEN["no_available"],
                            "y": y,
                            "height": SECTION_H,
                        }
                    )
                    y += SECTION_H
                for instance in units:
                    items.append(
                        {
                            "kind": "unit",
                            "instance": instance,
                            "y": y,
                            "height": ROW_H,
                        }
                    )
                    y += ROW_H + ROW_GAP
            else:
                children = self._child_formations()
                if not children:
                    items.append(
                        {
                            "kind": "note",
                            "text": _SCREEN["no_available"],
                            "y": y,
                            "height": SECTION_H,
                        }
                    )
                    y += SECTION_H
                for child in children:
                    items.append(
                        {
                            "kind": "child",
                            "formation": child,
                            "y": y,
                            "height": ROW_H,
                        }
                    )
                    y += ROW_H + ROW_GAP
        return items

    def _layout_constructor(self) -> None:
        """Пересчитывает позиции строк конструктора с учётом прокрутки."""

        self._layout_static_buttons()
        self._sync_dynamic_buttons()
        self._items = self._constructor_items()
        total = 0.0
        for item in self._items:
            total = max(total, float(item["y"]) + float(item["height"]))
        self._constructor_content_height = total
        view = self.list_view_rect
        for item in self._items:
            kind = item["kind"]
            top = int(view.top + float(item["y"]) - self.scroll)
            row = pygame.Rect(view.left, top, view.width - 14, int(item["height"]))
            item["rect"] = row
            if kind == "formation":
                formation = item["formation"]
                button = self.disband_buttons.get(formation.id)
                if button is not None:
                    button.rect = pygame.Rect(
                        row.right - DISBAND_W,
                        row.centery - BUTTON_H // 2,
                        DISBAND_W,
                        BUTTON_H,
                    )
                move_button = self.move_buttons.get(formation.id)
                if move_button is not None:
                    move_button.rect = pygame.Rect(
                        row.right - DISBAND_W - 8 - MOVE_W,
                        row.centery - BUTTON_H // 2,
                        MOVE_W,
                        BUTTON_H,
                    )
                    move_button.enabled = (
                        military.next_redeploy_target(
                            self.state, formation
                        )
                        is not None
                    )
            elif kind == "unit":
                instance = item["instance"]
                button = self.select_unit_buttons.get(instance.id)
                if button is not None:
                    button.rect = pygame.Rect(
                        row.right - TOGGLE_W,
                        row.centery - BUTTON_H // 2,
                        TOGGLE_W,
                        BUTTON_H,
                    )
            elif kind == "child":
                formation = item["formation"]
                button = self.select_child_buttons.get(formation.id)
                if button is not None:
                    button.rect = pygame.Rect(
                        row.right - TOGGLE_W,
                        row.centery - BUTTON_H // 2,
                        TOGGLE_W,
                        BUTTON_H,
                    )

    def _layout_academies(self) -> None:
        """Раскладывает кнопки карточек академий с учётом прокрутки."""

        view = self.academies_view_rect
        self._academy_content_height = 0.0
        for index, key in enumerate(CATALOG.academies_order):
            top = int(
                view.top + index * (ACADEMY_ROW_H + ACADEMY_GAP) - self.academy_scroll
            )
            card = pygame.Rect(
                view.left, top, view.width - 14, ACADEMY_ROW_H
            )
            button = self.academy_buttons[key]
            button.rect = pygame.Rect(
                card.right - 16 - ACADEMY_BUTTON_W,
                card.centery - 18,
                ACADEMY_BUTTON_W,
                36,
            )
            self._academy_content_height = (
                index * (ACADEMY_ROW_H + ACADEMY_GAP) + ACADEMY_ROW_H
            )

    def _max_scroll(self) -> float:
        """Максимальная прокрутка активного списка."""

        if self.active_key == "constructor":
            return max(
                0.0,
                self._constructor_content_height - self.list_view_rect.height,
            )
        return max(
            0.0,
            self._academy_content_height - self.academies_view_rect.height,
        )

    def _scroll_track_hit(self) -> pygame.Rect:
        """Узкая зона полосы прокрутки активного списка."""

        view = (
            self.list_view_rect
            if self.active_key == "constructor"
            else self.academies_view_rect
        )
        track = pygame.Rect(view.right - 6, view.top, 8, view.height)
        return track.inflate(10, 0)

    def _scroll_to_pos(self, y: int) -> None:
        """Прокручивает список в позицию курсора на полосе."""

        view = (
            self.list_view_rect
            if self.active_key == "constructor"
            else self.academies_view_rect
        )
        max_scroll = self._max_scroll()
        if max_scroll <= 0 or view.height <= 0:
            if self.active_key == "constructor":
                self.scroll = 0.0
            else:
                self.academy_scroll = 0.0
            return
        clamped = max(view.top, min(view.bottom, y))
        ratio = (clamped - view.top) / view.height
        if self.active_key == "constructor":
            self.scroll = max_scroll * ratio
        else:
            self.academy_scroll = max_scroll * ratio

    def _visible_constructor_buttons(self) -> list[ui.Button]:
        """Кнопки видимых строк конструктора."""

        view = self.list_view_rect
        buttons: list[ui.Button] = []
        for item in self._items:
            rect = item.get("rect")
            if not isinstance(rect, pygame.Rect) or not rect.colliderect(view):
                continue
            kind = item["kind"]
            if kind == "formation":
                button = self.disband_buttons.get(item["formation"].id)
                move_button = self.move_buttons.get(item["formation"].id)
                if move_button is not None:
                    buttons.append(move_button)
            elif kind == "unit":
                button = self.select_unit_buttons.get(item["instance"].id)
            elif kind == "child":
                button = self.select_child_buttons.get(item["formation"].id)
            else:
                button = None
            if button is not None:
                buttons.append(button)
        return buttons

    def _visible_academy_buttons(self) -> list[ui.Button]:
        """Кнопки видимых карточек академий."""

        view = self.academies_view_rect
        buttons: list[ui.Button] = []
        for key in CATALOG.academies_order:
            button = self.academy_buttons[key]
            if button.rect.colliderect(view):
                buttons.append(button)
        return buttons
