# `game.politics.factions.state`

> Source: [game/politics/factions/state.py:1](../../game/politics/factions/state.py#L1) | language `py` | coverage 100.0% | [API index](../index.md)

Недовольство фракций, дебаффы и их влияние на состояние партии.

Модуль содержит примесь `[`GameStateFactionsMixin`](#gamestatefactionsmixin)` и чистые функции расчёта.
Недовольство выводится из шкал поддержки (``factions.discontent_source``
минус поддержка, с ограничением ``discontent_min..discontent_max``), а из
лестницы дебаффов фракции действует только наивысшая достигнутая ступень.
Эффекты дебаффов складываются через общие множители и бонусы состояния.
Модуль не зависит от pygame.

## Contents

- **Classes:** [`GameStateFactionsMixin`](#gamestatefactionsmixin)
- **Functions:** [`clamp_discontent`](#clamp_discontent), [`discontent_for_support`](#discontent_for_support), [`active_debuff_for`](#active_debuff_for), [`expected_faction_state`](#expected_faction_state)

## Call Graph

Solid arrows stay in this module, dashed arrows leave it.

```mermaid
flowchart LR
    n_game_politics_factions_state_py__discontent_for_support(["discontent_for_support"])
    n_game_politics_factions_state_py__clamp_discontent(["clamp_discontent"])
    n_game_politics_factions_state_py__expected_faction_state(["expected_faction_state"])
    n_game_politics_factions_state_py__active_debuff_for(["active_debuff_for"])
    n_game_politics_factions_state_py__GameStateFactionsMixin_faction_discontent_value(["GameStateFactionsMixin.faction_discontent_value"])
    n_game_politics_factions_state_py__GameStateFactionsMixin_faction_definition(["GameStateFactionsMixin.faction_definition"])
    n_game_politics_factions_state_py__GameStateFactionsMixin_faction_discontents(["GameStateFactionsMixin.faction_discontents"])
    n_game_politics_factions_state_py__GameStateFactionsMixin_faction_debuff_for(["GameStateFactionsMixin.faction_debuff_for"])
    n_game_politics_factions_state_py__GameStateFactionsMixin_faction_debuff_entries(["GameStateFactionsMixin.faction_debuff_entries"])
    n_game_politics_factions_state_py__GameStateFactionsMixin_faction_debuffs(["GameStateFactionsMixin.faction_debuffs"])
    n_game_politics_factions_state_py__GameStateFactionsMixin_faction_level(["GameStateFactionsMixin.faction_level"])
    n_game_politics_factions_state_py__GameStateFactionsMixin_discontent_faction_count(["GameStateFactionsMixin.discontent_faction_count"])
    n_game_politics_factions_state_py__GameStateFactionsMixin_ensure_faction_state(["GameStateFactionsMixin.ensure_faction_state"])
    n_game_politics_factions_state_py__GameStateFactionsMixin_extreme_discontent_factions(["GameStateFactionsMixin.extreme_discontent_factions"])
    n_game_politics_factions_state_py__GameStateFactionsMixin_coup_threshold(["GameStateFactionsMixin.coup_threshold"])
    n_game_politics_factions_state_py__GameStateFactionsMixin_coup_risk_faction(["GameStateFactionsMixin.coup_risk_faction"])
    n_game_politics_factions_state_py__GameStateFactionsMixin_coup_trigger_faction(["GameStateFactionsMixin.coup_trigger_faction"])
    n_game_politics_factions_state_py__GameStateFactionsMixin_coup_probability_for(["GameStateFactionsMixin.coup_probability_for"])
    n_game_politics_factions_state_py__GameStateFactionsMixin_current_coup_risk(["GameStateFactionsMixin.current_coup_risk"])
    n_game_politics_factions_state_py__GameStateFactionsMixin_resolve_coup_if_due(["GameStateFactionsMixin.resolve_coup_if_due"])
    n_game_politics_factions_state_py__discontent_for_support --> n_game_politics_factions_state_py__clamp_discontent
    n_game_politics_factions_state_py__expected_faction_state --> n_game_politics_factions_state_py__active_debuff_for
    n_game_politics_factions_state_py__expected_faction_state --> n_game_politics_factions_state_py__discontent_for_support
    n_game_politics_factions_state_py__GameStateFactionsMixin_faction_discontent_value --> n_game_politics_factions_state_py__GameStateFactionsMixin_faction_definition
    n_game_politics_factions_state_py__GameStateFactionsMixin_faction_discontent_value --> n_game_politics_factions_state_py__discontent_for_support
    n_game_politics_factions_state_py__GameStateFactionsMixin_faction_discontents --> n_game_politics_factions_state_py__GameStateFactionsMixin_faction_discontent_value
    n_game_politics_factions_state_py__GameStateFactionsMixin_faction_debuff_for --> n_game_politics_factions_state_py__GameStateFactionsMixin_faction_definition
    n_game_politics_factions_state_py__GameStateFactionsMixin_faction_debuff_for --> n_game_politics_factions_state_py__GameStateFactionsMixin_faction_discontent_value
    n_game_politics_factions_state_py__GameStateFactionsMixin_faction_debuff_for --> n_game_politics_factions_state_py__active_debuff_for
    n_game_politics_factions_state_py__GameStateFactionsMixin_faction_debuff_entries --> n_game_politics_factions_state_py__GameStateFactionsMixin_faction_debuff_for
    n_game_politics_factions_state_py__GameStateFactionsMixin_faction_debuffs --> n_game_politics_factions_state_py__GameStateFactionsMixin_faction_debuff_entries
    n_game_politics_factions_state_py__GameStateFactionsMixin_faction_level --> n_game_politics_factions_state_py__GameStateFactionsMixin_faction_definition
    n_game_politics_factions_state_py__GameStateFactionsMixin_faction_level --> n_game_politics_factions_state_py__GameStateFactionsMixin_faction_discontent_value
    n_game_politics_factions_state_py__GameStateFactionsMixin_discontent_faction_count --> n_game_politics_factions_state_py__GameStateFactionsMixin_faction_discontent_value
    n_game_politics_factions_state_py__GameStateFactionsMixin_ensure_faction_state --> n_game_politics_factions_state_py__expected_faction_state
    n_game_politics_factions_state_py__GameStateFactionsMixin_extreme_discontent_factions --> n_game_politics_factions_state_py__GameStateFactionsMixin_coup_threshold
    n_game_politics_factions_state_py__GameStateFactionsMixin_extreme_discontent_factions --> n_game_politics_factions_state_py__GameStateFactionsMixin_faction_discontent_value
    n_game_politics_factions_state_py__GameStateFactionsMixin_coup_risk_faction --> n_game_politics_factions_state_py__GameStateFactionsMixin_extreme_discontent_factions
    n_game_politics_factions_state_py__GameStateFactionsMixin_coup_trigger_faction --> n_game_politics_factions_state_py__GameStateFactionsMixin_extreme_discontent_factions
    n_game_politics_factions_state_py__GameStateFactionsMixin_coup_probability_for --> n_game_politics_factions_state_py__GameStateFactionsMixin_faction_definition
    n_game_politics_factions_state_py__GameStateFactionsMixin_coup_probability_for --> n_game_politics_factions_state_py__GameStateFactionsMixin_faction_discontent_value
    n_game_politics_factions_state_py__GameStateFactionsMixin_current_coup_risk --> n_game_politics_factions_state_py__GameStateFactionsMixin_coup_probability_for
    n_game_politics_factions_state_py__GameStateFactionsMixin_current_coup_risk --> n_game_politics_factions_state_py__GameStateFactionsMixin_coup_risk_faction
    n_game_politics_factions_state_py__GameStateFactionsMixin_resolve_coup_if_due --> n_game_politics_factions_state_py__GameStateFactionsMixin_coup_probability_for
```

## Classes

<a id="gamestatefactionsmixin"></a>

### `GameStateFactionsMixin`

`class` | [game/politics/factions/state.py:94](../../game/politics/factions/state.py#L94)

```python
class GameStateFactionsMixin
```

Subclasses: [`GameState`](game.campaign.state.__init__.py.md#gamestate)

Расчёт недовольства, активных дебаффов и их эффектов.

**Members**

| Member | Kind | Summary |
|---|---|---|
| [`faction_definition`](#gamestatefactionsmixin-faction_definition) | method | Определение фракции по ключу из JSON. |
| [`faction_discontent_value`](#gamestatefactionsmixin-faction_discontent_value) | method | Текущее недовольство фракции из её шкалы поддержки. |
| [`faction_discontents`](#gamestatefactionsmixin-faction_discontents) | method | Недовольство всех фракций в порядке JSON. |
| [`faction_debuff_for`](#gamestatefactionsmixin-faction_debuff_for) | method | Действующий дебафф фракции (наивысшая достигнутая ступень). |
| [`faction_debuff_entries`](#gamestatefactionsmixin-faction_debuff_entries) | method | Пары «фракция — действующий дебафф» в порядке JSON. |
| [`faction_debuffs`](#gamestatefactionsmixin-faction_debuffs) | method | Действующие дебаффы всех фракций в порядке JSON. |
| [`faction_level`](#gamestatefactionsmixin-faction_level) | method | Ступень недовольства фракции по её порогам из JSON. |
| [`discontent_faction_count`](#gamestatefactionsmixin-discontent_faction_count) | method | Число фракций, достигших порога недовольства ``discontent``. |
| [`ensure_faction_state`](#gamestatefactionsmixin-ensure_faction_state) | method | Синхронизирует сохранённые расчётные поля с текущей поддержкой. |
| [`coup_threshold`](#gamestatefactionsmixin-coup_threshold) | method | Порог недовольства, при котором начинается переворот. |
| [`extreme_discontent_factions`](#gamestatefactionsmixin-extreme_discontent_factions) | method | Фракции, чьё недовольство достигло крайнего порога. |
| [`coup_risk_faction`](#gamestatefactionsmixin-coup_risk_faction) | method | Фракция с наибольшим крайним недовольством (для прогноза). |
| [`coup_trigger_faction`](#gamestatefactionsmixin-coup_trigger_faction) | method | Кто может совершить переворот: крайнее недовольство без попытки. |
| [`coup_probability_for`](#gamestatefactionsmixin-coup_probability_for) | method | Вероятность успеха переворота указанной фракции из JSON. |
| [`current_coup_risk`](#gamestatefactionsmixin-current_coup_risk) | method | Фракция крайнего недовольства и вероятность её переворота. |
| [`resolve_coup_if_due`](#gamestatefactionsmixin-resolve_coup_if_due) | method | Проводит переворот, если фракция достигла крайнего недовольства. |
| [`faction_effect_multiplier`](#gamestatefactionsmixin-faction_effect_multiplier) | method | Произведение множителей `[`effect`](game.campaign.spells.py.md#spell-effect)` действующих дебаффов фракций. |
| [`faction_effect_bonus`](#gamestatefactionsmixin-faction_effect_bonus) | method | Сумма прибавок `[`effect`](game.campaign.spells.py.md#spell-effect)` действующих дебаффов фракций. |
| [`political_stability_per_turn`](#gamestatefactionsmixin-political_stability_per_turn) | method | Суммарное изменение внутренней стабильности за ход. |
| [`faction_debuff_report_line`](#gamestatefactionsmixin-faction_debuff_report_line) | method | Строка об активных дебаффах фракций для докладов хода. |
| [`faction_discontent_report_line`](#gamestatefactionsmixin-faction_discontent_report_line) | method | Строка недовольства всех фракций для докладов хода. |
| [`faction_coup_risk_report_line`](#gamestatefactionsmixin-faction_coup_risk_report_line) | method | Строка прогноза переворота с финансированием МВД. |
| [`coup_attempt_report_line`](#gamestatefactionsmixin-coup_attempt_report_line) | method | Строка об итоге последней попытки переворота для докладов. |
| [`faction_state_report_lines`](#gamestatefactionsmixin-faction_state_report_lines) | method | Сводка недовольства, угрозы и последнего переворота. |

<a id="gamestatefactionsmixin-faction_definition"></a>

#### `GameStateFactionsMixin.faction_definition`

`method` | [game/politics/factions/state.py:100](../../game/politics/factions/state.py#L100)

```python
def faction_definition(self, key: str) -> FactionDefinition
```

Определение фракции по ключу из JSON.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `key` | `str` |  |  |

**Returns:** `FactionDefinition`

**Raises**

- `ValueError`: (raised in the body, not documented)

*Called by:* [`GameStateFactionsMixin.coup_attempt_report_line`](#gamestatefactionsmixin-coup_attempt_report_line), [`GameStateFactionsMixin.coup_probability_for`](#gamestatefactionsmixin-coup_probability_for), [`GameStateFactionsMixin.faction_coup_risk_report_line`](#gamestatefactionsmixin-faction_coup_risk_report_line), [`GameStateFactionsMixin.faction_debuff_for`](#gamestatefactionsmixin-faction_debuff_for), [`GameStateFactionsMixin.faction_discontent_value`](#gamestatefactionsmixin-faction_discontent_value), [`GameStateFactionsMixin.faction_level`](#gamestatefactionsmixin-faction_level), [`GameStateFactionsMixin.resolve_coup_if_due`](#gamestatefactionsmixin-resolve_coup_if_due)

<a id="gamestatefactionsmixin-faction_discontent_value"></a>

#### `GameStateFactionsMixin.faction_discontent_value`

`method` | [game/politics/factions/state.py:109](../../game/politics/factions/state.py#L109)

```python
def faction_discontent_value(self, key: str) -> float
```

Текущее недовольство фракции из её шкалы поддержки.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `key` | `str` |  |  |

**Returns:** `float`

*Calls:* [`GameStateFactionsMixin.faction_definition`](#gamestatefactionsmixin-faction_definition), [`discontent_for_support`](#discontent_for_support)

*Called by:* [`GameStateFactionsMixin.coup_probability_for`](#gamestatefactionsmixin-coup_probability_for), [`GameStateFactionsMixin.discontent_faction_count`](#gamestatefactionsmixin-discontent_faction_count), [`GameStateFactionsMixin.extreme_discontent_factions`](#gamestatefactionsmixin-extreme_discontent_factions), [`GameStateFactionsMixin.faction_debuff_for`](#gamestatefactionsmixin-faction_debuff_for), [`GameStateFactionsMixin.faction_discontent_report_line`](#gamestatefactionsmixin-faction_discontent_report_line), [`GameStateFactionsMixin.faction_discontents`](#gamestatefactionsmixin-faction_discontents), [`GameStateFactionsMixin.faction_level`](#gamestatefactionsmixin-faction_level)

<a id="gamestatefactionsmixin-faction_discontents"></a>

#### `GameStateFactionsMixin.faction_discontents`

`method` | [game/politics/factions/state.py:118](../../game/politics/factions/state.py#L118)

```python
def faction_discontents(self) -> dict[str, float]
```

Недовольство всех фракций в порядке JSON.

**Returns:** `dict[str, float]`

*Calls:* [`GameStateFactionsMixin.faction_discontent_value`](#gamestatefactionsmixin-faction_discontent_value)

<a id="gamestatefactionsmixin-faction_debuff_for"></a>

#### `GameStateFactionsMixin.faction_debuff_for`

`method` | [game/politics/factions/state.py:126](../../game/politics/factions/state.py#L126)

```python
def faction_debuff_for(self, key: str) -> FactionDebuff | None
```

Действующий дебафф фракции (наивысшая достигнутая ступень).

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `key` | `str` |  |  |

**Returns:** `FactionDebuff | None`

*Calls:* [`GameStateFactionsMixin.faction_definition`](#gamestatefactionsmixin-faction_definition), [`GameStateFactionsMixin.faction_discontent_value`](#gamestatefactionsmixin-faction_discontent_value), [`active_debuff_for`](#active_debuff_for)

*Called by:* [`GameStateFactionsMixin.faction_debuff_entries`](#gamestatefactionsmixin-faction_debuff_entries)

<a id="gamestatefactionsmixin-faction_debuff_entries"></a>

#### `GameStateFactionsMixin.faction_debuff_entries`

`method` | [game/politics/factions/state.py:134](../../game/politics/factions/state.py#L134)

```python
def faction_debuff_entries(self) -> list[tuple[FactionDefinition, FactionDebuff]]
```

Пары «фракция — действующий дебафф» в порядке JSON.

**Returns:** `list[tuple[FactionDefinition, FactionDebuff]]`

*Calls:* [`GameStateFactionsMixin.faction_debuff_for`](#gamestatefactionsmixin-faction_debuff_for)

*Called by:* [`GameStateFactionsMixin.faction_debuff_report_line`](#gamestatefactionsmixin-faction_debuff_report_line), [`GameStateFactionsMixin.faction_debuffs`](#gamestatefactionsmixin-faction_debuffs), [`GameStateFactionsMixin.faction_effect_bonus`](#gamestatefactionsmixin-faction_effect_bonus), [`GameStateFactionsMixin.faction_effect_multiplier`](#gamestatefactionsmixin-faction_effect_multiplier)

<a id="gamestatefactionsmixin-faction_debuffs"></a>

#### `GameStateFactionsMixin.faction_debuffs`

`method` | [game/politics/factions/state.py:147](../../game/politics/factions/state.py#L147)

```python
def faction_debuffs(self) -> tuple[FactionDebuff, ...]
```

Действующие дебаффы всех фракций в порядке JSON.

**Returns:** `tuple[FactionDebuff, ...]`

*Calls:* [`GameStateFactionsMixin.faction_debuff_entries`](#gamestatefactionsmixin-faction_debuff_entries)

<a id="gamestatefactionsmixin-faction_level"></a>

#### `GameStateFactionsMixin.faction_level`

`method` | [game/politics/factions/state.py:152](../../game/politics/factions/state.py#L152)

```python
def faction_level(self, key: str) -> str
```

Ступень недовольства фракции по её порогам из JSON.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `key` | `str` |  |  |

**Returns:** `str`

*Calls:* [`GameStateFactionsMixin.faction_definition`](#gamestatefactionsmixin-faction_definition), [`GameStateFactionsMixin.faction_discontent_value`](#gamestatefactionsmixin-faction_discontent_value)

<a id="gamestatefactionsmixin-discontent_faction_count"></a>

#### `GameStateFactionsMixin.discontent_faction_count`

`method` | [game/politics/factions/state.py:166](../../game/politics/factions/state.py#L166)

```python
def discontent_faction_count(self) -> int
```

Число фракций, достигших порога недовольства ``discontent``.

**Returns:** `int`

*Calls:* [`GameStateFactionsMixin.faction_discontent_value`](#gamestatefactionsmixin-faction_discontent_value)

*Called by:* [`build_context`](game.politics.actions.py.md#build_context)

<a id="gamestatefactionsmixin-ensure_faction_state"></a>

#### `GameStateFactionsMixin.ensure_faction_state`

`method` | [game/politics/factions/state.py:180](../../game/politics/factions/state.py#L180)

```python
def ensure_faction_state(self) -> None
```

Синхронизирует сохранённые расчётные поля с текущей поддержкой.

*Calls:* [`expected_faction_state`](#expected_faction_state)

*Called by:* [`GameStateFactionsMixin.resolve_coup_if_due`](#gamestatefactionsmixin-resolve_coup_if_due)

<a id="gamestatefactionsmixin-coup_threshold"></a>

#### `GameStateFactionsMixin.coup_threshold`

`method` | [game/politics/factions/state.py:195](../../game/politics/factions/state.py#L195)

```python
def coup_threshold(self) -> float
```

Порог недовольства, при котором начинается переворот.

**Returns:** `float`

*Called by:* [`GameStateFactionsMixin.extreme_discontent_factions`](#gamestatefactionsmixin-extreme_discontent_factions)

<a id="gamestatefactionsmixin-extreme_discontent_factions"></a>

#### `GameStateFactionsMixin.extreme_discontent_factions`

`method` | [game/politics/factions/state.py:200](../../game/politics/factions/state.py#L200)

```python
def extreme_discontent_factions(self) -> tuple[str, ...]
```

Фракции, чьё недовольство достигло крайнего порога.

**Returns:** `tuple[str, ...]`

*Calls:* [`GameStateFactionsMixin.coup_threshold`](#gamestatefactionsmixin-coup_threshold), [`GameStateFactionsMixin.faction_discontent_value`](#gamestatefactionsmixin-faction_discontent_value)

*Called by:* [`GameStateFactionsMixin.coup_risk_faction`](#gamestatefactionsmixin-coup_risk_faction), [`GameStateFactionsMixin.coup_trigger_faction`](#gamestatefactionsmixin-coup_trigger_faction)

<a id="gamestatefactionsmixin-coup_risk_faction"></a>

#### `GameStateFactionsMixin.coup_risk_faction`

`method` | [game/politics/factions/state.py:236](../../game/politics/factions/state.py#L236)

```python
def coup_risk_faction(self) -> str | None
```

Фракция с наибольшим крайним недовольством (для прогноза).

**Returns:** `str | None`

*Calls:* [`GameStateFactionsMixin.extreme_discontent_factions`](#gamestatefactionsmixin-extreme_discontent_factions)

*Called by:* [`GameStateFactionsMixin.current_coup_risk`](#gamestatefactionsmixin-current_coup_risk)

<a id="gamestatefactionsmixin-coup_trigger_faction"></a>

#### `GameStateFactionsMixin.coup_trigger_faction`

`method` | [game/politics/factions/state.py:243](../../game/politics/factions/state.py#L243)

```python
def coup_trigger_faction(self) -> str | None
```

Кто может совершить переворот: крайнее недовольство без попытки.

**Returns:** `str | None`

*Calls:* [`GameStateFactionsMixin.extreme_discontent_factions`](#gamestatefactionsmixin-extreme_discontent_factions)

*Called by:* [`GameStateFactionsMixin.resolve_coup_if_due`](#gamestatefactionsmixin-resolve_coup_if_due)

<a id="gamestatefactionsmixin-coup_probability_for"></a>

#### `GameStateFactionsMixin.coup_probability_for`

`method` | [game/politics/factions/state.py:254](../../game/politics/factions/state.py#L254)

```python
def coup_probability_for(self, faction_key: str) -> float
```

Вероятность успеха переворота указанной фракции из JSON.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `faction_key` | `str` |  |  |

**Returns:** `float`

*Calls:* [`coup_probability`](game.politics.factions.coup.py.md#coup_probability), [`GameStateFactionsMixin.faction_definition`](#gamestatefactionsmixin-faction_definition), [`GameStateFactionsMixin.faction_discontent_value`](#gamestatefactionsmixin-faction_discontent_value)

*Called by:* [`GameStateFactionsMixin.current_coup_risk`](#gamestatefactionsmixin-current_coup_risk), [`GameStateFactionsMixin.resolve_coup_if_due`](#gamestatefactionsmixin-resolve_coup_if_due)

<a id="gamestatefactionsmixin-current_coup_risk"></a>

#### `GameStateFactionsMixin.current_coup_risk`

`method` | [game/politics/factions/state.py:272](../../game/politics/factions/state.py#L272)

```python
def current_coup_risk(self) -> tuple[str, float] | None
```

Фракция крайнего недовольства и вероятность её переворота.

**Returns:** `tuple[str, float] | None`

*Calls:* [`GameStateFactionsMixin.coup_probability_for`](#gamestatefactionsmixin-coup_probability_for), [`GameStateFactionsMixin.coup_risk_faction`](#gamestatefactionsmixin-coup_risk_faction)

*Called by:* [`GameStateFactionsMixin.faction_coup_risk_report_line`](#gamestatefactionsmixin-faction_coup_risk_report_line)

<a id="gamestatefactionsmixin-resolve_coup_if_due"></a>

#### `GameStateFactionsMixin.resolve_coup_if_due`

`method` | [game/politics/factions/state.py:280](../../game/politics/factions/state.py#L280)

```python
def resolve_coup_if_due(self) -> list[str]
```

Проводит переворот, если фракция достигла крайнего недовольства.

Каждая фракция пытается совершить переворот один раз за непрерывный
период крайнего недовольства; после восстановления поддержки отметка
сбрасывается, и новый кризис снова проверяется. Бросок детерминирован
и сохраняется в `[`last_coup_attempt`](game.campaign.state.base.py.md#gamestatebase-last_coup_attempt)` вместе с шансом и исходом.

**Returns:** `list[str]`

*Calls:* [`render`](game.core.content.py.md#render), [`CoupAttempt`](game.politics.factions.coup.py.md#coupattempt), [`coup_roll`](game.politics.factions.coup.py.md#coup_roll), [`GameStateFactionsMixin.coup_probability_for`](#gamestatefactionsmixin-coup_probability_for), [`GameStateFactionsMixin.coup_trigger_faction`](#gamestatefactionsmixin-coup_trigger_faction), [`GameStateFactionsMixin.ensure_faction_state`](#gamestatefactionsmixin-ensure_faction_state), [`GameStateFactionsMixin.faction_definition`](#gamestatefactionsmixin-faction_definition)

<a id="gamestatefactionsmixin-faction_effect_multiplier"></a>

#### `GameStateFactionsMixin.faction_effect_multiplier`

`method` | [game/politics/factions/state.py:335](../../game/politics/factions/state.py#L335)

```python
def faction_effect_multiplier(self, effect: str) -> float
```

Произведение множителей `[`effect`](game.campaign.spells.py.md#spell-effect)` действующих дебаффов фракций.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `effect` | `str` |  |  |

**Returns:** `float`

*Calls:* [`GameStateFactionsMixin.faction_debuff_entries`](#gamestatefactionsmixin-faction_debuff_entries)

<a id="gamestatefactionsmixin-faction_effect_bonus"></a>

#### `GameStateFactionsMixin.faction_effect_bonus`

`method` | [game/politics/factions/state.py:345](../../game/politics/factions/state.py#L345)

```python
def faction_effect_bonus(self, effect: str) -> float
```

Сумма прибавок `[`effect`](game.campaign.spells.py.md#spell-effect)` действующих дебаффов фракций.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `effect` | `str` |  |  |

**Returns:** `float`

*Calls:* [`GameStateFactionsMixin.faction_debuff_entries`](#gamestatefactionsmixin-faction_debuff_entries)

*Called by:* [`GameStateFactionsMixin.political_stability_per_turn`](#gamestatefactionsmixin-political_stability_per_turn)

<a id="gamestatefactionsmixin-political_stability_per_turn"></a>

#### `GameStateFactionsMixin.political_stability_per_turn`

`method` | [game/politics/factions/state.py:353](../../game/politics/factions/state.py#L353)

```python
def political_stability_per_turn(self) -> float
```

Суммарное изменение внутренней стабильности за ход.

Складывает правила действующих актов и дебаффы недовольных фракций.

**Returns:** `float`

*Calls:* [`GameStateFactionsMixin.faction_effect_bonus`](#gamestatefactionsmixin-faction_effect_bonus)

<a id="gamestatefactionsmixin-faction_debuff_report_line"></a>

#### `GameStateFactionsMixin.faction_debuff_report_line`

`method` | [game/politics/factions/state.py:363](../../game/politics/factions/state.py#L363)

```python
def faction_debuff_report_line(self) -> str
```

Строка об активных дебаффах фракций для докладов хода.

**Returns:** `str`

*Calls:* [`render`](game.core.content.py.md#render), [`GameStateFactionsMixin.faction_debuff_entries`](#gamestatefactionsmixin-faction_debuff_entries)

<a id="gamestatefactionsmixin-faction_discontent_report_line"></a>

#### `GameStateFactionsMixin.faction_discontent_report_line`

`method` | [game/politics/factions/state.py:380](../../game/politics/factions/state.py#L380)

```python
def faction_discontent_report_line(self) -> str
```

Строка недовольства всех фракций для докладов хода.

**Returns:** `str`

*Calls:* [`render`](game.core.content.py.md#render), [`GameStateFactionsMixin.faction_discontent_value`](#gamestatefactionsmixin-faction_discontent_value)

*Called by:* [`GameStateFactionsMixin.faction_state_report_lines`](#gamestatefactionsmixin-faction_state_report_lines)

<a id="gamestatefactionsmixin-faction_coup_risk_report_line"></a>

#### `GameStateFactionsMixin.faction_coup_risk_report_line`

`method` | [game/politics/factions/state.py:398](../../game/politics/factions/state.py#L398)

```python
def faction_coup_risk_report_line(self) -> str
```

Строка прогноза переворота с финансированием МВД.

**Returns:** `str`

*Calls:* [`render`](game.core.content.py.md#render), [`GameStateFactionsMixin.current_coup_risk`](#gamestatefactionsmixin-current_coup_risk), [`GameStateFactionsMixin.faction_definition`](#gamestatefactionsmixin-faction_definition)

*Called by:* [`GameStateFactionsMixin.faction_state_report_lines`](#gamestatefactionsmixin-faction_state_report_lines)

<a id="gamestatefactionsmixin-coup_attempt_report_line"></a>

#### `GameStateFactionsMixin.coup_attempt_report_line`

`method` | [game/politics/factions/state.py:417](../../game/politics/factions/state.py#L417)

```python
def coup_attempt_report_line(self) -> str
```

Строка об итоге последней попытки переворота для докладов.

**Returns:** `str`

*Calls:* [`render`](game.core.content.py.md#render), [`GameStateFactionsMixin.faction_definition`](#gamestatefactionsmixin-faction_definition)

*Called by:* [`GameStateFactionsMixin.faction_state_report_lines`](#gamestatefactionsmixin-faction_state_report_lines)

<a id="gamestatefactionsmixin-faction_state_report_lines"></a>

#### `GameStateFactionsMixin.faction_state_report_lines`

`method` | [game/politics/factions/state.py:441](../../game/politics/factions/state.py#L441)

```python
def faction_state_report_lines(self) -> list[str]
```

Сводка недовольства, угрозы и последнего переворота.

**Returns:** `list[str]`

*Calls:* [`GameStateFactionsMixin.coup_attempt_report_line`](#gamestatefactionsmixin-coup_attempt_report_line), [`GameStateFactionsMixin.faction_coup_risk_report_line`](#gamestatefactionsmixin-faction_coup_risk_report_line), [`GameStateFactionsMixin.faction_discontent_report_line`](#gamestatefactionsmixin-faction_discontent_report_line)

---

## Functions

<a id="clamp_discontent"></a>

### `clamp_discontent`

`function` | [game/politics/factions/state.py:46](../../game/politics/factions/state.py#L46)

```python
def clamp_discontent(value: float, rules: FactionRules) -> float
```

Ограничивает недовольство диапазоном из JSON.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `value` | `float` |  |  |
| `rules` | `FactionRules` |  |  |

**Returns:** `float`

*Called by:* [`discontent_for_support`](#discontent_for_support)

---

<a id="discontent_for_support"></a>

### `discontent_for_support`

`function` | [game/politics/factions/state.py:55](../../game/politics/factions/state.py#L55)

```python
def discontent_for_support(rules: FactionRules, faction: FactionDefinition, support: float) -> float
```

Недовольство фракции из её шкалы поддержки.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `rules` | `FactionRules` |  |  |
| `faction` | `FactionDefinition` |  |  |
| `support` | `float` |  |  |

**Returns:** `float`

*Calls:* [`clamp_discontent`](#clamp_discontent)

*Called by:* [`GameStateFactionsMixin.faction_discontent_value`](#gamestatefactionsmixin-faction_discontent_value), [`expected_faction_state`](#expected_faction_state)

---

<a id="active_debuff_for"></a>

### `active_debuff_for`

`function` | [game/politics/factions/state.py:63](../../game/politics/factions/state.py#L63)

```python
def active_debuff_for(faction: FactionDefinition, discontent: float) -> FactionDebuff | None
```

Наивысшая достигнутая ступень дебаффа фракции или ``None``.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `faction` | `FactionDefinition` |  |  |
| `discontent` | `float` |  |  |

**Returns:** `FactionDebuff | None`

*Called by:* [`GameStateFactionsMixin.faction_debuff_for`](#gamestatefactionsmixin-faction_debuff_for), [`expected_faction_state`](#expected_faction_state)

---

<a id="expected_faction_state"></a>

### `expected_faction_state`

`function` | [game/politics/factions/state.py:75](../../game/politics/factions/state.py#L75)

```python
def expected_faction_state(rules: FactionRules, support_people: Mapping[str, float]) -> tuple[dict[str, float], list[str]]
```

Расчётные недовольство и активные дебаффы по шкалам поддержки.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `rules` | `FactionRules` |  |  |
| `support_people` | `Mapping[str, float]` |  |  |

**Returns:** `tuple[dict[str, float], list[str]]`

*Calls:* [`active_debuff_for`](#active_debuff_for), [`discontent_for_support`](#discontent_for_support)

*Called by:* [`GameStateFactionsMixin.ensure_faction_state`](#gamestatefactionsmixin-ensure_faction_state)

---
