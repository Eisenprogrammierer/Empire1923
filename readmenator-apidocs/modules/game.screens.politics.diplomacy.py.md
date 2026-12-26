# `game.screens.politics.diplomacy`

> Source: [game/screens/politics/diplomacy.py:1](../../game/screens/politics/diplomacy.py#L1) | language `py` | coverage 88.9% | [API index](../index.md)

Экран дипломатии: подарки, пакты, перемирия и требование дани.

## Contents

- **Classes:** [`DiplomacyScreen`](#diplomacyscreen)

## Type Diagram

```mermaid
classDiagram
    direction LR
    class DiplomacyScreen
    DiplomacyScreen : title
    DiplomacyScreen : __init__()
    DiplomacyScreen : select()
    DiplomacyScreen : on_enter()
    DiplomacyScreen : on_new_game()
    DiplomacyScreen : handle_event()
    DiplomacyScreen : update()
    DiplomacyScreen : draw()
    class Screen
    Screen <|-- DiplomacyScreen
```

## Call Graph

Solid arrows stay in this module, dashed arrows leave it.

```mermaid
flowchart LR
    n_game_screens_politics_diplomacy_py__DiplomacyScreen_handle_event(["DiplomacyScreen.handle_event"])
    n_game_screens_politics_diplomacy_py__DiplomacyScreen_select(["DiplomacyScreen.select"])
    n_game_screens_politics_diplomacy_py__DiplomacyScreen___init__(["DiplomacyScreen.__init__"])
    n_game_screens_core_base_py__Screen_content_rect["base.Screen.content_rect"]
    n_game_screens_core_base_py__Screen_handle_buttons["base.Screen.handle_buttons"]
    n_game_screens_politics_diplomacy_py__DiplomacyScreen_handle_event --> n_game_screens_politics_diplomacy_py__DiplomacyScreen_select
    n_game_screens_politics_diplomacy_py__DiplomacyScreen___init__ -.-> n_game_screens_core_base_py__Screen_content_rect
    n_game_screens_politics_diplomacy_py__DiplomacyScreen_handle_event -.-> n_game_screens_core_base_py__Screen_handle_buttons
```

## Classes

<a id="diplomacyscreen"></a>

### `DiplomacyScreen`

`class` | [game/screens/politics/diplomacy.py:20](../../game/screens/politics/diplomacy.py#L20)

```python
class DiplomacyScreen(Screen)
```

Bases: [`Screen`](game.screens.core.base.py.md#screen)

Подарки, пакты, перемирия и дань соседям.

**Attributes**

| Name | Type | Default | Description |
|---|---|---|---|
| [`title`](#diplomacyscreen-title) |  | `'Дипломатия'` |  |

**Members**

| Member | Kind | Summary |
|---|---|---|
| [`__init__`](#diplomacyscreen-__init__) | constructor |  |
| [`select`](#diplomacyscreen-select) | method | Выбирает соседа для дипломатических действий. |
| [`on_enter`](#diplomacyscreen-on_enter) | method | Вызывается при каждом переходе на экран. |
| [`on_new_game`](#diplomacyscreen-on_new_game) | method | Вызывается при старте новой партии. |
| [`handle_event`](#diplomacyscreen-handle_event) | method | Обрабатывает ввод; переопределяется конкретным экраном. |
| [`update`](#diplomacyscreen-update) | method | Обновляет состояние экрана за ``dt`` секунд. |
| [`draw`](#diplomacyscreen-draw) | method | Рисует экран на общей поверхности приложения. |

<a id="diplomacyscreen-__init__"></a>

#### `DiplomacyScreen.__init__`

`constructor` | [game/screens/politics/diplomacy.py:25](../../game/screens/politics/diplomacy.py#L25)

```python
def __init__(self, app) -> None
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `app` |  |  |  |

*Calls:* [`Screen.content_rect`](game.screens.core.base.py.md#screen-content_rect)

*Called by:* [`App.__init__`](game.presentation.app.py.md#app-__init__)

<a id="diplomacyscreen-select"></a>

#### `DiplomacyScreen.select`

`method` | [game/screens/politics/diplomacy.py:49](../../game/screens/politics/diplomacy.py#L49)

```python
def select(self, key: str) -> None
```

Выбирает соседа для дипломатических действий.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `key` | `str` |  |  |

*Called by:* [`DiplomacyScreen.handle_event`](#diplomacyscreen-handle_event)

<a id="diplomacyscreen-on_enter"></a>

#### `DiplomacyScreen.on_enter`

`method` | [game/screens/politics/diplomacy.py:57](../../game/screens/politics/diplomacy.py#L57)

```python
def on_enter(self) -> None
```

Вызывается при каждом переходе на экран.

> **Inherited:** Documentation from [`Screen.on_enter`](game.screens.core.base.py.md#screen-on_enter) (game/screens/core/base.py:36).

<a id="diplomacyscreen-on_new_game"></a>

#### `DiplomacyScreen.on_new_game`

`method` | [game/screens/politics/diplomacy.py:62](../../game/screens/politics/diplomacy.py#L62)

```python
def on_new_game(self) -> None
```

Вызывается при старте новой партии.

> **Inherited:** Documentation from [`Screen.on_new_game`](game.screens.core.base.py.md#screen-on_new_game) (game/screens/core/base.py:39).

<a id="diplomacyscreen-handle_event"></a>

#### `DiplomacyScreen.handle_event`

`method` | [game/screens/politics/diplomacy.py:156](../../game/screens/politics/diplomacy.py#L156)

```python
def handle_event(self, event: pygame.event.Event) -> None
```

Обрабатывает ввод; переопределяется конкретным экраном.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `event` | `pygame.event.Event` |  |  |

> **Inherited:** Documentation from [`Screen.handle_event`](game.screens.core.base.py.md#screen-handle_event) (game/screens/core/base.py:42).

*Calls:* [`Screen.handle_buttons`](game.screens.core.base.py.md#screen-handle_buttons), [`DiplomacyScreen.select`](#diplomacyscreen-select)

<a id="diplomacyscreen-update"></a>

#### `DiplomacyScreen.update`

`method` | [game/screens/politics/diplomacy.py:190](../../game/screens/politics/diplomacy.py#L190)

```python
def update(self, dt: float) -> None
```

Обновляет состояние экрана за ``dt`` секунд.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `dt` | `float` |  |  |

> **Inherited:** Documentation from [`Screen.update`](game.screens.core.base.py.md#screen-update) (game/screens/core/base.py:45).

<a id="diplomacyscreen-draw"></a>

#### `DiplomacyScreen.draw`

`method` | [game/screens/politics/diplomacy.py:627](../../game/screens/politics/diplomacy.py#L627)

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
