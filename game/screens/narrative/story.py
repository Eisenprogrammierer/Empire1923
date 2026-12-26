"""Полноэкранные слайды: пролог и доклады хода.

Экран ничего не знает о сценарии: он получает готовый список ``Slide`` и
вызывает ``on_complete`` после последнего слайда (или «Пропустить»).
"""

from __future__ import annotations

from collections.abc import Callable, Sequence

import pygame

import game.config as C
from game.campaign.story import COUNCIL_COATS, Slide
from game.presentation import assets, ui
from game.screens.core.base import Screen
from game.world.nations import FOREIGN_NATION_KEYS, NATIONS

ACCENTS = {
    "gold": C.GOLD,
    "mana": C.MANA,
    "danger": C.DANGER,
    "ok": C.OK,
    "dim": C.TEXT_DIM,
}

NEIGHBOUR_COATS = tuple(FOREIGN_NATION_KEYS)


class StoryScreen(Screen):
    """Полноэкранные слайды пролога и докладов хода."""

    show_chrome = False
    captures_text = False

    def __init__(self, app) -> None:
        super().__init__(app)
        self.slides: list[Slide] = []
        self.index = 0
        self.heading = ""
        self.on_complete = None
        self._finished = False

        self.prev_btn = ui.Button(
            (56, 716, 170, 46),
            "Назад",
            self._prev,
            font_size=16,
            icon="delapouite/stairs",
        )
        self.skip_btn = ui.Button(
            (242, 716, 190, 46),
            "Пропустить",
            self.finish,
            font_size=16,
            icon="delapouite/tower-flag",
        )
        self.next_btn = ui.Button(
            (C.WIDTH - 56 - 260, 716, 260, 46),
            "Далее",
            self._next,
            accent=True,
            font_size=18,
            icon="delapouite/tower-flag",
        )

    # ------------------------------------------------------------- управление

    def start(
        self,
        slides: Sequence[Slide],
        on_complete: Callable[[], None] | None = None,
        *,
        heading: str = "",
    ) -> None:
        """Запускает показ слайдов с нуля и задаёт колбэк завершения."""

        self.slides = list(slides)
        self.index = 0
        self.heading = heading
        self.on_complete = on_complete
        self._finished = False
        self._sync_buttons()

    def _sync_buttons(self) -> None:
        last = self.index >= max(0, len(self.slides) - 1)
        self.next_btn.label = "Продолжить" if last else "Далее"
        self.prev_btn.enabled = self.index > 0
        self.skip_btn.enabled = bool(self.slides) and not last

    def _next(self) -> None:
        if not self.slides:
            self.finish()
            return
        if self.index >= len(self.slides) - 1:
            self.finish()
            return
        self.index += 1
        self._sync_buttons()

    def _prev(self) -> None:
        if self.index > 0:
            self.index -= 1
            self._sync_buttons()

    def finish(self) -> None:
        """Завершает показ и однократно вызывает ``on_complete``."""

        if self._finished:
            return
        self._finished = True
        callback = self.on_complete
        self.on_complete = None
        if callback is not None:
            callback()

    # Escape на слайдах означает «пропустить», а не паузу.
    def handle_escape(self) -> bool:
        """Escape на слайдах означает «пропустить», а не паузу."""

        self.finish()
        return True

    def handle_event(self, event: pygame.event.Event) -> None:
        if self.handle_buttons(event, (self.prev_btn, self.skip_btn, self.next_btn)):
            return
        if event.type != pygame.KEYDOWN:
            return
        if event.key in (pygame.K_RIGHT, pygame.K_SPACE, pygame.K_RETURN, pygame.K_PAGEDOWN):
            self._next()
        elif event.key in (pygame.K_LEFT, pygame.K_PAGEUP, pygame.K_BACKSPACE):
            self._prev()

    def update(self, dt: float) -> None:
        self._sync_buttons()

    # --------------------------------------------------------------- отрисовка

    def _draw_background(self, surface: pygame.Surface) -> None:
        surface.fill(C.BG)
        if not assets.draw_cover(
            surface,
            assets.WOOD_BACKGROUND,
            (0, 0, C.WIDTH, C.HEIGHT),
            tint=(34, 38, 50),
        ):
            for x in range(0, C.WIDTH, 80):
                pygame.draw.line(surface, (21, 24, 32), (x, 0), (x, C.HEIGHT))
            for y in range(0, C.HEIGHT, 80):
                pygame.draw.line(surface, (21, 24, 32), (0, y), (C.WIDTH, y))
        assets.overlay(surface, (0, 0, C.WIDTH, C.HEIGHT), (6, 8, 13, 110))
        pygame.draw.rect(surface, (11, 13, 18), (0, 0, C.WIDTH, 8))
        pygame.draw.rect(surface, (11, 13, 18), (0, C.HEIGHT - 8, C.WIDTH, 8))

    @staticmethod
    def _coat_icon(key: str) -> tuple[str, str]:
        """Пара «герб державы» + запасной GUI-щит для иллюстрации."""

        nation = NATIONS.get(key)
        sprite = assets.nation_sprite(
            key, nation.sprite if nation is not None else ""
        ) or "shield_player"
        return (f"coat:{key}", sprite)

    def _rival_key(self, slide: Slide) -> str:
        """Находит державу, о которой говорит тревога, по названию в тексте."""

        for key in FOREIGN_NATION_KEYS:
            nation = NATIONS.get(key)
            if nation is not None and (
                nation.name in slide.title or nation.name in slide.text
            ):
                return key
        return ""

    def _art_theme(
        self, slide: Slide
    ) -> tuple[str, tuple[tuple[str, str], ...], tuple[str, str]]:
        treasury = (
            ("delapouite/stockpiles", "coin1"),
            ("delapouite/bank", "coin2"),
            ("lorc/clockwork", "coin3"),
        )
        arcane = (
            ("sbed/tesla", "rune_a"),
            ("caro-asercion/orrery", "rune_b"),
            ("lorc/magic-gate", "rune_c"),
            ("lorc/radar-sweep", "rune_d"),
        )
        council = tuple(self._coat_icon(key) for key in COUNCIL_COATS)
        neighbours = tuple(self._coat_icon(key) for key in NEIGHBOUR_COATS)
        army = (
            ("skoll/lee-enfield", "unit_infantry"),
            ("delapouite/knight-banner", "unit_cavalry"),
            ("quoting/field-gun", "unit_artillery"),
            ("sbed/tesla", "unit_mages"),
        )
        key = slide.key
        if any(token in key for token in ("treasury", "taxes", "legacy")):
            return (
                "letter.png",
                treasury,
                ("hills", "oak"),
            )
        if any(token in key for token in ("magic", "mana")):
            return (
                "parchment2.png",
                arcane,
                ("lake_small", "pines"),
            )
        if any(token in key for token in ("neighbor", "rival")):
            if key == "alarm_rival":
                rival = self._rival_key(slide)
                if rival:
                    return (
                        "map.png",
                        (self._coat_icon("player"), self._coat_icon(rival)),
                        ("mountain_range", "pines"),
                    )
            return (
                "map.png",
                neighbours,
                ("mountain_range", "pines"),
            )
        if any(token in key for token in ("council", "advice", "court", "chronicle")):
            return (
                "parchment.png",
                council,
                ("hills_low",),
            )
        if "army" in key:
            return (
                "map.png",
                army,
                ("mountain_range", "pines"),
            )
        return (
            "map.png",
            council,
            ("mountain_range", "pines"),
        )

    def _draw_caption(
        self,
        surface: pygame.Surface,
        inner: pygame.Rect,
        slide: Slide,
        accent: tuple[int, int, int],
    ) -> None:
        cap = pygame.Rect(inner.left + 26, inner.bottom - 58, inner.width - 52, 36)
        pygame.draw.rect(surface, (54, 37, 24), cap, border_radius=9)
        pygame.draw.rect(surface, accent, cap, width=1, border_radius=9)
        label = ui.ellipsize(slide.art, self.app.fonts.get(14, bold=True), cap.width - 20)
        ui.draw_text(
            surface,
            label,
            self.app.fonts.get(14, bold=True),
            (246, 228, 190),
            cap.center,
            anchor="center",
        )

    def _draw_slide_image(
        self,
        surface: pygame.Surface,
        inner: pygame.Rect,
        slide: Slide,
        accent: tuple[int, int, int],
    ) -> bool:
        """Рисует собственное изображение слайда, если оно задано в JSON."""

        if not slide.image:
            return False
        area = pygame.Rect(
            inner.left + 12,
            inner.top + 14,
            inner.width - 24,
            inner.height - 92,
        )
        picture = assets.fit_sprite("image", slide.image, area.width, area.height)
        if picture is None:
            return False
        target = picture.get_rect(center=area.center)
        shadow = target.move(4, 5)
        pygame.draw.rect(surface, (92, 72, 52), shadow, border_radius=4)
        surface.blit(picture, target)
        pygame.draw.rect(surface, (60, 40, 26), target, width=2, border_radius=2)
        pygame.draw.rect(
            surface,
            accent,
            target.inflate(6, 6),
            width=1,
            border_radius=4,
        )
        self._draw_caption(surface, inner, slide, accent)
        return True

    def _draw_illustration(
        self,
        surface: pygame.Surface,
        art_rect: pygame.Rect,
        slide: Slide,
        accent: tuple[int, int, int],
    ) -> None:
        inner = art_rect.inflate(-16, -16)
        card = assets.draw_card(
            surface,
            assets.PAPER_BACKGROUND,
            inner,
            radius=10,
            tint=(242, 226, 198),
            border=(150, 114, 66),
            border_width=2,
        )
        if not card:
            card = assets.draw_card(
                surface,
                assets.PARCHMENT_MAP,
                inner,
                radius=10,
                border=(150, 114, 66),
                border_width=2,
            )
        if not card:
            pygame.draw.rect(surface, (242, 226, 198), inner, border_radius=10)
            pygame.draw.rect(surface, (150, 114, 66), inner, width=2, border_radius=10)
        if self._draw_slide_image(surface, inner, slide, accent):
            return
        if not card:
            ui.draw_placeholder(surface, self.app.fonts, inner, slide.art, accent, 25)
            ui.draw_text(
                surface,
                "ИЛЛЮСТРАЦИЯ",
                self.app.fonts.get(10, bold=True),
                C.TEXT_FAINT,
                (art_rect.centerx, art_rect.bottom - 18),
                anchor="center",
            )
            return

        scroll_name, icons, tiles = self._art_theme(slide)
        if len(tiles) >= 1:
            ui.draw_tile_or_placeholder(
                surface,
                self.app.fonts,
                tiles[0],
                pygame.Rect(inner.left + 6, inner.top + 8, 126, 82),
                color=(96, 66, 38),
                font_size=11,
            )
        if len(tiles) >= 2:
            ui.draw_tile_or_placeholder(
                surface,
                self.app.fonts,
                tiles[1],
                pygame.Rect(inner.right - 126, inner.top + 8, 118, 88),
                color=(96, 66, 38),
                font_size=11,
            )

        count = len(icons)
        if count > 4:
            size, gap, row_gap = 56, 16, 8
            rows = [icons[:4], icons[4:]]
        else:
            size = 58 if count == 4 else 64
            gap = 16 if count == 4 else 22
            row_gap = 0
            rows = [icons]
        row_height = len(rows) * size + max(0, len(rows) - 1) * row_gap
        row_top = inner.bottom - 70 - row_height

        main_box = pygame.Rect(
            inner.left + 55,
            inner.top + 54,
            inner.width - 110,
            max(160, row_top - 10 - (inner.top + 54)),
        )
        if assets.draw_scroll(surface, scroll_name, main_box) is None:
            ui.draw_placeholder(surface, self.app.fonts, main_box, slide.art, accent, 20)

        for row_index, row_icons in enumerate(rows):
            row_width = len(row_icons) * size + max(0, len(row_icons) - 1) * gap
            start = inner.centerx - row_width // 2
            row_y = row_top + row_index * (size + row_gap)
            for index, (icon_name, fallback_name) in enumerate(row_icons):
                box = pygame.Rect(start + index * (size + gap), row_y, size, size)
                pygame.draw.circle(surface, (236, 216, 182), box.center, size // 2)
                pygame.draw.circle(surface, accent, box.center, size // 2, 2)
                icon_box = box.inflate(-10, -10)
                fallback_label = ui.sprite_label(icon_name)
                if icon_name.startswith("coat:"):
                    nation_key = icon_name.split(":", 1)[1]
                    nation = NATIONS.get(nation_key)
                    drawn = assets.draw_coat(
                        surface,
                        nation_key,
                        icon_box,
                        radius=5,
                        border=(96, 66, 38),
                        filename=nation.coat if nation is not None else "",
                    )
                    fallback_label = nation_key[:1].upper()
                else:
                    drawn = assets.draw_icon(
                        surface, icon_name, icon_box, color=(84, 56, 32)
                    )
                if (
                    drawn is None
                    and assets.draw_gui(surface, fallback_name, icon_box) is None
                ):
                    ui.draw_placeholder(
                        surface,
                        self.app.fonts,
                        icon_box,
                        fallback_label,
                        accent,
                        11,
                    )

        self._draw_caption(surface, inner, slide, accent)

    def _draw_page_dots(self, surface: pygame.Surface) -> None:
        if not self.slides:
            return
        count = len(self.slides)
        spacing = 18
        total = (count - 1) * spacing
        start = C.WIDTH // 2 - total // 2
        y = 739
        for index in range(count):
            color = C.GOLD if index == self.index else C.BORDER
            radius = 4 if index == self.index else 3
            pygame.draw.circle(surface, color, (start + index * spacing, y), radius)

    def draw(self, surface: pygame.Surface) -> None:
        self._draw_background(surface)
        self._sync_buttons()

        if not self.slides:
            ui.draw_text(
                surface,
                "Слайдов нет.",
                self.app.fonts.get(22),
                C.TEXT_DIM,
                (C.WIDTH // 2, C.HEIGHT // 2),
                anchor="center",
            )
            return

        slide = self.slides[self.index]
        accent = ACCENTS.get(slide.accent, C.GOLD)

        ui.draw_text(
            surface,
            self.heading.upper() or "СЛАЙД",
            self.app.fonts.get(12, bold=True),
            C.TEXT_FAINT,
            (56, 34),
        )
        ui.draw_text(
            surface,
            f"{self.index + 1} / {len(self.slides)}",
            self.app.fonts.get(13, bold=True),
            C.GOLD,
            (C.WIDTH - 56, 34),
            anchor="topright",
        )

        # Иллюстрация из ассетов: свиток/карта, иконки и подпись слайда.
        art_rect = pygame.Rect(56, 88, 480, 588)
        ui.draw_panel(surface, art_rect, C.PANEL, C.BORDER, radius=14)
        self._draw_illustration(surface, art_rect, slide, accent)

        # Текстовая колонка.
        x = 576
        width = C.WIDTH - x - 56
        ui.draw_text(
            surface,
            slide.kind_label.upper(),
            self.app.fonts.get(12, bold=True),
            accent,
            (x, 94),
        )
        has_title = bool(slide.title.strip())
        if has_title:
            title_font, title_text = ui.fit_text_line(
                slide.title,
                self.app.fonts,
                width,
                preferred_size=33,
                min_size=22,
                bold=True,
            )
            ui.draw_text(
                surface,
                title_text,
                title_font,
                C.TEXT,
                (x, 118),
            )
            rule_y = 172
        else:
            rule_y = 118
        pygame.draw.line(surface, C.GOLD_DARK, (x, rule_y), (x + 120, rule_y), 2)
        pygame.draw.line(
            surface,
            C.BORDER,
            (x + 132, rule_y),
            (x + width, rule_y),
            1,
        )

        text_top = 196 if has_title else 142
        text_rect = pygame.Rect(x, text_top, width, 652 - text_top)
        text_font, line_gap = self.app.fonts.get(17), 7
        for size in (17, 16, 15, 14, 13, 12, 11):
            candidate = self.app.fonts.get(size)
            gap = max(2, min(7, size - 10))
            lines = ui.wrap_text(slide.text, candidate, text_rect.width)
            line_height = candidate.get_linesize() + gap
            if len(lines) * line_height - gap <= text_rect.height:
                text_font, line_gap = candidate, gap
                break
        else:
            text_font = self.app.fonts.get(11)
            line_gap = 2
        ui.draw_wrapped(
            surface,
            slide.text,
            text_font,
            C.TEXT,
            text_rect,
            line_gap=line_gap,
        )

        if slide.footer:
            ui.draw_text(
                surface,
                slide.footer,
                self.app.fonts.get(12),
                C.TEXT_FAINT,
                (x, 668),
            )
        ui.draw_text(
            surface,
            "ПРОБЕЛ / → — далее · ← — назад · ESC — пропустить",
            self.app.fonts.get(11),
            C.TEXT_FAINT,
            (x, 686),
        )

        self.prev_btn.draw(surface, self.app.fonts)
        self.skip_btn.draw(surface, self.app.fonts)
        self.next_btn.draw(surface, self.app.fonts)
        self._draw_page_dots(surface)
