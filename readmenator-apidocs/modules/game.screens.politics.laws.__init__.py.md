# `game.screens.politics.laws`

> Source: [game/screens/politics/laws/__init__.py:1](../../game/screens/politics/laws/__init__.py#L1) | language `py` | coverage 100.0% | [API index](../index.md)

Экран «Законы»: разделы законопроектов и действующих законов.

Публичный фасад пакета: разметка и данные — в ``base.py``, события — в
``events.py``, отрисовка — в ``draw.py``. `[`LawsScreen`](#lawsscreen)` собирает миксины
по ООП; весь текст берётся из ``configs/laws.json``.

## Contents

- **Classes:** [`LawsScreen`](#lawsscreen)

## Type Diagram

```mermaid
classDiagram
    direction LR
    class LawsScreen
    LawsScreen : title
    class LawsScreenBase
    LawsScreenBase <|-- LawsScreen
    class LawsScreenEvents
    LawsScreenEvents <|-- LawsScreen
    class LawsScreenDraw
    LawsScreenDraw <|-- LawsScreen
    class Screen
    Screen <|-- LawsScreen
```

## Classes

<a id="lawsscreen"></a>

### `LawsScreen`

`class` | [game/screens/politics/laws/__init__.py:21](../../game/screens/politics/laws/__init__.py#L21)

```python
class LawsScreen(LawsScreenBase, LawsScreenEvents, LawsScreenDraw, Screen)
```

Bases: [`LawsScreenBase`](game.screens.politics.laws.base.py.md#lawsscreenbase), [`LawsScreenEvents`](game.screens.politics.laws.events.py.md#lawsscreenevents), [`LawsScreenDraw`](game.screens.politics.laws.draw.py.md#lawsscreendraw), [`Screen`](game.screens.core.base.py.md#screen)

Имперские законы: три раздела и два списка — проекты и действующие.

**Attributes**

| Name | Type | Default | Description |
|---|---|---|---|
| [`title`](#lawsscreen-title) |  | `_SCREEN['header']` |  |

---
