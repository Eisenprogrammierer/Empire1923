# `game.screens.politics.council`

> Source: [game/screens/politics/council.py:1](../../game/screens/politics/council.py#L1) | language `py` | coverage 85.7% | [API index](../index.md)

Экран совета: разговор с FSM-советником по сценариям из JSON.

## Contents

- **Classes:** [`CouncilScreen`](#councilscreen)
- **Constants:** [`MESSAGE_GAP`](#message_gap), [`LABEL_HEIGHT`](#label_height), [`MESSAGE_BOTTOM_INSET`](#message_bottom_inset), [`SCROLL_STEP`](#scroll_step)

## Type Diagram

```mermaid
classDiagram
    direction LR
    class CouncilScreen
    CouncilScreen : title
    CouncilScreen : captures_text
    CouncilScreen : __init__()
    CouncilScreen : on_new_game()
    CouncilScreen : handle_event()
    CouncilScreen : update()
    CouncilScreen : draw()
    class Screen
    Screen <|-- CouncilScreen
```

## Call Graph

Solid arrows stay in this module, dashed arrows leave it.

```mermaid
flowchart LR
    n_game_screens_politics_council_py__CouncilScreen___init__(["CouncilScreen.__init__"])
    n_game_agents_fsm_py__FiniteStateMachine___init__["fsm.FiniteStateMachine.__init__"]
    n_game_screens_core_base_py__Screen_content_rect["base.Screen.content_rect"]
    n_game_screens_politics_council_py__CouncilScreen_handle_event(["CouncilScreen.handle_event"])
    n_game_screens_core_base_py__Screen_handle_buttons["base.Screen.handle_buttons"]
    n_game_screens_politics_council_py__CouncilScreen_draw(["CouncilScreen.draw"])
    n_game_presentation_ui_widgets_py__Button_draw["widgets.Button.draw"]
    n_game_screens_politics_council_py__CouncilScreen___init__ -.-> n_game_agents_fsm_py__FiniteStateMachine___init__
    n_game_screens_politics_council_py__CouncilScreen___init__ -.-> n_game_screens_core_base_py__Screen_content_rect
    n_game_screens_politics_council_py__CouncilScreen_handle_event -.-> n_game_screens_core_base_py__Screen_handle_buttons
    n_game_screens_politics_council_py__CouncilScreen_draw -.-> n_game_presentation_ui_widgets_py__Button_draw
```

## Classes

<a id="councilscreen"></a>

### `CouncilScreen`

`class` | [game/screens/politics/council.py:22](../../game/screens/politics/council.py#L22)

```python
class CouncilScreen(Screen)
```

Bases: [`Screen`](game.screens.core.base.py.md#screen)

Детерминированный советник: сценарии, переходы и быстрые вопросы.

**Attributes**

| Name | Type | Default | Description |
|---|---|---|---|
| [`title`](#councilscreen-title) |  | `'Совет'` |  |
| [`captures_text`](#councilscreen-captures_text) |  | `True` |  |

**Members**

| Member | Kind | Summary |
|---|---|---|
| [`__init__`](#councilscreen-__init__) | constructor |  |
| [`on_new_game`](#councilscreen-on_new_game) | method | Вызывается при старте новой партии. |
| [`handle_event`](#councilscreen-handle_event) | method | Обрабатывает ввод; переопределяется конкретным экраном. |
| [`update`](#councilscreen-update) | method | Обновляет состояние экрана за ``dt`` секунд. |
| [`draw`](#councilscreen-draw) | method | Рисует экран на общей поверхности приложения. |

<a id="councilscreen-__init__"></a>

#### `CouncilScreen.__init__`

`constructor` | [game/screens/politics/council.py:28](../../game/screens/politics/council.py#L28)

```python
def __init__(self, app) -> None
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `app` |  |  |  |

*Calls:* [`FiniteStateMachine.__init__`](game.agents.fsm.py.md#finitestatemachine-__init__), [`Screen.content_rect`](game.screens.core.base.py.md#screen-content_rect)

*Called by:* [`App.__init__`](game.presentation.app.py.md#app-__init__)

<a id="councilscreen-on_new_game"></a>

#### `CouncilScreen.on_new_game`

`method` | [game/screens/politics/council.py:100](../../game/screens/politics/council.py#L100)

```python
def on_new_game(self) -> None
```

Вызывается при старте новой партии.

> **Inherited:** Documentation from [`Screen.on_new_game`](game.screens.core.base.py.md#screen-on_new_game) (game/screens/core/base.py:39).

<a id="councilscreen-handle_event"></a>

#### `CouncilScreen.handle_event`

`method` | [game/screens/politics/council.py:149](../../game/screens/politics/council.py#L149)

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

<a id="councilscreen-update"></a>

#### `CouncilScreen.update`

`method` | [game/screens/politics/council.py:197](../../game/screens/politics/council.py#L197)

```python
def update(self, dt: float) -> None
```

Обновляет состояние экрана за ``dt`` секунд.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `dt` | `float` |  |  |

> **Inherited:** Documentation from [`Screen.update`](game.screens.core.base.py.md#screen-update) (game/screens/core/base.py:45).

<a id="councilscreen-draw"></a>

#### `CouncilScreen.draw`

`method` | [game/screens/politics/council.py:711](../../game/screens/politics/council.py#L711)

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

## Constants

<a id="message_gap"></a>

### `MESSAGE_GAP`

`constant` | [game/screens/politics/council.py:16](../../game/screens/politics/council.py#L16)

```python
MESSAGE_GAP = 10
```

---

<a id="label_height"></a>

### `LABEL_HEIGHT`

`constant` | [game/screens/politics/council.py:17](../../game/screens/politics/council.py#L17)

```python
LABEL_HEIGHT = 14
```

---

<a id="message_bottom_inset"></a>

### `MESSAGE_BOTTOM_INSET`

`constant` | [game/screens/politics/council.py:18](../../game/screens/politics/council.py#L18)

```python
MESSAGE_BOTTOM_INSET = 8
```

---

<a id="scroll_step"></a>

### `SCROLL_STEP`

`constant` | [game/screens/politics/council.py:19](../../game/screens/politics/council.py#L19)

```python
SCROLL_STEP = 60
```

---
