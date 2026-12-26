# `game.screens.core.map_screen.side`

> Source: [game/screens/core/map_screen/side.py:1](../../game/screens/core/map_screen/side.py#L1) | language `py` | coverage 66.7% | [API index](../index.md)

Боковая панель, хроника и общая отрисовка экрана провинций.

Выделено из `[`game.screens.core.map_screen`](game.screens.core.map_screen.__init__.py.md)` в миксин `[`MapScreenSideMixin`](#mapscreensidemixin)`:
сведения о выбранной провинции, прогноз, памятка и хроника.

## Contents

- **Classes:** [`MapScreenSideMixin`](#mapscreensidemixin)

## Classes

<a id="mapscreensidemixin"></a>

### `MapScreenSideMixin`

`class` | [game/screens/core/map_screen/side.py:18](../../game/screens/core/map_screen/side.py#L18)

```python
class MapScreenSideMixin
```

Subclasses: [`MapScreen`](game.screens.core.map_screen.__init__.py.md#mapscreen)

Миксин боковой панели, хроники и сборки кадра карты.

**Members**

| Member | Kind | Summary |
|---|---|---|
| [`draw`](#mapscreensidemixin-draw) | method |  |

<a id="mapscreensidemixin-draw"></a>

#### `MapScreenSideMixin.draw`

`method` | [game/screens/core/map_screen/side.py:277](../../game/screens/core/map_screen/side.py#L277)

```python
def draw(self, surface: pygame.Surface) -> None
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `surface` | `pygame.Surface` |  |  |

---
