# `game.politics.decisions`

> Source: [game/politics/decisions.py:1](../../game/politics/decisions.py#L1) | language `py` | coverage 100.0% | [API index](../index.md)

Динамический перечень доступных решений на текущий ход.

Список не хранится в состоянии: он каждый раз вычисляется из партии
(казна, налоги, провинции, армия, мана). Поэтому после любого действия
он автоматически обновляется.

Категории, пороги, тексты, цены и иконки решений загружаются из
``configs/decisions.json``; упакованный снимок ``game/defaults/decisions.json``
— фоллбек, если файла нет или он повреждён. Названия и порядок категорий
(`[`categories`](game.campaign.spells.py.md#spellcatalog-categories)`, ``category_order``, ``category_icons``) произвольны, а
разделы генерации решений соответствуют коду: ``tax``, ``develop``,
`[`recruit`](game.campaign.state.base.py.md#gamestatebase-recruit)`, `[`spell`](game.campaign.state.models.py.md#activeeffect-spell)`, ``funding`` и ``purchase``. Каждое решение платное:
налог, наём, развитие, заклинание, изменение финансирования ведомства или
указ требуют золото и/или ману, а при нехватке средств решение недоступно с
понятной причиной. Финансирование ведомств списывается каждый ход согласно
уровням из ``configs/institutions.json``; решения лишь меняют уровень за
разовую плату. Новые указы добавляются в ``purchase.items`` без правки Python.

## Contents

- **Classes:** [`Decision`](#decision)
- **Functions:** [`category_icon`](#category_icon), [`available_decisions`](#available_decisions), [`enabled_decisions`](#enabled_decisions), [`execute_decision`](#execute_decision)
- **Constants:** [`DEFAULT_DECISIONS`](#default_decisions), [`DECISIONS`](#decisions), [`CATEGORY_ORDER`](#category_order), [`CATEGORY_ICONS`](#category_icons)

## Call Graph

Solid arrows stay in this module, dashed arrows leave it.

```mermaid
flowchart LR
    n_game_politics_decisions_py__enabled_decisions(["enabled_decisions"])
    n_game_politics_decisions_py__available_decisions(["available_decisions"])
    n_game_politics_decisions_py__execute_decision(["execute_decision"])
    n_game_campaign_state_actions_py__GameStateActions_cast_spell["actions.GameStateActions.cast_spell"]
    n_game_campaign_state_base_py__GameStateBase_develop_province["base.GameStateBase.develop_province"]
    n_game_campaign_state_base_py__GameStateBase_recruit["base.GameStateBase.recruit"]
    n_game_campaign_state_base_py__GameStateBase_set_tax_rate["base.GameStateBase.set_tax_rate"]
    n_game_core_content_py__render["content.render"]
    n_game_politics_decisions_py__enabled_decisions --> n_game_politics_decisions_py__available_decisions
    n_game_politics_decisions_py__execute_decision -.-> n_game_campaign_state_actions_py__GameStateActions_cast_spell
    n_game_politics_decisions_py__execute_decision -.-> n_game_campaign_state_base_py__GameStateBase_develop_province
    n_game_politics_decisions_py__execute_decision -.-> n_game_campaign_state_base_py__GameStateBase_recruit
    n_game_politics_decisions_py__execute_decision -.-> n_game_campaign_state_base_py__GameStateBase_set_tax_rate
    n_game_politics_decisions_py__execute_decision -.-> n_game_core_content_py__render
```

## Classes

<a id="decision"></a>

### `Decision`

`class` `dataclass` | [game/politics/decisions.py:300](../../game/politics/decisions.py#L300)

Decorators: `@dataclass(frozen=True)`

```python
class Decision
```

Готовое к показу решение с ценой, причиной и действием.

**Attributes**

| Name | Type | Default | Description |
|---|---|---|---|
| [`key`](#decision-key) | `str` |  |  |
| [`category`](#decision-category) | `str` |  |  |
| [`title`](#decision-title) | `str` |  |  |
| [`detail`](#decision-detail) | `str` |  |  |
| [`cost_text`](#decision-cost_text) | `str` |  |  |
| [`enabled`](#decision-enabled) | `bool` |  |  |
| [`reason`](#decision-reason) | `str` |  |  |
| [`action`](#decision-action) | `str` |  |  |
| [`target`](#decision-target) | `str \| None` | `None` |  |
| [`amount`](#decision-amount) | `float` | `0.0` |  |
| [`icon`](#decision-icon) | `str` | `''` |  |

---

## Functions

<a id="category_icon"></a>

### `category_icon`

`function` | [game/politics/decisions.py:281](../../game/politics/decisions.py#L281)

```python
def category_icon(category: str) -> str
```

Имя значка категории решений из конфига (или пустая строка).

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `category` | `str` |  |  |

**Returns:** `str`

*Called by:* [`DecisionsScreen.draw`](game.screens.politics.decisions.py.md#decisionsscreen-draw)

---

<a id="available_decisions"></a>

### `available_decisions`

`function` | [game/politics/decisions.py:615](../../game/politics/decisions.py#L615)

```python
def available_decisions(state: GameState, *, funding_step: int = 1, step: int | None = None) -> list[Decision]
```

Собирает и сортирует решения по категориям.

`[`funding_step`](game.screens.realm.institutions.py.md#institutionsscreen-funding_step)` задаёт шаг изменения финансирования ведомств (по
умолчанию один уровень, как в обычном списке решений); ``step`` —
короткий псевдоним для того же параметра.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `state` | `GameState` |  |  |
| `funding_step` | `int` | `1` |  |
| `step` | `int \| None` | `None` |  |

**Returns:** `list[Decision]`

*Called by:* [`enabled_decisions`](#enabled_decisions)

---

<a id="enabled_decisions"></a>

### `enabled_decisions`

`function` | [game/politics/decisions.py:640](../../game/politics/decisions.py#L640)

```python
def enabled_decisions(state: GameState) -> list[Decision]
```

Только те решения, которые можно выполнить сейчас.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `state` | `GameState` |  |  |

**Returns:** `list[Decision]`

*Calls:* [`available_decisions`](#available_decisions)

---

<a id="execute_decision"></a>

### `execute_decision`

`function` | [game/politics/decisions.py:721](../../game/politics/decisions.py#L721)

```python
def execute_decision(state: GameState, decision: Decision) -> tuple[bool, str]
```

Выполняет решение и возвращает (успех, сообщение для игрока).

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `state` | `GameState` |  |  |
| `decision` | `Decision` |  |  |

**Returns:** `tuple[bool, str]`

*Calls:* [`GameStateActions.cast_spell`](game.campaign.state.actions.py.md#gamestateactions-cast_spell), [`GameStateBase.develop_province`](game.campaign.state.base.py.md#gamestatebase-develop_province), [`GameStateBase.recruit`](game.campaign.state.base.py.md#gamestatebase-recruit), [`GameStateBase.set_tax_rate`](game.campaign.state.base.py.md#gamestatebase-set_tax_rate), [`render`](game.core.content.py.md#render)

---

## Constants

<a id="default_decisions"></a>

### `DEFAULT_DECISIONS`

`constant` | [game/politics/decisions.py:40](../../game/politics/decisions.py#L40)

```python
DEFAULT_DECISIONS: dict[str, Any] = load_packaged('decisions')
```

---

<a id="decisions"></a>

### `DECISIONS`

`constant` | [game/politics/decisions.py:265](../../game/politics/decisions.py#L265)

```python
DECISIONS
```

---

<a id="category_order"></a>

### `CATEGORY_ORDER`

`constant` | [game/politics/decisions.py:271](../../game/politics/decisions.py#L271)

```python
CATEGORY_ORDER = tuple((str(item) for item in DECISIONS['category_order']))
```

---

<a id="category_icons"></a>

### `CATEGORY_ICONS`

`constant` | [game/politics/decisions.py:275](../../game/politics/decisions.py#L275)

```python
CATEGORY_ICONS: dict[str, str]
```

---
