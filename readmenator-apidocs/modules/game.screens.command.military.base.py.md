# `game.screens.command.military.base`

> Source: [game/screens/command/military/base.py:1](../../game/screens/command/military/base.py#L1) | language `py` | coverage 100.0% | [API index](../index.md)

Экран Министерства обороны: конструктор подразделений и академии.

## Contents

- **Classes:** [`MilitaryScreenBase`](#militaryscreenbase)
- **Constants:** [`TAB_H`](#tab_h), [`TAB_GAP`](#tab_gap), [`BODY_TOP`](#body_top), [`SELECTOR_H`](#selector_h), [`SELECTOR_GAP`](#selector_gap), [`HINT_H`](#hint_h), [`COLUMN_TOP`](#column_top), [`LEFT_PANEL_W`](#left_panel_w), [`RIGHT_GAP`](#right_gap), [`DETAILS_H`](#details_h), [`ACTION_ROW_H`](#action_row_h), [`TYPE_BUTTON_H`](#type_button_h), [`TYPE_BUTTON_GAP`](#type_button_gap), [`ROW_H`](#row_h), [`ROW_GAP`](#row_gap), [`SECTION_H`](#section_h), [`BUTTON_H`](#button_h), [`DISBAND_W`](#disband_w), [`MOVE_W`](#move_w), [`TOGGLE_W`](#toggle_w), [`CREATE_W`](#create_w), [`ATTACK_W`](#attack_w), [`TARGET_W`](#target_w), [`ACADEMY_BUTTON_W`](#academy_button_w), [`ACADEMY_ROW_H`](#academy_row_h), [`ACADEMY_GAP`](#academy_gap), [`ASSIGN_W`](#assign_w), [`FORMATION_SELECT_W`](#formation_select_w), [`SCROLL_STEP`](#scroll_step), [`COMP_HEADER_Y`](#comp_header_y), [`COMP_SEX_Y`](#comp_sex_y), [`COMP_AGE_Y`](#comp_age_y), [`COMP_AGE_STEP`](#comp_age_step), [`COMP_ROW_H`](#comp_row_h), [`COMP_BUTTON_W`](#comp_button_w), [`COMP_BUTTON_GAP`](#comp_button_gap), [`COMP_GROUP_GAP`](#comp_group_gap), [`PRESET_SEX_W`](#preset_sex_w), [`PRESET_AGE_W`](#preset_age_w), [`PRESET_TITLE_W`](#preset_title_w), [`SHARE_FIELD_W`](#share_field_w), [`SHARE_FIELD_H`](#share_field_h)

## Call Graph

Solid arrows stay in this module, dashed arrows leave it.

```mermaid
flowchart LR
    n_game_screens_command_military_base_py__MilitaryScreenBase___init__(["MilitaryScreenBase.__init__"])
    n_game_screens_command_military_base_py__MilitaryScreenBase_adjust_share_by_step(["MilitaryScreenBase.adjust_share_by_step"])
    n_game_screens_command_military_base_py__MilitaryScreenBase_assign_rank(["MilitaryScreenBase.assign_rank"])
    n_game_screens_command_military_base_py__MilitaryScreenBase_open_academy(["MilitaryScreenBase.open_academy"])
    n_game_screens_command_military_base_py__MilitaryScreenBase_select_type(["MilitaryScreenBase.select_type"])
    n_game_screens_command_military_base_py__MilitaryScreenBase_shares_step(["MilitaryScreenBase.shares_step"])
    n_game_screens_command_military_base_py__MilitaryScreenBase___init__ --> n_game_screens_command_military_base_py__MilitaryScreenBase_adjust_share_by_step
    n_game_screens_command_military_base_py__MilitaryScreenBase___init__ --> n_game_screens_command_military_base_py__MilitaryScreenBase_assign_rank
    n_game_screens_command_military_base_py__MilitaryScreenBase___init__ --> n_game_screens_command_military_base_py__MilitaryScreenBase_open_academy
    n_game_screens_command_military_base_py__MilitaryScreenBase___init__ --> n_game_screens_command_military_base_py__MilitaryScreenBase_select_type
    n_game_screens_command_military_base_py__MilitaryScreenBase_adjust_share_by_step --> n_game_screens_command_military_base_py__MilitaryScreenBase_shares_step
```

## Classes

<a id="militaryscreenbase"></a>

### `MilitaryScreenBase`

`class` | [game/screens/command/military/base.py:59](../../game/screens/command/military/base.py#L59)

```python
class MilitaryScreenBase
```

Subclasses: [`MilitaryScreen`](game.screens.command.military.__init__.py.md#militaryscreen)

Базовая часть экрана обороны: состояние, выбор и пропорции.

**Attributes**

| Name | Type | Default | Description |
|---|---|---|---|
| [`cycle_sex_preset`](#militaryscreenbase-cycle_sex_preset) |  | `cycle_sex_shares` |  |
| [`cycle_age_preset`](#militaryscreenbase-cycle_age_preset) |  | `cycle_age_shares` |  |

**Members**

| Member | Kind | Summary |
|---|---|---|
| [`__init__`](#militaryscreenbase-__init__) | constructor | Создаёт экран, статические кнопки и области разметки. |
| [`shares_step`](#militaryscreenbase-shares_step) | method | Шаг изменения пропорций из поля ввода в пределах правил. |
| [`adjust_share_by_step`](#militaryscreenbase-adjust_share_by_step) | method | Меняет долю категории на введённый шаг в заданную сторону. |
| [`captures_text`](#militaryscreenbase-captures_text) | property | Перехватывает ли экран цифры для поля шага пропорций. |
| [`handle_escape`](#militaryscreenbase-handle_escape) | method | Снимает фокус с поля шага; иначе ESC открывает паузу. |
| [`set_composition`](#militaryscreenbase-set_composition) | method | Задаёт пропорции пола и возраста для создаваемых подразделений. |
| [`cycle_sex_shares`](#militaryscreenbase-cycle_sex_shares) | method | Переключает пресет пропорций мужчин и женщин. |
| [`cycle_age_shares`](#militaryscreenbase-cycle_age_shares) | method | Переключает пресет пропорций возрастных групп. |
| [`adjust_sex_share`](#militaryscreenbase-adjust_sex_share) | method | Меняет долю пола на указанный шаг. |
| [`adjust_age_share`](#militaryscreenbase-adjust_age_share) | method | Меняет долю возрастной группы на указанный шаг. |
| [`select_tab`](#militaryscreenbase-select_tab) | method | Переключает вкладку и сбрасывает прокрутку. |
| [`select_type`](#militaryscreenbase-select_type) | method | Выбирает тип подразделения в конструкторе. |
| [`cycle_district`](#militaryscreenbase-cycle_district) | method | Переключает выбранный военный округ по кругу. |
| [`cycle_target`](#militaryscreenbase-cycle_target) | method | Переключает соседний вражеский округ для наступления. |
| [`toggle_unit`](#militaryscreenbase-toggle_unit) | method | Добавляет или убирает бойца из выбранного состава. |
| [`toggle_child`](#militaryscreenbase-toggle_child) | method | Добавляет или убирает дочернее подразделение из состава. |
| [`create_selected_type`](#militaryscreenbase-create_selected_type) | method | Создаёт подразделение выбранного типа из отмеченных сил. |
| [`attack_selected`](#militaryscreenbase-attack_selected) | method | Начинает бой за выбранный соседний вражеский округ. |
| [`cycle_formation`](#militaryscreenbase-cycle_formation) | method | Переключает подразделение для назначения выпускника. |
| [`assign_rank`](#militaryscreenbase-assign_rank) | method | Назначает выпускника академии в выбранное подразделение. |
| [`open_academy`](#militaryscreenbase-open_academy) | method | Открывает выбранную офицерскую академию. |

<a id="militaryscreenbase-__init__"></a>

#### `MilitaryScreenBase.__init__`

`constructor` | [game/screens/command/military/base.py:62](../../game/screens/command/military/base.py#L62)

```python
def __init__(self, app) -> None
```

Создаёт экран, статические кнопки и области разметки.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `app` |  |  |  |

*Calls:* [`MilitaryScreenBase.adjust_share_by_step`](#militaryscreenbase-adjust_share_by_step), [`MilitaryScreenBase.assign_rank`](#militaryscreenbase-assign_rank), [`MilitaryScreenBase.open_academy`](#militaryscreenbase-open_academy), [`MilitaryScreenBase.select_type`](#militaryscreenbase-select_type)

<a id="militaryscreenbase-shares_step"></a>

#### `MilitaryScreenBase.shares_step`

`method` | [game/screens/command/military/base.py:611](../../game/screens/command/military/base.py#L611)

```python
def shares_step(self) -> int
```

Шаг изменения пропорций из поля ввода в пределах правил.

**Returns:** `int`

*Called by:* [`MilitaryScreenBase.adjust_share_by_step`](#militaryscreenbase-adjust_share_by_step)

<a id="militaryscreenbase-adjust_share_by_step"></a>

#### `MilitaryScreenBase.adjust_share_by_step`

`method` | [game/screens/command/military/base.py:626](../../game/screens/command/military/base.py#L626)

```python
def adjust_share_by_step(self, kind: str, category: str, direction: int) -> None
```

Меняет долю категории на введённый шаг в заданную сторону.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `kind` | `str` |  |  |
| `category` | `str` |  |  |
| `direction` | `int` |  |  |

*Calls:* [`MilitaryScreenBase.shares_step`](#militaryscreenbase-shares_step)

*Called by:* [`MilitaryScreenBase.__init__`](#militaryscreenbase-__init__)

<a id="militaryscreenbase-captures_text"></a>

#### `MilitaryScreenBase.captures_text`

`property` | [game/screens/command/military/base.py:635](../../game/screens/command/military/base.py#L635)

Decorators: `@property`

```python
def captures_text(self) -> bool
```

Перехватывает ли экран цифры для поля шага пропорций.

**Returns:** `bool`

<a id="militaryscreenbase-handle_escape"></a>

#### `MilitaryScreenBase.handle_escape`

`method` | [game/screens/command/military/base.py:640](../../game/screens/command/military/base.py#L640)

```python
def handle_escape(self) -> bool
```

Снимает фокус с поля шага; иначе ESC открывает паузу.

**Returns:** `bool`

<a id="militaryscreenbase-set_composition"></a>

#### `MilitaryScreenBase.set_composition`

`method` | [game/screens/command/military/base.py:648](../../game/screens/command/military/base.py#L648)

```python
def set_composition(self, sex_shares=None, age_shares=None) -> None
```

Задаёт пропорции пола и возраста для создаваемых подразделений.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `sex_shares` |  | `None` |  |
| `age_shares` |  | `None` |  |

<a id="militaryscreenbase-cycle_sex_shares"></a>

#### `MilitaryScreenBase.cycle_sex_shares`

`method` | [game/screens/command/military/base.py:663](../../game/screens/command/military/base.py#L663)

```python
def cycle_sex_shares(self) -> None
```

Переключает пресет пропорций мужчин и женщин.

<a id="militaryscreenbase-cycle_age_shares"></a>

#### `MilitaryScreenBase.cycle_age_shares`

`method` | [game/screens/command/military/base.py:671](../../game/screens/command/military/base.py#L671)

```python
def cycle_age_shares(self) -> None
```

Переключает пресет пропорций возрастных групп.

<a id="militaryscreenbase-adjust_sex_share"></a>

#### `MilitaryScreenBase.adjust_sex_share`

`method` | [game/screens/command/military/base.py:719](../../game/screens/command/military/base.py#L719)

```python
def adjust_sex_share(self, key: str, delta: int) -> None
```

Меняет долю пола на указанный шаг.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `key` | `str` |  |  |
| `delta` | `int` |  |  |

<a id="militaryscreenbase-adjust_age_share"></a>

#### `MilitaryScreenBase.adjust_age_share`

`method` | [game/screens/command/military/base.py:724](../../game/screens/command/military/base.py#L724)

```python
def adjust_age_share(self, key: str, delta: int) -> None
```

Меняет долю возрастной группы на указанный шаг.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `key` | `str` |  |  |
| `delta` | `int` |  |  |

<a id="militaryscreenbase-select_tab"></a>

#### `MilitaryScreenBase.select_tab`

`method` | [game/screens/command/military/base.py:729](../../game/screens/command/military/base.py#L729)

```python
def select_tab(self, key: str) -> None
```

Переключает вкладку и сбрасывает прокрутку.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `key` | `str` |  |  |

<a id="militaryscreenbase-select_type"></a>

#### `MilitaryScreenBase.select_type`

`method` | [game/screens/command/military/base.py:740](../../game/screens/command/military/base.py#L740)

```python
def select_type(self, key: str) -> None
```

Выбирает тип подразделения в конструкторе.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `key` | `str` |  |  |

*Called by:* [`MilitaryScreenBase.__init__`](#militaryscreenbase-__init__)

<a id="militaryscreenbase-cycle_district"></a>

#### `MilitaryScreenBase.cycle_district`

`method` | [game/screens/command/military/base.py:751](../../game/screens/command/military/base.py#L751)

```python
def cycle_district(self) -> None
```

Переключает выбранный военный округ по кругу.

<a id="militaryscreenbase-cycle_target"></a>

#### `MilitaryScreenBase.cycle_target`

`method` | [game/screens/command/military/base.py:768](../../game/screens/command/military/base.py#L768)

```python
def cycle_target(self) -> None
```

Переключает соседний вражеский округ для наступления.

<a id="militaryscreenbase-toggle_unit"></a>

#### `MilitaryScreenBase.toggle_unit`

`method` | [game/screens/command/military/base.py:782](../../game/screens/command/military/base.py#L782)

```python
def toggle_unit(self, instance_id: int) -> None
```

Добавляет или убирает бойца из выбранного состава.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `instance_id` | `int` |  |  |

<a id="militaryscreenbase-toggle_child"></a>

#### `MilitaryScreenBase.toggle_child`

`method` | [game/screens/command/military/base.py:790](../../game/screens/command/military/base.py#L790)

```python
def toggle_child(self, formation_id: str) -> None
```

Добавляет или убирает дочернее подразделение из состава.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `formation_id` | `str` |  |  |

<a id="militaryscreenbase-create_selected_type"></a>

#### `MilitaryScreenBase.create_selected_type`

`method` | [game/screens/command/military/base.py:801](../../game/screens/command/military/base.py#L801)

```python
def create_selected_type(self) -> None
```

Создаёт подразделение выбранного типа из отмеченных сил.

<a id="militaryscreenbase-attack_selected"></a>

#### `MilitaryScreenBase.attack_selected`

`method` | [game/screens/command/military/base.py:830](../../game/screens/command/military/base.py#L830)

```python
def attack_selected(self) -> None
```

Начинает бой за выбранный соседний вражеский округ.

<a id="militaryscreenbase-cycle_formation"></a>

#### `MilitaryScreenBase.cycle_formation`

`method` | [game/screens/command/military/base.py:851](../../game/screens/command/military/base.py#L851)

```python
def cycle_formation(self) -> None
```

Переключает подразделение для назначения выпускника.

<a id="militaryscreenbase-assign_rank"></a>

#### `MilitaryScreenBase.assign_rank`

`method` | [game/screens/command/military/base.py:865](../../game/screens/command/military/base.py#L865)

```python
def assign_rank(self, rank: str) -> None
```

Назначает выпускника академии в выбранное подразделение.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `rank` | `str` |  |  |

*Called by:* [`MilitaryScreenBase.__init__`](#militaryscreenbase-__init__)

<a id="militaryscreenbase-open_academy"></a>

#### `MilitaryScreenBase.open_academy`

`method` | [game/screens/command/military/base.py:877](../../game/screens/command/military/base.py#L877)

```python
def open_academy(self, key: str) -> None
```

Открывает выбранную офицерскую академию.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `key` | `str` |  |  |

*Called by:* [`MilitaryScreenBase.__init__`](#militaryscreenbase-__init__)

---

## Constants

<a id="tab_h"></a>

### `TAB_H`

`constant` | [game/screens/command/military/base.py:15](../../game/screens/command/military/base.py#L15)

```python
TAB_H = 40
```

---

<a id="tab_gap"></a>

### `TAB_GAP`

`constant` | [game/screens/command/military/base.py:16](../../game/screens/command/military/base.py#L16)

```python
TAB_GAP = 8
```

---

<a id="body_top"></a>

### `BODY_TOP`

`constant` | [game/screens/command/military/base.py:17](../../game/screens/command/military/base.py#L17)

```python
BODY_TOP = 110
```

---

<a id="selector_h"></a>

### `SELECTOR_H`

`constant` | [game/screens/command/military/base.py:18](../../game/screens/command/military/base.py#L18)

```python
SELECTOR_H = 34
```

---

<a id="selector_gap"></a>

### `SELECTOR_GAP`

`constant` | [game/screens/command/military/base.py:19](../../game/screens/command/military/base.py#L19)

```python
SELECTOR_GAP = 10
```

---

<a id="hint_h"></a>

### `HINT_H`

`constant` | [game/screens/command/military/base.py:20](../../game/screens/command/military/base.py#L20)

```python
HINT_H = 18
```

---

<a id="column_top"></a>

### `COLUMN_TOP`

`constant` | [game/screens/command/military/base.py:21](../../game/screens/command/military/base.py#L21)

```python
COLUMN_TOP = 68
```

---

<a id="left_panel_w"></a>

### `LEFT_PANEL_W`

`constant` | [game/screens/command/military/base.py:22](../../game/screens/command/military/base.py#L22)

```python
LEFT_PANEL_W = 300
```

---

<a id="right_gap"></a>

### `RIGHT_GAP`

`constant` | [game/screens/command/military/base.py:23](../../game/screens/command/military/base.py#L23)

```python
RIGHT_GAP = 12
```

---

<a id="details_h"></a>

### `DETAILS_H`

`constant` | [game/screens/command/military/base.py:24](../../game/screens/command/military/base.py#L24)

```python
DETAILS_H = 268
```

---

<a id="action_row_h"></a>

### `ACTION_ROW_H`

`constant` | [game/screens/command/military/base.py:25](../../game/screens/command/military/base.py#L25)

```python
ACTION_ROW_H = 44
```

---

<a id="type_button_h"></a>

### `TYPE_BUTTON_H`

`constant` | [game/screens/command/military/base.py:26](../../game/screens/command/military/base.py#L26)

```python
TYPE_BUTTON_H = 33
```

---

<a id="type_button_gap"></a>

### `TYPE_BUTTON_GAP`

`constant` | [game/screens/command/military/base.py:27](../../game/screens/command/military/base.py#L27)

```python
TYPE_BUTTON_GAP = 4
```

---

<a id="row_h"></a>

### `ROW_H`

`constant` | [game/screens/command/military/base.py:28](../../game/screens/command/military/base.py#L28)

```python
ROW_H = 34
```

---

<a id="row_gap"></a>

### `ROW_GAP`

`constant` | [game/screens/command/military/base.py:29](../../game/screens/command/military/base.py#L29)

```python
ROW_GAP = 4
```

---

<a id="section_h"></a>

### `SECTION_H`

`constant` | [game/screens/command/military/base.py:30](../../game/screens/command/military/base.py#L30)

```python
SECTION_H = 24
```

---

<a id="button_h"></a>

### `BUTTON_H`

`constant` | [game/screens/command/military/base.py:31](../../game/screens/command/military/base.py#L31)

```python
BUTTON_H = 26
```

---

<a id="disband_w"></a>

### `DISBAND_W`

`constant` | [game/screens/command/military/base.py:32](../../game/screens/command/military/base.py#L32)

```python
DISBAND_W = 150
```

---

<a id="move_w"></a>

### `MOVE_W`

`constant` | [game/screens/command/military/base.py:33](../../game/screens/command/military/base.py#L33)

```python
MOVE_W = 132
```

---

<a id="toggle_w"></a>

### `TOGGLE_W`

`constant` | [game/screens/command/military/base.py:34](../../game/screens/command/military/base.py#L34)

```python
TOGGLE_W = 104
```

---

<a id="create_w"></a>

### `CREATE_W`

`constant` | [game/screens/command/military/base.py:35](../../game/screens/command/military/base.py#L35)

```python
CREATE_W = 236
```

---

<a id="attack_w"></a>

### `ATTACK_W`

`constant` | [game/screens/command/military/base.py:36](../../game/screens/command/military/base.py#L36)

```python
ATTACK_W = 300
```

---

<a id="target_w"></a>

### `TARGET_W`

`constant` | [game/screens/command/military/base.py:37](../../game/screens/command/military/base.py#L37)

```python
TARGET_W = 300
```

---

<a id="academy_button_w"></a>

### `ACADEMY_BUTTON_W`

`constant` | [game/screens/command/military/base.py:38](../../game/screens/command/military/base.py#L38)

```python
ACADEMY_BUTTON_W = 180
```

---

<a id="academy_row_h"></a>

### `ACADEMY_ROW_H`

`constant` | [game/screens/command/military/base.py:39](../../game/screens/command/military/base.py#L39)

```python
ACADEMY_ROW_H = 154
```

---

<a id="academy_gap"></a>

### `ACADEMY_GAP`

`constant` | [game/screens/command/military/base.py:40](../../game/screens/command/military/base.py#L40)

```python
ACADEMY_GAP = 12
```

---

<a id="assign_w"></a>

### `ASSIGN_W`

`constant` | [game/screens/command/military/base.py:41](../../game/screens/command/military/base.py#L41)

```python
ASSIGN_W = 220
```

---

<a id="formation_select_w"></a>

### `FORMATION_SELECT_W`

`constant` | [game/screens/command/military/base.py:42](../../game/screens/command/military/base.py#L42)

```python
FORMATION_SELECT_W = 380
```

---

<a id="scroll_step"></a>

### `SCROLL_STEP`

`constant` | [game/screens/command/military/base.py:43](../../game/screens/command/military/base.py#L43)

```python
SCROLL_STEP = 56
```

---

<a id="comp_header_y"></a>

### `COMP_HEADER_Y`

`constant` | [game/screens/command/military/base.py:44](../../game/screens/command/military/base.py#L44)

```python
COMP_HEADER_Y = 76
```

---

<a id="comp_sex_y"></a>

### `COMP_SEX_Y`

`constant` | [game/screens/command/military/base.py:45](../../game/screens/command/military/base.py#L45)

```python
COMP_SEX_Y = 108
```

---

<a id="comp_age_y"></a>

### `COMP_AGE_Y`

`constant` | [game/screens/command/military/base.py:46](../../game/screens/command/military/base.py#L46)

```python
COMP_AGE_Y = 140
```

---

<a id="comp_age_step"></a>

### `COMP_AGE_STEP`

`constant` | [game/screens/command/military/base.py:47](../../game/screens/command/military/base.py#L47)

```python
COMP_AGE_STEP = 32
```

---

<a id="comp_row_h"></a>

### `COMP_ROW_H`

`constant` | [game/screens/command/military/base.py:48](../../game/screens/command/military/base.py#L48)

```python
COMP_ROW_H = 28
```

---

<a id="comp_button_w"></a>

### `COMP_BUTTON_W`

`constant` | [game/screens/command/military/base.py:49](../../game/screens/command/military/base.py#L49)

```python
COMP_BUTTON_W = 84
```

---

<a id="comp_button_gap"></a>

### `COMP_BUTTON_GAP`

`constant` | [game/screens/command/military/base.py:50](../../game/screens/command/military/base.py#L50)

```python
COMP_BUTTON_GAP = 4
```

---

<a id="comp_group_gap"></a>

### `COMP_GROUP_GAP`

`constant` | [game/screens/command/military/base.py:51](../../game/screens/command/military/base.py#L51)

```python
COMP_GROUP_GAP = 8
```

---

<a id="preset_sex_w"></a>

### `PRESET_SEX_W`

`constant` | [game/screens/command/military/base.py:52](../../game/screens/command/military/base.py#L52)

```python
PRESET_SEX_W = 160
```

---

<a id="preset_age_w"></a>

### `PRESET_AGE_W`

`constant` | [game/screens/command/military/base.py:53](../../game/screens/command/military/base.py#L53)

```python
PRESET_AGE_W = 190
```

---

<a id="preset_title_w"></a>

### `PRESET_TITLE_W`

`constant` | [game/screens/command/military/base.py:54](../../game/screens/command/military/base.py#L54)

```python
PRESET_TITLE_W = 180
```

---

<a id="share_field_w"></a>

### `SHARE_FIELD_W`

`constant` | [game/screens/command/military/base.py:55](../../game/screens/command/military/base.py#L55)

```python
SHARE_FIELD_W = 60
```

---

<a id="share_field_h"></a>

### `SHARE_FIELD_H`

`constant` | [game/screens/command/military/base.py:56](../../game/screens/command/military/base.py#L56)

```python
SHARE_FIELD_H = 26
```

---
