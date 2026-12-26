# `game.politics.laws.consequences`

> Source: [game/politics/laws/consequences.py:1](../../game/politics/laws/consequences.py#L1) | language `py` | coverage 100.0% | [API index](../index.md)

Модель последствий законов: разовые эффекты и сила действия во времени.

Однократные последствия принятия и отмены описываются `[`OneTimeEffects`](#onetimeeffects)`
(деньги, мана, людские ресурсы, поддержка, недовольство, стабильность).
Постоянные эффекты закона умножаются на коэффициент `[`EffectStrength`](#effectstrength)`:
``constant`` — всегда 1.0, ``decaying`` — убывает на `[`step`](#effectstrength-step)` за ход до
`[`floor`](#effectstrength-floor)`, ``growing`` — растёт на `[`step`](#effectstrength-step)` за ход до `[`cap`](#effectstrength-cap)`. Модуль не
зависит от pygame.

## Contents

- **Classes:** [`OneTimeEffects`](#onetimeeffects), [`EffectStrength`](#effectstrength)
- **Functions:** [`parse_one_time_effects`](#parse_one_time_effects), [`parse_effect_strength`](#parse_effect_strength)
- **Constants:** [`ONE_TIME_KEYS`](#one_time_keys), [`STRENGTH_KEYS`](#strength_keys), [`STRENGTH_MODES`](#strength_modes), [`MONEY_BOUNDS`](#money_bounds), [`MANA_BOUNDS`](#mana_bounds), [`STABILITY_BOUNDS`](#stability_bounds), [`SUPPORT_BOUNDS`](#support_bounds), [`MANPOWER_BOUNDS`](#manpower_bounds), [`INITIAL_BOUNDS`](#initial_bounds), [`STEP_BOUNDS`](#step_bounds), [`FLOOR_BOUNDS`](#floor_bounds), [`CAP_BOUNDS`](#cap_bounds)

## Type Diagram

```mermaid
classDiagram
    direction LR
    class OneTimeEffects
    OneTimeEffects : float money
    OneTimeEffects : float mana
    OneTimeEffects : dict[str, int] manpower
    OneTimeEffects : dict[str, float] support_people
    OneTimeEffects : dict[str, float] support_institutions
    OneTimeEffects : dict[str, float] discontent
    OneTimeEffects : float stability
    OneTimeEffects : is_empty()
    OneTimeEffects : to_dict()
    class EffectStrength
    EffectStrength : str mode
    EffectStrength : float initial
    EffectStrength : float step
    EffectStrength : float floor
    EffectStrength : float cap
    EffectStrength : is_constant()
    EffectStrength : multiplier()
    EffectStrength : to_dict()
```

## Call Graph

Solid arrows stay in this module, dashed arrows leave it.

```mermaid
flowchart LR
    n_game_politics_laws_consequences_py__parse_one_time_effects(["parse_one_time_effects"])
    n_game_politics_laws_consequences_py__OneTimeEffects(["OneTimeEffects"])
    n_game_politics_laws_consequences_py__parse_effect_strength(["parse_effect_strength"])
    n_game_politics_laws_consequences_py__EffectStrength(["EffectStrength"])
    n_game_core_validation_py__mapping["validation.mapping"]
    n_game_core_validation_py__number["validation.number"]
    n_game_core_validation_py__require_keys["validation.require_keys"]
    n_game_core_validation_py__text["validation.text"]
    n_game_politics_laws_consequences_py__parse_one_time_effects --> n_game_politics_laws_consequences_py__OneTimeEffects
    n_game_politics_laws_consequences_py__parse_effect_strength --> n_game_politics_laws_consequences_py__EffectStrength
    n_game_politics_laws_consequences_py__parse_one_time_effects -.-> n_game_core_validation_py__mapping
    n_game_politics_laws_consequences_py__parse_one_time_effects -.-> n_game_core_validation_py__number
    n_game_politics_laws_consequences_py__parse_effect_strength -.-> n_game_core_validation_py__mapping
    n_game_politics_laws_consequences_py__parse_effect_strength -.-> n_game_core_validation_py__number
    n_game_politics_laws_consequences_py__parse_effect_strength -.-> n_game_core_validation_py__require_keys
    n_game_politics_laws_consequences_py__parse_effect_strength -.-> n_game_core_validation_py__text
```

## Classes

<a id="onetimeeffects"></a>

### `OneTimeEffects`

`class` `dataclass` | [game/politics/laws/consequences.py:46](../../game/politics/laws/consequences.py#L46)

Decorators: `@dataclass(frozen=True)`

```python
class OneTimeEffects
```

Однократные последствия принятия или отмены закона.

**Attributes**

| Name | Type | Default | Description |
|---|---|---|---|
| [`money`](#onetimeeffects-money) | `float` | `0.0` |  |
| [`mana`](#onetimeeffects-mana) | `float` | `0.0` |  |
| [`manpower`](#onetimeeffects-manpower) | `dict[str, int]` | `field(default_factory=dict)` |  |
| [`support_people`](#onetimeeffects-support_people) | `dict[str, float]` | `field(default_factory=dict)` |  |
| [`support_institutions`](#onetimeeffects-support_institutions) | `dict[str, float]` | `field(default_factory=dict)` |  |
| [`discontent`](#onetimeeffects-discontent) | `dict[str, float]` | `field(default_factory=dict)` |  |
| [`stability`](#onetimeeffects-stability) | `float` | `0.0` |  |

**Members**

| Member | Kind | Summary |
|---|---|---|
| [`is_empty`](#onetimeeffects-is_empty) | method | Нет ли ни одного ненулевого разового эффекта. |
| [`to_dict`](#onetimeeffects-to_dict) | method | Представление разовых эффектов в форме JSON. |

<a id="onetimeeffects-is_empty"></a>

#### `OneTimeEffects.is_empty`

`method` | [game/politics/laws/consequences.py:57](../../game/politics/laws/consequences.py#L57)

```python
def is_empty(self) -> bool
```

Нет ли ни одного ненулевого разового эффекта.

**Returns:** `bool`

*Called by:* [`LawDefinition.has_effects`](game.politics.laws.catalog.py.md#lawdefinition-has_effects)

<a id="onetimeeffects-to_dict"></a>

#### `OneTimeEffects.to_dict`

`method` | [game/politics/laws/consequences.py:70](../../game/politics/laws/consequences.py#L70)

```python
def to_dict(self) -> dict[str, object]
```

Представление разовых эффектов в форме JSON.

**Returns:** `dict[str, object]`

---

<a id="effectstrength"></a>

### `EffectStrength`

`class` `dataclass` | [game/politics/laws/consequences.py:94](../../game/politics/laws/consequences.py#L94)

Decorators: `@dataclass(frozen=True)`

```python
class EffectStrength
```

Режим силы постоянных эффектов закона по ходам действия.

**Attributes**

| Name | Type | Default | Description |
|---|---|---|---|
| [`mode`](#effectstrength-mode) | `str` |  |  |
| [`initial`](#effectstrength-initial) | `float` | `1.0` |  |
| [`step`](#effectstrength-step) | `float` | `0.0` |  |
| [`floor`](#effectstrength-floor) | `float` | `1.0` |  |
| [`cap`](#effectstrength-cap) | `float` | `1.0` |  |

**Members**

| Member | Kind | Summary |
|---|---|---|
| [`is_constant`](#effectstrength-is_constant) | method | Всегда ли множитель равен единице. |
| [`multiplier`](#effectstrength-multiplier) | method | Множитель эффекта на ходе действия `[`turns_active`](game.politics.laws.catalog.py.md#activelaw-turns_active)` (с 1). |
| [`to_dict`](#effectstrength-to_dict) | method | Представление режима силы в форме JSON. |

<a id="effectstrength-is_constant"></a>

#### `EffectStrength.is_constant`

`method` | [game/politics/laws/consequences.py:103](../../game/politics/laws/consequences.py#L103)

```python
def is_constant(self) -> bool
```

Всегда ли множитель равен единице.

**Returns:** `bool`

<a id="effectstrength-multiplier"></a>

#### `EffectStrength.multiplier`

`method` | [game/politics/laws/consequences.py:108](../../game/politics/laws/consequences.py#L108)

```python
def multiplier(self, turns_active: int) -> float
```

Множитель эффекта на ходе действия `[`turns_active`](game.politics.laws.catalog.py.md#activelaw-turns_active)` (с 1).

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `turns_active` | `int` |  |  |

**Returns:** `float`

**Raises**

- `ValueError`: (raised in the body, not documented)

*Called by:* [`LawDefinition.effect_scale`](game.politics.laws.catalog.py.md#lawdefinition-effect_scale)

<a id="effectstrength-to_dict"></a>

#### `EffectStrength.to_dict`

`method` | [game/politics/laws/consequences.py:122](../../game/politics/laws/consequences.py#L122)

```python
def to_dict(self) -> dict[str, object]
```

Представление режима силы в форме JSON.

**Returns:** `dict[str, object]`

---

## Functions

<a id="parse_one_time_effects"></a>

### `parse_one_time_effects`

`function` | [game/politics/laws/consequences.py:184](../../game/politics/laws/consequences.py#L184)

```python
def parse_one_time_effects(raw: Any, where: str) -> OneTimeEffects
```

Строго разбирает блок `[`on_enact`](game.politics.laws.catalog.py.md#lawdefinition-on_enact)` или `[`on_repeal`](game.politics.laws.catalog.py.md#lawdefinition-on_repeal)`.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `raw` | `Any` |  |  |
| `where` | `str` |  |  |

**Returns:** `OneTimeEffects`

*Calls:* [`mapping`](game.core.validation.py.md#mapping), [`number`](game.core.validation.py.md#number), [`OneTimeEffects`](#onetimeeffects)

---

<a id="parse_effect_strength"></a>

### `parse_effect_strength`

`function` | [game/politics/laws/consequences.py:255](../../game/politics/laws/consequences.py#L255)

```python
def parse_effect_strength(raw: Any, where: str) -> EffectStrength
```

Строго разбирает режим силы ``strength`` и его диапазоны.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `raw` | `Any` |  |  |
| `where` | `str` |  |  |

**Returns:** `EffectStrength`

**Raises**

- `ValueError`: (raised in the body, not documented)

*Calls:* [`mapping`](game.core.validation.py.md#mapping), [`number`](game.core.validation.py.md#number), [`require_keys`](game.core.validation.py.md#require_keys), [`text`](game.core.validation.py.md#text), [`EffectStrength`](#effectstrength)

---

## Constants

<a id="one_time_keys"></a>

### `ONE_TIME_KEYS`

`constant` | [game/politics/laws/consequences.py:21](../../game/politics/laws/consequences.py#L21)

```python
ONE_TIME_KEYS
```

---

<a id="strength_keys"></a>

### `STRENGTH_KEYS`

`constant` | [game/politics/laws/consequences.py:32](../../game/politics/laws/consequences.py#L32)

```python
STRENGTH_KEYS = ('mode', 'initial', 'step', 'floor', 'cap')
```

---

<a id="strength_modes"></a>

### `STRENGTH_MODES`

`constant` | [game/politics/laws/consequences.py:33](../../game/politics/laws/consequences.py#L33)

```python
STRENGTH_MODES = ('constant', 'decaying', 'growing')
```

---

<a id="money_bounds"></a>

### `MONEY_BOUNDS`

`constant` | [game/politics/laws/consequences.py:34](../../game/politics/laws/consequences.py#L34)

```python
MONEY_BOUNDS = (-5000.0, 5000.0)
```

---

<a id="mana_bounds"></a>

### `MANA_BOUNDS`

`constant` | [game/politics/laws/consequences.py:35](../../game/politics/laws/consequences.py#L35)

```python
MANA_BOUNDS = (-500.0, 500.0)
```

---

<a id="stability_bounds"></a>

### `STABILITY_BOUNDS`

`constant` | [game/politics/laws/consequences.py:36](../../game/politics/laws/consequences.py#L36)

```python
STABILITY_BOUNDS = (-50.0, 50.0)
```

---

<a id="support_bounds"></a>

### `SUPPORT_BOUNDS`

`constant` | [game/politics/laws/consequences.py:37](../../game/politics/laws/consequences.py#L37)

```python
SUPPORT_BOUNDS = (-100.0, 100.0)
```

---

<a id="manpower_bounds"></a>

### `MANPOWER_BOUNDS`

`constant` | [game/politics/laws/consequences.py:38](../../game/politics/laws/consequences.py#L38)

```python
MANPOWER_BOUNDS = (-100000, 100000)
```

---

<a id="initial_bounds"></a>

### `INITIAL_BOUNDS`

`constant` | [game/politics/laws/consequences.py:39](../../game/politics/laws/consequences.py#L39)

```python
INITIAL_BOUNDS = (0.0, 2.0)
```

---

<a id="step_bounds"></a>

### `STEP_BOUNDS`

`constant` | [game/politics/laws/consequences.py:40](../../game/politics/laws/consequences.py#L40)

```python
STEP_BOUNDS = (-0.5, 0.5)
```

---

<a id="floor_bounds"></a>

### `FLOOR_BOUNDS`

`constant` | [game/politics/laws/consequences.py:41](../../game/politics/laws/consequences.py#L41)

```python
FLOOR_BOUNDS = (0.0, 2.0)
```

---

<a id="cap_bounds"></a>

### `CAP_BOUNDS`

`constant` | [game/politics/laws/consequences.py:42](../../game/politics/laws/consequences.py#L42)

```python
CAP_BOUNDS = (0.0, 3.0)
```

---
