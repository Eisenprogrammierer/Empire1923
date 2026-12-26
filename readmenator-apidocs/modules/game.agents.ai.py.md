# `game.agents.ai`

> Source: [game/agents/ai.py:1](../../game/agents/ai.py#L1) | language `py` | coverage 100.0% | [API index](../index.md)

Примитивный UtilityAI для соседних держав.

Каждая неигровая держава в конце хода оценивает несколько действий:
развить провинцию, нанять войска, собрать пошлины, укрепить границы или
совершить рейд. Действие с наибольшей полезностью выполняется, а его
результат попадает в доклады игрока.

Все веса, стоимости и тексты загружаются из ``configs/ai.json``.
`[`action_order`](game.politics.actions.py.md#politicscatalog-action_order)` должен содержать ровно пять поддерживаемых кодом действий
(``develop``, `[`recruit`](game.campaign.state.base.py.md#gamestatebase-recruit)`, ``tax``, ``fortify``, ``raid``), а ``messages`` —
все ключи сообщений, которые читают обработчики. Порядок, параметры и
тексты при этом задаются JSON. Модуль намеренно не использует pygame и
случайность: одинаковое состояние всегда даёт одинаковое решение, поэтому
ИИ легко тестировать.

## Contents

- **Classes:** [`AiAction`](#aiaction)
- **Functions:** [`evaluate_actions`](#evaluate_actions), [`choose_action`](#choose_action), [`apply_action`](#apply_action), [`run_ai_turns`](#run_ai_turns)
- **Constants:** [`DEFAULT_AI`](#default_ai), [`AI`](#ai), [`ACTION_ORDER`](#action_order), [`COSTS`](#costs), [`LIMITS`](#limits), [`DEVELOP`](#develop), [`RECRUIT`](#recruit), [`TAX`](#tax), [`FORTIFY`](#fortify), [`RAID`](#raid), [`MESSAGES`](#messages), [`RECRUIT_COST`](#recruit_cost), [`FORTIFY_COST`](#fortify_cost), [`MAX_DEVELOPMENT`](#max_development)

## Call Graph

Solid arrows stay in this module, dashed arrows leave it.

```mermaid
flowchart LR
    n_game_agents_ai_py__evaluate_actions(["evaluate_actions"])
    n_game_agents_ai_py__AiAction(["AiAction"])
    n_game_agents_ai_py__choose_action(["choose_action"])
    n_game_agents_ai_py__run_ai_turns(["run_ai_turns"])
    n_game_agents_ai_py__apply_action(["apply_action"])
    n_game_campaign_state_base_py__GameStateBase_army_power["base.GameStateBase.army_power"]
    n_game_campaign_state_base_py__GameStateBase_effective_nation_army["base.GameStateBase.effective_nation_army"]
    n_game_campaign_state_base_py__GameStateBase_nation_income["base.GameStateBase.nation_income"]
    n_game_campaign_state_base_py__GameStateBase_nation_provinces["base.GameStateBase.nation_provinces"]
    n_game_core_content_py__render["content.render"]
    n_game_campaign_state_base_py__GameStateBase_get_province["base.GameStateBase.get_province"]
    n_game_agents_ai_py__evaluate_actions --> n_game_agents_ai_py__AiAction
    n_game_agents_ai_py__choose_action --> n_game_agents_ai_py__evaluate_actions
    n_game_agents_ai_py__run_ai_turns --> n_game_agents_ai_py__apply_action
    n_game_agents_ai_py__run_ai_turns --> n_game_agents_ai_py__choose_action
    n_game_agents_ai_py__evaluate_actions -.-> n_game_campaign_state_base_py__GameStateBase_army_power
    n_game_agents_ai_py__evaluate_actions -.-> n_game_campaign_state_base_py__GameStateBase_effective_nation_army
    n_game_agents_ai_py__evaluate_actions -.-> n_game_campaign_state_base_py__GameStateBase_nation_income
    n_game_agents_ai_py__evaluate_actions -.-> n_game_campaign_state_base_py__GameStateBase_nation_provinces
    n_game_agents_ai_py__evaluate_actions -.-> n_game_core_content_py__render
    n_game_agents_ai_py__apply_action -.-> n_game_campaign_state_base_py__GameStateBase_effective_nation_army
    n_game_agents_ai_py__apply_action -.-> n_game_campaign_state_base_py__GameStateBase_get_province
    n_game_agents_ai_py__apply_action -.-> n_game_campaign_state_base_py__GameStateBase_nation_income
    n_game_agents_ai_py__apply_action -.-> n_game_core_content_py__render
    n_game_agents_ai_py__run_ai_turns -.-> n_game_core_content_py__render
```

## Classes

<a id="aiaction"></a>

### `AiAction`

`class` `dataclass` | [game/agents/ai.py:197](../../game/agents/ai.py#L197)

Decorators: `@dataclass(frozen=True)`

```python
class AiAction
```

Оценённое действие соседа.

**Attributes**

| Name | Type | Default | Description |
|---|---|---|---|
| [`key`](#aiaction-key) | `str` |  |  |
| [`title`](#aiaction-title) | `str` |  |  |
| [`score`](#aiaction-score) | `float` |  |  |
| [`enabled`](#aiaction-enabled) | `bool` |  |  |
| [`reason`](#aiaction-reason) | `str` | `''` |  |
| [`target`](#aiaction-target) | `str \| None` | `None` |  |

---

## Functions

<a id="evaluate_actions"></a>

### `evaluate_actions`

`function` | [game/agents/ai.py:229](../../game/agents/ai.py#L229)

```python
def evaluate_actions(state: GameState, nation_key: str) -> list[AiAction]
```

Возвращает все действия соседа, отсортированные по полезности.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `state` | `GameState` |  |  |
| `nation_key` | `str` |  |  |

**Returns:** `list[AiAction]`

*Calls:* [`AiAction`](#aiaction), [`GameStateBase.army_power`](game.campaign.state.base.py.md#gamestatebase-army_power), [`GameStateBase.effective_nation_army`](game.campaign.state.base.py.md#gamestatebase-effective_nation_army), [`GameStateBase.nation_income`](game.campaign.state.base.py.md#gamestatebase-nation_income), [`GameStateBase.nation_provinces`](game.campaign.state.base.py.md#gamestatebase-nation_provinces), [`render`](game.core.content.py.md#render)

*Called by:* [`choose_action`](#choose_action)

---

<a id="choose_action"></a>

### `choose_action`

`function` | [game/agents/ai.py:401](../../game/agents/ai.py#L401)

```python
def choose_action(state: GameState, nation_key: str) -> AiAction | None
```

Выбирает лучшее доступное действие или ``None``.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `state` | `GameState` |  |  |
| `nation_key` | `str` |  |  |

**Returns:** `AiAction | None`

*Calls:* [`evaluate_actions`](#evaluate_actions)

*Called by:* [`run_ai_turns`](#run_ai_turns)

---

<a id="apply_action"></a>

### `apply_action`

`function` | [game/agents/ai.py:410](../../game/agents/ai.py#L410)

```python
def apply_action(state: GameState, nation_key: str, action: AiAction) -> str
```

Выполняет действие и возвращает строку для доклада.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `state` | `GameState` |  |  |
| `nation_key` | `str` |  |  |
| `action` | `AiAction` |  |  |

**Returns:** `str`

*Calls:* [`GameStateBase.effective_nation_army`](game.campaign.state.base.py.md#gamestatebase-effective_nation_army), [`GameStateBase.get_province`](game.campaign.state.base.py.md#gamestatebase-get_province), [`GameStateBase.nation_income`](game.campaign.state.base.py.md#gamestatebase-nation_income), [`render`](game.core.content.py.md#render)

*Called by:* [`run_ai_turns`](#run_ai_turns)

---

<a id="run_ai_turns"></a>

### `run_ai_turns`

`function` | [game/agents/ai.py:517](../../game/agents/ai.py#L517)

```python
def run_ai_turns(state: GameState) -> list[str]
```

Даёт ход каждой неигровой державе. Возвращает события для доклада.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `state` | `GameState` |  |  |

**Returns:** `list[str]`

*Calls:* [`apply_action`](#apply_action), [`choose_action`](#choose_action), [`render`](game.core.content.py.md#render)

*Called by:* [`GameStateActions.end_turn`](game.campaign.state.actions.py.md#gamestateactions-end_turn)

---

## Constants

<a id="default_ai"></a>

### `DEFAULT_AI`

`constant` | [game/agents/ai.py:35](../../game/agents/ai.py#L35)

```python
DEFAULT_AI: dict[str, Any] = load_packaged('ai')
```

---

<a id="ai"></a>

### `AI`

`constant` | [game/agents/ai.py:175](../../game/agents/ai.py#L175)

```python
AI
```

---

<a id="action_order"></a>

### `ACTION_ORDER`

`constant` | [game/agents/ai.py:181](../../game/agents/ai.py#L181)

```python
ACTION_ORDER: tuple[str, ...] = tuple((str(item) for item in AI['action_order']))
```

---

<a id="costs"></a>

### `COSTS`

`constant` | [game/agents/ai.py:182](../../game/agents/ai.py#L182)

```python
COSTS = AI['costs']
```

---

<a id="limits"></a>

### `LIMITS`

`constant` | [game/agents/ai.py:183](../../game/agents/ai.py#L183)

```python
LIMITS = AI['limits']
```

---

<a id="develop"></a>

### `DEVELOP`

`constant` | [game/agents/ai.py:184](../../game/agents/ai.py#L184)

```python
DEVELOP = AI['develop']
```

---

<a id="recruit"></a>

### `RECRUIT`

`constant` | [game/agents/ai.py:185](../../game/agents/ai.py#L185)

```python
RECRUIT = AI['recruit']
```

---

<a id="tax"></a>

### `TAX`

`constant` | [game/agents/ai.py:186](../../game/agents/ai.py#L186)

```python
TAX = AI['tax']
```

---

<a id="fortify"></a>

### `FORTIFY`

`constant` | [game/agents/ai.py:187](../../game/agents/ai.py#L187)

```python
FORTIFY = AI['fortify']
```

---

<a id="raid"></a>

### `RAID`

`constant` | [game/agents/ai.py:188](../../game/agents/ai.py#L188)

```python
RAID = AI['raid']
```

---

<a id="messages"></a>

### `MESSAGES`

`constant` | [game/agents/ai.py:189](../../game/agents/ai.py#L189)

```python
MESSAGES = AI['messages']
```

---

<a id="recruit_cost"></a>

### `RECRUIT_COST`

`constant` | [game/agents/ai.py:191](../../game/agents/ai.py#L191)

```python
RECRUIT_COST: int = int(COSTS['recruit'])
```

---

<a id="fortify_cost"></a>

### `FORTIFY_COST`

`constant` | [game/agents/ai.py:192](../../game/agents/ai.py#L192)

```python
FORTIFY_COST: int = int(COSTS['fortify'])
```

---

<a id="max_development"></a>

### `MAX_DEVELOPMENT`

`constant` | [game/agents/ai.py:193](../../game/agents/ai.py#L193)

```python
MAX_DEVELOPMENT: int = int(LIMITS['max_development'])
```

---
