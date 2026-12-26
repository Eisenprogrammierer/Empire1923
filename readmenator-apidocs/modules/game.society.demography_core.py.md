# `game.society.demography_core`

> Source: [game/society/demography_core.py:1](../../game/society/demography_core.py#L1) | language `py` | coverage 100.0% | [API index](../index.md)

Состояние демографии и демографические расчёты Империи.

Выделено из `[`game.society.demography`](game.society.demography.py.md)`: структура состояния, синхронизация
с метриками, ход, рождение/смертность и форматирование показателей.

## Contents

- **Classes:** [`DemographyState`](#demographystate)
- **Functions:** [`gaussian_probabilities`](#gaussian_probabilities), [`average_development`](#average_development), [`literacy_value`](#literacy_value), [`literacy_progress`](#literacy_progress), [`literacy_weights`](#literacy_weights), [`literacy_counts`](#literacy_counts), [`rates_for`](#rates_for), [`initial_state`](#initial_state), [`ensure`](#ensure), [`refresh_population`](#refresh_population), [`tick`](#tick), [`age_totals_after`](#age_totals_after), [`format_value`](#format_value), [`format_percent`](#format_percent), [`format_per_1000`](#format_per_1000), [`format_signed`](#format_signed)

## Call Graph

Solid arrows stay in this module, dashed arrows leave it.

```mermaid
flowchart LR
    n_game_society_demography_core_py__literacy_progress(["literacy_progress"])
    n_game_society_demography_core_py__literacy_value(["literacy_value"])
    n_game_society_demography_core_py__literacy_weights(["literacy_weights"])
    n_game_society_demography_core_py__literacy_counts(["literacy_counts"])
    n_game_society_demography_core_py__initial_state(["initial_state"])
    n_game_society_demography_core_py__DemographyState(["DemographyState"])
    n_game_society_demography_core_py__rates_for(["rates_for"])
    n_game_society_demography_core_py__ensure(["ensure"])
    n_game_society_demography_core_py__refresh_population(["refresh_population"])
    n_game_society_demography_core_py__tick(["tick"])
    n_game_society_demography_core_py__age_totals_after(["age_totals_after"])
    n_game_society_demography_core_py__format_percent(["format_percent"])
    n_game_society_demography_core_py__format_signed(["format_signed"])
    n_game_society_demography_core_py__format_value(["format_value"])
    n_game_society_demography_core_py__DemographyState_from_dict(["DemographyState.from_dict"])
    n_game_core_validation_py__integer["validation.integer"]
    n_game_core_validation_py__mapping["validation.mapping"]
    n_game_core_validation_py__number["validation.number"]
    n_game_core_validation_py__require_keys["validation.require_keys"]
    n_game_core_content_py__render["content.render"]
    n_game_society_demography_core_py__literacy_progress --> n_game_society_demography_core_py__literacy_value
    n_game_society_demography_core_py__literacy_weights --> n_game_society_demography_core_py__literacy_progress
    n_game_society_demography_core_py__literacy_counts --> n_game_society_demography_core_py__literacy_weights
    n_game_society_demography_core_py__initial_state --> n_game_society_demography_core_py__DemographyState
    n_game_society_demography_core_py__initial_state --> n_game_society_demography_core_py__rates_for
    n_game_society_demography_core_py__ensure --> n_game_society_demography_core_py__initial_state
    n_game_society_demography_core_py__ensure --> n_game_society_demography_core_py__literacy_counts
    n_game_society_demography_core_py__ensure --> n_game_society_demography_core_py__rates_for
    n_game_society_demography_core_py__refresh_population --> n_game_society_demography_core_py__ensure
    n_game_society_demography_core_py__refresh_population --> n_game_society_demography_core_py__rates_for
    n_game_society_demography_core_py__tick --> n_game_society_demography_core_py__age_totals_after
    n_game_society_demography_core_py__tick --> n_game_society_demography_core_py__ensure
    n_game_society_demography_core_py__tick --> n_game_society_demography_core_py__format_percent
    n_game_society_demography_core_py__tick --> n_game_society_demography_core_py__format_signed
    n_game_society_demography_core_py__tick --> n_game_society_demography_core_py__format_value
    n_game_society_demography_core_py__tick --> n_game_society_demography_core_py__rates_for
    n_game_society_demography_core_py__tick --> n_game_society_demography_core_py__refresh_population
    n_game_society_demography_core_py__DemographyState_from_dict -.-> n_game_core_validation_py__integer
    n_game_society_demography_core_py__DemographyState_from_dict -.-> n_game_core_validation_py__mapping
    n_game_society_demography_core_py__DemographyState_from_dict -.-> n_game_core_validation_py__number
    n_game_society_demography_core_py__DemographyState_from_dict -.-> n_game_core_validation_py__require_keys
    n_game_society_demography_core_py__tick -.-> n_game_core_content_py__render
    n_game_society_demography_core_py__format_value -.-> n_game_core_content_py__render
    n_game_society_demography_core_py__format_percent -.-> n_game_core_content_py__render
```

## Classes

<a id="demographystate"></a>

### `DemographyState`

`class` `dataclass` | [game/society/demography_core.py:27](../../game/society/demography_core.py#L27)

Decorators: `@dataclass`

```python
class DemographyState
```

Сохраняемое состояние демографии игрока.

**Attributes**

| Name | Type | Default | Description |
|---|---|---|---|
| [`sex_age`](#demographystate-sex_age) | `dict[str, dict[str, int]]` | `field(default_factory=dict)` |  |
| [`intelligence`](#demographystate-intelligence) | `dict[str, int]` | `field(default_factory=dict)` |  |
| [`strength`](#demographystate-strength) | `dict[str, int]` | `field(default_factory=dict)` |  |
| [`literacy_levels`](#demographystate-literacy_levels) | `dict[str, int]` | `field(default_factory=dict)` |  |
| [`readiness_levels`](#demographystate-readiness_levels) | `dict[str, int]` | `field(default_factory=dict)` |  |
| [`literacy`](#demographystate-literacy) | `float` | `0.0` |  |
| [`students`](#demographystate-students) | `int` | `0` |  |
| [`athletes`](#demographystate-athletes) | `int` | `0` |  |
| [`births`](#demographystate-births) | `int` | `0` |  |
| [`deaths`](#demographystate-deaths) | `int` | `0` |  |
| [`natural_growth`](#demographystate-natural_growth) | `int` | `0` |  |
| [`study`](#demographystate-study) | `float` | `1.0` |  |
| [`sport`](#demographystate-sport) | `float` | `1.0` |  |
| [`birth_rate`](#demographystate-birth_rate) | `float` | `0.0` |  |
| [`death_rate`](#demographystate-death_rate) | `float` | `0.0` |  |
| [`disabled_share`](#demographystate-disabled_share) | `float` | `0.0` |  |
| [`unfit_share`](#demographystate-unfit_share) | `float` | `0.0` |  |
| [`unfit`](#demographystate-unfit) | `int` | `0` |  |
| [`fit_for_service`](#demographystate-fit_for_service) | `int` | `0` |  |
| [`fit_share`](#demographystate-fit_share) | `float` | `0.0` |  |
| [`conscription_age`](#demographystate-conscription_age) | `int` | `CATALOG.service.base_min_age` |  |

**Members**

| Member | Kind | Summary |
|---|---|---|
| [`total`](#demographystate-total) | property | Численность населения по половозрастным группам. |
| [`to_dict`](#demographystate-to_dict) | method | Представление для сохранения. |
| [`from_dict`](#demographystate-from_dict) | classmethod | Строгий разбор демографии из сохранения. |

<a id="demographystate-total"></a>

#### `DemographyState.total`

`property` | [game/society/demography_core.py:53](../../game/society/demography_core.py#L53)

Decorators: `@property`

```python
def total(self) -> int
```

Численность населения по половозрастным группам.

**Returns:** `int`

<a id="demographystate-to_dict"></a>

#### `DemographyState.to_dict`

`method` | [game/society/demography_core.py:60](../../game/society/demography_core.py#L60)

```python
def to_dict(self) -> dict[str, Any]
```

Представление для сохранения.

**Returns:** `dict[str, Any]`

<a id="demographystate-from_dict"></a>

#### `DemographyState.from_dict`

`classmethod` | [game/society/demography_core.py:106](../../game/society/demography_core.py#L106)

Decorators: `@classmethod`

```python
def from_dict(cls, raw: Any, total: int | None = None) -> DemographyState
```

Строгий разбор демографии из сохранения.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `raw` | `Any` |  |  |
| `total` | `int \| None` | `None` |  |

**Returns:** `DemographyState`

**Raises**

- `ValueError`: (raised in the body, not documented)

*Calls:* [`integer`](game.core.validation.py.md#integer), [`mapping`](game.core.validation.py.md#mapping), [`number`](game.core.validation.py.md#number), [`require_keys`](game.core.validation.py.md#require_keys)

*Called by:* [`validate_state_data`](game.society.demography_profile.py.md#validate_state_data)

---

## Functions

<a id="gaussian_probabilities"></a>

### `gaussian_probabilities`

`function` | [game/society/demography_core.py:310](../../game/society/demography_core.py#L310)

```python
def gaussian_probabilities(rules: QualityRules) -> dict[str, float]
```

Вероятности категорий качества по гауссовым порогам.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `rules` | `QualityRules` |  |  |

**Returns:** `dict[str, float]`

*Called by:* [`sample_profile`](game.society.demography_profile.py.md#sample_profile)

---

<a id="average_development"></a>

### `average_development`

`function` | [game/society/demography_core.py:436](../../game/society/demography_core.py#L436)

```python
def average_development(state: GameState) -> float
```

Средний уровень развития провинций с поправкой законов.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `state` | `GameState` |  |  |

**Returns:** `float`

*Called by:* [`build_context`](game.society.demography_profile.py.md#build_context), [`summary`](game.society.demography_profile.py.md#summary)

---

<a id="literacy_value"></a>

### `literacy_value`

`function` | [game/society/demography_core.py:460](../../game/society/demography_core.py#L460)

```python
def literacy_value(state: GameState) -> float
```

Расчётная грамотность от образования, развития и проектов.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `state` | `GameState` |  |  |

**Returns:** `float`

*Called by:* [`literacy_progress`](#literacy_progress)

---

<a id="literacy_progress"></a>

### `literacy_progress`

`function` | [game/society/demography_core.py:477](../../game/society/demography_core.py#L477)

```python
def literacy_progress(state: GameState) -> float
```

Прогресс грамотности 0..1 относительно базы и максимума из JSON.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `state` | `GameState` |  |  |

**Returns:** `float`

*Calls:* [`literacy_value`](#literacy_value)

*Called by:* [`literacy_weights`](#literacy_weights)

---

<a id="literacy_weights"></a>

### `literacy_weights`

`function` | [game/society/demography_core.py:487](../../game/society/demography_core.py#L487)

```python
def literacy_weights(state: GameState) -> dict[str, float]
```

Веса семи категорий грамотности с учётом прогресса образования.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `state` | `GameState` |  |  |

**Returns:** `dict[str, float]`

*Calls:* [`literacy_progress`](#literacy_progress)

*Called by:* [`literacy_counts`](#literacy_counts)

---

<a id="literacy_counts"></a>

### `literacy_counts`

`function` | [game/society/demography_core.py:498](../../game/society/demography_core.py#L498)

```python
def literacy_counts(state: GameState, total: int) -> dict[str, int]
```

Детерминированное распределение категорий грамотности по населению.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `state` | `GameState` |  |  |
| `total` | `int` |  |  |

**Returns:** `dict[str, int]`

*Calls:* [`literacy_weights`](#literacy_weights)

*Called by:* [`ensure`](#ensure)

---

<a id="rates_for"></a>

### `rates_for`

`function` | [game/society/demography_core.py:506](../../game/society/demography_core.py#L506)

```python
def rates_for(state: GameState) -> tuple[float, float]
```

Расчётные коэффициенты рождаемости и смертности за ход.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `state` | `GameState` |  |  |

**Returns:** `tuple[float, float]`

*Called by:* [`ensure`](#ensure), [`initial_state`](#initial_state), [`refresh_population`](#refresh_population), [`tick`](#tick)

---

<a id="initial_state"></a>

### `initial_state`

`function` | [game/society/demography_core.py:613](../../game/society/demography_core.py#L613)

```python
def initial_state(state: GameState) -> DemographyState
```

Строит начальную демографию по общей численности подданных.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `state` | `GameState` |  |  |

**Returns:** `DemographyState`

*Calls:* [`DemographyState`](#demographystate), [`rates_for`](#rates_for)

*Called by:* [`ensure`](#ensure), [`initial_state_from_total`](game.society.demography_profile.py.md#initial_state_from_total)

---

<a id="ensure"></a>

### `ensure`

`function` | [game/society/demography_core.py:728](../../game/society/demography_core.py#L728)

```python
def ensure(state: GameState) -> None
```

Приводит демографию в состояние, совместимое с конфигом и метриками.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `state` | `GameState` |  |  |

*Calls:* [`initial_state`](#initial_state), [`literacy_counts`](#literacy_counts), [`rates_for`](#rates_for)

*Called by:* [`refresh_population`](#refresh_population), [`tick`](#tick)

---

<a id="refresh_population"></a>

### `refresh_population`

`function` | [game/society/demography_core.py:793](../../game/society/demography_core.py#L793)

```python
def refresh_population(state: GameState) -> None
```

Синхронизирует демографию с текущей численностью подданных.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `state` | `GameState` |  |  |

*Calls:* [`ensure`](#ensure), [`rates_for`](#rates_for)

*Called by:* [`tick`](#tick), [`build_context`](game.society.demography_profile.py.md#build_context), [`sample_profile`](game.society.demography_profile.py.md#sample_profile), [`summary`](game.society.demography_profile.py.md#summary)

---

<a id="tick"></a>

### `tick`

`function` | [game/society/demography_core.py:839](../../game/society/demography_core.py#L839)

```python
def tick(state: GameState) -> list[str]
```

Проводит демографический ход и возвращает события для доклада.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `state` | `GameState` |  |  |

**Returns:** `list[str]`

*Calls:* [`render`](game.core.content.py.md#render), [`age_totals_after`](#age_totals_after), [`ensure`](#ensure), [`format_percent`](#format_percent), [`format_signed`](#format_signed), [`format_value`](#format_value), [`rates_for`](#rates_for), [`refresh_population`](#refresh_population)

---

<a id="age_totals_after"></a>

### `age_totals_after`

`function` | [game/society/demography_core.py:933](../../game/society/demography_core.py#L933)

```python
def age_totals_after(demo: DemographyState, age: str) -> int
```

Численность возрастной группы во всех полах.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `demo` | `DemographyState` |  |  |
| `age` | `str` |  |  |

**Returns:** `int`

*Called by:* [`tick`](#tick), [`build_context`](game.society.demography_profile.py.md#build_context)

---

<a id="format_value"></a>

### `format_value`

`function` | [game/society/demography_core.py:965](../../game/society/demography_core.py#L965)

```python
def format_value(value: int, template: str) -> str
```

Подставляет целое число в шаблон формата.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `value` | `int` |  |  |
| `template` | `str` |  |  |

**Returns:** `str`

*Calls:* [`render`](game.core.content.py.md#render)

*Called by:* [`tick`](#tick), [`build_context`](game.society.demography_profile.py.md#build_context)

---

<a id="format_percent"></a>

### `format_percent`

`function` | [game/society/demography_core.py:972](../../game/society/demography_core.py#L972)

```python
def format_percent(ratio: float, template: str) -> str
```

Переводит долю 0..1 в проценты для шаблона.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `ratio` | `float` |  |  |
| `template` | `str` |  |  |

**Returns:** `str`

*Calls:* [`render`](game.core.content.py.md#render)

*Called by:* [`tick`](#tick), [`build_context`](game.society.demography_profile.py.md#build_context)

---

<a id="format_per_1000"></a>

### `format_per_1000`

`function` | [game/society/demography_core.py:980](../../game/society/demography_core.py#L980)

```python
def format_per_1000(rate: float, template: str) -> str
```

Коэффициент за ход в пересчёте на 1000 человек.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `rate` | `float` |  |  |
| `template` | `str` |  |  |

**Returns:** `str`

*Calls:* [`render`](game.core.content.py.md#render)

*Called by:* [`build_context`](game.society.demography_profile.py.md#build_context)

---

<a id="format_signed"></a>

### `format_signed`

`function` | [game/society/demography_core.py:988](../../game/society/demography_core.py#L988)

```python
def format_signed(value: int, formats: Mapping[str, str]) -> str
```

Естественное движение со знаком и пробелами между разрядами.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `value` | `int` |  |  |
| `formats` | `Mapping[str, str]` |  |  |

**Returns:** `str`

*Calls:* [`render`](game.core.content.py.md#render)

*Called by:* [`tick`](#tick), [`build_context`](game.society.demography_profile.py.md#build_context)

---
