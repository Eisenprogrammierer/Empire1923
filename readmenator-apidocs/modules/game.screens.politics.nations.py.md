# `game.screens.politics.nations`

> Source: [game/screens/politics/nations.py:1](../../game/screens/politics/nations.py#L1) | language `py` | coverage 85.7% | [API index](../index.md)

Экран держав: карточки игрока и соседей, их правители и состояние.

## Contents

- **Classes:** [`NationsScreen`](#nationsscreen)
- **Constants:** [`CARD_HEIGHT`](#card_height)

## Type Diagram

```mermaid
classDiagram
    direction LR
    class NationsScreen
    NationsScreen : title
    NationsScreen : __init__()
    NationsScreen : on_enter()
    NationsScreen : on_new_game()
    NationsScreen : handle_event()
    NationsScreen : draw()
    class Screen
    Screen <|-- NationsScreen
```

## Call Graph

Solid arrows stay in this module, dashed arrows leave it.

```mermaid
flowchart LR
    n_game_screens_politics_nations_py__NationsScreen_draw(["NationsScreen.draw"])
    n_game_screens_core_base_py__Screen_content_rect["base.Screen.content_rect"]
    n_game_screens_politics_nations_py__NationsScreen_draw -.-> n_game_screens_core_base_py__Screen_content_rect
```

## Classes

<a id="nationsscreen"></a>

### `NationsScreen`

`class` | [game/screens/politics/nations.py:16](../../game/screens/politics/nations.py#L16)

```python
class NationsScreen(Screen)
```

Bases: [`Screen`](game.screens.core.base.py.md#screen)

Карточки держав: правитель, столица, повестка и профиль.

**Attributes**

| Name | Type | Default | Description |
|---|---|---|---|
| [`title`](#nationsscreen-title) |  | `'Державы'` |  |

**Members**

| Member | Kind | Summary |
|---|---|---|
| [`__init__`](#nationsscreen-__init__) | constructor |  |
| [`on_enter`](#nationsscreen-on_enter) | method | Вызывается при каждом переходе на экран. |
| [`on_new_game`](#nationsscreen-on_new_game) | method | Вызывается при старте новой партии. |
| [`handle_event`](#nationsscreen-handle_event) | method | Обрабатывает ввод; переопределяется конкретным экраном. |
| [`draw`](#nationsscreen-draw) | method | Рисует экран на общей поверхности приложения. |

<a id="nationsscreen-__init__"></a>

#### `NationsScreen.__init__`

`constructor` | [game/screens/politics/nations.py:21](../../game/screens/politics/nations.py#L21)

```python
def __init__(self, app) -> None
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `app` |  |  |  |

*Called by:* [`App.__init__`](game.presentation.app.py.md#app-__init__)

<a id="nationsscreen-on_enter"></a>

#### `NationsScreen.on_enter`

`method` | [game/screens/politics/nations.py:53](../../game/screens/politics/nations.py#L53)

```python
def on_enter(self) -> None
```

Вызывается при каждом переходе на экран.

> **Inherited:** Documentation from [`Screen.on_enter`](game.screens.core.base.py.md#screen-on_enter) (game/screens/core/base.py:36).

<a id="nationsscreen-on_new_game"></a>

#### `NationsScreen.on_new_game`

`method` | [game/screens/politics/nations.py:56](../../game/screens/politics/nations.py#L56)

```python
def on_new_game(self) -> None
```

Вызывается при старте новой партии.

> **Inherited:** Documentation from [`Screen.on_new_game`](game.screens.core.base.py.md#screen-on_new_game) (game/screens/core/base.py:39).

<a id="nationsscreen-handle_event"></a>

#### `NationsScreen.handle_event`

`method` | [game/screens/politics/nations.py:60](../../game/screens/politics/nations.py#L60)

```python
def handle_event(self, event: pygame.event.Event) -> None
```

Обрабатывает ввод; переопределяется конкретным экраном.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `event` | `pygame.event.Event` |  |  |

> **Inherited:** Documentation from [`Screen.handle_event`](game.screens.core.base.py.md#screen-handle_event) (game/screens/core/base.py:42).

<a id="nationsscreen-draw"></a>

#### `NationsScreen.draw`

`method` | [game/screens/politics/nations.py:267](../../game/screens/politics/nations.py#L267)

```python
def draw(self, surface: pygame.Surface) -> None
```

Рисует экран на общей поверхности приложения.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `surface` | `pygame.Surface` |  |  |

> **Inherited:** Documentation from [`Screen.draw`](game.screens.core.base.py.md#screen-draw) (game/screens/core/base.py:48).

*Calls:* [`Screen.content_rect`](game.screens.core.base.py.md#screen-content_rect)

---

## Constants

<a id="card_height"></a>

### `CARD_HEIGHT`

`constant` | [game/screens/politics/nations.py:13](../../game/screens/politics/nations.py#L13)

```python
CARD_HEIGHT = 300
```

---
