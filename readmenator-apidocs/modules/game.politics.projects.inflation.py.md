# `game.politics.projects.inflation`

> Source: [game/politics/projects/inflation.py:1](../../game/politics/projects/inflation.py#L1) | language `py` | coverage 100.0% | [API index](../index.md)

Инфляция золотых цен: прозрачный детерминированный множитель.

Параметры формулы живут в ``configs/projects.json → inflation``. Инфляция
растёт от трёх независимых источников:

* избыток золота в казне сверх `[`free_gold`](game.politics.projects.catalog.py.md#inflationrules-free_gold)` (шаг `[`gold_step`](game.politics.projects.catalog.py.md#inflationrules-gold_step)` даёт
  `[`gold_step_rate`](game.politics.projects.catalog.py.md#inflationrules-gold_step_rate)`);
* каждое завершённое проектное сооружение или операция (`[`project_rate`](game.politics.projects.catalog.py.md#inflationrules-project_rate)`);
* избыток людских ресурсов сверх `[`free_manpower`](game.politics.projects.catalog.py.md#inflationrules-free_manpower)` (шаг `[`manpower_step`](game.politics.projects.catalog.py.md#inflationrules-manpower_step)`
  даёт `[`manpower_step_rate`](game.politics.projects.catalog.py.md#inflationrules-manpower_step_rate)`).

Сумма ограничена сверху `[`max_inflation`](game.politics.projects.catalog.py.md#inflationrules-max_inflation)`. На старте (казны и людей ровно
на пороге, завершённых проектов нет) инфляция равна нулю, а множитель — 1.0.
Модуль не зависит от pygame и не хранит состояние: множитель всегда
пересчитывается из текущих показателей партии.

## Contents

- **Functions:** [`completed_project_count`](#completed_project_count), [`inflation_parts`](#inflation_parts), [`inflation_rate`](#inflation_rate), [`inflation_multiplier`](#inflation_multiplier), [`inflated_money`](#inflated_money), [`inflated_price`](#inflated_price)

## Call Graph

Solid arrows stay in this module, dashed arrows leave it.

```mermaid
flowchart LR
    n_game_politics_projects_inflation_py__inflation_parts(["inflation_parts"])
    n_game_politics_projects_inflation_py__completed_project_count(["completed_project_count"])
    n_game_politics_projects_inflation_py__inflation_rate(["inflation_rate"])
    n_game_politics_projects_inflation_py__inflation_multiplier(["inflation_multiplier"])
    n_game_politics_projects_inflation_py__inflated_money(["inflated_money"])
    n_game_politics_projects_inflation_py__inflated_price(["inflated_price"])
    n_game_politics_projects_operations_py__active_records["operations.active_records"]
    n_game_politics_projects_inflation_py__inflation_parts --> n_game_politics_projects_inflation_py__completed_project_count
    n_game_politics_projects_inflation_py__inflation_rate --> n_game_politics_projects_inflation_py__inflation_parts
    n_game_politics_projects_inflation_py__inflation_multiplier --> n_game_politics_projects_inflation_py__inflation_rate
    n_game_politics_projects_inflation_py__inflated_money --> n_game_politics_projects_inflation_py__inflation_multiplier
    n_game_politics_projects_inflation_py__inflated_price --> n_game_politics_projects_inflation_py__inflated_money
    n_game_politics_projects_inflation_py__completed_project_count -.-> n_game_politics_projects_operations_py__active_records
```

## Functions

<a id="completed_project_count"></a>

### `completed_project_count`

`function` | [game/politics/projects/inflation.py:28](../../game/politics/projects/inflation.py#L28)

```python
def completed_project_count(state: GameState) -> int
```

Число завершённых проектов в провинциях игрока.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `state` | `GameState` |  |  |

**Returns:** `int`

*Calls:* [`active_records`](game.politics.projects.operations.py.md#active_records)

*Called by:* [`inflation_parts`](#inflation_parts)

---

<a id="inflation_parts"></a>

### `inflation_parts`

`function` | [game/politics/projects/inflation.py:36](../../game/politics/projects/inflation.py#L36)

```python
def inflation_parts(state: GameState) -> dict[str, float]
```

Слагаемые инфляции и итоговая доля (0.0 — цены без наценки).

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `state` | `GameState` |  |  |

**Returns:** `dict[str, float]`

*Calls:* [`completed_project_count`](#completed_project_count)

*Called by:* [`inflation_rate`](#inflation_rate)

---

<a id="inflation_rate"></a>

### `inflation_rate`

`function` | [game/politics/projects/inflation.py:60](../../game/politics/projects/inflation.py#L60)

```python
def inflation_rate(state: GameState) -> float
```

Текущая инфляция как доля (0.0 — нулевая, 0.25 — рост цен на 25%).

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `state` | `GameState` |  |  |

**Returns:** `float`

*Calls:* [`inflation_parts`](#inflation_parts)

*Called by:* [`inflation_multiplier`](#inflation_multiplier)

---

<a id="inflation_multiplier"></a>

### `inflation_multiplier`

`function` | [game/politics/projects/inflation.py:66](../../game/politics/projects/inflation.py#L66)

```python
def inflation_multiplier(state: GameState) -> float
```

Множитель золотых цен: ``1.0 + inflation_rate(state)``.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `state` | `GameState` |  |  |

**Returns:** `float`

*Calls:* [`inflation_rate`](#inflation_rate)

*Called by:* [`inflated_money`](#inflated_money)

---

<a id="inflated_money"></a>

### `inflated_money`

`function` | [game/politics/projects/inflation.py:72](../../game/politics/projects/inflation.py#L72)

```python
def inflated_money(state: GameState, base_cost: int) -> int
```

Золотая цена с учётом инфляции, округлённая до целого золота.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `state` | `GameState` |  |  |
| `base_cost` | `int` |  |  |

**Returns:** `int`

*Calls:* [`inflation_multiplier`](#inflation_multiplier)

*Called by:* [`inflated_price`](#inflated_price)

---

<a id="inflated_price"></a>

### `inflated_price`

`function` | [game/politics/projects/inflation.py:80](../../game/politics/projects/inflation.py#L80)

```python
def inflated_price(state: GameState, money: int, mana: int) -> tuple[int, int]
```

Пара ``(золото, мана)``: инфляция затрагивает только золотую часть.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `state` | `GameState` |  |  |
| `money` | `int` |  |  |
| `mana` | `int` |  |  |

**Returns:** `tuple[int, int]`

*Calls:* [`inflated_money`](#inflated_money)

*Called by:* [`project_price`](game.politics.projects.operations.py.md#project_price)

---
