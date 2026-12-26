"""Геометрия карты Европы 1923 года в духе вселенной Youjo Senki.

Очертания держав, береговые линии, якоря столиц, дороги и размещение
декораций (гор, лесов, озёр и рек) загружаются из ``configs/map.json``.
Модуль не импортирует pygame: экран лишь переводит нормализованные
координаты в пиксели.
"""

from __future__ import annotations

from typing import Any

from game.core.content import load_shipped, load_validated
from game.core.validation import integer, mapping, number, sequence, text


def _point(value: Any, where: str) -> tuple[float, float]:
    """Проверяет пару координат и возвращает её как кортеж float."""

    entry = sequence(value, where)
    if len(entry) != 2:
        raise ValueError(f"{where}: ожидались две координаты")
    return (
        number(entry[0], f"{where}[0]"),
        number(entry[1], f"{where}[1]"),
    )


def _polygon(value: Any, where: str) -> list[tuple[float, float]]:
    """Проверяет многоугольник из пар координат."""

    items = sequence(value, where)
    if len(items) < 3:
        raise ValueError(f"{where}: нужно не меньше трёх вершин")
    return [
        _point(item, f"{where}[{index}]")
        for index, item in enumerate(items)
    ]


def _sprites(value: Any, field: str) -> None:
    """Проверяет список декораций (гор, лесов, озёр)."""

    items = sequence(value, f"map: {field}")
    for index, item in enumerate(items):
        entry = mapping(item, f"map: {field}[{index}]")
        for key in ("sprite", "x", "y", "width"):
            if key not in entry:
                raise ValueError(
                    f"map: {field}[{index}]: отсутствует поле «{key}»"
                )
        text(entry["sprite"], f"map: {field}[{index}].sprite")
        number(entry["x"], f"map: {field}[{index}].x", minimum=0, maximum=1)
        number(entry["y"], f"map: {field}[{index}].y", minimum=0, maximum=1)
        number(entry["width"], f"map: {field}[{index}].width", minimum=0)


def _rivers(value: Any) -> None:
    """Проверяет список рек как ломаных из координат."""

    rivers = sequence(value, "map: rivers")
    for index, river in enumerate(rivers):
        points = sequence(river, f"map: rivers[{index}]")
        if len(points) < 2:
            raise ValueError(f"map: rivers[{index}]: нужно не меньше двух точек")
        for point_index, item in enumerate(points):
            _point(item, f"map: rivers[{index}][{point_index}]")


def _parse_map(data: dict[str, Any]) -> dict[str, Any]:
    """Проверяет карту мира и возвращает её без изменений."""

    data = mapping(data, "map")
    canvas = mapping(data.get("canvas", {}), "map: canvas")
    for key in ("width", "height"):
        if key not in canvas:
            raise ValueError(f"map: отсутствует поле canvas.{key}")
        integer(canvas[key], f"map: canvas.{key}", minimum=1)

    if "backdrop" in data:
        text(data["backdrop"], "map: backdrop")

    for field in ("land_shapes", "land_holes"):
        if field in data:
            items = sequence(data[field], f"map: {field}", non_empty=False)
            for index, shape in enumerate(items):
                _polygon(shape, f"map: {field}[{index}]")

    # Контуры регионов и якоря столиц необязательно должны покрывать все
    # державы: новую державу можно добавить в nations.json и провинции раньше,
    # чем будет нарисован её регион. Пропуски затем показывает map_audit.
    shapes = mapping(
        data.get("region_shapes", {}), "map: region_shapes", non_empty=False
    )
    for key, polygon in shapes.items():
        text(key, "map: region_shapes: ключ")
        _polygon(polygon, f"map: region_shapes.{key}")

    anchors = mapping(
        data.get("capital_anchors", {}), "map: capital_anchors", non_empty=False
    )
    for key, point_value in anchors.items():
        text(key, "map: capital_anchors: ключ")
        _point(point_value, f"map: capital_anchors.{key}")

    if "roads" in data:
        roads = sequence(data["roads"], "map: roads", non_empty=False)
        for index, road in enumerate(roads):
            entry = sequence(road, f"map: roads[{index}]")
            if len(entry) != 2:
                raise ValueError(
                    f"map: дорога {index} должна соединять две державы"
                )
            for part, item in enumerate(entry):
                text(item, f"map: roads[{index}][{part}]")

    for field in ("mountains", "forests", "lakes"):
        if field in data:
            _sprites(data[field], field)
    if "rivers" in data:
        _rivers(data["rivers"])
    if "sea_labels" in data:
        labels = sequence(data["sea_labels"], "map: sea_labels", non_empty=False)
        for index, item in enumerate(labels):
            entry = sequence(item, f"map: sea_labels[{index}]")
            if len(entry) != 3:
                raise ValueError(
                    f"map: подпись моря {index} должна содержать название и координаты"
                )
            text(entry[0], f"map: sea_labels[{index}][0]")
            _point(entry[1:], f"sea_labels[{index}]")
    return data


def _load_default_map() -> dict[str, Any]:
    """Снимок ``configs/map.json`` с откатом на упакованный default.

    Благодаря снимку ``DEFAULT_MAP`` совпадает с действующим конфигом и
    остаётся безопасным фоллбеком: если JSON повреждён, берётся копия из
    ``game/defaults/map.json``. Это убирает ручную синхронизацию двух
    больших словарей при правке геометрии.
    """

    return load_shipped("map", _parse_map)


DEFAULT_MAP: dict[str, Any] = _load_default_map()


MAP = load_validated(
    "map",
    DEFAULT_MAP,
    _parse_map,
    fallback_note="Используется встроенная карта мира.",
)
CANVAS_W: int = int(MAP["canvas"]["width"])
CANVAS_H: int = int(MAP["canvas"]["height"])
BACKDROP: str = str(MAP.get("backdrop", ""))
REGION_SHAPES: dict[str, list[tuple[float, float]]] = {
    str(key): _polygon(polygon, f"region_shapes.{key}")
    for key, polygon in MAP["region_shapes"].items()
}
CAPITAL_ANCHORS: dict[str, tuple[float, float]] = {
    str(key): _point(point, f"capital_anchors.{key}")
    for key, point in MAP["capital_anchors"].items()
}
ROADS: tuple[tuple[str, str], ...] = tuple(
    (str(road[0]), str(road[1])) for road in MAP["roads"]
)
LAND_SHAPES: tuple[list[tuple[float, float]], ...] = tuple(
    _polygon(polygon, f"land_shapes[{index}]")
    for index, polygon in enumerate(MAP.get("land_shapes", []))
)
LAND_HOLES: tuple[list[tuple[float, float]], ...] = tuple(
    _polygon(polygon, f"land_holes[{index}]")
    for index, polygon in enumerate(MAP.get("land_holes", []))
)


def _decor(field: str) -> tuple[tuple[str, float, float, float], ...]:
    result: list[tuple[str, float, float, float]] = []
    for item in MAP.get(field, []):
        result.append(
            (
                str(item["sprite"]),
                float(item["x"]),
                float(item["y"]),
                float(item["width"]),
            )
        )
    return tuple(result)


MOUNTAINS = _decor("mountains")
FORESTS = _decor("forests")
LAKES = _decor("lakes")
RIVERS: tuple[tuple[tuple[float, float], ...], ...] = tuple(
    tuple((float(point[0]), float(point[1])) for point in river)
    for river in MAP.get("rivers", [])
)
SEA_LABELS: tuple[tuple[str, float, float], ...] = tuple(
    (str(item[0]), float(item[1]), float(item[2]))
    for item in MAP.get("sea_labels", [])
)
