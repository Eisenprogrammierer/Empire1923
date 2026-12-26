"""Приложение: игровой цикл, общий каркас интерфейса, меню паузы."""

from __future__ import annotations

import os
from collections.abc import Callable, Sequence

import pygame

import game.config as C
from game.campaign.saves import SAVE_PHASES, SaveError, SaveRepository
from game.campaign.state import GameState
from game.campaign.story import Slide, intro_slides, report_slides
from game.core.settings import SettingsStore
from game.presentation import assets, ui
from game.screens.command.magic import MagicScreen
from game.screens.command.military import MilitaryScreen
from game.screens.command.strategy import StrategyScreen
from game.screens.command.world import WorldScreen
from game.screens.core.main_menu import MainMenuScreen
from game.screens.core.map_screen import MapScreen
from game.screens.core.saves import SavesScreen
from game.screens.narrative.demography import DemographyScreen
from game.screens.narrative.story import StoryScreen
from game.screens.politics.council import CouncilScreen
from game.screens.politics.decisions import DecisionsScreen
from game.screens.politics.diplomacy import DiplomacyScreen
from game.screens.politics.laws import LawsScreen
from game.screens.politics.nations import NationsScreen
from game.screens.politics.support import PoliticsScreen
from game.screens.realm.army import ArmyScreen
from game.screens.realm.economy import EconomyScreen
from game.screens.realm.institutions import InstitutionsScreen
from game.screens.realm.projects import ProjectsScreen

# Горячие клавиши навигации берём из того же списка, что и подписи в меню.
_NAV_KEY_ALIASES = {"-": "K_MINUS", "=": "K_EQUALS", "P": "K_p"}
_NAV_KEYS = {
    getattr(pygame, _NAV_KEY_ALIASES.get(hotkey, f"K_{hotkey}")): name
    for name, _label, hotkey in C.NAV_ITEMS
}
_LAWS_KEY = pygame.K_l


class App:
    """Корень приложения: окно, игровой цикл и переходы между экранами."""

    def __init__(self) -> None:
        """Инициализирует pygame, хранилища и экраны."""

        # Плавное (линейное) масштабирование SCALED-окна. На экранах с
        # разрешением, отличным от 1280×800 (например, 1366×768), масштаб
        # «ближайшим соседом» теряет верхние строки мелких букв, и надписи
        # на первом экране выглядят срезанными сверху.
        os.environ.setdefault("SDL_RENDER_SCALE_QUALITY", "1")
        pygame.display.init()
        pygame.font.init()
        pygame.display.set_caption(C.TITLE)

        self.settings_store = SettingsStore()
        self.save_repository = SaveRepository()
        self.settings = self.settings_store.load()
        self.fullscreen = self.settings.fullscreen
        self.surface = self._create_display()
        self.is_pygame_ce = bool(getattr(pygame, "IS_CE", False))
        self.clock = pygame.time.Clock()
        self.fonts = ui.Fonts()
        self.running = True
        self.topbar_laws_button = ui.Button(
            (0, 0, 88, 30),
            C.LAWS_TOP_BAR_LABEL,
            self._open_laws,
            font_size=13,
            icon=C.LAWS_TOP_BAR_ICON,
        )

        self.state: GameState | None = None
        self.paused = False

        self.screens = {
            "menu": MainMenuScreen(self),
            "map": MapScreen(self),
            "economy": EconomyScreen(self),
            "army": ArmyScreen(self),
            "military": MilitaryScreen(self),
            "demography": DemographyScreen(self),
            "magic": MagicScreen(self),
            "council": CouncilScreen(self),
            "decisions": DecisionsScreen(self),
            "nations": NationsScreen(self),
            "world": WorldScreen(self),
            "diplomacy": DiplomacyScreen(self),
            "strategy": StrategyScreen(self),
            "institutions": InstitutionsScreen(self),
            "projects": ProjectsScreen(self),
            "politics": PoliticsScreen(self),
            "laws": LawsScreen(self),
            "saves": SavesScreen(self),
            "story": StoryScreen(self),
        }
        self.current = "menu"

        self._pause_panel = pygame.Rect(0, 0, 440, 420)
        self._pause_panel.center = (C.WIDTH // 2, C.HEIGHT // 2)
        self._build_pause_buttons()

    # --------------------------------------------------------------- каркас

    def content_rect(self) -> pygame.Rect:
        """Рабочая область окна без верхней панели и бокового меню."""

        top = C.TOPBAR_H + C.MARGIN
        return pygame.Rect(
            C.NAV_W + C.MARGIN,
            top,
            C.WIDTH - C.NAV_W - 2 * C.MARGIN,
            C.HEIGHT - top - C.MARGIN,
        )

    def _create_display(self, *, strict: bool = False) -> pygame.Surface:
        flags = pygame.SCALED
        if self.fullscreen:
            flags |= pygame.FULLSCREEN
        try:
            return pygame.display.set_mode((C.WIDTH, C.HEIGHT), flags)
        except pygame.error:
            if strict:
                raise
            self.fullscreen = False
            return pygame.display.set_mode((C.WIDTH, C.HEIGHT))

    def set_fullscreen(self, value: bool) -> bool:
        """Переключает режим и запоминает его. Возвращает фактическое значение."""

        previous = self.fullscreen
        self.fullscreen = bool(value)
        try:
            self.surface = self._create_display(strict=True)
        except pygame.error:
            self.fullscreen = previous
            self.surface = self._create_display()
        self.settings.fullscreen = self.fullscreen
        self.settings_store.save(self.settings)
        return self.fullscreen

    def toggle_fullscreen(self) -> bool:
        """Переключает полноэкранный режим и возвращает новое состояние."""

        return self.set_fullscreen(not self.fullscreen)

    def _build_pause_buttons(self) -> None:
        panel = self._pause_panel
        x = panel.left + 40
        width = panel.width - 80
        y = panel.top + 96
        self.pause_buttons = [
            ui.Button(
                (x, y, width, 46),
                "Продолжить",
                self._resume,
                accent=True,
                icon=assets.ICON_FILES["continue"],
            ),
            ui.Button(
                (x, y + 60, width, 46),
                "Сохранения",
                self._to_saves,
                icon=assets.ICON_FILES["saves"],
            ),
            ui.Button(
                (x, y + 120, width, 46),
                "В главное меню",
                self._to_menu,
                icon=assets.ICON_FILES["exit"],
            ),
            ui.Button(
                (x, y + 180, width, 46),
                "Выход из игры",
                self._quit,
                icon="delapouite/exit-door",
            ),
        ]

    # ------------------------------------------------------------ переходы

    def go(self, name: str) -> None:
        """Переключает экран, соблюдая блокировку до старта партии."""

        if name not in self.screens:
            return
        if name not in ("menu", "saves") and self.state is None:
            return
        self.current = name
        self.paused = False
        self.screens[name].on_enter()

    def new_game(self) -> None:
        """Создаёт партию, сбрасывает экраны и запускает пролог."""

        self.state = GameState()
        self.paused = False
        for screen in self.screens.values():
            screen.on_new_game()
        self.show_story(
            intro_slides(self.state),
            self._after_intro,
            heading="Империя 1923 · пролог",
        )

    # ------------------------------------------------------------- слайды

    def show_story(
        self,
        slides: Sequence[Slide],
        on_complete: Callable[[], None] | None = None,
        *,
        heading: str = "",
    ) -> None:
        """Показывает слайды и вызывает ``on_complete`` после последнего."""

        self.screens["story"].start(list(slides), on_complete, heading=heading)
        self.go("story")

    def _after_intro(self) -> None:
        self.show_turn_reports()

    def show_turn_reports(self) -> None:
        """Собирает доклады текущего хода и открывает экран слайдов."""

        if self.state is None:
            return
        self.show_story(
            report_slides(self.state),
            self._after_reports,
            heading=f"Ход {self.state.turn} · {self.state.date_label}",
        )

    def _after_reports(self) -> None:
        self._try_autosave()
        self.go("map")

    def end_turn(self) -> None:
        """Завершает ход, делает автосохранение и показывает доклады."""

        if self.state is None:
            return
        self.state.end_turn()
        self._try_autosave()
        self.show_turn_reports()

    # ---------------------------------------------------------- сохранения

    def _save_phase(self) -> str:
        return self.current if self.current in SAVE_PHASES else "map"

    def _try_autosave(self) -> None:
        if self.state is None:
            return
        try:
            self.save_repository.autosave(self.state, phase=self._save_phase())
        except SaveError as exc:
            print(f"[saves] автосохранение не удалось: {exc}")

    def save_slot(self, slot: str) -> tuple[bool, str]:
        """Сохраняет текущую партию и возвращает ``(успех, сообщение)``."""

        if self.state is None:
            return False, "Нет активной партии — сохранять нечего."
        try:
            info = self.save_repository.save(
                self.state, slot, phase=self._save_phase()
            )
        except SaveError as exc:
            return False, str(exc)
        return True, f"Сохранено: {info.slot_label}, ход {info.turn}."

    def load_slot(self, slot: str) -> tuple[bool, str]:
        """Загружает слот и восстанавливает его экран и фазу."""

        try:
            loaded = self.save_repository.load(slot)
        except SaveError as exc:
            return False, str(exc)
        self.state = loaded.state
        self.paused = False
        for screen in self.screens.values():
            screen.on_new_game()
        target = loaded.phase if loaded.phase in SAVE_PHASES else "map"
        self.go(target)
        return True, f"Загружено: {loaded.info.title}, ход {loaded.info.turn}."

    def continue_game(self) -> tuple[bool, str]:
        """Продолжает текущую партию или загружает самый свежий слот."""

        if self.state is not None:
            self.go("map")
            return True, ""
        info = self.save_repository.latest()
        if info is None:
            return False, "Сохранений пока нет."
        return self.load_slot(info.slot)

    def has_saves(self) -> bool:
        """Есть ли хотя бы один корректный слот для «Продолжить»."""

        return self.save_repository.latest() is not None

    # ------------------------------------------------------------- действия

    def _resume(self) -> None:
        self.paused = False

    def _to_saves(self) -> None:
        self.paused = False
        self.go("saves")

    def _to_menu(self) -> None:
        self._try_autosave()
        self.paused = False
        self.go("menu")

    def _quit(self) -> None:
        self._try_autosave()
        self.running = False

    # ------------------------------------------------------------- события

    def _handle_events(self) -> None:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
                return

            if event.type == pygame.KEYDOWN and event.key == pygame.K_F11:
                self.toggle_fullscreen()
                continue

            if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                screen = self.screens[self.current]
                handler = getattr(screen, "handle_escape", None)
                if handler is not None and handler():
                    continue
                if self.current == "menu":
                    continue
                if self.state is None:
                    self.go("menu")
                    continue
                if self.current == "story":
                    continue
                self.paused = not self.paused
                continue

            if self.paused:
                for button in self.pause_buttons:
                    button.handle_event(event)
                continue

            screen = self.screens[self.current]

            # Верхняя панель и навигация — раньше экрана и только там,
            # где они действительно нарисованы (не на полноэкранных слайдах).
            if (
                screen.show_chrome
                and event.type == pygame.MOUSEBUTTONDOWN
                and event.button == 1
                and self._handle_global_click(event.pos)
            ):
                continue

            if (
                screen.show_chrome
                and event.type == pygame.KEYDOWN
                and not screen.captures_text
            ):
                nav_key = self._nav_key(event.key)
                if nav_key is not None:
                    if self.state is not None:
                        self.go(nav_key)
                    continue
            screen.handle_event(event)

    @staticmethod
    def _nav_key(key: int) -> str | None:
        if key == _LAWS_KEY:
            return "laws"
        return _NAV_KEYS.get(key)

    def _open_laws(self) -> None:
        """Открывает экран имперских законов при наличии партии."""

        if self.state is not None:
            self.go("laws")

    def _topbar_laws_rect(self) -> pygame.Rect:
        """Рамка плитки законов слева от чипов ресурсов верхней панели."""

        chips = self._metric_chips()
        width = ui.Button.required_width(
            C.LAWS_TOP_BAR_LABEL,
            self.fonts,
            font_size=13,
            accent=True,
            icon=C.LAWS_TOP_BAR_ICON,
            height=30,
        )
        width = max(88, width)
        right = (
            chips[0][1].left - 10
            if chips
            else C.WIDTH - C.MARGIN
        )
        return pygame.Rect(
            right - width,
            (C.TOPBAR_H - 30) // 2,
            width,
            30,
        )

    def _sync_topbar_laws_button(self) -> ui.Button:
        """Синхронизирует плитку законов с состоянием и текущим экраном."""

        button = self.topbar_laws_button
        button.rect = self._topbar_laws_rect()
        button.enabled = self.state is not None
        button.accent = self.current == "laws"
        return button

    def _handle_global_click(self, pos: tuple[int, int]) -> bool:
        laws_button = self._sync_topbar_laws_button()
        if laws_button.rect.collidepoint(pos):
            self._open_laws()
            return True
        for kind, rect, *_ in self._metric_chips():
            if rect.collidepoint(pos):
                target = {
                    "money": "economy",
                    "mana": "magic",
                    "manpower": "demography",
                }.get(kind)
                if target:
                    if target == "demography":
                        screen = self.screens["demography"]
                        screen.return_to = (
                            self.current
                            if self.current
                            not in ("demography", "menu", "saves")
                            else "map"
                        )
                    self.go(target)
                return True
        for key, rect in self._nav_item_rects():
            if rect.collidepoint(pos):
                if self.state is not None or key == "saves":
                    self.go(key)
                return True
        return False

    # -------------------------------------------------------------- обновл.

    def _update(self, dt: float) -> None:
        self.screens[self.current].update(dt)

    # --------------------------------------------------------------- отрисовка

    def _metric_chips(self) -> list[tuple[str, pygame.Rect, str, tuple[int, int, int], str]]:
        if self.state is None:
            return []
        entries = (
            ("money", "З", ui.format_number(self.state.metrics.money), C.MONEY),
            ("mana", "М", ui.format_number(self.state.metrics.mana), C.MANA),
            (
                "manpower",
                "Л",
                ui.format_number(self.state.metrics.total_manpower),
                C.MANPOWER,
            ),
        )
        font = self.fonts.get(16, bold=True)
        icon = 20
        gap = 7
        pad = 10
        spacing = 10
        x = C.WIDTH - C.MARGIN
        chips: list[tuple[str, pygame.Rect, str, tuple[int, int, int], str]] = []
        for kind, letter, text, color in reversed(entries):
            width = pad * 2 + icon + gap + font.size(text)[0]
            rect = pygame.Rect(x - width, (C.TOPBAR_H - 30) // 2, width, 30)
            chips.append((kind, rect, letter, color, text))
            x -= width + spacing
        return list(reversed(chips))

    def _nav_item_rects(self) -> list[tuple[str, pygame.Rect]]:
        rects: list[tuple[str, pygame.Rect]] = []
        top = C.TOPBAR_H + C.MARGIN
        gap = 5
        available = C.HEIGHT - top - 72
        count = max(1, len(C.NAV_ITEMS))
        height = min(
            46,
            max(34, (available - gap * (count - 1)) // count),
        )
        y = top
        for key, _label, _hotkey in C.NAV_ITEMS:
            rects.append(
                (key, pygame.Rect(12, y, C.NAV_W - 24, height))
            )
            y += height + gap
        return rects

    def _draw_topbar(self, surface: pygame.Surface) -> None:
        bar = pygame.Rect(0, 0, C.WIDTH, C.TOPBAR_H)
        if not assets.draw_cover(
            surface, assets.WOOD_BACKGROUND, bar, tint=(72, 74, 88)
        ):
            pygame.draw.rect(surface, C.PANEL, bar)
        assets.overlay(surface, bar, (14, 16, 22, 70))
        pygame.draw.line(surface, C.BORDER, (0, C.TOPBAR_H - 1), (C.WIDTH, C.TOPBAR_H - 1))

        title_font = self.fonts.get(19, bold=True)
        title_x = C.MARGIN
        emblem = assets.draw_icon(
            surface,
            "skoll/balkenkreuz",
            pygame.Rect(C.MARGIN, 10, 30, 30),
            color=C.GOLD,
        )
        if emblem is not None:
            title_x = emblem.right + 10
        ui.draw_text(
            surface,
            "ИМПЕРИЯ 1923",
            title_font,
            C.GOLD,
            (title_x, 7),
        )
        subtitle = "гранд-стратегия · прототип"
        if self.state is not None:
            subtitle = f"Ход {self.state.turn} · {self.state.date_label}"
        ui.draw_text(
            surface,
            subtitle,
            self.fonts.get(13),
            C.TEXT_DIM,
            (title_x, 30),
        )

        chips = self._metric_chips()
        for kind, rect, letter, color, text in chips:
            ui.draw_panel(surface, rect, C.PANEL_ALT, C.BORDER, radius=8)
            icon_rect = pygame.Rect(rect.left + 10, rect.centery - 10, 20, 20)
            drawn = assets.draw_icon(
                surface,
                assets.RESOURCE_ICONS.get(kind, ""),
                icon_rect,
                color=color,
            )
            if drawn is None:
                pygame.draw.rect(surface, color, icon_rect, border_radius=5)
                icon_font = self.fonts.get(12, bold=True)
                render = icon_font.render(letter, True, (20, 22, 28))
                surface.blit(render, render.get_rect(center=icon_rect.center))
            ui.draw_text(
                surface,
                text,
                self.fonts.get(16, bold=True),
                C.TEXT,
                (icon_rect.right + 7, rect.centery),
                anchor="midleft",
            )
        self._sync_topbar_laws_button().draw(surface, self.fonts)

    def _draw_nav(self, surface: pygame.Surface) -> None:
        panel = pygame.Rect(0, C.TOPBAR_H, C.NAV_W, C.HEIGHT - C.TOPBAR_H)
        if not assets.draw_cover(
            surface, assets.WOOD_BACKGROUND, panel, tint=(48, 52, 64)
        ):
            pygame.draw.rect(surface, C.BG_LIGHT, panel)
        assets.overlay(surface, panel, (12, 14, 20, 85))
        pygame.draw.line(
            surface, C.BORDER, (C.NAV_W - 1, C.TOPBAR_H), (C.NAV_W - 1, C.HEIGHT)
        )
        mouse = pygame.mouse.get_pos()
        for (key, rect), (_item_key, label, hotkey) in zip(
            self._nav_item_rects(), C.NAV_ITEMS
        ):
            active = key == self.current
            hover = rect.collidepoint(mouse) and self.state is not None
            if active:
                if not assets.draw_button(
                    surface, rect, accent=True, hovered=False, enabled=True
                ):
                    ui.draw_panel(surface, rect, C.PANEL_ALT, C.GOLD_DARK, radius=8)
                    pygame.draw.rect(
                        surface,
                        C.GOLD,
                        pygame.Rect(rect.left, rect.top + 8, 3, rect.height - 16),
                        border_radius=2,
                    )
            elif hover:
                ui.draw_panel(surface, rect, C.PANEL, C.BORDER, radius=8)
            elif assets.exists(assets.WOOD_BACKGROUND):
                assets.overlay(surface, rect, (16, 18, 26, 40), radius=8)
            icon_rect = None
            icon_name = assets.NAV_ICONS.get(key)
            if icon_name:
                icon_box = pygame.Rect(rect.left + 10, rect.centery - 10, 20, 20)
                icon_rect = assets.draw_icon(
                    surface,
                    icon_name,
                    icon_box,
                    color=C.GOLD if active else (C.TEXT if hover else C.TEXT_DIM),
                )
            label_x = icon_rect.right + 8 if icon_rect is not None else rect.left + 16
            ui.draw_text(
                surface,
                label,
                self.fonts.get(16 if icon_rect is not None else 17, bold=active),
                C.TEXT if (active or hover) else C.TEXT_DIM,
                (label_x, rect.centery),
                anchor="midleft",
            )
            ui.draw_text(
                surface,
                hotkey,
                self.fonts.get(12, bold=True),
                C.GOLD if active else C.TEXT_FAINT,
                (rect.right - 12, rect.centery),
                anchor="midright",
            )

        ui.draw_text(
            surface,
            "1–9, 0, -, =, P — разделы",
            self.fonts.get(11),
            C.TEXT_FAINT,
            (C.NAV_W // 2, C.HEIGHT - 54),
            anchor="center",
        )
        ui.draw_text(
            surface,
            "ESC — пауза",
            self.fonts.get(11),
            C.TEXT_FAINT,
            (C.NAV_W // 2, C.HEIGHT - 38),
            anchor="center",
        )
        ui.draw_text(
            surface,
            "F11 — экран",
            self.fonts.get(11),
            C.TEXT_FAINT,
            (C.NAV_W // 2, C.HEIGHT - 22),
            anchor="center",
        )

    def _draw_pause(self, surface: pygame.Surface) -> None:
        overlay = pygame.Surface((C.WIDTH, C.HEIGHT), pygame.SRCALPHA)
        overlay.fill((6, 8, 12, 205))
        surface.blit(overlay, (0, 0))

        panel = self._pause_panel
        ui.draw_panel(surface, panel, C.PANEL, C.BORDER_STRONG, radius=14)
        ui.draw_text(
            surface,
            "ПАУЗА",
            self.fonts.get(28, bold=True),
            C.GOLD,
            (panel.centerx, panel.top + 34),
            anchor="center",
        )
        if self.state is not None:
            info = (
                f"Ход {self.state.turn} · {self.state.date_label} · "
                f"казна {ui.format_number(self.state.metrics.money)}"
            )
            ui.draw_text(
                surface,
                info,
                self.fonts.get(13),
                C.TEXT_DIM,
                (panel.centerx, panel.top + 64),
                anchor="center",
            )
        for button in self.pause_buttons:
            button.draw(surface, self.fonts)
        ui.draw_text(
            surface,
            "ESC — вернуться в игру · F11 — полный экран",
            self.fonts.get(12),
            C.TEXT_FAINT,
            (panel.centerx, panel.bottom - 22),
            anchor="center",
        )

    def _draw(self) -> None:
        self.surface.fill(C.BG)
        if not assets.draw_cover(
            self.surface,
            assets.WOOD_BACKGROUND,
            (0, 0, C.WIDTH, C.HEIGHT),
            tint=(44, 48, 60),
        ):
            pass
        assets.overlay(self.surface, (0, 0, C.WIDTH, C.HEIGHT), (10, 12, 18, 90))
        screen = self.screens[self.current]
        if screen.show_chrome:
            self._draw_topbar(self.surface)
            self._draw_nav(self.surface)
        screen.draw(self.surface)
        if self.paused:
            self._draw_pause(self.surface)
        pygame.display.flip()

    # ------------------------------------------------------------------ цикл

    def run(self) -> None:
        """Главный цикл; ресурсы освобождаются даже при исключении."""

        try:
            while self.running:
                dt = self.clock.tick(C.FPS) / 1000.0
                self._handle_events()
                if not self.running:
                    break
                self._update(dt)
                self._draw()
        finally:
            pygame.quit()
