# `game.mapping.mapview.core`

> Source: [game/mapping/mapview/core.py:1](../../game/mapping/mapview/core.py#L1) | language `py` | coverage 100.0% | [API index](../index.md)

Камера и навигация карты: масштаб, сдвиг и уровни детализации.

Выделено из `[`game.mapping.mapview`](game.mapping.mapview.__init__.py.md)`: константы палитры, пороги LOD,
`[`MapCamera`](#mapcamera)` и `[`MapViewport`](#mapviewport)` без отрисовки.

## Contents

- **Classes:** [`MapCamera`](#mapcamera), [`MapViewport`](#mapviewport)
- **Functions:** [`lod_level_for_zoom`](#lod_level_for_zoom), [`visible_tiers`](#visible_tiers), [`settlement_visible`](#settlement_visible), [`visible_provinces`](#visible_provinces), [`visible_settlements`](#visible_settlements)
- **Constants:** [`INK`](#ink), [`INK_SOFT`](#ink_soft), [`LAND_FILL`](#land_fill), [`LAND_SHADOW`](#land_shadow), [`LAND_OUTLINE`](#land_outline), [`SEA_GRID`](#sea_grid), [`RIVER_COLOR`](#river_color), [`RIVER_LIGHT`](#river_light), [`WAVE_COLOR`](#wave_color), [`LOD_LEVELS`](#lod_levels), [`LOD_THRESHOLDS`](#lod_thresholds), [`LOD_ZOOM`](#lod_zoom), [`LOD_ZOOM_THRESHOLDS`](#lod_zoom_thresholds), [`MAX_ZOOM`](#max_zoom)

## Type Diagram

```mermaid
classDiagram
    direction LR
    class MapCamera
    MapCamera : __init__()
    MapCamera : reset()
    MapCamera : clamp()
    MapCamera : chart_rect()
    MapCamera : world_to_screen()
    MapCamera : screen_to_world()
    MapCamera : zoom_at()
    MapCamera : zoom_by()
    MapCamera : pan_by()
    class MapViewport
    MapViewport : __init__()
    MapViewport : reset()
    MapViewport : zoom_at()
    MapViewport : pan_by()
    MapViewport : handle_event()
```

## Call Graph

Solid arrows stay in this module, dashed arrows leave it.

```mermaid
flowchart LR
    n_game_mapping_mapview_core_py__visible_tiers(["visible_tiers"])
    n_game_mapping_mapview_core_py__lod_level_for_zoom(["lod_level_for_zoom"])
    n_game_mapping_mapview_core_py__settlement_visible(["settlement_visible"])
    n_game_mapping_mapview_core_py__visible_provinces(["visible_provinces"])
    n_game_mapping_mapview_core_py__visible_settlements(["visible_settlements"])
    n_game_mapping_mapview_core_py__MapCamera___init__(["MapCamera.__init__"])
    n_game_mapping_mapview_core_py__MapCamera_clamp(["MapCamera.clamp"])
    n_game_mapping_mapview_core_py__MapCamera_world_to_screen(["MapCamera.world_to_screen"])
    n_game_mapping_mapview_core_py__MapCamera_chart_rect(["MapCamera.chart_rect"])
    n_game_mapping_mapview_core_py__MapCamera_screen_to_world(["MapCamera.screen_to_world"])
    n_game_mapping_mapview_core_py__MapCamera_zoom_at(["MapCamera.zoom_at"])
    n_game_mapping_mapview_core_py__MapCamera_zoom_by(["MapCamera.zoom_by"])
    n_game_mapping_mapview_core_py__MapCamera_pan_by(["MapCamera.pan_by"])
    n_game_mapping_mapview_core_py__MapViewport___init__(["MapViewport.__init__"])
    n_game_mapping_mapview_core_py__MapViewport_handle_event(["MapViewport.handle_event"])
    n_game_mapping_mapview_core_py__MapViewport_reset(["MapViewport.reset"])
    n_game_mapping_mapview_geometry_py__point["geometry.point"]
    n_game_mapping_mapview_core_py__visible_tiers --> n_game_mapping_mapview_core_py__lod_level_for_zoom
    n_game_mapping_mapview_core_py__settlement_visible --> n_game_mapping_mapview_core_py__lod_level_for_zoom
    n_game_mapping_mapview_core_py__visible_provinces --> n_game_mapping_mapview_core_py__settlement_visible
    n_game_mapping_mapview_core_py__visible_settlements --> n_game_mapping_mapview_core_py__settlement_visible
    n_game_mapping_mapview_core_py__MapCamera___init__ --> n_game_mapping_mapview_core_py__MapCamera_clamp
    n_game_mapping_mapview_core_py__MapCamera_world_to_screen --> n_game_mapping_mapview_core_py__MapCamera_chart_rect
    n_game_mapping_mapview_core_py__MapCamera_screen_to_world --> n_game_mapping_mapview_core_py__MapCamera_chart_rect
    n_game_mapping_mapview_core_py__MapCamera_zoom_at --> n_game_mapping_mapview_core_py__MapCamera_clamp
    n_game_mapping_mapview_core_py__MapCamera_zoom_at --> n_game_mapping_mapview_core_py__MapCamera_screen_to_world
    n_game_mapping_mapview_core_py__MapCamera_zoom_by --> n_game_mapping_mapview_core_py__MapCamera_zoom_at
    n_game_mapping_mapview_core_py__MapCamera_pan_by --> n_game_mapping_mapview_core_py__MapCamera_clamp
    n_game_mapping_mapview_core_py__MapViewport___init__ --> n_game_mapping_mapview_core_py__MapCamera___init__
    n_game_mapping_mapview_core_py__MapViewport_handle_event --> n_game_mapping_mapview_core_py__MapViewport_reset
    n_game_mapping_mapview_core_py__MapCamera_world_to_screen -.-> n_game_mapping_mapview_geometry_py__point
```

## Classes

<a id="mapcamera"></a>

### `MapCamera`

`class` | [game/mapping/mapview/core.py:92](../../game/mapping/mapview/core.py#L92)

```python
class MapCamera
```

Камера карты: масштаб и сдвиг в нормализованных координатах мира.

**Members**

| Member | Kind | Summary |
|---|---|---|
| [`__init__`](#mapcamera-__init__) | constructor | Создаёт камеру и зажимает стартовые масштаб и центр в допустимые границы. |
| [`reset`](#mapcamera-reset) | method | Возвращает исходный масштаб и центрирование. |
| [`clamp`](#mapcamera-clamp) | method | Не даёт камере выйти за пределы карты. |
| [`chart_rect`](#mapcamera-chart_rect) | method | Прямоугольник всей карты на экране с учётом камеры. |
| [`world_to_screen`](#mapcamera-world_to_screen) | method | Переводит нормализованные координаты мира в пиксели экрана. |
| [`screen_to_world`](#mapcamera-screen_to_world) | method | Переводит пиксель экрана в нормализованные координаты 0…1. |
| [`zoom_at`](#mapcamera-zoom_at) | method | Меняет масштаб в ``factor`` раз, сохраняя точку под курсором. |
| [`zoom_by`](#mapcamera-zoom_by) | method | Масштабирование относительно центра карты. |
| [`pan_by`](#mapcamera-pan_by) | method | Сдвигает видимую область на ``dx``/``dy`` пикселей экрана. |

<a id="mapcamera-__init__"></a>

#### `MapCamera.__init__`

`constructor` | [game/mapping/mapview/core.py:95](../../game/mapping/mapview/core.py#L95)

```python
def __init__(self, zoom: float = 1.0, center_x: float = 0.5, center_y: float = 0.5, *, min_zoom: float = 1.0, max_zoom: float = 10.0) -> None
```

Создаёт камеру и зажимает стартовые масштаб и центр в допустимые границы.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `zoom` | `float` | `1.0` |  |
| `center_x` | `float` | `0.5` |  |
| `center_y` | `float` | `0.5` |  |
| `min_zoom` | `float` | `1.0` |  |
| `max_zoom` | `float` | `10.0` |  |

*Calls:* [`MapCamera.clamp`](#mapcamera-clamp)

*Called by:* [`MapViewport.__init__`](#mapviewport-__init__)

<a id="mapcamera-reset"></a>

#### `MapCamera.reset`

`method` | [game/mapping/mapview/core.py:113](../../game/mapping/mapview/core.py#L113)

```python
def reset(self) -> None
```

Возвращает исходный масштаб и центрирование.

<a id="mapcamera-clamp"></a>

#### `MapCamera.clamp`

`method` | [game/mapping/mapview/core.py:120](../../game/mapping/mapview/core.py#L120)

```python
def clamp(self) -> None
```

Не даёт камере выйти за пределы карты.

*Called by:* [`MapCamera.__init__`](#mapcamera-__init__), [`MapCamera.pan_by`](#mapcamera-pan_by), [`MapCamera.zoom_at`](#mapcamera-zoom_at)

<a id="mapcamera-chart_rect"></a>

#### `MapCamera.chart_rect`

`method` | [game/mapping/mapview/core.py:128](../../game/mapping/mapview/core.py#L128)

```python
def chart_rect(self, base_chart: pygame.Rect) -> pygame.Rect
```

Прямоугольник всей карты на экране с учётом камеры.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `base_chart` | `pygame.Rect` |  |  |

**Returns:** `pygame.Rect`

*Called by:* [`MapCamera.screen_to_world`](#mapcamera-screen_to_world), [`MapCamera.world_to_screen`](#mapcamera-world_to_screen)

<a id="mapcamera-world_to_screen"></a>

#### `MapCamera.world_to_screen`

`method` | [game/mapping/mapview/core.py:139](../../game/mapping/mapview/core.py#L139)

```python
def world_to_screen(self, base_chart: pygame.Rect, nx: float, ny: float) -> tuple[int, int]
```

Переводит нормализованные координаты мира в пиксели экрана.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `base_chart` | `pygame.Rect` |  |  |
| `nx` | `float` |  |  |
| `ny` | `float` |  |  |

**Returns:** `tuple[int, int]`

*Calls:* [`MapCamera.chart_rect`](#mapcamera-chart_rect), [`point`](game.mapping.mapview.geometry.py.md#point)

<a id="mapcamera-screen_to_world"></a>

#### `MapCamera.screen_to_world`

`method` | [game/mapping/mapview/core.py:146](../../game/mapping/mapview/core.py#L146)

```python
def screen_to_world(self, base_chart: pygame.Rect, pos: tuple[int, int]) -> tuple[float, float]
```

Переводит пиксель экрана в нормализованные координаты 0…1.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `base_chart` | `pygame.Rect` |  |  |
| `pos` | `tuple[int, int]` |  |  |

**Returns:** `tuple[float, float]`

*Calls:* [`MapCamera.chart_rect`](#mapcamera-chart_rect)

*Called by:* [`MapCamera.zoom_at`](#mapcamera-zoom_at)

<a id="mapcamera-zoom_at"></a>

#### `MapCamera.zoom_at`

`method` | [game/mapping/mapview/core.py:157](../../game/mapping/mapview/core.py#L157)

```python
def zoom_at(self, factor: float, anchor: tuple[int, int] | None, base_chart: pygame.Rect) -> None
```

Меняет масштаб в ``factor`` раз, сохраняя точку под курсором.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `factor` | `float` |  |  |
| `anchor` | `tuple[int, int] \| None` |  |  |
| `base_chart` | `pygame.Rect` |  |  |

*Calls:* [`MapCamera.clamp`](#mapcamera-clamp), [`MapCamera.screen_to_world`](#mapcamera-screen_to_world)

*Called by:* [`MapCamera.zoom_by`](#mapcamera-zoom_by)

<a id="mapcamera-zoom_by"></a>

#### `MapCamera.zoom_by`

`method` | [game/mapping/mapview/core.py:179](../../game/mapping/mapview/core.py#L179)

```python
def zoom_by(self, factor: float, base_chart: pygame.Rect) -> None
```

Масштабирование относительно центра карты.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `factor` | `float` |  |  |
| `base_chart` | `pygame.Rect` |  |  |

*Calls:* [`MapCamera.zoom_at`](#mapcamera-zoom_at)

<a id="mapcamera-pan_by"></a>

#### `MapCamera.pan_by`

`method` | [game/mapping/mapview/core.py:184](../../game/mapping/mapview/core.py#L184)

```python
def pan_by(self, dx: float, dy: float, base_chart: pygame.Rect) -> None
```

Сдвигает видимую область на ``dx``/``dy`` пикселей экрана.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `dx` | `float` |  |  |
| `dy` | `float` |  |  |
| `base_chart` | `pygame.Rect` |  |  |

*Calls:* [`MapCamera.clamp`](#mapcamera-clamp)

---

<a id="mapviewport"></a>

### `MapViewport`

`class` | [game/mapping/mapview/core.py:196](../../game/mapping/mapview/core.py#L196)

```python
class MapViewport
```

Камера карты и навигация мышью/клавиатурой для экранов карты.

Класс отделяет повторяющуюся обработку колеса, перетаскивания и
горячих клавиш от экранов. Экран передаёт свой прямоугольник карты,
базовую геометрию и необязательный обработчик левого клика.

**Members**

| Member | Kind | Summary |
|---|---|---|
| [`__init__`](#mapviewport-__init__) | constructor | Создаёт навигатор; коэффициенты задают шаг колеса и клавиш. |
| [`reset`](#mapviewport-reset) | method | Сбрасывает камеру и состояние перетаскивания. |
| [`zoom_at`](#mapviewport-zoom_at) | method | Масштабирует камеру относительно точки экрана. |
| [`pan_by`](#mapviewport-pan_by) | method | Сдвигает камеру на указанное число пикселей. |
| [`handle_event`](#mapviewport-handle_event) | method | Обрабатывает навигацию; ``True`` — событие поглощено. |

<a id="mapviewport-__init__"></a>

#### `MapViewport.__init__`

`constructor` | [game/mapping/mapview/core.py:204](../../game/mapping/mapview/core.py#L204)

```python
def __init__(self, camera: MapCamera | None = None, *, wheel_factor: float = 1.18, key_zoom_factor: float = 1.25, key_pan_step: int = 48) -> None
```

Создаёт навигатор; коэффициенты задают шаг колеса и клавиш.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `camera` | `MapCamera \| None` | `None` |  |
| `wheel_factor` | `float` | `1.18` |  |
| `key_zoom_factor` | `float` | `1.25` |  |
| `key_pan_step` | `int` | `48` |  |

*Calls:* [`MapCamera.__init__`](#mapcamera-__init__)

<a id="mapviewport-reset"></a>

#### `MapViewport.reset`

`method` | [game/mapping/mapview/core.py:221](../../game/mapping/mapview/core.py#L221)

```python
def reset(self) -> None
```

Сбрасывает камеру и состояние перетаскивания.

*Called by:* [`MapViewport.handle_event`](#mapviewport-handle_event), [`WorldScreen.reset_view`](game.screens.command.world.py.md#worldscreen-reset_view), [`MapScreenBase.reset_view`](game.screens.core.map_screen.base.py.md#mapscreenbase-reset_view)

<a id="mapviewport-zoom_at"></a>

#### `MapViewport.zoom_at`

`method` | [game/mapping/mapview/core.py:228](../../game/mapping/mapview/core.py#L228)

```python
def zoom_at(self, factor: float, anchor: tuple[int, int] | None, base_chart: pygame.Rect) -> None
```

Масштабирует камеру относительно точки экрана.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `factor` | `float` |  |  |
| `anchor` | `tuple[int, int] \| None` |  |  |
| `base_chart` | `pygame.Rect` |  |  |

<a id="mapviewport-pan_by"></a>

#### `MapViewport.pan_by`

`method` | [game/mapping/mapview/core.py:238](../../game/mapping/mapview/core.py#L238)

```python
def pan_by(self, dx: float, dy: float, base_chart: pygame.Rect) -> None
```

Сдвигает камеру на указанное число пикселей.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `dx` | `float` |  |  |
| `dy` | `float` |  |  |
| `base_chart` | `pygame.Rect` |  |  |

<a id="mapviewport-handle_event"></a>

#### `MapViewport.handle_event`

`method` | [game/mapping/mapview/core.py:250](../../game/mapping/mapview/core.py#L250)

```python
def handle_event(self, event: pygame.event.Event, *, map_rect: pygame.Rect, base_chart: pygame.Rect, on_click: Callable[[tuple[int, int]], None] | None = None) -> bool
```

Обрабатывает навигацию; ``True`` — событие поглощено.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `event` | `pygame.event.Event` |  |  |
| `map_rect` | `pygame.Rect` |  |  |
| `base_chart` | `pygame.Rect` |  |  |
| `on_click` | `Callable[[tuple[int, int]], None] \| None` | `None` |  |

**Returns:** `bool`

*Calls:* [`MapViewport.reset`](#mapviewport-reset)

*Called by:* [`WorldScreen.handle_event`](game.screens.command.world.py.md#worldscreen-handle_event), [`MapScreenBase.handle_event`](game.screens.core.map_screen.base.py.md#mapscreenbase-handle_event)

---

## Functions

<a id="lod_level_for_zoom"></a>

### `lod_level_for_zoom`

`function` | [game/mapping/mapview/core.py:36](../../game/mapping/mapview/core.py#L36)

```python
def lod_level_for_zoom(zoom: float) -> int
```

Индекс максимального видимого уровня LOD (0 — только столицы).

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `zoom` | `float` |  |  |

**Returns:** `int`

*Called by:* [`settlement_visible`](#settlement_visible), [`visible_tiers`](#visible_tiers)

---

<a id="visible_tiers"></a>

### `visible_tiers`

`function` | [game/mapping/mapview/core.py:46](../../game/mapping/mapview/core.py#L46)

```python
def visible_tiers(zoom: float) -> tuple[str, ...]
```

Какие уровни населённых пунктов показывать при данном масштабе.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `zoom` | `float` |  |  |

**Returns:** `tuple[str, ...]`

*Calls:* [`lod_level_for_zoom`](#lod_level_for_zoom)

---

<a id="settlement_visible"></a>

### `settlement_visible`

`function` | [game/mapping/mapview/core.py:52](../../game/mapping/mapview/core.py#L52)

```python
def settlement_visible(province_or_tier, zoom: float) -> bool
```

Попадает ли населённый пункт в текущий уровень детализации.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `province_or_tier` |  |  |  |
| `zoom` | `float` |  |  |

**Returns:** `bool`

*Calls:* [`lod_level_for_zoom`](#lod_level_for_zoom)

*Called by:* [`visible_provinces`](#visible_provinces), [`visible_settlements`](#visible_settlements)

---

<a id="visible_provinces"></a>

### `visible_provinces`

`function` | [game/mapping/mapview/core.py:67](../../game/mapping/mapview/core.py#L67)

```python
def visible_provinces(provinces, zoom: float) -> list
```

Провинции, чьи населённые пункты видны при масштабе ``zoom``.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `provinces` |  |  |  |
| `zoom` | `float` |  |  |

**Returns:** `list`

*Calls:* [`settlement_visible`](#settlement_visible)

---

<a id="visible_settlements"></a>

### `visible_settlements`

`function` | [game/mapping/mapview/core.py:77](../../game/mapping/mapview/core.py#L77)

```python
def visible_settlements(settlements, zoom: float) -> list
```

Синоним [`visible_provinces`](#visible_provinces) для списка поселений/провинций.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `settlements` |  |  |  |
| `zoom` | `float` |  |  |

**Returns:** `list`

*Calls:* [`settlement_visible`](#settlement_visible)

---

## Constants

<a id="ink"></a>

### `INK`

`constant` | [game/mapping/mapview/core.py:16](../../game/mapping/mapview/core.py#L16)

```python
INK = (78, 52, 30)
```

---

<a id="ink_soft"></a>

### `INK_SOFT`

`constant` | [game/mapping/mapview/core.py:17](../../game/mapping/mapview/core.py#L17)

```python
INK_SOFT = (116, 84, 54)
```

---

<a id="land_fill"></a>

### `LAND_FILL`

`constant` | [game/mapping/mapview/core.py:18](../../game/mapping/mapview/core.py#L18)

```python
LAND_FILL = (236, 214, 177)
```

---

<a id="land_shadow"></a>

### `LAND_SHADOW`

`constant` | [game/mapping/mapview/core.py:19](../../game/mapping/mapview/core.py#L19)

```python
LAND_SHADOW = (172, 134, 96)
```

---

<a id="land_outline"></a>

### `LAND_OUTLINE`

`constant` | [game/mapping/mapview/core.py:20](../../game/mapping/mapview/core.py#L20)

```python
LAND_OUTLINE = (99, 68, 40)
```

---

<a id="sea_grid"></a>

### `SEA_GRID`

`constant` | [game/mapping/mapview/core.py:21](../../game/mapping/mapview/core.py#L21)

```python
SEA_GRID = (211, 179, 139)
```

---

<a id="river_color"></a>

### `RIVER_COLOR`

`constant` | [game/mapping/mapview/core.py:22](../../game/mapping/mapview/core.py#L22)

```python
RIVER_COLOR = (86, 108, 122)
```

---

<a id="river_light"></a>

### `RIVER_LIGHT`

`constant` | [game/mapping/mapview/core.py:23](../../game/mapping/mapview/core.py#L23)

```python
RIVER_LIGHT = (154, 172, 176)
```

---

<a id="wave_color"></a>

### `WAVE_COLOR`

`constant` | [game/mapping/mapview/core.py:24](../../game/mapping/mapview/core.py#L24)

```python
WAVE_COLOR = (141, 108, 76)
```

---

<a id="lod_levels"></a>

### `LOD_LEVELS`

`constant` | [game/mapping/mapview/core.py:27](../../game/mapping/mapview/core.py#L27)

```python
LOD_LEVELS = tuple(rules.SETTLEMENT_TIERS)
```

---

<a id="lod_thresholds"></a>

### `LOD_THRESHOLDS`

`constant` | [game/mapping/mapview/core.py:28](../../game/mapping/mapview/core.py#L28)

```python
LOD_THRESHOLDS = (1.0, 1.5, 2.1, 2.8)
```

---

<a id="lod_zoom"></a>

### `LOD_ZOOM`

`constant` | [game/mapping/mapview/core.py:29](../../game/mapping/mapview/core.py#L29)

```python
LOD_ZOOM = {level: threshold for level, threshold in zip(LOD_LEVELS, LOD_THRESHOLDS)}
```

---

<a id="lod_zoom_thresholds"></a>

### `LOD_ZOOM_THRESHOLDS`

`constant` | [game/mapping/mapview/core.py:32](../../game/mapping/mapview/core.py#L32)

```python
LOD_ZOOM_THRESHOLDS = LOD_THRESHOLDS
```

---

<a id="max_zoom"></a>

### `MAX_ZOOM`

`constant` | [game/mapping/mapview/core.py:33](../../game/mapping/mapview/core.py#L33)

```python
MAX_ZOOM = 10.0
```

---
