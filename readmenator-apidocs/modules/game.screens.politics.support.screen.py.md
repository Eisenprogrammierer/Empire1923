# `game.screens.politics.support.screen`

> Source: [game/screens/politics/support/screen.py:1](../../game/screens/politics/support/screen.py#L1) | language `py` | coverage 88.9% | [API index](../index.md)

Экран политики: шкалы поддержки, фракции, переворот и их данные из JSON.

Экран ничего не хранит про значения поддержки, недовольства и дебаффов:
подписи, иконки, порядок, форматы и диапазоны берутся из ``politics.json``,
а текущие значения читаются из состояния при каждой отрисовке. Поэтому
действия, судебные отмены, пересчёт поддержки и переворот сразу отражаются
на экране без скрытого состояния.

## Contents

- **Classes:** [`PoliticsScreen`](#politicsscreen)
- **Constants:** [`HEADER_H`](#header_h), [`PANEL_PAD`](#panel_pad), [`SUPPORT_HEADER_H`](#support_header_h), [`ROW_H`](#row_h), [`ROW_GAP`](#row_gap), [`COLUMN_GAP`](#column_gap), [`ICON_SIZE`](#icon_size), [`BAR_H`](#bar_h), [`TAB_KEYS`](#tab_keys), [`TAB_H`](#tab_h), [`TAB_GAP`](#tab_gap), [`TABS_TOP`](#tabs_top), [`TABS_AREA_H`](#tabs_area_h), [`SECTION_HEADER_H`](#section_header_h), [`FACTION_ROW_H`](#faction_row_h), [`FACTION_GAP`](#faction_gap), [`FACTION_ICON`](#faction_icon), [`COUP_RISK_H`](#coup_risk_h), [`COUP_LAST_H`](#coup_last_h), [`COUP_GAP`](#coup_gap)

## Type Diagram

```mermaid
classDiagram
    direction LR
    class PoliticsScreen
    PoliticsScreen : title
    PoliticsScreen : __init__()
    PoliticsScreen : select_tab()
    PoliticsScreen : on_enter()
    PoliticsScreen : on_new_game()
    PoliticsScreen : handle_event()
    PoliticsScreen : update()
    PoliticsScreen : draw()
    class Screen
    Screen <|-- PoliticsScreen
```

## Call Graph

Solid arrows stay in this module, dashed arrows leave it.

```mermaid
flowchart LR
    n_game_screens_politics_support_screen_py__PoliticsScreen_handle_event(["PoliticsScreen.handle_event"])
    n_game_screens_core_base_py__Screen_handle_buttons["base.Screen.handle_buttons"]
    n_game_screens_politics_support_screen_py__PoliticsScreen_handle_event -.-> n_game_screens_core_base_py__Screen_handle_buttons
```

## Classes

<a id="politicsscreen"></a>

### `PoliticsScreen`

`class` | [game/screens/politics/support/screen.py:80](../../game/screens/politics/support/screen.py#L80)

```python
class PoliticsScreen(Screen)
```

Bases: [`Screen`](game.screens.core.base.py.md#screen)

Экран политики: шкалы поддержки, фракции и переворот.

**Attributes**

| Name | Type | Default | Description |
|---|---|---|---|
| [`title`](#politicsscreen-title) |  | `_SCREEN['support_title']` |  |

**Members**

| Member | Kind | Summary |
|---|---|---|
| [`__init__`](#politicsscreen-__init__) | constructor |  |
| [`select_tab`](#politicsscreen-select_tab) | method | Переключает вкладку политики; без партии вкладки недоступны. |
| [`on_enter`](#politicsscreen-on_enter) | method | Вызывается при каждом переходе на экран. |
| [`on_new_game`](#politicsscreen-on_new_game) | method | Сбрасывает вкладку, уведомление и подписи при старте партии. |
| [`handle_event`](#politicsscreen-handle_event) | method | Обрабатывает ввод; переопределяется конкретным экраном. |
| [`update`](#politicsscreen-update) | method | Обновляет состояние экрана за ``dt`` секунд. |
| [`draw`](#politicsscreen-draw) | method | Рисует экран на общей поверхности приложения. |

<a id="politicsscreen-__init__"></a>

#### `PoliticsScreen.__init__`

`constructor` | [game/screens/politics/support/screen.py:85](../../game/screens/politics/support/screen.py#L85)

```python
def __init__(self, app) -> None
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `app` |  |  |  |

*Called by:* [`App.__init__`](game.presentation.app.py.md#app-__init__)

<a id="politicsscreen-select_tab"></a>

#### `PoliticsScreen.select_tab`

`method` | [game/screens/politics/support/screen.py:138](../../game/screens/politics/support/screen.py#L138)

```python
def select_tab(self, key: str) -> None
```

Переключает вкладку политики; без партии вкладки недоступны.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `key` | `str` |  |  |

<a id="politicsscreen-on_enter"></a>

#### `PoliticsScreen.on_enter`

`method` | [game/screens/politics/support/screen.py:394](../../game/screens/politics/support/screen.py#L394)

```python
def on_enter(self) -> None
```

Вызывается при каждом переходе на экран.

> **Inherited:** Documentation from [`Screen.on_enter`](game.screens.core.base.py.md#screen-on_enter) (game/screens/core/base.py:36).

<a id="politicsscreen-on_new_game"></a>

#### `PoliticsScreen.on_new_game`

`method` | [game/screens/politics/support/screen.py:398](../../game/screens/politics/support/screen.py#L398)

```python
def on_new_game(self) -> None
```

Сбрасывает вкладку, уведомление и подписи при старте партии.

<a id="politicsscreen-handle_event"></a>

#### `PoliticsScreen.handle_event`

`method` | [game/screens/politics/support/screen.py:440](../../game/screens/politics/support/screen.py#L440)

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

<a id="politicsscreen-update"></a>

#### `PoliticsScreen.update`

`method` | [game/screens/politics/support/screen.py:444](../../game/screens/politics/support/screen.py#L444)

```python
def update(self, dt: float) -> None
```

Обновляет состояние экрана за ``dt`` секунд.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `dt` | `float` |  |  |

> **Inherited:** Documentation from [`Screen.update`](game.screens.core.base.py.md#screen-update) (game/screens/core/base.py:45).

<a id="politicsscreen-draw"></a>

#### `PoliticsScreen.draw`

`method` | [game/screens/politics/support/screen.py:865](../../game/screens/politics/support/screen.py#L865)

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

<a id="header_h"></a>

### `HEADER_H`

`constant` | [game/screens/politics/support/screen.py:28](../../game/screens/politics/support/screen.py#L28)

```python
HEADER_H = 68
```

---

<a id="panel_pad"></a>

### `PANEL_PAD`

`constant` | [game/screens/politics/support/screen.py:29](../../game/screens/politics/support/screen.py#L29)

```python
PANEL_PAD = 16
```

---

<a id="support_header_h"></a>

### `SUPPORT_HEADER_H`

`constant` | [game/screens/politics/support/screen.py:30](../../game/screens/politics/support/screen.py#L30)

```python
SUPPORT_HEADER_H = 60
```

---

<a id="row_h"></a>

### `ROW_H`

`constant` | [game/screens/politics/support/screen.py:31](../../game/screens/politics/support/screen.py#L31)

```python
ROW_H = 72
```

---

<a id="row_gap"></a>

### `ROW_GAP`

`constant` | [game/screens/politics/support/screen.py:32](../../game/screens/politics/support/screen.py#L32)

```python
ROW_GAP = 9
```

---

<a id="column_gap"></a>

### `COLUMN_GAP`

`constant` | [game/screens/politics/support/screen.py:33](../../game/screens/politics/support/screen.py#L33)

```python
COLUMN_GAP = 14
```

---

<a id="icon_size"></a>

### `ICON_SIZE`

`constant` | [game/screens/politics/support/screen.py:34](../../game/screens/politics/support/screen.py#L34)

```python
ICON_SIZE = 36
```

---

<a id="bar_h"></a>

### `BAR_H`

`constant` | [game/screens/politics/support/screen.py:35](../../game/screens/politics/support/screen.py#L35)

```python
BAR_H = 10
```

---

<a id="tab_keys"></a>

### `TAB_KEYS`

`constant` | [game/screens/politics/support/screen.py:36](../../game/screens/politics/support/screen.py#L36)

```python
TAB_KEYS = ('support', 'factions', 'coup')
```

---

<a id="tab_h"></a>

### `TAB_H`

`constant` | [game/screens/politics/support/screen.py:37](../../game/screens/politics/support/screen.py#L37)

```python
TAB_H = 32
```

---

<a id="tab_gap"></a>

### `TAB_GAP`

`constant` | [game/screens/politics/support/screen.py:38](../../game/screens/politics/support/screen.py#L38)

```python
TAB_GAP = 8
```

---

<a id="tabs_top"></a>

### `TABS_TOP`

`constant` | [game/screens/politics/support/screen.py:39](../../game/screens/politics/support/screen.py#L39)

```python
TABS_TOP = 10
```

---

<a id="tabs_area_h"></a>

### `TABS_AREA_H`

`constant` | [game/screens/politics/support/screen.py:40](../../game/screens/politics/support/screen.py#L40)

```python
TABS_AREA_H = TABS_TOP + TAB_H + 8
```

---

<a id="section_header_h"></a>

### `SECTION_HEADER_H`

`constant` | [game/screens/politics/support/screen.py:41](../../game/screens/politics/support/screen.py#L41)

```python
SECTION_HEADER_H = 58
```

---

<a id="faction_row_h"></a>

### `FACTION_ROW_H`

`constant` | [game/screens/politics/support/screen.py:42](../../game/screens/politics/support/screen.py#L42)

```python
FACTION_ROW_H = 124
```

---

<a id="faction_gap"></a>

### `FACTION_GAP`

`constant` | [game/screens/politics/support/screen.py:43](../../game/screens/politics/support/screen.py#L43)

```python
FACTION_GAP = 10
```

---

<a id="faction_icon"></a>

### `FACTION_ICON`

`constant` | [game/screens/politics/support/screen.py:44](../../game/screens/politics/support/screen.py#L44)

```python
FACTION_ICON = 34
```

---

<a id="coup_risk_h"></a>

### `COUP_RISK_H`

`constant` | [game/screens/politics/support/screen.py:45](../../game/screens/politics/support/screen.py#L45)

```python
COUP_RISK_H = 142
```

---

<a id="coup_last_h"></a>

### `COUP_LAST_H`

`constant` | [game/screens/politics/support/screen.py:46](../../game/screens/politics/support/screen.py#L46)

```python
COUP_LAST_H = 160
```

---

<a id="coup_gap"></a>

### `COUP_GAP`

`constant` | [game/screens/politics/support/screen.py:47](../../game/screens/politics/support/screen.py#L47)

```python
COUP_GAP = 12
```

---
