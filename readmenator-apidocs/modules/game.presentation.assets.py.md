# `game.presentation.assets`

> Source: [game/presentation/assets.py:1](../../game/presentation/assets.py#L1) | language `py` | coverage 100.0% | [API index](../index.md)

Графические ассеты игры: загрузка, кэш, спрайты и отрисовка.

Ассеты лежат в ``assets/`` в корне проекта: гербы держав — в
``assets/coats_of_arms``, значки — в ``assets/icons*``, листы интерфейса и
рельефа — в корне и ``assets/rpg_gui_v1``. Модуль не падает, если файл
отсутствует: все функции возвращают ``None``/``False``, а экраны сохраняют
плоский фоллбек. Картинки и производные поверхности кэшируются по ключам,
поэтому повторная отрисовка не перечитывает файлы с диска.

## Contents

- **Functions:** [`asset_path`](#asset_path), [`clear_cache`](#clear_cache), [`raw`](#raw), [`exists`](#exists), [`coat_file`](#coat_file), [`coat`](#coat), [`nation_icon`](#nation_icon), [`nation_sprite`](#nation_sprite), [`unit_icon`](#unit_icon), [`spell_icon`](#spell_icon), [`strategy_icon`](#strategy_icon), [`diplomacy_icon`](#diplomacy_icon), [`decision_icon`](#decision_icon), [`tile`](#tile), [`gui`](#gui), [`icon`](#icon), [`draw_icon`](#draw_icon), [`fit_sprite`](#fit_sprite), [`draw_sprite`](#draw_sprite), [`draw_tile`](#draw_tile), [`draw_gui`](#draw_gui), [`draw_coat`](#draw_coat), [`draw_coat_card`](#draw_coat_card), [`scaled`](#scaled), [`cover`](#cover), [`draw_cover`](#draw_cover), [`draw_card`](#draw_card), [`overlay`](#overlay), [`draw_grain`](#draw_grain), [`nine_slice`](#nine_slice), [`button_margins`](#button_margins), [`draw_button`](#draw_button), [`draw_scroll`](#draw_scroll)
- **Constants:** [`PROJECT_ROOT`](#project_root), [`ASSETS_DIR`](#assets_dir), [`BUTTON_COMPACT_WIDTH`](#button_compact_width), [`BUTTON_MARGINS_COMPACT`](#button_margins_compact), [`BUTTON_MARGINS_WIDE`](#button_margins_wide)

## Call Graph

Solid arrows stay in this module, dashed arrows leave it.

```mermaid
flowchart LR
    n_game_presentation_assets_py__raw(["raw"])
    n_game_presentation_assets_py__asset_path(["asset_path"])
    n_game_presentation_assets_py__exists(["exists"])
    n_game_presentation_assets_py__coat_file(["coat_file"])
    n_game_presentation_assets_py__coat(["coat"])
    n_game_presentation_assets_py__icon(["icon"])
    n_game_presentation_assets_py__draw_tile(["draw_tile"])
    n_game_presentation_assets_py__draw_sprite(["draw_sprite"])
    n_game_presentation_assets_py__draw_gui(["draw_gui"])
    n_game_presentation_assets_py__scaled(["scaled"])
    n_game_presentation_assets_py__cover(["cover"])
    n_game_presentation_assets_py__draw_cover(["draw_cover"])
    n_game_presentation_assets_py__draw_card(["draw_card"])
    n_game_presentation_assets_py__nine_slice(["nine_slice"])
    n_game_presentation_assets_py__draw_button(["draw_button"])
    n_game_presentation_assets_py__button_margins(["button_margins"])
    n_game_presentation_assets_py__draw_scroll(["draw_scroll"])
    n_game_presentation_assets_py__raw --> n_game_presentation_assets_py__asset_path
    n_game_presentation_assets_py__exists --> n_game_presentation_assets_py__raw
    n_game_presentation_assets_py__coat_file --> n_game_presentation_assets_py__asset_path
    n_game_presentation_assets_py__coat --> n_game_presentation_assets_py__coat_file
    n_game_presentation_assets_py__coat --> n_game_presentation_assets_py__raw
    n_game_presentation_assets_py__icon --> n_game_presentation_assets_py__asset_path
    n_game_presentation_assets_py__icon --> n_game_presentation_assets_py__raw
    n_game_presentation_assets_py__draw_tile --> n_game_presentation_assets_py__draw_sprite
    n_game_presentation_assets_py__draw_gui --> n_game_presentation_assets_py__draw_sprite
    n_game_presentation_assets_py__scaled --> n_game_presentation_assets_py__raw
    n_game_presentation_assets_py__cover --> n_game_presentation_assets_py__raw
    n_game_presentation_assets_py__draw_cover --> n_game_presentation_assets_py__cover
    n_game_presentation_assets_py__draw_card --> n_game_presentation_assets_py__cover
    n_game_presentation_assets_py__nine_slice --> n_game_presentation_assets_py__raw
    n_game_presentation_assets_py__draw_button --> n_game_presentation_assets_py__button_margins
    n_game_presentation_assets_py__draw_button --> n_game_presentation_assets_py__nine_slice
    n_game_presentation_assets_py__draw_scroll --> n_game_presentation_assets_py__draw_sprite
```

## Functions

<a id="asset_path"></a>

### `asset_path`

`function` | [game/presentation/assets.py:65](../../game/presentation/assets.py#L65)

```python
def asset_path(name: str) -> Path
```

Полный путь к ассету относительно ``assets/``.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `name` | `str` |  |  |

**Returns:** `Path`

*Called by:* [`coat_file`](#coat_file), [`icon`](#icon), [`raw`](#raw)

---

<a id="clear_cache"></a>

### `clear_cache`

`function` | [game/presentation/assets.py:71](../../game/presentation/assets.py#L71)

```python
def clear_cache() -> None
```

Сбрасывает кэши загрузки (нужно тестам и смене каталога ассетов).

---

<a id="raw"></a>

### `raw`

`function` | [game/presentation/assets.py:89](../../game/presentation/assets.py#L89)

```python
def raw(name: str) -> pygame.Surface | None
```

Загружает и кэширует исходное изображение (или ``None``).

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `name` | `str` |  |  |

**Returns:** `pygame.Surface | None`

*Calls:* [`asset_path`](#asset_path)

*Called by:* [`coat`](#coat), [`cover`](#cover), [`exists`](#exists), [`icon`](#icon), [`nine_slice`](#nine_slice), [`scaled`](#scaled)

---

<a id="exists"></a>

### `exists`

`function` | [game/presentation/assets.py:119](../../game/presentation/assets.py#L119)

```python
def exists(name: str) -> bool
```

Есть ли файл ассета на диске.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `name` | `str` |  |  |

**Returns:** `bool`

*Calls:* [`raw`](#raw)

---

<a id="coat_file"></a>

### `coat_file`

`function` | [game/presentation/assets.py:125](../../game/presentation/assets.py#L125)

```python
def coat_file(name: str, filename: str = '') -> str | None
```

Имя файла герба: из конфига, встроенной карты или по ключу державы.

Явное поле `[`coat`](#coat)` из ``nations.json`` имеет приоритет. Для новых держав
без записи в `[`NATION_COATS`](game.presentation.asset_tables.py.md#nation_coats)` файл ищется как ``<key>.png|jpg|jpeg|webp``
в ``assets/coats_of_arms``.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `name` | `str` |  |  |
| `filename` | `str` | `''` |  |

**Returns:** `str | None`

*Calls:* [`asset_path`](#asset_path)

*Called by:* [`coat`](#coat)

---

<a id="coat"></a>

### `coat`

`function` | [game/presentation/assets.py:145](../../game/presentation/assets.py#L145)

```python
def coat(name: str, filename: str = '') -> pygame.Surface | None
```

Загружает герб державы из ``assets/coats_of_arms`` (или ``None``).

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `name` | `str` |  |  |
| `filename` | `str` | `''` |  |

**Returns:** `pygame.Surface | None`

*Calls:* [`coat_file`](#coat_file), [`raw`](#raw)

---

<a id="nation_icon"></a>

### `nation_icon`

`function` | [game/presentation/assets.py:159](../../game/presentation/assets.py#L159)

```python
def nation_icon(name: str, icon: str = '') -> str
```

Значок державы: явное поле `[`icon`](#icon)`, карта ассетов или ключ-файл.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `name` | `str` |  |  |
| `icon` | `str` | `''` |  |

**Returns:** `str`

---

<a id="nation_sprite"></a>

### `nation_sprite`

`function` | [game/presentation/assets.py:165](../../game/presentation/assets.py#L165)

```python
def nation_sprite(name: str, sprite: str = '') -> str
```

GUI-щит державы из конфига или встроенной карты (может быть пустым).

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `name` | `str` |  |  |
| `sprite` | `str` | `''` |  |

**Returns:** `str`

---

<a id="unit_icon"></a>

### `unit_icon`

`function` | [game/presentation/assets.py:171](../../game/presentation/assets.py#L171)

```python
def unit_icon(key: str, icon: str = '') -> str
```

Значок рода войск: поле `[`icon`](#icon)` из ``units.json`` или встроенная карта.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `key` | `str` |  |  |
| `icon` | `str` | `''` |  |

**Returns:** `str`

---

<a id="spell_icon"></a>

### `spell_icon`

`function` | [game/presentation/assets.py:177](../../game/presentation/assets.py#L177)

```python
def spell_icon(key: str, icon: str = '') -> str
```

Значок заклинания: поле `[`icon`](#icon)` из ``spells.json`` или встроенная карта.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `key` | `str` |  |  |
| `icon` | `str` | `''` |  |

**Returns:** `str`

---

<a id="strategy_icon"></a>

### `strategy_icon`

`function` | [game/presentation/assets.py:183](../../game/presentation/assets.py#L183)

```python
def strategy_icon(key: str, icon: str = '') -> str
```

Значок направления штаба из ``strategy.json`` или встроенной карты.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `key` | `str` |  |  |
| `icon` | `str` | `''` |  |

**Returns:** `str`

---

<a id="diplomacy_icon"></a>

### `diplomacy_icon`

`function` | [game/presentation/assets.py:189](../../game/presentation/assets.py#L189)

```python
def diplomacy_icon(key: str, icon: str = '') -> str
```

Значок дипломатического действия из ``diplomacy.json`` или карты.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `key` | `str` |  |  |
| `icon` | `str` | `''` |  |

**Returns:** `str`

---

<a id="decision_icon"></a>

### `decision_icon`

`function` | [game/presentation/assets.py:195](../../game/presentation/assets.py#L195)

```python
def decision_icon(category: str, icon: str = '') -> str
```

Значок категории решений из ``decisions.json`` или встроенной карты.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `category` | `str` |  |  |
| `icon` | `str` | `''` |  |

**Returns:** `str`

*Called by:* [`DecisionsScreen.draw`](game.screens.politics.decisions.py.md#decisionsscreen-draw)

---

<a id="tile"></a>

### `tile`

`function` | [game/presentation/assets.py:216](../../game/presentation/assets.py#L216)

```python
def tile(name: str) -> pygame.Surface | None
```

Спрайт рельефа из ``map_tiles.png`` по имени.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `name` | `str` |  |  |

**Returns:** `pygame.Surface | None`

---

<a id="gui"></a>

### `gui`

`function` | [game/presentation/assets.py:225](../../game/presentation/assets.py#L225)

```python
def gui(name: str) -> pygame.Surface | None
```

Спрайт интерфейса из ``RPG_GUI_v1.png`` по имени.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `name` | `str` |  |  |

**Returns:** `pygame.Surface | None`

---

<a id="icon"></a>

### `icon`

`function` | [game/presentation/assets.py:251](../../game/presentation/assets.py#L251)

```python
def icon(name: str) -> pygame.Surface | None
```

Загружает и кэширует значок из ``assets/icons*`` (или ``None``).

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `name` | `str` |  |  |

**Returns:** `pygame.Surface | None`

*Calls:* [`asset_path`](#asset_path), [`raw`](#raw)

*Called by:* [`Button.has_icon`](game.presentation.ui.widgets.py.md#button-has_icon), [`Button.required_width`](game.presentation.ui.widgets.py.md#button-required_width)

---

<a id="draw_icon"></a>

### `draw_icon`

`function` | [game/presentation/assets.py:295](../../game/presentation/assets.py#L295)

```python
def draw_icon(surface: pygame.Surface, name: str, rect: pygame.Rect | tuple[int, int, int, int], *, anchor: str = 'center', color: tuple[int, int, int] | None = None, alpha: int | None = None) -> pygame.Rect | None
```

Рисует значок (при необходимости перекрашенный) и возвращает его рамку.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `surface` | `pygame.Surface` |  |  |
| `name` | `str` |  |  |
| `rect` | `pygame.Rect \| tuple[int, int, int, int]` |  |  |
| `anchor` | `str` | `'center'` |  |
| `color` | `tuple[int, int, int] \| None` | `None` |  |
| `alpha` | `int \| None` | `None` |  |

**Returns:** `pygame.Rect | None`

*Called by:* [`draw_icon_or_placeholder`](game.presentation.ui.drawing.py.md#draw_icon_or_placeholder), [`Button.draw`](game.presentation.ui.widgets.py.md#button-draw), [`SectionTitle.draw`](game.presentation.ui.widgets.py.md#sectiontitle-draw)

---

<a id="fit_sprite"></a>

### `fit_sprite`

`function` | [game/presentation/assets.py:384](../../game/presentation/assets.py#L384)

```python
def fit_sprite(kind: str, name: str, width: int, height: int) -> pygame.Surface | None
```

Возвращает спрайт, вписанный в рамку с сохранением пропорций.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `kind` | `str` |  |  |
| `name` | `str` |  |  |
| `width` | `int` |  |  |
| `height` | `int` |  |  |

**Returns:** `pygame.Surface | None`

---

<a id="draw_sprite"></a>

### `draw_sprite`

`function` | [game/presentation/assets.py:390](../../game/presentation/assets.py#L390)

```python
def draw_sprite(surface: pygame.Surface, kind: str, name: str, rect: pygame.Rect | tuple[int, int, int, int], *, anchor: str = 'center', alpha: int | None = None) -> pygame.Rect | None
```

Рисует спрайт внутри ``rect`` и возвращает его прямоугольник.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `surface` | `pygame.Surface` |  |  |
| `kind` | `str` |  |  |
| `name` | `str` |  |  |
| `rect` | `pygame.Rect \| tuple[int, int, int, int]` |  |  |
| `anchor` | `str` | `'center'` |  |
| `alpha` | `int \| None` | `None` |  |

**Returns:** `pygame.Rect | None`

*Called by:* [`draw_gui`](#draw_gui), [`draw_scroll`](#draw_scroll), [`draw_tile`](#draw_tile)

---

<a id="draw_tile"></a>

### `draw_tile`

`function` | [game/presentation/assets.py:415](../../game/presentation/assets.py#L415)

```python
def draw_tile(surface: pygame.Surface, name: str, rect: pygame.Rect | tuple[int, int, int, int], *, anchor: str = 'center', alpha: int | None = None) -> pygame.Rect | None
```

Рисует спрайт рельефа из листа ``map_tiles.png``; ``None`` — нет ассета.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `surface` | `pygame.Surface` |  |  |
| `name` | `str` |  |  |
| `rect` | `pygame.Rect \| tuple[int, int, int, int]` |  |  |
| `anchor` | `str` | `'center'` |  |
| `alpha` | `int \| None` | `None` |  |

**Returns:** `pygame.Rect | None`

*Calls:* [`draw_sprite`](#draw_sprite)

*Called by:* [`draw_tile_or_placeholder`](game.presentation.ui.drawing.py.md#draw_tile_or_placeholder)

---

<a id="draw_gui"></a>

### `draw_gui`

`function` | [game/presentation/assets.py:428](../../game/presentation/assets.py#L428)

```python
def draw_gui(surface: pygame.Surface, name: str, rect: pygame.Rect | tuple[int, int, int, int], *, anchor: str = 'center', alpha: int | None = None) -> pygame.Rect | None
```

Рисует элемент интерфейса из листа ``RPG_GUI_v1.png``; ``None`` — нет ассета.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `surface` | `pygame.Surface` |  |  |
| `name` | `str` |  |  |
| `rect` | `pygame.Rect \| tuple[int, int, int, int]` |  |  |
| `anchor` | `str` | `'center'` |  |
| `alpha` | `int \| None` | `None` |  |

**Returns:** `pygame.Rect | None`

*Calls:* [`draw_sprite`](#draw_sprite)

*Called by:* [`draw_gui_or_placeholder`](game.presentation.ui.drawing.py.md#draw_gui_or_placeholder)

---

<a id="draw_coat"></a>

### `draw_coat`

`function` | [game/presentation/assets.py:441](../../game/presentation/assets.py#L441)

```python
def draw_coat(surface: pygame.Surface, name: str, rect: pygame.Rect | tuple[int, int, int, int], *, anchor: str = 'center', radius: int = 0, border: tuple[int, int, int] | None = None, border_width: int = 1, alpha: int | None = None, filename: str = '') -> pygame.Rect | None
```

Рисует герб державы, вписанный в ``rect`` с сохранением пропорций.

``name`` — ключ державы; ``filename`` — необязательное поле `[`coat`](#coat)` из
``nations.json`` (например, для новой державы). Если файл герба
отсутствует, возвращает ``None``; экран сам выбирает фоллбек. Параметры
``radius``/``border`` позволяют оформить герб как карточку.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `surface` | `pygame.Surface` |  |  |
| `name` | `str` |  |  |
| `rect` | `pygame.Rect \| tuple[int, int, int, int]` |  |  |
| `anchor` | `str` | `'center'` |  |
| `radius` | `int` | `0` |  |
| `border` | `tuple[int, int, int] \| None` | `None` |  |
| `border_width` | `int` | `1` |  |
| `alpha` | `int \| None` | `None` |  |
| `filename` | `str` | `''` |  |

**Returns:** `pygame.Rect | None`

---

<a id="draw_coat_card"></a>

### `draw_coat_card`

`function` | [game/presentation/assets.py:492](../../game/presentation/assets.py#L492)

```python
def draw_coat_card(surface: pygame.Surface, name: str, rect: pygame.Rect | tuple[int, int, int, int], *, radius: int = 12, frame: tuple[int, int, int] = (86, 60, 36), mat: tuple[int, int, int] = (236, 218, 188), accent: tuple[int, int, int] = (214, 178, 96), filename: str = '') -> pygame.Rect | None
```

Рисует герб в аккуратной прямоугольной рамке с паспарту и тенью.

Пропорции изображения сохраняются: герб вписывается в поле паспарту,
а рамка остаётся цельной карточкой независимо от формата исходника.
Возвращает прямоугольник изображения или ``None``, если герба нет.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `surface` | `pygame.Surface` |  |  |
| `name` | `str` |  |  |
| `rect` | `pygame.Rect \| tuple[int, int, int, int]` |  |  |
| `radius` | `int` | `12` |  |
| `frame` | `tuple[int, int, int]` | `(86, 60, 36)` |  |
| `mat` | `tuple[int, int, int]` | `(236, 218, 188)` |  |
| `accent` | `tuple[int, int, int]` | `(214, 178, 96)` |  |
| `filename` | `str` | `''` |  |

**Returns:** `pygame.Rect | None`

---

<a id="scaled"></a>

### `scaled`

`function` | [game/presentation/assets.py:541](../../game/presentation/assets.py#L541)

```python
def scaled(name: str, size: tuple[int, int]) -> pygame.Surface | None
```

Масштабирует изображение до точного размера.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `name` | `str` |  |  |
| `size` | `tuple[int, int]` |  |  |

**Returns:** `pygame.Surface | None`

*Calls:* [`raw`](#raw)

---

<a id="cover"></a>

### `cover`

`function` | [game/presentation/assets.py:559](../../game/presentation/assets.py#L559)

```python
def cover(name: str, size: tuple[int, int], *, tint: tuple[int, int, int] | None = None, alpha: int = 255) -> pygame.Surface | None
```

Масштабирует изображение с заполнением кадра и обрезкой по центру.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `name` | `str` |  |  |
| `size` | `tuple[int, int]` |  |  |
| `tint` | `tuple[int, int, int] \| None` | `None` |  |
| `alpha` | `int` | `255` |  |

**Returns:** `pygame.Surface | None`

*Calls:* [`raw`](#raw)

*Called by:* [`draw_card`](#draw_card), [`draw_cover`](#draw_cover)

---

<a id="draw_cover"></a>

### `draw_cover`

`function` | [game/presentation/assets.py:606](../../game/presentation/assets.py#L606)

```python
def draw_cover(surface: pygame.Surface, name: str, rect: pygame.Rect | tuple[int, int, int, int], *, tint: tuple[int, int, int] | None = None, alpha: int = 255) -> bool
```

Рисует фон с заполнением прямоугольника.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `surface` | `pygame.Surface` |  |  |
| `name` | `str` |  |  |
| `rect` | `pygame.Rect \| tuple[int, int, int, int]` |  |  |
| `tint` | `tuple[int, int, int] \| None` | `None` |  |
| `alpha` | `int` | `255` |  |

**Returns:** `bool`

*Calls:* [`cover`](#cover)

---

<a id="draw_card"></a>

### `draw_card`

`function` | [game/presentation/assets.py:626](../../game/presentation/assets.py#L626)

```python
def draw_card(surface: pygame.Surface, name: str, rect: pygame.Rect | tuple[int, int, int, int], *, radius: int = 10, tint: tuple[int, int, int] | None = None, border: tuple[int, int, int] | None = None, border_width: int = 1) -> bool
```

Рисует прямоугольную карточку с картинкой, скруглением и рамкой.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `surface` | `pygame.Surface` |  |  |
| `name` | `str` |  |  |
| `rect` | `pygame.Rect \| tuple[int, int, int, int]` |  |  |
| `radius` | `int` | `10` |  |
| `tint` | `tuple[int, int, int] \| None` | `None` |  |
| `border` | `tuple[int, int, int] \| None` | `None` |  |
| `border_width` | `int` | `1` |  |

**Returns:** `bool`

*Calls:* [`cover`](#cover)

---

<a id="overlay"></a>

### `overlay`

`function` | [game/presentation/assets.py:665](../../game/presentation/assets.py#L665)

```python
def overlay(surface: pygame.Surface, rect: pygame.Rect | tuple[int, int, int, int], color: tuple[int, int, int, int], *, radius: int = 0) -> None
```

Полупрозрачная заливка прямоугольника (для тонирования картинок).

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `surface` | `pygame.Surface` |  |  |
| `rect` | `pygame.Rect \| tuple[int, int, int, int]` |  |  |
| `color` | `tuple[int, int, int, int]` |  |  |
| `radius` | `int` | `0` |  |

---

<a id="draw_grain"></a>

### `draw_grain`

`function` | [game/presentation/assets.py:715](../../game/presentation/assets.py#L715)

```python
def draw_grain(surface: pygame.Surface, rect: pygame.Rect | tuple[int, int, int, int], *, radius: int = 10, alpha: int = 16) -> bool
```

Накладывает лёгкую древесную текстуру на панель.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `surface` | `pygame.Surface` |  |  |
| `rect` | `pygame.Rect \| tuple[int, int, int, int]` |  |  |
| `radius` | `int` | `10` |  |
| `alpha` | `int` | `16` |  |

**Returns:** `bool`

*Called by:* [`draw_panel`](game.presentation.ui.drawing.py.md#draw_panel)

---

<a id="nine_slice"></a>

### `nine_slice`

`function` | [game/presentation/assets.py:734](../../game/presentation/assets.py#L734)

```python
def nine_slice(name: str, src_rect: tuple[int, int, int, int], size: tuple[int, int], margins: tuple[int, int, int, int]) -> pygame.Surface | None
```

Растягивает спрайт рамки методом девяти сегментов.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `name` | `str` |  |  |
| `src_rect` | `tuple[int, int, int, int]` |  |  |
| `size` | `tuple[int, int]` |  |  |
| `margins` | `tuple[int, int, int, int]` |  |  |

**Returns:** `pygame.Surface | None`

*Calls:* [`raw`](#raw)

*Called by:* [`draw_button`](#draw_button)

---

<a id="button_margins"></a>

### `button_margins`

`function` | [game/presentation/assets.py:795](../../game/presentation/assets.py#L795)

```python
def button_margins(width: int) -> tuple[int, int, int, int]
```

Безопасные поля рамки кнопки данной ширины в порядке (л, п, в, н).

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `width` | `int` |  |  |

**Returns:** `tuple[int, int, int, int]`

*Called by:* [`draw_button`](#draw_button), [`Button.available_label_width`](game.presentation.ui.widgets.py.md#button-available_label_width), [`Button.draw`](game.presentation.ui.widgets.py.md#button-draw)

---

<a id="draw_button"></a>

### `draw_button`

`function` | [game/presentation/assets.py:803](../../game/presentation/assets.py#L803)

```python
def draw_button(surface: pygame.Surface, rect: pygame.Rect, *, accent: bool = False, hovered: bool = False, enabled: bool = True) -> bool
```

Рисует кнопку из набора RPG GUI; ``False``, если ассет недоступен.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `surface` | `pygame.Surface` |  |  |
| `rect` | `pygame.Rect` |  |  |
| `accent` | `bool` | `False` |  |
| `hovered` | `bool` | `False` |  |
| `enabled` | `bool` | `True` |  |

**Returns:** `bool`

*Calls:* [`button_margins`](#button_margins), [`nine_slice`](#nine_slice)

*Called by:* [`Button.draw`](game.presentation.ui.widgets.py.md#button-draw)

---

<a id="draw_scroll"></a>

### `draw_scroll`

`function` | [game/presentation/assets.py:834](../../game/presentation/assets.py#L834)

```python
def draw_scroll(surface: pygame.Surface, name: str, rect: pygame.Rect | tuple[int, int, int, int], *, anchor: str = 'center') -> pygame.Rect | None
```

Рисует свиток/конверт/карту из ``assets`` с сохранением пропорций.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `surface` | `pygame.Surface` |  |  |
| `name` | `str` |  |  |
| `rect` | `pygame.Rect \| tuple[int, int, int, int]` |  |  |
| `anchor` | `str` | `'center'` |  |

**Returns:** `pygame.Rect | None`

*Calls:* [`draw_sprite`](#draw_sprite)

*Called by:* [`draw_scroll_or_placeholder`](game.presentation.ui.drawing.py.md#draw_scroll_or_placeholder)

---

## Constants

<a id="project_root"></a>

### `PROJECT_ROOT`

`constant` | [game/presentation/assets.py:41](../../game/presentation/assets.py#L41)

```python
PROJECT_ROOT = Path(__file__).resolve().parent.parent.parent
```

---

<a id="assets_dir"></a>

### `ASSETS_DIR`

`constant` | [game/presentation/assets.py:42](../../game/presentation/assets.py#L42)

```python
ASSETS_DIR = PROJECT_ROOT / 'assets'
```

---

<a id="button_compact_width"></a>

### `BUTTON_COMPACT_WIDTH`

`constant` | [game/presentation/assets.py:790](../../game/presentation/assets.py#L790)

```python
BUTTON_COMPACT_WIDTH = 180
```

---

<a id="button_margins_compact"></a>

### `BUTTON_MARGINS_COMPACT`

`constant` | [game/presentation/assets.py:791](../../game/presentation/assets.py#L791)

```python
BUTTON_MARGINS_COMPACT = (18, 18, 12, 12)
```

---

<a id="button_margins_wide"></a>

### `BUTTON_MARGINS_WIDE`

`constant` | [game/presentation/assets.py:792](../../game/presentation/assets.py#L792)

```python
BUTTON_MARGINS_WIDE = (26, 26, 12, 12)
```

---
