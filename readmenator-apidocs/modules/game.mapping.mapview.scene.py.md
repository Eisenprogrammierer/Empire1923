# `game.mapping.mapview.scene`

> Source: [game/mapping/mapview/scene.py:1](../../game/mapping/mapview/scene.py#L1) | language `py` | coverage 100.0% | [API index](../index.md)

Отрисовка карты мира: море, подложка, суша, туман, рельеф и дороги.

Выделено из `[`game.mapping.mapview`](game.mapping.mapview.__init__.py.md)`: слои пергаментной карты и кэш мировой
текстуры. Опирается на геометрию из ``geometry`` и камеру из ``core``.

## Contents

- **Functions:** [`draw_sea`](#draw_sea), [`draw_sea_labels`](#draw_sea_labels), [`draw_neatline`](#draw_neatline), [`clear_map_cache`](#clear_map_cache), [`has_backdrop`](#has_backdrop), [`draw_backdrop`](#draw_backdrop), [`draw_land`](#draw_land), [`draw_fog`](#draw_fog), [`draw_relief`](#draw_relief), [`draw_roads`](#draw_roads)

## Call Graph

Solid arrows stay in this module, dashed arrows leave it.

```mermaid
flowchart LR
    n_game_mapping_mapview_scene_py__draw_sea(["draw_sea"])
    n_game_mapping_mapview_geometry_py__point["geometry.point"]
    n_game_mapping_mapview_scene_py__draw_sea_labels(["draw_sea_labels"])
    n_game_mapping_mapview_scene_py__draw_backdrop(["draw_backdrop"])
    n_game_mapping_mapview_geometry_py__polygon["geometry.polygon"]
    n_game_mapping_mapview_scene_py__draw_land(["draw_land"])
    n_game_mapping_mapview_scene_py__draw_fog(["draw_fog"])
    n_game_mapping_mapview_geometry_py__jagged_polygon["geometry.jagged_polygon"]
    n_game_mapping_mapview_scene_py__draw_relief(["draw_relief"])
    n_game_mapping_mapview_scene_py__draw_roads(["draw_roads"])
    n_game_mapping_mapview_geometry_py__dashed_line["geometry.dashed_line"]
    n_game_mapping_mapview_scene_py__draw_sea -.-> n_game_mapping_mapview_geometry_py__point
    n_game_mapping_mapview_scene_py__draw_sea_labels -.-> n_game_mapping_mapview_geometry_py__point
    n_game_mapping_mapview_scene_py__draw_backdrop -.-> n_game_mapping_mapview_geometry_py__polygon
    n_game_mapping_mapview_scene_py__draw_land -.-> n_game_mapping_mapview_geometry_py__polygon
    n_game_mapping_mapview_scene_py__draw_fog -.-> n_game_mapping_mapview_geometry_py__jagged_polygon
    n_game_mapping_mapview_scene_py__draw_relief -.-> n_game_mapping_mapview_geometry_py__polygon
    n_game_mapping_mapview_scene_py__draw_roads -.-> n_game_mapping_mapview_geometry_py__dashed_line
```

## Functions

<a id="draw_sea"></a>

### `draw_sea`

`function` | [game/mapping/mapview/scene.py:63](../../game/mapping/mapview/scene.py#L63)

```python
def draw_sea(surface: pygame.Surface, chart: pygame.Rect, fonts, sea_labels: tuple[tuple[str, float, float], ...] = (), *, compass: bool = True) -> None
```

Сетка, волны, компас и подписи морей внутри контура карты.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `surface` | `pygame.Surface` |  |  |
| `chart` | `pygame.Rect` |  |  |
| `fonts` |  |  |  |
| `sea_labels` | `tuple[tuple[str, float, float], ...]` | `()` |  |
| `compass` | `bool` | `True` |  |

*Calls:* [`point`](game.mapping.mapview.geometry.py.md#point)

---

<a id="draw_sea_labels"></a>

### `draw_sea_labels`

`function` | [game/mapping/mapview/scene.py:149](../../game/mapping/mapview/scene.py#L149)

```python
def draw_sea_labels(surface: pygame.Surface, chart: pygame.Rect, fonts, sea_labels) -> None
```

Подписи морей поверх суши и рельефа, чтобы берег их не перекрывал.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `surface` | `pygame.Surface` |  |  |
| `chart` | `pygame.Rect` |  |  |
| `fonts` |  |  |  |
| `sea_labels` |  |  |  |

*Calls:* [`point`](game.mapping.mapview.geometry.py.md#point)

---

<a id="draw_neatline"></a>

### `draw_neatline`

`function` | [game/mapping/mapview/scene.py:165](../../game/mapping/mapview/scene.py#L165)

```python
def draw_neatline(surface: pygame.Surface, chart: pygame.Rect) -> None
```

Двойная рамка карты, аккуратно замыкающая обрезанные края суши.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `surface` | `pygame.Surface` |  |  |
| `chart` | `pygame.Rect` |  |  |

---

<a id="clear_map_cache"></a>

### `clear_map_cache`

`function` | [game/mapping/mapview/scene.py:198](../../game/mapping/mapview/scene.py#L198)

```python
def clear_map_cache() -> None
```

Сбрасывает кэш отрисовки карты (например, после смены ассетов).

---

<a id="has_backdrop"></a>

### `has_backdrop`

`function` | [game/mapping/mapview/scene.py:421](../../game/mapping/mapview/scene.py#L421)

```python
def has_backdrop() -> bool
```

Доступна ли рисованная подложка карты вместо векторной суши.

**Returns:** `bool`

---

<a id="draw_backdrop"></a>

### `draw_backdrop`

`function` | [game/mapping/mapview/scene.py:427](../../game/mapping/mapview/scene.py#L427)

```python
def draw_backdrop(surface: pygame.Surface, chart: pygame.Rect, *, region_shapes: dict[str, list[tuple[float, float]]] | None = None, selected: str | None = None, land_shapes=(), land_holes=()) -> bool
```

Рисует ``backdrop`` карты и мягко подсвечивает выбранную державу.

Подложка масштабируется через общую мировую текстуру и режется по
видимой области, поэтому сохраняет чёткость при зуме и панораме.
Возвращает ``False``, если ассет недоступен и экран должен откатиться
на старую векторную отрисовку.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `surface` | `pygame.Surface` |  |  |
| `chart` | `pygame.Rect` |  |  |
| `region_shapes` | `dict[str, list[tuple[float, float]]] \| None` | `None` |  |
| `selected` | `str \| None` | `None` |  |
| `land_shapes` |  | `()` |  |
| `land_holes` |  | `()` |  |

**Returns:** `bool`

*Calls:* [`polygon`](game.mapping.mapview.geometry.py.md#polygon)

---

<a id="draw_land"></a>

### `draw_land`

`function` | [game/mapping/mapview/scene.py:483](../../game/mapping/mapview/scene.py#L483)

```python
def draw_land(surface: pygame.Surface, chart: pygame.Rect, *, land_shapes, land_holes=(), region_shapes: dict[str, list[tuple[float, float]]] | None = None, tints: dict[str, tuple[int, int, int]] | None = None, selected: str | None = None, order: tuple[str, ...] = ()) -> None
```

Рисует сушу с просветами морей и (опционально) владения держав.

Тонировка регионов мягкая и обрезается по маске суши. Государственные
границы рисуются поверх неё чёткими ломаными линиями (соединениями
прямых отрезков) и тоже обрезаются по контуру суши.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `surface` | `pygame.Surface` |  |  |
| `chart` | `pygame.Rect` |  |  |
| `land_shapes` |  |  |  |
| `land_holes` |  | `()` |  |
| `region_shapes` | `dict[str, list[tuple[float, float]]] \| None` | `None` |  |
| `tints` | `dict[str, tuple[int, int, int]] \| None` | `None` |  |
| `selected` | `str \| None` | `None` |  |
| `order` | `tuple[str, ...]` | `()` |  |

*Calls:* [`polygon`](game.mapping.mapview.geometry.py.md#polygon)

---

<a id="draw_fog"></a>

### `draw_fog`

`function` | [game/mapping/mapview/scene.py:543](../../game/mapping/mapview/scene.py#L543)

```python
def draw_fog(surface: pygame.Surface, chart: pygame.Rect, region_shapes, visibility: dict[str, float], *, order: tuple[str, ...] = (), land_shapes=(), land_holes=(), selected: str | None = None) -> None
```

Лёгкий туман частичной наблюдаемости поверх владений держав.

Затемнение и штриховка накладываются только на земли с неполной
видимостью; населённые пункты и подписи рисуются позже и не скрываются.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `surface` | `pygame.Surface` |  |  |
| `chart` | `pygame.Rect` |  |  |
| `region_shapes` |  |  |  |
| `visibility` | `dict[str, float]` |  |  |
| `order` | `tuple[str, ...]` | `()` |  |
| `land_shapes` |  | `()` |  |
| `land_holes` |  | `()` |  |
| `selected` | `str \| None` | `None` |  |

*Calls:* [`jagged_polygon`](game.mapping.mapview.geometry.py.md#jagged_polygon)

---

<a id="draw_relief"></a>

### `draw_relief`

`function` | [game/mapping/mapview/scene.py:662](../../game/mapping/mapview/scene.py#L662)

```python
def draw_relief(surface: pygame.Surface, chart: pygame.Rect, fonts=None) -> None
```

Озёра, реки, горы и леса из ``map_tiles.png``.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `surface` | `pygame.Surface` |  |  |
| `chart` | `pygame.Rect` |  |  |
| `fonts` |  | `None` |  |

*Calls:* [`polygon`](game.mapping.mapview.geometry.py.md#polygon)

---

<a id="draw_roads"></a>

### `draw_roads`

`function` | [game/mapping/mapview/scene.py:680](../../game/mapping/mapview/scene.py#L680)

```python
def draw_roads(surface: pygame.Surface, centers: dict[str, tuple[int, int]], roads, *, selected: str | None) -> None
```

Рисует пунктирные дороги, выделяя маршруты выбранной державы.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `surface` | `pygame.Surface` |  |  |
| `centers` | `dict[str, tuple[int, int]]` |  |  |
| `roads` |  |  |  |
| `selected` | `str \| None` |  |  |

*Calls:* [`dashed_line`](game.mapping.mapview.geometry.py.md#dashed_line)

---
