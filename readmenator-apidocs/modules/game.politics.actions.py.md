# `game.politics.actions`

> Source: [game/politics/actions.py:1](../../game/politics/actions.py#L1) | language `py` | coverage 100.0% | [API index](../index.md)

Политические действия Империи: указы, законы, суд и шкалы поддержки.

Каталог читает ``configs/politics.json``; упакованный снимок
``game/defaults/politics.json`` служит безопасным фоллбеком. Модуль проверяет
ключи и режимы принятия действий, платные стоимости (золото и/или мана),
риск судебной отмены в диапазоне ``0..1``, сроки проверки Верховным Судом,
уникальность ключей и иконок, а также структуру шкал поддержки и правил суда.
Тексты, цены, риски, пороги и эффекты меняются только правкой JSON. Модуль
не зависит от pygame.

## Contents

- **Classes:** [`SupportCategory`](#supportcategory), [`SupportInstitution`](#supportinstitution), [`RecalculationRules`](#recalculationrules), [`SupportRules`](#supportrules), [`CourtRules`](#courtrules), [`PoliticalAction`](#politicalaction), [`PoliticsCatalog`](#politicscatalog)
- **Functions:** [`actions_for_mode`](#actions_for_mode), [`initial_support_people`](#initial_support_people), [`initial_support_institutions`](#initial_support_institutions), [`build_context`](#build_context)
- **Constants:** [`DEFAULT_POLITICS_DATA`](#default_politics_data), [`CATALOG`](#catalog)

## Type Diagram

```mermaid
classDiagram
    direction LR
    class SupportCategory
    SupportCategory : str key
    SupportCategory : str label
    SupportCategory : str icon
    SupportCategory : float initial
    class SupportInstitution
    SupportInstitution : str key
    SupportInstitution : str label
    SupportInstitution : str icon
    SupportInstitution : float initial
    SupportInstitution : bool elected
    SupportInstitution : dict[str, float] weights
    class RecalculationRules
    RecalculationRules : int period_turns
    RecalculationRules : int period_years
    RecalculationRules : bool equal_votes
    RecalculationRules : float support_threshold
    RecalculationRules : float max_shift
    RecalculationRules : float shift_divisor
    RecalculationRules : tuple[str, ] institutions
    RecalculationRules : tuple[str, ] action_only_institutions
    class SupportRules
    SupportRules : float min
    SupportRules : float max
    SupportRules : str value_format
    SupportRules : str delta_format
    SupportRules : tuple[str, ] people_order
    SupportRules : dict[str, SupportCategory] people
    SupportRules : tuple[str, ] institution_order
    SupportRules : dict[str, SupportInstitution] institutions
    SupportRules : RecalculationRules recalculation
    class CourtRules
    CourtRules : int review_turns_default
    CourtRules : int review_turns_min
    CourtRules : int review_turns_max
    CourtRules : str decision_salt
    CourtRules : int decision_precision
    CourtRules : float risk_min
    CourtRules : float risk_max
    CourtRules : int overturn_money_penalty
    CourtRules : dict[str, int] overturn_support_people
    CourtRules : dict[str, int] overturn_support_institutions
    CourtRules : dict[str, str] status_labels
    CourtRules : dict[str, str] decision_texts
    CourtRules : roll()
    CourtRules : should_overturn()
    class PoliticalAction
    PoliticalAction : str key
    PoliticalAction : str name
    PoliticalAction : str description
    PoliticalAction : str icon
    PoliticalAction : int money_cost
    PoliticalAction : int mana_cost
    PoliticalAction : tuple[str, ] modes
    PoliticalAction : bool decree_allowed
    PoliticalAction : bool law_required
    PoliticalAction : float unconstitutional_risk
    PoliticalAction : int review_turns
    PoliticalAction : dict[str, int] people_support
    PoliticalAction : dict[str, int] institution_support
    PoliticalAction : dict[str, float] rule_effects
    class PoliticsCatalog
    PoliticsCatalog : dict[str, str] screen
    PoliticsCatalog : dict[str, str] mode_labels
    PoliticsCatalog : dict[str, str] faction_level_labels
    PoliticsCatalog : SupportRules support
    PoliticsCatalog : dict[str, PoliticalAction] actions
    PoliticsCatalog : tuple[str, ] action_order
    PoliticsCatalog : CourtRules court
    PoliticsCatalog : FactionRules factions
    PoliticsCatalog : CoupRules coup
    PoliticsCatalog : dict[str, str] reasons
    PoliticsCatalog : dict[str, str] messages
    PoliticsCatalog : action_keys()
    PoliticsCatalog : action()
```

## Call Graph

Solid arrows stay in this module, dashed arrows leave it.

```mermaid
flowchart LR
    n_game_politics_actions_py__CourtRules_should_overturn(["CourtRules.should_overturn"])
    n_game_politics_actions_py__CourtRules_roll(["CourtRules.roll"])
    n_game_politics_actions_py__build_context(["build_context"])
    n_game_campaign_state_base_py__GameStateBase_active_political_acts["base.GameStateBase.active_political_acts"]
    n_game_politics_factions_state_py__GameStateFactionsMixin_discontent_faction_count["state.GameStateFactionsMixin.discontent_faction_count"]
    n_game_politics_actions_py__CourtRules_should_overturn --> n_game_politics_actions_py__CourtRules_roll
    n_game_politics_actions_py__build_context -.-> n_game_campaign_state_base_py__GameStateBase_active_political_acts
    n_game_politics_actions_py__build_context -.-> n_game_politics_factions_state_py__GameStateFactionsMixin_discontent_faction_count
```

## Classes

<a id="supportcategory"></a>

### `SupportCategory`

`class` `dataclass` | [game/politics/actions.py:149](../../game/politics/actions.py#L149)

Decorators: `@dataclass(frozen=True)`

```python
class SupportCategory
```

Народная категория на шкале поддержки.

**Attributes**

| Name | Type | Default | Description |
|---|---|---|---|
| [`key`](#supportcategory-key) | `str` |  |  |
| [`label`](#supportcategory-label) | `str` |  |  |
| [`icon`](#supportcategory-icon) | `str` |  |  |
| [`initial`](#supportcategory-initial) | `float` |  |  |

---

<a id="supportinstitution"></a>

### `SupportInstitution`

`class` `dataclass` | [game/politics/actions.py:159](../../game/politics/actions.py#L159)

Decorators: `@dataclass(frozen=True)`

```python
class SupportInstitution
```

Институт на шкале поддержки и его веса влияния категорий.

**Attributes**

| Name | Type | Default | Description |
|---|---|---|---|
| [`key`](#supportinstitution-key) | `str` |  |  |
| [`label`](#supportinstitution-label) | `str` |  |  |
| [`icon`](#supportinstitution-icon) | `str` |  |  |
| [`initial`](#supportinstitution-initial) | `float` |  |  |
| [`elected`](#supportinstitution-elected) | `bool` |  |  |
| [`weights`](#supportinstitution-weights) | `dict[str, float]` |  |  |

---

<a id="recalculationrules"></a>

### `RecalculationRules`

`class` `dataclass` | [game/politics/actions.py:171](../../game/politics/actions.py#L171)

Decorators: `@dataclass(frozen=True)`

```python
class RecalculationRules
```

Правила планового пересчёта поддержки выборных институтов.

**Attributes**

| Name | Type | Default | Description |
|---|---|---|---|
| [`period_turns`](#recalculationrules-period_turns) | `int` |  |  |
| [`period_years`](#recalculationrules-period_years) | `int` |  |  |
| [`equal_votes`](#recalculationrules-equal_votes) | `bool` |  |  |
| [`support_threshold`](#recalculationrules-support_threshold) | `float` |  |  |
| [`max_shift`](#recalculationrules-max_shift) | `float` |  |  |
| [`shift_divisor`](#recalculationrules-shift_divisor) | `float` |  |  |
| [`institutions`](#recalculationrules-institutions) | `tuple[str, ...]` |  |  |
| [`action_only_institutions`](#recalculationrules-action_only_institutions) | `tuple[str, ...]` |  |  |

---

<a id="supportrules"></a>

### `SupportRules`

`class` `dataclass` | [game/politics/actions.py:185](../../game/politics/actions.py#L185)

Decorators: `@dataclass(frozen=True)`

```python
class SupportRules
```

Шкалы поддержки народа и институтов из JSON.

**Attributes**

| Name | Type | Default | Description |
|---|---|---|---|
| [`min`](#supportrules-min) | `float` |  |  |
| [`max`](#supportrules-max) | `float` |  |  |
| [`value_format`](#supportrules-value_format) | `str` |  |  |
| [`delta_format`](#supportrules-delta_format) | `str` |  |  |
| [`people_order`](#supportrules-people_order) | `tuple[str, ...]` |  |  |
| [`people`](#supportrules-people) | `dict[str, SupportCategory]` |  |  |
| [`institution_order`](#supportrules-institution_order) | `tuple[str, ...]` |  |  |
| [`institutions`](#supportrules-institutions) | `dict[str, SupportInstitution]` |  |  |
| [`recalculation`](#supportrules-recalculation) | `RecalculationRules` |  |  |

---

<a id="courtrules"></a>

### `CourtRules`

`class` `dataclass` | [game/politics/actions.py:200](../../game/politics/actions.py#L200)

Decorators: `@dataclass(frozen=True)`

```python
class CourtRules
```

Правила судебной проверки указов и последствий отмены.

**Attributes**

| Name | Type | Default | Description |
|---|---|---|---|
| [`review_turns_default`](#courtrules-review_turns_default) | `int` |  |  |
| [`review_turns_min`](#courtrules-review_turns_min) | `int` |  |  |
| [`review_turns_max`](#courtrules-review_turns_max) | `int` |  |  |
| [`decision_salt`](#courtrules-decision_salt) | `str` |  |  |
| [`decision_precision`](#courtrules-decision_precision) | `int` |  |  |
| [`risk_min`](#courtrules-risk_min) | `float` |  |  |
| [`risk_max`](#courtrules-risk_max) | `float` |  |  |
| [`overturn_money_penalty`](#courtrules-overturn_money_penalty) | `int` |  |  |
| [`overturn_support_people`](#courtrules-overturn_support_people) | `dict[str, int]` |  |  |
| [`overturn_support_institutions`](#courtrules-overturn_support_institutions) | `dict[str, int]` |  |  |
| [`status_labels`](#courtrules-status_labels) | `dict[str, str]` |  |  |
| [`decision_texts`](#courtrules-decision_texts) | `dict[str, str]` |  |  |

**Members**

| Member | Kind | Summary |
|---|---|---|
| [`roll`](#courtrules-roll) | method | Детерминированный жребий по сохранённым полям акта. |
| [`should_overturn`](#courtrules-should_overturn) | method | Признаёт ли суд указ незаконным при риске из JSON. |

<a id="courtrules-roll"></a>

#### `CourtRules.roll`

`method` | [game/politics/actions.py:216](../../game/politics/actions.py#L216)

```python
def roll(self, action_key: str, enacted_turn: int, review_turn: int) -> int
```

Детерминированный жребий по сохранённым полям акта.

Не использует ``random`` и не зависит от порядка вызовов: одно и то
же действие с теми же ходами вступления и проверки всегда даёт один
результат, в том числе после сохранения и загрузки.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `action_key` | `str` |  |  |
| `enacted_turn` | `int` |  |  |
| `review_turn` | `int` |  |  |

**Returns:** `int`

*Called by:* [`CourtRules.should_overturn`](#courtrules-should_overturn)

<a id="courtrules-should_overturn"></a>

#### `CourtRules.should_overturn`

`method` | [game/politics/actions.py:233](../../game/politics/actions.py#L233)

```python
def should_overturn(self, action_key: str, risk: float, enacted_turn: int, review_turn: int) -> bool
```

Признаёт ли суд указ незаконным при риске из JSON.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `action_key` | `str` |  |  |
| `risk` | `float` |  |  |
| `enacted_turn` | `int` |  |  |
| `review_turn` | `int` |  |  |

**Returns:** `bool`

*Calls:* [`CourtRules.roll`](#courtrules-roll)

---

<a id="politicalaction"></a>

### `PoliticalAction`

`class` `dataclass` | [game/politics/actions.py:251](../../game/politics/actions.py#L251)

Decorators: `@dataclass(frozen=True)`

```python
class PoliticalAction
```

Политическое действие: цена, режимы принятия, риск и эффекты.

**Attributes**

| Name | Type | Default | Description |
|---|---|---|---|
| [`key`](#politicalaction-key) | `str` |  |  |
| [`name`](#politicalaction-name) | `str` |  |  |
| [`description`](#politicalaction-description) | `str` |  |  |
| [`icon`](#politicalaction-icon) | `str` |  |  |
| [`money_cost`](#politicalaction-money_cost) | `int` |  |  |
| [`mana_cost`](#politicalaction-mana_cost) | `int` |  |  |
| [`modes`](#politicalaction-modes) | `tuple[str, ...]` |  |  |
| [`decree_allowed`](#politicalaction-decree_allowed) | `bool` |  |  |
| [`law_required`](#politicalaction-law_required) | `bool` |  |  |
| [`unconstitutional_risk`](#politicalaction-unconstitutional_risk) | `float` |  |  |
| [`review_turns`](#politicalaction-review_turns) | `int` |  |  |
| [`people_support`](#politicalaction-people_support) | `dict[str, int]` |  |  |
| [`institution_support`](#politicalaction-institution_support) | `dict[str, int]` |  |  |
| [`rule_effects`](#politicalaction-rule_effects) | `dict[str, float]` |  |  |

---

<a id="politicscatalog"></a>

### `PoliticsCatalog`

`class` `dataclass` | [game/politics/actions.py:271](../../game/politics/actions.py#L271)

Decorators: `@dataclass(frozen=True)`

```python
class PoliticsCatalog
```

Проверенный справочник политики: экран, поддержка, действия и суд.

**Attributes**

| Name | Type | Default | Description |
|---|---|---|---|
| [`screen`](#politicscatalog-screen) | `dict[str, str]` |  |  |
| [`mode_labels`](#politicscatalog-mode_labels) | `dict[str, str]` |  |  |
| [`faction_level_labels`](#politicscatalog-faction_level_labels) | `dict[str, str]` |  |  |
| [`support`](#politicscatalog-support) | `SupportRules` |  |  |
| [`actions`](#politicscatalog-actions) | `dict[str, PoliticalAction]` |  |  |
| [`action_order`](#politicscatalog-action_order) | `tuple[str, ...]` |  |  |
| [`court`](#politicscatalog-court) | `CourtRules` |  |  |
| [`factions`](#politicscatalog-factions) | `FactionRules` |  |  |
| [`coup`](#politicscatalog-coup) | `CoupRules` |  |  |
| [`reasons`](#politicscatalog-reasons) | `dict[str, str]` |  |  |
| [`messages`](#politicscatalog-messages) | `dict[str, str]` |  |  |

**Members**

| Member | Kind | Summary |
|---|---|---|
| [`action_keys`](#politicscatalog-action_keys) | property | Ключи действий в порядке JSON. |
| [`action`](#politicscatalog-action) | method | Действие по ключу или ``None``. |

<a id="politicscatalog-action_keys"></a>

#### `PoliticsCatalog.action_keys`

`property` | [game/politics/actions.py:287](../../game/politics/actions.py#L287)

Decorators: `@property`

```python
def action_keys(self) -> tuple[str, ...]
```

Ключи действий в порядке JSON.

**Returns:** `tuple[str, ...]`

<a id="politicscatalog-action"></a>

#### `PoliticsCatalog.action`

`method` | [game/politics/actions.py:292](../../game/politics/actions.py#L292)

```python
def action(self, key: str) -> PoliticalAction | None
```

Действие по ключу или ``None``.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `key` | `str` |  |  |

**Returns:** `PoliticalAction | None`

---

## Functions

<a id="actions_for_mode"></a>

### `actions_for_mode`

`function` | [game/politics/actions.py:912](../../game/politics/actions.py#L912)

```python
def actions_for_mode(mode: str) -> tuple[PoliticalAction, ...]
```

Политические действия, доступные в указанном режиме принятия.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `mode` | `str` |  |  |

**Returns:** `tuple[PoliticalAction, ...]`

**Raises**

- `ValueError`: (raised in the body, not documented)

---

<a id="initial_support_people"></a>

### `initial_support_people`

`function` | [game/politics/actions.py:930](../../game/politics/actions.py#L930)

```python
def initial_support_people() -> dict[str, float]
```

Стартовые значения шкал народных категорий из ``politics.json``.

**Returns:** `dict[str, float]`

---

<a id="initial_support_institutions"></a>

### `initial_support_institutions`

`function` | [game/politics/actions.py:940](../../game/politics/actions.py#L940)

```python
def initial_support_institutions() -> dict[str, float]
```

Стартовые значения шкал институтов из ``politics.json``.

**Returns:** `dict[str, float]`

---

<a id="build_context"></a>

### `build_context`

`function` | [game/politics/actions.py:950](../../game/politics/actions.py#L950)

```python
def build_context(state: GameState) -> dict[str, str]
```

Показатели партии и счётчики политики для шаблонов экрана.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `state` | `GameState` |  |  |

**Returns:** `dict[str, str]`

*Calls:* [`GameStateBase.active_political_acts`](game.campaign.state.base.py.md#gamestatebase-active_political_acts), [`GameStateFactionsMixin.discontent_faction_count`](game.politics.factions.state.py.md#gamestatefactionsmixin-discontent_faction_count)

---

## Constants

<a id="default_politics_data"></a>

### `DEFAULT_POLITICS_DATA`

`constant` | [game/politics/actions.py:41](../../game/politics/actions.py#L41)

```python
DEFAULT_POLITICS_DATA: dict[str, Any] = load_packaged('politics')
```

---

<a id="catalog"></a>

### `CATALOG`

`constant` | [game/politics/actions.py:904](../../game/politics/actions.py#L904)

```python
CATALOG
```

---
