# `game.politics.factions.coup`

> Source: [game/politics/factions/coup.py:1](../../game/politics/factions/coup.py#L1) | language `py` | coverage 100.0% | [API index](../index.md)

Переворот фракций: вероятность, детерминированный бросок и состояние.

Формула вероятности берёт параметры из ``politics.json → coup.probability``:
недовольство фракции, нормированное финансирование ведомства
`[`funding_key`](game.politics.factions.catalog.py.md#coupprobabilityrules-funding_key)` в диапазоне ``funding_min..funding_max`` и взвешенную
поддержку слоёв по `[`other_support_weights`](game.politics.factions.catalog.py.md#couprules-other_support_weights)`. Результат ограничивается
``min..max``. Бросок вычисляется детерминированно из хода и фракции и
сохраняется вместе с попыткой, чтобы загрузка сейва не меняла исход.

Модуль не зависит от pygame и от `[`game.politics.actions`](game.politics.actions.py.md)`.

## Contents

- **Classes:** [`CoupAttempt`](#coupattempt)
- **Functions:** [`coup_threshold`](#coup_threshold), [`clamp_probability`](#clamp_probability), [`coup_probability`](#coup_probability), [`coup_roll`](#coup_roll), [`serialize_coup_state`](#serialize_coup_state), [`validate_coup_state`](#validate_coup_state)

## Call Graph

Solid arrows stay in this module, dashed arrows leave it.

```mermaid
flowchart LR
    n_game_politics_factions_coup_py__coup_probability(["coup_probability"])
    n_game_politics_factions_coup_py__clamp_probability(["clamp_probability"])
    n_game_politics_factions_coup_py__validate_coup_state(["validate_coup_state"])
    n_game_core_validation_py__mapping["validation.mapping"]
    n_game_core_validation_py__number["validation.number"]
    n_game_core_validation_py__text["validation.text"]
    n_game_politics_factions_coup_py__coup_probability --> n_game_politics_factions_coup_py__clamp_probability
    n_game_politics_factions_coup_py__validate_coup_state -.-> n_game_core_validation_py__mapping
    n_game_politics_factions_coup_py__validate_coup_state -.-> n_game_core_validation_py__number
    n_game_politics_factions_coup_py__validate_coup_state -.-> n_game_core_validation_py__text
```

## Classes

<a id="coupattempt"></a>

### `CoupAttempt`

`class` `dataclass` | [game/politics/factions/coup.py:41](../../game/politics/factions/coup.py#L41)

Decorators: `@dataclass(frozen=True)`

```python
class CoupAttempt
```

Сохранённая попытка переворота: фракция, шанс, бросок и исход.

**Attributes**

| Name | Type | Default | Description |
|---|---|---|---|
| [`faction`](#coupattempt-faction) | `str` |  |  |
| [`turn`](#coupattempt-turn) | `int` |  |  |
| [`chance`](#coupattempt-chance) | `float` |  |  |
| [`roll`](#coupattempt-roll) | `float` |  |  |
| [`success`](#coupattempt-success) | `bool` |  |  |

---

## Functions

<a id="coup_threshold"></a>

### `coup_threshold`

`function` | [game/politics/factions/coup.py:51](../../game/politics/factions/coup.py#L51)

```python
def coup_threshold(rules: CoupRules) -> float
```

Порог недовольства, при котором начинается переворот.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `rules` | `CoupRules` |  |  |

**Returns:** `float`

---

<a id="clamp_probability"></a>

### `clamp_probability`

`function` | [game/politics/factions/coup.py:66](../../game/politics/factions/coup.py#L66)

```python
def clamp_probability(value: float, rules: CoupProbabilityRules) -> float
```

Ограничивает вероятность диапазоном ``min..max`` из JSON.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `value` | `float` |  |  |
| `rules` | `CoupProbabilityRules` |  |  |

**Returns:** `float`

*Called by:* [`coup_probability`](#coup_probability)

---

<a id="coup_probability"></a>

### `coup_probability`

`function` | [game/politics/factions/coup.py:74](../../game/politics/factions/coup.py#L74)

```python
def coup_probability(rules: CoupRules, factions: FactionRules, support_rules: Any, *, discontent: float, funding_level: object, support_people: Mapping[str, float]) -> float
```

Вероятность успеха переворота по формуле из ``politics.json``.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `rules` | `CoupRules` |  |  |
| `factions` | `FactionRules` |  |  |
| `support_rules` | `Any` |  |  |
| `discontent` | `float` |  |  |
| `funding_level` | `object` |  |  |
| `support_people` | `Mapping[str, float]` |  |  |

**Returns:** `float`

*Calls:* [`clamp_probability`](#clamp_probability)

*Called by:* [`GameStateFactionsMixin.coup_probability_for`](game.politics.factions.state.py.md#gamestatefactionsmixin-coup_probability_for)

---

<a id="coup_roll"></a>

### `coup_roll`

`function` | [game/politics/factions/coup.py:117](../../game/politics/factions/coup.py#L117)

```python
def coup_roll(faction: str, turn: int) -> float
```

Детерминированный бросок ``0..0.999999`` из фракции и хода.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `faction` | `str` |  |  |
| `turn` | `int` |  |  |

**Returns:** `float`

*Called by:* [`GameStateFactionsMixin.resolve_coup_if_due`](game.politics.factions.state.py.md#gamestatefactionsmixin-resolve_coup_if_due)

---

<a id="serialize_coup_state"></a>

### `serialize_coup_state`

`function` | [game/politics/factions/coup.py:127](../../game/politics/factions/coup.py#L127)

```python
def serialize_coup_state(attempted_factions: list[str], last_attempt: CoupAttempt | None, rule_effects: Mapping[str, float]) -> dict[str, object]
```

Собирает раздел `[`coup`](game.politics.actions.py.md#politicscatalog-coup)` для JSON-сохранения.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `attempted_factions` | `list[str]` |  |  |
| `last_attempt` | `CoupAttempt \| None` |  |  |
| `rule_effects` | `Mapping[str, float]` |  |  |

**Returns:** `dict[str, object]`

*Called by:* [`GameStateSerialization.to_dict`](game.campaign.state.serialization.py.md#gamestateserialization-to_dict)

---

<a id="validate_coup_state"></a>

### `validate_coup_state`

`function` | [game/politics/factions/coup.py:210](../../game/politics/factions/coup.py#L210)

```python
def validate_coup_state(raw: object, rules: CoupRules, factions: FactionRules, current_turn: int | None = None) -> tuple[list[str], CoupAttempt | None, dict[str, float]]
```

Строго проверяет раздел `[`coup`](game.politics.actions.py.md#politicscatalog-coup)` из сохранения.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `raw` | `object` |  |  |
| `rules` | `CoupRules` |  |  |
| `factions` | `FactionRules` |  |  |
| `current_turn` | `int \| None` | `None` |  |

**Returns:** `tuple[list[str], CoupAttempt | None, dict[str, float]]`

**Raises**

- `ValueError`: (raised in the body, not documented)

*Calls:* [`mapping`](game.core.validation.py.md#mapping), [`number`](game.core.validation.py.md#number), [`text`](game.core.validation.py.md#text)

*Called by:* [`GameStateSerialization.from_dict`](game.campaign.state.serialization.py.md#gamestateserialization-from_dict)

---
