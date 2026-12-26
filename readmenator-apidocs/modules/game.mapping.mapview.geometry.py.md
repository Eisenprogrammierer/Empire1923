# `game.mapping.mapview.geometry`

> Source: [game/mapping/mapview/geometry.py:1](../../game/mapping/mapview/geometry.py#L1) | language `py` | coverage 100.0% | [API index](../index.md)

Геометрия карты: проекция, сглаживание, контуры и пунктир.

Выделено из `[`game.mapping.mapview`](game.mapping.mapview.__init__.py.md)`: чистые функции перевода нормализованных
координат в пиксели, проверки попадания, сглаживания и ломаных.

## Contents

- **Functions:** [`shade`](#shade), [`smooth`](#smooth), [`fit_chart`](#fit_chart), [`point`](#point), [`polygon`](#polygon), [`point_in_polygon`](#point_in_polygon), [`point_on_land`](#point_on_land), [`jagged_shape`](#jagged_shape), [`jagged_polygon`](#jagged_polygon), [`dashed_line`](#dashed_line)

## Call Graph

Solid arrows stay in this module, dashed arrows leave it.

```mermaid
flowchart LR
    n_game_mapping_mapview_geometry_py__polygon(["polygon"])
    n_game_mapping_mapview_geometry_py__point(["point"])
    n_game_mapping_mapview_geometry_py__smooth(["smooth"])
    n_game_mapping_mapview_geometry_py__point_on_land(["point_on_land"])
    n_game_mapping_mapview_geometry_py__point_in_polygon(["point_in_polygon"])
    n_game_mapping_mapview_geometry_py__jagged_polygon(["jagged_polygon"])
    n_game_mapping_mapview_geometry_py__jagged_shape(["jagged_shape"])
    n_game_mapping_mapview_geometry_py__polygon --> n_game_mapping_mapview_geometry_py__point
    n_game_mapping_mapview_geometry_py__polygon --> n_game_mapping_mapview_geometry_py__smooth
    n_game_mapping_mapview_geometry_py__point_on_land --> n_game_mapping_mapview_geometry_py__point_in_polygon
    n_game_mapping_mapview_geometry_py__point_on_land --> n_game_mapping_mapview_geometry_py__polygon
    n_game_mapping_mapview_geometry_py__jagged_polygon --> n_game_mapping_mapview_geometry_py__jagged_shape
    n_game_mapping_mapview_geometry_py__jagged_polygon --> n_game_mapping_mapview_geometry_py__point
    n_game_mapping_mapview_geometry_py__jagged_polygon --> n_game_mapping_mapview_geometry_py__smooth
```

## Functions

<a id="shade"></a>

### `shade`

`function` | [game/mapping/mapview/geometry.py:18](../../game/mapping/mapview/geometry.py#L18)

```python
def shade(color: tuple[int, int, int], factor: float) -> tuple[int, int, int]
```

Умножает каналы цвета на коэффициент с обрезкой по диапазону 0…255.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `color` | `tuple[int, int, int]` |  |  |
| `factor` | `float` |  |  |

**Returns:** `tuple[int, int, int]`

---

<a id="smooth"></a>

### `smooth`

`function` | [game/mapping/mapview/geometry.py:24](../../game/mapping/mapview/geometry.py#L24)

```python
def smooth(points: list[tuple[float, float]], iterations: int = 2) -> list[tuple[float, float]]
```

Сглаживает ломаную итерациями срезания углов Чакина.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `points` | `list[tuple[float, float]]` |  |  |
| `iterations` | `int` | `2` |  |

**Returns:** `list[tuple[float, float]]`

*Called by:* [`jagged_polygon`](#jagged_polygon), [`polygon`](#polygon)

---

<a id="fit_chart"></a>

### `fit_chart`

`function` | [game/mapping/mapview/geometry.py:52](../../game/mapping/mapview/geometry.py#L52)

```python
def fit_chart(rect: pygame.Rect) -> pygame.Rect
```

Вписывает карту с пропорциями холста в прямоугольник.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `rect` | `pygame.Rect` |  |  |

**Returns:** `pygame.Rect`

---

<a id="point"></a>

### `point`

`function` | [game/mapping/mapview/geometry.py:66](../../game/mapping/mapview/geometry.py#L66)

```python
def point(chart: pygame.Rect, nx: float, ny: float) -> tuple[int, int]
```

Переводит нормализованную точку карты в пиксели прямоугольника.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `chart` | `pygame.Rect` |  |  |
| `nx` | `float` |  |  |
| `ny` | `float` |  |  |

**Returns:** `tuple[int, int]`

*Called by:* [`SettlementPlateLayout.layout`](game.mapping.map_labels.py.md#settlementplatelayout-layout), [`MapCamera.world_to_screen`](game.mapping.mapview.core.py.md#mapcamera-world_to_screen), [`jagged_polygon`](#jagged_polygon), [`polygon`](#polygon), [`draw_sea`](game.mapping.mapview.scene.py.md#draw_sea), [`draw_sea_labels`](game.mapping.mapview.scene.py.md#draw_sea_labels)

---

<a id="polygon"></a>

### `polygon`

`function` | [game/mapping/mapview/geometry.py:75](../../game/mapping/mapview/geometry.py#L75)

```python
def polygon(chart: pygame.Rect, points: list[tuple[float, float]], *, iterations: int = 2) -> list[tuple[int, int]]
```

Строит экранный многоугольник; ``iterations=0`` сохраняет вершины.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `chart` | `pygame.Rect` |  |  |
| `points` | `list[tuple[float, float]]` |  |  |
| `iterations` | `int` | `2` |  |

**Returns:** `list[tuple[int, int]]`

*Calls:* [`point`](#point), [`smooth`](#smooth)

*Called by:* [`point_on_land`](#point_on_land), [`draw_backdrop`](game.mapping.mapview.scene.py.md#draw_backdrop), [`draw_land`](game.mapping.mapview.scene.py.md#draw_land), [`draw_relief`](game.mapping.mapview.scene.py.md#draw_relief)

---

<a id="point_in_polygon"></a>

### `point_in_polygon`

`function` | [game/mapping/mapview/geometry.py:87](../../game/mapping/mapview/geometry.py#L87)

```python
def point_in_polygon(pos: tuple[int, int], shape: list[tuple[int, int]]) -> bool
```

Проверяет попадание точки в многоугольник трассировкой луча.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `pos` | `tuple[int, int]` |  |  |
| `shape` | `list[tuple[int, int]]` |  |  |

**Returns:** `bool`

*Called by:* [`point_on_land`](#point_on_land)

---

<a id="point_on_land"></a>

### `point_on_land`

`function` | [game/mapping/mapview/geometry.py:105](../../game/mapping/mapview/geometry.py#L105)

```python
def point_on_land(chart: pygame.Rect, pos: tuple[int, int], land_shapes, land_holes=()) -> bool
```

Лежит ли точка на суше (внешние контуры минус морские просветы).

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `chart` | `pygame.Rect` |  |  |
| `pos` | `tuple[int, int]` |  |  |
| `land_shapes` |  |  |  |
| `land_holes` |  | `()` |  |

**Returns:** `bool`

*Calls:* [`point_in_polygon`](#point_in_polygon), [`polygon`](#polygon)

---

<a id="jagged_shape"></a>

### `jagged_shape`

`function` | [game/mapping/mapview/geometry.py:204](../../game/mapping/mapview/geometry.py#L204)

```python
def jagged_shape(points: list[tuple[float, float]], key: str = '', *, seed: int | None = None, spacing: float = 0.075, amplitude: float = 0.016) -> list[tuple[float, float]]
```

Ломаная граница: детерминированно дробит рёбра и добавляет изломы.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `points` | `list[tuple[float, float]]` |  |  |
| `key` | `str` | `''` |  |
| `seed` | `int \| None` | `None` |  |
| `spacing` | `float` | `0.075` |  |
| `amplitude` | `float` | `0.016` |  |

**Returns:** `list[tuple[float, float]]`

*Called by:* [`jagged_polygon`](#jagged_polygon)

---

<a id="jagged_polygon"></a>

### `jagged_polygon`

`function` | [game/mapping/mapview/geometry.py:222](../../game/mapping/mapview/geometry.py#L222)

```python
def jagged_polygon(chart: pygame.Rect, points: list[tuple[float, float]], key: str = '', *, iterations: int = 0) -> list[tuple[int, int]]
```

Экранные координаты ломаной границы региона.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `chart` | `pygame.Rect` |  |  |
| `points` | `list[tuple[float, float]]` |  |  |
| `key` | `str` | `''` |  |
| `iterations` | `int` | `0` |  |

**Returns:** `list[tuple[int, int]]`

*Calls:* [`jagged_shape`](#jagged_shape), [`point`](#point), [`smooth`](#smooth)

*Called by:* [`draw_fog`](game.mapping.mapview.scene.py.md#draw_fog)

---

<a id="dashed_line"></a>

### `dashed_line`

`function` | [game/mapping/mapview/geometry.py:235](../../game/mapping/mapview/geometry.py#L235)

```python
def dashed_line(surface: pygame.Surface, color: tuple[int, int, int], start: tuple[int, int], end: tuple[int, int], *, width: int = 2, dash: int = 8, gap: int = 6) -> None
```

Пунктир между двумя точками (дороги и морские пути).

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `surface` | `pygame.Surface` |  |  |
| `color` | `tuple[int, int, int]` |  |  |
| `start` | `tuple[int, int]` |  |  |
| `end` | `tuple[int, int]` |  |  |
| `width` | `int` | `2` |  |
| `dash` | `int` | `8` |  |
| `gap` | `int` | `6` |  |

*Called by:* [`draw_roads`](game.mapping.mapview.scene.py.md#draw_roads)

---
