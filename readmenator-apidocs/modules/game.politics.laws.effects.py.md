# `game.politics.laws.effects`

> Source: [game/politics/laws/effects.py:1](../../game/politics/laws/effects.py#L1) | language `py` | coverage 100.0% | [API index](../index.md)

Эффекты действующих законов: правила державы и модификаторы юнитов.

Законопроекты здесь не учитываются: действуют только записи из
``GameState.active_laws``. Эффекты суммируются по каталогу из
``configs/laws.json``; отменённый или ещё не принятый закон ничего не меняет.
Модуль не зависит от pygame.

## Contents

- **Functions:** [`law_rule_totals`](#law_rule_totals), [`law_rule_effect`](#law_rule_effect), [`unit_modifier_value`](#unit_modifier_value), [`unit_stat_multiplier`](#unit_stat_multiplier)

## Call Graph

Solid arrows stay in this module, dashed arrows leave it.

```mermaid
flowchart LR
    n_game_politics_laws_effects_py__law_rule_effect(["law_rule_effect"])
    n_game_politics_laws_effects_py__law_rule_totals(["law_rule_totals"])
    n_game_politics_laws_effects_py__unit_stat_multiplier(["unit_stat_multiplier"])
    n_game_politics_laws_effects_py__unit_modifier_value(["unit_modifier_value"])
    n_game_politics_laws_effects_py__law_rule_effect --> n_game_politics_laws_effects_py__law_rule_totals
    n_game_politics_laws_effects_py__unit_stat_multiplier --> n_game_politics_laws_effects_py__unit_modifier_value
```

## Functions

<a id="law_rule_totals"></a>

### `law_rule_totals`

`function` | [game/politics/laws/effects.py:41](../../game/politics/laws/effects.py#L41)

```python
def law_rule_totals(active_laws: Iterable[object] | None) -> dict[str, float]
```

Суммарные изменения правил с учётом силы действующих законов.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `active_laws` | `Iterable[object] \| None` |  |  |

**Returns:** `dict[str, float]`

*Called by:* [`law_rule_effect`](#law_rule_effect)

---

<a id="law_rule_effect"></a>

### `law_rule_effect`

`function` | [game/politics/laws/effects.py:55](../../game/politics/laws/effects.py#L55)

```python
def law_rule_effect(state: Any, rule: str) -> float
```

Итоговое значение одного правила от действующих законов.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `state` | `Any` |  |  |
| `rule` | `str` |  |  |

**Returns:** `float`

*Calls:* [`law_rule_totals`](#law_rule_totals)

---

<a id="unit_modifier_value"></a>

### `unit_modifier_value`

`function` | [game/politics/laws/effects.py:61](../../game/politics/laws/effects.py#L61)

```python
def unit_modifier_value(state: Any, unit_key: str, stat: str) -> float
```

Суммарная доля модификатора закона с учётом силы его эффекта.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `state` | `Any` |  |  |
| `unit_key` | `str` |  |  |
| `stat` | `str` |  |  |

**Returns:** `float`

*Called by:* [`unit_stat_multiplier`](#unit_stat_multiplier)

---

<a id="unit_stat_multiplier"></a>

### `unit_stat_multiplier`

`function` | [game/politics/laws/effects.py:80](../../game/politics/laws/effects.py#L80)

```python
def unit_stat_multiplier(state: Any, unit_key: str, stat: str) -> float
```

Множитель характеристики юнита с учётом действующих законов.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `state` | `Any` |  |  |
| `unit_key` | `str` |  |  |
| `stat` | `str` |  |  |

**Returns:** `float`

*Calls:* [`unit_modifier_value`](#unit_modifier_value)

---
