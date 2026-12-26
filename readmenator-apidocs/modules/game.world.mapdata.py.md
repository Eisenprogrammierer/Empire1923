# `game.world.mapdata`

> Source: [game/world/mapdata.py:1](../../game/world/mapdata.py#L1) | language `py` | coverage 100.0% | [API index](../index.md)

Геометрия карты Европы 1923 года в духе вселенной Youjo Senki.

Очертания держав, береговые линии, якоря столиц, дороги и размещение
декораций (гор, лесов, озёр и рек) загружаются из ``configs/map.json``.
Модуль не импортирует pygame: экран лишь переводит нормализованные
координаты в пиксели.

## Contents

- **Constants:** [`DEFAULT_MAP`](#default_map), [`MAP`](#map), [`CANVAS_W`](#canvas_w), [`CANVAS_H`](#canvas_h), [`BACKDROP`](#backdrop), [`REGION_SHAPES`](#region_shapes), [`CAPITAL_ANCHORS`](#capital_anchors), [`ROADS`](#roads), [`LAND_SHAPES`](#land_shapes), [`LAND_HOLES`](#land_holes), [`MOUNTAINS`](#mountains), [`FORESTS`](#forests), [`LAKES`](#lakes), [`RIVERS`](#rivers), [`SEA_LABELS`](#sea_labels)

## Constants

<a id="default_map"></a>

### `DEFAULT_MAP`

`constant` | [game/world/mapdata.py:147](../../game/world/mapdata.py#L147)

```python
DEFAULT_MAP: dict[str, Any] = _load_default_map()
```

---

<a id="map"></a>

### `MAP`

`constant` | [game/world/mapdata.py:150](../../game/world/mapdata.py#L150)

```python
MAP
```

---

<a id="canvas_w"></a>

### `CANVAS_W`

`constant` | [game/world/mapdata.py:156](../../game/world/mapdata.py#L156)

```python
CANVAS_W: int = int(MAP['canvas']['width'])
```

---

<a id="canvas_h"></a>

### `CANVAS_H`

`constant` | [game/world/mapdata.py:157](../../game/world/mapdata.py#L157)

```python
CANVAS_H: int = int(MAP['canvas']['height'])
```

---

<a id="backdrop"></a>

### `BACKDROP`

`constant` | [game/world/mapdata.py:158](../../game/world/mapdata.py#L158)

```python
BACKDROP: str = str(MAP.get('backdrop', ''))
```

---

<a id="region_shapes"></a>

### `REGION_SHAPES`

`constant` | [game/world/mapdata.py:159](../../game/world/mapdata.py#L159)

```python
REGION_SHAPES: dict[str, list[tuple[float, float]]]
```

---

<a id="capital_anchors"></a>

### `CAPITAL_ANCHORS`

`constant` | [game/world/mapdata.py:163](../../game/world/mapdata.py#L163)

```python
CAPITAL_ANCHORS: dict[str, tuple[float, float]]
```

---

<a id="roads"></a>

### `ROADS`

`constant` | [game/world/mapdata.py:167](../../game/world/mapdata.py#L167)

```python
ROADS: tuple[tuple[str, str], ...] = tuple(((str(road[0]), str(road[1])) for road in MAP['roads']))
```

---

<a id="land_shapes"></a>

### `LAND_SHAPES`

`constant` | [game/world/mapdata.py:170](../../game/world/mapdata.py#L170)

```python
LAND_SHAPES: tuple[list[tuple[float, float]], ...]
```

---

<a id="land_holes"></a>

### `LAND_HOLES`

`constant` | [game/world/mapdata.py:174](../../game/world/mapdata.py#L174)

```python
LAND_HOLES: tuple[list[tuple[float, float]], ...]
```

---

<a id="mountains"></a>

### `MOUNTAINS`

`constant` | [game/world/mapdata.py:194](../../game/world/mapdata.py#L194)

```python
MOUNTAINS = _decor('mountains')
```

---

<a id="forests"></a>

### `FORESTS`

`constant` | [game/world/mapdata.py:195](../../game/world/mapdata.py#L195)

```python
FORESTS = _decor('forests')
```

---

<a id="lakes"></a>

### `LAKES`

`constant` | [game/world/mapdata.py:196](../../game/world/mapdata.py#L196)

```python
LAKES = _decor('lakes')
```

---

<a id="rivers"></a>

### `RIVERS`

`constant` | [game/world/mapdata.py:197](../../game/world/mapdata.py#L197)

```python
RIVERS: tuple[tuple[tuple[float, float], ...], ...]
```

---

<a id="sea_labels"></a>

### `SEA_LABELS`

`constant` | [game/world/mapdata.py:201](../../game/world/mapdata.py#L201)

```python
SEA_LABELS: tuple[tuple[str, float, float], ...]
```

---
