# `game.politics.laws.catalog`

> Source: [game/politics/laws/catalog.py:1](../../game/politics/laws/catalog.py#L1) | language `py` | coverage 100.0% | [API index](../index.md)

Законы Империи: строгий разбор JSON, модели и загрузка каталога.

Весь контент экрана «Законы» — подписи, разделы, законопроекты, цены,
риски, сроки рассмотрения, эффекты, связи (`[`excludes`](#lawdefinition-excludes)`/`[`requires`](#lawdefinition-requires)`/
`[`complements`](#lawdefinition-complements)`), причины отказа и сообщения — живёт в
``configs/laws.json``. Упакованный снимок ``game/defaults/laws.json``
служит безопасным фоллбеком. Модуль не зависит от pygame.

## Contents

- **Classes:** [`LawBill`](#lawbill), [`ActiveLaw`](#activelaw), [`LawSection`](#lawsection), [`LawDefinition`](#lawdefinition), [`LawsCatalog`](#lawscatalog)
- **Functions:** [`initial_active_law_keys`](#initial_active_law_keys), [`initial_active_laws`](#initial_active_laws), [`build_context`](#build_context)
- **Constants:** [`DEFAULT_LAWS_DATA`](#default_laws_data), [`CATALOG`](#catalog)

## Type Diagram

```mermaid
classDiagram
    direction LR
    class LawBill
    LawBill : str law
    LawBill : str kind
    LawBill : int proposed_turn
    LawBill : int decision_turn
    LawBill : action()
    LawBill : is_repeal()
    LawBill : to_dict()
    LawBill : from_dict()
    class ActiveLaw
    ActiveLaw : str law
    ActiveLaw : int enacted_turn
    ActiveLaw : int turns_active
    ActiveLaw : action()
    ActiveLaw : effect_scale()
    ActiveLaw : to_dict()
    ActiveLaw : from_dict()
    class LawSection
    LawSection : str key
    LawSection : str label
    LawSection : str tab
    LawSection : str description
    LawSection : str icon
    class LawDefinition
    LawDefinition : str key
    LawDefinition : str section
    LawDefinition : str name
    LawDefinition : str summary
    LawDefinition : str description
    LawDefinition : str icon
    LawDefinition : int money_cost
    LawDefinition : int mana_cost
    LawDefinition : float introduction_risk
    LawDefinition : int review_turns
    LawDefinition : int repeal_money_cost
    LawDefinition : int repeal_mana_cost
    LawDefinition : float repeal_risk
    LawDefinition : int repeal_review_turns
    LawDefinition : str effect_text
    LawDefinition : dict[str, float] rule_effects
    LawDefinition : dict[str, dict[str, float]] unit_modifiers
    LawDefinition : OneTimeEffects on_enact
    LawDefinition : OneTimeEffects on_repeal
    LawDefinition : EffectStrength strength
    LawDefinition : tuple[str, ] excludes
    LawDefinition : tuple[str, ] requires
    LawDefinition : tuple[str, ] complements
    LawDefinition : has_effects()
    class LawsCatalog
    LawsCatalog : dict[str, str] screen
    LawsCatalog : dict[str, str] relations
    LawsCatalog : dict[str, LawSection] sections
    LawsCatalog : tuple[str, ] section_order
    LawsCatalog : dict[str, LawDefinition] laws
    LawsCatalog : tuple[str, ] law_order
    LawsCatalog : tuple[str, ] initial_active
    LawsCatalog : dict[str, str] reasons
    LawsCatalog : dict[str, str] messages
    LawsCatalog : law_keys()
    LawsCatalog : law()
    LawsCatalog : section()
    LawsCatalog : laws_in_section()
    LawsCatalog : initial_active_keys()
```

## Call Graph

Solid arrows stay in this module, dashed arrows leave it.

```mermaid
flowchart LR
    n_game_politics_laws_catalog_py__initial_active_laws(["initial_active_laws"])
    n_game_politics_laws_catalog_py__ActiveLaw(["ActiveLaw"])
    n_game_politics_laws_catalog_py__LawBill_from_dict(["LawBill.from_dict"])
    n_game_core_validation_py__integer["validation.integer"]
    n_game_core_validation_py__require_keys["validation.require_keys"]
    n_game_core_validation_py__text["validation.text"]
    n_game_politics_laws_catalog_py__ActiveLaw_from_dict(["ActiveLaw.from_dict"])
    n_game_politics_laws_catalog_py__LawDefinition_has_effects(["LawDefinition.has_effects"])
    n_game_politics_laws_consequences_py__OneTimeEffects_is_empty["consequences.OneTimeEffects.is_empty"]
    n_game_politics_laws_catalog_py__LawDefinition_effect_scale(["LawDefinition.effect_scale"])
    n_game_politics_laws_consequences_py__EffectStrength_multiplier["consequences.EffectStrength.multiplier"]
    n_game_politics_laws_catalog_py__initial_active_laws --> n_game_politics_laws_catalog_py__ActiveLaw
    n_game_politics_laws_catalog_py__LawBill_from_dict -.-> n_game_core_validation_py__integer
    n_game_politics_laws_catalog_py__LawBill_from_dict -.-> n_game_core_validation_py__require_keys
    n_game_politics_laws_catalog_py__LawBill_from_dict -.-> n_game_core_validation_py__text
    n_game_politics_laws_catalog_py__ActiveLaw_from_dict -.-> n_game_core_validation_py__integer
    n_game_politics_laws_catalog_py__ActiveLaw_from_dict -.-> n_game_core_validation_py__require_keys
    n_game_politics_laws_catalog_py__ActiveLaw_from_dict -.-> n_game_core_validation_py__text
    n_game_politics_laws_catalog_py__LawDefinition_has_effects -.-> n_game_politics_laws_consequences_py__OneTimeEffects_is_empty
    n_game_politics_laws_catalog_py__LawDefinition_effect_scale -.-> n_game_politics_laws_consequences_py__EffectStrength_multiplier
```

## Classes

<a id="lawbill"></a>

### `LawBill`

`class` `dataclass` | [game/politics/laws/catalog.py:177](../../game/politics/laws/catalog.py#L177)

Decorators: `@dataclass`

```python
class LawBill
```

Законопроект на рассмотрении Верховного Совета.

`[`kind`](#lawbill-kind)` — ``enact`` (принятие закона) или ``repeal`` (отмена
действующего закона). Решение Совета наступает на ходе
`[`decision_turn`](#lawbill-decision_turn)`; до него законопроект хранится в состоянии партии.

**Attributes**

| Name | Type | Default | Description |
|---|---|---|---|
| [`law`](#lawbill-law) | `str` |  |  |
| [`kind`](#lawbill-kind) | `str` |  |  |
| [`proposed_turn`](#lawbill-proposed_turn) | `int` |  |  |
| [`decision_turn`](#lawbill-decision_turn) | `int` |  |  |

**Members**

| Member | Kind | Summary |
|---|---|---|
| [`action`](#lawbill-action) | property | Псевдоним ключа закона для совместимости с политическими актами. |
| [`is_repeal`](#lawbill-is_repeal) | property | Является ли законопроект отменой действующего закона. |
| [`to_dict`](#lawbill-to_dict) | method | Законопроект в формате сохранения. |
| [`from_dict`](#lawbill-from_dict) | classmethod | Строго восстанавливает законопроект из JSON-словаря. |

<a id="lawbill-action"></a>

#### `LawBill.action`

`property` | [game/politics/laws/catalog.py:211](../../game/politics/laws/catalog.py#L211)

Decorators: `@property`

```python
def action(self) -> str
```

Псевдоним ключа закона для совместимости с политическими актами.

**Returns:** `str`

<a id="lawbill-is_repeal"></a>

#### `LawBill.is_repeal`

`property` | [game/politics/laws/catalog.py:217](../../game/politics/laws/catalog.py#L217)

Decorators: `@property`

```python
def is_repeal(self) -> bool
```

Является ли законопроект отменой действующего закона.

**Returns:** `bool`

<a id="lawbill-to_dict"></a>

#### `LawBill.to_dict`

`method` | [game/politics/laws/catalog.py:222](../../game/politics/laws/catalog.py#L222)

```python
def to_dict(self) -> dict[str, object]
```

Законопроект в формате сохранения.

**Returns:** `dict[str, object]`

<a id="lawbill-from_dict"></a>

#### `LawBill.from_dict`

`classmethod` | [game/politics/laws/catalog.py:233](../../game/politics/laws/catalog.py#L233)

Decorators: `@classmethod`

```python
def from_dict(cls, data: dict[str, object]) -> LawBill
```

Строго восстанавливает законопроект из JSON-словаря.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `data` | `dict[str, object]` |  |  |

**Returns:** `LawBill`

**Raises**

- `ValueError`: (raised in the body, not documented)

*Calls:* [`integer`](game.core.validation.py.md#integer), [`require_keys`](game.core.validation.py.md#require_keys), [`text`](game.core.validation.py.md#text)

*Called by:* [`parse_law_bills`](game.politics.laws.state.py.md#parse_law_bills)

---

<a id="activelaw"></a>

### `ActiveLaw`

`class` `dataclass` | [game/politics/laws/catalog.py:257](../../game/politics/laws/catalog.py#L257)

Decorators: `@dataclass`

```python
class ActiveLaw
```

Действующий закон, ход вступления и прогресс силы эффекта.

**Attributes**

| Name | Type | Default | Description |
|---|---|---|---|
| [`law`](#activelaw-law) | `str` |  |  |
| [`enacted_turn`](#activelaw-enacted_turn) | `int` |  |  |
| [`turns_active`](#activelaw-turns_active) | `int` | `1` |  |

**Members**

| Member | Kind | Summary |
|---|---|---|
| [`action`](#activelaw-action) | property | Псевдоним ключа закона. |
| [`effect_scale`](#activelaw-effect_scale) | method | Текущий множитель постоянных эффектов закона. |
| [`to_dict`](#activelaw-to_dict) | method | Действующий закон в формате сохранения. |
| [`from_dict`](#activelaw-from_dict) | classmethod | Строго восстанавливает действующий закон из JSON-словаря. |

<a id="activelaw-action"></a>

#### `ActiveLaw.action`

`property` | [game/politics/laws/catalog.py:280](../../game/politics/laws/catalog.py#L280)

Decorators: `@property`

```python
def action(self) -> str
```

Псевдоним ключа закона.

**Returns:** `str`

<a id="activelaw-effect_scale"></a>

#### `ActiveLaw.effect_scale`

`method` | [game/politics/laws/catalog.py:285](../../game/politics/laws/catalog.py#L285)

```python
def effect_scale(self) -> float
```

Текущий множитель постоянных эффектов закона.

**Returns:** `float`

<a id="activelaw-to_dict"></a>

#### `ActiveLaw.to_dict`

`method` | [game/politics/laws/catalog.py:293](../../game/politics/laws/catalog.py#L293)

```python
def to_dict(self) -> dict[str, object]
```

Действующий закон в формате сохранения.

**Returns:** `dict[str, object]`

<a id="activelaw-from_dict"></a>

#### `ActiveLaw.from_dict`

`classmethod` | [game/politics/laws/catalog.py:303](../../game/politics/laws/catalog.py#L303)

Decorators: `@classmethod`

```python
def from_dict(cls, data: dict[str, object]) -> ActiveLaw
```

Строго восстанавливает действующий закон из JSON-словаря.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `data` | `dict[str, object]` |  |  |

**Returns:** `ActiveLaw`

**Raises**

- `ValueError`: (raised in the body, not documented)

*Calls:* [`integer`](game.core.validation.py.md#integer), [`require_keys`](game.core.validation.py.md#require_keys), [`text`](game.core.validation.py.md#text)

*Called by:* [`parse_active_laws`](game.politics.laws.state.py.md#parse_active_laws)

---

<a id="lawsection"></a>

### `LawSection`

`class` `dataclass` | [game/politics/laws/catalog.py:330](../../game/politics/laws/catalog.py#L330)

Decorators: `@dataclass(frozen=True)`

```python
class LawSection
```

Раздел законов: экономический, военный или социальный.

**Attributes**

| Name | Type | Default | Description |
|---|---|---|---|
| [`key`](#lawsection-key) | `str` |  |  |
| [`label`](#lawsection-label) | `str` |  |  |
| [`tab`](#lawsection-tab) | `str` |  |  |
| [`description`](#lawsection-description) | `str` |  |  |
| [`icon`](#lawsection-icon) | `str` |  |  |

---

<a id="lawdefinition"></a>

### `LawDefinition`

`class` `dataclass` | [game/politics/laws/catalog.py:341](../../game/politics/laws/catalog.py#L341)

Decorators: `@dataclass(frozen=True)`

```python
class LawDefinition
```

Закон: раздел, цены, риски, сроки, эффекты и тексты из JSON.

**Attributes**

| Name | Type | Default | Description |
|---|---|---|---|
| [`key`](#lawdefinition-key) | `str` |  |  |
| [`section`](#lawdefinition-section) | `str` |  |  |
| [`name`](#lawdefinition-name) | `str` |  |  |
| [`summary`](#lawdefinition-summary) | `str` |  |  |
| [`description`](#lawdefinition-description) | `str` |  |  |
| [`icon`](#lawdefinition-icon) | `str` |  |  |
| [`money_cost`](#lawdefinition-money_cost) | `int` |  |  |
| [`mana_cost`](#lawdefinition-mana_cost) | `int` |  |  |
| [`introduction_risk`](#lawdefinition-introduction_risk) | `float` |  |  |
| [`review_turns`](#lawdefinition-review_turns) | `int` |  |  |
| [`repeal_money_cost`](#lawdefinition-repeal_money_cost) | `int` |  |  |
| [`repeal_mana_cost`](#lawdefinition-repeal_mana_cost) | `int` |  |  |
| [`repeal_risk`](#lawdefinition-repeal_risk) | `float` |  |  |
| [`repeal_review_turns`](#lawdefinition-repeal_review_turns) | `int` |  |  |
| [`effect_text`](#lawdefinition-effect_text) | `str` |  |  |
| [`rule_effects`](#lawdefinition-rule_effects) | `dict[str, float]` |  |  |
| [`unit_modifiers`](#lawdefinition-unit_modifiers) | `dict[str, dict[str, float]]` |  |  |
| [`on_enact`](#lawdefinition-on_enact) | `OneTimeEffects` |  |  |
| [`on_repeal`](#lawdefinition-on_repeal) | `OneTimeEffects` |  |  |
| [`strength`](#lawdefinition-strength) | `EffectStrength` |  |  |
| [`excludes`](#lawdefinition-excludes) | `tuple[str, ...]` | `()` |  |
| [`requires`](#lawdefinition-requires) | `tuple[str, ...]` | `()` |  |
| [`complements`](#lawdefinition-complements) | `tuple[str, ...]` | `()` |  |

**Members**

| Member | Kind | Summary |
|---|---|---|
| [`has_effects`](#lawdefinition-has_effects) | method | Есть ли у закона хотя бы один числовой эффект. |
| [`effect_scale`](#lawdefinition-effect_scale) | method | Множитель постоянных эффектов на ходе действия (с 1). |
| [`conflicts_with`](#lawdefinition-conflicts_with) | method | Взаимоисключает ли закон другой закон. |
| [`needs`](#lawdefinition-needs) | method | Требует ли закон другой действующий закон. |
| [`synergizes_with`](#lawdefinition-synergizes_with) | method | Дополняет ли закон другой закон. |

<a id="lawdefinition-has_effects"></a>

#### `LawDefinition.has_effects`

`method` | [game/politics/laws/catalog.py:368](../../game/politics/laws/catalog.py#L368)

```python
def has_effects(self) -> bool
```

Есть ли у закона хотя бы один числовой эффект.

**Returns:** `bool`

*Calls:* [`OneTimeEffects.is_empty`](game.politics.laws.consequences.py.md#onetimeeffects-is_empty)

<a id="lawdefinition-effect_scale"></a>

#### `LawDefinition.effect_scale`

`method` | [game/politics/laws/catalog.py:378](../../game/politics/laws/catalog.py#L378)

```python
def effect_scale(self, turns_active: int) -> float
```

Множитель постоянных эффектов на ходе действия (с 1).

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `turns_active` | `int` |  |  |

**Returns:** `float`

*Calls:* [`EffectStrength.multiplier`](game.politics.laws.consequences.py.md#effectstrength-multiplier)

<a id="lawdefinition-conflicts_with"></a>

#### `LawDefinition.conflicts_with`

`method` | [game/politics/laws/catalog.py:383](../../game/politics/laws/catalog.py#L383)

```python
def conflicts_with(self, other: str) -> bool
```

Взаимоисключает ли закон другой закон.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `other` | `str` |  |  |

**Returns:** `bool`

<a id="lawdefinition-needs"></a>

#### `LawDefinition.needs`

`method` | [game/politics/laws/catalog.py:388](../../game/politics/laws/catalog.py#L388)

```python
def needs(self, other: str) -> bool
```

Требует ли закон другой действующий закон.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `other` | `str` |  |  |

**Returns:** `bool`

<a id="lawdefinition-synergizes_with"></a>

#### `LawDefinition.synergizes_with`

`method` | [game/politics/laws/catalog.py:393](../../game/politics/laws/catalog.py#L393)

```python
def synergizes_with(self, other: str) -> bool
```

Дополняет ли закон другой закон.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `other` | `str` |  |  |

**Returns:** `bool`

---

<a id="lawscatalog"></a>

### `LawsCatalog`

`class` `dataclass` | [game/politics/laws/catalog.py:400](../../game/politics/laws/catalog.py#L400)

Decorators: `@dataclass(frozen=True)`

```python
class LawsCatalog
```

Проверенный справочник законов, разделов, причин и сообщений.

**Attributes**

| Name | Type | Default | Description |
|---|---|---|---|
| [`screen`](#lawscatalog-screen) | `dict[str, str]` |  |  |
| [`relations`](#lawscatalog-relations) | `dict[str, str]` |  |  |
| [`sections`](#lawscatalog-sections) | `dict[str, LawSection]` |  |  |
| [`section_order`](#lawscatalog-section_order) | `tuple[str, ...]` |  |  |
| [`laws`](#lawscatalog-laws) | `dict[str, LawDefinition]` |  |  |
| [`law_order`](#lawscatalog-law_order) | `tuple[str, ...]` |  |  |
| [`initial_active`](#lawscatalog-initial_active) | `tuple[str, ...]` |  |  |
| [`reasons`](#lawscatalog-reasons) | `dict[str, str]` |  |  |
| [`messages`](#lawscatalog-messages) | `dict[str, str]` |  |  |

**Members**

| Member | Kind | Summary |
|---|---|---|
| [`law_keys`](#lawscatalog-law_keys) | property | Ключи законов в порядке JSON. |
| [`law`](#lawscatalog-law) | method | Закон по ключу или ``None``. |
| [`section`](#lawscatalog-section) | method | Раздел по ключу или ``None``. |
| [`laws_in_section`](#lawscatalog-laws_in_section) | method | Законы указанного раздела в порядке JSON. |
| [`initial_active_keys`](#lawscatalog-initial_active_keys) | method | Ключи законов, действующих со старта партии. |

<a id="lawscatalog-law_keys"></a>

#### `LawsCatalog.law_keys`

`property` | [game/politics/laws/catalog.py:414](../../game/politics/laws/catalog.py#L414)

Decorators: `@property`

```python
def law_keys(self) -> tuple[str, ...]
```

Ключи законов в порядке JSON.

**Returns:** `tuple[str, ...]`

<a id="lawscatalog-law"></a>

#### `LawsCatalog.law`

`method` | [game/politics/laws/catalog.py:419](../../game/politics/laws/catalog.py#L419)

```python
def law(self, key: str) -> LawDefinition | None
```

Закон по ключу или ``None``.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `key` | `str` |  |  |

**Returns:** `LawDefinition | None`

<a id="lawscatalog-section"></a>

#### `LawsCatalog.section`

`method` | [game/politics/laws/catalog.py:424](../../game/politics/laws/catalog.py#L424)

```python
def section(self, key: str) -> LawSection | None
```

Раздел по ключу или ``None``.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `key` | `str` |  |  |

**Returns:** `LawSection | None`

<a id="lawscatalog-laws_in_section"></a>

#### `LawsCatalog.laws_in_section`

`method` | [game/politics/laws/catalog.py:429](../../game/politics/laws/catalog.py#L429)

```python
def laws_in_section(self, section_key: str) -> tuple[LawDefinition, ...]
```

Законы указанного раздела в порядке JSON.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `section_key` | `str` |  |  |

**Returns:** `tuple[LawDefinition, ...]`

<a id="lawscatalog-initial_active_keys"></a>

#### `LawsCatalog.initial_active_keys`

`method` | [game/politics/laws/catalog.py:438](../../game/politics/laws/catalog.py#L438)

```python
def initial_active_keys(self) -> tuple[str, ...]
```

Ключи законов, действующих со старта партии.

**Returns:** `tuple[str, ...]`

---

## Functions

<a id="initial_active_law_keys"></a>

### `initial_active_law_keys`

`function` | [game/politics/laws/catalog.py:904](../../game/politics/laws/catalog.py#L904)

```python
def initial_active_law_keys() -> tuple[str, ...]
```

Ключи законов, действующих со старта новой партии.

**Returns:** `tuple[str, ...]`

---

<a id="initial_active_laws"></a>

### `initial_active_laws`

`function` | [game/politics/laws/catalog.py:910](../../game/politics/laws/catalog.py#L910)

```python
def initial_active_laws(turn: int = 1) -> list[ActiveLaw]
```

Стартовые действующие законы для состояния новой партии.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `turn` | `int` | `1` |  |

**Returns:** `list[ActiveLaw]`

*Calls:* [`ActiveLaw`](#activelaw)

---

<a id="build_context"></a>

### `build_context`

`function` | [game/politics/laws/catalog.py:917](../../game/politics/laws/catalog.py#L917)

```python
def build_context(state: Any) -> dict[str, str]
```

Показатели партии и счётчики законов для шаблонов экрана.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `state` | `Any` |  |  |

**Returns:** `dict[str, str]`

---

## Constants

<a id="default_laws_data"></a>

### `DEFAULT_LAWS_DATA`

`constant` | [game/politics/laws/catalog.py:36](../../game/politics/laws/catalog.py#L36)

```python
DEFAULT_LAWS_DATA: dict[str, Any] = load_packaged('laws')
```

---

<a id="catalog"></a>

### `CATALOG`

`constant` | [game/politics/laws/catalog.py:896](../../game/politics/laws/catalog.py#L896)

```python
CATALOG
```

---
