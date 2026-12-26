# `game.agents.fsm`

> Source: [game/agents/fsm.py:1](../../game/agents/fsm.py#L1) | language `py` | coverage 100.0% | [API index](../index.md)

Конечный автомат (FSM) для офлайн-советника: сценарии из JSON.

Модуль заменяет обращение к языковой модели заранее заданными переходами и
ответами. Все сценарии, ключевые слова, ветвления, условия и тексты лежат в
``configs/council.json``; код только разбирает схему, переключает состояния и
подставляет текущие показатели державы. Модуль не зависит от pygame.

## Contents

- **Classes:** [`FsmCondition`](#fsmcondition), [`FsmLine`](#fsmline), [`FsmTransition`](#fsmtransition), [`FsmScenario`](#fsmscenario), [`FsmState`](#fsmstate), [`FsmCatalog`](#fsmcatalog), [`FiniteStateMachine`](#finitestatemachine)
- **Functions:** [`build_context`](#build_context)
- **Constants:** [`DEFAULT_COUNCIL_DATA`](#default_council_data), [`CATALOG`](#catalog)

## Type Diagram

```mermaid
classDiagram
    direction LR
    class FsmCondition
    FsmCondition : str key
    FsmCondition : str op
    FsmCondition : float  str value
    FsmCondition : matches()
    class FsmLine
    FsmLine : str text
    FsmLine : FsmCondition  None when
    FsmLine : render()
    class FsmTransition
    FsmTransition : str target
    FsmTransition : tuple[str, ] keywords
    FsmTransition : str label
    FsmTransition : matches()
    class FsmScenario
    FsmScenario : str key
    FsmScenario : str label
    FsmScenario : str entry
    FsmScenario : tuple[str, ] keywords
    FsmScenario : str description
    FsmScenario : transition()
    FsmScenario : matches()
    class FsmState
    FsmState : str key
    FsmState : str label
    FsmState : tuple[FsmLine, ] lines
    FsmState : tuple[FsmTransition, ] transitions
    FsmState : reply()
    FsmState : match()
    class FsmCatalog
    FsmCatalog : dict[str, str] screen
    FsmCatalog : str greeting
    FsmCatalog : str initial_state
    FsmCatalog : tuple[FsmScenario, ] scenarios
    FsmCatalog : dict[str, FsmState] states
    FsmCatalog : tuple[FsmTransition, ] global_transitions
    FsmCatalog : str fallback
    FsmCatalog : state()
    FsmCatalog : scenario_for()
    class FiniteStateMachine
    FiniteStateMachine : __init__()
    FiniteStateMachine : state()
    FiniteStateMachine : is_initial()
    FiniteStateMachine : reset()
    FiniteStateMachine : options()
    FiniteStateMachine : choose()
    FiniteStateMachine : handle()
```

## Call Graph

Solid arrows stay in this module, dashed arrows leave it.

```mermaid
flowchart LR
    n_game_agents_fsm_py__FsmLine_render(["FsmLine.render"])
    n_game_agents_fsm_py__FsmCondition_matches(["FsmCondition.matches"])
    n_game_agents_fsm_py__FsmScenario_transition(["FsmScenario.transition"])
    n_game_agents_fsm_py__FsmTransition(["FsmTransition"])
    n_game_agents_fsm_py__FsmScenario_matches(["FsmScenario.matches"])
    n_game_agents_fsm_py__FiniteStateMachine_handle(["FiniteStateMachine.handle"])
    n_game_agents_fsm_py__FiniteStateMachine_choose(["FiniteStateMachine.choose"])
    n_game_agents_fsm_py__build_context(["build_context"])
    n_game_campaign_spells_py__active_spell_status["spells.active_spell_status"]
    n_game_campaign_state_actions_py__GameStateActions_spell_block_reason["actions.GameStateActions.spell_block_reason"]
    n_game_campaign_state_base_py__GameStateBase_army_power["base.GameStateBase.army_power"]
    n_game_campaign_state_base_py__GameStateBase_army_upkeep["base.GameStateBase.army_upkeep"]
    n_game_campaign_state_base_py__GameStateBase_effective_nation_army["base.GameStateBase.effective_nation_army"]
    n_game_campaign_state_base_py__GameStateBase_expense_saving["base.GameStateBase.expense_saving"]
    n_game_campaign_state_base_py__GameStateBase_funding_upkeep["base.GameStateBase.funding_upkeep"]
    n_game_campaign_state_base_py__GameStateBase_mana_regen["base.GameStateBase.mana_regen"]
    n_game_campaign_state_base_py__GameStateBase_strongest_foreign["base.GameStateBase.strongest_foreign"]
    n_game_campaign_state_base_py__GameStateBase_tax_income_preview["base.GameStateBase.tax_income_preview"]
    n_game_campaign_state_base_py__GameStateBase_total_expenses["base.GameStateBase.total_expenses"]
    n_game_world_nations_py__nation_name["nations.nation_name"]
    n_game_agents_fsm_py__FsmLine_render --> n_game_agents_fsm_py__FsmCondition_matches
    n_game_agents_fsm_py__FsmScenario_transition --> n_game_agents_fsm_py__FsmTransition
    n_game_agents_fsm_py__FsmScenario_matches --> n_game_agents_fsm_py__FsmScenario_transition
    n_game_agents_fsm_py__FiniteStateMachine_handle --> n_game_agents_fsm_py__FiniteStateMachine_choose
    n_game_agents_fsm_py__FiniteStateMachine_handle --> n_game_agents_fsm_py__FsmLine_render
    n_game_agents_fsm_py__build_context -.-> n_game_campaign_spells_py__active_spell_status
    n_game_agents_fsm_py__build_context -.-> n_game_campaign_state_actions_py__GameStateActions_spell_block_reason
    n_game_agents_fsm_py__build_context -.-> n_game_campaign_state_base_py__GameStateBase_army_power
    n_game_agents_fsm_py__build_context -.-> n_game_campaign_state_base_py__GameStateBase_army_upkeep
    n_game_agents_fsm_py__build_context -.-> n_game_campaign_state_base_py__GameStateBase_effective_nation_army
    n_game_agents_fsm_py__build_context -.-> n_game_campaign_state_base_py__GameStateBase_expense_saving
    n_game_agents_fsm_py__build_context -.-> n_game_campaign_state_base_py__GameStateBase_funding_upkeep
    n_game_agents_fsm_py__build_context -.-> n_game_campaign_state_base_py__GameStateBase_mana_regen
    n_game_agents_fsm_py__build_context -.-> n_game_campaign_state_base_py__GameStateBase_strongest_foreign
    n_game_agents_fsm_py__build_context -.-> n_game_campaign_state_base_py__GameStateBase_tax_income_preview
    n_game_agents_fsm_py__build_context -.-> n_game_campaign_state_base_py__GameStateBase_total_expenses
    n_game_agents_fsm_py__build_context -.-> n_game_world_nations_py__nation_name
```

## Classes

<a id="fsmcondition"></a>

### `FsmCondition`

`class` `dataclass` | [game/agents/fsm.py:93](../../game/agents/fsm.py#L93)

Decorators: `@dataclass(frozen=True)`

```python
class FsmCondition
```

Условие показа строки ответа по показателю из контекста.

**Attributes**

| Name | Type | Default | Description |
|---|---|---|---|
| [`key`](#fsmcondition-key) | `str` |  |  |
| [`op`](#fsmcondition-op) | `str` |  |  |
| [`value`](#fsmcondition-value) | `float \| str` |  |  |

**Members**

| Member | Kind | Summary |
|---|---|---|
| [`matches`](#fsmcondition-matches) | method | Выполняется ли условие при текущем контексте. |

<a id="fsmcondition-matches"></a>

#### `FsmCondition.matches`

`method` | [game/agents/fsm.py:100](../../game/agents/fsm.py#L100)

```python
def matches(self, context: Mapping[str, Any]) -> bool
```

Выполняется ли условие при текущем контексте.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `context` | `Mapping[str, Any]` |  |  |

**Returns:** `bool`

*Called by:* [`FsmLine.render`](#fsmline-render)

---

<a id="fsmline"></a>

### `FsmLine`

`class` `dataclass` | [game/agents/fsm.py:122](../../game/agents/fsm.py#L122)

Decorators: `@dataclass(frozen=True)`

```python
class FsmLine
```

Строка ответа состояния: безусловная или с условием `[`when`](#fsmline-when)`.

**Attributes**

| Name | Type | Default | Description |
|---|---|---|---|
| [`text`](#fsmline-text) | `str` |  |  |
| [`when`](#fsmline-when) | `FsmCondition \| None` | `None` |  |

**Members**

| Member | Kind | Summary |
|---|---|---|
| [`render`](#fsmline-render) | method | Текст строки или ``None``, если условие не выполнено. |

<a id="fsmline-render"></a>

#### `FsmLine.render`

`method` | [game/agents/fsm.py:128](../../game/agents/fsm.py#L128)

```python
def render(self, context: Mapping[str, Any]) -> str | None
```

Текст строки или ``None``, если условие не выполнено.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `context` | `Mapping[str, Any]` |  |  |

**Returns:** `str | None`

*Calls:* [`FsmCondition.matches`](#fsmcondition-matches)

*Called by:* [`FiniteStateMachine.handle`](#finitestatemachine-handle), [`build_project`](game.politics.projects.operations.py.md#build_project), [`effect_text`](game.politics.projects.operations.py.md#effect_text), [`price_text`](game.politics.projects.operations.py.md#price_text), [`project_block_reason`](game.politics.projects.operations.py.md#project_block_reason), [`project_growth_events`](game.politics.projects.operations.py.md#project_growth_events), [`tick_projects`](game.politics.projects.operations.py.md#tick_projects), [`turns_text`](game.politics.projects.operations.py.md#turns_text)

---

<a id="fsmtransition"></a>

### `FsmTransition`

`class` `dataclass` | [game/agents/fsm.py:137](../../game/agents/fsm.py#L137)

Decorators: `@dataclass(frozen=True)`

```python
class FsmTransition
```

Переход автомата по ключевым словам в другое состояние.

**Attributes**

| Name | Type | Default | Description |
|---|---|---|---|
| [`target`](#fsmtransition-target) | `str` |  |  |
| [`keywords`](#fsmtransition-keywords) | `tuple[str, ...]` |  |  |
| [`label`](#fsmtransition-label) | `str` | `''` |  |

**Members**

| Member | Kind | Summary |
|---|---|---|
| [`matches`](#fsmtransition-matches) | method | Подходит ли введённая фраза под ключевые слова перехода. |

<a id="fsmtransition-matches"></a>

#### `FsmTransition.matches`

`method` | [game/agents/fsm.py:144](../../game/agents/fsm.py#L144)

```python
def matches(self, text: str) -> bool
```

Подходит ли введённая фраза под ключевые слова перехода.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `text` | `str` |  |  |

**Returns:** `bool`

---

<a id="fsmscenario"></a>

### `FsmScenario`

`class` `dataclass` | [game/agents/fsm.py:156](../../game/agents/fsm.py#L156)

Decorators: `@dataclass(frozen=True)`

```python
class FsmScenario
```

Входная точка заранее предусмотренного сценария советника.

**Attributes**

| Name | Type | Default | Description |
|---|---|---|---|
| [`key`](#fsmscenario-key) | `str` |  |  |
| [`label`](#fsmscenario-label) | `str` |  |  |
| [`entry`](#fsmscenario-entry) | `str` |  |  |
| [`keywords`](#fsmscenario-keywords) | `tuple[str, ...]` |  |  |
| [`description`](#fsmscenario-description) | `str` | `''` |  |

**Members**

| Member | Kind | Summary |
|---|---|---|
| [`transition`](#fsmscenario-transition) | method | Переход из начального состояния к первому шагу сценария. |
| [`matches`](#fsmscenario-matches) | method | Запускает ли фраза этот сценарий из любого состояния. |

<a id="fsmscenario-transition"></a>

#### `FsmScenario.transition`

`method` | [game/agents/fsm.py:165](../../game/agents/fsm.py#L165)

```python
def transition(self) -> FsmTransition
```

Переход из начального состояния к первому шагу сценария.

**Returns:** `FsmTransition`

*Calls:* [`FsmTransition`](#fsmtransition)

*Called by:* [`FsmScenario.matches`](#fsmscenario-matches)

<a id="fsmscenario-matches"></a>

#### `FsmScenario.matches`

`method` | [game/agents/fsm.py:170](../../game/agents/fsm.py#L170)

```python
def matches(self, text: str) -> bool
```

Запускает ли фраза этот сценарий из любого состояния.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `text` | `str` |  |  |

**Returns:** `bool`

*Calls:* [`FsmScenario.transition`](#fsmscenario-transition)

---

<a id="fsmstate"></a>

### `FsmState`

`class` `dataclass` | [game/agents/fsm.py:177](../../game/agents/fsm.py#L177)

Decorators: `@dataclass(frozen=True)`

```python
class FsmState
```

Состояние автомата: подпись, строки ответа и переходы.

**Attributes**

| Name | Type | Default | Description |
|---|---|---|---|
| [`key`](#fsmstate-key) | `str` |  |  |
| [`label`](#fsmstate-label) | `str` |  |  |
| [`lines`](#fsmstate-lines) | `tuple[FsmLine, ...]` |  |  |
| [`transitions`](#fsmstate-transitions) | `tuple[FsmTransition, ...]` |  |  |

**Members**

| Member | Kind | Summary |
|---|---|---|
| [`reply`](#fsmstate-reply) | method | Собирает ответ состояния с учётом условий и показателей. |
| [`match`](#fsmstate-match) | method | Первый подходящий переход из этого состояния. |

<a id="fsmstate-reply"></a>

#### `FsmState.reply`

`method` | [game/agents/fsm.py:185](../../game/agents/fsm.py#L185)

```python
def reply(self, context: Mapping[str, Any]) -> str
```

Собирает ответ состояния с учётом условий и показателей.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `context` | `Mapping[str, Any]` |  |  |

**Returns:** `str`

<a id="fsmstate-match"></a>

#### `FsmState.match`

`method` | [game/agents/fsm.py:191](../../game/agents/fsm.py#L191)

```python
def match(self, user_text: str) -> FsmTransition | None
```

Первый подходящий переход из этого состояния.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `user_text` | `str` |  |  |

**Returns:** `FsmTransition | None`

---

<a id="fsmcatalog"></a>

### `FsmCatalog`

`class` `dataclass` | [game/agents/fsm.py:201](../../game/agents/fsm.py#L201)

Decorators: `@dataclass(frozen=True)`

```python
class FsmCatalog
```

Проверенный справочник состояний, сценариев и текстов советника.

**Attributes**

| Name | Type | Default | Description |
|---|---|---|---|
| [`screen`](#fsmcatalog-screen) | `dict[str, str]` |  |  |
| [`greeting`](#fsmcatalog-greeting) | `str` |  |  |
| [`initial_state`](#fsmcatalog-initial_state) | `str` |  |  |
| [`scenarios`](#fsmcatalog-scenarios) | `tuple[FsmScenario, ...]` |  |  |
| [`states`](#fsmcatalog-states) | `dict[str, FsmState]` |  |  |
| [`global_transitions`](#fsmcatalog-global_transitions) | `tuple[FsmTransition, ...]` |  |  |
| [`fallback`](#fsmcatalog-fallback) | `str` |  |  |

**Members**

| Member | Kind | Summary |
|---|---|---|
| [`state`](#fsmcatalog-state) | method | Состояние по ключу. |
| [`scenario_for`](#fsmcatalog-scenario_for) | method | Сценарий, начинающийся с указанного состояния, если он есть. |

<a id="fsmcatalog-state"></a>

#### `FsmCatalog.state`

`method` | [game/agents/fsm.py:212](../../game/agents/fsm.py#L212)

```python
def state(self, key: str) -> FsmState
```

Состояние по ключу.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `key` | `str` |  |  |

**Returns:** `FsmState`

<a id="fsmcatalog-scenario_for"></a>

#### `FsmCatalog.scenario_for`

`method` | [game/agents/fsm.py:217](../../game/agents/fsm.py#L217)

```python
def scenario_for(self, entry: str) -> FsmScenario | None
```

Сценарий, начинающийся с указанного состояния, если он есть.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `entry` | `str` |  |  |

**Returns:** `FsmScenario | None`

---

<a id="finitestatemachine"></a>

### `FiniteStateMachine`

`class` | [game/agents/fsm.py:420](../../game/agents/fsm.py#L420)

```python
class FiniteStateMachine
```

Детерминированный FSM-советник с заранее заданными сценариями.

**Members**

| Member | Kind | Summary |
|---|---|---|
| [`__init__`](#finitestatemachine-__init__) | constructor | Создаёт автомат в начальном состоянии справочника. |
| [`state`](#finitestatemachine-state) | property | Текущее состояние автомата. |
| [`is_initial`](#finitestatemachine-is_initial) | property | Находится ли автомат в начальном состоянии. |
| [`reset`](#finitestatemachine-reset) | method | Возвращает автомат в начало и отдаёт приветствие. |
| [`options`](#finitestatemachine-options) | method | Подписанные переходы для кнопок быстрых вопросов. |
| [`choose`](#finitestatemachine-choose) | method | Выполняет выбранный переход и возвращает ответ нового состояния. |
| [`handle`](#finitestatemachine-handle) | method | Обрабатывает фразу: переход по ключевым словам или запасной ответ. |

<a id="finitestatemachine-__init__"></a>

#### `FiniteStateMachine.__init__`

`constructor` | [game/agents/fsm.py:423](../../game/agents/fsm.py#L423)

```python
def __init__(self, catalog: FsmCatalog = CATALOG) -> None
```

Создаёт автомат в начальном состоянии справочника.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `catalog` | `FsmCatalog` | `CATALOG` |  |

*Called by:* [`CouncilScreen.__init__`](game.screens.politics.council.py.md#councilscreen-__init__)

<a id="finitestatemachine-state"></a>

#### `FiniteStateMachine.state`

`property` | [game/agents/fsm.py:430](../../game/agents/fsm.py#L430)

Decorators: `@property`

```python
def state(self) -> FsmState
```

Текущее состояние автомата.

**Returns:** `FsmState`

<a id="finitestatemachine-is_initial"></a>

#### `FiniteStateMachine.is_initial`

`property` | [game/agents/fsm.py:436](../../game/agents/fsm.py#L436)

Decorators: `@property`

```python
def is_initial(self) -> bool
```

Находится ли автомат в начальном состоянии.

**Returns:** `bool`

<a id="finitestatemachine-reset"></a>

#### `FiniteStateMachine.reset`

`method` | [game/agents/fsm.py:441](../../game/agents/fsm.py#L441)

```python
def reset(self) -> str
```

Возвращает автомат в начало и отдаёт приветствие.

**Returns:** `str`

<a id="finitestatemachine-options"></a>

#### `FiniteStateMachine.options`

`method` | [game/agents/fsm.py:447](../../game/agents/fsm.py#L447)

```python
def options(self) -> list[tuple[str, FsmTransition]]
```

Подписанные переходы для кнопок быстрых вопросов.

**Returns:** `list[tuple[str, FsmTransition]]`

<a id="finitestatemachine-choose"></a>

#### `FiniteStateMachine.choose`

`method` | [game/agents/fsm.py:471](../../game/agents/fsm.py#L471)

```python
def choose(self, transition: FsmTransition, context: Mapping[str, Any]) -> str
```

Выполняет выбранный переход и возвращает ответ нового состояния.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `transition` | `FsmTransition` |  |  |
| `context` | `Mapping[str, Any]` |  |  |

**Returns:** `str`

*Called by:* [`FiniteStateMachine.handle`](#finitestatemachine-handle)

<a id="finitestatemachine-handle"></a>

#### `FiniteStateMachine.handle`

`method` | [game/agents/fsm.py:477](../../game/agents/fsm.py#L477)

```python
def handle(self, user_text: str, context: Mapping[str, Any]) -> str
```

Обрабатывает фразу: переход по ключевым словам или запасной ответ.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `user_text` | `str` |  |  |
| `context` | `Mapping[str, Any]` |  |  |

**Returns:** `str`

*Calls:* [`FiniteStateMachine.choose`](#finitestatemachine-choose), [`FsmLine.render`](#fsmline-render)

---

## Functions

<a id="build_context"></a>

### `build_context`

`function` | [game/agents/fsm.py:513](../../game/agents/fsm.py#L513)

```python
def build_context(state: GameState) -> dict[str, str]
```

Показатели партии для шаблонов и условий FSM-сценариев.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `state` | `GameState` |  |  |

**Returns:** `dict[str, str]`

*Calls:* [`active_spell_status`](game.campaign.spells.py.md#active_spell_status), [`GameStateActions.spell_block_reason`](game.campaign.state.actions.py.md#gamestateactions-spell_block_reason), [`GameStateBase.army_power`](game.campaign.state.base.py.md#gamestatebase-army_power), [`GameStateBase.army_upkeep`](game.campaign.state.base.py.md#gamestatebase-army_upkeep), [`GameStateBase.effective_nation_army`](game.campaign.state.base.py.md#gamestatebase-effective_nation_army), [`GameStateBase.expense_saving`](game.campaign.state.base.py.md#gamestatebase-expense_saving), [`GameStateBase.funding_upkeep`](game.campaign.state.base.py.md#gamestatebase-funding_upkeep), [`GameStateBase.mana_regen`](game.campaign.state.base.py.md#gamestatebase-mana_regen), [`GameStateBase.strongest_foreign`](game.campaign.state.base.py.md#gamestatebase-strongest_foreign), [`GameStateBase.tax_income_preview`](game.campaign.state.base.py.md#gamestatebase-tax_income_preview), [`GameStateBase.total_expenses`](game.campaign.state.base.py.md#gamestatebase-total_expenses), [`nation_name`](game.world.nations.py.md#nation_name)

---

## Constants

<a id="default_council_data"></a>

### `DEFAULT_COUNCIL_DATA`

`constant` | [game/agents/fsm.py:29](../../game/agents/fsm.py#L29)

```python
DEFAULT_COUNCIL_DATA: dict[str, Any] = load_packaged('council')
```

---

<a id="catalog"></a>

### `CATALOG`

`constant` | [game/agents/fsm.py:412](../../game/agents/fsm.py#L412)

```python
CATALOG
```

---
