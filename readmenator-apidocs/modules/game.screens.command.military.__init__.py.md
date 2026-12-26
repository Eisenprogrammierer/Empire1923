# `game.screens.command.military`

> Source: [game/screens/command/military/__init__.py:1](../../game/screens/command/military/__init__.py#L1) | language `py` | coverage 100.0% | [API index](../index.md)

Экран Министерства обороны: конструктор подразделений и академии.

Публичный фасад пакета: базовое состояние — в ``base.py``, разметка — в
``layout.py``, события — в ``events.py``, отрисовка — в ``draw.py``.
`[`MilitaryScreen`](#militaryscreen)` собирает миксины по ООП; тексты и параметры — из
``configs/military.json``.

## Contents

- **Classes:** [`MilitaryScreen`](#militaryscreen)

## Type Diagram

```mermaid
classDiagram
    direction LR
    class MilitaryScreen
    MilitaryScreen : title
    class MilitaryScreenBase
    MilitaryScreenBase <|-- MilitaryScreen
    class MilitaryScreenLayout
    MilitaryScreenLayout <|-- MilitaryScreen
    class MilitaryScreenEvents
    MilitaryScreenEvents <|-- MilitaryScreen
    class MilitaryScreenDraw
    MilitaryScreenDraw <|-- MilitaryScreen
    class Screen
    Screen <|-- MilitaryScreen
```

## Classes

<a id="militaryscreen"></a>

### `MilitaryScreen`

`class` | [game/screens/command/military/__init__.py:64](../../game/screens/command/military/__init__.py#L64)

```python
class MilitaryScreen(MilitaryScreenBase, MilitaryScreenLayout, MilitaryScreenEvents, MilitaryScreenDraw, Screen)
```

Bases: [`MilitaryScreenBase`](game.screens.command.military.base.py.md#militaryscreenbase), [`MilitaryScreenLayout`](game.screens.command.military.layout.py.md#militaryscreenlayout), [`MilitaryScreenEvents`](game.screens.command.military.events.py.md#militaryscreenevents), [`MilitaryScreenDraw`](game.screens.command.military.draw.py.md#militaryscreendraw), [`Screen`](game.screens.core.base.py.md#screen)

Министерство обороны: округа, конструктор и офицерские академии.

**Attributes**

| Name | Type | Default | Description |
|---|---|---|---|
| [`title`](#militaryscreen-title) |  | `'Оборона'` |  |

---
