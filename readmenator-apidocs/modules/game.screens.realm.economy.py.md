# `game.screens.realm.economy`

> Source: [game/screens/realm/economy.py:1](../../game/screens/realm/economy.py#L1) | language `py` | coverage 87.5% | [API index](../index.md)

Экран экономики: казна, налоговая ставка, развитие провинций.

## Contents

- **Classes:** [`EconomyScreen`](#economyscreen)

## Type Diagram

```mermaid
classDiagram
    direction LR
    class EconomyScreen
    EconomyScreen : title
    EconomyScreen : __init__()
    EconomyScreen : on_enter()
    EconomyScreen : on_new_game()
    EconomyScreen : handle_event()
    EconomyScreen : update()
    EconomyScreen : draw()
    class Screen
    Screen <|-- EconomyScreen
```

## Call Graph

Solid arrows stay in this module, dashed arrows leave it.

```mermaid
flowchart LR
    n_game_screens_realm_economy_py__EconomyScreen___init__(["EconomyScreen.__init__"])
    n_game_screens_core_base_py__Screen_content_rect["base.Screen.content_rect"]
    n_game_screens_realm_economy_py__EconomyScreen_handle_event(["EconomyScreen.handle_event"])
    n_game_screens_core_base_py__Screen_handle_buttons["base.Screen.handle_buttons"]
    n_game_screens_realm_economy_py__EconomyScreen_draw(["EconomyScreen.draw"])
    n_game_presentation_ui_widgets_py__Button_draw["widgets.Button.draw"]
    n_game_screens_realm_economy_py__EconomyScreen___init__ -.-> n_game_screens_core_base_py__Screen_content_rect
    n_game_screens_realm_economy_py__EconomyScreen_handle_event -.-> n_game_screens_core_base_py__Screen_handle_buttons
    n_game_screens_realm_economy_py__EconomyScreen_draw -.-> n_game_presentation_ui_widgets_py__Button_draw
```

## Classes

<a id="economyscreen"></a>

### `EconomyScreen`

`class` | [game/screens/realm/economy.py:13](../../game/screens/realm/economy.py#L13)

```python
class EconomyScreen(Screen)
```

Bases: [`Screen`](game.screens.core.base.py.md#screen)

Казна, налоговая ставка и развитие провинций.

**Attributes**

| Name | Type | Default | Description |
|---|---|---|---|
| [`title`](#economyscreen-title) |  | `'Экономика'` |  |

**Members**

| Member | Kind | Summary |
|---|---|---|
| [`__init__`](#economyscreen-__init__) | constructor |  |
| [`on_enter`](#economyscreen-on_enter) | method | Вызывается при каждом переходе на экран. |
| [`on_new_game`](#economyscreen-on_new_game) | method | Вызывается при старте новой партии. |
| [`handle_event`](#economyscreen-handle_event) | method | Обрабатывает ввод; переопределяется конкретным экраном. |
| [`update`](#economyscreen-update) | method | Обновляет состояние экрана за ``dt`` секунд. |
| [`draw`](#economyscreen-draw) | method | Рисует экран на общей поверхности приложения. |

<a id="economyscreen-__init__"></a>

#### `EconomyScreen.__init__`

`constructor` | [game/screens/realm/economy.py:18](../../game/screens/realm/economy.py#L18)

```python
def __init__(self, app) -> None
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `app` |  |  |  |

*Calls:* [`Screen.content_rect`](game.screens.core.base.py.md#screen-content_rect)

*Called by:* [`App.__init__`](game.presentation.app.py.md#app-__init__)

<a id="economyscreen-on_enter"></a>

#### `EconomyScreen.on_enter`

`method` | [game/screens/realm/economy.py:114](../../game/screens/realm/economy.py#L114)

```python
def on_enter(self) -> None
```

Вызывается при каждом переходе на экран.

> **Inherited:** Documentation from [`Screen.on_enter`](game.screens.core.base.py.md#screen-on_enter) (game/screens/core/base.py:36).

<a id="economyscreen-on_new_game"></a>

#### `EconomyScreen.on_new_game`

`method` | [game/screens/realm/economy.py:117](../../game/screens/realm/economy.py#L117)

```python
def on_new_game(self) -> None
```

Вызывается при старте новой партии.

> **Inherited:** Documentation from [`Screen.on_new_game`](game.screens.core.base.py.md#screen-on_new_game) (game/screens/core/base.py:39).

<a id="economyscreen-handle_event"></a>

#### `EconomyScreen.handle_event`

`method` | [game/screens/realm/economy.py:124](../../game/screens/realm/economy.py#L124)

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

<a id="economyscreen-update"></a>

#### `EconomyScreen.update`

`method` | [game/screens/realm/economy.py:136](../../game/screens/realm/economy.py#L136)

```python
def update(self, dt: float) -> None
```

Обновляет состояние экрана за ``dt`` секунд.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `dt` | `float` |  |  |

> **Inherited:** Documentation from [`Screen.update`](game.screens.core.base.py.md#screen-update) (game/screens/core/base.py:45).

<a id="economyscreen-draw"></a>

#### `EconomyScreen.draw`

`method` | [game/screens/realm/economy.py:509](../../game/screens/realm/economy.py#L509)

```python
def draw(self, surface: pygame.Surface) -> None
```

Рисует экран на общей поверхности приложения.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `surface` | `pygame.Surface` |  |  |

> **Inherited:** Documentation from [`Screen.draw`](game.screens.core.base.py.md#screen-draw) (game/screens/core/base.py:48).

*Calls:* [`Button.draw`](game.presentation.ui.widgets.py.md#button-draw)

---
