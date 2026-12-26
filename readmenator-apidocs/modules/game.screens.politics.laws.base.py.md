# `game.screens.politics.laws.base`

> Source: [game/screens/politics/laws/base.py:1](../../game/screens/politics/laws/base.py#L1) | language `py` | coverage 80.0% | [API index](../index.md)

База экрана законов: разметка, данные карточек, вкладки и кнопки.

Экран не хранит копий текстов и эффектов: подписи, цены, риски, сроки,
значки и сообщения читаются из каталога `[`game.politics.laws`](game.politics.laws.__init__.py.md)`, а текущее
состояние — из ``GameState.active_laws`` и ``GameState.law_bills``.

## Contents

- **Classes:** [`LawsScreenBase`](#lawsscreenbase)
- **Constants:** [`HEADER_H`](#header_h), [`BODY_PAD`](#body_pad), [`HINT_TOP`](#hint_top), [`TAB_TOP`](#tab_top), [`TAB_H`](#tab_h), [`TAB_GAP`](#tab_gap), [`MODE_TOP`](#mode_top), [`MODE_H`](#mode_h), [`MODE_GAP`](#mode_gap), [`LIST_HINT_TOP`](#list_hint_top), [`LIST_HINT_H`](#list_hint_h), [`VIEW_TOP`](#view_top), [`CARD_H`](#card_h), [`CARD_GAP`](#card_gap), [`CARD_PAD`](#card_pad), [`ACTION_H`](#action_h), [`ACTION_BOTTOM_PAD`](#action_bottom_pad), [`SCROLL_STEP`](#scroll_step), [`MODE_BILLS`](#mode_bills), [`MODE_ACTIVE`](#mode_active), [`MODES`](#modes)

## Classes

<a id="lawsscreenbase"></a>

### `LawsScreenBase`

`class` | [game/screens/politics/laws/base.py:59](../../game/screens/politics/laws/base.py#L59)

```python
class LawsScreenBase
```

Subclasses: [`LawsScreen`](game.screens.politics.laws.__init__.py.md#lawsscreen)

Базовая часть экрана законов: разметка, вкладки и карточки.

**Members**

| Member | Kind | Summary |
|---|---|---|
| [`__init__`](#lawsscreenbase-__init__) | constructor |  |
| [`select_section`](#lawsscreenbase-select_section) | method | Переключает раздел законов и сбрасывает прокрутку. |
| [`select_mode`](#lawsscreenbase-select_mode) | method | Переключает список законопроектов и действующих законов. |

<a id="lawsscreenbase-__init__"></a>

#### `LawsScreenBase.__init__`

`constructor` | [game/screens/politics/laws/base.py:62](../../game/screens/politics/laws/base.py#L62)

```python
def __init__(self, app) -> None
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `app` |  |  |  |

<a id="lawsscreenbase-select_section"></a>

#### `LawsScreenBase.select_section`

`method` | [game/screens/politics/laws/base.py:216](../../game/screens/politics/laws/base.py#L216)

```python
def select_section(self, key: str) -> None
```

Переключает раздел законов и сбрасывает прокрутку.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `key` | `str` |  |  |

<a id="lawsscreenbase-select_mode"></a>

#### `LawsScreenBase.select_mode`

`method` | [game/screens/politics/laws/base.py:227](../../game/screens/politics/laws/base.py#L227)

```python
def select_mode(self, mode: str) -> None
```

Переключает список законопроектов и действующих законов.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `mode` | `str` |  |  |

---

## Constants

<a id="header_h"></a>

### `HEADER_H`

`constant` | [game/screens/politics/laws/base.py:20](../../game/screens/politics/laws/base.py#L20)

```python
HEADER_H = 68
```

---

<a id="body_pad"></a>

### `BODY_PAD`

`constant` | [game/screens/politics/laws/base.py:21](../../game/screens/politics/laws/base.py#L21)

```python
BODY_PAD = 16
```

---

<a id="hint_top"></a>

### `HINT_TOP`

`constant` | [game/screens/politics/laws/base.py:22](../../game/screens/politics/laws/base.py#L22)

```python
HINT_TOP = 8
```

---

<a id="tab_top"></a>

### `TAB_TOP`

`constant` | [game/screens/politics/laws/base.py:23](../../game/screens/politics/laws/base.py#L23)

```python
TAB_TOP = 28
```

---

<a id="tab_h"></a>

### `TAB_H`

`constant` | [game/screens/politics/laws/base.py:24](../../game/screens/politics/laws/base.py#L24)

```python
TAB_H = 32
```

---

<a id="tab_gap"></a>

### `TAB_GAP`

`constant` | [game/screens/politics/laws/base.py:25](../../game/screens/politics/laws/base.py#L25)

```python
TAB_GAP = 8
```

---

<a id="mode_top"></a>

### `MODE_TOP`

`constant` | [game/screens/politics/laws/base.py:26](../../game/screens/politics/laws/base.py#L26)

```python
MODE_TOP = TAB_TOP + TAB_H + 8
```

---

<a id="mode_h"></a>

### `MODE_H`

`constant` | [game/screens/politics/laws/base.py:27](../../game/screens/politics/laws/base.py#L27)

```python
MODE_H = 30
```

---

<a id="mode_gap"></a>

### `MODE_GAP`

`constant` | [game/screens/politics/laws/base.py:28](../../game/screens/politics/laws/base.py#L28)

```python
MODE_GAP = 8
```

---

<a id="list_hint_top"></a>

### `LIST_HINT_TOP`

`constant` | [game/screens/politics/laws/base.py:29](../../game/screens/politics/laws/base.py#L29)

```python
LIST_HINT_TOP = MODE_TOP + MODE_H + 8
```

---

<a id="list_hint_h"></a>

### `LIST_HINT_H`

`constant` | [game/screens/politics/laws/base.py:30](../../game/screens/politics/laws/base.py#L30)

```python
LIST_HINT_H = 18
```

---

<a id="view_top"></a>

### `VIEW_TOP`

`constant` | [game/screens/politics/laws/base.py:31](../../game/screens/politics/laws/base.py#L31)

```python
VIEW_TOP = LIST_HINT_TOP + LIST_HINT_H + 8
```

---

<a id="card_h"></a>

### `CARD_H`

`constant` | [game/screens/politics/laws/base.py:32](../../game/screens/politics/laws/base.py#L32)

```python
CARD_H = 176
```

---

<a id="card_gap"></a>

### `CARD_GAP`

`constant` | [game/screens/politics/laws/base.py:33](../../game/screens/politics/laws/base.py#L33)

```python
CARD_GAP = 12
```

---

<a id="card_pad"></a>

### `CARD_PAD`

`constant` | [game/screens/politics/laws/base.py:34](../../game/screens/politics/laws/base.py#L34)

```python
CARD_PAD = 14
```

---

<a id="action_h"></a>

### `ACTION_H`

`constant` | [game/screens/politics/laws/base.py:35](../../game/screens/politics/laws/base.py#L35)

```python
ACTION_H = 32
```

---

<a id="action_bottom_pad"></a>

### `ACTION_BOTTOM_PAD`

`constant` | [game/screens/politics/laws/base.py:36](../../game/screens/politics/laws/base.py#L36)

```python
ACTION_BOTTOM_PAD = 12
```

---

<a id="scroll_step"></a>

### `SCROLL_STEP`

`constant` | [game/screens/politics/laws/base.py:37](../../game/screens/politics/laws/base.py#L37)

```python
SCROLL_STEP = 64
```

---

<a id="mode_bills"></a>

### `MODE_BILLS`

`constant` | [game/screens/politics/laws/base.py:39](../../game/screens/politics/laws/base.py#L39)

```python
MODE_BILLS = 'bills'
```

---

<a id="mode_active"></a>

### `MODE_ACTIVE`

`constant` | [game/screens/politics/laws/base.py:40](../../game/screens/politics/laws/base.py#L40)

```python
MODE_ACTIVE = 'active'
```

---

<a id="modes"></a>

### `MODES`

`constant` | [game/screens/politics/laws/base.py:41](../../game/screens/politics/laws/base.py#L41)

```python
MODES = (MODE_BILLS, MODE_ACTIVE)
```

---
