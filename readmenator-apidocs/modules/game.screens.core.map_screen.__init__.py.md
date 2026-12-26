# `game.screens.core.map_screen`

> Source: [game/screens/core/map_screen/__init__.py:1](../../game/screens/core/map_screen/__init__.py#L1) | language `py` | coverage 100.0% | [API index](../index.md)

Экран карты: фронты и провинции Империи, выбор, хроника, конец хода.

Публичный фасад пакета: база и разметка — в ``base.py``, отрисовка карты и
военного оверлея — в ``map_view.py``, боковая панель и хроника — в
``side.py``. `[`MapScreen`](#mapscreen)` собирает миксины по ООП.

## Contents

- **Classes:** [`MapScreen`](#mapscreen)

## Type Diagram

```mermaid
classDiagram
    direction LR
    class MapScreen
    MapScreen : title
    class MapScreenBase
    MapScreenBase <|-- MapScreen
    class MapScreenMapMixin
    MapScreenMapMixin <|-- MapScreen
    class MapScreenSideMixin
    MapScreenSideMixin <|-- MapScreen
    class Screen
    Screen <|-- MapScreen
```

## Classes

<a id="mapscreen"></a>

### `MapScreen`

`class` | [game/screens/core/map_screen/__init__.py:25](../../game/screens/core/map_screen/__init__.py#L25)

```python
class MapScreen(MapScreenBase, MapScreenMapMixin, MapScreenSideMixin, Screen)
```

Bases: [`MapScreenBase`](game.screens.core.map_screen.base.py.md#mapscreenbase), [`MapScreenMapMixin`](game.screens.core.map_screen.map_view.py.md#mapscreenmapmixin), [`MapScreenSideMixin`](game.screens.core.map_screen.side.py.md#mapscreensidemixin), [`Screen`](game.screens.core.base.py.md#screen)

Карта провинций, выбор, хроника и завершение хода.

**Attributes**

| Name | Type | Default | Description |
|---|---|---|---|
| [`title`](#mapscreen-title) |  | `'Провинции'` |  |

---
