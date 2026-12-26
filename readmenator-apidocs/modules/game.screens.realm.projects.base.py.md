# `game.screens.realm.projects.base`

> Source: [game/screens/realm/projects/base.py:1](../../game/screens/realm/projects/base.py#L1) | language `py` | coverage 70.0% | [API index](../index.md)

Экран «Проекты»: стройки в провинциях и наём боевых единиц.

## Contents

- **Classes:** [`ProjectsScreenBase`](#projectsscreenbase)
- **Constants:** [`TAB_H`](#tab_h), [`TAB_GAP`](#tab_gap), [`BODY_TOP`](#body_top), [`SELECTOR_H`](#selector_h), [`SELECTOR_GAP`](#selector_gap), [`PROVINCE_SELECTOR_W`](#province_selector_w), [`TARGET_SELECTOR_W`](#target_selector_w), [`SUMMARY_TOP`](#summary_top), [`SUMMARY_H`](#summary_h), [`SUMMARY_NO_SELECTOR_TOP`](#summary_no_selector_top), [`VIEW_TOP`](#view_top), [`VIEW_NO_SELECTOR_TOP`](#view_no_selector_top), [`CARD_GAP`](#card_gap), [`BUILDING_CARD_H`](#building_card_h), [`UNIT_CARD_H`](#unit_card_h), [`GROUP_GAP`](#group_gap), [`ACTION_BUTTON_W`](#action_button_w), [`ACTION_BUTTON_H`](#action_button_h), [`ACTION_BOTTOM_PAD`](#action_bottom_pad), [`SCROLL_STEP`](#scroll_step), [`UNIT_COLUMNS`](#unit_columns), [`QUANTITY_BAR_H`](#quantity_bar_h), [`QUANTITY_BAR_GAP`](#quantity_bar_gap), [`QUANTITY_TOP_INSET`](#quantity_top_inset), [`QUANTITY_LABEL_W`](#quantity_label_w), [`QUANTITY_BUTTON_W`](#quantity_button_w), [`QUANTITY_BUTTON_H`](#quantity_button_h), [`QUANTITY_FIELD_W`](#quantity_field_w), [`QUANTITY_GAP`](#quantity_gap), [`QUANTITY_PAD`](#quantity_pad)

## Call Graph

Solid arrows stay in this module, dashed arrows leave it.

```mermaid
flowchart LR
    n_game_screens_realm_projects_base_py__ProjectsScreenBase_set_recruit_quantity(["ProjectsScreenBase.set_recruit_quantity"])
    n_game_presentation_ui_widgets_py__InputField_set_text["widgets.InputField.set_text"]
    n_game_screens_realm_projects_base_py__ProjectsScreenBase_set_recruit_quantity -.-> n_game_presentation_ui_widgets_py__InputField_set_text
```

## Classes

<a id="projectsscreenbase"></a>

### `ProjectsScreenBase`

`class` | [game/screens/realm/projects/base.py:48](../../game/screens/realm/projects/base.py#L48)

```python
class ProjectsScreenBase
```

Subclasses: [`ProjectsScreen`](game.screens.realm.projects.__init__.py.md#projectsscreen)

Базовая часть экрана проектов: вкладки, выбор и разметка.

**Members**

| Member | Kind | Summary |
|---|---|---|
| [`__init__`](#projectsscreenbase-__init__) | constructor |  |
| [`recruit_quantity`](#projectsscreenbase-recruit_quantity) | method | Текущее количество найма в пределах правил JSON. |
| [`set_recruit_quantity`](#projectsscreenbase-set_recruit_quantity) | method | Программно задаёт количество найма с ограничением диапазона. |
| [`captures_text`](#projectsscreenbase-captures_text) | property | Перехватывает ли экран цифровые клавиши для поля количества. |
| [`handle_escape`](#projectsscreenbase-handle_escape) | method | Снимает фокус с поля количества; иначе ESC открывает паузу. |
| [`select_tab`](#projectsscreenbase-select_tab) | method | Переключает вкладку, пересчитывает разметку и сбрасывает прокрутку. |
| [`on_enter`](#projectsscreenbase-on_enter) | method |  |
| [`on_new_game`](#projectsscreenbase-on_new_game) | method |  |

<a id="projectsscreenbase-__init__"></a>

#### `ProjectsScreenBase.__init__`

`constructor` | [game/screens/realm/projects/base.py:51](../../game/screens/realm/projects/base.py#L51)

```python
def __init__(self, app) -> None
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `app` |  |  |  |

<a id="projectsscreenbase-recruit_quantity"></a>

#### `ProjectsScreenBase.recruit_quantity`

`method` | [game/screens/realm/projects/base.py:172](../../game/screens/realm/projects/base.py#L172)

```python
def recruit_quantity(self) -> int
```

Текущее количество найма в пределах правил JSON.

**Returns:** `int`

<a id="projectsscreenbase-set_recruit_quantity"></a>

#### `ProjectsScreenBase.set_recruit_quantity`

`method` | [game/screens/realm/projects/base.py:184](../../game/screens/realm/projects/base.py#L184)

```python
def set_recruit_quantity(self, count: int) -> None
```

Программно задаёт количество найма с ограничением диапазона.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `count` | `int` |  |  |

*Calls:* [`InputField.set_text`](game.presentation.ui.widgets.py.md#inputfield-set_text)

<a id="projectsscreenbase-captures_text"></a>

#### `ProjectsScreenBase.captures_text`

`property` | [game/screens/realm/projects/base.py:241](../../game/screens/realm/projects/base.py#L241)

Decorators: `@property`

```python
def captures_text(self) -> bool
```

Перехватывает ли экран цифровые клавиши для поля количества.

**Returns:** `bool`

<a id="projectsscreenbase-handle_escape"></a>

#### `ProjectsScreenBase.handle_escape`

`method` | [game/screens/realm/projects/base.py:246](../../game/screens/realm/projects/base.py#L246)

```python
def handle_escape(self) -> bool
```

Снимает фокус с поля количества; иначе ESC открывает паузу.

**Returns:** `bool`

<a id="projectsscreenbase-select_tab"></a>

#### `ProjectsScreenBase.select_tab`

`method` | [game/screens/realm/projects/base.py:361](../../game/screens/realm/projects/base.py#L361)

```python
def select_tab(self, key: str) -> None
```

Переключает вкладку, пересчитывает разметку и сбрасывает прокрутку.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `key` | `str` |  |  |

<a id="projectsscreenbase-on_enter"></a>

#### `ProjectsScreenBase.on_enter`

`method` | [game/screens/realm/projects/base.py:428](../../game/screens/realm/projects/base.py#L428)

```python
def on_enter(self) -> None
```

<a id="projectsscreenbase-on_new_game"></a>

#### `ProjectsScreenBase.on_new_game`

`method` | [game/screens/realm/projects/base.py:438](../../game/screens/realm/projects/base.py#L438)

```python
def on_new_game(self) -> None
```

---

## Constants

<a id="tab_h"></a>

### `TAB_H`

`constant` | [game/screens/realm/projects/base.py:15](../../game/screens/realm/projects/base.py#L15)

```python
TAB_H = 40
```

---

<a id="tab_gap"></a>

### `TAB_GAP`

`constant` | [game/screens/realm/projects/base.py:16](../../game/screens/realm/projects/base.py#L16)

```python
TAB_GAP = 8
```

---

<a id="body_top"></a>

### `BODY_TOP`

`constant` | [game/screens/realm/projects/base.py:17](../../game/screens/realm/projects/base.py#L17)

```python
BODY_TOP = 110
```

---

<a id="selector_h"></a>

### `SELECTOR_H`

`constant` | [game/screens/realm/projects/base.py:18](../../game/screens/realm/projects/base.py#L18)

```python
SELECTOR_H = 34
```

---

<a id="selector_gap"></a>

### `SELECTOR_GAP`

`constant` | [game/screens/realm/projects/base.py:19](../../game/screens/realm/projects/base.py#L19)

```python
SELECTOR_GAP = 12
```

---

<a id="province_selector_w"></a>

### `PROVINCE_SELECTOR_W`

`constant` | [game/screens/realm/projects/base.py:20](../../game/screens/realm/projects/base.py#L20)

```python
PROVINCE_SELECTOR_W = 430
```

---

<a id="target_selector_w"></a>

### `TARGET_SELECTOR_W`

`constant` | [game/screens/realm/projects/base.py:21](../../game/screens/realm/projects/base.py#L21)

```python
TARGET_SELECTOR_W = 300
```

---

<a id="summary_top"></a>

### `SUMMARY_TOP`

`constant` | [game/screens/realm/projects/base.py:22](../../game/screens/realm/projects/base.py#L22)

```python
SUMMARY_TOP = 52
```

---

<a id="summary_h"></a>

### `SUMMARY_H`

`constant` | [game/screens/realm/projects/base.py:23](../../game/screens/realm/projects/base.py#L23)

```python
SUMMARY_H = 64
```

---

<a id="summary_no_selector_top"></a>

### `SUMMARY_NO_SELECTOR_TOP`

`constant` | [game/screens/realm/projects/base.py:24](../../game/screens/realm/projects/base.py#L24)

```python
SUMMARY_NO_SELECTOR_TOP = 10
```

---

<a id="view_top"></a>

### `VIEW_TOP`

`constant` | [game/screens/realm/projects/base.py:25](../../game/screens/realm/projects/base.py#L25)

```python
VIEW_TOP = 124
```

---

<a id="view_no_selector_top"></a>

### `VIEW_NO_SELECTOR_TOP`

`constant` | [game/screens/realm/projects/base.py:26](../../game/screens/realm/projects/base.py#L26)

```python
VIEW_NO_SELECTOR_TOP = 82
```

---

<a id="card_gap"></a>

### `CARD_GAP`

`constant` | [game/screens/realm/projects/base.py:27](../../game/screens/realm/projects/base.py#L27)

```python
CARD_GAP = 12
```

---

<a id="building_card_h"></a>

### `BUILDING_CARD_H`

`constant` | [game/screens/realm/projects/base.py:28](../../game/screens/realm/projects/base.py#L28)

```python
BUILDING_CARD_H = 286
```

---

<a id="unit_card_h"></a>

### `UNIT_CARD_H`

`constant` | [game/screens/realm/projects/base.py:29](../../game/screens/realm/projects/base.py#L29)

```python
UNIT_CARD_H = 262
```

---

<a id="group_gap"></a>

### `GROUP_GAP`

`constant` | [game/screens/realm/projects/base.py:30](../../game/screens/realm/projects/base.py#L30)

```python
GROUP_GAP = 22
```

---

<a id="action_button_w"></a>

### `ACTION_BUTTON_W`

`constant` | [game/screens/realm/projects/base.py:31](../../game/screens/realm/projects/base.py#L31)

```python
ACTION_BUTTON_W = 170
```

---

<a id="action_button_h"></a>

### `ACTION_BUTTON_H`

`constant` | [game/screens/realm/projects/base.py:32](../../game/screens/realm/projects/base.py#L32)

```python
ACTION_BUTTON_H = 34
```

---

<a id="action_bottom_pad"></a>

### `ACTION_BOTTOM_PAD`

`constant` | [game/screens/realm/projects/base.py:33](../../game/screens/realm/projects/base.py#L33)

```python
ACTION_BOTTOM_PAD = 12
```

---

<a id="scroll_step"></a>

### `SCROLL_STEP`

`constant` | [game/screens/realm/projects/base.py:34](../../game/screens/realm/projects/base.py#L34)

```python
SCROLL_STEP = 64
```

---

<a id="unit_columns"></a>

### `UNIT_COLUMNS`

`constant` | [game/screens/realm/projects/base.py:35](../../game/screens/realm/projects/base.py#L35)

```python
UNIT_COLUMNS = 2
```

---

<a id="quantity_bar_h"></a>

### `QUANTITY_BAR_H`

`constant` | [game/screens/realm/projects/base.py:36](../../game/screens/realm/projects/base.py#L36)

```python
QUANTITY_BAR_H = 40
```

---

<a id="quantity_bar_gap"></a>

### `QUANTITY_BAR_GAP`

`constant` | [game/screens/realm/projects/base.py:37](../../game/screens/realm/projects/base.py#L37)

```python
QUANTITY_BAR_GAP = 8
```

---

<a id="quantity_top_inset"></a>

### `QUANTITY_TOP_INSET`

`constant` | [game/screens/realm/projects/base.py:38](../../game/screens/realm/projects/base.py#L38)

```python
QUANTITY_TOP_INSET = QUANTITY_BAR_H + QUANTITY_BAR_GAP
```

---

<a id="quantity_label_w"></a>

### `QUANTITY_LABEL_W`

`constant` | [game/screens/realm/projects/base.py:39](../../game/screens/realm/projects/base.py#L39)

```python
QUANTITY_LABEL_W = 110
```

---

<a id="quantity_button_w"></a>

### `QUANTITY_BUTTON_W`

`constant` | [game/screens/realm/projects/base.py:40](../../game/screens/realm/projects/base.py#L40)

```python
QUANTITY_BUTTON_W = 56
```

---

<a id="quantity_button_h"></a>

### `QUANTITY_BUTTON_H`

`constant` | [game/screens/realm/projects/base.py:41](../../game/screens/realm/projects/base.py#L41)

```python
QUANTITY_BUTTON_H = 28
```

---

<a id="quantity_field_w"></a>

### `QUANTITY_FIELD_W`

`constant` | [game/screens/realm/projects/base.py:42](../../game/screens/realm/projects/base.py#L42)

```python
QUANTITY_FIELD_W = 64
```

---

<a id="quantity_gap"></a>

### `QUANTITY_GAP`

`constant` | [game/screens/realm/projects/base.py:43](../../game/screens/realm/projects/base.py#L43)

```python
QUANTITY_GAP = 6
```

---

<a id="quantity_pad"></a>

### `QUANTITY_PAD`

`constant` | [game/screens/realm/projects/base.py:44](../../game/screens/realm/projects/base.py#L44)

```python
QUANTITY_PAD = 12
```

---
