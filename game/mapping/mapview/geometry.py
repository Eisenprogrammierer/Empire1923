"""Геометрия карты: проекция, сглаживание, контуры и пунктир.

Выделено из ``game.mapping.mapview``: чистые функции перевода нормализованных
координат в пиксели, проверки попадания, сглаживания и ломаных.
"""

from __future__ import annotations

import itertools
import math
from functools import lru_cache

import pygame

from game.world.mapdata import CANVAS_H, CANVAS_W


def shade(color: tuple[int, int, int], factor: float) -> tuple[int, int, int]:
    """Умножает каналы цвета на коэффициент с обрезкой по диапазону 0…255."""

    return tuple(max(0, min(255, int(channel * factor))) for channel in color)


def smooth(
    points: list[tuple[float, float]], iterations: int = 2
) -> list[tuple[float, float]]:
    """Сглаживает ломаную итерациями срезания углов Чакина."""

    result = list(points)
    for _ in range(iterations):
        if len(result) < 3:
            break
        smoothed = [result[0]]
        for left, right in itertools.pairwise(result):
            smoothed.append(
                (
                    left[0] * 0.75 + right[0] * 0.25,
                    left[1] * 0.75 + right[1] * 0.25,
                )
            )
            smoothed.append(
                (
                    left[0] * 0.25 + right[0] * 0.75,
                    left[1] * 0.25 + right[1] * 0.75,
                )
            )
        smoothed.append(result[-1])
        result = smoothed
    return result


def fit_chart(rect: pygame.Rect) -> pygame.Rect:
    """Вписывает карту с пропорциями холста в прямоугольник."""

    scale = min(rect.width / CANVAS_W, rect.height / CANVAS_H)
    width = max(1, int(CANVAS_W * scale))
    height = max(1, int(CANVAS_H * scale))
    return pygame.Rect(
        rect.centerx - width // 2,
        rect.centery - height // 2,
        width,
        height,
    )


def point(chart: pygame.Rect, nx: float, ny: float) -> tuple[int, int]:
    """Переводит нормализованную точку карты в пиксели прямоугольника."""

    return (
        chart.left + int(nx * chart.width),
        chart.top + int(ny * chart.height),
    )


def polygon(
    chart: pygame.Rect,
    points: list[tuple[float, float]],
    *,
    iterations: int = 2,
) -> list[tuple[int, int]]:
    """Строит экранный многоугольник; ``iterations=0`` сохраняет вершины."""

    shape = smooth(list(points), iterations) if iterations else list(points)
    return [point(chart, nx, ny) for nx, ny in shape]


def point_in_polygon(
    pos: tuple[int, int], shape: list[tuple[int, int]]
) -> bool:
    """Проверяет попадание точки в многоугольник трассировкой луча."""

    x, y = pos
    inside = False
    count = len(shape)
    for index in range(count):
        x1, y1 = shape[index]
        x2, y2 = shape[(index + 1) % count]
        if (y1 > y) != (y2 > y):
            cross = (x2 - x1) * (y - y1) / (y2 - y1) + x1
            if x < cross:
                inside = not inside
    return inside


def point_on_land(
    chart: pygame.Rect,
    pos: tuple[int, int],
    land_shapes,
    land_holes=(),
) -> bool:
    """Лежит ли точка на суше (внешние контуры минус морские просветы)."""

    if not chart.collidepoint(pos):
        return False
    inside = any(
        point_in_polygon(pos, polygon(chart, list(shape), iterations=0))
        for shape in land_shapes
    )
    if not inside:
        return False
    return not any(
        point_in_polygon(pos, polygon(chart, list(shape), iterations=0))
        for shape in land_holes
    )


def _noise(seed: int, index: int) -> float:
    """Детерминированный псевдослучайный шум в диапазоне −1…1."""

    value = math.sin(seed * 12.9898 + index * 78.233 + 0.371) * 43758.5453
    fraction = value - math.floor(value)
    return fraction * 2.0 - 1.0


def _seed_for_key(key: str, points) -> int:
    if key:
        return sum((index + 1) * ord(char) for index, char in enumerate(key))
    return sum(
        round(coord * 1000) * (index + 1)
        for index, point_value in enumerate(points)
        for coord in point_value
    )


@lru_cache(maxsize=256)
def _jagged_points(
    points: tuple[tuple[float, float], ...],
    seed: int,
    spacing: float,
    amplitude: float,
) -> tuple[tuple[float, float], ...]:
    """Ломаная по рёбрам многоугольника: прямые отрезки с явными изломами.

    Точки на общем ребре двух регионов считаются в каноническом направлении
    (от меньшего конца к большему), поэтому соседние границы совпадают, а не
    рисуются двумя разными волнистыми линиями.
    """

    result: list[tuple[float, float]] = []
    count = len(points)
    for index in range(count):
        a = points[index]
        b = points[(index + 1) % count]
        result.append(a)
        dx = b[0] - a[0]
        dy = b[1] - a[1]
        length = math.hypot(dx, dy)
        if length < 0.045:
            continue
        segments = max(2, math.ceil(length / spacing))
        reverse = b < a
        if reverse:
            ca, cb = b, a
        else:
            ca, cb = a, b
        cdx = cb[0] - ca[0]
        cdy = cb[1] - ca[1]
        edge_seed = _seed_for_key("", (ca, cb)) + seed
        normal_x = -cdy / length
        normal_y = cdx / length
        max_amp = min(amplitude, length * 0.16)
        interior: list[tuple[float, float]] = []
        for step in range(1, segments):
            t = step / segments
            # Явный зигзаг: знак соседних изломов чередуется, поэтому
            # получаются именно прямые отрезки с острыми углами.
            sign = 1.0 if step % 2 else -1.0
            jitter = 0.10 * _noise(edge_seed, step * 5) / segments
            point_t = max(0.08, min(0.92, t + jitter))
            magnitude = 0.62 + 0.38 * abs(_noise(edge_seed, step * 11))
            offset = max_amp * magnitude * sign
            interior.append(
                (
                    ca[0] + cdx * point_t + normal_x * offset,
                    ca[1] + cdy * point_t + normal_y * offset,
                )
            )
        if reverse:
            interior.reverse()
        result.extend(interior)
    return tuple(result)


def jagged_shape(
    points: list[tuple[float, float]],
    key: str = "",
    *,
    seed: int | None = None,
    spacing: float = 0.075,
    amplitude: float = 0.016,
) -> list[tuple[float, float]]:
    """Ломаная граница: детерминированно дробит рёбра и добавляет изломы."""

    normalized = tuple((float(x), float(y)) for x, y in points)
    if len(normalized) < 3:
        return list(normalized)
    chosen_seed = _seed_for_key(key, normalized) if seed is None else int(seed)
    result = _jagged_points(normalized, chosen_seed, spacing, amplitude)
    return [(float(x), float(y)) for x, y in result]


def jagged_polygon(
    chart: pygame.Rect,
    points: list[tuple[float, float]],
    key: str = "",
    *,
    iterations: int = 0,
) -> list[tuple[int, int]]:
    """Экранные координаты ломаной границы региона."""

    shape = smooth(list(points), iterations) if iterations else list(points)
    return [point(chart, nx, ny) for nx, ny in jagged_shape(shape, key)]


def dashed_line(
    surface: pygame.Surface,
    color: tuple[int, int, int],
    start: tuple[int, int],
    end: tuple[int, int],
    *,
    width: int = 2,
    dash: int = 8,
    gap: int = 6,
) -> None:
    """Пунктир между двумя точками (дороги и морские пути)."""

    vector = pygame.math.Vector2(end[0] - start[0], end[1] - start[1])
    length = vector.length()
    if length <= 0:
        return
    direction = vector / length
    position = 0.0
    while position < length:
        finish = min(length, position + dash)
        begin = pygame.math.Vector2(start) + direction * position
        end_point = pygame.math.Vector2(start) + direction * finish
        pygame.draw.line(
            surface,
            color,
            (round(begin.x), round(begin.y)),
            (round(end_point.x), round(end_point.y)),
            width,
        )
        position += dash + gap
