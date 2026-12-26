# `game.society.demography_catalog`

> Source: [game/society/demography_catalog.py:1](../../game/society/demography_catalog.py#L1) | language `py` | coverage 100.0% | [API index](../index.md)

Примитивная демография Империи: пол, возраст, ум, сила, учёба и спорт.

Все пороги, доли, коэффициенты и тексты задаются в ``configs/demography.json``
(с упакованным снимком ``game/defaults/demography.json``). Модуль не зависит
от pygame: он только разбирает конфиг, ведёт отдельное состояние демографии
в `[`GameState`](game.campaign.state.__init__.py.md#gamestate)` и возвращает показатели для экранов и ведомств.

## Contents

- **Classes:** [`AgeGroupRules`](#agegrouprules), [`SexRules`](#sexrules), [`GaussianRules`](#gaussianrules), [`QualityRules`](#qualityrules), [`DemographicRules`](#demographicrules), [`EducationRules`](#educationrules), [`LiteracyRules`](#literacyrules), [`ServiceRules`](#servicerules), [`CompositionRules`](#compositionrules), [`DemographyCatalog`](#demographycatalog)
- **Constants:** [`DEFAULT_DEMOGRAPHY_DATA`](#default_demography_data), [`CATALOG`](#catalog)

## Type Diagram

```mermaid
classDiagram
    direction LR
    class AgeGroupRules
    AgeGroupRules : tuple[str, ] order
    AgeGroupRules : dict[str, str] labels
    AgeGroupRules : dict[str, str] short_labels
    AgeGroupRules : dict[str, int] min_age
    AgeGroupRules : dict[str, float] shares
    AgeGroupRules : tuple[str, ] military_allowed
    AgeGroupRules : dict[str, float] transition_per_turn
    AgeGroupRules : dict[str, float] mortality_weights
    class SexRules
    SexRules : tuple[str, ] order
    SexRules : dict[str, str] labels
    SexRules : dict[str, float] shares
    SexRules : dict[str, float] birth_shares
    class GaussianRules
    GaussianRules : float mean
    GaussianRules : float sigma
    GaussianRules : tuple[float, ] thresholds
    class QualityRules
    QualityRules : tuple[str, ] order
    QualityRules : dict[str, str] labels
    QualityRules : dict[str, str] descriptions
    QualityRules : GaussianRules gaussian
    QualityRules : dict[str, float] multipliers
    class DemographicRules
    DemographicRules : float base_birth_rate
    DemographicRules : float base_death_rate
    DemographicRules : float birth_rate_per_welfare_level
    DemographicRules : float birth_rate_per_education_level
    DemographicRules : float birth_rate_per_development
    DemographicRules : float death_rate_reduction_per_healthcare_level
    DemographicRules : float death_rate_reduction_per_welfare_level
    DemographicRules : float death_rate_reduction_per_education_level
    DemographicRules : float death_rate_reduction_per_development
    DemographicRules : float development_base
    DemographicRules : float min_birth_rate
    DemographicRules : float min_death_rate
    class EducationRules
    EducationRules : float base_literacy
    EducationRules : float max_literacy
    EducationRules : float literacy_gain_base
    EducationRules : float literacy_gain_per_level
    EducationRules : float literacy_per_education_level
    EducationRules : float literacy_per_development
    EducationRules : float children_student_share
    EducationRules : float young_student_share
    EducationRules : float student_share_per_education_level
    EducationRules : float study_base
    EducationRules : float study_per_education_level
    EducationRules : float athletes_base_share
    EducationRules : float athletes_share_per_education_level
    EducationRules : float athletes_share_per_healthcare_level
    EducationRules : float sport_base
    EducationRules : float sport_per_education_level
    EducationRules : float sport_per_healthcare_level
    class LiteracyRules
    LiteracyRules : tuple[str, ] order
    LiteracyRules : dict[str, str] labels
    LiteracyRules : dict[str, str] descriptions
    LiteracyRules : dict[str, float] weights
    LiteracyRules : dict[str, float] progress_gain
    class ServiceRules
    ServiceRules : int base_min_age
    ServiceRules : int min_age_limit
    ServiceRules : int max_age_limit
    ServiceRules : str disabled_category
    ServiceRules : str unfit_intelligence_category
    class CompositionRules
    CompositionRules : tuple[str, ] age_order
    CompositionRules : tuple[str, ] sex_order
    CompositionRules : int step
    CompositionRules : int step_min
    CompositionRules : int step_max
    CompositionRules : tuple[dict[str, int], ] sex_presets
    CompositionRules : tuple[dict[str, int], ] age_presets
    class DemographyCatalog
    DemographyCatalog : AgeGroupRules age_groups
    DemographyCatalog : SexRules sexes
    DemographyCatalog : QualityRules intelligence
    DemographyCatalog : QualityRules strength
    DemographyCatalog : DemographicRules demography
    DemographyCatalog : EducationRules education
    DemographyCatalog : LiteracyRules literacy
    DemographyCatalog : ServiceRules service
    DemographyCatalog : CompositionRules composition
    DemographyCatalog : dict[str, str] formats
    DemographyCatalog : dict[str, str] messages
    DemographyCatalog : dict[str, str] screen
```

## Classes

<a id="agegrouprules"></a>

### `AgeGroupRules`

`class` `dataclass` | [game/society/demography_catalog.py:68](../../game/society/demography_catalog.py#L68)

Decorators: `@dataclass(frozen=True)`

```python
class AgeGroupRules
```

Возрастные группы и их доли в населении.

**Attributes**

| Name | Type | Default | Description |
|---|---|---|---|
| [`order`](#agegrouprules-order) | `tuple[str, ...]` |  |  |
| [`labels`](#agegrouprules-labels) | `dict[str, str]` |  |  |
| [`short_labels`](#agegrouprules-short_labels) | `dict[str, str]` |  |  |
| [`min_age`](#agegrouprules-min_age) | `dict[str, int]` |  |  |
| [`shares`](#agegrouprules-shares) | `dict[str, float]` |  |  |
| [`military_allowed`](#agegrouprules-military_allowed) | `tuple[str, ...]` |  |  |
| [`transition_per_turn`](#agegrouprules-transition_per_turn) | `dict[str, float]` |  |  |
| [`mortality_weights`](#agegrouprules-mortality_weights) | `dict[str, float]` |  |  |

---

<a id="sexrules"></a>

### `SexRules`

`class` `dataclass` | [game/society/demography_catalog.py:82](../../game/society/demography_catalog.py#L82)

Decorators: `@dataclass(frozen=True)`

```python
class SexRules
```

Пол и распределение рождений по полу.

**Attributes**

| Name | Type | Default | Description |
|---|---|---|---|
| [`order`](#sexrules-order) | `tuple[str, ...]` |  |  |
| [`labels`](#sexrules-labels) | `dict[str, str]` |  |  |
| [`shares`](#sexrules-shares) | `dict[str, float]` |  |  |
| [`birth_shares`](#sexrules-birth_shares) | `dict[str, float]` |  |  |

---

<a id="gaussianrules"></a>

### `GaussianRules`

`class` `dataclass` | [game/society/demography_catalog.py:92](../../game/society/demography_catalog.py#L92)

Decorators: `@dataclass(frozen=True)`

```python
class GaussianRules
```

Пороговое гауссово распределение способностей.

**Attributes**

| Name | Type | Default | Description |
|---|---|---|---|
| [`mean`](#gaussianrules-mean) | `float` |  |  |
| [`sigma`](#gaussianrules-sigma) | `float` |  |  |
| [`thresholds`](#gaussianrules-thresholds) | `tuple[float, ...]` |  |  |

---

<a id="qualityrules"></a>

### `QualityRules`

`class` `dataclass` | [game/society/demography_catalog.py:101](../../game/society/demography_catalog.py#L101)

Decorators: `@dataclass(frozen=True)`

```python
class QualityRules
```

Категории способности (ум или сила) с множителями.

**Attributes**

| Name | Type | Default | Description |
|---|---|---|---|
| [`order`](#qualityrules-order) | `tuple[str, ...]` |  |  |
| [`labels`](#qualityrules-labels) | `dict[str, str]` |  |  |
| [`descriptions`](#qualityrules-descriptions) | `dict[str, str]` |  |  |
| [`gaussian`](#qualityrules-gaussian) | `GaussianRules` |  |  |
| [`multipliers`](#qualityrules-multipliers) | `dict[str, float]` |  |  |

---

<a id="demographicrules"></a>

### `DemographicRules`

`class` `dataclass` | [game/society/demography_catalog.py:112](../../game/society/demography_catalog.py#L112)

Decorators: `@dataclass(frozen=True)`

```python
class DemographicRules
```

Рождаемость, смертность и их связь с финансированием ведомств.

**Attributes**

| Name | Type | Default | Description |
|---|---|---|---|
| [`base_birth_rate`](#demographicrules-base_birth_rate) | `float` |  |  |
| [`base_death_rate`](#demographicrules-base_death_rate) | `float` |  |  |
| [`birth_rate_per_welfare_level`](#demographicrules-birth_rate_per_welfare_level) | `float` |  |  |
| [`birth_rate_per_education_level`](#demographicrules-birth_rate_per_education_level) | `float` |  |  |
| [`birth_rate_per_development`](#demographicrules-birth_rate_per_development) | `float` |  |  |
| [`death_rate_reduction_per_healthcare_level`](#demographicrules-death_rate_reduction_per_healthcare_level) | `float` |  |  |
| [`death_rate_reduction_per_welfare_level`](#demographicrules-death_rate_reduction_per_welfare_level) | `float` |  |  |
| [`death_rate_reduction_per_education_level`](#demographicrules-death_rate_reduction_per_education_level) | `float` |  |  |
| [`death_rate_reduction_per_development`](#demographicrules-death_rate_reduction_per_development) | `float` |  |  |
| [`development_base`](#demographicrules-development_base) | `float` |  |  |
| [`min_birth_rate`](#demographicrules-min_birth_rate) | `float` |  |  |
| [`min_death_rate`](#demographicrules-min_death_rate) | `float` |  |  |

---

<a id="educationrules"></a>

### `EducationRules`

`class` `dataclass` | [game/society/demography_catalog.py:130](../../game/society/demography_catalog.py#L130)

Decorators: `@dataclass(frozen=True)`

```python
class EducationRules
```

Грамотность, учащиеся, спортсмены и коэффициенты учёбы/спорта.

**Attributes**

| Name | Type | Default | Description |
|---|---|---|---|
| [`base_literacy`](#educationrules-base_literacy) | `float` |  |  |
| [`max_literacy`](#educationrules-max_literacy) | `float` |  |  |
| [`literacy_gain_base`](#educationrules-literacy_gain_base) | `float` |  |  |
| [`literacy_gain_per_level`](#educationrules-literacy_gain_per_level) | `float` |  |  |
| [`literacy_per_education_level`](#educationrules-literacy_per_education_level) | `float` |  |  |
| [`literacy_per_development`](#educationrules-literacy_per_development) | `float` |  |  |
| [`children_student_share`](#educationrules-children_student_share) | `float` |  |  |
| [`young_student_share`](#educationrules-young_student_share) | `float` |  |  |
| [`student_share_per_education_level`](#educationrules-student_share_per_education_level) | `float` |  |  |
| [`study_base`](#educationrules-study_base) | `float` |  |  |
| [`study_per_education_level`](#educationrules-study_per_education_level) | `float` |  |  |
| [`athletes_base_share`](#educationrules-athletes_base_share) | `float` |  |  |
| [`athletes_share_per_education_level`](#educationrules-athletes_share_per_education_level) | `float` |  |  |
| [`athletes_share_per_healthcare_level`](#educationrules-athletes_share_per_healthcare_level) | `float` |  |  |
| [`sport_base`](#educationrules-sport_base) | `float` |  |  |
| [`sport_per_education_level`](#educationrules-sport_per_education_level) | `float` |  |  |
| [`sport_per_healthcare_level`](#educationrules-sport_per_healthcare_level) | `float` |  |  |

---

<a id="literacyrules"></a>

### `LiteracyRules`

`class` `dataclass` | [game/society/demography_catalog.py:153](../../game/society/demography_catalog.py#L153)

Decorators: `@dataclass(frozen=True)`

```python
class LiteracyRules
```

Семикатегорийная грамотность: веса и сдвиг с ростом образования.

**Attributes**

| Name | Type | Default | Description |
|---|---|---|---|
| [`order`](#literacyrules-order) | `tuple[str, ...]` |  |  |
| [`labels`](#literacyrules-labels) | `dict[str, str]` |  |  |
| [`descriptions`](#literacyrules-descriptions) | `dict[str, str]` |  |  |
| [`weights`](#literacyrules-weights) | `dict[str, float]` |  |  |
| [`progress_gain`](#literacyrules-progress_gain) | `dict[str, float]` |  |  |

---

<a id="servicerules"></a>

### `ServiceRules`

`class` `dataclass` | [game/society/demography_catalog.py:164](../../game/society/demography_catalog.py#L164)

Decorators: `@dataclass(frozen=True)`

```python
class ServiceRules
```

Базовые требования призыва и категории непригодности из JSON.

**Attributes**

| Name | Type | Default | Description |
|---|---|---|---|
| [`base_min_age`](#servicerules-base_min_age) | `int` |  |  |
| [`min_age_limit`](#servicerules-min_age_limit) | `int` |  |  |
| [`max_age_limit`](#servicerules-max_age_limit) | `int` |  |  |
| [`disabled_category`](#servicerules-disabled_category) | `str` |  |  |
| [`unfit_intelligence_category`](#servicerules-unfit_intelligence_category) | `str` |  |  |

---

<a id="compositionrules"></a>

### `CompositionRules`

`class` `dataclass` | [game/society/demography_catalog.py:175](../../game/society/demography_catalog.py#L175)

Decorators: `@dataclass(frozen=True)`

```python
class CompositionRules
```

Пресеты долей пола и возраста для конструктора подразделений.

**Attributes**

| Name | Type | Default | Description |
|---|---|---|---|
| [`age_order`](#compositionrules-age_order) | `tuple[str, ...]` |  |  |
| [`sex_order`](#compositionrules-sex_order) | `tuple[str, ...]` |  |  |
| [`step`](#compositionrules-step) | `int` |  |  |
| [`step_min`](#compositionrules-step_min) | `int` |  |  |
| [`step_max`](#compositionrules-step_max) | `int` |  |  |
| [`sex_presets`](#compositionrules-sex_presets) | `tuple[dict[str, int], ...]` |  |  |
| [`age_presets`](#compositionrules-age_presets) | `tuple[dict[str, int], ...]` |  |  |

---

<a id="demographycatalog"></a>

### `DemographyCatalog`

`class` `dataclass` | [game/society/demography_catalog.py:188](../../game/society/demography_catalog.py#L188)

Decorators: `@dataclass(frozen=True)`

```python
class DemographyCatalog
```

Разобранный и проверенный конфиг демографии.

**Attributes**

| Name | Type | Default | Description |
|---|---|---|---|
| [`age_groups`](#demographycatalog-age_groups) | `AgeGroupRules` |  |  |
| [`sexes`](#demographycatalog-sexes) | `SexRules` |  |  |
| [`intelligence`](#demographycatalog-intelligence) | `QualityRules` |  |  |
| [`strength`](#demographycatalog-strength) | `QualityRules` |  |  |
| [`demography`](#demographycatalog-demography) | `DemographicRules` |  |  |
| [`education`](#demographycatalog-education) | `EducationRules` |  |  |
| [`literacy`](#demographycatalog-literacy) | `LiteracyRules` |  |  |
| [`service`](#demographycatalog-service) | `ServiceRules` |  |  |
| [`composition`](#demographycatalog-composition) | `CompositionRules` |  |  |
| [`formats`](#demographycatalog-formats) | `dict[str, str]` |  |  |
| [`messages`](#demographycatalog-messages) | `dict[str, str]` |  |  |
| [`screen`](#demographycatalog-screen) | `dict[str, str]` |  |  |

---

## Constants

<a id="default_demography_data"></a>

### `DEFAULT_DEMOGRAPHY_DATA`

`constant` | [game/society/demography_catalog.py:27](../../game/society/demography_catalog.py#L27)

```python
DEFAULT_DEMOGRAPHY_DATA: dict[str, Any] = load_packaged('demography')
```

---

<a id="catalog"></a>

### `CATALOG`

`constant` | [game/society/demography_catalog.py:749](../../game/society/demography_catalog.py#L749)

```python
CATALOG: DemographyCatalog
```

---
