# `game.politics.institutions`

> Source: [game/politics/institutions.py:1](../../game/politics/institutions.py#L1) | language `py` | coverage 100.0% | [API index](../index.md)

Ключевые ведомства Империи: парламент, правительство, суд, прокуратура и Синод.

Содержимое вкладок, карточек, подписей и фактов живёт в
``configs/institutions.json``; упакованный снимок
``game/defaults/institutions.json`` служит безопасным фоллбеком. Модуль не
зависит от pygame: он только разбирает и проверяет схему, а также собирает
контекст показателей державы для шаблонов.

## Contents

- **Classes:** [`FundingRules`](#fundingrules), [`InstitutionFunding`](#institutionfunding), [`InstitutionFact`](#institutionfact), [`InstitutionCard`](#institutioncard), [`InstitutionGroup`](#institutiongroup), [`InstitutionTab`](#institutiontab), [`InstitutionCatalog`](#institutioncatalog)
- **Functions:** [`default_funding_levels`](#default_funding_levels), [`clamp_funding_level`](#clamp_funding_level), [`funding_upkeep`](#funding_upkeep), [`funding_effects`](#funding_effects), [`funding_mana_bonus`](#funding_mana_bonus), [`funding_expense_reduction`](#funding_expense_reduction), [`funding_effect_text`](#funding_effect_text), [`funding_level_text`](#funding_level_text), [`funding_status_text`](#funding_status_text), [`funding_upkeep_text`](#funding_upkeep_text), [`funding_card_facts`](#funding_card_facts), [`build_context`](#build_context)
- **Constants:** [`DEFAULT_INSTITUTIONS_DATA`](#default_institutions_data), [`CATALOG`](#catalog)

## Type Diagram

```mermaid
classDiagram
    direction LR
    class FundingRules
    FundingRules : int min_level
    FundingRules : int max_level
    FundingRules : int initial_level
    FundingRules : int step_min
    FundingRules : int step_max
    FundingRules : int step_default
    FundingRules : float max_expense_reduction
    FundingRules : float mana_per_wellbeing
    FundingRules : float mana_per_prestige
    FundingRules : tuple[str, ] effect_order
    FundingRules : dict[str, str] effect_labels
    FundingRules : dict[str, str] effect_formats
    FundingRules : str effects_separator
    FundingRules : str funding_label
    FundingRules : str effect_label
    FundingRules : str level_format
    FundingRules : str upkeep_format
    FundingRules : str funded_format
    FundingRules : str free_label
    FundingRules : str no_effect_label
    FundingRules : str decrease_label
    FundingRules : str increase_label
    FundingRules : str step_cost_format
    FundingRules : str step_label
    class InstitutionFunding
    InstitutionFunding : int upkeep
    InstitutionFunding : dict[str, float] effects
    InstitutionFunding : upkeep_for()
    class InstitutionFact
    InstitutionFact : str label
    InstitutionFact : str value
    InstitutionFact : render()
    class InstitutionCard
    InstitutionCard : str key
    InstitutionCard : str name
    InstitutionCard : str subtitle
    InstitutionCard : str icon
    InstitutionCard : str description
    InstitutionCard : tuple[InstitutionFact, ] facts
    InstitutionCard : tuple[InstitutionFact, ] stats
    InstitutionCard : InstitutionFunding  None funding
    InstitutionCard : str action
    InstitutionCard : str action_label
    InstitutionCard : rendered()
    class InstitutionGroup
    InstitutionGroup : str title
    InstitutionGroup : str description
    InstitutionGroup : int columns
    InstitutionGroup : tuple[InstitutionCard, ] cards
    class InstitutionTab
    InstitutionTab : str key
    InstitutionTab : str title
    InstitutionTab : str subtitle
    InstitutionTab : str icon
    InstitutionTab : str summary
    InstitutionTab : tuple[InstitutionGroup, ] groups
    class InstitutionCatalog
    InstitutionCatalog : dict[str, str] screen
    InstitutionCatalog : FundingRules funding
    InstitutionCatalog : str initial_tab
    InstitutionCatalog : tuple[InstitutionTab, ] tabs
    InstitutionCatalog : tab()
    InstitutionCatalog : tab_keys()
    InstitutionCatalog : funded_cards()
    InstitutionCatalog : card()
```

## Call Graph

Solid arrows stay in this module, dashed arrows leave it.

```mermaid
flowchart LR
    n_game_politics_institutions_py__InstitutionCard_rendered(["InstitutionCard.rendered"])
    n_game_politics_institutions_py__InstitutionFact_render(["InstitutionFact.render"])
    n_game_politics_institutions_py__funding_card_facts(["funding_card_facts"])
    n_game_politics_institutions_py__funding_upkeep(["funding_upkeep"])
    n_game_politics_institutions_py__clamp_funding_level(["clamp_funding_level"])
    n_game_politics_institutions_py__funding_effects(["funding_effects"])
    n_game_politics_institutions_py__funding_mana_bonus(["funding_mana_bonus"])
    n_game_politics_institutions_py__funding_expense_reduction(["funding_expense_reduction"])
    n_game_politics_institutions_py__funding_effect_text(["funding_effect_text"])
    n_game_politics_institutions_py__funding_level_text(["funding_level_text"])
    n_game_politics_institutions_py__funding_status_text(["funding_status_text"])
    n_game_politics_institutions_py__InstitutionFunding_upkeep_for(["InstitutionFunding.upkeep_for"])
    n_game_politics_institutions_py__funding_upkeep_text(["funding_upkeep_text"])
    n_game_politics_institutions_py__build_context(["build_context"])
    n_game_campaign_state_base_py__GameStateBase_get_province["base.GameStateBase.get_province"]
    n_game_politics_institutions_py__InstitutionCard_rendered --> n_game_politics_institutions_py__InstitutionFact_render
    n_game_politics_institutions_py__InstitutionCard_rendered --> n_game_politics_institutions_py__funding_card_facts
    n_game_politics_institutions_py__funding_upkeep --> n_game_politics_institutions_py__clamp_funding_level
    n_game_politics_institutions_py__funding_effects --> n_game_politics_institutions_py__clamp_funding_level
    n_game_politics_institutions_py__funding_mana_bonus --> n_game_politics_institutions_py__funding_effects
    n_game_politics_institutions_py__funding_expense_reduction --> n_game_politics_institutions_py__funding_effects
    n_game_politics_institutions_py__funding_effect_text --> n_game_politics_institutions_py__InstitutionFact_render
    n_game_politics_institutions_py__funding_effect_text --> n_game_politics_institutions_py__clamp_funding_level
    n_game_politics_institutions_py__funding_level_text --> n_game_politics_institutions_py__InstitutionFact_render
    n_game_politics_institutions_py__funding_level_text --> n_game_politics_institutions_py__clamp_funding_level
    n_game_politics_institutions_py__funding_status_text --> n_game_politics_institutions_py__InstitutionFact_render
    n_game_politics_institutions_py__funding_status_text --> n_game_politics_institutions_py__InstitutionFunding_upkeep_for
    n_game_politics_institutions_py__funding_status_text --> n_game_politics_institutions_py__clamp_funding_level
    n_game_politics_institutions_py__funding_upkeep_text --> n_game_politics_institutions_py__InstitutionFact_render
    n_game_politics_institutions_py__funding_upkeep_text --> n_game_politics_institutions_py__InstitutionFunding_upkeep_for
    n_game_politics_institutions_py__funding_upkeep_text --> n_game_politics_institutions_py__clamp_funding_level
    n_game_politics_institutions_py__funding_card_facts --> n_game_politics_institutions_py__funding_effect_text
    n_game_politics_institutions_py__funding_card_facts --> n_game_politics_institutions_py__funding_status_text
    n_game_politics_institutions_py__build_context -.-> n_game_campaign_state_base_py__GameStateBase_get_province
```

## Classes

<a id="fundingrules"></a>

### `FundingRules`

`class` `dataclass` | [game/politics/institutions.py:96](../../game/politics/institutions.py#L96)

Decorators: `@dataclass(frozen=True)`

```python
class FundingRules
```

Правила и подписи финансирования ведомств из JSON.

**Attributes**

| Name | Type | Default | Description |
|---|---|---|---|
| [`min_level`](#fundingrules-min_level) | `int` |  |  |
| [`max_level`](#fundingrules-max_level) | `int` |  |  |
| [`initial_level`](#fundingrules-initial_level) | `int` |  |  |
| [`step_min`](#fundingrules-step_min) | `int` |  |  |
| [`step_max`](#fundingrules-step_max) | `int` |  |  |
| [`step_default`](#fundingrules-step_default) | `int` |  |  |
| [`max_expense_reduction`](#fundingrules-max_expense_reduction) | `float` |  |  |
| [`mana_per_wellbeing`](#fundingrules-mana_per_wellbeing) | `float` |  |  |
| [`mana_per_prestige`](#fundingrules-mana_per_prestige) | `float` |  |  |
| [`effect_order`](#fundingrules-effect_order) | `tuple[str, ...]` |  |  |
| [`effect_labels`](#fundingrules-effect_labels) | `dict[str, str]` |  |  |
| [`effect_formats`](#fundingrules-effect_formats) | `dict[str, str]` |  |  |
| [`effects_separator`](#fundingrules-effects_separator) | `str` |  |  |
| [`funding_label`](#fundingrules-funding_label) | `str` |  |  |
| [`effect_label`](#fundingrules-effect_label) | `str` |  |  |
| [`level_format`](#fundingrules-level_format) | `str` |  |  |
| [`upkeep_format`](#fundingrules-upkeep_format) | `str` |  |  |
| [`funded_format`](#fundingrules-funded_format) | `str` |  |  |
| [`free_label`](#fundingrules-free_label) | `str` |  |  |
| [`no_effect_label`](#fundingrules-no_effect_label) | `str` |  |  |
| [`decrease_label`](#fundingrules-decrease_label) | `str` |  |  |
| [`increase_label`](#fundingrules-increase_label) | `str` |  |  |
| [`step_cost_format`](#fundingrules-step_cost_format) | `str` |  |  |
| [`step_label`](#fundingrules-step_label) | `str` |  |  |
| [`step_placeholder`](#fundingrules-step_placeholder) | `str` |  |  |

---

<a id="institutionfunding"></a>

### `InstitutionFunding`

`class` `dataclass` | [game/politics/institutions.py:127](../../game/politics/institutions.py#L127)

Decorators: `@dataclass(frozen=True)`

```python
class InstitutionFunding
```

Финансирование одного ведомства: содержание за уровень и эффекты.

**Attributes**

| Name | Type | Default | Description |
|---|---|---|---|
| [`upkeep`](#institutionfunding-upkeep) | `int` |  |  |
| [`effects`](#institutionfunding-effects) | `dict[str, float]` |  |  |

**Members**

| Member | Kind | Summary |
|---|---|---|
| [`upkeep_for`](#institutionfunding-upkeep_for) | method | Содержание ведомства за ход при указанном уровне. |

<a id="institutionfunding-upkeep_for"></a>

#### `InstitutionFunding.upkeep_for`

`method` | [game/politics/institutions.py:133](../../game/politics/institutions.py#L133)

```python
def upkeep_for(self, level: int) -> int
```

Содержание ведомства за ход при указанном уровне.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `level` | `int` |  |  |

**Returns:** `int`

*Called by:* [`funding_status_text`](#funding_status_text), [`funding_upkeep_text`](#funding_upkeep_text)

---

<a id="institutionfact"></a>

### `InstitutionFact`

`class` `dataclass` | [game/politics/institutions.py:140](../../game/politics/institutions.py#L140)

Decorators: `@dataclass(frozen=True)`

```python
class InstitutionFact
```

Строка «показатель — значение» в карточке ведомства.

**Attributes**

| Name | Type | Default | Description |
|---|---|---|---|
| [`label`](#institutionfact-label) | `str` |  |  |
| [`value`](#institutionfact-value) | `str` |  |  |

**Members**

| Member | Kind | Summary |
|---|---|---|
| [`render`](#institutionfact-render) | method | Подставляет показатели державы в подпись и значение. |

<a id="institutionfact-render"></a>

#### `InstitutionFact.render`

`method` | [game/politics/institutions.py:146](../../game/politics/institutions.py#L146)

```python
def render(self, context: Mapping[str, Any]) -> tuple[str, str]
```

Подставляет показатели державы в подпись и значение.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `context` | `Mapping[str, Any]` |  |  |

**Returns:** `tuple[str, str]`

*Called by:* [`InstitutionCard.rendered`](#institutioncard-rendered), [`funding_effect_text`](#funding_effect_text), [`funding_level_text`](#funding_level_text), [`funding_status_text`](#funding_status_text), [`funding_upkeep_text`](#funding_upkeep_text)

---

<a id="institutioncard"></a>

### `InstitutionCard`

`class` `dataclass` | [game/politics/institutions.py:156](../../game/politics/institutions.py#L156)

Decorators: `@dataclass(frozen=True)`

```python
class InstitutionCard
```

Карточка ведомства, палаты или министерства.

**Attributes**

| Name | Type | Default | Description |
|---|---|---|---|
| [`key`](#institutioncard-key) | `str` |  |  |
| [`name`](#institutioncard-name) | `str` |  |  |
| [`subtitle`](#institutioncard-subtitle) | `str` |  |  |
| [`icon`](#institutioncard-icon) | `str` |  |  |
| [`description`](#institutioncard-description) | `str` |  |  |
| [`facts`](#institutioncard-facts) | `tuple[InstitutionFact, ...]` |  |  |
| [`stats`](#institutioncard-stats) | `tuple[InstitutionFact, ...]` | `()` |  |
| [`funding`](#institutioncard-funding) | `InstitutionFunding \| None` | `None` |  |
| [`action`](#institutioncard-action) | `str` | `''` |  |
| [`action_label`](#institutioncard-action_label) | `str` | `''` |  |

**Members**

| Member | Kind | Summary |
|---|---|---|
| [`rendered`](#institutioncard-rendered) | method | Тексты карточки с подставленными показателями державы. |

<a id="institutioncard-rendered"></a>

#### `InstitutionCard.rendered`

`method` | [game/politics/institutions.py:170](../../game/politics/institutions.py#L170)

```python
def rendered(self, context: Mapping[str, Any], funding_level: int | None = None) -> dict[str, Any]
```

Тексты карточки с подставленными показателями державы.

Если у карточки есть финансирование и передан его уровень, к фактам
добавляются строки «Финансирование» и «Эффект».

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `context` | `Mapping[str, Any]` |  |  |
| `funding_level` | `int \| None` | `None` |  |

**Returns:** `dict[str, Any]`

*Calls:* [`InstitutionFact.render`](#institutionfact-render), [`funding_card_facts`](#funding_card_facts)

---

<a id="institutiongroup"></a>

### `InstitutionGroup`

`class` `dataclass` | [game/politics/institutions.py:197](../../game/politics/institutions.py#L197)

Decorators: `@dataclass(frozen=True)`

```python
class InstitutionGroup
```

Группа однотипных ведомств (палаты, республиканские/провинциальные).

**Attributes**

| Name | Type | Default | Description |
|---|---|---|---|
| [`title`](#institutiongroup-title) | `str` |  |  |
| [`description`](#institutiongroup-description) | `str` |  |  |
| [`columns`](#institutiongroup-columns) | `int` |  |  |
| [`cards`](#institutiongroup-cards) | `tuple[InstitutionCard, ...]` |  |  |

---

<a id="institutiontab"></a>

### `InstitutionTab`

`class` `dataclass` | [game/politics/institutions.py:207](../../game/politics/institutions.py#L207)

Decorators: `@dataclass(frozen=True)`

```python
class InstitutionTab
```

Вкладка ключевого ведомства со сводкой и группами карточек.

**Attributes**

| Name | Type | Default | Description |
|---|---|---|---|
| [`key`](#institutiontab-key) | `str` |  |  |
| [`title`](#institutiontab-title) | `str` |  |  |
| [`subtitle`](#institutiontab-subtitle) | `str` |  |  |
| [`icon`](#institutiontab-icon) | `str` |  |  |
| [`summary`](#institutiontab-summary) | `str` |  |  |
| [`groups`](#institutiontab-groups) | `tuple[InstitutionGroup, ...]` |  |  |

---

<a id="institutioncatalog"></a>

### `InstitutionCatalog`

`class` `dataclass` | [game/politics/institutions.py:219](../../game/politics/institutions.py#L219)

Decorators: `@dataclass(frozen=True)`

```python
class InstitutionCatalog
```

Проверенный справочник вкладок и карточек ведомств.

**Attributes**

| Name | Type | Default | Description |
|---|---|---|---|
| [`screen`](#institutioncatalog-screen) | `dict[str, str]` |  |  |
| [`funding`](#institutioncatalog-funding) | `FundingRules` |  |  |
| [`initial_tab`](#institutioncatalog-initial_tab) | `str` |  |  |
| [`tabs`](#institutioncatalog-tabs) | `tuple[InstitutionTab, ...]` |  |  |

**Members**

| Member | Kind | Summary |
|---|---|---|
| [`tab`](#institutioncatalog-tab) | method | Вкладка по ключу. |
| [`tab_keys`](#institutioncatalog-tab_keys) | property | Ключи вкладок в порядке JSON. |
| [`funded_cards`](#institutioncatalog-funded_cards) | method | Все ведомства, доступные для финансирования, в порядке JSON. |
| [`card`](#institutioncatalog-card) | method | Карточка ведомства по ключу или ``None``. |

<a id="institutioncatalog-tab"></a>

#### `InstitutionCatalog.tab`

`method` | [game/politics/institutions.py:227](../../game/politics/institutions.py#L227)

```python
def tab(self, key: str) -> InstitutionTab
```

Вкладка по ключу.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `key` | `str` |  |  |

**Returns:** `InstitutionTab`

**Raises**

- `KeyError`: (raised in the body, not documented)

<a id="institutioncatalog-tab_keys"></a>

#### `InstitutionCatalog.tab_keys`

`property` | [game/politics/institutions.py:236](../../game/politics/institutions.py#L236)

Decorators: `@property`

```python
def tab_keys(self) -> tuple[str, ...]
```

Ключи вкладок в порядке JSON.

**Returns:** `tuple[str, ...]`

<a id="institutioncatalog-funded_cards"></a>

#### `InstitutionCatalog.funded_cards`

`method` | [game/politics/institutions.py:241](../../game/politics/institutions.py#L241)

```python
def funded_cards(self) -> tuple[InstitutionCard, ...]
```

Все ведомства, доступные для финансирования, в порядке JSON.

**Returns:** `tuple[InstitutionCard, ...]`

<a id="institutioncatalog-card"></a>

#### `InstitutionCatalog.card`

`method` | [game/politics/institutions.py:252](../../game/politics/institutions.py#L252)

```python
def card(self, key: str) -> InstitutionCard | None
```

Карточка ведомства по ключу или ``None``.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `key` | `str` |  |  |

**Returns:** `InstitutionCard | None`

---

## Functions

<a id="default_funding_levels"></a>

### `default_funding_levels`

`function` | [game/politics/institutions.py:647](../../game/politics/institutions.py#L647)

```python
def default_funding_levels() -> dict[str, int]
```

Начальные уровни финансирования для всех платных ведомств.

**Returns:** `dict[str, int]`

---

<a id="clamp_funding_level"></a>

### `clamp_funding_level`

`function` | [game/politics/institutions.py:654](../../game/politics/institutions.py#L654)

```python
def clamp_funding_level(level: int) -> int
```

Ограничивает уровень финансирования допустимыми границами.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `level` | `int` |  |  |

**Returns:** `int`

*Called by:* [`funding_effect_text`](#funding_effect_text), [`funding_effects`](#funding_effects), [`funding_level_text`](#funding_level_text), [`funding_status_text`](#funding_status_text), [`funding_upkeep`](#funding_upkeep), [`funding_upkeep_text`](#funding_upkeep_text)

---

<a id="funding_upkeep"></a>

### `funding_upkeep`

`function` | [game/politics/institutions.py:661](../../game/politics/institutions.py#L661)

```python
def funding_upkeep(levels: Mapping[str, int]) -> int
```

Суммарное содержание финансируемых ведомств за ход.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `levels` | `Mapping[str, int]` |  |  |

**Returns:** `int`

*Calls:* [`clamp_funding_level`](#clamp_funding_level)

---

<a id="funding_effects"></a>

### `funding_effects`

`function` | [game/politics/institutions.py:675](../../game/politics/institutions.py#L675)

```python
def funding_effects(levels: Mapping[str, int]) -> dict[str, float]
```

Суммарные эффекты ведомств по всем направлениям.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `levels` | `Mapping[str, int]` |  |  |

**Returns:** `dict[str, float]`

*Calls:* [`clamp_funding_level`](#clamp_funding_level)

*Called by:* [`funding_expense_reduction`](#funding_expense_reduction), [`funding_mana_bonus`](#funding_mana_bonus)

---

<a id="funding_mana_bonus"></a>

### `funding_mana_bonus`

`function` | [game/politics/institutions.py:694](../../game/politics/institutions.py#L694)

```python
def funding_mana_bonus(levels: Mapping[str, int]) -> int
```

Прибавка маны за ход от благополучия народа и престижа державы.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `levels` | `Mapping[str, int]` |  |  |

**Returns:** `int`

*Calls:* [`funding_effects`](#funding_effects)

---

<a id="funding_expense_reduction"></a>

### `funding_expense_reduction`

`function` | [game/politics/institutions.py:706](../../game/politics/institutions.py#L706)

```python
def funding_expense_reduction(levels: Mapping[str, int]) -> float
```

Доля экономии общих расходов благодаря эффективной работе ведомств.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `levels` | `Mapping[str, int]` |  |  |

**Returns:** `float`

*Calls:* [`funding_effects`](#funding_effects)

---

<a id="funding_effect_text"></a>

### `funding_effect_text`

`function` | [game/politics/institutions.py:714](../../game/politics/institutions.py#L714)

```python
def funding_effect_text(card: InstitutionCard, level: int | None = None) -> str
```

Человекочитаемый эффект ведомства при текущем уровне.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `card` | `InstitutionCard` |  |  |
| `level` | `int \| None` | `None` |  |

**Returns:** `str`

*Calls:* [`InstitutionFact.render`](#institutionfact-render), [`clamp_funding_level`](#clamp_funding_level)

*Called by:* [`funding_card_facts`](#funding_card_facts)

---

<a id="funding_level_text"></a>

### `funding_level_text`

`function` | [game/politics/institutions.py:743](../../game/politics/institutions.py#L743)

```python
def funding_level_text(card: InstitutionCard, level: int) -> str
```

Строка уровня финансирования ведомства.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `card` | `InstitutionCard` |  |  |
| `level` | `int` |  |  |

**Returns:** `str`

*Calls:* [`InstitutionFact.render`](#institutionfact-render), [`clamp_funding_level`](#clamp_funding_level)

---

<a id="funding_status_text"></a>

### `funding_status_text`

`function` | [game/politics/institutions.py:754](../../game/politics/institutions.py#L754)

```python
def funding_status_text(card: InstitutionCard, level: int) -> str
```

Короткая строка состояния финансирования для карточки ведомства.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `card` | `InstitutionCard` |  |  |
| `level` | `int` |  |  |

**Returns:** `str`

*Calls:* [`InstitutionFact.render`](#institutionfact-render), [`InstitutionFunding.upkeep_for`](#institutionfunding-upkeep_for), [`clamp_funding_level`](#clamp_funding_level)

*Called by:* [`funding_card_facts`](#funding_card_facts)

---

<a id="funding_upkeep_text"></a>

### `funding_upkeep_text`

`function` | [game/politics/institutions.py:772](../../game/politics/institutions.py#L772)

```python
def funding_upkeep_text(card: InstitutionCard, level: int) -> str
```

Строка содержания ведомства за ход при уровне ``level``.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `card` | `InstitutionCard` |  |  |
| `level` | `int` |  |  |

**Returns:** `str`

*Calls:* [`InstitutionFact.render`](#institutionfact-render), [`InstitutionFunding.upkeep_for`](#institutionfunding-upkeep_for), [`clamp_funding_level`](#clamp_funding_level)

---

<a id="funding_card_facts"></a>

### `funding_card_facts`

`function` | [game/politics/institutions.py:785](../../game/politics/institutions.py#L785)

```python
def funding_card_facts(card: InstitutionCard, level: int) -> list[tuple[str, str]]
```

Дополнительные строки карточки: финансирование и эффект.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `card` | `InstitutionCard` |  |  |
| `level` | `int` |  |  |

**Returns:** `list[tuple[str, str]]`

*Calls:* [`funding_effect_text`](#funding_effect_text), [`funding_status_text`](#funding_status_text)

*Called by:* [`InstitutionCard.rendered`](#institutioncard-rendered)

---

<a id="build_context"></a>

### `build_context`

`function` | [game/politics/institutions.py:799](../../game/politics/institutions.py#L799)

```python
def build_context(state: GameState) -> dict[str, str]
```

Показатели партии для шаблонов ведомств.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `state` | `GameState` |  |  |

**Returns:** `dict[str, str]`

*Calls:* [`GameStateBase.get_province`](game.campaign.state.base.py.md#gamestatebase-get_province)

---

## Constants

<a id="default_institutions_data"></a>

### `DEFAULT_INSTITUTIONS_DATA`

`constant` | [game/politics/institutions.py:32](../../game/politics/institutions.py#L32)

```python
DEFAULT_INSTITUTIONS_DATA: dict[str, Any] = load_packaged('institutions')
```

---

<a id="catalog"></a>

### `CATALOG`

`constant` | [game/politics/institutions.py:624](../../game/politics/institutions.py#L624)

```python
CATALOG
```

---
