"""Отрисовка карты мира: море, подложка, суша, туман, рельеф и дороги.

Выделено из ``game.mapping.mapview``: слои пергаментной карты и кэш мировой
текстуры. Опирается на геометрию из ``geometry`` и камеру из ``core``.
"""

from __future__ import annotations

import math

import pygame

from game.mapping.mapview.core import (
    INK,
    INK_SOFT,
    LAND_FILL,
    LAND_OUTLINE,
    LAND_SHADOW,
    RIVER_COLOR,
    RIVER_LIGHT,
    SEA_GRID,
    WAVE_COLOR,
)
from game.mapping.mapview.geometry import (
    dashed_line,
    jagged_polygon,
    jagged_shape,
    point,
    polygon,
)
from game.presentation import assets, ui
from game.world.mapdata import (
    BACKDROP,
    CANVAS_H,
    CANVAS_W,
    FORESTS,
    LAKES,
    MOUNTAINS,
    RIVERS,
)


def _sprite_rect(
    chart: pygame.Rect, sprite: str, x: float, y: float, width: float
) -> pygame.Rect | None:
    source = assets.tile(sprite)
    if source is None:
        return None
    source_w, source_h = source.get_size()
    if source_w <= 0 or source_h <= 0:
        return None
    target_w = max(1, int(width * chart.width))
    target_h = max(1, int(target_w * source_h / source_w))
    center = point(chart, x, y)
    return pygame.Rect(
        center[0] - target_w // 2,
        center[1] - target_h // 2,
        target_w,
        target_h,
    )


def draw_sea(
    surface: pygame.Surface,
    chart: pygame.Rect,
    fonts,
    sea_labels: tuple[tuple[str, float, float], ...] = (),
    *,
    compass: bool = True,
) -> None:
    """Сетка, волны, компас и подписи морей внутри контура карты."""

    step_x = max(36, int(chart.width * 0.115))
    step_y = max(36, int(chart.height * 0.14))
    for x in range(chart.left + step_x // 2, chart.right, step_x):
        pygame.draw.line(
            surface, SEA_GRID, (x, chart.top + 2), (x, chart.bottom - 2), 1
        )
    for y in range(chart.top + step_y // 2, chart.bottom, step_y):
        pygame.draw.line(
            surface, SEA_GRID, (chart.left + 2, y), (chart.right - 2, y), 1
        )

    for nx, ny in (
        (0.055, 0.27),
        (0.085, 0.52),
        (0.12, 0.20),
        (0.21, 0.07),
        (0.16, 0.27),
        (0.05, 0.65),
        (0.58, 0.94),
        (0.50, 0.985),
        (0.68, 0.70),
        (0.38, 0.10),
    ):
        cx, cy = point(chart, nx, ny)
        for offset in (-10, 0, 10):
            pygame.draw.arc(
                surface,
                WAVE_COLOR,
                pygame.Rect(cx + offset - 7, cy - 4, 14, 8),
                0.15,
                2.9,
                1,
            )

    if compass:
        center = point(chart, 0.065, 0.60)
        radius = max(18, int(min(chart.width, chart.height) * 0.075))
        pygame.draw.circle(surface, INK_SOFT, center, radius, 2)
        pygame.draw.circle(surface, INK_SOFT, center, max(4, radius // 5), 1)
        for index in range(8):
            angle = index * math.pi / 4
            long_ray = radius if index % 2 == 0 else int(radius * 0.62)
            tip = (
                center[0] + int(math.cos(angle) * long_ray),
                center[1] + int(math.sin(angle) * long_ray),
            )
            side_angle = angle + 0.42
            side_radius = radius * 0.22
            left = (
                center[0] + int(math.cos(side_angle) * side_radius),
                center[1] + int(math.sin(side_angle) * side_radius),
            )
            right = (
                center[0] + int(math.cos(-side_angle) * side_radius),
                center[1] + int(math.sin(-side_angle) * side_radius),
            )
            color = (150, 106, 58) if index % 2 == 0 else (112, 78, 46)
            pygame.draw.polygon(surface, color, [center, left, tip])
            pygame.draw.polygon(
                surface, (208, 170, 112), [center, right, tip]
            )
        font = fonts.get(11, bold=True) if fonts is not None else None
        if font is not None:
            render = font.render("С", True, INK)
            surface.blit(
                render,
                render.get_rect(center=(center[0], center[1] - radius - 10)),
            )

    if fonts is not None:
        label_font = fonts.get(10, bold=True)
        for text, nx, ny in sea_labels:
            render = label_font.render(text, True, (128, 96, 64))
            surface.blit(render, render.get_rect(center=point(chart, nx, ny)))


def draw_sea_labels(
    surface: pygame.Surface,
    chart: pygame.Rect,
    fonts,
    sea_labels,
) -> None:
    """Подписи морей поверх суши и рельефа, чтобы берег их не перекрывал."""

    if fonts is None or not sea_labels:
        return
    label_font = fonts.get(10, bold=True)
    for text, nx, ny in sea_labels:
        render = label_font.render(text, True, (128, 96, 64))
        surface.blit(render, render.get_rect(center=point(chart, nx, ny)))


def draw_neatline(surface: pygame.Surface, chart: pygame.Rect) -> None:
    """Двойная рамка карты, аккуратно замыкающая обрезанные края суши."""

    pygame.draw.rect(surface, LAND_OUTLINE, chart, width=2)
    inner = chart.inflate(-8, -8)
    if inner.width > 4 and inner.height > 4:
        pygame.draw.rect(surface, INK_SOFT, inner, width=1)


def _local_points(
    chart: pygame.Rect,
    shape,
    *,
    iterations: int = 0,
) -> list[tuple[int, int]]:
    points = polygon(chart, list(shape), iterations=iterations)
    return [(x - chart.left, y - chart.top) for x, y in points]


# Мировая текстура фиксированного разрешения: при глубоком зуме
# масштабируется только видимый фрагмент, а границы и контуры рисуются
# векторно поверх него.
_WORLD_TEX_W = 1400
_WORLD_TEX_H = max(1, round(_WORLD_TEX_W * CANVAS_H / CANVAS_W))
_WORLD_TEX_RECT = pygame.Rect(0, 0, _WORLD_TEX_W, _WORLD_TEX_H)

_MASK_CACHE: dict[tuple, pygame.Surface] = {}
_TINT_LAYER_CACHE: dict[tuple, pygame.Surface] = {}
_SOLID_CACHE: dict[tuple, pygame.Surface] = {}
_BACKDROP_CACHE: dict[tuple, pygame.Surface] = {}
_CACHE_LIMIT = 4


def clear_map_cache() -> None:
    """Сбрасывает кэш отрисовки карты (например, после смены ассетов)."""

    _MASK_CACHE.clear()
    _TINT_LAYER_CACHE.clear()
    _SOLID_CACHE.clear()
    _BACKDROP_CACHE.clear()


def _store_cache(cache: dict[tuple, pygame.Surface], key: tuple, value: pygame.Surface) -> None:
    if len(cache) >= _CACHE_LIMIT:
        cache.pop(next(iter(cache)))
    cache[key] = value


def _build_land_mask(
    chart: pygame.Rect,
    land_shapes,
    land_holes,
) -> pygame.Surface:
    """Силуэт суши с морскими просветами (озёра и внутренние моря)."""

    cache_key = (
        id(land_shapes),
        id(land_holes),
        len(land_shapes),
        len(land_holes),
        chart.size,
    )
    cached = _MASK_CACHE.get(cache_key)
    if cached is not None:
        return cached
    mask = pygame.Surface(chart.size, pygame.SRCALPHA)
    mask.fill((0, 0, 0, 0))
    for shape in land_shapes:
        points = _local_points(chart, shape)
        if len(points) >= 3:
            pygame.draw.polygon(mask, (255, 255, 255, 255), points)
    for shape in land_holes:
        points = _local_points(chart, shape)
        if len(points) >= 3:
            pygame.draw.polygon(mask, (0, 0, 0, 0), points)
    _store_cache(_MASK_CACHE, cache_key, mask)
    return mask


def _world_mask(land_shapes, land_holes) -> pygame.Surface:
    return _build_land_mask(_WORLD_TEX_RECT, land_shapes, land_holes)


def _tinted_copy(
    source: pygame.Surface, color: tuple[int, int, int]
) -> pygame.Surface:
    tinted = source.copy()
    tinted.fill((*color, 255), special_flags=pygame.BLEND_RGBA_MULT)
    return tinted


def _mix_color(
    first: tuple[int, int, int],
    second: tuple[int, int, int],
    ratio: float,
) -> tuple[int, int, int]:
    return tuple(
        max(0, min(255, int(first[i] * (1.0 - ratio) + second[i] * ratio)))
        for i in range(3)
    )


def _solid_land_texture(mask: pygame.Surface) -> pygame.Surface:
    cache_key = (id(mask), mask.get_size())
    cached = _SOLID_CACHE.get(cache_key)
    if cached is not None:
        return cached
    layer = _tinted_copy(mask, LAND_FILL)
    _store_cache(_SOLID_CACHE, cache_key, layer)
    return layer


def _region_tint_layer(
    region_shapes,
    tints,
    selected: str | None,
    order: tuple[str, ...],
    mask: pygame.Surface,
) -> pygame.Surface:
    """Мягкая тонировка регионов на мировой текстуре (с кэшем)."""

    keys = [
        key
        for key in (order or tuple(region_shapes))
        if key in region_shapes and tints.get(key) is not None
    ]
    cache_key = (
        id(region_shapes),
        selected,
        tuple(keys),
        tuple(tuple(tints[key]) for key in keys),
        id(mask),
    )
    cached = _TINT_LAYER_CACHE.get(cache_key)
    if cached is not None:
        return cached

    layer = pygame.Surface(_WORLD_TEX_RECT.size, pygame.SRCALPHA)
    layer.fill((*LAND_FILL, 255))
    ordered = [key for key in keys if key != selected]
    if selected in keys:
        ordered.append(selected)
    for key in ordered:
        points = [
            point(_WORLD_TEX_RECT, nx, ny)
            for nx, ny in jagged_shape(list(region_shapes[key]), key)
        ]
        ratio = 0.34 if key == selected else 0.16
        fill = _mix_color(LAND_FILL, tints[key], ratio)
        if len(points) >= 3:
            pygame.draw.polygon(layer, fill, points)
    radius = max(3, int(_WORLD_TEX_W * 0.009))
    layer = pygame.transform.gaussian_blur(layer, radius)
    layer.blit(mask, (0, 0), special_flags=pygame.BLEND_RGBA_MULT)
    _store_cache(_TINT_LAYER_CACHE, cache_key, layer)
    return layer


def _world_slice_rect(
    chart: pygame.Rect, clip: pygame.Rect
) -> tuple[pygame.Rect | None, pygame.Rect | None]:
    """Исходный фрагмент мировой текстуры и его экранный прямоугольник."""

    if clip.width <= 0 or clip.height <= 0 or chart.width <= 0 or chart.height <= 0:
        return None, None
    x1 = (clip.left - chart.left) * _WORLD_TEX_W / chart.width
    y1 = (clip.top - chart.top) * _WORLD_TEX_H / chart.height
    x2 = (clip.right - chart.left) * _WORLD_TEX_W / chart.width
    y2 = (clip.bottom - chart.top) * _WORLD_TEX_H / chart.height
    tx1 = max(0, math.floor(x1) - 1)
    ty1 = max(0, math.floor(y1) - 1)
    tx2 = min(_WORLD_TEX_W, math.ceil(x2) + 1)
    ty2 = min(_WORLD_TEX_H, math.ceil(y2) + 1)
    if tx2 <= tx1 or ty2 <= ty1:
        return None, None
    src = pygame.Rect(tx1, ty1, tx2 - tx1, ty2 - ty1)
    dx1 = round(chart.left + src.left * chart.width / _WORLD_TEX_W)
    dx2 = round(chart.left + src.right * chart.width / _WORLD_TEX_W)
    dy1 = round(chart.top + src.top * chart.height / _WORLD_TEX_H)
    dy2 = round(chart.top + src.bottom * chart.height / _WORLD_TEX_H)
    dest = pygame.Rect(
        dx1,
        dy1,
        max(1, dx2 - dx1),
        max(1, dy2 - dy1),
    )
    return src, dest


def _scaled_world_slice(
    world_surface: pygame.Surface,
    src: pygame.Rect,
    dest: pygame.Rect,
) -> pygame.Surface:
    piece = world_surface.subsurface(src)
    if piece.get_size() == dest.size:
        return piece.copy()
    return pygame.transform.smoothscale(piece, dest.size)


def _draw_land_borders(
    surface: pygame.Surface,
    chart: pygame.Rect,
    dest: pygame.Rect,
    mask_piece: pygame.Surface,
    region_shapes,
    selected: str | None,
    order: tuple[str, ...],
) -> None:
    """Чёткие ломаные государственные границы поверх тонировки."""

    border_keys = [
        key for key in (order or tuple(region_shapes)) if key in region_shapes
    ]
    if not border_keys:
        return
    borders = pygame.Surface(dest.size, pygame.SRCALPHA)
    borders.fill((0, 0, 0, 0))
    ordered = [key for key in border_keys if key != selected]
    if selected in border_keys:
        ordered.append(selected)
    for key in ordered:
        points = jagged_polygon(chart, list(region_shapes[key]), key=key)
        local = [(x - dest.left, y - dest.top) for x, y in points]
        if len(local) < 3:
            continue
        if key == selected:
            pygame.draw.lines(borders, (54, 32, 16, 255), True, local, 6)
            pygame.draw.lines(borders, (248, 204, 108, 255), True, local, 3)
        else:
            pygame.draw.lines(borders, (58, 36, 20, 255), True, local, 4)
            pygame.draw.lines(borders, (248, 228, 192, 245), True, local, 1)
    borders.blit(mask_piece, (0, 0), special_flags=pygame.BLEND_RGBA_MULT)
    surface.blit(borders, dest.topleft)


def _backdrop_world() -> pygame.Surface | None:
    """Мировая текстура подложки карты из ``assets/<backdrop>`` (или ``None``)."""

    if not BACKDROP:
        return None
    source = assets.raw(BACKDROP)
    if source is None:
        return None
    cache_key = (id(source), _WORLD_TEX_W, _WORLD_TEX_H)
    cached = _BACKDROP_CACHE.get(cache_key)
    if cached is not None:
        return cached
    if source.get_size() == _WORLD_TEX_RECT.size:
        world = source.copy()
    else:
        world = pygame.transform.smoothscale(source, _WORLD_TEX_RECT.size)
    _store_cache(_BACKDROP_CACHE, cache_key, world)
    return world


def has_backdrop() -> bool:
    """Доступна ли рисованная подложка карты вместо векторной суши."""

    return _backdrop_world() is not None


def draw_backdrop(
    surface: pygame.Surface,
    chart: pygame.Rect,
    *,
    region_shapes: dict[str, list[tuple[float, float]]] | None = None,
    selected: str | None = None,
    land_shapes=(),
    land_holes=(),
) -> bool:
    """Рисует ``backdrop`` карты и мягко подсвечивает выбранную державу.

    Подложка масштабируется через общую мировую текстуру и режется по
    видимой области, поэтому сохраняет чёткость при зуме и панораме.
    Возвращает ``False``, если ассет недоступен и экран должен откатиться
    на старую векторную отрисовку.
    """

    world = _backdrop_world()
    if world is None:
        return False
    clip = chart.clip(surface.get_clip())
    if clip.width <= 0 or clip.height <= 0:
        return True
    src, dest = _world_slice_rect(chart, clip)
    if src is None or dest is None:
        return True
    piece = _scaled_world_slice(world, src, dest)
    surface.blit(piece, dest.topleft)

    if (
        selected
        and region_shapes
        and selected in region_shapes
        and len(region_shapes[selected]) >= 3
    ):
        overlay = pygame.Surface(dest.size, pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 0))
        points = polygon(chart, list(region_shapes[selected]), iterations=0)
        local = [(x - dest.left, y - dest.top) for x, y in points]
        if len(points) >= 3:
            pygame.draw.polygon(overlay, (248, 214, 130, 34), local)
            pygame.draw.lines(
                overlay, (255, 232, 168, 235), True, local, 3
            )
            if land_shapes:
                mask = _world_mask(land_shapes, land_holes)
                mask_piece = _scaled_world_slice(mask, src, dest)
                overlay.blit(
                    mask_piece,
                    (0, 0),
                    special_flags=pygame.BLEND_RGBA_MULT,
                )
            surface.blit(overlay, dest.topleft)
    return True


def draw_land(
    surface: pygame.Surface,
    chart: pygame.Rect,
    *,
    land_shapes,
    land_holes=(),
    region_shapes: dict[str, list[tuple[float, float]]] | None = None,
    tints: dict[str, tuple[int, int, int]] | None = None,
    selected: str | None = None,
    order: tuple[str, ...] = (),
) -> None:
    """Рисует сушу с просветами морей и (опционально) владения держав.

    Тонировка регионов мягкая и обрезается по маске суши. Государственные
    границы рисуются поверх неё чёткими ломаными линиями (соединениями
    прямых отрезков) и тоже обрезаются по контуру суши.
    """

    clip = chart.clip(surface.get_clip())
    if clip.width <= 0 or clip.height <= 0:
        return
    src, dest = _world_slice_rect(chart, clip)
    if src is None or dest is None:
        return
    mask = _world_mask(land_shapes, land_holes)
    mask_piece = _scaled_world_slice(mask, src, dest)

    shadow = _tinted_copy(mask_piece, LAND_SHADOW)
    surface.blit(shadow, (dest.left + 3, dest.top + 4))

    if region_shapes and tints:
        texture = _region_tint_layer(
            region_shapes, tints, selected, order, mask
        )
    else:
        texture = _solid_land_texture(mask)
    land_piece = _scaled_world_slice(texture, src, dest)
    surface.blit(land_piece, dest.topleft)

    if region_shapes and tints:
        _draw_land_borders(
            surface,
            chart,
            dest,
            mask_piece,
            region_shapes,
            selected,
            order,
        )

    for shape in land_shapes:
        points = polygon(chart, list(shape), iterations=0)
        if len(points) >= 3:
            pygame.draw.polygon(surface, LAND_OUTLINE, points, width=3)
    for shape in land_holes:
        points = polygon(chart, list(shape), iterations=0)
        if len(points) >= 3:
            pygame.draw.polygon(surface, LAND_OUTLINE, points, width=2)


def draw_fog(
    surface: pygame.Surface,
    chart: pygame.Rect,
    region_shapes,
    visibility: dict[str, float],
    *,
    order: tuple[str, ...] = (),
    land_shapes=(),
    land_holes=(),
    selected: str | None = None,
) -> None:
    """Лёгкий туман частичной наблюдаемости поверх владений держав.

    Затемнение и штриховка накладываются только на земли с неполной
    видимостью; населённые пункты и подписи рисуются позже и не скрываются.
    """

    if not region_shapes or not visibility:
        return
    keys = [
        key
        for key in (order or tuple(region_shapes))
        if key in region_shapes and visibility.get(key, 1.0) < 0.999
    ]
    if not keys:
        return
    clip = chart.clip(surface.get_clip())
    if clip.width <= 0 or clip.height <= 0:
        return
    src, dest = _world_slice_rect(chart, clip)
    if src is None or dest is None:
        return

    fog = pygame.Surface(dest.size, pygame.SRCALPHA)
    fog.fill((0, 0, 0, 0))
    hatch_mask = pygame.Surface(dest.size, pygame.SRCALPHA)
    hatch_mask.fill((0, 0, 0, 0))
    any_fog = False
    for key in keys:
        level = max(0.0, min(1.0, float(visibility.get(key, 0.35))))
        polygon_points = jagged_polygon(chart, list(region_shapes[key]), key=key)
        if len(polygon_points) < 3:
            continue
        local = [(x - dest.left, y - dest.top) for x, y in polygon_points]
        alpha = int(max(16, min(120, (1.0 - level) * 125)))
        fill = (22, 28, 40, alpha)
        if key == selected:
            fill = (22, 28, 40, min(130, alpha + 14))
        pygame.draw.polygon(fog, fill, local)
        if level < 0.7:
            pygame.draw.polygon(hatch_mask, (255, 255, 255, 255), local)
        any_fog = True
    if not any_fog:
        return

    hatch = pygame.Surface(dest.size, pygame.SRCALPHA)
    hatch.fill((0, 0, 0, 0))
    step = 12
    color = (12, 16, 24, 58)
    for offset in range(-dest.height, dest.width + dest.height, step):
        pygame.draw.line(
            hatch,
            color,
            (offset, 0),
            (offset + dest.height, dest.height),
            1,
        )
    hatch.blit(hatch_mask, (0, 0), special_flags=pygame.BLEND_RGBA_MULT)
    fog.blit(hatch, (0, 0))

    if land_shapes:
        mask = _world_mask(land_shapes, land_holes)
        mask_piece = _scaled_world_slice(mask, src, dest)
        fog.blit(mask_piece, (0, 0), special_flags=pygame.BLEND_RGBA_MULT)
    surface.blit(fog, dest.topleft)


def _fallback_sprite_rect(
    chart: pygame.Rect, x: float, y: float, width: float
) -> pygame.Rect:
    target_w = max(1, int(width * chart.width))
    target_h = max(1, int(target_w * 0.7))
    center = point(chart, x, y)
    return pygame.Rect(
        center[0] - target_w // 2,
        center[1] - target_h // 2,
        target_w,
        target_h,
    )


def _draw_relief_sprite(
    surface: pygame.Surface,
    chart: pygame.Rect,
    fonts,
    sprite: str,
    x: float,
    y: float,
    width: float,
) -> None:
    rect = _sprite_rect(chart, sprite, x, y, width)
    clip = surface.get_clip()
    if rect is not None:
        if rect.colliderect(clip):
            assets.draw_tile(surface, sprite, rect)
        return
    if fonts is not None:
        fallback = _fallback_sprite_rect(chart, x, y, width)
        if fallback.colliderect(clip):
            ui.draw_placeholder(
                surface,
                fonts,
                fallback,
                ui.sprite_label(sprite),
                (116, 84, 54),
                11,
            )


def draw_relief(
    surface: pygame.Surface, chart: pygame.Rect, fonts=None
) -> None:
    """Озёра, реки, горы и леса из ``map_tiles.png``."""

    for sprite, x, y, width in LAKES:
        _draw_relief_sprite(surface, chart, fonts, sprite, x, y, width)
    for river in RIVERS:
        points = polygon(chart, list(river), iterations=2)
        if len(points) >= 2:
            pygame.draw.lines(surface, RIVER_COLOR, False, points, 3)
            pygame.draw.lines(surface, RIVER_LIGHT, False, points, 1)
    for sprite, x, y, width in MOUNTAINS:
        _draw_relief_sprite(surface, chart, fonts, sprite, x, y, width)
    for sprite, x, y, width in FORESTS:
        _draw_relief_sprite(surface, chart, fonts, sprite, x, y, width)


def draw_roads(
    surface: pygame.Surface,
    centers: dict[str, tuple[int, int]],
    roads,
    *,
    selected: str | None,
) -> None:
    """Рисует пунктирные дороги, выделяя маршруты выбранной державы."""

    for left, right in roads:
        if left not in centers or right not in centers:
            continue
        highlighted = selected in (left, right)
        dashed_line(
            surface,
            (176, 128, 46) if highlighted else (116, 84, 54),
            centers[left],
            centers[right],
            width=2,
            dash=8,
            gap=6,
        )
