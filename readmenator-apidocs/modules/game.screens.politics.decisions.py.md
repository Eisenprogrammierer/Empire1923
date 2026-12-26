# `game.screens.politics.decisions`

> Source: [game/screens/politics/decisions.py:1](../../game/screens/politics/decisions.py#L1) | language `py` | coverage 87.5% | [API index](../index.md)

Экран решений: динамический перечень действий на текущий ход.

## Contents

- **Classes:** [`DecisionsScreen`](#decisionsscreen)
- **Constants:** [`ROW_H`](#row_h), [`ROW_GAP`](#row_gap), [`HEADER_H`](#header_h)

## Type Diagram

```mermaid
classDiagram
    direction LR
    class DecisionsScreen
    DecisionsScreen : title
    DecisionsScreen : __init__()
    DecisionsScreen : on_enter()
    DecisionsScreen : on_new_game()
    DecisionsScreen : handle_event()
    DecisionsScreen : update()
    DecisionsScreen : draw()
    class Screen
    Screen <|-- DecisionsScreen
```

## Call Graph

Solid arrows stay in this module, dashed arrows leave it.

```mermaid
flowchart LR
    n_game_screens_politics_decisions_py__DecisionsScreen___init__(["DecisionsScreen.__init__"])
    n_game_screens_core_base_py__Screen_content_rect["base.Screen.content_rect"]
    n_game_screens_politics_decisions_py__DecisionsScreen_handle_event(["DecisionsScreen.handle_event"])
    n_game_screens_core_base_py__Screen_handle_buttons["base.Screen.handle_buttons"]
    n_game_screens_politics_decisions_py__DecisionsScreen_draw(["DecisionsScreen.draw"])
    n_game_politics_decisions_py__category_icon["decisions.category_icon"]
    n_game_presentation_assets_py__decision_icon["assets.decision_icon"]
    n_game_presentation_ui_widgets_py__Button_draw["widgets.Button.draw"]
    n_game_presentation_ui_widgets_py__SectionTitle_draw["widgets.SectionTitle.draw"]
    n_game_screens_core_base_py__Screen_current_notice["base.Screen.current_notice"]
    n_game_screens_politics_decisions_py__DecisionsScreen___init__ -.-> n_game_screens_core_base_py__Screen_content_rect
    n_game_screens_politics_decisions_py__DecisionsScreen_handle_event -.-> n_game_screens_core_base_py__Screen_handle_buttons
    n_game_screens_politics_decisions_py__DecisionsScreen_draw -.-> n_game_politics_decisions_py__category_icon
    n_game_screens_politics_decisions_py__DecisionsScreen_draw -.-> n_game_presentation_assets_py__decision_icon
    n_game_screens_politics_decisions_py__DecisionsScreen_draw -.-> n_game_presentation_ui_widgets_py__Button_draw
    n_game_screens_politics_decisions_py__DecisionsScreen_draw -.-> n_game_presentation_ui_widgets_py__SectionTitle_draw
    n_game_screens_politics_decisions_py__DecisionsScreen_draw -.-> n_game_screens_core_base_py__Screen_content_rect
    n_game_screens_politics_decisions_py__DecisionsScreen_draw -.-> n_game_screens_core_base_py__Screen_current_notice
```

## Classes

<a id="decisionsscreen"></a>

### `DecisionsScreen`

`class` | [game/screens/politics/decisions.py:23](../../game/screens/politics/decisions.py#L23)

```python
class DecisionsScreen(Screen)
```

Bases: [`Screen`](game.screens.core.base.py.md#screen)

Динамический список решений на текущий ход.

**Attributes**

| Name | Type | Default | Description |
|---|---|---|---|
| [`title`](#decisionsscreen-title) |  | `'Решения'` |  |

**Members**

| Member | Kind | Summary |
|---|---|---|
| [`__init__`](#decisionsscreen-__init__) | constructor |  |
| [`on_enter`](#decisionsscreen-on_enter) | method | Вызывается при каждом переходе на экран. |
| [`on_new_game`](#decisionsscreen-on_new_game) | method | Вызывается при старте новой партии. |
| [`handle_event`](#decisionsscreen-handle_event) | method | Обрабатывает ввод; переопределяется конкретным экраном. |
| [`update`](#decisionsscreen-update) | method | Обновляет состояние экрана за ``dt`` секунд. |
| [`draw`](#decisionsscreen-draw) | method | Рисует экран на общей поверхности приложения. |

<a id="decisionsscreen-__init__"></a>

#### `DecisionsScreen.__init__`

`constructor` | [game/screens/politics/decisions.py:28](../../game/screens/politics/decisions.py#L28)

```python
def __init__(self, app) -> None
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `app` |  |  |  |

*Calls:* [`Screen.content_rect`](game.screens.core.base.py.md#screen-content_rect)

*Called by:* [`App.__init__`](game.presentation.app.py.md#app-__init__)

<a id="decisionsscreen-on_enter"></a>

#### `DecisionsScreen.on_enter`

`method` | [game/screens/politics/decisions.py:61](../../game/screens/politics/decisions.py#L61)

```python
def on_enter(self) -> None
```

Вызывается при каждом переходе на экран.

> **Inherited:** Documentation from [`Screen.on_enter`](game.screens.core.base.py.md#screen-on_enter) (game/screens/core/base.py:36).

<a id="decisionsscreen-on_new_game"></a>

#### `DecisionsScreen.on_new_game`

`method` | [game/screens/politics/decisions.py:65](../../game/screens/politics/decisions.py#L65)

```python
def on_new_game(self) -> None
```

Вызывается при старте новой партии.

> **Inherited:** Documentation from [`Screen.on_new_game`](game.screens.core.base.py.md#screen-on_new_game) (game/screens/core/base.py:39).

<a id="decisionsscreen-handle_event"></a>

#### `DecisionsScreen.handle_event`

`method` | [game/screens/politics/decisions.py:112](../../game/screens/politics/decisions.py#L112)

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

<a id="decisionsscreen-update"></a>

#### `DecisionsScreen.update`

`method` | [game/screens/politics/decisions.py:147](../../game/screens/politics/decisions.py#L147)

```python
def update(self, dt: float) -> None
```

Обновляет состояние экрана за ``dt`` секунд.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `dt` | `float` |  |  |

> **Inherited:** Documentation from [`Screen.update`](game.screens.core.base.py.md#screen-update) (game/screens/core/base.py:45).

<a id="decisionsscreen-draw"></a>

#### `DecisionsScreen.draw`

`method` | [game/screens/politics/decisions.py:272](../../game/screens/politics/decisions.py#L272)

```python
def draw(self, surface: pygame.Surface) -> None
```

Рисует экран на общей поверхности приложения.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `surface` | `pygame.Surface` |  |  |

> **Inherited:** Documentation from [`Screen.draw`](game.screens.core.base.py.md#screen-draw) (game/screens/core/base.py:48).

*Calls:* [`category_icon`](game.politics.decisions.py.md#category_icon), [`decision_icon`](game.presentation.assets.py.md#decision_icon), [`Button.draw`](game.presentation.ui.widgets.py.md#button-draw), [`SectionTitle.draw`](game.presentation.ui.widgets.py.md#sectiontitle-draw), [`Screen.content_rect`](game.screens.core.base.py.md#screen-content_rect), [`Screen.current_notice`](game.screens.core.base.py.md#screen-current_notice)

---

## Constants

<a id="row_h"></a>

### `ROW_H`

`constant` | [game/screens/politics/decisions.py:18](../../game/screens/politics/decisions.py#L18)

```python
ROW_H = 76
```

---

<a id="row_gap"></a>

### `ROW_GAP`

`constant` | [game/screens/politics/decisions.py:19](../../game/screens/politics/decisions.py#L19)

```python
ROW_GAP = 7
```

---

<a id="header_h"></a>

### `HEADER_H`

`constant` | [game/screens/politics/decisions.py:20](../../game/screens/politics/decisions.py#L20)

```python
HEADER_H = 30
```

---
