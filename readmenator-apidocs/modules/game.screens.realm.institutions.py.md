# `game.screens.realm.institutions`

> Source: [game/screens/realm/institutions.py:1](../../game/screens/realm/institutions.py#L1) | language `py` | coverage 92.3% | [API index](../index.md)

Экран ключевых ведомств: вкладки, сводка и карточки учреждений.

## Contents

- **Classes:** [`InstitutionsScreen`](#institutionsscreen)
- **Constants:** [`TAB_H`](#tab_h), [`TAB_GAP`](#tab_gap), [`BODY_TOP`](#body_top), [`CARD_H`](#card_h), [`CARD_GAP`](#card_gap), [`CARD_DESC_H`](#card_desc_h), [`CARD_ROWS_TOP`](#card_rows_top), [`CARD_ROW_H`](#card_row_h), [`CARD_BOTTOM_PAD`](#card_bottom_pad), [`FUNDING_ROWS`](#funding_rows), [`FUNDING_BUTTON_W`](#funding_button_w), [`FUNDING_BUTTON_H`](#funding_button_h), [`FUNDING_BUTTON_GAP`](#funding_button_gap), [`ACTION_BUTTON_W`](#action_button_w), [`ACTION_BUTTON_H`](#action_button_h), [`STEP_FIELD_W`](#step_field_w), [`STEP_FIELD_H`](#step_field_h), [`GROUP_GAP`](#group_gap), [`SCROLL_STEP`](#scroll_step)

## Type Diagram

```mermaid
classDiagram
    direction LR
    class InstitutionsScreen
    InstitutionsScreen : title
    InstitutionsScreen : __init__()
    InstitutionsScreen : captures_text()
    InstitutionsScreen : handle_escape()
    InstitutionsScreen : select_tab()
    InstitutionsScreen : funding_step()
    InstitutionsScreen : set_funding_step()
    InstitutionsScreen : on_enter()
    InstitutionsScreen : on_new_game()
    InstitutionsScreen : handle_event()
    InstitutionsScreen : update()
    InstitutionsScreen : draw()
    class CourtPanelMixin
    CourtPanelMixin <|-- InstitutionsScreen
    class Screen
    Screen <|-- InstitutionsScreen
```

## Call Graph

Solid arrows stay in this module, dashed arrows leave it.

```mermaid
flowchart LR
    n_game_screens_realm_institutions_py__InstitutionsScreen___init__(["InstitutionsScreen.__init__"])
    n_game_screens_core_base_py__Screen_content_rect["base.Screen.content_rect"]
    n_game_screens_realm_institutions_py__InstitutionsScreen_set_funding_step(["InstitutionsScreen.set_funding_step"])
    n_game_presentation_ui_widgets_py__InputField_set_text["widgets.InputField.set_text"]
    n_game_screens_realm_institutions_py__InstitutionsScreen_on_new_game(["InstitutionsScreen.on_new_game"])
    n_game_screens_realm_institutions_py__InstitutionsScreen_handle_event(["InstitutionsScreen.handle_event"])
    n_game_presentation_ui_widgets_py__InputField_contains["widgets.InputField.contains"]
    n_game_presentation_ui_widgets_py__InputField_handle_key["widgets.InputField.handle_key"]
    n_game_screens_core_base_py__Screen_handle_buttons["base.Screen.handle_buttons"]
    n_game_screens_realm_institutions_py__InstitutionsScreen___init__ -.-> n_game_screens_core_base_py__Screen_content_rect
    n_game_screens_realm_institutions_py__InstitutionsScreen_set_funding_step -.-> n_game_presentation_ui_widgets_py__InputField_set_text
    n_game_screens_realm_institutions_py__InstitutionsScreen_on_new_game -.-> n_game_presentation_ui_widgets_py__InputField_set_text
    n_game_screens_realm_institutions_py__InstitutionsScreen_handle_event -.-> n_game_presentation_ui_widgets_py__InputField_contains
    n_game_screens_realm_institutions_py__InstitutionsScreen_handle_event -.-> n_game_presentation_ui_widgets_py__InputField_handle_key
    n_game_screens_realm_institutions_py__InstitutionsScreen_handle_event -.-> n_game_screens_core_base_py__Screen_content_rect
    n_game_screens_realm_institutions_py__InstitutionsScreen_handle_event -.-> n_game_screens_core_base_py__Screen_handle_buttons
```

## Classes

<a id="institutionsscreen"></a>

### `InstitutionsScreen`

`class` | [game/screens/realm/institutions.py:37](../../game/screens/realm/institutions.py#L37)

```python
class InstitutionsScreen(CourtPanelMixin, Screen)
```

Bases: [`CourtPanelMixin`](game.screens.realm.court.py.md#courtpanelmixin), [`Screen`](game.screens.core.base.py.md#screen)

Ключевые ведомства Империи: вкладки сверху и карточки внутри.

**Attributes**

| Name | Type | Default | Description |
|---|---|---|---|
| [`title`](#institutionsscreen-title) |  | `_SCREEN['title']` |  |

**Members**

| Member | Kind | Summary |
|---|---|---|
| [`__init__`](#institutionsscreen-__init__) | constructor |  |
| [`captures_text`](#institutionsscreen-captures_text) | property | Перехватывает ли экран цифровые клавиши для поля шага. |
| [`handle_escape`](#institutionsscreen-handle_escape) | method | Снимает фокус с поля шага; иначе ESC открывает паузу. |
| [`select_tab`](#institutionsscreen-select_tab) | method | Переключает вкладку ведомства и сбрасывает прокрутку. |
| [`funding_step`](#institutionsscreen-funding_step) | method | Шаг финансирования из поля ввода в пределах правил JSON. |
| [`set_funding_step`](#institutionsscreen-set_funding_step) | method | Программно задаёт шаг финансирования и обновляет решения. |
| [`on_enter`](#institutionsscreen-on_enter) | method | Вызывается при каждом переходе на экран. |
| [`on_new_game`](#institutionsscreen-on_new_game) | method | Вызывается при старте новой партии. |
| [`handle_event`](#institutionsscreen-handle_event) | method | Обрабатывает ввод; переопределяется конкретным экраном. |
| [`update`](#institutionsscreen-update) | method | Обновляет состояние экрана за ``dt`` секунд. |
| [`draw`](#institutionsscreen-draw) | method | Рисует экран на общей поверхности приложения. |

<a id="institutionsscreen-__init__"></a>

#### `InstitutionsScreen.__init__`

`constructor` | [game/screens/realm/institutions.py:42](../../game/screens/realm/institutions.py#L42)

```python
def __init__(self, app) -> None
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `app` |  |  |  |

*Calls:* [`Screen.content_rect`](game.screens.core.base.py.md#screen-content_rect)

*Called by:* [`App.__init__`](game.presentation.app.py.md#app-__init__)

<a id="institutionsscreen-captures_text"></a>

#### `InstitutionsScreen.captures_text`

`property` | [game/screens/realm/institutions.py:178](../../game/screens/realm/institutions.py#L178)

Decorators: `@property`

```python
def captures_text(self) -> bool
```

Перехватывает ли экран цифровые клавиши для поля шага.

**Returns:** `bool`

<a id="institutionsscreen-handle_escape"></a>

#### `InstitutionsScreen.handle_escape`

`method` | [game/screens/realm/institutions.py:183](../../game/screens/realm/institutions.py#L183)

```python
def handle_escape(self) -> bool
```

Снимает фокус с поля шага; иначе ESC открывает паузу.

**Returns:** `bool`

<a id="institutionsscreen-select_tab"></a>

#### `InstitutionsScreen.select_tab`

`method` | [game/screens/realm/institutions.py:193](../../game/screens/realm/institutions.py#L193)

```python
def select_tab(self, key: str) -> None
```

Переключает вкладку ведомства и сбрасывает прокрутку.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `key` | `str` |  |  |

<a id="institutionsscreen-funding_step"></a>

#### `InstitutionsScreen.funding_step`

`method` | [game/screens/realm/institutions.py:204](../../game/screens/realm/institutions.py#L204)

```python
def funding_step(self) -> int
```

Шаг финансирования из поля ввода в пределах правил JSON.

**Returns:** `int`

<a id="institutionsscreen-set_funding_step"></a>

#### `InstitutionsScreen.set_funding_step`

`method` | [game/screens/realm/institutions.py:214](../../game/screens/realm/institutions.py#L214)

```python
def set_funding_step(self, step: int) -> None
```

Программно задаёт шаг финансирования и обновляет решения.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `step` | `int` |  |  |

*Calls:* [`InputField.set_text`](game.presentation.ui.widgets.py.md#inputfield-set_text)

<a id="institutionsscreen-on_enter"></a>

#### `InstitutionsScreen.on_enter`

`method` | [game/screens/realm/institutions.py:400](../../game/screens/realm/institutions.py#L400)

```python
def on_enter(self) -> None
```

Вызывается при каждом переходе на экран.

> **Inherited:** Documentation from [`Screen.on_enter`](game.screens.core.base.py.md#screen-on_enter) (game/screens/core/base.py:36).

<a id="institutionsscreen-on_new_game"></a>

#### `InstitutionsScreen.on_new_game`

`method` | [game/screens/realm/institutions.py:409](../../game/screens/realm/institutions.py#L409)

```python
def on_new_game(self) -> None
```

Вызывается при старте новой партии.

> **Inherited:** Documentation from [`Screen.on_new_game`](game.screens.core.base.py.md#screen-on_new_game) (game/screens/core/base.py:39).

*Calls:* [`InputField.set_text`](game.presentation.ui.widgets.py.md#inputfield-set_text)

<a id="institutionsscreen-handle_event"></a>

#### `InstitutionsScreen.handle_event`

`method` | [game/screens/realm/institutions.py:514](../../game/screens/realm/institutions.py#L514)

```python
def handle_event(self, event: pygame.event.Event) -> None
```

Обрабатывает ввод; переопределяется конкретным экраном.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `event` | `pygame.event.Event` |  |  |

> **Inherited:** Documentation from [`Screen.handle_event`](game.screens.core.base.py.md#screen-handle_event) (game/screens/core/base.py:42).

*Calls:* [`InputField.contains`](game.presentation.ui.widgets.py.md#inputfield-contains), [`InputField.handle_key`](game.presentation.ui.widgets.py.md#inputfield-handle_key), [`Screen.content_rect`](game.screens.core.base.py.md#screen-content_rect), [`Screen.handle_buttons`](game.screens.core.base.py.md#screen-handle_buttons)

<a id="institutionsscreen-update"></a>

#### `InstitutionsScreen.update`

`method` | [game/screens/realm/institutions.py:562](../../game/screens/realm/institutions.py#L562)

```python
def update(self, dt: float) -> None
```

Обновляет состояние экрана за ``dt`` секунд.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `dt` | `float` |  |  |

> **Inherited:** Documentation from [`Screen.update`](game.screens.core.base.py.md#screen-update) (game/screens/core/base.py:45).

<a id="institutionsscreen-draw"></a>

#### `InstitutionsScreen.draw`

`method` | [game/screens/realm/institutions.py:943](../../game/screens/realm/institutions.py#L943)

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

<a id="tab_h"></a>

### `TAB_H`

`constant` | [game/screens/realm/institutions.py:16](../../game/screens/realm/institutions.py#L16)

```python
TAB_H = 40
```

---

<a id="tab_gap"></a>

### `TAB_GAP`

`constant` | [game/screens/realm/institutions.py:17](../../game/screens/realm/institutions.py#L17)

```python
TAB_GAP = 8
```

---

<a id="body_top"></a>

### `BODY_TOP`

`constant` | [game/screens/realm/institutions.py:18](../../game/screens/realm/institutions.py#L18)

```python
BODY_TOP = 110
```

---

<a id="card_h"></a>

### `CARD_H`

`constant` | [game/screens/realm/institutions.py:19](../../game/screens/realm/institutions.py#L19)

```python
CARD_H = 272
```

---

<a id="card_gap"></a>

### `CARD_GAP`

`constant` | [game/screens/realm/institutions.py:20](../../game/screens/realm/institutions.py#L20)

```python
CARD_GAP = 12
```

---

<a id="card_desc_h"></a>

### `CARD_DESC_H`

`constant` | [game/screens/realm/institutions.py:21](../../game/screens/realm/institutions.py#L21)

```python
CARD_DESC_H = 54
```

---

<a id="card_rows_top"></a>

### `CARD_ROWS_TOP`

`constant` | [game/screens/realm/institutions.py:22](../../game/screens/realm/institutions.py#L22)

```python
CARD_ROWS_TOP = 120
```

---

<a id="card_row_h"></a>

### `CARD_ROW_H`

`constant` | [game/screens/realm/institutions.py:23](../../game/screens/realm/institutions.py#L23)

```python
CARD_ROW_H = 18
```

---

<a id="card_bottom_pad"></a>

### `CARD_BOTTOM_PAD`

`constant` | [game/screens/realm/institutions.py:24](../../game/screens/realm/institutions.py#L24)

```python
CARD_BOTTOM_PAD = 12
```

---

<a id="funding_rows"></a>

### `FUNDING_ROWS`

`constant` | [game/screens/realm/institutions.py:25](../../game/screens/realm/institutions.py#L25)

```python
FUNDING_ROWS = 2
```

---

<a id="funding_button_w"></a>

### `FUNDING_BUTTON_W`

`constant` | [game/screens/realm/institutions.py:26](../../game/screens/realm/institutions.py#L26)

```python
FUNDING_BUTTON_W = 136
```

---

<a id="funding_button_h"></a>

### `FUNDING_BUTTON_H`

`constant` | [game/screens/realm/institutions.py:27](../../game/screens/realm/institutions.py#L27)

```python
FUNDING_BUTTON_H = 34
```

---

<a id="funding_button_gap"></a>

### `FUNDING_BUTTON_GAP`

`constant` | [game/screens/realm/institutions.py:28](../../game/screens/realm/institutions.py#L28)

```python
FUNDING_BUTTON_GAP = 8
```

---

<a id="action_button_w"></a>

### `ACTION_BUTTON_W`

`constant` | [game/screens/realm/institutions.py:29](../../game/screens/realm/institutions.py#L29)

```python
ACTION_BUTTON_W = 168
```

---

<a id="action_button_h"></a>

### `ACTION_BUTTON_H`

`constant` | [game/screens/realm/institutions.py:30](../../game/screens/realm/institutions.py#L30)

```python
ACTION_BUTTON_H = 34
```

---

<a id="step_field_w"></a>

### `STEP_FIELD_W`

`constant` | [game/screens/realm/institutions.py:31](../../game/screens/realm/institutions.py#L31)

```python
STEP_FIELD_W = 64
```

---

<a id="step_field_h"></a>

### `STEP_FIELD_H`

`constant` | [game/screens/realm/institutions.py:32](../../game/screens/realm/institutions.py#L32)

```python
STEP_FIELD_H = 28
```

---

<a id="group_gap"></a>

### `GROUP_GAP`

`constant` | [game/screens/realm/institutions.py:33](../../game/screens/realm/institutions.py#L33)

```python
GROUP_GAP = 24
```

---

<a id="scroll_step"></a>

### `SCROLL_STEP`

`constant` | [game/screens/realm/institutions.py:34](../../game/screens/realm/institutions.py#L34)

```python
SCROLL_STEP = 64
```

---
