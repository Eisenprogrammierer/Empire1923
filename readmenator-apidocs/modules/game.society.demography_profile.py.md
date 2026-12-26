# `game.society.demography_profile`

> Source: [game/society/demography_profile.py:1](../../game/society/demography_profile.py#L1) | language `py` | coverage 100.0% | [API index](../index.md)

Контекст, сводка и половозрастной профиль демографии Империи.

Выделено из `[`game.society.demography`](game.society.demography.py.md)`: строковые показатели для экранов,
числовая сводка, доли и выбор профиля бойца.

## Contents

- **Functions:** [`build_context`](#build_context), [`summary`](#summary), [`default_shares`](#default_shares), [`shares_order`](#shares_order), [`normalize_shares`](#normalize_shares), [`cycle_preset`](#cycle_preset), [`quota_counts`](#quota_counts), [`sample_profile`](#sample_profile), [`quality_multiplier`](#quality_multiplier), [`validate_state_data`](#validate_state_data), [`initial_state_from_total`](#initial_state_from_total)

## Call Graph

Solid arrows stay in this module, dashed arrows leave it.

```mermaid
flowchart LR
    n_game_society_demography_profile_py__normalize_shares(["normalize_shares"])
    n_game_society_demography_profile_py__default_shares(["default_shares"])
    n_game_society_demography_profile_py__shares_order(["shares_order"])
    n_game_society_demography_profile_py__cycle_preset(["cycle_preset"])
    n_game_society_demography_profile_py__quota_counts(["quota_counts"])
    n_game_society_demography_profile_py__build_context(["build_context"])
    n_game_core_content_py__render["content.render"]
    n_game_society_demography_core_py__age_totals_after["demography_core.age_totals_after"]
    n_game_society_demography_core_py__average_development["demography_core.average_development"]
    n_game_society_demography_core_py__format_per_1000["demography_core.format_per_1000"]
    n_game_society_demography_core_py__format_percent["demography_core.format_percent"]
    n_game_society_demography_core_py__format_signed["demography_core.format_signed"]
    n_game_society_demography_core_py__format_value["demography_core.format_value"]
    n_game_society_demography_core_py__refresh_population["demography_core.refresh_population"]
    n_game_society_demography_profile_py__summary(["summary"])
    n_game_society_demography_profile_py__sample_profile(["sample_profile"])
    n_game_society_demography_core_py__gaussian_probabilities["demography_core.gaussian_probabilities"]
    n_game_society_demography_profile_py__validate_state_data(["validate_state_data"])
    n_game_society_demography_core_py__DemographyState_from_dict["demography_core.DemographyState.from_dict"]
    n_game_society_demography_profile_py__initial_state_from_total(["initial_state_from_total"])
    n_game_society_demography_core_py__initial_state["demography_core.initial_state"]
    n_game_society_demography_profile_py__normalize_shares --> n_game_society_demography_profile_py__default_shares
    n_game_society_demography_profile_py__normalize_shares --> n_game_society_demography_profile_py__shares_order
    n_game_society_demography_profile_py__cycle_preset --> n_game_society_demography_profile_py__normalize_shares
    n_game_society_demography_profile_py__quota_counts --> n_game_society_demography_profile_py__shares_order
    n_game_society_demography_profile_py__build_context -.-> n_game_core_content_py__render
    n_game_society_demography_profile_py__build_context -.-> n_game_society_demography_core_py__age_totals_after
    n_game_society_demography_profile_py__build_context -.-> n_game_society_demography_core_py__average_development
    n_game_society_demography_profile_py__build_context -.-> n_game_society_demography_core_py__format_per_1000
    n_game_society_demography_profile_py__build_context -.-> n_game_society_demography_core_py__format_percent
    n_game_society_demography_profile_py__build_context -.-> n_game_society_demography_core_py__format_signed
    n_game_society_demography_profile_py__build_context -.-> n_game_society_demography_core_py__format_value
    n_game_society_demography_profile_py__build_context -.-> n_game_society_demography_core_py__refresh_population
    n_game_society_demography_profile_py__summary -.-> n_game_society_demography_core_py__average_development
    n_game_society_demography_profile_py__summary -.-> n_game_society_demography_core_py__refresh_population
    n_game_society_demography_profile_py__sample_profile -.-> n_game_society_demography_core_py__gaussian_probabilities
    n_game_society_demography_profile_py__sample_profile -.-> n_game_society_demography_core_py__refresh_population
    n_game_society_demography_profile_py__validate_state_data -.-> n_game_society_demography_core_py__DemographyState_from_dict
    n_game_society_demography_profile_py__initial_state_from_total -.-> n_game_society_demography_core_py__initial_state
```

## Functions

<a id="build_context"></a>

### `build_context`

`function` | [game/society/demography_profile.py:36](../../game/society/demography_profile.py#L36)

```python
def build_context(state: GameState) -> dict[str, str]
```

Строковые показатели демографии, образования и спорта для шаблонов.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `state` | `GameState` |  |  |

**Returns:** `dict[str, str]`

*Calls:* [`render`](game.core.content.py.md#render), [`age_totals_after`](game.society.demography_core.py.md#age_totals_after), [`average_development`](game.society.demography_core.py.md#average_development), [`format_per_1000`](game.society.demography_core.py.md#format_per_1000), [`format_percent`](game.society.demography_core.py.md#format_percent), [`format_signed`](game.society.demography_core.py.md#format_signed), [`format_value`](game.society.demography_core.py.md#format_value), [`refresh_population`](game.society.demography_core.py.md#refresh_population)

---

<a id="summary"></a>

### `summary`

`function` | [game/society/demography_profile.py:136](../../game/society/demography_profile.py#L136)

```python
def summary(state: GameState) -> dict[str, Any]
```

Числовые показатели для тестов, экранов и военного конструктора.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `state` | `GameState` |  |  |

**Returns:** `dict[str, Any]`

*Calls:* [`average_development`](game.society.demography_core.py.md#average_development), [`refresh_population`](game.society.demography_core.py.md#refresh_population)

---

<a id="default_shares"></a>

### `default_shares`

`function` | [game/society/demography_profile.py:179](../../game/society/demography_profile.py#L179)

```python
def default_shares(kind: str) -> dict[str, int]
```

Начальные доли пола или возраста из первого пресета JSON.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `kind` | `str` |  |  |

**Returns:** `dict[str, int]`

*Called by:* [`normalize_shares`](#normalize_shares)

---

<a id="shares_order"></a>

### `shares_order`

`function` | [game/society/demography_profile.py:189](../../game/society/demography_profile.py#L189)

```python
def shares_order(kind: str) -> tuple[str, ...]
```

Порядок ключей долей для пола или возраста.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `kind` | `str` |  |  |

**Returns:** `tuple[str, ...]`

*Called by:* [`normalize_shares`](#normalize_shares), [`quota_counts`](#quota_counts)

---

<a id="normalize_shares"></a>

### `normalize_shares`

`function` | [game/society/demography_profile.py:196](../../game/society/demography_profile.py#L196)

```python
def normalize_shares(raw: Mapping[str, Any] | None, kind: str) -> dict[str, int]
```

Проверяет и нормализует доли пола или возраста (сумма 100).

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `raw` | `Mapping[str, Any] \| None` |  |  |
| `kind` | `str` |  |  |

**Returns:** `dict[str, int]`

**Raises**

- `ValueError`: (raised in the body, not documented)

*Calls:* [`default_shares`](#default_shares), [`shares_order`](#shares_order)

*Called by:* [`cycle_preset`](#cycle_preset)

---

<a id="cycle_preset"></a>

### `cycle_preset`

`function` | [game/society/demography_profile.py:223](../../game/society/demography_profile.py#L223)

```python
def cycle_preset(current: Mapping[str, Any] | None, kind: str) -> dict[str, int]
```

Следующий пресет долей по кругу (для кнопок конструктора).

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `current` | `Mapping[str, Any] \| None` |  |  |
| `kind` | `str` |  |  |

**Returns:** `dict[str, int]`

*Calls:* [`normalize_shares`](#normalize_shares)

---

<a id="quota_counts"></a>

### `quota_counts`

`function` | [game/society/demography_profile.py:243](../../game/society/demography_profile.py#L243)

```python
def quota_counts(total: int, shares: Mapping[str, int], kind: str) -> dict[str, int]
```

Сколько бойцов каждой категории требуется при заданных долях.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `total` | `int` |  |  |
| `shares` | `Mapping[str, int]` |  |  |
| `kind` | `str` |  |  |

**Returns:** `dict[str, int]`

*Calls:* [`shares_order`](#shares_order)

---

<a id="sample_profile"></a>

### `sample_profile`

`function` | [game/society/demography_profile.py:250](../../game/society/demography_profile.py#L250)

```python
def sample_profile(state: GameState, *, sex: str | None = None, age_group: str | None = None, intelligence: str | None = None, strength: str | None = None) -> dict[str, str]
```

Подбирает пол, возраст и способности нового бойца по населению.

Явно переданные значения проверяются; иначе используется
детерминированная выборка по долям военнообязанных и гауссовым
распределениям (счётчик берётся из числа уже существующих экземпляров).

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `state` | `GameState` |  |  |
| `sex` | `str \| None` | `None` |  |
| `age_group` | `str \| None` | `None` |  |
| `intelligence` | `str \| None` | `None` |  |
| `strength` | `str \| None` | `None` |  |

**Returns:** `dict[str, str]`

**Raises**

- `ValueError`: (raised in the body, not documented)

*Calls:* [`gaussian_probabilities`](game.society.demography_core.py.md#gaussian_probabilities), [`refresh_population`](game.society.demography_core.py.md#refresh_population)

---

<a id="quality_multiplier"></a>

### `quality_multiplier`

`function` | [game/society/demography_profile.py:357](../../game/society/demography_profile.py#L357)

```python
def quality_multiplier(kind: str, key: str) -> float
```

Множитель способности (ума или силы) по категории.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `kind` | `str` |  |  |
| `key` | `str` |  |  |

**Returns:** `float`

---

<a id="validate_state_data"></a>

### `validate_state_data`

`function` | [game/society/demography_profile.py:364](../../game/society/demography_profile.py#L364)

```python
def validate_state_data(raw: Any, total: int | None = None) -> DemographyState
```

Вход для строгого разбора раздела сохранения.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `raw` | `Any` |  |  |
| `total` | `int \| None` | `None` |  |

**Returns:** `DemographyState`

*Calls:* [`DemographyState.from_dict`](game.society.demography_core.py.md#demographystate-from_dict)

---

<a id="initial_state_from_total"></a>

### `initial_state_from_total`

`function` | [game/society/demography_profile.py:370](../../game/society/demography_profile.py#L370)

```python
def initial_state_from_total(total: int) -> DemographyState
```

Начальная демография по численности (для старых сейвов без раздела).

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `total` | `int` |  |  |

**Returns:** `DemographyState`

*Calls:* [`initial_state`](game.society.demography_core.py.md#initial_state)

---
