# `game.screens.realm.army`

> Source: [game/screens/realm/army.py:1](../../game/screens/realm/army.py#L1) | language `py` | coverage 91.7% | [API index](../index.md)

Экран армии: найм, роспуск, людские ресурсы.

## Contents

- **Classes:** [`ArmyScreen`](#armyscreen)
- **Constants:** [`MANPOWER_COLORS`](#manpower_colors), [`UNIT_FALLBACK_SPRITES`](#unit_fallback_sprites), [`ROW_HEIGHT`](#row_height), [`ROW_STEP`](#row_step), [`SUMMARY_HEIGHT`](#summary_height), [`CAMP_HEIGHT`](#camp_height), [`RECRUIT_W`](#recruit_w), [`DISBAND_W`](#disband_w), [`BUTTON_GAP`](#button_gap), [`BUTTON_RIGHT_PAD`](#button_right_pad), [`BUTTONS_RESERVED_W`](#buttons_reserved_w), [`QUANTITY_BAR_TOP`](#quantity_bar_top), [`QUANTITY_BAR_H`](#quantity_bar_h), [`QUANTITY_LABEL_W`](#quantity_label_w), [`QUANTITY_BUTTON_W`](#quantity_button_w), [`QUANTITY_BUTTON_H`](#quantity_button_h), [`QUANTITY_FIELD_W`](#quantity_field_w), [`QUANTITY_GAP`](#quantity_gap), [`ROWS_TOP`](#rows_top)

## Type Diagram

```mermaid
classDiagram
    direction LR
    class ArmyScreen
    ArmyScreen : title
    ArmyScreen : __init__()
    ArmyScreen : recruit_quantity()
    ArmyScreen : set_recruit_quantity()
    ArmyScreen : captures_text()
    ArmyScreen : handle_escape()
    ArmyScreen : handle_event()
    ArmyScreen : on_enter()
    ArmyScreen : on_new_game()
    ArmyScreen : update()
    ArmyScreen : draw()
    class Screen
    Screen <|-- ArmyScreen
```

## Call Graph

Solid arrows stay in this module, dashed arrows leave it.

```mermaid
flowchart LR
    n_game_screens_realm_army_py__ArmyScreen___init__(["ArmyScreen.__init__"])
    n_game_screens_core_base_py__Screen_content_rect["base.Screen.content_rect"]
    n_game_screens_realm_army_py__ArmyScreen_set_recruit_quantity(["ArmyScreen.set_recruit_quantity"])
    n_game_presentation_ui_widgets_py__InputField_set_text["widgets.InputField.set_text"]
    n_game_screens_realm_army_py__ArmyScreen_handle_event(["ArmyScreen.handle_event"])
    n_game_presentation_ui_widgets_py__InputField_contains["widgets.InputField.contains"]
    n_game_presentation_ui_widgets_py__InputField_handle_key["widgets.InputField.handle_key"]
    n_game_screens_core_base_py__Screen_handle_buttons["base.Screen.handle_buttons"]
    n_game_screens_realm_army_py__ArmyScreen_on_enter(["ArmyScreen.on_enter"])
    n_game_screens_realm_army_py__ArmyScreen_on_new_game(["ArmyScreen.on_new_game"])
    n_game_screens_realm_army_py__ArmyScreen___init__ -.-> n_game_screens_core_base_py__Screen_content_rect
    n_game_screens_realm_army_py__ArmyScreen_set_recruit_quantity -.-> n_game_presentation_ui_widgets_py__InputField_set_text
    n_game_screens_realm_army_py__ArmyScreen_handle_event -.-> n_game_presentation_ui_widgets_py__InputField_contains
    n_game_screens_realm_army_py__ArmyScreen_handle_event -.-> n_game_presentation_ui_widgets_py__InputField_handle_key
    n_game_screens_realm_army_py__ArmyScreen_handle_event -.-> n_game_screens_core_base_py__Screen_handle_buttons
    n_game_screens_realm_army_py__ArmyScreen_on_enter -.-> n_game_presentation_ui_widgets_py__InputField_set_text
    n_game_screens_realm_army_py__ArmyScreen_on_new_game -.-> n_game_presentation_ui_widgets_py__InputField_set_text
```

## Classes

<a id="armyscreen"></a>

### `ArmyScreen`

`class` | [game/screens/realm/army.py:48](../../game/screens/realm/army.py#L48)

```python
class ArmyScreen(Screen)
```

Bases: [`Screen`](game.screens.core.base.py.md#screen)

Экран армии: гарнизон, найм, роспуск и людские ресурсы.

**Attributes**

| Name | Type | Default | Description |
|---|---|---|---|
| [`title`](#armyscreen-title) |  | `rules.ARMY_SCREEN.title` |  |

**Members**

| Member | Kind | Summary |
|---|---|---|
| [`__init__`](#armyscreen-__init__) | constructor |  |
| [`recruit_quantity`](#armyscreen-recruit_quantity) | method | Текущее количество найма в пределах правил JSON. |
| [`set_recruit_quantity`](#armyscreen-set_recruit_quantity) | method | Программно задаёт количество найма с ограничением диапазона. |
| [`captures_text`](#armyscreen-captures_text) | property | Перехватывает ли экран цифровые клавиши для поля количества. |
| [`handle_escape`](#armyscreen-handle_escape) | method | Снимает фокус с поля количества; иначе ESC открывает паузу. |
| [`handle_event`](#armyscreen-handle_event) | method | Обрабатывает ввод; переопределяется конкретным экраном. |
| [`on_enter`](#armyscreen-on_enter) | method | Вызывается при каждом переходе на экран. |
| [`on_new_game`](#armyscreen-on_new_game) | method | Вызывается при старте новой партии. |
| [`update`](#armyscreen-update) | method | Обновляет состояние экрана за ``dt`` секунд. |
| [`draw`](#armyscreen-draw) | method | Рисует экран на общей поверхности приложения. |

<a id="armyscreen-__init__"></a>

#### `ArmyScreen.__init__`

`constructor` | [game/screens/realm/army.py:53](../../game/screens/realm/army.py#L53)

```python
def __init__(self, app) -> None
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `app` |  |  |  |

*Calls:* [`Screen.content_rect`](game.screens.core.base.py.md#screen-content_rect)

*Called by:* [`App.__init__`](game.presentation.app.py.md#app-__init__)

<a id="armyscreen-recruit_quantity"></a>

#### `ArmyScreen.recruit_quantity`

`method` | [game/screens/realm/army.py:296](../../game/screens/realm/army.py#L296)

```python
def recruit_quantity(self) -> int
```

Текущее количество найма в пределах правил JSON.

**Returns:** `int`

<a id="armyscreen-set_recruit_quantity"></a>

#### `ArmyScreen.set_recruit_quantity`

`method` | [game/screens/realm/army.py:308](../../game/screens/realm/army.py#L308)

```python
def set_recruit_quantity(self, count: int) -> None
```

Программно задаёт количество найма с ограничением диапазона.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `count` | `int` |  |  |

*Calls:* [`InputField.set_text`](game.presentation.ui.widgets.py.md#inputfield-set_text)

<a id="armyscreen-captures_text"></a>

#### `ArmyScreen.captures_text`

`property` | [game/screens/realm/army.py:366](../../game/screens/realm/army.py#L366)

Decorators: `@property`

```python
def captures_text(self) -> bool
```

Перехватывает ли экран цифровые клавиши для поля количества.

**Returns:** `bool`

<a id="armyscreen-handle_escape"></a>

#### `ArmyScreen.handle_escape`

`method` | [game/screens/realm/army.py:371](../../game/screens/realm/army.py#L371)

```python
def handle_escape(self) -> bool
```

Снимает фокус с поля количества; иначе ESC открывает паузу.

**Returns:** `bool`

<a id="armyscreen-handle_event"></a>

#### `ArmyScreen.handle_event`

`method` | [game/screens/realm/army.py:395](../../game/screens/realm/army.py#L395)

```python
def handle_event(self, event: pygame.event.Event) -> None
```

Обрабатывает ввод; переопределяется конкретным экраном.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `event` | `pygame.event.Event` |  |  |

> **Inherited:** Documentation from [`Screen.handle_event`](game.screens.core.base.py.md#screen-handle_event) (game/screens/core/base.py:42).

*Calls:* [`InputField.contains`](game.presentation.ui.widgets.py.md#inputfield-contains), [`InputField.handle_key`](game.presentation.ui.widgets.py.md#inputfield-handle_key), [`Screen.handle_buttons`](game.screens.core.base.py.md#screen-handle_buttons)

<a id="armyscreen-on_enter"></a>

#### `ArmyScreen.on_enter`

`method` | [game/screens/realm/army.py:426](../../game/screens/realm/army.py#L426)

```python
def on_enter(self) -> None
```

Вызывается при каждом переходе на экран.

> **Inherited:** Documentation from [`Screen.on_enter`](game.screens.core.base.py.md#screen-on_enter) (game/screens/core/base.py:36).

*Calls:* [`InputField.set_text`](game.presentation.ui.widgets.py.md#inputfield-set_text)

<a id="armyscreen-on_new_game"></a>

#### `ArmyScreen.on_new_game`

`method` | [game/screens/realm/army.py:431](../../game/screens/realm/army.py#L431)

```python
def on_new_game(self) -> None
```

Вызывается при старте новой партии.

> **Inherited:** Documentation from [`Screen.on_new_game`](game.screens.core.base.py.md#screen-on_new_game) (game/screens/core/base.py:39).

*Calls:* [`InputField.set_text`](game.presentation.ui.widgets.py.md#inputfield-set_text)

<a id="armyscreen-update"></a>

#### `ArmyScreen.update`

`method` | [game/screens/realm/army.py:439](../../game/screens/realm/army.py#L439)

```python
def update(self, dt: float) -> None
```

Обновляет состояние экрана за ``dt`` секунд.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `dt` | `float` |  |  |

> **Inherited:** Documentation from [`Screen.update`](game.screens.core.base.py.md#screen-update) (game/screens/core/base.py:45).

<a id="armyscreen-draw"></a>

#### `ArmyScreen.draw`

`method` | [game/screens/realm/army.py:998](../../game/screens/realm/army.py#L998)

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

<a id="manpower_colors"></a>

### `MANPOWER_COLORS`

`constant` | [game/screens/realm/army.py:15](../../game/screens/realm/army.py#L15)

```python
MANPOWER_COLORS
```

---

<a id="unit_fallback_sprites"></a>

### `UNIT_FALLBACK_SPRITES`

`constant` | [game/screens/realm/army.py:22](../../game/screens/realm/army.py#L22)

```python
UNIT_FALLBACK_SPRITES
```

---

<a id="row_height"></a>

### `ROW_HEIGHT`

`constant` | [game/screens/realm/army.py:29](../../game/screens/realm/army.py#L29)

```python
ROW_HEIGHT = 112
```

---

<a id="row_step"></a>

### `ROW_STEP`

`constant` | [game/screens/realm/army.py:30](../../game/screens/realm/army.py#L30)

```python
ROW_STEP = 122
```

---

<a id="summary_height"></a>

### `SUMMARY_HEIGHT`

`constant` | [game/screens/realm/army.py:31](../../game/screens/realm/army.py#L31)

```python
SUMMARY_HEIGHT = 84
```

---

<a id="camp_height"></a>

### `CAMP_HEIGHT`

`constant` | [game/screens/realm/army.py:32](../../game/screens/realm/army.py#L32)

```python
CAMP_HEIGHT = 132
```

---

<a id="recruit_w"></a>

### `RECRUIT_W`

`constant` | [game/screens/realm/army.py:33](../../game/screens/realm/army.py#L33)

```python
RECRUIT_W = 104
```

---

<a id="disband_w"></a>

### `DISBAND_W`

`constant` | [game/screens/realm/army.py:34](../../game/screens/realm/army.py#L34)

```python
DISBAND_W = 124
```

---

<a id="button_gap"></a>

### `BUTTON_GAP`

`constant` | [game/screens/realm/army.py:35](../../game/screens/realm/army.py#L35)

```python
BUTTON_GAP = 8
```

---

<a id="button_right_pad"></a>

### `BUTTON_RIGHT_PAD`

`constant` | [game/screens/realm/army.py:36](../../game/screens/realm/army.py#L36)

```python
BUTTON_RIGHT_PAD = 12
```

---

<a id="buttons_reserved_w"></a>

### `BUTTONS_RESERVED_W`

`constant` | [game/screens/realm/army.py:37](../../game/screens/realm/army.py#L37)

```python
BUTTONS_RESERVED_W = RECRUIT_W + DISBAND_W + BUTTON_GAP + BUTTON_RIGHT_PAD + 8
```

---

<a id="quantity_bar_top"></a>

### `QUANTITY_BAR_TOP`

`constant` | [game/screens/realm/army.py:38](../../game/screens/realm/army.py#L38)

```python
QUANTITY_BAR_TOP = 44
```

---

<a id="quantity_bar_h"></a>

### `QUANTITY_BAR_H`

`constant` | [game/screens/realm/army.py:39](../../game/screens/realm/army.py#L39)

```python
QUANTITY_BAR_H = 38
```

---

<a id="quantity_label_w"></a>

### `QUANTITY_LABEL_W`

`constant` | [game/screens/realm/army.py:40](../../game/screens/realm/army.py#L40)

```python
QUANTITY_LABEL_W = 100
```

---

<a id="quantity_button_w"></a>

### `QUANTITY_BUTTON_W`

`constant` | [game/screens/realm/army.py:41](../../game/screens/realm/army.py#L41)

```python
QUANTITY_BUTTON_W = 52
```

---

<a id="quantity_button_h"></a>

### `QUANTITY_BUTTON_H`

`constant` | [game/screens/realm/army.py:42](../../game/screens/realm/army.py#L42)

```python
QUANTITY_BUTTON_H = 28
```

---

<a id="quantity_field_w"></a>

### `QUANTITY_FIELD_W`

`constant` | [game/screens/realm/army.py:43](../../game/screens/realm/army.py#L43)

```python
QUANTITY_FIELD_W = 56
```

---

<a id="quantity_gap"></a>

### `QUANTITY_GAP`

`constant` | [game/screens/realm/army.py:44](../../game/screens/realm/army.py#L44)

```python
QUANTITY_GAP = 6
```

---

<a id="rows_top"></a>

### `ROWS_TOP`

`constant` | [game/screens/realm/army.py:45](../../game/screens/realm/army.py#L45)

```python
ROWS_TOP = 90
```

---
