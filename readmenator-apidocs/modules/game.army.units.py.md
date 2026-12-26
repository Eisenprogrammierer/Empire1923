# `game.army.units`

> Source: [game/army/units.py:1](../../game/army/units.py#L1) | language `py` | coverage 100.0% | [API index](../index.md)

Боевые единицы (юниты): стоимость найма, людские ресурсы и сила.

Данные загружаются из ``configs/units.json`` с фоллбеком на упакованный
снимок ``game/defaults/units.json``. Каждая боевая единица обязательно
покупается за золото и/или ману: `[`money_cost`](#unittype-money_cost)` и `[`mana_cost`](#unittype-mana_cost)` не могут
оба быть нулевыми. Необязательное поле `[`icon`](game.presentation.assets.py.md#icon)` задаёт значок юнита.
Модуль не зависит от pygame и состояния партии.

## Contents

- **Classes:** [`UnitType`](#unittype)
- **Constants:** [`DEFAULT_UNITS_DATA`](#default_units_data), [`UNITS`](#units)

## Classes

<a id="unittype"></a>

### `UnitType`

`class` `dataclass` | [game/army/units.py:20](../../game/army/units.py#L20)

Decorators: `@dataclass(frozen=True)`

```python
class UnitType
```

Боевая единица: стоимость найма, содержание и боевая сила.

**Attributes**

| Name | Type | Default | Description |
|---|---|---|---|
| [`key`](#unittype-key) | `str` |  |  |
| [`name`](#unittype-name) | `str` |  |  |
| [`short`](#unittype-short) | `str` |  |  |
| [`description`](#unittype-description) | `str` |  |  |
| [`money_cost`](#unittype-money_cost) | `int` |  |  |
| [`mana_cost`](#unittype-mana_cost) | `int` |  |  |
| [`manpower_cost`](#unittype-manpower_cost) | `dict[str, int]` |  |  |
| [`upkeep`](#unittype-upkeep) | `int` |  |  |
| [`power`](#unittype-power) | `int` |  |  |
| [`icon`](#unittype-icon) | `str` | `''` |  |
| [`domain`](#unittype-domain) | `str` | `'land'` |  |
| [`placement`](#unittype-placement) | `str` | `'land'` |  |
| [`unit_class`](#unittype-unit_class) | `str` | `'infantry'` |  |
| [`attack`](#unittype-attack) | `int` | `0` |  |
| [`defense`](#unittype-defense) | `int` | `0` |  |
| [`advantage`](#unittype-advantage) | `str` | `''` |  |
| [`weakness`](#unittype-weakness) | `str` | `''` |  |
| [`specificity`](#unittype-specificity) | `str` | `''` |  |

---

## Constants

<a id="default_units_data"></a>

### `DEFAULT_UNITS_DATA`

`constant` | [game/army/units.py:43](../../game/army/units.py#L43)

```python
DEFAULT_UNITS_DATA: dict[str, Any] = load_packaged('units')
```

---

<a id="units"></a>

### `UNITS`

`constant` | [game/army/units.py:167](../../game/army/units.py#L167)

```python
UNITS: dict[str, UnitType] = load_validated('units', DEFAULT_UNITS_DATA, _parse_units)
```

---
