# `game.politics.strategy`

> Source: [game/politics/strategy.py:1](../../game/politics/strategy.py#L1) | language `py` | coverage 100.0% | [API index](../index.md)

Оперативно-стратегическое планирование: приказы штаба.

Игрок каждый ход отмечает любые направления из ``configs/strategy.json`` —
без общего бюджета и счёта пунктов. Каждый приказ платный: цена задаётся в
``costs.<key>`` (``money_cost`` и/или ``mana_cost``, хотя бы одна больше
нуля) и списывается при включении. Отмена приказа до конца хода возвращает
средства. Приказы применяются в конце хода, до действий соседей, и
сбрасываются на новый ход. Направления, их тексты, цены и эффекты полностью
задаются JSON. Модуль не зависит от pygame.

## Contents

- **Functions:** [`icon_for`](#icon_for), [`cost_text`](#cost_text), [`allocate`](#allocate), [`set_target`](#set_target), [`reset_strategy_orders`](#reset_strategy_orders), [`effect_text`](#effect_text), [`apply_strategy_orders`](#apply_strategy_orders), [`target_label`](#target_label), [`detail_for`](#detail_for), [`label_for`](#label_for)
- **Constants:** [`STRATEGY_TITLES`](#strategy_titles)

## Call Graph

Solid arrows stay in this module, dashed arrows leave it.

```mermaid
flowchart LR
    n_game_politics_strategy_py__cost_text(["cost_text"])
    n_game_core_content_py__render["content.render"]
    n_game_politics_strategy_py__allocate(["allocate"])
    n_game_politics_strategy_py__effect_text(["effect_text"])
    n_game_politics_strategy_py__apply_strategy_orders(["apply_strategy_orders"])
    n_game_politics_strategy_py__cost_text -.-> n_game_core_content_py__render
    n_game_politics_strategy_py__allocate -.-> n_game_core_content_py__render
    n_game_politics_strategy_py__effect_text -.-> n_game_core_content_py__render
    n_game_politics_strategy_py__apply_strategy_orders -.-> n_game_core_content_py__render
```

## Functions

<a id="icon_for"></a>

### `icon_for`

`function` | [game/politics/strategy.py:37](../../game/politics/strategy.py#L37)

```python
def icon_for(key: str) -> str
```

Имя значка направления штаба из ``strategy.json`` (или пустая строка).

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `key` | `str` |  |  |

**Returns:** `str`

---

<a id="cost_text"></a>

### `cost_text`

`function` | [game/politics/strategy.py:78](../../game/politics/strategy.py#L78)

```python
def cost_text(key: str) -> str
```

Цена приказа штаба в деньгах и/или мане из ``strategy.json``.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `key` | `str` |  |  |

**Returns:** `str`

*Calls:* [`render`](game.core.content.py.md#render)

---

<a id="allocate"></a>

### `allocate`

`function` | [game/politics/strategy.py:96](../../game/politics/strategy.py#L96)

```python
def allocate(state: GameState, key: str, delta: int) -> tuple[bool, str]
```

Включает или отменяет приказ штаба. Возвращает (успех, сообщение).

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `state` | `GameState` |  |  |
| `key` | `str` |  |  |
| `delta` | `int` |  |  |

**Returns:** `tuple[bool, str]`

*Calls:* [`render`](game.core.content.py.md#render)

---

<a id="set_target"></a>

### `set_target`

`function` | [game/politics/strategy.py:138](../../game/politics/strategy.py#L138)

```python
def set_target(state: GameState, key: str) -> tuple[bool, str]
```

Выбирает державу, на которую направлено дипломатическое давление.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `state` | `GameState` |  |  |
| `key` | `str` |  |  |

**Returns:** `tuple[bool, str]`

---

<a id="reset_strategy_orders"></a>

### `reset_strategy_orders`

`function` | [game/politics/strategy.py:147](../../game/politics/strategy.py#L147)

```python
def reset_strategy_orders(state: GameState) -> None
```

Сбрасывает приказы после применения.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `state` | `GameState` |  |  |

*Called by:* [`GameStateActions.end_turn`](game.campaign.state.actions.py.md#gamestateactions-end_turn)

---

<a id="effect_text"></a>

### `effect_text`

`function` | [game/politics/strategy.py:153](../../game/politics/strategy.py#L153)

```python
def effect_text(state: GameState, key: str) -> str
```

Короткая расшифровка эффекта приказа штаба.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `state` | `GameState` |  |  |
| `key` | `str` |  |  |

**Returns:** `str`

*Calls:* [`render`](game.core.content.py.md#render)

---

<a id="apply_strategy_orders"></a>

### `apply_strategy_orders`

`function` | [game/politics/strategy.py:235](../../game/politics/strategy.py#L235)

```python
def apply_strategy_orders(state: GameState) -> list[str]
```

Применяет приказы штаба и возвращает события для доклада.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `state` | `GameState` |  |  |

**Returns:** `list[str]`

*Calls:* [`render`](game.core.content.py.md#render)

*Called by:* [`GameStateActions.end_turn`](game.campaign.state.actions.py.md#gamestateactions-end_turn)

---

<a id="target_label"></a>

### `target_label`

`function` | [game/politics/strategy.py:252](../../game/politics/strategy.py#L252)

```python
def target_label(state: GameState) -> str
```

Название выбранной цели дипломатического давления.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `state` | `GameState` |  |  |

**Returns:** `str`

---

<a id="detail_for"></a>

### `detail_for`

`function` | [game/politics/strategy.py:259](../../game/politics/strategy.py#L259)

```python
def detail_for(key: str) -> str
```

Описание направления штаба из конфига.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `key` | `str` |  |  |

**Returns:** `str`

---

<a id="label_for"></a>

### `label_for`

`function` | [game/politics/strategy.py:265](../../game/politics/strategy.py#L265)

```python
def label_for(key: str) -> str
```

Короткое название направления штаба.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `key` | `str` |  |  |

**Returns:** `str`

---

## Constants

<a id="strategy_titles"></a>

### `STRATEGY_TITLES`

`constant` | [game/politics/strategy.py:31](../../game/politics/strategy.py#L31)

```python
STRATEGY_TITLES = STRATEGY_LABELS
```

---
