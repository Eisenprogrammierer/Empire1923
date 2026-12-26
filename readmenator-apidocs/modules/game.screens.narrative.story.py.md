# `game.screens.narrative.story`

> Source: [game/screens/narrative/story.py:1](../../game/screens/narrative/story.py#L1) | language `py` | coverage 88.9% | [API index](../index.md)

Полноэкранные слайды: пролог и доклады хода.

Экран ничего не знает о сценарии: он получает готовый список `[`Slide`](game.campaign.story.py.md#slide)` и
вызывает ``on_complete`` после последнего слайда (или «Пропустить»).

## Contents

- **Classes:** [`StoryScreen`](#storyscreen)
- **Constants:** [`ACCENTS`](#accents), [`NEIGHBOUR_COATS`](#neighbour_coats)

## Type Diagram

```mermaid
classDiagram
    direction LR
    class StoryScreen
    StoryScreen : show_chrome
    StoryScreen : captures_text
    StoryScreen : __init__()
    StoryScreen : start()
    StoryScreen : finish()
    StoryScreen : handle_escape()
    StoryScreen : handle_event()
    StoryScreen : update()
    StoryScreen : draw()
    class Screen
    Screen <|-- StoryScreen
```

## Call Graph

Solid arrows stay in this module, dashed arrows leave it.

```mermaid
flowchart LR
    n_game_screens_narrative_story_py__StoryScreen_handle_escape(["StoryScreen.handle_escape"])
    n_game_screens_narrative_story_py__StoryScreen_finish(["StoryScreen.finish"])
    n_game_screens_narrative_story_py__StoryScreen_handle_event(["StoryScreen.handle_event"])
    n_game_screens_core_base_py__Screen_handle_buttons["base.Screen.handle_buttons"]
    n_game_screens_narrative_story_py__StoryScreen_draw(["StoryScreen.draw"])
    n_game_presentation_ui_widgets_py__Button_draw["widgets.Button.draw"]
    n_game_screens_narrative_story_py__StoryScreen_handle_escape --> n_game_screens_narrative_story_py__StoryScreen_finish
    n_game_screens_narrative_story_py__StoryScreen_handle_event -.-> n_game_screens_core_base_py__Screen_handle_buttons
    n_game_screens_narrative_story_py__StoryScreen_draw -.-> n_game_presentation_ui_widgets_py__Button_draw
```

## Classes

<a id="storyscreen"></a>

### `StoryScreen`

`class` | [game/screens/narrative/story.py:30](../../game/screens/narrative/story.py#L30)

```python
class StoryScreen(Screen)
```

Bases: [`Screen`](game.screens.core.base.py.md#screen)

Полноэкранные слайды пролога и докладов хода.

**Attributes**

| Name | Type | Default | Description |
|---|---|---|---|
| [`show_chrome`](#storyscreen-show_chrome) |  | `False` |  |
| [`captures_text`](#storyscreen-captures_text) |  | `False` |  |

**Members**

| Member | Kind | Summary |
|---|---|---|
| [`__init__`](#storyscreen-__init__) | constructor |  |
| [`start`](#storyscreen-start) | method | Запускает показ слайдов с нуля и задаёт колбэк завершения. |
| [`finish`](#storyscreen-finish) | method | Завершает показ и однократно вызывает ``on_complete``. |
| [`handle_escape`](#storyscreen-handle_escape) | method | Escape на слайдах означает «пропустить», а не паузу. |
| [`handle_event`](#storyscreen-handle_event) | method | Обрабатывает ввод; переопределяется конкретным экраном. |
| [`update`](#storyscreen-update) | method | Обновляет состояние экрана за ``dt`` секунд. |
| [`draw`](#storyscreen-draw) | method | Рисует экран на общей поверхности приложения. |

<a id="storyscreen-__init__"></a>

#### `StoryScreen.__init__`

`constructor` | [game/screens/narrative/story.py:36](../../game/screens/narrative/story.py#L36)

```python
def __init__(self, app) -> None
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `app` |  |  |  |

*Called by:* [`App.__init__`](game.presentation.app.py.md#app-__init__)

<a id="storyscreen-start"></a>

#### `StoryScreen.start`

`method` | [game/screens/narrative/story.py:69](../../game/screens/narrative/story.py#L69)

```python
def start(self, slides: Sequence[Slide], on_complete: Callable[[], None] | None = None, *, heading: str = '') -> None
```

Запускает показ слайдов с нуля и задаёт колбэк завершения.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `slides` | `Sequence[Slide]` |  |  |
| `on_complete` | `Callable[[], None] \| None` | `None` |  |
| `heading` | `str` | `''` |  |

<a id="storyscreen-finish"></a>

#### `StoryScreen.finish`

`method` | [game/screens/narrative/story.py:106](../../game/screens/narrative/story.py#L106)

```python
def finish(self) -> None
```

Завершает показ и однократно вызывает ``on_complete``.

*Called by:* [`StoryScreen.handle_escape`](#storyscreen-handle_escape)

<a id="storyscreen-handle_escape"></a>

#### `StoryScreen.handle_escape`

`method` | [game/screens/narrative/story.py:118](../../game/screens/narrative/story.py#L118)

```python
def handle_escape(self) -> bool
```

Escape на слайдах означает «пропустить», а не паузу.

**Returns:** `bool`

*Calls:* [`StoryScreen.finish`](#storyscreen-finish)

<a id="storyscreen-handle_event"></a>

#### `StoryScreen.handle_event`

`method` | [game/screens/narrative/story.py:124](../../game/screens/narrative/story.py#L124)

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

<a id="storyscreen-update"></a>

#### `StoryScreen.update`

`method` | [game/screens/narrative/story.py:134](../../game/screens/narrative/story.py#L134)

```python
def update(self, dt: float) -> None
```

Обновляет состояние экрана за ``dt`` секунд.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `dt` | `float` |  |  |

> **Inherited:** Documentation from [`Screen.update`](game.screens.core.base.py.md#screen-update) (game/screens/core/base.py:45).

<a id="storyscreen-draw"></a>

#### `StoryScreen.draw`

`method` | [game/screens/narrative/story.py:436](../../game/screens/narrative/story.py#L436)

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

<a id="accents"></a>

### `ACCENTS`

`constant` | [game/screens/narrative/story.py:19](../../game/screens/narrative/story.py#L19)

```python
ACCENTS
```

---

<a id="neighbour_coats"></a>

### `NEIGHBOUR_COATS`

`constant` | [game/screens/narrative/story.py:27](../../game/screens/narrative/story.py#L27)

```python
NEIGHBOUR_COATS = tuple(FOREIGN_NATION_KEYS)
```

---
