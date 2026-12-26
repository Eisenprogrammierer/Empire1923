# `game.presentation.ui.text`

> Source: [game/presentation/ui/text.py:1](../../game/presentation/ui/text.py#L1) | language `py` | coverage 93.8% | [API index](../index.md)

Текстовые примитивы: перенос, обрезка, подбор кегля и отрисовка строк.

Выделено из `[`game.presentation.ui`](game.presentation.ui.__init__.py.md)` в отдельный модуль без зависимости от
ассетов: экраны и кнопки используют адаптивный текст и точное вписывание.

## Contents

- **Classes:** [`FittedText`](#fittedtext)
- **Functions:** [`draw_text`](#draw_text), [`ellipsize`](#ellipsize), [`wrap_text`](#wrap_text), [`fit_wrapped_text`](#fit_wrapped_text), [`draw_fitted_text`](#draw_fitted_text), [`fit_text_line`](#fit_text_line), [`draw_wrapped`](#draw_wrapped)

## Call Graph

Solid arrows stay in this module, dashed arrows leave it.

```mermaid
flowchart LR
    n_game_presentation_ui_text_py__fit_wrapped_text(["fit_wrapped_text"])
    n_game_presentation_ui_text_py__FittedText___init__(["FittedText.__init__"])
    n_game_presentation_ui_text_py__ellipsize(["ellipsize"])
    n_game_presentation_ui_text_py__wrap_text(["wrap_text"])
    n_game_presentation_ui_text_py__draw_fitted_text(["draw_fitted_text"])
    n_game_presentation_ui_text_py__fit_text_line(["fit_text_line"])
    n_game_presentation_ui_text_py__draw_wrapped(["draw_wrapped"])
    n_game_presentation_ui_drawing_py__Fonts_get["drawing.Fonts.get"]
    n_game_presentation_ui_text_py__fit_wrapped_text --> n_game_presentation_ui_text_py__FittedText___init__
    n_game_presentation_ui_text_py__fit_wrapped_text --> n_game_presentation_ui_text_py__ellipsize
    n_game_presentation_ui_text_py__fit_wrapped_text --> n_game_presentation_ui_text_py__wrap_text
    n_game_presentation_ui_text_py__draw_fitted_text --> n_game_presentation_ui_text_py__fit_wrapped_text
    n_game_presentation_ui_text_py__fit_text_line --> n_game_presentation_ui_text_py__ellipsize
    n_game_presentation_ui_text_py__draw_wrapped --> n_game_presentation_ui_text_py__wrap_text
    n_game_presentation_ui_text_py__fit_wrapped_text -.-> n_game_presentation_ui_drawing_py__Fonts_get
    n_game_presentation_ui_text_py__fit_text_line -.-> n_game_presentation_ui_drawing_py__Fonts_get
```

## Classes

<a id="fittedtext"></a>

### `FittedText`

`class` | [game/presentation/ui/text.py:79](../../game/presentation/ui/text.py#L79)

```python
class FittedText
```

Текст, подобранный под прямоугольник: шрифт, строки и межстрочный шаг.

**Members**

| Member | Kind | Summary |
|---|---|---|
| [`__init__`](#fittedtext-__init__) | constructor |  |
| [`line_height`](#fittedtext-line_height) | property | Высота строки вместе с межстрочным интервалом. |
| [`width`](#fittedtext-width) | property | Ширина самой длинной строки. |
| [`height`](#fittedtext-height) | property | Полная высота блока текста. |
| [`is_truncated`](#fittedtext-is_truncated) | property | Пришлось ли обрезать последнюю строку многоточием. |
| [`text`](#fittedtext-text) | property | Собранный обратно текст с переносами строк. |
| [`draw`](#fittedtext-draw) | method | Рисует блок в левом верхнем углу ``rect`` и возвращает его границы. |

<a id="fittedtext-__init__"></a>

#### `FittedText.__init__`

`constructor` | [game/presentation/ui/text.py:82](../../game/presentation/ui/text.py#L82)

```python
def __init__(self, font: pygame.font.Font, font_size: int, lines: list[str] | tuple[str, ...], line_gap: int) -> None
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `font` | `pygame.font.Font` |  |  |
| `font_size` | `int` |  |  |
| `lines` | `list[str] \| tuple[str, ...]` |  |  |
| `line_gap` | `int` |  |  |

*Called by:* [`fit_wrapped_text`](#fit_wrapped_text)

<a id="fittedtext-line_height"></a>

#### `FittedText.line_height`

`property` | [game/presentation/ui/text.py:95](../../game/presentation/ui/text.py#L95)

Decorators: `@property`

```python
def line_height(self) -> int
```

Высота строки вместе с межстрочным интервалом.

**Returns:** `int`

<a id="fittedtext-width"></a>

#### `FittedText.width`

`property` | [game/presentation/ui/text.py:101](../../game/presentation/ui/text.py#L101)

Decorators: `@property`

```python
def width(self) -> int
```

Ширина самой длинной строки.

**Returns:** `int`

<a id="fittedtext-height"></a>

#### `FittedText.height`

`property` | [game/presentation/ui/text.py:107](../../game/presentation/ui/text.py#L107)

Decorators: `@property`

```python
def height(self) -> int
```

Полная высота блока текста.

**Returns:** `int`

<a id="fittedtext-is_truncated"></a>

#### `FittedText.is_truncated`

`property` | [game/presentation/ui/text.py:113](../../game/presentation/ui/text.py#L113)

Decorators: `@property`

```python
def is_truncated(self) -> bool
```

Пришлось ли обрезать последнюю строку многоточием.

**Returns:** `bool`

<a id="fittedtext-text"></a>

#### `FittedText.text`

`property` | [game/presentation/ui/text.py:119](../../game/presentation/ui/text.py#L119)

Decorators: `@property`

```python
def text(self) -> str
```

Собранный обратно текст с переносами строк.

**Returns:** `str`

<a id="fittedtext-draw"></a>

#### `FittedText.draw`

`method` | [game/presentation/ui/text.py:124](../../game/presentation/ui/text.py#L124)

```python
def draw(self, surface: pygame.Surface, color: tuple[int, int, int], rect: pygame.Rect) -> pygame.Rect
```

Рисует блок в левом верхнем углу ``rect`` и возвращает его границы.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `surface` | `pygame.Surface` |  |  |
| `color` | `tuple[int, int, int]` |  |  |
| `rect` | `pygame.Rect` |  |  |

**Returns:** `pygame.Rect`

---

## Functions

<a id="draw_text"></a>

### `draw_text`

`function` | [game/presentation/ui/text.py:17](../../game/presentation/ui/text.py#L17)

```python
def draw_text(surface: pygame.Surface, text: str, font: pygame.font.Font, color: tuple[int, int, int], pos: tuple[int, int], anchor: str = 'topleft') -> pygame.Rect
```

Рисует текст с выравниванием и возвращает его прямоугольник.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `surface` | `pygame.Surface` |  |  |
| `text` | `str` |  |  |
| `font` | `pygame.font.Font` |  |  |
| `color` | `tuple[int, int, int]` |  |  |
| `pos` | `tuple[int, int]` |  |  |
| `anchor` | `str` | `'topleft'` |  |

**Returns:** `pygame.Rect`

*Called by:* [`InputField.draw`](game.presentation.ui.widgets.py.md#inputfield-draw)

---

<a id="ellipsize"></a>

### `ellipsize`

`function` | [game/presentation/ui/text.py:33](../../game/presentation/ui/text.py#L33)

```python
def ellipsize(text: str, font: pygame.font.Font, max_width: int) -> str
```

Обрезает текст многоточием до ширины ``max_width``.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `text` | `str` |  |  |
| `font` | `pygame.font.Font` |  |  |
| `max_width` | `int` |  |  |

**Returns:** `str`

*Called by:* [`fit_text_line`](#fit_text_line), [`fit_wrapped_text`](#fit_wrapped_text)

---

<a id="wrap_text"></a>

### `wrap_text`

`function` | [game/presentation/ui/text.py:45](../../game/presentation/ui/text.py#L45)

```python
def wrap_text(text: str, font: pygame.font.Font, max_width: int) -> list[str]
```

Переносит текст по словам с учётом явных переводов строк.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `text` | `str` |  |  |
| `font` | `pygame.font.Font` |  |  |
| `max_width` | `int` |  |  |

**Returns:** `list[str]`

*Called by:* [`draw_wrapped`](#draw_wrapped), [`fit_wrapped_text`](#fit_wrapped_text)

---

<a id="fit_wrapped_text"></a>

### `fit_wrapped_text`

`function` | [game/presentation/ui/text.py:144](../../game/presentation/ui/text.py#L144)

```python
def fit_wrapped_text(text: str, fonts: Fonts, max_width: int, max_height: int, *, preferred_size: int = 12, min_size: int = 8, bold: bool = False, line_gap: int = 2) -> FittedText
```

Подбирает размер шрифта и переносит текст, чтобы он целиком влез.

Сначала пробует ``preferred_size``, затем уменьшает кегль до ``min_size``.
Если даже минимальный кегль не помещается по высоте, оставляет максимум
поместившихся строк и аккуратно обрезает последнюю многоточием.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `text` | `str` |  |  |
| `fonts` | `Fonts` |  |  |
| `max_width` | `int` |  |  |
| `max_height` | `int` |  |  |
| `preferred_size` | `int` | `12` |  |
| `min_size` | `int` | `8` |  |
| `bold` | `bool` | `False` |  |
| `line_gap` | `int` | `2` |  |

**Returns:** `FittedText`

*Calls:* [`Fonts.get`](game.presentation.ui.drawing.py.md#fonts-get), [`FittedText.__init__`](#fittedtext-__init__), [`ellipsize`](#ellipsize), [`wrap_text`](#wrap_text)

*Called by:* [`draw_fitted_text`](#draw_fitted_text)

---

<a id="draw_fitted_text"></a>

### `draw_fitted_text`

`function` | [game/presentation/ui/text.py:185](../../game/presentation/ui/text.py#L185)

```python
def draw_fitted_text(surface: pygame.Surface, text: str, fonts: Fonts, color: tuple[int, int, int], rect: pygame.Rect, *, preferred_size: int = 12, min_size: int = 8, bold: bool = False, line_gap: int = 2) -> FittedText
```

Рисует адаптивный перенесённый текст в ``rect`` без выхода за края.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `surface` | `pygame.Surface` |  |  |
| `text` | `str` |  |  |
| `fonts` | `Fonts` |  |  |
| `color` | `tuple[int, int, int]` |  |  |
| `rect` | `pygame.Rect` |  |  |
| `preferred_size` | `int` | `12` |  |
| `min_size` | `int` | `8` |  |
| `bold` | `bool` | `False` |  |
| `line_gap` | `int` | `2` |  |

**Returns:** `FittedText`

*Calls:* [`fit_wrapped_text`](#fit_wrapped_text)

---

<a id="fit_text_line"></a>

### `fit_text_line`

`function` | [game/presentation/ui/text.py:213](../../game/presentation/ui/text.py#L213)

```python
def fit_text_line(text: str, fonts: Fonts, max_width: int, *, preferred_size: int = 12, min_size: int = 8, bold: bool = False) -> tuple[pygame.font.Font, str]
```

Подбирает кегль под одну строку; многоточие — только в крайнем случае.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `text` | `str` |  |  |
| `fonts` | `Fonts` |  |  |
| `max_width` | `int` |  |  |
| `preferred_size` | `int` | `12` |  |
| `min_size` | `int` | `8` |  |
| `bold` | `bool` | `False` |  |

**Returns:** `tuple[pygame.font.Font, str]`

*Calls:* [`Fonts.get`](game.presentation.ui.drawing.py.md#fonts-get), [`ellipsize`](#ellipsize)

*Called by:* [`Button.draw`](game.presentation.ui.widgets.py.md#button-draw)

---

<a id="draw_wrapped"></a>

### `draw_wrapped`

`function` | [game/presentation/ui/text.py:234](../../game/presentation/ui/text.py#L234)

```python
def draw_wrapped(surface: pygame.Surface, text: str, font: pygame.font.Font, color: tuple[int, int, int], rect: pygame.Rect, line_gap: int = 2) -> int
```

Рисует перенесённый текст в прямоугольнике и возвращает высоту.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `surface` | `pygame.Surface` |  |  |
| `text` | `str` |  |  |
| `font` | `pygame.font.Font` |  |  |
| `color` | `tuple[int, int, int]` |  |  |
| `rect` | `pygame.Rect` |  |  |
| `line_gap` | `int` | `2` |  |

**Returns:** `int`

*Calls:* [`wrap_text`](#wrap_text)

---
