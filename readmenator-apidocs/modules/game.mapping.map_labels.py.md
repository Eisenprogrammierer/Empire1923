# `game.mapping.map_labels`

> Source: [game/mapping/map_labels.py:1](../../game/mapping/map_labels.py#L1) | language `py` | coverage 100.0% | [API index](../index.md)

Раскладка подписей населённых пунктов на карте провинций.

Экран передаёт видимые поселения, шрифты и стили плашек, а этот модуль
отвечает только за поиск свободных мест. Так алгоритм можно тестировать
отдельно от pygame-экрана и не держать его в одном методе с отрисовкой.

## Contents

- **Classes:** [`PlateStyle`](#platestyle), [`SettlementPlateLayout`](#settlementplatelayout)

## Type Diagram

```mermaid
classDiagram
    direction LR
    class PlateStyle
    PlateStyle : pygamefontFont font
    PlateStyle : int height
    PlateStyle : int icon_size
    PlateStyle : int padding
    class SettlementPlateLayout
    SettlementPlateLayout : __init__()
    SettlementPlateLayout : layout()
```

## Call Graph

Solid arrows stay in this module, dashed arrows leave it.

```mermaid
flowchart LR
    n_game_mapping_map_labels_py__SettlementPlateLayout_layout(["SettlementPlateLayout.layout"])
    n_game_mapping_mapview_geometry_py__point["geometry.point"]
    n_game_mapping_map_labels_py__SettlementPlateLayout_layout -.-> n_game_mapping_mapview_geometry_py__point
```

## Classes

<a id="platestyle"></a>

### `PlateStyle`

`class` `dataclass` | [game/mapping/map_labels.py:22](../../game/mapping/map_labels.py#L22)

Decorators: `@dataclass(frozen=True)`

```python
class PlateStyle
```

Размеры и шрифт одной плашки населённого пункта.

**Attributes**

| Name | Type | Default | Description |
|---|---|---|---|
| [`font`](#platestyle-font) | `pygame.font.Font` |  |  |
| [`height`](#platestyle-height) | `int` |  |  |
| [`icon_size`](#platestyle-icon_size) | `int` |  |  |
| [`padding`](#platestyle-padding) | `int` |  |  |

---

<a id="settlementplatelayout"></a>

### `SettlementPlateLayout`

`class` | [game/mapping/map_labels.py:31](../../game/mapping/map_labels.py#L31)

```python
class SettlementPlateLayout
```

Ищет непересекающиеся позиции плашек вокруг якорей поселений.

**Members**

| Member | Kind | Summary |
|---|---|---|
| [`__init__`](#settlementplatelayout-__init__) | constructor | Создаёт раскладчик и кэширует шрифты служебных подписей. |
| [`layout`](#settlementplatelayout-layout) | method | Возвращает плашки, которые помещаются без наложений. |

<a id="settlementplatelayout-__init__"></a>

#### `SettlementPlateLayout.__init__`

`constructor` | [game/mapping/map_labels.py:45](../../game/mapping/map_labels.py#L45)

```python
def __init__(self, fonts, *, sea_labels: Sequence[SeaLabel], compass: tuple[float, float], map_rect: pygame.Rect) -> None
```

Создаёт раскладчик и кэширует шрифты служебных подписей.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `fonts` |  |  |  |
| `sea_labels` | `Sequence[SeaLabel]` |  |  |
| `compass` | `tuple[float, float]` |  |  |
| `map_rect` | `pygame.Rect` |  |  |

<a id="settlementplatelayout-layout"></a>

#### `SettlementPlateLayout.layout`

`method` | [game/mapping/map_labels.py:62](../../game/mapping/map_labels.py#L62)

```python
def layout(self, settlements: Iterable[Settlement], *, chart: pygame.Rect, bounds: pygame.Rect, selected_key: str | None, style_for: Callable[[str], PlateStyle]) -> dict[str, pygame.Rect]
```

Возвращает плашки, которые помещаются без наложений.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `settlements` | `Iterable[Settlement]` |  |  |
| `chart` | `pygame.Rect` |  |  |
| `bounds` | `pygame.Rect` |  |  |
| `selected_key` | `str \| None` |  |  |
| `style_for` | `Callable[[str], PlateStyle]` |  |  |

**Returns:** `dict[str, pygame.Rect]`

*Calls:* [`point`](game.mapping.mapview.geometry.py.md#point)

---
