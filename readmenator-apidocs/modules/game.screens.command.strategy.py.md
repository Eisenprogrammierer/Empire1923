# `game.screens.command.strategy`

> Source: [game/screens/command/strategy.py:1](../../game/screens/command/strategy.py#L1) | language `py` | coverage 87.5% | [API index](../index.md)

Экран оперативно-стратегического планирования (штаб).

## Contents

- **Classes:** [`StrategyScreen`](#strategyscreen)
- **Constants:** [`ROW_HEIGHT`](#row_height), [`ROW_GAP`](#row_gap)

## Type Diagram

```mermaid
classDiagram
    direction LR
    class StrategyScreen
    StrategyScreen : title
    StrategyScreen : __init__()
    StrategyScreen : on_enter()
    StrategyScreen : on_new_game()
    StrategyScreen : handle_event()
    StrategyScreen : update()
    StrategyScreen : draw()
    class Screen
    Screen <|-- StrategyScreen
```

## Call Graph

Solid arrows stay in this module, dashed arrows leave it.

```mermaid
flowchart LR
    n_game_screens_command_strategy_py__StrategyScreen_handle_event(["StrategyScreen.handle_event"])
    n_game_screens_core_base_py__Screen_handle_buttons["base.Screen.handle_buttons"]
    n_game_screens_command_strategy_py__StrategyScreen_handle_event -.-> n_game_screens_core_base_py__Screen_handle_buttons
```

## Classes

<a id="strategyscreen"></a>

### `StrategyScreen`

`class` | [game/screens/command/strategy.py:28](../../game/screens/command/strategy.py#L28)

```python
class StrategyScreen(Screen)
```

Bases: [`Screen`](game.screens.core.base.py.md#screen)

Приказы штаба: платное включение и отмена направлений.

**Attributes**

| Name | Type | Default | Description |
|---|---|---|---|
| [`title`](#strategyscreen-title) |  | `'Штаб'` |  |

**Members**

| Member | Kind | Summary |
|---|---|---|
| [`__init__`](#strategyscreen-__init__) | constructor |  |
| [`on_enter`](#strategyscreen-on_enter) | method | Вызывается при каждом переходе на экран. |
| [`on_new_game`](#strategyscreen-on_new_game) | method | Вызывается при старте новой партии. |
| [`handle_event`](#strategyscreen-handle_event) | method | Обрабатывает ввод; переопределяется конкретным экраном. |
| [`update`](#strategyscreen-update) | method | Обновляет состояние экрана за ``dt`` секунд. |
| [`draw`](#strategyscreen-draw) | method | Рисует экран на общей поверхности приложения. |

<a id="strategyscreen-__init__"></a>

#### `StrategyScreen.__init__`

`constructor` | [game/screens/command/strategy.py:33](../../game/screens/command/strategy.py#L33)

```python
def __init__(self, app) -> None
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `app` |  |  |  |

*Called by:* [`App.__init__`](game.presentation.app.py.md#app-__init__)

<a id="strategyscreen-on_enter"></a>

#### `StrategyScreen.on_enter`

`method` | [game/screens/command/strategy.py:115](../../game/screens/command/strategy.py#L115)

```python
def on_enter(self) -> None
```

Вызывается при каждом переходе на экран.

> **Inherited:** Documentation from [`Screen.on_enter`](game.screens.core.base.py.md#screen-on_enter) (game/screens/core/base.py:36).

<a id="strategyscreen-on_new_game"></a>

#### `StrategyScreen.on_new_game`

`method` | [game/screens/command/strategy.py:118](../../game/screens/command/strategy.py#L118)

```python
def on_new_game(self) -> None
```

Вызывается при старте новой партии.

> **Inherited:** Documentation from [`Screen.on_new_game`](game.screens.core.base.py.md#screen-on_new_game) (game/screens/core/base.py:39).

<a id="strategyscreen-handle_event"></a>

#### `StrategyScreen.handle_event`

`method` | [game/screens/command/strategy.py:122](../../game/screens/command/strategy.py#L122)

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

<a id="strategyscreen-update"></a>

#### `StrategyScreen.update`

`method` | [game/screens/command/strategy.py:175](../../game/screens/command/strategy.py#L175)

```python
def update(self, dt: float) -> None
```

Обновляет состояние экрана за ``dt`` секунд.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `dt` | `float` |  |  |

> **Inherited:** Documentation from [`Screen.update`](game.screens.core.base.py.md#screen-update) (game/screens/core/base.py:45).

<a id="strategyscreen-draw"></a>

#### `StrategyScreen.draw`

`method` | [game/screens/command/strategy.py:489](../../game/screens/command/strategy.py#L489)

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

<a id="row_height"></a>

### `ROW_HEIGHT`

`constant` | [game/screens/command/strategy.py:24](../../game/screens/command/strategy.py#L24)

```python
ROW_HEIGHT = 90
```

---

<a id="row_gap"></a>

### `ROW_GAP`

`constant` | [game/screens/command/strategy.py:25](../../game/screens/command/strategy.py#L25)

```python
ROW_GAP = 10
```

---
