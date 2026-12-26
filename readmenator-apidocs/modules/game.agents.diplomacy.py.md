# `game.agents.diplomacy`

> Source: [game/agents/diplomacy.py:1](../../game/agents/diplomacy.py#L1) | language `py` | coverage 100.0% | [API index](../index.md)

Дипломатия: подарки, торговые пакты, перемирия и требование дани.

Действия влияют на отношение соседа и его дальнейшее поведение. Все
стоимости, эффекты, тексты и иконки загружаются из ``configs/diplomacy.json``.
`[`action_order`](game.politics.actions.py.md#politicscatalog-action_order)` должен содержать ровно четыре поддерживаемых кодом действия
(``gift``, ``trade``, ``truce``, ``tribute``), а ``messages`` — все ключи,
которые читают обработчики; ``icons`` необязательны. Всё вычисляется из
состояния и не зависит от pygame, поэтому дипломатию легко тестировать
отдельно от интерфейса.

## Contents

- **Classes:** [`DiplomacyAction`](#diplomacyaction)
- **Functions:** [`action_icon`](#action_icon), [`actions_for`](#actions_for), [`find_action`](#find_action), [`perform_action`](#perform_action), [`tick_diplomacy`](#tick_diplomacy), [`pact_summary`](#pact_summary)
- **Constants:** [`DEFAULT_DIPLOMACY`](#default_diplomacy), [`DIPLOMACY`](#diplomacy), [`ACTION_ORDER`](#action_order), [`MESSAGES`](#messages), [`ACTION_ICONS`](#action_icons), [`GIFT_COST`](#gift_cost), [`GIFT_RELATION`](#gift_relation), [`TRADE_COST`](#trade_cost), [`TRADE_RELATION`](#trade_relation), [`TRUCE_COST`](#truce_cost), [`TRUCE_RELATION`](#truce_relation), [`TRUCE_TURNS`](#truce_turns), [`TRIBUTE_RELATION`](#tribute_relation), [`TRIBUTE_STABILITY`](#tribute_stability), [`TRIBUTE_MIN`](#tribute_min)

## Call Graph

Solid arrows stay in this module, dashed arrows leave it.

```mermaid
flowchart LR
    n_game_agents_diplomacy_py__find_action(["find_action"])
    n_game_agents_diplomacy_py__actions_for(["actions_for"])
    n_game_agents_diplomacy_py__perform_action(["perform_action"])
    n_game_campaign_state_base_py__GameStateBase_army_power["base.GameStateBase.army_power"]
    n_game_campaign_state_base_py__GameStateBase_effective_nation_army["base.GameStateBase.effective_nation_army"]
    n_game_core_content_py__render["content.render"]
    n_game_agents_diplomacy_py__tick_diplomacy(["tick_diplomacy"])
    n_game_agents_diplomacy_py__pact_summary(["pact_summary"])
    n_game_agents_diplomacy_py__find_action --> n_game_agents_diplomacy_py__actions_for
    n_game_agents_diplomacy_py__perform_action --> n_game_agents_diplomacy_py__find_action
    n_game_agents_diplomacy_py__actions_for -.-> n_game_campaign_state_base_py__GameStateBase_army_power
    n_game_agents_diplomacy_py__actions_for -.-> n_game_campaign_state_base_py__GameStateBase_effective_nation_army
    n_game_agents_diplomacy_py__actions_for -.-> n_game_core_content_py__render
    n_game_agents_diplomacy_py__perform_action -.-> n_game_core_content_py__render
    n_game_agents_diplomacy_py__tick_diplomacy -.-> n_game_core_content_py__render
    n_game_agents_diplomacy_py__pact_summary -.-> n_game_core_content_py__render
```

## Classes

<a id="diplomacyaction"></a>

### `DiplomacyAction`

`class` `dataclass` | [game/agents/diplomacy.py:150](../../game/agents/diplomacy.py#L150)

Decorators: `@dataclass(frozen=True)`

```python
class DiplomacyAction
```

Действие дипломатии с ценой, доступностью и причиной отказа.

**Attributes**

| Name | Type | Default | Description |
|---|---|---|---|
| [`key`](#diplomacyaction-key) | `str` |  |  |
| [`title`](#diplomacyaction-title) | `str` |  |  |
| [`detail`](#diplomacyaction-detail) | `str` |  |  |
| [`cost_text`](#diplomacyaction-cost_text) | `str` |  |  |
| [`enabled`](#diplomacyaction-enabled) | `bool` |  |  |
| [`reason`](#diplomacyaction-reason) | `str` | `''` |  |

---

## Functions

<a id="action_icon"></a>

### `action_icon`

`function` | [game/agents/diplomacy.py:132](../../game/agents/diplomacy.py#L132)

```python
def action_icon(action_key: str) -> str
```

Имя значка дипломатического действия из конфига (или пустая строка).

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `action_key` | `str` |  |  |

**Returns:** `str`

---

<a id="actions_for"></a>

### `actions_for`

`function` | [game/agents/diplomacy.py:173](../../game/agents/diplomacy.py#L173)

```python
def actions_for(state: GameState, nation_key: str) -> list[DiplomacyAction]
```

Все дипломатические действия для державы и причины блокировки.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `state` | `GameState` |  |  |
| `nation_key` | `str` |  |  |

**Returns:** `list[DiplomacyAction]`

*Calls:* [`GameStateBase.army_power`](game.campaign.state.base.py.md#gamestatebase-army_power), [`GameStateBase.effective_nation_army`](game.campaign.state.base.py.md#gamestatebase-effective_nation_army), [`render`](game.core.content.py.md#render)

*Called by:* [`find_action`](#find_action)

---

<a id="find_action"></a>

### `find_action`

`function` | [game/agents/diplomacy.py:277](../../game/agents/diplomacy.py#L277)

```python
def find_action(state: GameState, nation_key: str, action_key: str) -> DiplomacyAction | None
```

Находит действие по ключу или ``None``.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `state` | `GameState` |  |  |
| `nation_key` | `str` |  |  |
| `action_key` | `str` |  |  |

**Returns:** `DiplomacyAction | None`

*Calls:* [`actions_for`](#actions_for)

*Called by:* [`perform_action`](#perform_action)

---

<a id="perform_action"></a>

### `perform_action`

`function` | [game/agents/diplomacy.py:288](../../game/agents/diplomacy.py#L288)

```python
def perform_action(state: GameState, nation_key: str, action_key: str) -> tuple[bool, str]
```

Выполняет дипломатическое действие и пишет его в хронику.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `state` | `GameState` |  |  |
| `nation_key` | `str` |  |  |
| `action_key` | `str` |  |  |

**Returns:** `tuple[bool, str]`

*Calls:* [`find_action`](#find_action), [`render`](game.core.content.py.md#render)

---

<a id="tick_diplomacy"></a>

### `tick_diplomacy`

`function` | [game/agents/diplomacy.py:362](../../game/agents/diplomacy.py#L362)

```python
def tick_diplomacy(state: GameState) -> list[str]
```

Начисляет доход по пактам и уменьшает срок перемирий.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `state` | `GameState` |  |  |

**Returns:** `list[str]`

*Calls:* [`render`](game.core.content.py.md#render)

*Called by:* [`GameStateActions.end_turn`](game.campaign.state.actions.py.md#gamestateactions-end_turn)

---

<a id="pact_summary"></a>

### `pact_summary`

`function` | [game/agents/diplomacy.py:401](../../game/agents/diplomacy.py#L401)

```python
def pact_summary(nation: ForeignNation) -> str
```

Короткая строка о действующих договорах для интерфейса.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `nation` | `ForeignNation` |  |  |

**Returns:** `str`

*Calls:* [`render`](game.core.content.py.md#render)

---

## Constants

<a id="default_diplomacy"></a>

### `DEFAULT_DIPLOMACY`

`constant` | [game/agents/diplomacy.py:29](../../game/agents/diplomacy.py#L29)

```python
DEFAULT_DIPLOMACY: dict[str, Any] = load_packaged('diplomacy')
```

---

<a id="diplomacy"></a>

### `DIPLOMACY`

`constant` | [game/agents/diplomacy.py:114](../../game/agents/diplomacy.py#L114)

```python
DIPLOMACY
```

---

<a id="action_order"></a>

### `ACTION_ORDER`

`constant` | [game/agents/diplomacy.py:120](../../game/agents/diplomacy.py#L120)

```python
ACTION_ORDER: tuple[str, ...] = tuple((str(item) for item in DIPLOMACY['action_order']))
```

---

<a id="messages"></a>

### `MESSAGES`

`constant` | [game/agents/diplomacy.py:125](../../game/agents/diplomacy.py#L125)

```python
MESSAGES = DIPLOMACY['messages']
```

---

<a id="action_icons"></a>

### `ACTION_ICONS`

`constant` | [game/agents/diplomacy.py:126](../../game/agents/diplomacy.py#L126)

```python
ACTION_ICONS: dict[str, str] = {str(key): str(value) for key, value in DIPLOMACY.get('icons', {}).items()}
```

---

<a id="gift_cost"></a>

### `GIFT_COST`

`constant` | [game/agents/diplomacy.py:137](../../game/agents/diplomacy.py#L137)

```python
GIFT_COST: int = int(_GIFT['cost'])
```

---

<a id="gift_relation"></a>

### `GIFT_RELATION`

`constant` | [game/agents/diplomacy.py:138](../../game/agents/diplomacy.py#L138)

```python
GIFT_RELATION: int = int(_GIFT['relation'])
```

---

<a id="trade_cost"></a>

### `TRADE_COST`

`constant` | [game/agents/diplomacy.py:139](../../game/agents/diplomacy.py#L139)

```python
TRADE_COST: int = int(_TRADE['cost'])
```

---

<a id="trade_relation"></a>

### `TRADE_RELATION`

`constant` | [game/agents/diplomacy.py:140](../../game/agents/diplomacy.py#L140)

```python
TRADE_RELATION: int = int(_TRADE['relation'])
```

---

<a id="truce_cost"></a>

### `TRUCE_COST`

`constant` | [game/agents/diplomacy.py:141](../../game/agents/diplomacy.py#L141)

```python
TRUCE_COST: int = int(_TRUCE['cost'])
```

---

<a id="truce_relation"></a>

### `TRUCE_RELATION`

`constant` | [game/agents/diplomacy.py:142](../../game/agents/diplomacy.py#L142)

```python
TRUCE_RELATION: int = int(_TRUCE['relation'])
```

---

<a id="truce_turns"></a>

### `TRUCE_TURNS`

`constant` | [game/agents/diplomacy.py:143](../../game/agents/diplomacy.py#L143)

```python
TRUCE_TURNS: int = int(_TRUCE['turns'])
```

---

<a id="tribute_relation"></a>

### `TRIBUTE_RELATION`

`constant` | [game/agents/diplomacy.py:144](../../game/agents/diplomacy.py#L144)

```python
TRIBUTE_RELATION: int = int(_TRIBUTE['relation'])
```

---

<a id="tribute_stability"></a>

### `TRIBUTE_STABILITY`

`constant` | [game/agents/diplomacy.py:145](../../game/agents/diplomacy.py#L145)

```python
TRIBUTE_STABILITY: int = int(_TRIBUTE['stability'])
```

---

<a id="tribute_min"></a>

### `TRIBUTE_MIN`

`constant` | [game/agents/diplomacy.py:146](../../game/agents/diplomacy.py#L146)

```python
TRIBUTE_MIN: int = int(_TRIBUTE['min_money'])
```

---
