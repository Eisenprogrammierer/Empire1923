# `game.world.settlements`

> Source: [game/world/settlements.py:1](../../game/world/settlements.py#L1) | language `py` | coverage 100.0% | [API index](../index.md)

Населённые пункты карты: центры провинций и малые города/деревни.

Дополнительные поселения описаны в ``configs/settlements.json`` (ключ,
название, уровень, провинция, владелец и нормализованные координаты).
Центры провинций строятся автоматически из провинций и столичных якорей
карты. Модуль не импортирует pygame.

## Contents

- **Classes:** [`Settlement`](#settlement)
- **Functions:** [`build_settlements`](#build_settlements)
- **Constants:** [`DEFAULT_SETTLEMENTS_DATA`](#default_settlements_data), [`SATELLITES`](#satellites)

## Call Graph

Solid arrows stay in this module, dashed arrows leave it.

```mermaid
flowchart LR
    n_game_world_settlements_py__build_settlements(["build_settlements"])
    n_game_world_settlements_py__Settlement(["Settlement"])
    n_game_world_settlements_py__build_settlements --> n_game_world_settlements_py__Settlement
```

## Classes

<a id="settlement"></a>

### `Settlement`

`class` `dataclass` | [game/world/settlements.py:20](../../game/world/settlements.py#L20)

Decorators: `@dataclass(frozen=True)`

```python
class Settlement
```

Населённый пункт на карте: центр провинции или малый город/деревня.

**Attributes**

| Name | Type | Default | Description |
|---|---|---|---|
| [`key`](#settlement-key) | `str` |  |  |
| [`name`](#settlement-name) | `str` |  |  |
| [`tier`](#settlement-tier) | `str` |  |  |
| [`owner`](#settlement-owner) | `str` |  |  |
| [`province_key`](#settlement-province_key) | `str` |  |  |
| [`nx`](#settlement-nx) | `float` |  |  |
| [`ny`](#settlement-ny) | `float` |  |  |

**Members**

| Member | Kind | Summary |
|---|---|---|
| [`tier_rank`](#settlement-tier_rank) | property | Порядковый номер уровня поселения (0 — столица). |

<a id="settlement-tier_rank"></a>

#### `Settlement.tier_rank`

`property` | [game/world/settlements.py:32](../../game/world/settlements.py#L32)

Decorators: `@property`

```python
def tier_rank(self) -> int
```

Порядковый номер уровня поселения (0 — столица).

**Returns:** `int`

---

## Functions

<a id="build_settlements"></a>

### `build_settlements`

`function` | [game/world/settlements.py:116](../../game/world/settlements.py#L116)

```python
def build_settlements(provinces) -> list[Settlement]
```

Собирает центры провинций и дополнительные поселения для LOD-карты.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `provinces` |  |  |  |

**Returns:** `list[Settlement]`

*Calls:* [`Settlement`](#settlement)

---

## Constants

<a id="default_settlements_data"></a>

### `DEFAULT_SETTLEMENTS_DATA`

`constant` | [game/world/settlements.py:40](../../game/world/settlements.py#L40)

```python
DEFAULT_SETTLEMENTS_DATA: dict[str, Any] = load_packaged('settlements')
```

---

<a id="satellites"></a>

### `SATELLITES`

`constant` | [game/world/settlements.py:94](../../game/world/settlements.py#L94)

```python
SATELLITES: tuple[Settlement, ...]
```

---
