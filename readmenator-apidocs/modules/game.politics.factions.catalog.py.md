# `game.politics.factions.catalog`

> Source: [game/politics/factions/catalog.py:1](../../game/politics/factions/catalog.py#L1) | language `py` | coverage 100.0% | [API index](../index.md)

Проверка разделов фракций и переворота в ``politics.json``.

Модуль не зависит от pygame и от `[`game.politics.actions`](game.politics.actions.py.md)`: разборщики
получают уже проверенные шкалы поддержки и тексты сообщений. Поэтому
`[`factions`](#factionrules-factions)` и `[`coup`](game.politics.actions.py.md#politicscatalog-coup)` можно проверять независимо, а циклический импорт
исключён.

## Contents

- **Classes:** [`FactionThresholds`](#factionthresholds), [`FactionDebuff`](#factiondebuff), [`FactionDefinition`](#factiondefinition), [`FactionTexts`](#factiontexts), [`FactionRules`](#factionrules), [`CoupProbabilityRules`](#coupprobabilityrules), [`CoupOutcome`](#coupoutcome), [`CoupRules`](#couprules)
- **Functions:** [`parse_factions`](#parse_factions), [`parse_coup`](#parse_coup)

## Type Diagram

```mermaid
classDiagram
    direction LR
    class FactionThresholds
    FactionThresholds : float unrest
    FactionThresholds : float discontent
    FactionThresholds : float extreme
    class FactionDebuff
    FactionDebuff : str key
    FactionDebuff : float min_discontent
    FactionDebuff : str label
    FactionDebuff : str description
    FactionDebuff : dict[str, float] effects
    class FactionDefinition
    FactionDefinition : str key
    FactionDefinition : str label
    FactionDefinition : str support_key
    FactionDefinition : FactionThresholds thresholds
    FactionDefinition : tuple[FactionDebuff, ] debuffs
    class FactionTexts
    FactionTexts : str report_line
    FactionTexts : str report_item
    FactionTexts : str report_none
    FactionTexts : str discontent_report_line
    FactionTexts : str discontent_report_item
    FactionTexts : str coup_risk_report_line
    FactionTexts : str coup_risk_report_none
    FactionTexts : str coup_attempt_report_line
    FactionTexts : str coup_attempt_report_none
    class FactionRules
    FactionRules : float discontent_min
    FactionRules : float discontent_max
    FactionRules : float discontent_source
    FactionRules : tuple[str, ] order
    FactionRules : FactionThresholds thresholds
    FactionRules : dict[str, FactionDefinition] factions
    FactionRules : FactionTexts texts
    class CoupProbabilityRules
    CoupProbabilityRules : float base
    CoupProbabilityRules : float discontent_weight
    CoupProbabilityRules : str funding_key
    CoupProbabilityRules : int funding_min
    CoupProbabilityRules : int funding_max
    CoupProbabilityRules : float funding_weight
    CoupProbabilityRules : float other_support_weight
    CoupProbabilityRules : float min
    CoupProbabilityRules : float max
    class CoupOutcome
    CoupOutcome : str message_key
    CoupOutcome : dict[str, int] people_support
    CoupOutcome : dict[str, int] institution_support
    CoupOutcome : dict[str, float] rule_effects
    class CoupRules
    CoupRules : float extreme_discontent
    CoupRules : float trigger_margin
    CoupRules : CoupProbabilityRules probability
    CoupRules : dict[str, float] other_support_weights
    CoupRules : CoupOutcome success
    CoupRules : CoupOutcome failure
```

## Call Graph

Solid arrows stay in this module, dashed arrows leave it.

```mermaid
flowchart LR
    n_game_politics_factions_catalog_py__parse_factions(["parse_factions"])
    n_game_politics_factions_catalog_py__FactionDebuff(["FactionDebuff"])
    n_game_politics_factions_catalog_py__FactionDefinition(["FactionDefinition"])
    n_game_politics_factions_catalog_py__FactionRules(["FactionRules"])
    n_game_politics_factions_catalog_py__FactionTexts(["FactionTexts"])
    n_game_politics_factions_catalog_py__parse_coup(["parse_coup"])
    n_game_politics_factions_catalog_py__CoupRules(["CoupRules"])
    n_game_core_validation_py__mapping["validation.mapping"]
    n_game_core_validation_py__number["validation.number"]
    n_game_core_validation_py__require_keys["validation.require_keys"]
    n_game_core_validation_py__sequence["validation.sequence"]
    n_game_core_validation_py__string_sequence["validation.string_sequence"]
    n_game_core_validation_py__text["validation.text"]
    n_game_politics_factions_catalog_py__parse_factions --> n_game_politics_factions_catalog_py__FactionDebuff
    n_game_politics_factions_catalog_py__parse_factions --> n_game_politics_factions_catalog_py__FactionDefinition
    n_game_politics_factions_catalog_py__parse_factions --> n_game_politics_factions_catalog_py__FactionRules
    n_game_politics_factions_catalog_py__parse_factions --> n_game_politics_factions_catalog_py__FactionTexts
    n_game_politics_factions_catalog_py__parse_coup --> n_game_politics_factions_catalog_py__CoupRules
    n_game_politics_factions_catalog_py__parse_factions -.-> n_game_core_validation_py__mapping
    n_game_politics_factions_catalog_py__parse_factions -.-> n_game_core_validation_py__number
    n_game_politics_factions_catalog_py__parse_factions -.-> n_game_core_validation_py__require_keys
    n_game_politics_factions_catalog_py__parse_factions -.-> n_game_core_validation_py__sequence
    n_game_politics_factions_catalog_py__parse_factions -.-> n_game_core_validation_py__string_sequence
    n_game_politics_factions_catalog_py__parse_factions -.-> n_game_core_validation_py__text
    n_game_politics_factions_catalog_py__parse_coup -.-> n_game_core_validation_py__mapping
    n_game_politics_factions_catalog_py__parse_coup -.-> n_game_core_validation_py__number
    n_game_politics_factions_catalog_py__parse_coup -.-> n_game_core_validation_py__require_keys
```

## Classes

<a id="factionthresholds"></a>

### `FactionThresholds`

`class` `dataclass` | [game/politics/factions/catalog.py:88](../../game/politics/factions/catalog.py#L88)

Decorators: `@dataclass(frozen=True)`

```python
class FactionThresholds
```

Пороги недовольства фракции: волнение, недовольство и крайняя мера.

**Attributes**

| Name | Type | Default | Description |
|---|---|---|---|
| [`unrest`](#factionthresholds-unrest) | `float` |  |  |
| [`discontent`](#factionthresholds-discontent) | `float` |  |  |
| [`extreme`](#factionthresholds-extreme) | `float` |  |  |

---

<a id="factiondebuff"></a>

### `FactionDebuff`

`class` `dataclass` | [game/politics/factions/catalog.py:97](../../game/politics/factions/catalog.py#L97)

Decorators: `@dataclass(frozen=True)`

```python
class FactionDebuff
```

Дебафф фракции, включающийся при достижении порога недовольства.

**Attributes**

| Name | Type | Default | Description |
|---|---|---|---|
| [`key`](#factiondebuff-key) | `str` |  |  |
| [`min_discontent`](#factiondebuff-min_discontent) | `float` |  |  |
| [`label`](#factiondebuff-label) | `str` |  |  |
| [`description`](#factiondebuff-description) | `str` |  |  |
| [`effects`](#factiondebuff-effects) | `dict[str, float]` |  |  |

---

<a id="factiondefinition"></a>

### `FactionDefinition`

`class` `dataclass` | [game/politics/factions/catalog.py:108](../../game/politics/factions/catalog.py#L108)

Decorators: `@dataclass(frozen=True)`

```python
class FactionDefinition
```

Фракция, её шкала поддержки, пороги и лестница дебаффов.

**Attributes**

| Name | Type | Default | Description |
|---|---|---|---|
| [`key`](#factiondefinition-key) | `str` |  |  |
| [`label`](#factiondefinition-label) | `str` |  |  |
| [`support_key`](#factiondefinition-support_key) | `str` |  |  |
| [`thresholds`](#factiondefinition-thresholds) | `FactionThresholds` |  |  |
| [`debuffs`](#factiondefinition-debuffs) | `tuple[FactionDebuff, ...]` |  |  |

---

<a id="factiontexts"></a>

### `FactionTexts`

`class` `dataclass` | [game/politics/factions/catalog.py:119](../../game/politics/factions/catalog.py#L119)

Decorators: `@dataclass(frozen=True)`

```python
class FactionTexts
```

Подписи дебаффов фракций в докладах из ``factions.texts``.

**Attributes**

| Name | Type | Default | Description |
|---|---|---|---|
| [`report_line`](#factiontexts-report_line) | `str` |  |  |
| [`report_item`](#factiontexts-report_item) | `str` |  |  |
| [`report_none`](#factiontexts-report_none) | `str` |  |  |
| [`discontent_report_line`](#factiontexts-discontent_report_line) | `str` |  |  |
| [`discontent_report_item`](#factiontexts-discontent_report_item) | `str` |  |  |
| [`coup_risk_report_line`](#factiontexts-coup_risk_report_line) | `str` |  |  |
| [`coup_risk_report_none`](#factiontexts-coup_risk_report_none) | `str` |  |  |
| [`coup_attempt_report_line`](#factiontexts-coup_attempt_report_line) | `str` |  |  |
| [`coup_attempt_report_none`](#factiontexts-coup_attempt_report_none) | `str` |  |  |

---

<a id="factionrules"></a>

### `FactionRules`

`class` `dataclass` | [game/politics/factions/catalog.py:134](../../game/politics/factions/catalog.py#L134)

Decorators: `@dataclass(frozen=True)`

```python
class FactionRules
```

Все правила недовольства фракций из ``politics.json``.

**Attributes**

| Name | Type | Default | Description |
|---|---|---|---|
| [`discontent_min`](#factionrules-discontent_min) | `float` |  |  |
| [`discontent_max`](#factionrules-discontent_max) | `float` |  |  |
| [`discontent_source`](#factionrules-discontent_source) | `float` |  |  |
| [`order`](#factionrules-order) | `tuple[str, ...]` |  |  |
| [`thresholds`](#factionrules-thresholds) | `FactionThresholds` |  |  |
| [`factions`](#factionrules-factions) | `dict[str, FactionDefinition]` |  |  |
| [`texts`](#factionrules-texts) | `FactionTexts` |  |  |

---

<a id="coupprobabilityrules"></a>

### `CoupProbabilityRules`

`class` `dataclass` | [game/politics/factions/catalog.py:147](../../game/politics/factions/catalog.py#L147)

Decorators: `@dataclass(frozen=True)`

```python
class CoupProbabilityRules
```

Формула вероятности успеха переворота.

**Attributes**

| Name | Type | Default | Description |
|---|---|---|---|
| [`base`](#coupprobabilityrules-base) | `float` |  |  |
| [`discontent_weight`](#coupprobabilityrules-discontent_weight) | `float` |  |  |
| [`funding_key`](#coupprobabilityrules-funding_key) | `str` |  |  |
| [`funding_min`](#coupprobabilityrules-funding_min) | `int` |  |  |
| [`funding_max`](#coupprobabilityrules-funding_max) | `int` |  |  |
| [`funding_weight`](#coupprobabilityrules-funding_weight) | `float` |  |  |
| [`other_support_weight`](#coupprobabilityrules-other_support_weight) | `float` |  |  |
| [`min`](#coupprobabilityrules-min) | `float` |  |  |
| [`max`](#coupprobabilityrules-max) | `float` |  |  |

---

<a id="coupoutcome"></a>

### `CoupOutcome`

`class` `dataclass` | [game/politics/factions/catalog.py:162](../../game/politics/factions/catalog.py#L162)

Decorators: `@dataclass(frozen=True)`

```python
class CoupOutcome
```

Последствия успешного или провалившегося переворота.

**Attributes**

| Name | Type | Default | Description |
|---|---|---|---|
| [`message_key`](#coupoutcome-message_key) | `str` |  |  |
| [`people_support`](#coupoutcome-people_support) | `dict[str, int]` |  |  |
| [`institution_support`](#coupoutcome-institution_support) | `dict[str, int]` |  |  |
| [`rule_effects`](#coupoutcome-rule_effects) | `dict[str, float]` |  |  |

---

<a id="couprules"></a>

### `CoupRules`

`class` `dataclass` | [game/politics/factions/catalog.py:172](../../game/politics/factions/catalog.py#L172)

Decorators: `@dataclass(frozen=True)`

```python
class CoupRules
```

Крайний порог недовольства, формула переворота и его исходы.

**Attributes**

| Name | Type | Default | Description |
|---|---|---|---|
| [`extreme_discontent`](#couprules-extreme_discontent) | `float` |  |  |
| [`trigger_margin`](#couprules-trigger_margin) | `float` |  |  |
| [`probability`](#couprules-probability) | `CoupProbabilityRules` |  |  |
| [`other_support_weights`](#couprules-other_support_weights) | `dict[str, float]` |  |  |
| [`success`](#couprules-success) | `CoupOutcome` |  |  |
| [`failure`](#couprules-failure) | `CoupOutcome` |  |  |

---

## Functions

<a id="parse_factions"></a>

### `parse_factions`

`function` | [game/politics/factions/catalog.py:235](../../game/politics/factions/catalog.py#L235)

```python
def parse_factions(raw: Any, where: str, support: Any) -> FactionRules
```

Проверяет и разбирает раздел `[`factions`](#factionrules-factions)` из JSON политики.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `raw` | `Any` |  |  |
| `where` | `str` |  |  |
| `support` | `Any` |  |  |

**Returns:** `FactionRules`

**Raises**

- `ValueError`: (raised in the body, not documented)

*Calls:* [`mapping`](game.core.validation.py.md#mapping), [`number`](game.core.validation.py.md#number), [`require_keys`](game.core.validation.py.md#require_keys), [`sequence`](game.core.validation.py.md#sequence), [`string_sequence`](game.core.validation.py.md#string_sequence), [`text`](game.core.validation.py.md#text), [`FactionDebuff`](#factiondebuff), [`FactionDefinition`](#factiondefinition), [`FactionRules`](#factionrules), [`FactionTexts`](#factiontexts)

---

<a id="parse_coup"></a>

### `parse_coup`

`function` | [game/politics/factions/catalog.py:541](../../game/politics/factions/catalog.py#L541)

```python
def parse_coup(raw: Any, where: str, support: Any, factions: FactionRules, messages: Mapping[str, str]) -> CoupRules
```

Проверяет и разбирает раздел `[`coup`](game.politics.actions.py.md#politicscatalog-coup)` из JSON политики.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `raw` | `Any` |  |  |
| `where` | `str` |  |  |
| `support` | `Any` |  |  |
| `factions` | `FactionRules` |  |  |
| `messages` | `Mapping[str, str]` |  |  |

**Returns:** `CoupRules`

**Raises**

- `ValueError`: (raised in the body, not documented)

*Calls:* [`mapping`](game.core.validation.py.md#mapping), [`number`](game.core.validation.py.md#number), [`require_keys`](game.core.validation.py.md#require_keys), [`CoupRules`](#couprules)

---
