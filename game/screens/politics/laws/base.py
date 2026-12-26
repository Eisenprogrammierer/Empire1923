"""База экрана законов: разметка, данные карточек, вкладки и кнопки.

Экран не хранит копий текстов и эффектов: подписи, цены, риски, сроки,
значки и сообщения читаются из каталога ``game.politics.laws``, а текущее
состояние — из ``GameState.active_laws`` и ``GameState.law_bills``.
"""

from __future__ import annotations

import pygame

import game.config as C
import game.politics.laws as laws_cfg
from game.core.content import render
from game.presentation import ui

_CATALOG = laws_cfg.CATALOG
_SCREEN = _CATALOG.screen

HEADER_H = 68
BODY_PAD = 16
HINT_TOP = 8
TAB_TOP = 28
TAB_H = 32
TAB_GAP = 8
MODE_TOP = TAB_TOP + TAB_H + 8
MODE_H = 30
MODE_GAP = 8
LIST_HINT_TOP = MODE_TOP + MODE_H + 8
LIST_HINT_H = 18
VIEW_TOP = LIST_HINT_TOP + LIST_HINT_H + 8
CARD_H = 176
CARD_GAP = 12
CARD_PAD = 14
ACTION_H = 32
ACTION_BOTTOM_PAD = 12
SCROLL_STEP = 64

MODE_BILLS = "bills"
MODE_ACTIVE = "active"
MODES = (MODE_BILLS, MODE_ACTIVE)


def _format_number(value: float) -> str:
    """Число для подстановки в форматы JSON без лишних нулей."""

    rounded = round(float(value), 2)
    if abs(rounded - round(rounded)) < 1e-9:
        return str(round(rounded))
    return f"{rounded:.2f}".rstrip("0").rstrip(".")


def _format_percent(value: float) -> str:
    """Доля ``0..1`` в процентах для шаблонов риска."""

    return _format_number(float(value) * 100)


class LawsScreenBase:
    """Базовая часть экрана законов: разметка, вкладки и карточки."""

    def __init__(self, app) -> None:
        super().__init__(app)
        content = self.content_rect()
        self.active_section = _CATALOG.section_order[0]
        self.active_mode = MODE_BILLS
        self.scroll = 0.0
        self._content_height = 0.0
        self._dragging_scroll = False
        self.body_rect = pygame.Rect(
            content.left,
            content.top + HEADER_H,
            content.width,
            content.height - HEADER_H,
        )
        self.view_rect = pygame.Rect(
            self.body_rect.left + BODY_PAD,
            self.body_rect.top + VIEW_TOP,
            self.body_rect.width - BODY_PAD - 28,
            self.body_rect.height - VIEW_TOP - 12,
        )
        self.section_buttons: list[tuple[str, ui.Button]] = []
        self.mode_buttons: list[tuple[str, ui.Button]] = []
        self._build_section_tabs()
        self._build_mode_tabs()
        self.action_width = self._action_width()
        self.bill_buttons: dict[str, ui.Button] = {}
        self.repeal_buttons: dict[str, ui.Button] = {}
        for key, law in _CATALOG.laws.items():
            self.bill_buttons[key] = ui.Button(
                (0, 0, self.action_width, ACTION_H),
                _SCREEN["bill_action_label"],
                lambda law_key=key: self._propose(law_key),
                accent=True,
                font_size=12,
                icon=law.icon,
            )
            self.repeal_buttons[key] = ui.Button(
                (0, 0, self.action_width, ACTION_H),
                _SCREEN["repeal_action_label"],
                lambda law_key=key: self._repeal(law_key),
                accent=True,
                font_size=12,
                icon=law.icon,
            )
        self.update(0)

    # --------------------------------------------------------------- вкладки

    def _build_section_tabs(self) -> None:
        """Раскладывает разделы законов в строку по ширине подписей JSON."""

        sections = [
            _CATALOG.sections[key] for key in _CATALOG.section_order
        ]
        available = self.body_rect.width - 2 * BODY_PAD
        gap_total = TAB_GAP * max(0, len(sections) - 1)
        font_size = 13
        base: list[int] = []
        for candidate in range(13, 8, -1):
            font_size = candidate
            base = [
                ui.Button.required_width(
                    section.tab,
                    self.app.fonts,
                    font_size=candidate,
                    accent=True,
                    icon=section.icon,
                    height=TAB_H,
                )
                for section in sections
            ]
            if sum(base) + gap_total <= available:
                break
        extra = max(0, available - gap_total - sum(base))
        add, remainder = divmod(extra, max(1, len(base)))
        x = self.body_rect.left + BODY_PAD
        y = self.body_rect.top + TAB_TOP
        for index, section in enumerate(sections):
            width = base[index] + add + (1 if index < remainder else 0)
            self.section_buttons.append(
                (
                    section.key,
                    ui.Button(
                        (x, y, width, TAB_H),
                        section.tab,
                        lambda key=section.key: self.select_section(key),
                        font_size=font_size,
                        icon=section.icon,
                    ),
                )
            )
            x += width + TAB_GAP

    def _build_mode_tabs(self) -> None:
        """Создаёт переключатель «Законопроекты» / «Действующие законы»."""

        available = self.body_rect.width - 2 * BODY_PAD
        first_w = (available - MODE_GAP) // 2
        second_w = available - MODE_GAP - first_w
        labels = (
            (MODE_BILLS, _SCREEN["bills_title"], first_w),
            (MODE_ACTIVE, _SCREEN["active_title"], second_w),
        )
        x = self.body_rect.left + BODY_PAD
        y = self.body_rect.top + MODE_TOP
        for mode, label, width in labels:
            self.mode_buttons.append(
                (
                    mode,
                    ui.Button(
                        (x, y, width, MODE_H),
                        label,
                        lambda target=mode: self.select_mode(target),
                        font_size=13,
                    ),
                )
            )
            x += width + MODE_GAP

    def _action_width(self) -> int:
        """Ширина кнопки действия, общая для всех карточек законов."""

        labels = (_SCREEN["bill_action_label"], _SCREEN["repeal_action_label"])
        width = 1
        for law in _CATALOG.laws.values():
            for label in labels:
                width = max(
                    width,
                    ui.Button.required_width(
                        label,
                        self.app.fonts,
                        font_size=12,
                        accent=True,
                        icon=law.icon,
                        height=ACTION_H,
                    ),
                )
        return width

    def _sync_tabs(self) -> None:
        has_state = self.state is not None
        for key, button in self.section_buttons:
            button.accent = has_state and key == self.active_section
            button.enabled = has_state
        for mode, button in self.mode_buttons:
            button.accent = has_state and mode == self.active_mode
            button.enabled = has_state

    def _disable_action_buttons(self) -> None:
        for button in self.bill_buttons.values():
            button.enabled = False
        for button in self.repeal_buttons.values():
            button.enabled = False

    def select_section(self, key: str) -> None:
        """Переключает раздел законов и сбрасывает прокрутку."""

        if self.state is None or key not in _CATALOG.sections:
            return
        if key != self.active_section:
            self.active_section = key
            self.scroll = 0.0
            self._dragging_scroll = False
        self.update(0)

    def select_mode(self, mode: str) -> None:
        """Переключает список законопроектов и действующих законов."""

        if self.state is None or mode not in MODES:
            return
        if mode != self.active_mode:
            self.active_mode = mode
            self.scroll = 0.0
            self._dragging_scroll = False
        self.update(0)

    # ---------------------------------------------------------------- данные

    def _cost_text(self, money: int, mana: int) -> str:
        """Цена в формате JSON: золото, мана или оба ресурса."""

        if money and mana:
            return render(
                _SCREEN["cost_both_format"],
                money=render(_SCREEN["cost_money_format"], amount=money),
                mana=render(_SCREEN["cost_mana_format"], amount=mana),
            )
        if money:
            return render(_SCREEN["cost_money_format"], amount=money)
        if mana:
            return render(_SCREEN["cost_mana_format"], amount=mana)
        return ""

    def _composition_text(self, active_law, bill, note: str) -> str:
        """Дополняет заметку карточки сроком действия и решением Совета."""

        parts: list[str] = []
        if active_law is not None:
            parts.append(
                render(
                    _SCREEN["active_since_format"],
                    turn=active_law.enacted_turn,
                )
            )
        if bill is not None:
            if bill.kind == "repeal":
                template = _SCREEN["pending_repeal_format"]
            else:
                template = _SCREEN["pending_enact_format"]
            parts.append(
                render(
                    template,
                    turns=max(0, bill.decision_turn - self.state.turn),
                )
            )
            parts.append(
                render(
                    _SCREEN["pending_due_format"],
                    turn=bill.decision_turn,
                )
            )
        elif note:
            parts.append(note)
        return " · ".join(parts)

    def _card_data(self, law, active_law, bill) -> dict[str, object]:
        """Данные карточки закона для текущего раздела и режима."""

        state = self.state
        assert state is not None
        active_mode = self.active_mode == MODE_ACTIVE
        if active_mode:
            action = "repeal"
            money = law.repeal_money_cost
            mana = law.repeal_mana_cost
            risk = law.repeal_risk
            turns = law.repeal_review_turns
            cost_template = _SCREEN["repeal_cost_format"]
            risk_template = _SCREEN["repeal_risk_format"]
            badge = _SCREEN["active_badge"]
            button = self.repeal_buttons[law.key]
        else:
            action = "enact"
            money = law.money_cost
            mana = law.mana_cost
            risk = law.introduction_risk
            turns = law.review_turns
            cost_template = _SCREEN["bill_cost_format"]
            risk_template = _SCREEN["risk_format"]
            badge = _SCREEN["bill_badge"]
            button = self.bill_buttons[law.key]
        reason = state.law_bill_block_reason(law.key, action)
        cost = self._cost_text(money, mana)
        cost_text = (
            render(cost_template, cost=cost) if cost else ""
        )
        risk_text = render(
            risk_template,
            percent=_format_percent(risk),
            turns=turns,
        )
        note = self._composition_text(active_law, bill, reason)
        if bill is not None:
            note_color = C.WARNING
        elif reason:
            note_color = C.DANGER
        else:
            note_color = C.TEXT_DIM
        return {
            "key": law.key,
            "law": law,
            "mode": self.active_mode,
            "action": action,
            "badge": badge,
            "name": law.name,
            "summary": law.summary,
            "description": law.description,
            "effect_title": _SCREEN["effects_title"],
            "effect_text": law.effect_text,
            "cost_text": cost_text,
            "risk_text": risk_text,
            "note": note,
            "note_color": note_color,
            "enabled": not reason,
            "reason": reason,
            "button": button,
        }

    def _visible_entries(self) -> list[dict[str, object]]:
        """Карточки законов активного раздела для текущего режима."""

        state = self.state
        if state is None:
            return []
        laws = _CATALOG.laws_in_section(self.active_section)
        active = {law.law: law for law in state.active_laws}
        pending = {
            bill.law: bill
            for bill in state.law_bills
            if bill.kind == (
                "repeal" if self.active_mode == MODE_ACTIVE else "enact"
            )
        }
        entries: list[dict[str, object]] = []
        if self.active_mode == MODE_ACTIVE:
            for law in laws:
                active_law = active.get(law.key)
                if active_law is None:
                    continue
                entries.append(
                    self._card_data(law, active_law, pending.get(law.key))
                )
            return entries
        for law in laws:
            if law.key in active:
                continue
            entries.append(self._card_data(law, None, pending.get(law.key)))
        return entries

    # --------------------------------------------------------------- разметка

    def _card_button_rect(self, rect: pygame.Rect) -> pygame.Rect:
        return pygame.Rect(
            rect.right - CARD_PAD - self.action_width,
            rect.bottom - ACTION_BOTTOM_PAD - ACTION_H,
            self.action_width,
            ACTION_H,
        )

    def _layout(self) -> tuple[list[dict[str, object]], float]:
        """Размещает карточки активного списка с учётом прокрутки."""

        self._disable_action_buttons()
        entries = self._visible_entries()
        view = self.view_rect
        y = 0.0
        for entry in entries:
            rect = pygame.Rect(
                view.left,
                int(view.top + y - self.scroll),
                view.width,
                CARD_H,
            )
            button_rect = self._card_button_rect(rect)
            entry["rect"] = rect
            entry["button_rect"] = button_rect
            button: ui.Button = entry["button"]  # type: ignore[assignment]
            button.rect = button_rect
            button.enabled = bool(entry["enabled"])
            button.accent = True
            y += CARD_H + CARD_GAP
        total = max(0.0, y - CARD_GAP) if entries else 0.0
        self._content_height = total
        return entries, total

    def _max_scroll(self) -> float:
        _items, total = self._layout()
        return max(0.0, total - self.view_rect.height)

    def _scroll_track(self) -> pygame.Rect:
        return pygame.Rect(
            self.body_rect.right - 18,
            self.view_rect.top,
            4,
            self.view_rect.height,
        )

    def _scroll_track_hit(self) -> pygame.Rect:
        return self._scroll_track().inflate(12, 2)

    def _scroll_to_pos(self, y: int) -> None:
        track = self._scroll_track()
        max_scroll = self._max_scroll()
        if max_scroll <= 0 or track.height <= 0:
            self.scroll = 0.0
            return
        clamped = max(track.top, min(track.bottom, y))
        ratio = (clamped - track.top) / track.height
        self.scroll = max_scroll * ratio

    def _hit_card_button(
        self, pos: tuple[int, int]
    ) -> tuple[str, str] | None:
        """Определяет нажатую кнопку действия на видимой карточке."""

        if not self.view_rect.collidepoint(pos) or self.state is None:
            return None
        items, _total = self._layout()
        for item in items:
            rect: pygame.Rect = item["rect"]  # type: ignore[assignment]
            if not rect.colliderect(self.view_rect) or not rect.collidepoint(pos):
                continue
            button_rect: pygame.Rect = item["button_rect"]  # type: ignore[assignment]
            if button_rect.collidepoint(pos):
                return str(item["action"]), str(item["key"])
        return None
