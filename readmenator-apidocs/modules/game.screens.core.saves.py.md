# `game.screens.core.saves`

> Source: [game/screens/core/saves.py:1](../../game/screens/core/saves.py#L1) | language `py` | coverage 90.0% | [API index](../index.md)

Экран сохранений: автослот и три ручных слота.

## Contents

- **Classes:** [`SavesScreen`](#savesscreen)
- **Constants:** [`SLOT_H`](#slot_h), [`SLOT_GAP`](#slot_gap)

## Type Diagram

```mermaid
classDiagram
    direction LR
    class SavesScreen
    SavesScreen : title
    SavesScreen : __init__()
    SavesScreen : show_chrome()
    SavesScreen : refresh()
    SavesScreen : on_enter()
    SavesScreen : on_new_game()
    SavesScreen : handle_event()
    SavesScreen : update()
    SavesScreen : draw()
    class Screen
    Screen <|-- SavesScreen
```

## Call Graph

Solid arrows stay in this module, dashed arrows leave it.

```mermaid
flowchart LR
    n_game_screens_core_saves_py__SavesScreen_on_enter(["SavesScreen.on_enter"])
    n_game_screens_core_saves_py__SavesScreen_refresh(["SavesScreen.refresh"])
    n_game_screens_core_saves_py__SavesScreen_on_new_game(["SavesScreen.on_new_game"])
    n_game_screens_core_saves_py__SavesScreen___init__(["SavesScreen.__init__"])
    n_game_screens_core_base_py__Screen_content_rect["base.Screen.content_rect"]
    n_game_screens_core_saves_py__SavesScreen_handle_event(["SavesScreen.handle_event"])
    n_game_screens_core_base_py__Screen_handle_buttons["base.Screen.handle_buttons"]
    n_game_screens_core_saves_py__SavesScreen_draw(["SavesScreen.draw"])
    n_game_core_storage_py__saves_dir["storage.saves_dir"]
    n_game_presentation_ui_widgets_py__Button_draw["widgets.Button.draw"]
    n_game_presentation_ui_widgets_py__SectionTitle_draw["widgets.SectionTitle.draw"]
    n_game_screens_core_base_py__Screen_current_notice["base.Screen.current_notice"]
    n_game_screens_core_saves_py__SavesScreen_on_enter --> n_game_screens_core_saves_py__SavesScreen_refresh
    n_game_screens_core_saves_py__SavesScreen_on_new_game --> n_game_screens_core_saves_py__SavesScreen_refresh
    n_game_screens_core_saves_py__SavesScreen___init__ -.-> n_game_screens_core_base_py__Screen_content_rect
    n_game_screens_core_saves_py__SavesScreen_handle_event -.-> n_game_screens_core_base_py__Screen_handle_buttons
    n_game_screens_core_saves_py__SavesScreen_draw -.-> n_game_core_storage_py__saves_dir
    n_game_screens_core_saves_py__SavesScreen_draw -.-> n_game_presentation_ui_widgets_py__Button_draw
    n_game_screens_core_saves_py__SavesScreen_draw -.-> n_game_presentation_ui_widgets_py__SectionTitle_draw
    n_game_screens_core_saves_py__SavesScreen_draw -.-> n_game_screens_core_base_py__Screen_content_rect
    n_game_screens_core_saves_py__SavesScreen_draw -.-> n_game_screens_core_base_py__Screen_current_notice
```

## Classes

<a id="savesscreen"></a>

### `SavesScreen`

`class` | [game/screens/core/saves.py:24](../../game/screens/core/saves.py#L24)

```python
class SavesScreen(Screen)
```

Bases: [`Screen`](game.screens.core.base.py.md#screen)

Слоты сохранений: загрузка, запись и удаление.

**Attributes**

| Name | Type | Default | Description |
|---|---|---|---|
| [`title`](#savesscreen-title) |  | `'Сохранения'` |  |

**Members**

| Member | Kind | Summary |
|---|---|---|
| [`__init__`](#savesscreen-__init__) | constructor |  |
| [`show_chrome`](#savesscreen-show_chrome) | property | Скрывает общий каркас, пока партии ещё нет. |
| [`refresh`](#savesscreen-refresh) | method | Перечитывает описания всех слотов из хранилища. |
| [`on_enter`](#savesscreen-on_enter) | method | Вызывается при каждом переходе на экран. |
| [`on_new_game`](#savesscreen-on_new_game) | method | Вызывается при старте новой партии. |
| [`handle_event`](#savesscreen-handle_event) | method | Обрабатывает ввод; переопределяется конкретным экраном. |
| [`update`](#savesscreen-update) | method | Обновляет состояние экрана за ``dt`` секунд. |
| [`draw`](#savesscreen-draw) | method | Рисует экран на общей поверхности приложения. |

<a id="savesscreen-__init__"></a>

#### `SavesScreen.__init__`

`constructor` | [game/screens/core/saves.py:29](../../game/screens/core/saves.py#L29)

```python
def __init__(self, app) -> None
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `app` |  |  |  |

*Calls:* [`Screen.content_rect`](game.screens.core.base.py.md#screen-content_rect)

*Called by:* [`App.__init__`](game.presentation.app.py.md#app-__init__)

<a id="savesscreen-show_chrome"></a>

#### `SavesScreen.show_chrome`

`property` | [game/screens/core/saves.py:43](../../game/screens/core/saves.py#L43)

Decorators: `@property`

```python
def show_chrome(self) -> bool
```

Скрывает общий каркас, пока партии ещё нет.

**Returns:** `bool`

<a id="savesscreen-refresh"></a>

#### `SavesScreen.refresh`

`method` | [game/screens/core/saves.py:50](../../game/screens/core/saves.py#L50)

```python
def refresh(self) -> None
```

Перечитывает описания всех слотов из хранилища.

*Called by:* [`SavesScreen.on_enter`](#savesscreen-on_enter), [`SavesScreen.on_new_game`](#savesscreen-on_new_game)

<a id="savesscreen-on_enter"></a>

#### `SavesScreen.on_enter`

`method` | [game/screens/core/saves.py:60](../../game/screens/core/saves.py#L60)

```python
def on_enter(self) -> None
```

Вызывается при каждом переходе на экран.

> **Inherited:** Documentation from [`Screen.on_enter`](game.screens.core.base.py.md#screen-on_enter) (game/screens/core/base.py:36).

*Calls:* [`SavesScreen.refresh`](#savesscreen-refresh)

<a id="savesscreen-on_new_game"></a>

#### `SavesScreen.on_new_game`

`method` | [game/screens/core/saves.py:63](../../game/screens/core/saves.py#L63)

```python
def on_new_game(self) -> None
```

Вызывается при старте новой партии.

> **Inherited:** Documentation from [`Screen.on_new_game`](game.screens.core.base.py.md#screen-on_new_game) (game/screens/core/base.py:39).

*Calls:* [`SavesScreen.refresh`](#savesscreen-refresh)

<a id="savesscreen-handle_event"></a>

#### `SavesScreen.handle_event`

`method` | [game/screens/core/saves.py:93](../../game/screens/core/saves.py#L93)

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

<a id="savesscreen-update"></a>

#### `SavesScreen.update`

`method` | [game/screens/core/saves.py:136](../../game/screens/core/saves.py#L136)

```python
def update(self, dt: float) -> None
```

Обновляет состояние экрана за ``dt`` секунд.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `dt` | `float` |  |  |

> **Inherited:** Documentation from [`Screen.update`](game.screens.core.base.py.md#screen-update) (game/screens/core/base.py:45).

<a id="savesscreen-draw"></a>

#### `SavesScreen.draw`

`method` | [game/screens/core/saves.py:245](../../game/screens/core/saves.py#L245)

```python
def draw(self, surface: pygame.Surface) -> None
```

Рисует экран на общей поверхности приложения.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `surface` | `pygame.Surface` |  |  |

> **Inherited:** Documentation from [`Screen.draw`](game.screens.core.base.py.md#screen-draw) (game/screens/core/base.py:48).

*Calls:* [`saves_dir`](game.core.storage.py.md#saves_dir), [`Button.draw`](game.presentation.ui.widgets.py.md#button-draw), [`SectionTitle.draw`](game.presentation.ui.widgets.py.md#sectiontitle-draw), [`Screen.content_rect`](game.screens.core.base.py.md#screen-content_rect), [`Screen.current_notice`](game.screens.core.base.py.md#screen-current_notice)

---

## Constants

<a id="slot_h"></a>

### `SLOT_H`

`constant` | [game/screens/core/saves.py:20](../../game/screens/core/saves.py#L20)

```python
SLOT_H = 96
```

---

<a id="slot_gap"></a>

### `SLOT_GAP`

`constant` | [game/screens/core/saves.py:21](../../game/screens/core/saves.py#L21)

```python
SLOT_GAP = 12
```

---
