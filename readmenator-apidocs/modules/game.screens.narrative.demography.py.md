# `game.screens.narrative.demography`

> Source: [game/screens/narrative/demography.py:1](../../game/screens/narrative/demography.py#L1) | language `py` | coverage 100.0% | [API index](../index.md)

Экран демографической статистики: пол, возраст, ум и физическая сила.

## Contents

- **Classes:** [`DemographyScreen`](#demographyscreen)
- **Constants:** [`SUMMARY_H`](#summary_h), [`COLUMN_GAP`](#column_gap), [`HEADER_H`](#header_h), [`RIGHT_COLUMN_W`](#right_column_w), [`CLOSE_W`](#close_w), [`CLOSE_H`](#close_h), [`QUALITY_ROW_H`](#quality_row_h), [`LITERACY_ROW_H`](#literacy_row_h), [`READINESS_ROW_H`](#readiness_row_h), [`RIGHT_PANEL_GAP`](#right_panel_gap), [`POPULATION_PANEL_H`](#population_panel_h), [`LEFT_PANEL_GAP`](#left_panel_gap), [`TABLE_HEADER_H`](#table_header_h), [`TABLE_ROW_H`](#table_row_h)

## Type Diagram

```mermaid
classDiagram
    direction LR
    class DemographyScreen
    DemographyScreen : title
    DemographyScreen : __init__()
    DemographyScreen : on_enter()
    DemographyScreen : on_new_game()
    DemographyScreen : update()
    DemographyScreen : close()
    DemographyScreen : handle_escape()
    DemographyScreen : handle_event()
    DemographyScreen : draw()
    class Screen
    Screen <|-- DemographyScreen
```

## Call Graph

Solid arrows stay in this module, dashed arrows leave it.

```mermaid
flowchart LR
    n_game_screens_narrative_demography_py__DemographyScreen_handle_escape(["DemographyScreen.handle_escape"])
    n_game_screens_narrative_demography_py__DemographyScreen_close(["DemographyScreen.close"])
    n_game_screens_narrative_demography_py__DemographyScreen___init__(["DemographyScreen.__init__"])
    n_game_screens_core_base_py__Screen_content_rect["base.Screen.content_rect"]
    n_game_screens_narrative_demography_py__DemographyScreen_handle_event(["DemographyScreen.handle_event"])
    n_game_screens_core_base_py__Screen_handle_buttons["base.Screen.handle_buttons"]
    n_game_screens_narrative_demography_py__DemographyScreen_draw(["DemographyScreen.draw"])
    n_game_presentation_ui_widgets_py__Button_draw["widgets.Button.draw"]
    n_game_screens_narrative_demography_py__DemographyScreen_handle_escape --> n_game_screens_narrative_demography_py__DemographyScreen_close
    n_game_screens_narrative_demography_py__DemographyScreen___init__ -.-> n_game_screens_core_base_py__Screen_content_rect
    n_game_screens_narrative_demography_py__DemographyScreen_handle_event -.-> n_game_screens_core_base_py__Screen_handle_buttons
    n_game_screens_narrative_demography_py__DemographyScreen_draw -.-> n_game_presentation_ui_widgets_py__Button_draw
    n_game_screens_narrative_demography_py__DemographyScreen_draw -.-> n_game_screens_core_base_py__Screen_content_rect
```

## Classes

<a id="demographyscreen"></a>

### `DemographyScreen`

`class` | [game/screens/narrative/demography.py:31](../../game/screens/narrative/demography.py#L31)

```python
class DemographyScreen(Screen)
```

Bases: [`Screen`](game.screens.core.base.py.md#screen)

Подробная демографическая статистика Империи.

**Attributes**

| Name | Type | Default | Description |
|---|---|---|---|
| [`title`](#demographyscreen-title) |  | `'Демография'` |  |

**Members**

| Member | Kind | Summary |
|---|---|---|
| [`__init__`](#demographyscreen-__init__) | constructor | Создаёт экран и кнопку закрытия. |
| [`on_enter`](#demographyscreen-on_enter) | method | Подготавливает экран к показу. |
| [`on_new_game`](#demographyscreen-on_new_game) | method | Сбрасывает экран при старте новой партии. |
| [`update`](#demographyscreen-update) | method | Обновляет доступность кнопки закрытия. |
| [`close`](#demographyscreen-close) | method | Возвращает игрока на экран, с которого открыта статистика. |
| [`handle_escape`](#demographyscreen-handle_escape) | method | ESC закрывает статистику и возвращает на предыдущий экран. |
| [`handle_event`](#demographyscreen-handle_event) | method | Обрабатывает нажатие кнопки «Закрыть». |
| [`draw`](#demographyscreen-draw) | method | Рисует заголовок, сводку, таблицу и распределения качеств. |

<a id="demographyscreen-__init__"></a>

#### `DemographyScreen.__init__`

`constructor` | [game/screens/narrative/demography.py:36](../../game/screens/narrative/demography.py#L36)

```python
def __init__(self, app) -> None
```

Создаёт экран и кнопку закрытия.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `app` |  |  |  |

*Calls:* [`Screen.content_rect`](game.screens.core.base.py.md#screen-content_rect)

*Called by:* [`App.__init__`](game.presentation.app.py.md#app-__init__)

<a id="demographyscreen-on_enter"></a>

#### `DemographyScreen.on_enter`

`method` | [game/screens/narrative/demography.py:56](../../game/screens/narrative/demography.py#L56)

```python
def on_enter(self) -> None
```

Подготавливает экран к показу.

<a id="demographyscreen-on_new_game"></a>

#### `DemographyScreen.on_new_game`

`method` | [game/screens/narrative/demography.py:61](../../game/screens/narrative/demography.py#L61)

```python
def on_new_game(self) -> None
```

Сбрасывает экран при старте новой партии.

<a id="demographyscreen-update"></a>

#### `DemographyScreen.update`

`method` | [game/screens/narrative/demography.py:67](../../game/screens/narrative/demography.py#L67)

```python
def update(self, dt: float) -> None
```

Обновляет доступность кнопки закрытия.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `dt` | `float` |  |  |

<a id="demographyscreen-close"></a>

#### `DemographyScreen.close`

`method` | [game/screens/narrative/demography.py:72](../../game/screens/narrative/demography.py#L72)

```python
def close(self) -> None
```

Возвращает игрока на экран, с которого открыта статистика.

*Called by:* [`DemographyScreen.handle_escape`](#demographyscreen-handle_escape)

<a id="demographyscreen-handle_escape"></a>

#### `DemographyScreen.handle_escape`

`method` | [game/screens/narrative/demography.py:82](../../game/screens/narrative/demography.py#L82)

```python
def handle_escape(self) -> bool
```

ESC закрывает статистику и возвращает на предыдущий экран.

**Returns:** `bool`

*Calls:* [`DemographyScreen.close`](#demographyscreen-close)

<a id="demographyscreen-handle_event"></a>

#### `DemographyScreen.handle_event`

`method` | [game/screens/narrative/demography.py:88](../../game/screens/narrative/demography.py#L88)

```python
def handle_event(self, event: pygame.event.Event) -> None
```

Обрабатывает нажатие кнопки «Закрыть».

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `event` | `pygame.event.Event` |  |  |

*Calls:* [`Screen.handle_buttons`](game.screens.core.base.py.md#screen-handle_buttons)

<a id="demographyscreen-draw"></a>

#### `DemographyScreen.draw`

`method` | [game/screens/narrative/demography.py:167](../../game/screens/narrative/demography.py#L167)

```python
def draw(self, surface: pygame.Surface) -> None
```

Рисует заголовок, сводку, таблицу и распределения качеств.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `surface` | `pygame.Surface` |  |  |

*Calls:* [`Button.draw`](game.presentation.ui.widgets.py.md#button-draw), [`Screen.content_rect`](game.screens.core.base.py.md#screen-content_rect)

---

## Constants

<a id="summary_h"></a>

### `SUMMARY_H`

`constant` | [game/screens/narrative/demography.py:15](../../game/screens/narrative/demography.py#L15)

```python
SUMMARY_H = 124
```

---

<a id="column_gap"></a>

### `COLUMN_GAP`

`constant` | [game/screens/narrative/demography.py:16](../../game/screens/narrative/demography.py#L16)

```python
COLUMN_GAP = 12
```

---

<a id="header_h"></a>

### `HEADER_H`

`constant` | [game/screens/narrative/demography.py:17](../../game/screens/narrative/demography.py#L17)

```python
HEADER_H = 72
```

---

<a id="right_column_w"></a>

### `RIGHT_COLUMN_W`

`constant` | [game/screens/narrative/demography.py:18](../../game/screens/narrative/demography.py#L18)

```python
RIGHT_COLUMN_W = 512
```

---

<a id="close_w"></a>

### `CLOSE_W`

`constant` | [game/screens/narrative/demography.py:19](../../game/screens/narrative/demography.py#L19)

```python
CLOSE_W = 160
```

---

<a id="close_h"></a>

### `CLOSE_H`

`constant` | [game/screens/narrative/demography.py:20](../../game/screens/narrative/demography.py#L20)

```python
CLOSE_H = 34
```

---

<a id="quality_row_h"></a>

### `QUALITY_ROW_H`

`constant` | [game/screens/narrative/demography.py:21](../../game/screens/narrative/demography.py#L21)

```python
QUALITY_ROW_H = 20
```

---

<a id="literacy_row_h"></a>

### `LITERACY_ROW_H`

`constant` | [game/screens/narrative/demography.py:22](../../game/screens/narrative/demography.py#L22)

```python
LITERACY_ROW_H = 26
```

---

<a id="readiness_row_h"></a>

### `READINESS_ROW_H`

`constant` | [game/screens/narrative/demography.py:23](../../game/screens/narrative/demography.py#L23)

```python
READINESS_ROW_H = 26
```

---

<a id="right_panel_gap"></a>

### `RIGHT_PANEL_GAP`

`constant` | [game/screens/narrative/demography.py:24](../../game/screens/narrative/demography.py#L24)

```python
RIGHT_PANEL_GAP = 10
```

---

<a id="population_panel_h"></a>

### `POPULATION_PANEL_H`

`constant` | [game/screens/narrative/demography.py:25](../../game/screens/narrative/demography.py#L25)

```python
POPULATION_PANEL_H = 286
```

---

<a id="left_panel_gap"></a>

### `LEFT_PANEL_GAP`

`constant` | [game/screens/narrative/demography.py:26](../../game/screens/narrative/demography.py#L26)

```python
LEFT_PANEL_GAP = 10
```

---

<a id="table_header_h"></a>

### `TABLE_HEADER_H`

`constant` | [game/screens/narrative/demography.py:27](../../game/screens/narrative/demography.py#L27)

```python
TABLE_HEADER_H = 32
```

---

<a id="table_row_h"></a>

### `TABLE_ROW_H`

`constant` | [game/screens/narrative/demography.py:28](../../game/screens/narrative/demography.py#L28)

```python
TABLE_ROW_H = 56
```

---
