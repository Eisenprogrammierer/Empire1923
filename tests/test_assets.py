"""Новые значки из ``assets/icons``: загрузка, кэш и фоллбек."""

from __future__ import annotations

import pygame
import pytest

from game import assets


def _all_icon_mappings() -> dict[str, str]:
    mappings: dict[str, str] = {}
    for name in (
        "ICON_FILES",
        "RESOURCE_ICONS",
        "NAV_ICONS",
        "UNIT_ICONS",
        "SPELL_ICONS",
        "DECISION_CATEGORY_ICONS",
        "DIPLOMACY_ICONS",
        "STRATEGY_ICONS",
        "NATION_ICONS",
    ):
        mappings.update(getattr(assets, name))
    return mappings


def test_all_mapped_icons_exist_and_load():
    assets.clear_cache()
    try:
        for relative in sorted(set(_all_icon_mappings().values())):
            source = assets.icon(relative)
            assert source is not None, f"не найден значок {relative}"
            assert source.get_size() == (512, 512)
        for alias in assets.ICON_FILES:
            assert assets.icon(alias) is not None, f"не найден алиас {alias}"
    finally:
        assets.clear_cache()


def test_new_icon_roots_are_searched_and_prefixed_paths_work():
    samples = {
        "icons_building": "delapouite/bank",
        "icons_police": "lorc/magnifying-glass",
        "icons_vehicles": "skoll/airplane",
        "icons_boats": "delapouite/cargo-ship",
        "icons_crosses": "delapouite/crucifix",
        "icons_guns": "quoting/field-gun",
        "icons_sea": "delapouite/sextant",
    }
    assets.clear_cache()
    try:
        for root, relative in samples.items():
            assert root in assets.ICON_ROOTS
            assert assets.icon(relative) is not None, relative
            assert assets.icon(f"{root}/{relative}") is not None, (root, relative)
            assert not any(
                candidate.startswith(f"{root}/icons/")
                for candidate in assets._icon_candidates(f"{root}/{relative}")
            )
    finally:
        assets.clear_cache()


def test_indexed_png_icons_are_scaled_safely():
    pygame.init()
    assets.clear_cache()
    try:
        surface = pygame.Surface((96, 96), pygame.SRCALPHA)
        box = pygame.Rect(8, 8, 48, 48)
        assert (
            assets.draw_icon(
                surface,
                "delapouite/jerusalem-cross",
                box,
                color=(210, 160, 60),
            )
            == box
        )
        assert surface.get_bounding_rect().width > 0
    finally:
        assets.clear_cache()


def test_icon_cache_and_tinted_draw():
    pygame.init()
    assets.clear_cache()
    try:
        surface = pygame.Surface((64, 64), pygame.SRCALPHA)
        box = pygame.Rect(4, 4, 40, 40)
        assert assets.draw_icon(surface, "money", box, color=(210, 160, 60)) == box
        assert assets.icon("money") is assets.icon("delapouite/stockpiles")

        # Перекрашенный слой кэшируется и действительно получает цвет тинта.
        painted = [
            surface.get_at((px, py))
            for px in range(surface.get_width())
            for py in range(surface.get_height())
            if surface.get_at((px, py)).a > 0
        ]
        assert painted
        assert (
            max(pixel.r for pixel in painted),
            max(pixel.g for pixel in painted),
            max(pixel.b for pixel in painted),
        ) == (210, 160, 60)
    finally:
        assets.clear_cache()


def test_icon_fallback_without_assets(tmp_path, monkeypatch):
    pygame.init()
    monkeypatch.setattr(assets, "ASSETS_DIR", tmp_path / "missing_assets")
    assets.clear_cache()
    try:
        surface = pygame.Surface((32, 32), pygame.SRCALPHA)
        assert assets.icon("delapouite/stockpiles") is None
        assert assets.draw_icon(surface, "delapouite/stockpiles", (0, 0, 24, 24)) is None
        assert assets.draw_icon(surface, "", (0, 0, 24, 24)) is None
    finally:
        assets.clear_cache()


def test_every_nation_has_a_coat_and_unknown_keys_fall_back():
    from game.nations import NATION_ORDER

    assets.clear_cache()
    try:
        assert set(assets.NATION_COATS) == set(NATION_ORDER)
        assert set(assets.NATION_ICONS) == set(NATION_ORDER)
        assert set(assets.NATION_SPRITES) <= set(NATION_ORDER)
        assert "shield_salt" not in assets.GUI_RECTS
        for nation_key in NATION_ORDER:
            assert assets.coat(nation_key) is not None, nation_key
        assert assets.coat("salt") is None
        assert assets.coat("ispagna") is None

        pygame.init()
        surface = pygame.Surface((120, 80), pygame.SRCALPHA)
        box = pygame.Rect(10, 10, 60, 40)
        for nation_key in ("player", "raven", "gallen", "waldstatte"):
            target = assets.draw_coat(
                surface,
                nation_key,
                box,
                radius=6,
                border=(96, 66, 38),
            )
            assert target is not None, nation_key
            assert target.width <= box.width
            assert target.height <= box.height
            assert box.contains(target)
        assert surface.get_bounding_rect().width > 0
        assert assets.draw_coat(surface, "unknown", box, radius=6) is None
    finally:
        assets.clear_cache()


def test_empire_coat_card_keeps_proportions_and_frame():
    assets.clear_cache()
    try:
        pygame.init()
        surface = pygame.Surface((260, 180), pygame.SRCALPHA)
        box = pygame.Rect(10, 10, 240, 160)
        target = assets.draw_coat_card(surface, "player", box, radius=12)
        assert target is not None
        assert box.contains(target)
        ratio = target.width / target.height
        assert ratio == pytest.approx(1024 / 684, rel=0.03)
        assert surface.get_bounding_rect().width > box.width - 10
        assert assets.draw_coat_card(surface, "raven", box) is not None
        assert assets.draw_coat_card(surface, "unknown", box) is None
    finally:
        assets.clear_cache()


def test_coat_fallback_without_assets(tmp_path, monkeypatch):
    pygame.init()
    monkeypatch.setattr(assets, "ASSETS_DIR", tmp_path / "missing_assets")
    assets.clear_cache()
    try:
        surface = pygame.Surface((32, 32), pygame.SRCALPHA)
        assert assets.coat("player") is None
        assert assets.draw_coat(surface, "player", (0, 0, 24, 24)) is None
        assert assets.draw_coat_card(surface, "player", (0, 0, 120, 80)) is None
    finally:
        assets.clear_cache()


def test_coat_from_config_and_key_discovery(tmp_path, monkeypatch):
    pygame.init()
    monkeypatch.setattr(assets, "ASSETS_DIR", tmp_path)
    coats = tmp_path / assets.COATS_DIR
    coats.mkdir(parents=True)
    picture = pygame.Surface((16, 12), pygame.SRCALPHA)
    picture.fill((180, 120, 60, 255))
    pygame.image.save(picture, str(coats / "newland.png"))
    pygame.image.save(picture, str(coats / "custom.png"))
    assets.clear_cache()
    try:
        assert assets.coat_file("newland") == "newland.png"
        assert assets.coat("newland") is not None
        assert assets.coat_file("newland", "custom.png") == "custom.png"
        assert assets.coat("newland", "custom.png") is not None
        assert assets.coat("absent") is None

        surface = pygame.Surface((140, 100), pygame.SRCALPHA)
        assert (
            assets.draw_coat(
                surface, "newland", (4, 4, 28, 28), filename="custom.png"
            )
            is not None
        )
        assert (
            assets.draw_coat_card(
                surface, "newland", (4, 4, 110, 80), filename="custom.png"
            )
            is not None
        )
    finally:
        assets.clear_cache()


def test_asset_helpers_fall_back_for_new_content_keys():
    assert assets.nation_icon("newland", "lorc/gears") == "lorc/gears"
    assert assets.nation_icon("player") == assets.NATION_ICONS["player"]
    assert assets.nation_icon("newland") == "newland"
    assert assets.nation_sprite("newland", "shield_player") == "shield_player"
    assert assets.nation_sprite("newland") == ""
    assert assets.unit_icon("dragoons", "delapouite/knight-banner") == (
        "delapouite/knight-banner"
    )
    assert assets.unit_icon("dragoons") == "dragoons"
    assert assets.spell_icon("blessing", "sbed/tesla") == "sbed/tesla"
    assert assets.spell_icon("blessing") == "blessing"
    assert assets.strategy_icon("industry", "lorc/gears") == "lorc/gears"
    assert assets.diplomacy_icon("gift") == assets.DIPLOMACY_ICONS["gift"]
    assert assets.decision_icon("Подати", "delapouite/stockpiles") == (
        "delapouite/stockpiles"
    )
    assert assets.decision_icon("Подати") == "Подати"
