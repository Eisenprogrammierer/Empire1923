# `game.screens.command.magic`

> Source: [game/screens/command/magic.py:1](../../game/screens/command/magic.py#L1) | language `py` | coverage 87.5% | [API index](../index.md)

Экран магии: пул маны, цель, активные чары и карточки заклинаний.

## Contents

- **Classes:** [`MagicScreen`](#magicscreen)
- **Constants:** [`MANA_VISUAL_CAP`](#mana_visual_cap), [`CARD_HEIGHT`](#card_height), [`ITEM_GAP`](#item_gap), [`CATEGORY_HEADER_H`](#category_header_h), [`ACTIVE_LIMIT`](#active_limit)

## Type Diagram

```mermaid
classDiagram
    direction LR
    class MagicScreen
    MagicScreen : title
    MagicScreen : __init__()
    MagicScreen : handle_event()
    MagicScreen : on_enter()
    MagicScreen : on_new_game()
    MagicScreen : update()
    MagicScreen : draw()
    class Screen
    Screen <|-- MagicScreen
```

## Call Graph

Solid arrows stay in this module, dashed arrows leave it.

```mermaid
flowchart LR
    n_game_screens_command_magic_py__MagicScreen___init__(["MagicScreen.__init__"])
    n_game_screens_core_base_py__Screen_content_rect["base.Screen.content_rect"]
    n_game_screens_command_magic_py__MagicScreen_handle_event(["MagicScreen.handle_event"])
    n_game_screens_core_base_py__Screen_handle_buttons["base.Screen.handle_buttons"]
    n_game_screens_command_magic_py__MagicScreen___init__ -.-> n_game_screens_core_base_py__Screen_content_rect
    n_game_screens_command_magic_py__MagicScreen_handle_event -.-> n_game_screens_core_base_py__Screen_handle_buttons
```

## Classes

<a id="magicscreen"></a>

### `MagicScreen`

`class` | [game/screens/command/magic.py:33](../../game/screens/command/magic.py#L33)

```python
class MagicScreen(Screen)
```

Bases: [`Screen`](game.screens.core.base.py.md#screen)

Мана, выбор цели, активные чары и заклинания по категориям.

**Attributes**

| Name | Type | Default | Description |
|---|---|---|---|
| [`title`](#magicscreen-title) |  | `'Магия'` |  |

**Members**

| Member | Kind | Summary |
|---|---|---|
| [`__init__`](#magicscreen-__init__) | constructor |  |
| [`handle_event`](#magicscreen-handle_event) | method | Обрабатывает ввод; переопределяется конкретным экраном. |
| [`on_enter`](#magicscreen-on_enter) | method | Вызывается при каждом переходе на экран. |
| [`on_new_game`](#magicscreen-on_new_game) | method | Вызывается при старте новой партии. |
| [`update`](#magicscreen-update) | method | Обновляет состояние экрана за ``dt`` секунд. |
| [`draw`](#magicscreen-draw) | method | Рисует экран на общей поверхности приложения. |

<a id="magicscreen-__init__"></a>

#### `MagicScreen.__init__`

`constructor` | [game/screens/command/magic.py:38](../../game/screens/command/magic.py#L38)

```python
def __init__(self, app) -> None
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `app` |  |  |  |

*Calls:* [`Screen.content_rect`](game.screens.core.base.py.md#screen-content_rect)

*Called by:* [`App.__init__`](game.presentation.app.py.md#app-__init__)

<a id="magicscreen-handle_event"></a>

#### `MagicScreen.handle_event`

`method` | [game/screens/command/magic.py:165](../../game/screens/command/magic.py#L165)

```python
def handle_event(self, event: pygame.event.Event) -> None
```

Обрабатывает ввод; переопределяется конкретным экраном.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `event` | `pygame.event.Event` |  |  |

> **Inherited:** Documentation from [`Screen.handle_event`](game.screens.core.base.py.md#screen-handle_event) (game/screens/core/base.py:42).

*Calls:* [`Screen.handle_buttons`](game.screens.core.base.py.md#screen-handle_buttons)

<a id="magicscreen-on_enter"></a>

#### `MagicScreen.on_enter`

`method` | [game/screens/command/magic.py:186](../../game/screens/command/magic.py#L186)

```python
def on_enter(self) -> None
```

Вызывается при каждом переходе на экран.

> **Inherited:** Documentation from [`Screen.on_enter`](game.screens.core.base.py.md#screen-on_enter) (game/screens/core/base.py:36).

<a id="magicscreen-on_new_game"></a>

#### `MagicScreen.on_new_game`

`method` | [game/screens/command/magic.py:190](../../game/screens/command/magic.py#L190)

```python
def on_new_game(self) -> None
```

Вызывается при старте новой партии.

> **Inherited:** Documentation from [`Screen.on_new_game`](game.screens.core.base.py.md#screen-on_new_game) (game/screens/core/base.py:39).

<a id="magicscreen-update"></a>

#### `MagicScreen.update`

`method` | [game/screens/command/magic.py:195](../../game/screens/command/magic.py#L195)

```python
def update(self, dt: float) -> None
```

Обновляет состояние экрана за ``dt`` секунд.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `dt` | `float` |  |  |

> **Inherited:** Documentation from [`Screen.update`](game.screens.core.base.py.md#screen-update) (game/screens/core/base.py:45).

<a id="magicscreen-draw"></a>

#### `MagicScreen.draw`

`method` | [game/screens/command/magic.py:667](../../game/screens/command/magic.py#L667)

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

<a id="mana_visual_cap"></a>

### `MANA_VISUAL_CAP`

`constant` | [game/screens/command/magic.py:26](../../game/screens/command/magic.py#L26)

```python
MANA_VISUAL_CAP = 200
```

---

<a id="card_height"></a>

### `CARD_HEIGHT`

`constant` | [game/screens/command/magic.py:27](../../game/screens/command/magic.py#L27)

```python
CARD_HEIGHT = 168
```

---

<a id="item_gap"></a>

### `ITEM_GAP`

`constant` | [game/screens/command/magic.py:28](../../game/screens/command/magic.py#L28)

```python
ITEM_GAP = 10
```

---

<a id="category_header_h"></a>

### `CATEGORY_HEADER_H`

`constant` | [game/screens/command/magic.py:29](../../game/screens/command/magic.py#L29)

```python
CATEGORY_HEADER_H = 58
```

---

<a id="active_limit"></a>

### `ACTIVE_LIMIT`

`constant` | [game/screens/command/magic.py:30](../../game/screens/command/magic.py#L30)

```python
ACTIVE_LIMIT = 6
```

---
