"""Главное меню."""

from __future__ import annotations

import pygame

import game.config as C
from game.presentation import assets, ui
from game.screens.core.base import Screen
from game.world.nations import NATIONS


class MainMenuScreen(Screen):
    """Главное меню: новая игра, продолжение и выход."""

    show_chrome = False
    captures_text = False

    def __init__(self, app) -> None:
        super().__init__(app)
        x = 90
        width = 340
        self.buttons = [
            ui.Button(
                (x, 470, width, 50),
                "Новая игра",
                self._new_game,
                accent=True,
                font_size=19,
                icon=assets.ICON_FILES["new_game"],
            ),
            ui.Button(
                (x, 532, width, 50),
                "Продолжить",
                self._continue,
                font_size=19,
                icon=assets.ICON_FILES["continue"],
            ),
            ui.Button(
                (x, 594, width, 50),
                "Сохранения",
                self._saves,
                font_size=19,
                icon=assets.ICON_FILES["saves"],
            ),
            ui.Button(
                (x, 656, width, 50),
                "Выход",
                self._quit,
                font_size=19,
                icon=assets.ICON_FILES["exit"],
            ),
        ]
        self.has_save = False

    # ------------------------------------------------------------- действия

    def on_enter(self) -> None:
        self.has_save = self.app.has_saves()

    def _new_game(self) -> None:
        self.app.new_game()

    def _continue(self) -> None:
        ok, message = self.app.continue_game()
        if not ok:
            self.notify(message, error=True)

    def _saves(self) -> None:
        self.app.go("saves")

    def _quit(self) -> None:
        self.app.running = False

    def update(self, dt: float) -> None:
        self.buttons[1].enabled = self.app.state is not None or self.has_save

    def handle_event(self, event: pygame.event.Event) -> None:
        self.handle_buttons(event, self.buttons)

    # --------------------------------------------------------------- отрисовка

    def _draw_background(self, surface: pygame.Surface) -> None:
        surface.fill(C.BG)
        if not assets.draw_cover(
            surface,
            assets.WOOD_BACKGROUND,
            (0, 0, C.WIDTH, C.HEIGHT),
            tint=(40, 44, 56),
        ):
            for x in range(0, C.WIDTH, 64):
                pygame.draw.line(surface, (22, 25, 33), (x, 0), (x, C.HEIGHT))
            for y in range(0, C.HEIGHT, 64):
                pygame.draw.line(surface, (22, 25, 33), (0, y), (C.WIDTH, y))
        assets.overlay(surface, (0, 0, C.WIDTH, C.HEIGHT), (8, 10, 16, 96))
        assets.overlay(surface, (0, 0, 660, C.HEIGHT), (8, 10, 16, 90))
        pygame.draw.rect(surface, (12, 14, 19), (0, 0, C.WIDTH, 8))

    def _draw_key_art(self, surface: pygame.Surface) -> None:
        frame = pygame.Rect(818, 186, 344, 366)
        ui.draw_panel(surface, frame, C.PANEL, C.GOLD_DARK, radius=16, width=2)
        inner = frame.inflate(-18, -18)
        card = assets.draw_card(
            surface,
            assets.PARCHMENT_MAP,
            inner,
            radius=10,
            border=(146, 110, 64),
            border_width=2,
        )
        if not card:
            shield = pygame.Rect(frame.centerx - 100, frame.top + 91, 200, 240)
            ui.draw_placeholder(surface, self.app.fonts, shield, "ГЕРБ", C.GOLD, 30)
            return

        centerx = inner.centerx
        map_box = pygame.Rect(inner.left + 44, inner.top + 14, inner.width - 88, 104)
        ui.draw_scroll_or_placeholder(
            surface,
            self.app.fonts,
            "map.png",
            map_box,
            label="КАРТА",
            color=(96, 66, 38),
            font_size=16,
        )

        shield_box = pygame.Rect(centerx - 112, inner.top + 124, 224, 138)
        halo = pygame.Surface((210, 210), pygame.SRCALPHA)
        pygame.draw.circle(halo, (*C.GOLD, 58), (105, 105), 84)
        surface.blit(halo, halo.get_rect(center=shield_box.center))
        player = NATIONS.get("player")
        player_coat = player.coat if player is not None else ""
        player_icon = assets.nation_icon(
            "player", player.icon if player is not None else ""
        )
        player_sprite = assets.nation_sprite(
            "player", player.sprite if player is not None else ""
        ) or "shield_player"
        emblem_drawn = (
            assets.draw_coat_card(
                surface,
                "player",
                shield_box,
                radius=12,
                frame=(96, 66, 38),
                mat=(242, 226, 198),
                accent=C.GOLD,
                filename=player_coat,
            )
            is not None
        )
        if not emblem_drawn:
            emblem_drawn = (
                assets.draw_icon(
                    surface,
                    player_icon,
                    shield_box.inflate(-18, -18),
                    color=(96, 66, 38),
                )
                is not None
            )
        if not emblem_drawn and assets.draw_gui(surface, player_sprite, shield_box) is None:
            ui.draw_placeholder(
                surface,
                self.app.fonts,
                shield_box,
                "ГЕРБ",
                (96, 66, 38),
                24,
            )

        ui.draw_text(
            surface,
            "ИМПЕРИЯ 1923",
            self.app.fonts.get(20, bold=True),
            (72, 46, 26),
            (centerx, inner.top + 274),
            anchor="midtop",
        )
        ui.draw_text(
            surface,
            "Альтернативная Европа в огне войны",
            self.app.fonts.get(12),
            (112, 80, 48),
            (centerx, inner.top + 304),
            anchor="midtop",
        )
        pygame.draw.line(
            surface,
            (150, 114, 68),
            (inner.left + 48, inner.top + 330),
            (inner.right - 48, inner.top + 330),
            1,
        )

    def draw(self, surface: pygame.Surface) -> None:
        self._draw_background(surface)

        # Левая колонка с названием
        ui.draw_text(
            surface,
            "ИМПЕРИЯ",
            self.app.fonts.get(56, bold=True),
            C.GOLD,
            (90, 208),
        )
        ui.draw_text(
            surface,
            "1923",
            self.app.fonts.get(56, bold=True),
            C.TEXT,
            (90, 268),
        )
        pygame.draw.line(surface, C.GOLD_DARK, (92, 344), (420, 344), 2)
        ui.draw_text(
            surface,
            "гранд-стратегия · альтернативная Европа",
            self.app.fonts.get(15),
            C.TEXT_DIM,
            (92, 356),
        )
        intro = (
            "Ведите Империю сквозь войну: налоги, резервы, мана боевых "
            "магов и приказы штаба. Границы держав Европы — на вашей карте."
        )
        ui.draw_wrapped(
            surface,
            intro,
            self.app.fonts.get(15),
            C.TEXT_DIM,
            pygame.Rect(92, 388, 520, 72),
            line_gap=3,
        )

        for button in self.buttons:
            button.draw(surface, self.app.fonts)

        notice = self.current_notice()
        if notice:
            text, color = notice
            ui.draw_text(
                surface,
                ui.ellipsize(text, self.app.fonts.get(12), 520),
                self.app.fonts.get(12),
                color,
                (90, 720),
            )

        self._draw_key_art(surface)

        # Статус советника: FSM работает локально и не требует сети.
        ui.draw_text(
            surface,
            "Советник: FSM · сценарии из council.json",
            self.app.fonts.get(13),
            C.OK,
            (90, C.HEIGHT - 44),
        )
        ui.draw_text(
            surface,
            "F11 — полный экран · ESC — пауза · 1–9, 0, -, = — разделы",
            self.app.fonts.get(12),
            C.TEXT_FAINT,
            (C.WIDTH - 40, C.HEIGHT - 44),
            anchor="topright",
        )
        engine = "pygame-ce" if self.app.is_pygame_ce else "pygame"
        ui.draw_text(
            surface,
            f"v0.2 · Python + {engine}",
            self.app.fonts.get(12),
            C.TEXT_FAINT,
            (C.WIDTH - 40, C.HEIGHT - 26),
            anchor="topright",
        )
