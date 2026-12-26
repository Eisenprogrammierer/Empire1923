# `game.screens.core.main_menu`

> Source: [game/screens/core/main_menu.py:1](../../game/screens/core/main_menu.py#L1) | language `py` | coverage 85.7% | [API index](../index.md)

Главное меню.

## Contents

- **Classes:** [`MainMenuScreen`](#mainmenuscreen)

## Type Diagram

```mermaid
classDiagram
    direction LR
    class MainMenuScreen
    MainMenuScreen : show_chrome
    MainMenuScreen : captures_text
    MainMenuScreen : __init__()
    MainMenuScreen : on_enter()
    MainMenuScreen : update()
    MainMenuScreen : handle_event()
    MainMenuScreen : draw()
    class Screen
    Screen <|-- MainMenuScreen
```

## Call Graph

Solid arrows stay in this module, dashed arrows leave it.

```mermaid
flowchart LR
    n_game_screens_core_main_menu_py__MainMenuScreen_handle_event(["MainMenuScreen.handle_event"])
    n_game_screens_core_base_py__Screen_handle_buttons["base.Screen.handle_buttons"]
    n_game_screens_core_main_menu_py__MainMenuScreen_draw(["MainMenuScreen.draw"])
    n_game_screens_core_base_py__Screen_current_notice["base.Screen.current_notice"]
    n_game_screens_core_main_menu_py__MainMenuScreen_handle_event -.-> n_game_screens_core_base_py__Screen_handle_buttons
    n_game_screens_core_main_menu_py__MainMenuScreen_draw -.-> n_game_screens_core_base_py__Screen_current_notice
```

## Classes

<a id="mainmenuscreen"></a>

### `MainMenuScreen`

`class` | [game/screens/core/main_menu.py:13](../../game/screens/core/main_menu.py#L13)

```python
class MainMenuScreen(Screen)
```

Bases: [`Screen`](game.screens.core.base.py.md#screen)

Главное меню: новая игра, продолжение и выход.

**Attributes**

| Name | Type | Default | Description |
|---|---|---|---|
| [`show_chrome`](#mainmenuscreen-show_chrome) |  | `False` |  |
| [`captures_text`](#mainmenuscreen-captures_text) |  | `False` |  |

**Members**

| Member | Kind | Summary |
|---|---|---|
| [`__init__`](#mainmenuscreen-__init__) | constructor |  |
| [`on_enter`](#mainmenuscreen-on_enter) | method | Вызывается при каждом переходе на экран. |
| [`update`](#mainmenuscreen-update) | method | Обновляет состояние экрана за ``dt`` секунд. |
| [`handle_event`](#mainmenuscreen-handle_event) | method | Обрабатывает ввод; переопределяется конкретным экраном. |
| [`draw`](#mainmenuscreen-draw) | method | Рисует экран на общей поверхности приложения. |

<a id="mainmenuscreen-__init__"></a>

#### `MainMenuScreen.__init__`

`constructor` | [game/screens/core/main_menu.py:19](../../game/screens/core/main_menu.py#L19)

```python
def __init__(self, app) -> None
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `app` |  |  |  |

*Called by:* [`App.__init__`](game.presentation.app.py.md#app-__init__)

<a id="mainmenuscreen-on_enter"></a>

#### `MainMenuScreen.on_enter`

`method` | [game/screens/core/main_menu.py:58](../../game/screens/core/main_menu.py#L58)

```python
def on_enter(self) -> None
```

Вызывается при каждом переходе на экран.

> **Inherited:** Documentation from [`Screen.on_enter`](game.screens.core.base.py.md#screen-on_enter) (game/screens/core/base.py:36).

<a id="mainmenuscreen-update"></a>

#### `MainMenuScreen.update`

`method` | [game/screens/core/main_menu.py:75](../../game/screens/core/main_menu.py#L75)

```python
def update(self, dt: float) -> None
```

Обновляет состояние экрана за ``dt`` секунд.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `dt` | `float` |  |  |

> **Inherited:** Documentation from [`Screen.update`](game.screens.core.base.py.md#screen-update) (game/screens/core/base.py:45).

<a id="mainmenuscreen-handle_event"></a>

#### `MainMenuScreen.handle_event`

`method` | [game/screens/core/main_menu.py:78](../../game/screens/core/main_menu.py#L78)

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

<a id="mainmenuscreen-draw"></a>

#### `MainMenuScreen.draw`

`method` | [game/screens/core/main_menu.py:197](../../game/screens/core/main_menu.py#L197)

```python
def draw(self, surface: pygame.Surface) -> None
```

Рисует экран на общей поверхности приложения.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `surface` | `pygame.Surface` |  |  |

> **Inherited:** Documentation from [`Screen.draw`](game.screens.core.base.py.md#screen-draw) (game/screens/core/base.py:48).

*Calls:* [`Screen.current_notice`](game.screens.core.base.py.md#screen-current_notice)

---
