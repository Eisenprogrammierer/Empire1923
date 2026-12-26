# `game.screens.core.map_screen.base`

> Source: [game/screens/core/map_screen/base.py:1](../../game/screens/core/map_screen/base.py#L1) | language `py` | coverage 58.3% | [API index](../index.md)

Экран карты: фронты и провинции Империи, выбор, хроника, конец хода.

## Contents

- **Classes:** [`MapScreenBase`](#mapscreenbase)
- **Constants:** [`PROVINCE_ICONS`](#province_icons), [`PROVINCE_NEW_ICONS`](#province_new_icons), [`TERRAIN_ILLUSTRATIONS`](#terrain_illustrations)

## Call Graph

Solid arrows stay in this module, dashed arrows leave it.

```mermaid
flowchart LR
    n_game_screens_core_map_screen_base_py__MapScreenBase_on_new_game(["MapScreenBase.on_new_game"])
    n_game_screens_core_map_screen_base_py__MapScreenBase_reset_view(["MapScreenBase.reset_view"])
    n_game_mapping_mapview_core_py__MapViewport_reset["core.MapViewport.reset"]
    n_game_screens_core_map_screen_base_py__MapScreenBase_handle_event(["MapScreenBase.handle_event"])
    n_game_mapping_mapview_core_py__MapViewport_handle_event["core.MapViewport.handle_event"]
    n_game_screens_core_map_screen_base_py__MapScreenBase_on_new_game --> n_game_screens_core_map_screen_base_py__MapScreenBase_reset_view
    n_game_screens_core_map_screen_base_py__MapScreenBase_reset_view -.-> n_game_mapping_mapview_core_py__MapViewport_reset
    n_game_screens_core_map_screen_base_py__MapScreenBase_handle_event -.-> n_game_mapping_mapview_core_py__MapViewport_handle_event
```

## Classes

<a id="mapscreenbase"></a>

### `MapScreenBase`

`class` | [game/screens/core/map_screen/base.py:68](../../game/screens/core/map_screen/base.py#L68)

```python
class MapScreenBase
```

Subclasses: [`MapScreen`](game.screens.core.map_screen.__init__.py.md#mapscreen)

Карта провинций, выбор, хроника и завершение хода.

**Attributes**

| Name | Type | Default | Description |
|---|---|---|---|
| [`title`](#mapscreenbase-title) |  | `'Провинции'` |  |

**Members**

| Member | Kind | Summary |
|---|---|---|
| [`__init__`](#mapscreenbase-__init__) | constructor |  |
| [`visible_settlements`](#mapscreenbase-visible_settlements) | method | Населённые пункты, попадающие в текущий уровень LOD. |
| [`visible_provinces`](#mapscreenbase-visible_provinces) | method | Публичный псевдоним для тестов и внешних виджетов карты. |
| [`zoom_at`](#mapscreenbase-zoom_at) | method | Масштабирует карту провинций относительно точки экрана. |
| [`pan_by`](#mapscreenbase-pan_by) | method | Сдвигает карту провинций на указанное число пикселей. |
| [`reset_view`](#mapscreenbase-reset_view) | method | Сбрасывает масштаб и сдвиг карты. |
| [`handle_event`](#mapscreenbase-handle_event) | method |  |
| [`on_enter`](#mapscreenbase-on_enter) | method |  |
| [`on_new_game`](#mapscreenbase-on_new_game) | method |  |
| [`update`](#mapscreenbase-update) | method |  |

<a id="mapscreenbase-__init__"></a>

#### `MapScreenBase.__init__`

`constructor` | [game/screens/core/map_screen/base.py:73](../../game/screens/core/map_screen/base.py#L73)

```python
def __init__(self, app) -> None
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `app` |  |  |  |

<a id="mapscreenbase-visible_settlements"></a>

#### `MapScreenBase.visible_settlements`

`method` | [game/screens/core/map_screen/base.py:168](../../game/screens/core/map_screen/base.py#L168)

```python
def visible_settlements(self) -> list[Settlement]
```

Населённые пункты, попадающие в текущий уровень LOD.

**Returns:** `list[Settlement]`

<a id="mapscreenbase-visible_provinces"></a>

#### `MapScreenBase.visible_provinces`

`method` | [game/screens/core/map_screen/base.py:193](../../game/screens/core/map_screen/base.py#L193)

```python
def visible_provinces(self) -> list[Province]
```

Публичный псевдоним для тестов и внешних виджетов карты.

**Returns:** `list[Province]`

<a id="mapscreenbase-zoom_at"></a>

#### `MapScreenBase.zoom_at`

`method` | [game/screens/core/map_screen/base.py:198](../../game/screens/core/map_screen/base.py#L198)

```python
def zoom_at(self, factor: float, anchor: tuple[int, int] | None = None) -> None
```

Масштабирует карту провинций относительно точки экрана.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `factor` | `float` |  |  |
| `anchor` | `tuple[int, int] \| None` | `None` |  |

<a id="mapscreenbase-pan_by"></a>

#### `MapScreenBase.pan_by`

`method` | [game/screens/core/map_screen/base.py:209](../../game/screens/core/map_screen/base.py#L209)

```python
def pan_by(self, dx: float, dy: float) -> None
```

Сдвигает карту провинций на указанное число пикселей.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `dx` | `float` |  |  |
| `dy` | `float` |  |  |

<a id="mapscreenbase-reset_view"></a>

#### `MapScreenBase.reset_view`

`method` | [game/screens/core/map_screen/base.py:215](../../game/screens/core/map_screen/base.py#L215)

```python
def reset_view(self) -> None
```

Сбрасывает масштаб и сдвиг карты.

*Calls:* [`MapViewport.reset`](game.mapping.mapview.core.py.md#mapviewport-reset)

*Called by:* [`MapScreenBase.on_new_game`](#mapscreenbase-on_new_game)

<a id="mapscreenbase-handle_event"></a>

#### `MapScreenBase.handle_event`

`method` | [game/screens/core/map_screen/base.py:278](../../game/screens/core/map_screen/base.py#L278)

```python
def handle_event(self, event: pygame.event.Event) -> None
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `event` | `pygame.event.Event` |  |  |

*Calls:* [`MapViewport.handle_event`](game.mapping.mapview.core.py.md#mapviewport-handle_event)

<a id="mapscreenbase-on_enter"></a>

#### `MapScreenBase.on_enter`

`method` | [game/screens/core/map_screen/base.py:296](../../game/screens/core/map_screen/base.py#L296)

```python
def on_enter(self) -> None
```

<a id="mapscreenbase-on_new_game"></a>

#### `MapScreenBase.on_new_game`

`method` | [game/screens/core/map_screen/base.py:299](../../game/screens/core/map_screen/base.py#L299)

```python
def on_new_game(self) -> None
```

*Calls:* [`MapScreenBase.reset_view`](#mapscreenbase-reset_view)

<a id="mapscreenbase-update"></a>

#### `MapScreenBase.update`

`method` | [game/screens/core/map_screen/base.py:324](../../game/screens/core/map_screen/base.py#L324)

```python
def update(self, dt: float) -> None
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `dt` | `float` |  |  |

---

## Constants

<a id="province_icons"></a>

### `PROVINCE_ICONS`

`constant` | [game/screens/core/map_screen/base.py:41](../../game/screens/core/map_screen/base.py#L41)

```python
PROVINCE_ICONS
```

---

<a id="province_new_icons"></a>

### `PROVINCE_NEW_ICONS`

`constant` | [game/screens/core/map_screen/base.py:51](../../game/screens/core/map_screen/base.py#L51)

```python
PROVINCE_NEW_ICONS
```

---

<a id="terrain_illustrations"></a>

### `TERRAIN_ILLUSTRATIONS`

`constant` | [game/screens/core/map_screen/base.py:58](../../game/screens/core/map_screen/base.py#L58)

```python
TERRAIN_ILLUSTRATIONS
```

---
