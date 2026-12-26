# `game.campaign.state.actions`

> Source: [game/campaign/state/actions.py:1](../../game/campaign/state/actions.py#L1) | language `py` | coverage 100.0% | [API index](../index.md)

Магические действия и завершение хода партии.

Выделено из `[`game.campaign.state`](game.campaign.state.__init__.py.md)` в миксин `[`GameStateActions`](#gamestateactions)`: проверка и
применение заклинаний, активные эффекты и ход.

## Contents

- **Classes:** [`GameStateActions`](#gamestateactions)

## Call Graph

Solid arrows stay in this module, dashed arrows leave it.

```mermaid
flowchart LR
    n_game_campaign_state_actions_py__GameStateActions_cast_spell(["GameStateActions.cast_spell"])
    n_game_campaign_state_actions_py__GameStateActions_spell_block_reason(["GameStateActions.spell_block_reason"])
    n_game_campaign_state_actions_py__GameStateActions_enact_political_action(["GameStateActions.enact_political_action"])
    n_game_campaign_state_actions_py__GameStateActions_political_action_block_reason(["GameStateActions.political_action_block_reason"])
    n_game_campaign_state_actions_py__GameStateActions_end_turn(["GameStateActions.end_turn"])
    n_game_campaign_state_actions_py__GameStateActions_recalculate_support(["GameStateActions.recalculate_support"])
    n_game_campaign_state_actions_py__GameStateActions_review_law_bills(["GameStateActions.review_law_bills"])
    n_game_campaign_state_actions_py__GameStateActions_review_political_decrees(["GameStateActions.review_political_decrees"])
    n_game_campaign_state_actions_py__GameStateActions_support_recalculation_due(["GameStateActions.support_recalculation_due"])
    n_game_core_content_py__render["content.render"]
    n_game_campaign_state_models_py__ActiveEffect["models.ActiveEffect"]
    n_game_campaign_state_models_py__PoliticalAct["models.PoliticalAct"]
    n_game_campaign_state_actions_py__GameStateActions_law_bill_block_reason(["GameStateActions.law_bill_block_reason"])
    n_game_agents_ai_py__run_ai_turns["ai.run_ai_turns"]
    n_game_agents_diplomacy_py__tick_diplomacy["diplomacy.tick_diplomacy"]
    n_game_politics_strategy_py__apply_strategy_orders["strategy.apply_strategy_orders"]
    n_game_politics_strategy_py__reset_strategy_orders["strategy.reset_strategy_orders"]
    n_game_campaign_state_actions_py__GameStateActions_cast_spell --> n_game_campaign_state_actions_py__GameStateActions_spell_block_reason
    n_game_campaign_state_actions_py__GameStateActions_enact_political_action --> n_game_campaign_state_actions_py__GameStateActions_political_action_block_reason
    n_game_campaign_state_actions_py__GameStateActions_end_turn --> n_game_campaign_state_actions_py__GameStateActions_recalculate_support
    n_game_campaign_state_actions_py__GameStateActions_end_turn --> n_game_campaign_state_actions_py__GameStateActions_review_law_bills
    n_game_campaign_state_actions_py__GameStateActions_end_turn --> n_game_campaign_state_actions_py__GameStateActions_review_political_decrees
    n_game_campaign_state_actions_py__GameStateActions_end_turn --> n_game_campaign_state_actions_py__GameStateActions_support_recalculation_due
    n_game_campaign_state_actions_py__GameStateActions_spell_block_reason -.-> n_game_core_content_py__render
    n_game_campaign_state_actions_py__GameStateActions_cast_spell -.-> n_game_campaign_state_models_py__ActiveEffect
    n_game_campaign_state_actions_py__GameStateActions_cast_spell -.-> n_game_core_content_py__render
    n_game_campaign_state_actions_py__GameStateActions_recalculate_support -.-> n_game_core_content_py__render
    n_game_campaign_state_actions_py__GameStateActions_political_action_block_reason -.-> n_game_core_content_py__render
    n_game_campaign_state_actions_py__GameStateActions_enact_political_action -.-> n_game_campaign_state_models_py__PoliticalAct
    n_game_campaign_state_actions_py__GameStateActions_enact_political_action -.-> n_game_core_content_py__render
    n_game_campaign_state_actions_py__GameStateActions_review_political_decrees -.-> n_game_core_content_py__render
    n_game_campaign_state_actions_py__GameStateActions_law_bill_block_reason -.-> n_game_core_content_py__render
    n_game_campaign_state_actions_py__GameStateActions_review_law_bills -.-> n_game_core_content_py__render
    n_game_campaign_state_actions_py__GameStateActions_end_turn -.-> n_game_agents_ai_py__run_ai_turns
    n_game_campaign_state_actions_py__GameStateActions_end_turn -.-> n_game_agents_diplomacy_py__tick_diplomacy
    n_game_campaign_state_actions_py__GameStateActions_end_turn -.-> n_game_core_content_py__render
    n_game_campaign_state_actions_py__GameStateActions_end_turn -.-> n_game_politics_strategy_py__apply_strategy_orders
    n_game_campaign_state_actions_py__GameStateActions_end_turn -.-> n_game_politics_strategy_py__reset_strategy_orders
```

## Classes

<a id="gamestateactions"></a>

### `GameStateActions`

`class` | [game/campaign/state/actions.py:26](../../game/campaign/state/actions.py#L26)

```python
class GameStateActions
```

Subclasses: [`GameState`](game.campaign.state.__init__.py.md#gamestate)

Миксин магии, активных эффектов и завершения хода.

**Members**

| Member | Kind | Summary |
|---|---|---|
| [`spell_block_reason`](#gamestateactions-spell_block_reason) | method | Причина запрета заклинания или пустая строка. |
| [`cast_spell`](#gamestateactions-cast_spell) | method | Применяет заклинание и возвращает ``(успех, сообщение)``. |
| [`support_recalculation_due`](#gamestateactions-support_recalculation_due) | method | Наступил ли четырёхлетний пересмотр поддержки институтов. |
| [`recalculate_support`](#gamestateactions-recalculate_support) | method | Пересчитывает поддержку выборных институтов по итогам 4 лет. |
| [`political_action_block_reason`](#gamestateactions-political_action_block_reason) | method | Причина запрета принятия указа или закона либо пустая строка. |
| [`enact_political_action`](#gamestateactions-enact_political_action) | method | Принимает указ или закон и возвращает ``(успех, сообщение)``. |
| [`review_political_decrees`](#gamestateactions-review_political_decrees) | method | Проверяет указы с наступившим сроком судебной проверки. |
| [`law_bill_block_reason`](#gamestateactions-law_bill_block_reason) | method | Причина запрета внесения законопроекта или отмены закона. |
| [`propose_law`](#gamestateactions-propose_law) | method | Вносит законопроект о принятии закона. |
| [`repeal_law`](#gamestateactions-repeal_law) | method | Вносит законопроект об отмене действующего закона. |
| [`review_law_bills`](#gamestateactions-review_law_bills) | method | Рассматривает законопроекты с наступившим сроком решения Совета. |
| [`end_turn`](#gamestateactions-end_turn) | method | Проводит ход: мана и чары, налоги, стройка, штаб и соседи. |

<a id="gamestateactions-spell_block_reason"></a>

#### `GameStateActions.spell_block_reason`

`method` | [game/campaign/state/actions.py:29](../../game/campaign/state/actions.py#L29)

```python
def spell_block_reason(self, spell_key: str, target: str | None = None) -> str
```

Причина запрета заклинания или пустая строка.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `spell_key` | `str` |  |  |
| `target` | `str \| None` | `None` |  |

**Returns:** `str`

*Calls:* [`render`](game.core.content.py.md#render)

*Called by:* [`build_context`](game.agents.fsm.py.md#build_context), [`GameStateActions.cast_spell`](#gamestateactions-cast_spell)

<a id="gamestateactions-cast_spell"></a>

#### `GameStateActions.cast_spell`

`method` | [game/campaign/state/actions.py:48](../../game/campaign/state/actions.py#L48)

```python
def cast_spell(self, spell_key: str, target: str | None = None) -> tuple[bool, str]
```

Применяет заклинание и возвращает ``(успех, сообщение)``.

Молитвы и ритуалы накладывают бафф на собственную державу,
проклятия и ворожба — дебафф на державу ``target`` (по умолчанию
выбранную в `[`spell_target`](game.campaign.state.base.py.md#gamestatebase-spell_target)`). Ритуалы и ворожба создают
длительный эффект, который каждый ход тратит ману и после основной
фазы держится ещё ``residual_turns`` ходов.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `spell_key` | `str` |  |  |
| `target` | `str \| None` | `None` |  |

**Returns:** `tuple[bool, str]`

*Calls:* [`GameStateActions.spell_block_reason`](#gamestateactions-spell_block_reason), [`ActiveEffect`](game.campaign.state.models.py.md#activeeffect), [`render`](game.core.content.py.md#render)

*Called by:* [`execute_decision`](game.politics.decisions.py.md#execute_decision)

<a id="gamestateactions-support_recalculation_due"></a>

#### `GameStateActions.support_recalculation_due`

`method` | [game/campaign/state/actions.py:276](../../game/campaign/state/actions.py#L276)

```python
def support_recalculation_due(self) -> bool
```

Наступил ли четырёхлетний пересмотр поддержки институтов.

Отсчёт идёт от первого хода: пересмотр проводится при переходе
на ходы 49, 97, 145 и далее, то есть ровно раз в 48 ходов.

**Returns:** `bool`

*Called by:* [`GameStateActions.end_turn`](#gamestateactions-end_turn)

<a id="gamestateactions-recalculate_support"></a>

#### `GameStateActions.recalculate_support`

`method` | [game/campaign/state/actions.py:306](../../game/campaign/state/actions.py#L306)

```python
def recalculate_support(self) -> list[str]
```

Пересчитывает поддержку выборных институтов по итогам 4 лет.

Меняются только институты из ``recalculation.institutions``; шкалы
Синода и армии зависят исключительно от действий игрока. Новое
значение считается от текущего с ограничением границами шкалы и
детерминированно: скрытых счётчиков и случайности нет. Возвращает
события для журнала/доклада хода.

**Returns:** `list[str]`

*Calls:* [`render`](game.core.content.py.md#render)

*Called by:* [`GameStateActions.end_turn`](#gamestateactions-end_turn)

<a id="gamestateactions-political_action_block_reason"></a>

#### `GameStateActions.political_action_block_reason`

`method` | [game/campaign/state/actions.py:338](../../game/campaign/state/actions.py#L338)

```python
def political_action_block_reason(self, action_key: str, mode: str) -> str
```

Причина запрета принятия указа или закона либо пустая строка.

Проверяет существование действия, допустимость режима, отсутствие
уже действующей или проверяемой записи и достаточность золота/маны.
Все проверки выполняются до любого списания средств.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `action_key` | `str` |  |  |
| `mode` | `str` |  |  |

**Returns:** `str`

*Calls:* [`render`](game.core.content.py.md#render)

*Called by:* [`GameStateActions.enact_political_action`](#gamestateactions-enact_political_action)

<a id="gamestateactions-enact_political_action"></a>

#### `GameStateActions.enact_political_action`

`method` | [game/campaign/state/actions.py:378](../../game/campaign/state/actions.py#L378)

```python
def enact_political_action(self, action_key: str, mode: str = 'decree') -> tuple[bool, str]
```

Принимает указ или закон и возвращает ``(успех, сообщение)``.

Стоимость проверяется целиком до списания, поэтому при нехватке
золота или маны состояние не меняется. Действие вступает в силу
сразу: правило учитывается в расчётах через `[`political_rule_effect`](game.campaign.state.base.py.md#gamestatebase-political_rule_effect)`,
запись попадает в соответствующий список состояния, а событие —
детерминированно в `[`log`](game.campaign.state.base.py.md#gamestatebase-log)`. Указ с судебным риском отправляется на
проверку Верховного Суда (`[`review_decrees`](game.campaign.state.base.py.md#gamestatebase-review_decrees)`), закон — в
`[`enacted_laws`](game.campaign.state.base.py.md#gamestatebase-enacted_laws)`; указ без риска — в `[`active_decrees`](game.campaign.state.base.py.md#gamestatebase-active_decrees)`.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `action_key` | `str` |  |  |
| `mode` | `str` | `'decree'` |  |

**Returns:** `tuple[bool, str]`

*Calls:* [`GameStateActions.political_action_block_reason`](#gamestateactions-political_action_block_reason), [`PoliticalAct`](game.campaign.state.models.py.md#politicalact), [`render`](game.core.content.py.md#render)

<a id="gamestateactions-review_political_decrees"></a>

#### `GameStateActions.review_political_decrees`

`method` | [game/campaign/state/actions.py:457](../../game/campaign/state/actions.py#L457)

```python
def review_political_decrees(self) -> list[str]
```

Проверяет указы с наступившим сроком судебной проверки.

Вызывается из `[`end_turn`](#gamestateactions-end_turn)` после перехода на новый ход. Срок хранится
в поле `[`review_turn`](game.campaign.state.models.py.md#politicalact-review_turn)`, поэтому каждый ход приближает проверку; при
``review_turn <= turn`` принимается детерминированное решение по
сохранённым полям акта и риску из JSON каталога. Подтверждённый указ
переходит в действующие, отменённый переносится в `[`overturned_decrees`](game.campaign.state.base.py.md#gamestatebase-overturned_decrees)`,
его правила сразу перестают учитываться, а штраф из JSON списывается
один раз. Возвращает события для доклада хода и журнала.

**Returns:** `list[str]`

*Calls:* [`render`](game.core.content.py.md#render)

*Called by:* [`GameStateActions.end_turn`](#gamestateactions-end_turn)

<a id="gamestateactions-law_bill_block_reason"></a>

#### `GameStateActions.law_bill_block_reason`

`method` | [game/campaign/state/actions.py:527](../../game/campaign/state/actions.py#L527)

```python
def law_bill_block_reason(self, law_key: str, kind: str = 'enact') -> str
```

Причина запрета внесения законопроекта или отмены закона.

Для принятия проверяются активность и ожидание, конфликты с
действующими законами и законопроектами, требования `[`requires`](game.politics.laws.catalog.py.md#lawdefinition-requires)` и
цена. Для отмены проверяются активность, ожидание, зависимые
действующие законы и цена. Причины и тексты берутся из JSON.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `law_key` | `str` |  |  |
| `kind` | `str` | `'enact'` |  |

**Returns:** `str`

*Calls:* [`render`](game.core.content.py.md#render)

<a id="gamestateactions-propose_law"></a>

#### `GameStateActions.propose_law`

`method` | [game/campaign/state/actions.py:637](../../game/campaign/state/actions.py#L637)

```python
def propose_law(self, law_key: str) -> tuple[bool, str]
```

Вносит законопроект о принятии закона.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `law_key` | `str` |  |  |

**Returns:** `tuple[bool, str]`

<a id="gamestateactions-repeal_law"></a>

#### `GameStateActions.repeal_law`

`method` | [game/campaign/state/actions.py:642](../../game/campaign/state/actions.py#L642)

```python
def repeal_law(self, law_key: str) -> tuple[bool, str]
```

Вносит законопроект об отмене действующего закона.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `law_key` | `str` |  |  |

**Returns:** `tuple[bool, str]`

<a id="gamestateactions-review_law_bills"></a>

#### `GameStateActions.review_law_bills`

`method` | [game/campaign/state/actions.py:690](../../game/campaign/state/actions.py#L690)

```python
def review_law_bills(self) -> list[str]
```

Рассматривает законопроекты с наступившим сроком решения Совета.

Перед голосованием Совет проверяет совместимость: законопроект о
принятии отклоняется при конфликте с действующим законом или
отсутствии требуемого закона; отмена не проводится, если от закона
зависят другие действующие законы. При принятии закона учитываются
дополнительные активные законы (`[`complements`](game.politics.laws.catalog.py.md#lawdefinition-complements)`) и разовые эффекты,
при отмене — разовые последствия `[`on_repeal`](game.politics.laws.catalog.py.md#lawdefinition-on_repeal)`. Все тексты решений
берутся из ``laws.json``.

**Returns:** `list[str]`

*Calls:* [`render`](game.core.content.py.md#render)

*Called by:* [`GameStateActions.end_turn`](#gamestateactions-end_turn)

<a id="gamestateactions-end_turn"></a>

#### `GameStateActions.end_turn`

`method` | [game/campaign/state/actions.py:822](../../game/campaign/state/actions.py#L822)

```python
def end_turn(self) -> list[str]
```

Проводит ход: мана и чары, налоги, стройка, штаб и соседи.

**Returns:** `list[str]`

*Calls:* [`run_ai_turns`](game.agents.ai.py.md#run_ai_turns), [`tick_diplomacy`](game.agents.diplomacy.py.md#tick_diplomacy), [`GameStateActions.recalculate_support`](#gamestateactions-recalculate_support), [`GameStateActions.review_law_bills`](#gamestateactions-review_law_bills), [`GameStateActions.review_political_decrees`](#gamestateactions-review_political_decrees), [`GameStateActions.support_recalculation_due`](#gamestateactions-support_recalculation_due), [`render`](game.core.content.py.md#render), [`apply_strategy_orders`](game.politics.strategy.py.md#apply_strategy_orders), [`reset_strategy_orders`](game.politics.strategy.py.md#reset_strategy_orders)

*Called by:* [`App.end_turn`](game.presentation.app.py.md#app-end_turn)

---
