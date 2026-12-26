# `game.screens.command.world`

> Source: [game/screens/command/world.py:1](../../game/screens/command/world.py#L1) | language `py` | coverage 91.7% | [API index](../index.md)

Карта мира: Европа 1923 года на пергаменте с гербами держав.

## Contents

- **Classes:** [`WorldScreen`](#worldscreen)
- **Constants:** [`INK`](#ink), [`INK_SOFT`](#ink_soft)

## Type Diagram

```mermaid
classDiagram
    direction LR
    class WorldScreen
    WorldScreen : title
    WorldScreen : __init__()
    WorldScreen : on_enter()
    WorldScreen : on_new_game()
    WorldScreen : select()
    WorldScreen : zoom_at()
    WorldScreen : pan_by()
    WorldScreen : reset_view()
    WorldScreen : handle_event()
    WorldScreen : update()
    WorldScreen : draw()
    class Screen
    Screen <|-- WorldScreen
```

## Call Graph

Solid arrows stay in this module, dashed arrows leave it.

```mermaid
flowchart LR
    n_game_screens_command_world_py__WorldScreen_on_new_game(["WorldScreen.on_new_game"])
    n_game_screens_command_world_py__WorldScreen_reset_view(["WorldScreen.reset_view"])
    n_game_screens_command_world_py__WorldScreen___init__(["WorldScreen.__init__"])
    n_game_screens_core_base_py__Screen_content_rect["base.Screen.content_rect"]
    n_game_mapping_mapview_core_py__MapViewport_reset["core.MapViewport.reset"]
    n_game_screens_command_world_py__WorldScreen_handle_event(["WorldScreen.handle_event"])
    n_game_mapping_mapview_core_py__MapViewport_handle_event["core.MapViewport.handle_event"]
    n_game_screens_core_base_py__Screen_handle_buttons["base.Screen.handle_buttons"]
    n_game_screens_command_world_py__WorldScreen_on_new_game --> n_game_screens_command_world_py__WorldScreen_reset_view
    n_game_screens_command_world_py__WorldScreen___init__ -.-> n_game_screens_core_base_py__Screen_content_rect
    n_game_screens_command_world_py__WorldScreen_reset_view -.-> n_game_mapping_mapview_core_py__MapViewport_reset
    n_game_screens_command_world_py__WorldScreen_handle_event -.-> n_game_mapping_mapview_core_py__MapViewport_handle_event
    n_game_screens_command_world_py__WorldScreen_handle_event -.-> n_game_screens_core_base_py__Screen_handle_buttons
```

## Classes

<a id="worldscreen"></a>

### `WorldScreen`

`class` | [game/screens/command/world.py:29](../../game/screens/command/world.py#L29)

```python
class WorldScreen(Screen)
```

Bases: [`Screen`](game.screens.core.base.py.md#screen)

Карта Европы и обзор держав.

**Attributes**

| Name | Type | Default | Description |
|---|---|---|---|
| [`title`](#worldscreen-title) |  | `'Карта мира'` |  |

**Members**

| Member | Kind | Summary |
|---|---|---|
| [`__init__`](#worldscreen-__init__) | constructor |  |
| [`on_enter`](#worldscreen-on_enter) | method | Вызывается при каждом переходе на экран. |
| [`on_new_game`](#worldscreen-on_new_game) | method | Вызывается при старте новой партии. |
| [`select`](#worldscreen-select) | method | Выбирает державу для карточки на карте мира. |
| [`zoom_at`](#worldscreen-zoom_at) | method | Масштабирует карту мира относительно точки экрана. |
| [`pan_by`](#worldscreen-pan_by) | method | Сдвигает карту мира на указанное число пикселей. |
| [`reset_view`](#worldscreen-reset_view) | method | Сбрасывает масштаб и сдвиг карты мира. |
| [`handle_event`](#worldscreen-handle_event) | method | Обрабатывает ввод; переопределяется конкретным экраном. |
| [`update`](#worldscreen-update) | method | Обновляет состояние экрана за ``dt`` секунд. |
| [`draw`](#worldscreen-draw) | method | Рисует экран на общей поверхности приложения. |

<a id="worldscreen-__init__"></a>

#### `WorldScreen.__init__`

`constructor` | [game/screens/command/world.py:34](../../game/screens/command/world.py#L34)

```python
def __init__(self, app) -> None
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `app` |  |  |  |

*Calls:* [`Screen.content_rect`](game.screens.core.base.py.md#screen-content_rect)

*Called by:* [`App.__init__`](game.presentation.app.py.md#app-__init__)

<a id="worldscreen-on_enter"></a>

#### `WorldScreen.on_enter`

`method` | [game/screens/command/world.py:85](../../game/screens/command/world.py#L85)

```python
def on_enter(self) -> None
```

Вызывается при каждом переходе на экран.

> **Inherited:** Documentation from [`Screen.on_enter`](game.screens.core.base.py.md#screen-on_enter) (game/screens/core/base.py:36).

<a id="worldscreen-on_new_game"></a>

#### `WorldScreen.on_new_game`

`method` | [game/screens/command/world.py:90](../../game/screens/command/world.py#L90)

```python
def on_new_game(self) -> None
```

Вызывается при старте новой партии.

> **Inherited:** Documentation from [`Screen.on_new_game`](game.screens.core.base.py.md#screen-on_new_game) (game/screens/core/base.py:39).

*Calls:* [`WorldScreen.reset_view`](#worldscreen-reset_view)

<a id="worldscreen-select"></a>

#### `WorldScreen.select`

`method` | [game/screens/command/world.py:96](../../game/screens/command/world.py#L96)

```python
def select(self, key: str) -> None
```

Выбирает державу для карточки на карте мира.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `key` | `str` |  |  |

<a id="worldscreen-zoom_at"></a>

#### `WorldScreen.zoom_at`

`method` | [game/screens/command/world.py:129](../../game/screens/command/world.py#L129)

```python
def zoom_at(self, factor: float, anchor: tuple[int, int] | None = None) -> None
```

Масштабирует карту мира относительно точки экрана.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `factor` | `float` |  |  |
| `anchor` | `tuple[int, int] \| None` | `None` |  |

<a id="worldscreen-pan_by"></a>

#### `WorldScreen.pan_by`

`method` | [game/screens/command/world.py:140](../../game/screens/command/world.py#L140)

```python
def pan_by(self, dx: float, dy: float) -> None
```

Сдвигает карту мира на указанное число пикселей.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `dx` | `float` |  |  |
| `dy` | `float` |  |  |

<a id="worldscreen-reset_view"></a>

#### `WorldScreen.reset_view`

`method` | [game/screens/command/world.py:146](../../game/screens/command/world.py#L146)

```python
def reset_view(self) -> None
```

Сбрасывает масштаб и сдвиг карты мира.

*Calls:* [`MapViewport.reset`](game.mapping.mapview.core.py.md#mapviewport-reset)

*Called by:* [`WorldScreen.on_new_game`](#worldscreen-on_new_game)

<a id="worldscreen-handle_event"></a>

#### `WorldScreen.handle_event`

`method` | [game/screens/command/world.py:197](../../game/screens/command/world.py#L197)

```python
def handle_event(self, event: pygame.event.Event) -> None
```

Обрабатывает ввод; переопределяется конкретным экраном.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `event` | `pygame.event.Event` |  |  |

> **Inherited:** Documentation from [`Screen.handle_event`](game.screens.core.base.py.md#screen-handle_event) (game/screens/core/base.py:42).

*Calls:* [`MapViewport.handle_event`](game.mapping.mapview.core.py.md#mapviewport-handle_event), [`Screen.handle_buttons`](game.screens.core.base.py.md#screen-handle_buttons)

<a id="worldscreen-update"></a>

#### `WorldScreen.update`

`method` | [game/screens/command/world.py:210](../../game/screens/command/world.py#L210)

```python
def update(self, dt: float) -> None
```

Обновляет состояние экрана за ``dt`` секунд.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `dt` | `float` |  |  |

> **Inherited:** Documentation from [`Screen.update`](game.screens.core.base.py.md#screen-update) (game/screens/core/base.py:45).

<a id="worldscreen-draw"></a>

#### `WorldScreen.draw`

`method` | [game/screens/command/world.py:690](../../game/screens/command/world.py#L690)

```python
def draw(self, surface: pygame.Surface) -> None
```

Рисует экран на общей поверхности приложения.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `surface` | `pygame.Surface` |  |  |

> **Inherited:** Documentation from [`Screen.draw`](game.screens.core.base.py.md#screen-draw) (game/screens/core/base.py:48).

---

## Constants

<a id="ink"></a>

### `INK`

`constant` | [game/screens/command/world.py:21](../../game/screens/command/world.py#L21)

```python
INK = mapview.INK
```

---

<a id="ink_soft"></a>

### `INK_SOFT`

`constant` | [game/screens/command/world.py:22](../../game/screens/command/world.py#L22)

```python
INK_SOFT = mapview.INK_SOFT
```

---
