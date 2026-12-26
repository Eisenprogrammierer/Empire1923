# `game.campaign.state`

> Source: [game/campaign/state/__init__.py:1](../../game/campaign/state/__init__.py#L1) | language `py` | coverage 100.0% | [API index](../index.md)

Состояние гранд-стратегии: метрики, провинции, державы, армия, штаб, ходы.

Публичный фасад пакета: модели и конфиги — в ``models.py``, базовые операции
— в ``base.py``, магия и ход — в ``actions.py``, сохранение — в
``serialization.py``. `[`GameState`](#gamestate)` собирает миксины по ООП. Модуль намеренно
не импортирует pygame — состояние можно тестировать отдельно и сериализовать
в сейвы.

## Contents

- **Classes:** [`GameState`](#gamestate)

## Type Diagram

```mermaid
classDiagram
    direction LR
    class GameState
    class GameStateBase
    GameStateBase <|-- GameState
    class GameStateActions
    GameStateActions <|-- GameState
    class GameStateSerialization
    GameStateSerialization <|-- GameState
    class GameStateFactionsMixin
    GameStateFactionsMixin <|-- GameState
```

## Classes

<a id="gamestate"></a>

### `GameState`

`class` `dataclass` | [game/campaign/state/__init__.py:82](../../game/campaign/state/__init__.py#L82)

Decorators: `@dataclass`

```python
class GameState(GameStateBase, GameStateActions, GameStateSerialization, GameStateFactionsMixin)
```

Bases: [`GameStateBase`](game.campaign.state.base.py.md#gamestatebase), [`GameStateActions`](game.campaign.state.actions.py.md#gamestateactions), [`GameStateSerialization`](game.campaign.state.serialization.py.md#gamestateserialization), [`GameStateFactionsMixin`](game.politics.factions.state.py.md#gamestatefactionsmixin)

Полное изменяемое состояние партии и основные игровые операции.

---
