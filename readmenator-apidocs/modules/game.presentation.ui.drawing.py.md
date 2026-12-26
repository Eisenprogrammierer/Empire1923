# `game.presentation.ui.drawing`

> Source: [game/presentation/ui/drawing.py:1](../../game/presentation/ui/drawing.py#L1) | language `py` | coverage 100.0% | [API index](../index.md)

Графические примитивы: шрифты, панели, штриховка и плейсхолдеры.

Выделено из `[`game.presentation.ui`](game.presentation.ui.__init__.py.md)`: базовые формы, шрифты с кириллицей и
плоские фоллбеки для отсутствующих ассетов.

## Contents

- **Classes:** [`Fonts`](#fonts)
- **Functions:** [`find_cyrillic_font`](#find_cyrillic_font), [`format_number`](#format_number), [`draw_panel`](#draw_panel), [`draw_hatch`](#draw_hatch), [`draw_placeholder`](#draw_placeholder), [`sprite_label`](#sprite_label), [`draw_gui_or_placeholder`](#draw_gui_or_placeholder), [`draw_tile_or_placeholder`](#draw_tile_or_placeholder), [`draw_scroll_or_placeholder`](#draw_scroll_or_placeholder), [`draw_icon_or_placeholder`](#draw_icon_or_placeholder), [`draw_bar`](#draw_bar)

## Call Graph

Solid arrows stay in this module, dashed arrows leave it.

```mermaid
flowchart LR
    n_game_presentation_ui_drawing_py__Fonts___init__(["Fonts.__init__"])
    n_game_presentation_ui_drawing_py__find_cyrillic_font(["find_cyrillic_font"])
    n_game_presentation_ui_drawing_py__draw_placeholder(["draw_placeholder"])
    n_game_presentation_ui_drawing_py__Fonts_get(["Fonts.get"])
    n_game_presentation_ui_drawing_py__draw_hatch(["draw_hatch"])
    n_game_presentation_ui_drawing_py__draw_panel(["draw_panel"])
    n_game_presentation_ui_drawing_py__draw_gui_or_placeholder(["draw_gui_or_placeholder"])
    n_game_presentation_ui_drawing_py__sprite_label(["sprite_label"])
    n_game_presentation_ui_drawing_py__draw_tile_or_placeholder(["draw_tile_or_placeholder"])
    n_game_presentation_ui_drawing_py__draw_scroll_or_placeholder(["draw_scroll_or_placeholder"])
    n_game_presentation_ui_drawing_py__draw_icon_or_placeholder(["draw_icon_or_placeholder"])
    n_game_presentation_assets_py__draw_grain["assets.draw_grain"]
    n_game_presentation_assets_py__draw_gui["assets.draw_gui"]
    n_game_presentation_assets_py__draw_tile["assets.draw_tile"]
    n_game_presentation_assets_py__draw_scroll["assets.draw_scroll"]
    n_game_presentation_assets_py__draw_icon["assets.draw_icon"]
    n_game_presentation_ui_drawing_py__Fonts___init__ --> n_game_presentation_ui_drawing_py__find_cyrillic_font
    n_game_presentation_ui_drawing_py__draw_placeholder --> n_game_presentation_ui_drawing_py__Fonts_get
    n_game_presentation_ui_drawing_py__draw_placeholder --> n_game_presentation_ui_drawing_py__draw_hatch
    n_game_presentation_ui_drawing_py__draw_placeholder --> n_game_presentation_ui_drawing_py__draw_panel
    n_game_presentation_ui_drawing_py__draw_gui_or_placeholder --> n_game_presentation_ui_drawing_py__draw_placeholder
    n_game_presentation_ui_drawing_py__draw_gui_or_placeholder --> n_game_presentation_ui_drawing_py__sprite_label
    n_game_presentation_ui_drawing_py__draw_tile_or_placeholder --> n_game_presentation_ui_drawing_py__draw_placeholder
    n_game_presentation_ui_drawing_py__draw_tile_or_placeholder --> n_game_presentation_ui_drawing_py__sprite_label
    n_game_presentation_ui_drawing_py__draw_scroll_or_placeholder --> n_game_presentation_ui_drawing_py__draw_placeholder
    n_game_presentation_ui_drawing_py__draw_scroll_or_placeholder --> n_game_presentation_ui_drawing_py__sprite_label
    n_game_presentation_ui_drawing_py__draw_icon_or_placeholder --> n_game_presentation_ui_drawing_py__draw_placeholder
    n_game_presentation_ui_drawing_py__draw_icon_or_placeholder --> n_game_presentation_ui_drawing_py__sprite_label
    n_game_presentation_ui_drawing_py__draw_panel -.-> n_game_presentation_assets_py__draw_grain
    n_game_presentation_ui_drawing_py__draw_gui_or_placeholder -.-> n_game_presentation_assets_py__draw_gui
    n_game_presentation_ui_drawing_py__draw_tile_or_placeholder -.-> n_game_presentation_assets_py__draw_tile
    n_game_presentation_ui_drawing_py__draw_scroll_or_placeholder -.-> n_game_presentation_assets_py__draw_scroll
    n_game_presentation_ui_drawing_py__draw_icon_or_placeholder -.-> n_game_presentation_assets_py__draw_icon
```

## Classes

<a id="fonts"></a>

### `Fonts`

`class` | [game/presentation/ui/drawing.py:28](../../game/presentation/ui/drawing.py#L28)

```python
class Fonts
```

Кэш шрифтов с кириллицей по размеру и начертанию.

**Members**

| Member | Kind | Summary |
|---|---|---|
| [`__init__`](#fonts-__init__) | constructor | Находит системный шрифт с кириллицей и готовит пустой кэш. |
| [`get`](#fonts-get) | method | Возвращает шрифт, создавая и кэшируя его при первом запросе. |

<a id="fonts-__init__"></a>

#### `Fonts.__init__`

`constructor` | [game/presentation/ui/drawing.py:31](../../game/presentation/ui/drawing.py#L31)

```python
def __init__(self) -> None
```

Находит системный шрифт с кириллицей и готовит пустой кэш.

*Calls:* [`find_cyrillic_font`](#find_cyrillic_font)

<a id="fonts-get"></a>

#### `Fonts.get`

`method` | [game/presentation/ui/drawing.py:37](../../game/presentation/ui/drawing.py#L37)

```python
def get(self, size: int, bold: bool = False) -> pygame.font.Font
```

Возвращает шрифт, создавая и кэшируя его при первом запросе.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `size` | `int` |  |  |
| `bold` | `bool` | `False` |  |

**Returns:** `pygame.font.Font`

*Called by:* [`draw_placeholder`](#draw_placeholder), [`fit_text_line`](game.presentation.ui.text.py.md#fit_text_line), [`fit_wrapped_text`](game.presentation.ui.text.py.md#fit_wrapped_text), [`Button.required_width`](game.presentation.ui.widgets.py.md#button-required_width), [`InputField.draw`](game.presentation.ui.widgets.py.md#inputfield-draw), [`SectionTitle.draw`](game.presentation.ui.widgets.py.md#sectiontitle-draw)

---

## Functions

<a id="find_cyrillic_font"></a>

### `find_cyrillic_font`

`function` | [game/presentation/ui/drawing.py:16](../../game/presentation/ui/drawing.py#L16)

```python
def find_cyrillic_font() -> str | None
```

Ищет системный шрифт с кириллицей; None → встроенный pygame.

**Returns:** `str | None`

*Called by:* [`Fonts.__init__`](#fonts-__init__)

---

<a id="format_number"></a>

### `format_number`

`function` | [game/presentation/ui/drawing.py:49](../../game/presentation/ui/drawing.py#L49)

```python
def format_number(value: float) -> str
```

900000 → «900 000», отрицательные значения сохраняют минус.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `value` | `float` |  |  |

**Returns:** `str`

---

<a id="draw_panel"></a>

### `draw_panel`

`function` | [game/presentation/ui/drawing.py:55](../../game/presentation/ui/drawing.py#L55)

```python
def draw_panel(surface: pygame.Surface, rect: pygame.Rect, fill: tuple[int, int, int] = C.PANEL, border: tuple[int, int, int] = C.BORDER, radius: int = C.RADIUS, width: int = 1) -> None
```

Рисует панель с заливкой, лёгкой текстурой дерева и рамкой.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `surface` | `pygame.Surface` |  |  |
| `rect` | `pygame.Rect` |  |  |
| `fill` | `tuple[int, int, int]` | `C.PANEL` |  |
| `border` | `tuple[int, int, int]` | `C.BORDER` |  |
| `radius` | `int` | `C.RADIUS` |  |
| `width` | `int` | `1` |  |

*Calls:* [`draw_grain`](game.presentation.assets.py.md#draw_grain)

*Called by:* [`draw_placeholder`](#draw_placeholder), [`Button.draw`](game.presentation.ui.widgets.py.md#button-draw), [`InputField.draw`](game.presentation.ui.widgets.py.md#inputfield-draw)

---

<a id="draw_hatch"></a>

### `draw_hatch`

`function` | [game/presentation/ui/drawing.py:72](../../game/presentation/ui/drawing.py#L72)

```python
def draw_hatch(surface: pygame.Surface, rect: pygame.Rect, color: tuple[int, int, int], step: int = 16) -> None
```

Диагональная штриховка для плоского фоллбека без ассетов.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `surface` | `pygame.Surface` |  |  |
| `rect` | `pygame.Rect` |  |  |
| `color` | `tuple[int, int, int]` |  |  |
| `step` | `int` | `16` |  |

*Called by:* [`draw_placeholder`](#draw_placeholder)

---

<a id="draw_placeholder"></a>

### `draw_placeholder`

`function` | [game/presentation/ui/drawing.py:89](../../game/presentation/ui/drawing.py#L89)

```python
def draw_placeholder(surface: pygame.Surface, fonts: Fonts, rect: pygame.Rect, label: str, color: tuple[int, int, int] = C.TEXT_DIM, font_size: int | None = None) -> None
```

Плоский фоллбек без ассета: штриховка + подпись по центру.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `surface` | `pygame.Surface` |  |  |
| `fonts` | `Fonts` |  |  |
| `rect` | `pygame.Rect` |  |  |
| `label` | `str` |  |  |
| `color` | `tuple[int, int, int]` | `C.TEXT_DIM` |  |
| `font_size` | `int \| None` | `None` |  |

*Calls:* [`Fonts.get`](#fonts-get), [`draw_hatch`](#draw_hatch), [`draw_panel`](#draw_panel)

*Called by:* [`draw_gui_or_placeholder`](#draw_gui_or_placeholder), [`draw_icon_or_placeholder`](#draw_icon_or_placeholder), [`draw_scroll_or_placeholder`](#draw_scroll_or_placeholder), [`draw_tile_or_placeholder`](#draw_tile_or_placeholder)

---

<a id="sprite_label"></a>

### `sprite_label`

`function` | [game/presentation/ui/drawing.py:114](../../game/presentation/ui/drawing.py#L114)

```python
def sprite_label(name: str) -> str
```

Короткая подпись для плейсхолдера отсутствующего ассета.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `name` | `str` |  |  |

**Returns:** `str`

*Called by:* [`draw_gui_or_placeholder`](#draw_gui_or_placeholder), [`draw_icon_or_placeholder`](#draw_icon_or_placeholder), [`draw_scroll_or_placeholder`](#draw_scroll_or_placeholder), [`draw_tile_or_placeholder`](#draw_tile_or_placeholder)

---

<a id="draw_gui_or_placeholder"></a>

### `draw_gui_or_placeholder`

`function` | [game/presentation/ui/drawing.py:120](../../game/presentation/ui/drawing.py#L120)

```python
def draw_gui_or_placeholder(surface: pygame.Surface, fonts: Fonts, name: str, rect: pygame.Rect | tuple[int, int, int, int], *, label: str | None = None, color: tuple[int, int, int] = C.TEXT_DIM, font_size: int | None = None) -> pygame.Rect | None
```

Рисует спрайт интерфейса, а при его отсутствии — плейсхолдер.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `surface` | `pygame.Surface` |  |  |
| `fonts` | `Fonts` |  |  |
| `name` | `str` |  |  |
| `rect` | `pygame.Rect \| tuple[int, int, int, int]` |  |  |
| `label` | `str \| None` | `None` |  |
| `color` | `tuple[int, int, int]` | `C.TEXT_DIM` |  |
| `font_size` | `int \| None` | `None` |  |

**Returns:** `pygame.Rect | None`

*Calls:* [`draw_gui`](game.presentation.assets.py.md#draw_gui), [`draw_placeholder`](#draw_placeholder), [`sprite_label`](#sprite_label)

---

<a id="draw_tile_or_placeholder"></a>

### `draw_tile_or_placeholder`

`function` | [game/presentation/ui/drawing.py:147](../../game/presentation/ui/drawing.py#L147)

```python
def draw_tile_or_placeholder(surface: pygame.Surface, fonts: Fonts, name: str, rect: pygame.Rect | tuple[int, int, int, int], *, label: str | None = None, color: tuple[int, int, int] = C.TEXT_DIM, font_size: int | None = None) -> pygame.Rect | None
```

Рисует спрайт рельефа, а при его отсутствии — плейсхолдер.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `surface` | `pygame.Surface` |  |  |
| `fonts` | `Fonts` |  |  |
| `name` | `str` |  |  |
| `rect` | `pygame.Rect \| tuple[int, int, int, int]` |  |  |
| `label` | `str \| None` | `None` |  |
| `color` | `tuple[int, int, int]` | `C.TEXT_DIM` |  |
| `font_size` | `int \| None` | `None` |  |

**Returns:** `pygame.Rect | None`

*Calls:* [`draw_tile`](game.presentation.assets.py.md#draw_tile), [`draw_placeholder`](#draw_placeholder), [`sprite_label`](#sprite_label)

---

<a id="draw_scroll_or_placeholder"></a>

### `draw_scroll_or_placeholder`

`function` | [game/presentation/ui/drawing.py:174](../../game/presentation/ui/drawing.py#L174)

```python
def draw_scroll_or_placeholder(surface: pygame.Surface, fonts: Fonts, name: str, rect: pygame.Rect | tuple[int, int, int, int], *, label: str | None = None, color: tuple[int, int, int] = C.TEXT_DIM, font_size: int | None = None, anchor: str = 'center') -> pygame.Rect | None
```

Рисует свиток/карту/письмо, а при отсутствии файла — плейсхолдер.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `surface` | `pygame.Surface` |  |  |
| `fonts` | `Fonts` |  |  |
| `name` | `str` |  |  |
| `rect` | `pygame.Rect \| tuple[int, int, int, int]` |  |  |
| `label` | `str \| None` | `None` |  |
| `color` | `tuple[int, int, int]` | `C.TEXT_DIM` |  |
| `font_size` | `int \| None` | `None` |  |
| `anchor` | `str` | `'center'` |  |

**Returns:** `pygame.Rect | None`

*Calls:* [`draw_scroll`](game.presentation.assets.py.md#draw_scroll), [`draw_placeholder`](#draw_placeholder), [`sprite_label`](#sprite_label)

---

<a id="draw_icon_or_placeholder"></a>

### `draw_icon_or_placeholder`

`function` | [game/presentation/ui/drawing.py:202](../../game/presentation/ui/drawing.py#L202)

```python
def draw_icon_or_placeholder(surface: pygame.Surface, fonts: Fonts, name: str, rect: pygame.Rect | tuple[int, int, int, int], *, label: str | None = None, color: tuple[int, int, int] = C.TEXT_DIM, icon_color: tuple[int, int, int] | None = None, font_size: int | None = None, anchor: str = 'center') -> pygame.Rect | None
```

Рисует новый значок, а при его отсутствии — плоский плейсхолдер.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `surface` | `pygame.Surface` |  |  |
| `fonts` | `Fonts` |  |  |
| `name` | `str` |  |  |
| `rect` | `pygame.Rect \| tuple[int, int, int, int]` |  |  |
| `label` | `str \| None` | `None` |  |
| `color` | `tuple[int, int, int]` | `C.TEXT_DIM` |  |
| `icon_color` | `tuple[int, int, int] \| None` | `None` |  |
| `font_size` | `int \| None` | `None` |  |
| `anchor` | `str` | `'center'` |  |

**Returns:** `pygame.Rect | None`

*Calls:* [`draw_icon`](game.presentation.assets.py.md#draw_icon), [`draw_placeholder`](#draw_placeholder), [`sprite_label`](#sprite_label)

---

<a id="draw_bar"></a>

### `draw_bar`

`function` | [game/presentation/ui/drawing.py:238](../../game/presentation/ui/drawing.py#L238)

```python
def draw_bar(surface: pygame.Surface, rect: pygame.Rect, ratio: float, fill_color: tuple[int, int, int], background: tuple[int, int, int] = (18, 21, 28)) -> None
```

Рисует горизонтальный индикатор с долей ``0..1``.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `surface` | `pygame.Surface` |  |  |
| `rect` | `pygame.Rect` |  |  |
| `ratio` | `float` |  |  |
| `fill_color` | `tuple[int, int, int]` |  |  |
| `background` | `tuple[int, int, int]` | `(18, 21, 28)` |  |

---
