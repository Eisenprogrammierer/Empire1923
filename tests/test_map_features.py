from __future__ import annotations

import json
from pathlib import Path

import pygame
import pytest

from game import mapview
from game.mapdata import LAND_HOLES, LAND_SHAPES, REGION_SHAPES
from game.state import GameState


def test_camera_zoom_at_keeps_anchor_stable_and_clamps():
    camera = mapview.MapCamera()
    base = pygame.Rect(100, 80, 600, 372)
    anchor = (430, 260)
    before = camera.screen_to_world(base, anchor)

    camera.zoom_at(2.0, anchor, base)
    after = camera.screen_to_world(base, anchor)

    assert camera.zoom == pytest.approx(2.0)
    assert after == pytest.approx(before, abs=1e-6)
    assert camera.chart_rect(base).width == 1200

    # Камера не может увести обзор за пределы карты.
    camera.pan_by(100000, 100000, base)
    assert camera.center_x == pytest.approx(0.25)
    assert camera.center_y == pytest.approx(0.25)
    camera.pan_by(-100000, -100000, base)
    assert camera.center_x == pytest.approx(0.75)
    assert camera.center_y == pytest.approx(0.75)

    camera.reset()
    assert camera.zoom == 1.0
    assert camera.chart_rect(base) == base


def test_lod_has_four_tiers_and_zoom_thresholds():
    assert mapview.LOD_LEVELS == ("capital", "regional", "city", "village")
    assert len(mapview.LOD_THRESHOLDS) == 4
    state = GameState()
    counts = []
    for zoom in (1.0, 1.5, 2.1, 2.8):
        visible = mapview.visible_provinces(state.provinces, zoom)
        counts.append(len(visible))
        assert {province.tier for province in visible} <= set(
            mapview.visible_tiers(zoom)
        )
    assert counts == sorted(counts)
    assert len(set(counts)) == 4
    assert {p.tier for p in mapview.visible_provinces(state.provinces, 1.0)} == {
        "capital"
    }
    assert {p.tier for p in mapview.visible_provinces(state.provinces, 2.8)} == {
        "capital",
        "regional",
        "city",
        "village",
    }


def test_camera_reaches_deep_zoom_and_shows_many_settlements():
    camera = mapview.MapCamera()
    base = pygame.Rect(100, 80, 600, 372)
    camera.zoom_at(20.0, base.center, base)
    assert camera.zoom == pytest.approx(camera.max_zoom)
    assert camera.max_zoom >= 8.0
    assert camera.chart_rect(base).width == round(base.width * camera.max_zoom)

    from game.settlements import build_settlements

    settlements = build_settlements(GameState().provinces)
    assert len(settlements) == 164
    counts = [
        len(mapview.visible_settlements(settlements, zoom))
        for zoom in (1.0, 1.5, 2.1, 2.8)
    ]
    assert counts == sorted(counts)
    assert counts[0] == 8
    assert counts[-1] == len(settlements)
    assert len(set(counts)) == 4


def test_province_tier_config_is_synced_and_legacy_save_gets_default():
    root = Path(__file__).resolve().parent.parent
    config = json.loads((root / "configs" / "provinces.json").read_text(encoding="utf-8"))
    from game import state as state_module

    assert config == state_module._DEFAULT_PROVINCES_DATA
    assert all(item.get("tier") in mapview.LOD_LEVELS for item in config["provinces"])

    payload = GameState().to_dict()
    payload["provinces"][0].pop("tier")
    restored = GameState.from_dict(payload)
    assert restored.provinces[0].tier in mapview.LOD_LEVELS

    broken = GameState().to_dict()
    broken["provinces"][0]["tier"] = "мегаполис"
    with pytest.raises(ValueError):
        GameState.from_dict(broken)



def test_jagged_border_is_deterministic_polyline():
    points = list(REGION_SHAPES["player"])
    first = mapview.jagged_shape(points, "player")
    second = mapview.jagged_shape(points, "player")

    assert first == second
    assert len(first) > len(points)
    assert len(first) >= 20
    # Исходные вершины сохраняются, а рёбра дробятся изломами.
    assert set(points) <= set(first)


def test_map_screen_zoom_pan_reset_and_lod_plates(app, start_game):
    start_game()
    app.go("map")
    screen = app.screens["map"]
    map_rect, _log, _side = screen._layout()
    base = screen._base_chart_rect(map_rect)
    initial_center = (base.centerx, base.centery)

    screen.zoom_at(2.4, initial_center)
    assert screen.camera.zoom == pytest.approx(2.4)
    screen.pan_by(60, 30)
    assert (screen.camera.center_x, screen.camera.center_y) != (0.5, 0.5)
    screen.reset_view()
    assert screen.camera.zoom == 1.0
    assert (screen.camera.center_x, screen.camera.center_y) == (0.5, 0.5)

    # На каждом уровне LOD плашки не пересекаются и не дублируются.
    for zoom in (1.0, 1.5, 2.1, 2.8):
        screen.camera.reset()
        screen.zoom_at(zoom, base.center)
        scale, origin = screen._map_geometry(map_rect)
        chart = screen._chart_rect(map_rect)
        plates = screen._plate_layout(scale, origin, chart)
        keys = list(plates)
        assert len(keys) == len(set(keys))
        for index, first in enumerate(plates.values()):
            for second in list(plates.values())[index + 1 :]:
                assert not first.colliderect(second)
        visible = screen.visible_settlements()
        assert set(keys) <= {settlement.key for settlement in visible}


def test_map_screen_hidden_province_still_selectable_at_low_zoom(
    app, start_game, click
):
    start_game()
    app.go("map")
    screen = app.screens["map"]
    map_rect, _log, _side = screen._layout()
    screen.camera.reset()
    hidden = app.state.get_province("ash_fields")
    assert hidden is not None and hidden.tier == "regional"
    assert hidden.key not in screen._plate_layout(
        *screen._map_geometry(map_rect), screen._chart_rect(map_rect)
    )
    scale, origin = screen._map_geometry(map_rect)
    province_rect = screen._province_rect(hidden, scale, origin)
    # У «Бранденбурга» есть свободный угол, не перекрытый соседними рамками.
    click(app, (province_rect.left + 4, province_rect.top + 4))

    assert screen.selected_key == hidden.key
    screen.update(0)
    assert screen.develop_btn.enabled is True


def test_map_screen_mousewheel_and_drag_camera(app, start_game):
    start_game()
    app.go("map")
    screen = app.screens["map"]
    map_rect, _log, _side = screen._layout()
    center = map_rect.center

    pygame.event.post(
        pygame.event.Event(
            pygame.MOUSEWHEEL, {"x": 0, "y": 2, "pos": center}
        )
    )
    app._handle_events()
    assert screen.camera.zoom > 1.0
    zoomed = screen.camera.zoom

    pygame.event.post(
        pygame.event.Event(
            pygame.MOUSEBUTTONDOWN, {"pos": center, "button": 2}
        )
    )
    app._handle_events()
    before = screen.camera.center_x
    pygame.event.post(
        pygame.event.Event(
            pygame.MOUSEMOTION,
            {"pos": (center[0] + 40, center[1]), "buttons": (0, 1, 0)},
        )
    )
    app._handle_events()
    assert screen.camera.center_x != before
    assert screen.camera.zoom == pytest.approx(zoomed)

    pygame.event.post(
        pygame.event.Event(
            pygame.MOUSEBUTTONUP, {"pos": (center[0] + 40, center[1]), "button": 2}
        )
    )
    pygame.event.post(pygame.event.Event(pygame.KEYDOWN, {"key": pygame.K_r, "unicode": "r"}))
    app._handle_events()
    assert screen.camera.zoom == 1.0


def test_world_screen_zoom_pan_does_not_break_selection(app, start_game, click):
    start_game()
    app.go("world")
    screen = app.screens["world"]
    map_rect, _side = screen._layout()
    base = screen._base_chart_rect(map_rect)
    screen.zoom_at(1.8, base.center)
    assert screen.camera.zoom == pytest.approx(1.8)

    marker = screen._marker_rect("raven", map_rect)
    screen.select("player")
    click(app, marker.center)
    assert screen.selected == "raven"
    screen.reset_view()
    assert screen.camera.zoom == 1.0


def test_map_screen_deep_zoom_layout_has_no_overlaps(app, start_game):
    start_game()
    app.go("map")
    screen = app.screens["map"]
    map_rect, _log, _side = screen._layout()
    base = screen._base_chart_rect(map_rect)
    for zoom in (4.0, 6.0, 9.0):
        screen.camera.reset()
        screen.zoom_at(zoom, base.center)
        scale, origin = screen._map_geometry(map_rect)
        chart = screen._chart_rect(map_rect)
        plates = screen._plate_layout(scale, origin, chart)
        assert plates
        assert len(plates) == len(set(plates))
        rects = list(plates.values())
        for index, first in enumerate(rects):
            for second in rects[index + 1 :]:
                assert not first.colliderect(second)
        app._draw()
    assert app.current == "map"


def test_fog_of_war_model_is_partial_and_serialized():
    state = GameState()
    own = state.player_provinces[0]
    foreign = state.get_province("thorn_pass")
    assert foreign is not None
    assert state.visibility_at(own.key) == 1.0
    assert 0.0 < state.visibility_at(foreign.key) < 1.0
    assert state.is_observed(own.key)
    assert not state.is_observed(foreign.key)

    state.observe_province(foreign.key)
    assert state.visibility_at(foreign.key) > 0.35
    assert state.is_observed(foreign.key)
    assert state.observe_province("missing") is False

    payload = state.to_dict()
    restored = GameState.from_dict(payload)
    assert restored.observed_provinces == {foreign.key}
    assert restored.to_dict() == payload
    assert state.fog_by_owner()["player"] == 1.0
    assert all(0.0 <= value <= 1.0 for value in state.fog_by_owner().values())


def test_draw_fog_does_not_hide_settlements_or_crash(app, start_game):
    start_game()
    app.go("map")
    screen = app.screens["map"]
    map_rect, _log, _side = screen._layout()
    chart = screen._chart_rect(map_rect)
    surface = pygame.Surface((1280, 800), pygame.SRCALPHA)
    screen.camera.reset()
    levels = app.state.fog_by_owner()
    mapview.draw_fog(
        surface,
        chart,
        REGION_SHAPES,
        levels,
        land_shapes=LAND_SHAPES,
        land_holes=LAND_HOLES,
    )
    app._draw()
    assert app.current == "map"
    # После тумана плашки поселений всё равно рисуются.
    plates = screen._plate_layout(
        *screen._map_geometry(map_rect), screen._chart_rect(map_rect)
    )
    assert plates


def test_canon_ildoa_and_rome_lie_in_italy():
    from game.mapdata import CANVAS_H, CANVAS_W, CAPITAL_ANCHORS
    from game.settlements import _SATELLITES

    chart = pygame.Rect(0, 0, CANVAS_W, CANVAS_H)
    ildoa = mapview.polygon(
        chart, list(REGION_SHAPES["ildoa"]), iterations=0
    )
    rome = CAPITAL_ANCHORS["ildoa"]
    rome_point = mapview.point(chart, *rome)
    assert mapview.point_on_land(chart, rome_point, LAND_SHAPES, LAND_HOLES)
    assert mapview.point_in_polygon(rome_point, ildoa)
    # Столица Ильдоа — на Апеннинском полуострове, а не на Балканах.
    assert 0.38 <= rome[0] <= 0.55
    assert 0.62 <= rome[1] <= 0.88
    balkan = mapview.point(chart, 0.68, 0.76)
    assert not mapview.point_in_polygon(balkan, ildoa)

    province = GameState().get_province("roman_heartland")
    assert province is not None
    center = (
        (province.x + province.w / 2) / CANVAS_W,
        (province.y + province.h / 2) / CANVAS_H,
    )
    center_point = mapview.point(chart, *center)
    assert mapview.point_on_land(chart, center_point, LAND_SHAPES, LAND_HOLES)
    assert mapview.point_in_polygon(center_point, ildoa)

    italian_satellites = [
        item
        for item in _SATELLITES
        if item[4] == "roman_heartland"
    ]
    assert len(italian_satellites) == 10
    for _key, _name, _tier, _owner, _province, nx, ny in italian_satellites:
        point = mapview.point(chart, nx, ny)
        assert mapview.point_on_land(chart, point, LAND_SHAPES, LAND_HOLES)
        assert mapview.point_in_polygon(point, ildoa)


def test_canon_border_separates_player_and_raven():
    from game.mapdata import CANVAS_H, CANVAS_W

    chart = pygame.Rect(0, 0, CANVAS_W, CANVAS_H)
    player = mapview.polygon(
        chart, list(REGION_SHAPES["player"]), iterations=0
    )
    raven = mapview.polygon(
        chart, list(REGION_SHAPES["raven"]), iterations=0
    )

    # Республика лежит западнее Рейна, Империя — восточнее.
    for west_point in ((0.29, 0.53), (0.34, 0.54), (0.38, 0.50)):
        point = mapview.point(chart, *west_point)
        assert mapview.point_in_polygon(point, raven)
        assert not mapview.point_in_polygon(point, player)

    for east_point in ((0.50, 0.445), (0.405, 0.48), (0.57, 0.42)):
        point = mapview.point(chart, *east_point)
        assert mapview.point_in_polygon(point, player)
        assert not mapview.point_in_polygon(point, raven)

    state = GameState()
    for key in (
        "ash_fields",
        "silver_ford",
        "gloom_forest",
        "lake_land",
        "stone_march",
        "laurel_coast",
    ):
        province = state.get_province(key)
        assert province is not None
        center = mapview.point(
            chart,
            (province.x + province.w / 2) / CANVAS_W,
            (province.y + province.h / 2) / CANVAS_H,
        )
        assert mapview.point_in_polygon(center, player), key
        assert not mapview.point_in_polygon(center, raven), key
    stone_march = state.get_province("stone_march")
    assert stone_march is not None
    assert "Эльзас" not in stone_march.name


def test_canon_neighbor_regions_share_border_vertices():
    expected = {
        ("player", "waldstatte"): {
            (0.4338, 0.5773),
            (0.4458, 0.5884),
        },
        ("raven", "waldstatte"): {
            (0.3958, 0.5773),
            (0.3688, 0.605),
            (0.3792, 0.6188),
        },
        ("ildoa", "waldstatte"): {
            (0.4417, 0.6077),
            (0.4375, 0.6188),
            (0.4208, 0.6215),
            (0.4188, 0.6298),
            (0.3979, 0.6243),
        },
        ("russy", "dacia"): {
            (0.8146, 0.5884),
            (0.7937, 0.5691),
            (0.7875, 0.5387),
            (0.7542, 0.5414),
            (0.7521, 0.5276),
            (0.7417, 0.5276),
            (0.7188, 0.5525),
            (0.6708, 0.5525),
        },
        ("raven", "ildoa"): {(0.375, 0.6823)},
    }
    for (first, second), required in expected.items():
        shared = set(
            map(tuple, REGION_SHAPES[first])
        ) & set(map(tuple, REGION_SHAPES[second]))
        assert required <= shared, (first, second, required - shared)


def test_backdrop_is_reference_map_and_matches_canvas():
    from game import assets, mapdata

    assert mapdata.BACKDROP == "map_reference.webp"
    source = assets.raw(mapdata.BACKDROP)
    assert source is not None
    assert source.get_size() == (mapdata.CANVAS_W, mapdata.CANVAS_H)
    chart = pygame.Rect(0, 0, mapdata.CANVAS_W, mapdata.CANVAS_H)
    surface = pygame.Surface(chart.size)
    assert mapview.draw_backdrop(
        surface,
        chart,
        region_shapes=REGION_SHAPES,
        selected="player",
        land_shapes=LAND_SHAPES,
        land_holes=LAND_HOLES,
    )
    # В центре карты подложка нарисована (пиксель отличается от фона).
    assert surface.get_at(chart.center)[:3] != (0, 0, 0)
    assert mapview.point_on_land(chart, chart.center, LAND_SHAPES, LAND_HOLES)


def test_removed_powers_are_absent_from_map_and_settlements():
    from game.mapdata import CAPITAL_ANCHORS, ROADS
    from game.nations import NATION_ORDER
    from game.settlements import _SATELLITES

    removed = {"salt", "ispagna"}
    state = GameState()
    assert removed.isdisjoint(NATION_ORDER)
    assert set(REGION_SHAPES) == set(NATION_ORDER)
    assert set(CAPITAL_ANCHORS) == set(NATION_ORDER)
    assert all(first not in removed and second not in removed for first, second in ROADS)
    assert len(state.provinces) == 18
    assert removed.isdisjoint({province.owner for province in state.provinces})
    assert all(item[3] not in removed for item in _SATELLITES)
