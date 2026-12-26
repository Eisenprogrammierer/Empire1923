"""Экран сохранений: автослот и три ручных слота."""

from __future__ import annotations

import pygame

import game.config as C
from game.campaign.saves import (
    ALL_SLOTS,
    AUTO_SLOT,
    MANUAL_SLOTS,
    SLOT_LABELS,
    SaveError,
    SaveInfo,
)
from game.core.storage import saves_dir
from game.presentation import assets, ui
from game.screens.core.base import Screen

SLOT_H = 96
SLOT_GAP = 12


class SavesScreen(Screen):
    """Слоты сохранений: загрузка, запись и удаление."""

    title = "Сохранения"

    def __init__(self, app) -> None:
        super().__init__(app)
        content = self.content_rect()
        self.rows_top = content.top + 92
        self.back_btn = ui.Button(
            (content.right - 200, content.bottom - 58, 184, 44),
            "Назад",
            self._back,
            font_size=15,
            icon="delapouite/stairs",
        )
        self.saves: dict[str, SaveInfo | None] = {}

    @property
    def show_chrome(self) -> bool:
        """Скрывает общий каркас, пока партии ещё нет."""

        return self.app.state is not None

    # --------------------------------------------------------------- данные

    def refresh(self) -> None:
        """Перечитывает описания всех слотов из хранилища."""

        self.saves = {}
        for slot in ALL_SLOTS:
            try:
                self.saves[slot] = self.app.save_repository.get(slot)
            except SaveError:
                self.saves[slot] = None

    def on_enter(self) -> None:
        self.refresh()

    def on_new_game(self) -> None:
        self.refresh()

    def _back(self) -> None:
        self.app.go("map" if self.state is not None else "menu")

    # --------------------------------------------------------------- разметка

    def _row_rect(self, index: int) -> pygame.Rect:
        content = self.content_rect()
        return pygame.Rect(
            content.left + 16,
            self.rows_top + index * (SLOT_H + SLOT_GAP),
            content.width - 32,
            SLOT_H,
        )

    def _actions(self, slot: str, row: pygame.Rect) -> list[tuple[str, str, pygame.Rect]]:
        info = self.saves.get(slot)
        actions: list[tuple[str, str, pygame.Rect]] = []
        right = row.right - 14
        if self.state is not None and slot in MANUAL_SLOTS:
            actions.append(("save", "Сохранить", pygame.Rect(right - 440, row.centery - 18, 132, 36)))
        if info is not None or self.app.save_repository.path(slot).exists():
            actions.append(("load", "Загрузить", pygame.Rect(right - 296, row.centery - 18, 132, 36)))
            actions.append(("delete", "×", pygame.Rect(right - 152, row.centery - 18, 40, 36)))
        return actions

    # --------------------------------------------------------------- события

    def handle_event(self, event: pygame.event.Event) -> None:
        if self.handle_buttons(event, (self.back_btn,)):
            return
        if event.type != pygame.MOUSEBUTTONDOWN or event.button != 1:
            return
        for index, slot in enumerate(ALL_SLOTS):
            row = self._row_rect(index)
            if not row.collidepoint(event.pos):
                continue
            for action, _label, rect in self._actions(slot, row):
                if not rect.collidepoint(event.pos):
                    continue
                if action == "save":
                    self._save(slot)
                elif action == "load":
                    self._load(slot)
                else:
                    self._delete(slot)
                return

    def _save(self, slot: str) -> None:
        ok, message = self.app.save_slot(slot)
        self.notify(message, error=not ok)
        self.refresh()

    def _load(self, slot: str) -> None:
        ok, message = self.app.load_slot(slot)
        if not ok:
            self.notify(message, error=True)
            self.refresh()

    def _delete(self, slot: str) -> None:
        try:
            removed = self.app.save_repository.delete(slot)
        except SaveError as exc:
            self.notify(str(exc), error=True)
            return
        if removed:
            self.notify(f"Слот «{SLOT_LABELS.get(slot, slot)}» очищен.")
        self.refresh()

    # --------------------------------------------------------------- обновл.

    def update(self, dt: float) -> None:
        self.back_btn.enabled = True

    # -------------------------------------------------------------- отрисовка

    def _draw_row(self, surface: pygame.Surface, index: int, slot: str) -> None:
        row = self._row_rect(index)
        info = self.saves.get(slot)
        hovered = row.collidepoint(pygame.mouse.get_pos())
        ui.draw_panel(
            surface,
            row,
            C.PANEL_ALT if hovered else C.PANEL,
            C.BORDER_STRONG if info is not None else C.BORDER,
            radius=9,
        )

        x = row.left + 16
        slot_icon = "lorc/clockwork" if slot == AUTO_SLOT else "delapouite/stockpiles"
        slot_color = C.GOLD if slot == AUTO_SLOT else C.TEXT_DIM
        icon_rect = assets.draw_icon(
            surface,
            slot_icon,
            pygame.Rect(row.left + 14, row.top + 12, 18, 18),
            color=slot_color,
        )
        if icon_rect is not None:
            x = icon_rect.right + 8
        ui.draw_text(
            surface,
            SLOT_LABELS.get(slot, slot),
            self.app.fonts.get(16, bold=True),
            C.GOLD if slot == AUTO_SLOT else C.TEXT,
            (x, row.top + 12),
        )
        if info is None:
            broken = self.app.save_repository.path(slot).exists()
            ui.draw_text(
                surface,
                (
                    "Файл повреждён или несовместим — можно удалить или перезаписать."
                    if broken
                    else "Пусто. Сохранение появится после записи."
                ),
                self.app.fonts.get(12),
                C.DANGER if broken else C.TEXT_FAINT,
                (x, row.top + 42),
            )
            return
        ui.draw_text(
            surface,
            ui.ellipsize(
                f"{info.title} · ход {info.turn} · {info.date_label}",
                self.app.fonts.get(12, bold=True),
                row.width - 500,
            ),
            self.app.fonts.get(12, bold=True),
            C.TEXT,
            (x, row.top + 40),
        )
        ui.draw_text(
            surface,
            f"казна {ui.format_number(info.money)} · {info.saved_at_label}",
            self.app.fonts.get(11),
            C.TEXT_DIM,
            (x, row.top + 62),
        )

        for action, label, rect in self._actions(slot, row):
            hover = rect.collidepoint(pygame.mouse.get_pos())
            if action == "delete":
                fill = (64, 34, 38) if hover else C.PANEL
                border = C.DANGER
                color = C.DANGER
                font = self.app.fonts.get(17, bold=True)
            elif action == "load":
                fill = C.PANEL_HOVER if hover else C.PANEL_ALT
                border = C.GOLD_DARK
                color = C.TEXT
                font = self.app.fonts.get(12, bold=True)
            else:
                fill = C.GOLD if hover else (52, 58, 40)
                border = C.GOLD
                color = (28, 24, 16) if hover else C.GOLD
                font = self.app.fonts.get(12, bold=True)
            ui.draw_panel(surface, rect, fill, border, radius=7)
            icon_name = {
                "save": "lorc/clockwork",
                "load": "delapouite/stairs",
            }.get(action)
            icon_rect = None
            if icon_name and action != "delete":
                icon_rect = assets.draw_icon(
                    surface,
                    icon_name,
                    pygame.Rect(rect.left + 10, rect.centery - 8, 16, 16),
                    color=color,
                )
            if icon_rect is not None:
                label_rect = pygame.Rect(
                    icon_rect.right + 2,
                    rect.top,
                    rect.right - icon_rect.right - 8,
                    rect.height,
                )
                ui.draw_text(surface, label, font, color, label_rect.center, anchor="center")
            else:
                ui.draw_text(surface, label, font, color, rect.center, anchor="center")

    def draw(self, surface: pygame.Surface) -> None:
        content = self.content_rect()
        ui.draw_panel(surface, content, C.PANEL, C.BORDER, radius=10)
        ui.SectionTitle.draw(
            surface,
            self.app.fonts,
            (content.left + 16, content.top + 16),
            "Сохранения",
            content.width - 32,
            font_size=17,
            icon="lorc/clockwork",
        )
        ui.draw_text(
            surface,
            "Автосохранение пишется в конце каждого хода. Ручные слоты можно "
            "перезаписывать.",
            self.app.fonts.get(12),
            C.TEXT_DIM,
            (content.left + 16, content.top + 44),
        )
        ui.draw_text(
            surface,
            ui.ellipsize(str(saves_dir()), self.app.fonts.get(10), content.width - 32),
            self.app.fonts.get(10),
            C.TEXT_FAINT,
            (content.right - 16, content.top + 44),
            anchor="topright",
        )

        for index, slot in enumerate(ALL_SLOTS):
            self._draw_row(surface, index, slot)

        notice = self.current_notice()
        if notice:
            text, color = notice
            ui.draw_wrapped(
                surface,
                text,
                self.app.fonts.get(12),
                color,
                pygame.Rect(content.left + 16, content.bottom - 100, 560, 32),
                line_gap=2,
            )

        self.back_btn.draw(surface, self.app.fonts)
        ui.draw_text(
            surface,
            "F11 — полный экран",
            self.app.fonts.get(10),
            C.TEXT_FAINT,
            (content.left + 16, content.bottom - 34),
        )
