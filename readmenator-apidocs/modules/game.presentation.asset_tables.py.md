# `game.presentation.asset_tables`

> Source: [game/presentation/asset_tables.py:1](../../game/presentation/asset_tables.py#L1) | language `py` | coverage 100.0% | [API index](../index.md)

Таблицы ассетов: координаты спрайтов, пути гербов и значки.

Выделено из `[`game.presentation.assets`](game.presentation.assets.py.md)` как чистые данные без pygame:
листы рельефа и интерфейса, карты значков и гербов. Модуль можно
проверять и использовать отдельно от отрисовки.

## Contents

- **Constants:** [`TILE_RECTS`](#tile_rects), [`GUI_RECTS`](#gui_rects), [`NATION_SPRITES`](#nation_sprites), [`COATS_DIR`](#coats_dir), [`NATION_COATS`](#nation_coats), [`ICON_SUBDIR`](#icon_subdir), [`ICON_ROOTS`](#icon_roots), [`ICON_FILES`](#icon_files), [`RESOURCE_ICONS`](#resource_icons), [`NAV_ICONS`](#nav_icons), [`UNIT_ICONS`](#unit_icons), [`SPELL_ICONS`](#spell_icons), [`DECISION_CATEGORY_ICONS`](#decision_category_icons), [`DIPLOMACY_ICONS`](#diplomacy_icons), [`STRATEGY_ICONS`](#strategy_icons), [`NATION_ICONS`](#nation_icons), [`WOOD_BACKGROUND`](#wood_background), [`PAPER_BACKGROUND`](#paper_background), [`GUI_SHEET`](#gui_sheet), [`TILES_SHEET`](#tiles_sheet), [`PARCHMENT_MAP`](#parchment_map)

## Constants

<a id="tile_rects"></a>

### `TILE_RECTS`

`constant` | [game/presentation/asset_tables.py:11](../../game/presentation/asset_tables.py#L11)

```python
TILE_RECTS: dict[str, tuple[int, int, int, int]]
```

---

<a id="gui_rects"></a>

### `GUI_RECTS`

`constant` | [game/presentation/asset_tables.py:48](../../game/presentation/asset_tables.py#L48)

```python
GUI_RECTS: dict[str, tuple[int, int, int, int]]
```

---

<a id="nation_sprites"></a>

### `NATION_SPRITES`

`constant` | [game/presentation/asset_tables.py:79](../../game/presentation/asset_tables.py#L79)

```python
NATION_SPRITES = {'player': 'shield_player', 'raven': 'shield_raven', 'gallen': 'shield_gallen'}
```

---

<a id="coats_dir"></a>

### `COATS_DIR`

`constant` | [game/presentation/asset_tables.py:87](../../game/presentation/asset_tables.py#L87)

```python
COATS_DIR = 'coats_of_arms'
```

---

<a id="nation_coats"></a>

### `NATION_COATS`

`constant` | [game/presentation/asset_tables.py:88](../../game/presentation/asset_tables.py#L88)

```python
NATION_COATS: dict[str, str]
```

---

<a id="icon_subdir"></a>

### `ICON_SUBDIR`

`constant` | [game/presentation/asset_tables.py:103](../../game/presentation/asset_tables.py#L103)

```python
ICON_SUBDIR = '000000/transparent/1x1'
```

---

<a id="icon_roots"></a>

### `ICON_ROOTS`

`constant` | [game/presentation/asset_tables.py:104](../../game/presentation/asset_tables.py#L104)

```python
ICON_ROOTS
```

---

<a id="icon_files"></a>

### `ICON_FILES`

`constant` | [game/presentation/asset_tables.py:116](../../game/presentation/asset_tables.py#L116)

```python
ICON_FILES: dict[str, str]
```

---

<a id="resource_icons"></a>

### `RESOURCE_ICONS`

`constant` | [game/presentation/asset_tables.py:139](../../game/presentation/asset_tables.py#L139)

```python
RESOURCE_ICONS: dict[str, str]
```

---

<a id="nav_icons"></a>

### `NAV_ICONS`

`constant` | [game/presentation/asset_tables.py:145](../../game/presentation/asset_tables.py#L145)

```python
NAV_ICONS: dict[str, str]
```

---

<a id="unit_icons"></a>

### `UNIT_ICONS`

`constant` | [game/presentation/asset_tables.py:161](../../game/presentation/asset_tables.py#L161)

```python
UNIT_ICONS: dict[str, str]
```

---

<a id="spell_icons"></a>

### `SPELL_ICONS`

`constant` | [game/presentation/asset_tables.py:174](../../game/presentation/asset_tables.py#L174)

```python
SPELL_ICONS: dict[str, str]
```

---

<a id="decision_category_icons"></a>

### `DECISION_CATEGORY_ICONS`

`constant` | [game/presentation/asset_tables.py:190](../../game/presentation/asset_tables.py#L190)

```python
DECISION_CATEGORY_ICONS: dict[str, str]
```

---

<a id="diplomacy_icons"></a>

### `DIPLOMACY_ICONS`

`constant` | [game/presentation/asset_tables.py:199](../../game/presentation/asset_tables.py#L199)

```python
DIPLOMACY_ICONS: dict[str, str]
```

---

<a id="strategy_icons"></a>

### `STRATEGY_ICONS`

`constant` | [game/presentation/asset_tables.py:206](../../game/presentation/asset_tables.py#L206)

```python
STRATEGY_ICONS: dict[str, str]
```

---

<a id="nation_icons"></a>

### `NATION_ICONS`

`constant` | [game/presentation/asset_tables.py:217](../../game/presentation/asset_tables.py#L217)

```python
NATION_ICONS: dict[str, str]
```

---

<a id="wood_background"></a>

### `WOOD_BACKGROUND`

`constant` | [game/presentation/asset_tables.py:228](../../game/presentation/asset_tables.py#L228)

```python
WOOD_BACKGROUND = 'rpg_gui_v1/wood background.png'
```

---

<a id="paper_background"></a>

### `PAPER_BACKGROUND`

`constant` | [game/presentation/asset_tables.py:229](../../game/presentation/asset_tables.py#L229)

```python
PAPER_BACKGROUND = 'rpg_gui_v1/paper background.png'
```

---

<a id="gui_sheet"></a>

### `GUI_SHEET`

`constant` | [game/presentation/asset_tables.py:230](../../game/presentation/asset_tables.py#L230)

```python
GUI_SHEET = 'rpg_gui_v1/RPG_GUI_v1.png'
```

---

<a id="tiles_sheet"></a>

### `TILES_SHEET`

`constant` | [game/presentation/asset_tables.py:231](../../game/presentation/asset_tables.py#L231)

```python
TILES_SHEET = 'map_tiles.png'
```

---

<a id="parchment_map"></a>

### `PARCHMENT_MAP`

`constant` | [game/presentation/asset_tables.py:232](../../game/presentation/asset_tables.py#L232)

```python
PARCHMENT_MAP = 'map_pergament.png'
```

---
