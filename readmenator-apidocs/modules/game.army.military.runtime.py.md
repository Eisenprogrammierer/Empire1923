# `game.army.military.runtime`

> Source: [game/army/military/runtime.py:1](../../game/army/military/runtime.py#L1) | language `py` | coverage 100.0% | [API index](../index.md)

Боевые расчёты, размещение, экземпляры и академии военной системы.

Выделено из `[`game.army.military`](game.army.military.__init__.py.md)`: функции чтения/изменения состояния,
статусы и мощь формирований, размещение, найм/роспуск, академии и доли
состава. Каталог и операции конструктора/боёв — в соседних модулях.

## Contents

- **Functions:** [`formation_units`](#formation_units), [`formation_status`](#formation_status), [`formation_personnel`](#formation_personnel), [`formation_attack`](#formation_attack), [`formation_defense`](#formation_defense), [`formation_power`](#formation_power), [`formation_modifier_counts`](#formation_modifier_counts), [`formation_modifiers_text`](#formation_modifiers_text), [`readiness_for`](#readiness_for), [`readiness_label`](#readiness_label), [`readiness_counts`](#readiness_counts), [`refresh_readiness_levels`](#refresh_readiness_levels), [`normalize_readiness`](#normalize_readiness), [`finish_battle_readiness`](#finish_battle_readiness), [`unit_placement_allowed`](#unit_placement_allowed), [`placement_reason`](#placement_reason), [`recruit_placement_reason`](#recruit_placement_reason), [`add_recruited_unit`](#add_recruited_unit), [`remove_promoted_unit`](#remove_promoted_unit), [`detach_instance`](#detach_instance), [`academy_state`](#academy_state), [`academy_is_active`](#academy_is_active), [`academy_upkeep`](#academy_upkeep), [`academy_block_reason`](#academy_block_reason), [`open_academy`](#open_academy), [`assign_graduate`](#assign_graduate), [`tick_turn`](#tick_turn), [`redeploy_cost_text`](#redeploy_cost_text), [`formation_cost`](#formation_cost), [`composition_shares`](#composition_shares), [`formation_composition`](#formation_composition), [`formation_block_reason`](#formation_block_reason), [`shares_from_instances`](#shares_from_instances)

## Call Graph

Solid arrows stay in this module, dashed arrows leave it.

```mermaid
flowchart LR
    n_game_army_military_runtime_py__formation_status(["formation_status"])
    n_game_army_military_runtime_py__formation_units(["formation_units"])
    n_game_army_military_runtime_py__formation_personnel(["formation_personnel"])
    n_game_army_military_runtime_py__formation_power(["formation_power"])
    n_game_army_military_runtime_py__formation_attack(["formation_attack"])
    n_game_army_military_runtime_py__formation_defense(["formation_defense"])
    n_game_army_military_runtime_py__formation_modifier_counts(["formation_modifier_counts"])
    n_game_army_military_runtime_py__formation_modifiers_text(["formation_modifiers_text"])
    n_game_army_military_runtime_py__readiness_counts(["readiness_counts"])
    n_game_army_military_runtime_py__readiness_for(["readiness_for"])
    n_game_army_military_runtime_py__refresh_readiness_levels(["refresh_readiness_levels"])
    n_game_army_military_runtime_py__normalize_readiness(["normalize_readiness"])
    n_game_army_military_runtime_py__finish_battle_readiness(["finish_battle_readiness"])
    n_game_army_military_runtime_py__placement_reason(["placement_reason"])
    n_game_army_military_runtime_py__unit_placement_allowed(["unit_placement_allowed"])
    n_game_army_military_runtime_py__recruit_placement_reason(["recruit_placement_reason"])
    n_game_army_military_runtime_py__add_recruited_unit(["add_recruited_unit"])
    n_game_army_military_runtime_py__remove_promoted_unit(["remove_promoted_unit"])
    n_game_army_military_runtime_py__detach_instance(["detach_instance"])
    n_game_army_military_runtime_py__academy_is_active(["academy_is_active"])
    n_game_army_military_runtime_py__academy_state(["academy_state"])
    n_game_army_military_runtime_py__academy_upkeep(["academy_upkeep"])
    n_game_army_military_runtime_py__academy_block_reason(["academy_block_reason"])
    n_game_army_military_runtime_py__open_academy(["open_academy"])
    n_game_army_military_runtime_py__assign_graduate(["assign_graduate"])
    n_game_army_military_runtime_py__formation_status --> n_game_army_military_runtime_py__formation_units
    n_game_army_military_runtime_py__formation_personnel --> n_game_army_military_runtime_py__formation_units
    n_game_army_military_runtime_py__formation_power --> n_game_army_military_runtime_py__formation_attack
    n_game_army_military_runtime_py__formation_power --> n_game_army_military_runtime_py__formation_defense
    n_game_army_military_runtime_py__formation_modifier_counts --> n_game_army_military_runtime_py__formation_units
    n_game_army_military_runtime_py__formation_modifiers_text --> n_game_army_military_runtime_py__formation_modifier_counts
    n_game_army_military_runtime_py__readiness_counts --> n_game_army_military_runtime_py__readiness_for
    n_game_army_military_runtime_py__refresh_readiness_levels --> n_game_army_military_runtime_py__readiness_counts
    n_game_army_military_runtime_py__normalize_readiness --> n_game_army_military_runtime_py__readiness_for
    n_game_army_military_runtime_py__normalize_readiness --> n_game_army_military_runtime_py__refresh_readiness_levels
    n_game_army_military_runtime_py__finish_battle_readiness --> n_game_army_military_runtime_py__readiness_for
    n_game_army_military_runtime_py__finish_battle_readiness --> n_game_army_military_runtime_py__refresh_readiness_levels
    n_game_army_military_runtime_py__placement_reason --> n_game_army_military_runtime_py__unit_placement_allowed
    n_game_army_military_runtime_py__recruit_placement_reason --> n_game_army_military_runtime_py__placement_reason
    n_game_army_military_runtime_py__add_recruited_unit --> n_game_army_military_runtime_py__refresh_readiness_levels
    n_game_army_military_runtime_py__add_recruited_unit --> n_game_army_military_runtime_py__unit_placement_allowed
    n_game_army_military_runtime_py__remove_promoted_unit --> n_game_army_military_runtime_py__detach_instance
    n_game_army_military_runtime_py__remove_promoted_unit --> n_game_army_military_runtime_py__refresh_readiness_levels
    n_game_army_military_runtime_py__academy_is_active --> n_game_army_military_runtime_py__academy_state
    n_game_army_military_runtime_py__academy_upkeep --> n_game_army_military_runtime_py__academy_is_active
    n_game_army_military_runtime_py__academy_block_reason --> n_game_army_military_runtime_py__academy_is_active
    n_game_army_military_runtime_py__open_academy --> n_game_army_military_runtime_py__academy_block_reason
    n_game_army_military_runtime_py__open_academy --> n_game_army_military_runtime_py__academy_state
    n_game_army_military_runtime_py__assign_graduate --> n_game_army_military_runtime_py__formation_units
```

## Functions

<a id="formation_units"></a>

### `formation_units`

`function` | [game/army/military/runtime.py:41](../../game/army/military/runtime.py#L41)

```python
def formation_units(state: GameState, formation: Formation) -> list[UnitInstance]
```

Все бойцы подразделения, включая вложенные дочерние формирования.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `state` | `GameState` |  |  |
| `formation` | `Formation` |  |  |

**Returns:** `list[UnitInstance]`

*Called by:* [`attack_district`](game.army.military.operations.py.md#attack_district), [`disband_formation`](game.army.military.operations.py.md#disband_formation), [`assign_graduate`](#assign_graduate), [`formation_composition`](#formation_composition), [`formation_modifier_counts`](#formation_modifier_counts), [`formation_personnel`](#formation_personnel), [`formation_status`](#formation_status)

---

<a id="formation_status"></a>

### `formation_status`

`function` | [game/army/military/runtime.py:88](../../game/army/military/runtime.py#L88)

```python
def formation_status(state: GameState, formation: Formation) -> str
```

Статус укомплектованности: insufficient / optimal / excess.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `state` | `GameState` |  |  |
| `formation` | `Formation` |  |  |

**Returns:** `str`

*Calls:* [`modifier_for`](game.army.military.catalog.py.md#modifier_for), [`formation_units`](#formation_units)

---

<a id="formation_personnel"></a>

### `formation_personnel`

`function` | [game/army/military/runtime.py:120](../../game/army/military/runtime.py#L120)

```python
def formation_personnel(state: GameState, formation: Formation) -> int
```

Численность подразделения от штатного размера отделения.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `state` | `GameState` |  |  |
| `formation` | `Formation` |  |  |

**Returns:** `int`

*Calls:* [`formation_units`](#formation_units)

---

<a id="formation_attack"></a>

### `formation_attack`

`function` | [game/army/military/runtime.py:135](../../game/army/military/runtime.py#L135)

```python
def formation_attack(state: GameState, formation: Formation) -> float
```

Базовая атакующая сила подразделения без RPS и рельефа.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `state` | `GameState` |  |  |
| `formation` | `Formation` |  |  |

**Returns:** `float`

*Called by:* [`formation_power`](#formation_power)

---

<a id="formation_defense"></a>

### `formation_defense`

`function` | [game/army/military/runtime.py:141](../../game/army/military/runtime.py#L141)

```python
def formation_defense(state: GameState, formation: Formation) -> float
```

Базовая оборонительная сила подразделения без RPS и рельефа.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `state` | `GameState` |  |  |
| `formation` | `Formation` |  |  |

**Returns:** `float`

*Called by:* [`formation_power`](#formation_power)

---

<a id="formation_power"></a>

### `formation_power`

`function` | [game/army/military/runtime.py:182](../../game/army/military/runtime.py#L182)

```python
def formation_power(state: GameState, formation: Formation) -> int
```

Отображаемая боевая сила подразделения.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `state` | `GameState` |  |  |
| `formation` | `Formation` |  |  |

**Returns:** `int`

*Calls:* [`formation_attack`](#formation_attack), [`formation_defense`](#formation_defense)

---

<a id="formation_modifier_counts"></a>

### `formation_modifier_counts`

`function` | [game/army/military/runtime.py:191](../../game/army/military/runtime.py#L191)

```python
def formation_modifier_counts(state: GameState, formation: Formation) -> dict[str, int]
```

Сколько бойцов каждого звания входит в подразделение.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `state` | `GameState` |  |  |
| `formation` | `Formation` |  |  |

**Returns:** `dict[str, int]`

*Calls:* [`modifier_for`](game.army.military.catalog.py.md#modifier_for), [`formation_units`](#formation_units)

*Called by:* [`formation_modifiers_text`](#formation_modifiers_text)

---

<a id="formation_modifiers_text"></a>

### `formation_modifiers_text`

`function` | [game/army/military/runtime.py:202](../../game/army/military/runtime.py#L202)

```python
def formation_modifiers_text(state: GameState, formation: Formation) -> str
```

Краткая строка модификаторов подразделения.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `state` | `GameState` |  |  |
| `formation` | `Formation` |  |  |

**Returns:** `str`

*Calls:* [`modifier_label`](game.army.military.catalog.py.md#modifier_label), [`formation_modifier_counts`](#formation_modifier_counts)

---

<a id="readiness_for"></a>

### `readiness_for`

`function` | [game/army/military/runtime.py:217](../../game/army/military/runtime.py#L217)

```python
def readiness_for(instance: UnitInstance) -> str
```

Категория боеготовности бойца.

Небоеспособность определяется способностями; боевое крещение переводит
рекрута/ополченца/кадровика в солдаты, а солдат после более чем
`[`warrior_battles_more_than`](game.army.military.models.py.md#readinessrules-warrior_battles_more_than)` боёв — в воины.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `instance` | `UnitInstance` |  |  |

**Returns:** `str`

*Called by:* [`assign_graduate`](#assign_graduate), [`finish_battle_readiness`](#finish_battle_readiness), [`normalize_readiness`](#normalize_readiness), [`readiness_counts`](#readiness_counts)

---

<a id="readiness_label"></a>

### `readiness_label`

`function` | [game/army/military/runtime.py:257](../../game/army/military/runtime.py#L257)

```python
def readiness_label(key: str) -> str
```

Название категории боеготовности из JSON.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `key` | `str` |  |  |

**Returns:** `str`

---

<a id="readiness_counts"></a>

### `readiness_counts`

`function` | [game/army/military/runtime.py:288](../../game/army/military/runtime.py#L288)

```python
def readiness_counts(state: GameState) -> dict[str, int]
```

Детерминированное распределение населения по 7 категориям готовности.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `state` | `GameState` |  |  |

**Returns:** `dict[str, int]`

*Calls:* [`readiness_for`](#readiness_for)

*Called by:* [`refresh_readiness_levels`](#refresh_readiness_levels)

---

<a id="refresh_readiness_levels"></a>

### `refresh_readiness_levels`

`function` | [game/army/military/runtime.py:342](../../game/army/military/runtime.py#L342)

```python
def refresh_readiness_levels(state: GameState) -> dict[str, int]
```

Пересчитывает боеготовность населения и сохраняет её в демографию.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `state` | `GameState` |  |  |

**Returns:** `dict[str, int]`

*Calls:* [`readiness_counts`](#readiness_counts)

*Called by:* [`add_recruited_unit`](#add_recruited_unit), [`assign_graduate`](#assign_graduate), [`finish_battle_readiness`](#finish_battle_readiness), [`normalize_readiness`](#normalize_readiness), [`remove_promoted_unit`](#remove_promoted_unit), [`tick_turn`](#tick_turn)

---

<a id="normalize_readiness"></a>

### `normalize_readiness`

`function` | [game/army/military/runtime.py:352](../../game/army/military/runtime.py#L352)

```python
def normalize_readiness(state: GameState) -> dict[str, int]
```

Нормализует категории боеготовности всех бойцов и распределение.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `state` | `GameState` |  |  |

**Returns:** `dict[str, int]`

*Calls:* [`readiness_for`](#readiness_for), [`refresh_readiness_levels`](#refresh_readiness_levels)

*Called by:* [`create_formation`](game.army.military.operations.py.md#create_formation), [`disband_formation`](game.army.military.operations.py.md#disband_formation), [`ensure_state`](game.army.military.operations.py.md#ensure_state)

---

<a id="finish_battle_readiness"></a>

### `finish_battle_readiness`

`function` | [game/army/military/runtime.py:360](../../game/army/military/runtime.py#L360)

```python
def finish_battle_readiness(state: GameState, participant_ids: set[int]) -> None
```

Зачисляет бой участникам и меняет их боеготовность по итогам боя.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `state` | `GameState` |  |  |
| `participant_ids` | `set[int]` |  |  |

*Calls:* [`readiness_for`](#readiness_for), [`refresh_readiness_levels`](#refresh_readiness_levels)

*Called by:* [`attack_district`](game.army.military.operations.py.md#attack_district)

---

<a id="unit_placement_allowed"></a>

### `unit_placement_allowed`

`function` | [game/army/military/runtime.py:384](../../game/army/military/runtime.py#L384)

```python
def unit_placement_allowed(state: GameState, unit_key: str, district_key: str) -> bool
```

Проверяет инвариант размещения боевой единицы в округе.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `state` | `GameState` |  |  |
| `unit_key` | `str` |  |  |
| `district_key` | `str` |  |  |

**Returns:** `bool`

*Calls:* [`GameStateBase.get_province`](game.campaign.state.base.py.md#gamestatebase-get_province)

*Called by:* [`add_recruited_unit`](#add_recruited_unit), [`placement_reason`](#placement_reason)

---

<a id="placement_reason"></a>

### `placement_reason`

`function` | [game/army/military/runtime.py:410](../../game/army/military/runtime.py#L410)

```python
def placement_reason(state: GameState, unit_key: str, district_key: str) -> str
```

Причина запрета размещения или пустая строка.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `state` | `GameState` |  |  |
| `unit_key` | `str` |  |  |
| `district_key` | `str` |  |  |

**Returns:** `str`

*Calls:* [`unit_placement_allowed`](#unit_placement_allowed), [`GameStateBase.get_province`](game.campaign.state.base.py.md#gamestatebase-get_province), [`render`](game.core.content.py.md#render)

*Called by:* [`formation_block_reason`](#formation_block_reason), [`recruit_placement_reason`](#recruit_placement_reason)

---

<a id="recruit_placement_reason"></a>

### `recruit_placement_reason`

`function` | [game/army/military/runtime.py:445](../../game/army/military/runtime.py#L445)

```python
def recruit_placement_reason(state: GameState, unit_key: str, district_key: str | None = None) -> str
```

Проверка округа для найма; пустая строка, если размещение возможно.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `state` | `GameState` |  |  |
| `unit_key` | `str` |  |  |
| `district_key` | `str \| None` | `None` |  |

**Returns:** `str`

*Calls:* [`placement_reason`](#placement_reason), [`GameStateBase.get_province`](game.campaign.state.base.py.md#gamestatebase-get_province), [`render`](game.core.content.py.md#render)

---

<a id="add_recruited_unit"></a>

### `add_recruited_unit`

`function` | [game/army/military/runtime.py:515](../../game/army/military/runtime.py#L515)

```python
def add_recruited_unit(state: GameState, unit_key: str, district_key: str | None = None) -> UnitInstance | None
```

Создаёт новый экземпляр купленной единицы в подходящем округе.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `state` | `GameState` |  |  |
| `unit_key` | `str` |  |  |
| `district_key` | `str \| None` | `None` |  |

**Returns:** `UnitInstance | None`

*Calls:* [`refresh_readiness_levels`](#refresh_readiness_levels), [`unit_placement_allowed`](#unit_placement_allowed)

---

<a id="remove_promoted_unit"></a>

### `remove_promoted_unit`

`function` | [game/army/military/runtime.py:530](../../game/army/military/runtime.py#L530)

```python
def remove_promoted_unit(state: GameState, unit_key: str) -> bool
```

Убирает один экземпляр игрока при роспуске боевой единицы.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `state` | `GameState` |  |  |
| `unit_key` | `str` |  |  |

**Returns:** `bool`

*Calls:* [`detach_instance`](#detach_instance), [`refresh_readiness_levels`](#refresh_readiness_levels)

---

<a id="detach_instance"></a>

### `detach_instance`

`function` | [game/army/military/runtime.py:549](../../game/army/military/runtime.py#L549)

```python
def detach_instance(state: GameState, instance: UnitInstance) -> None
```

Открепляет бойца от подразделения и чистит опустевшие формирования.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `state` | `GameState` |  |  |
| `instance` | `UnitInstance` |  |  |

*Called by:* [`remove_promoted_unit`](#remove_promoted_unit)

---

<a id="academy_state"></a>

### `academy_state`

`function` | [game/army/military/runtime.py:592](../../game/army/military/runtime.py#L592)

```python
def academy_state(state: GameState, key: str) -> dict[str, Any]
```

Приводит запись академии к безопасному виду и возвращает её.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `state` | `GameState` |  |  |
| `key` | `str` |  |  |

**Returns:** `dict[str, Any]`

*Called by:* [`state_to_dict`](game.army.military.operations.py.md#state_to_dict), [`academy_is_active`](#academy_is_active), [`open_academy`](#open_academy), [`tick_turn`](#tick_turn)

---

<a id="academy_is_active"></a>

### `academy_is_active`

`function` | [game/army/military/runtime.py:604](../../game/army/military/runtime.py#L604)

```python
def academy_is_active(state: GameState, key: str) -> bool
```

Действует ли академия в данный момент.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `state` | `GameState` |  |  |
| `key` | `str` |  |  |

**Returns:** `bool`

*Calls:* [`academy_state`](#academy_state)

*Called by:* [`academy_block_reason`](#academy_block_reason), [`academy_upkeep`](#academy_upkeep)

---

<a id="academy_upkeep"></a>

### `academy_upkeep`

`function` | [game/army/military/runtime.py:610](../../game/army/military/runtime.py#L610)

```python
def academy_upkeep(state: GameState) -> int
```

Суммарное содержание действующих академий за ход.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `state` | `GameState` |  |  |

**Returns:** `int`

*Calls:* [`academy_is_active`](#academy_is_active)

---

<a id="academy_block_reason"></a>

### `academy_block_reason`

`function` | [game/army/military/runtime.py:621](../../game/army/military/runtime.py#L621)

```python
def academy_block_reason(state: GameState, key: str) -> str
```

Причина, по которой академию нельзя открыть, или пустая строка.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `state` | `GameState` |  |  |
| `key` | `str` |  |  |

**Returns:** `str`

*Calls:* [`academy_is_active`](#academy_is_active), [`GameStateBase.get_province`](game.campaign.state.base.py.md#gamestatebase-get_province), [`GameStateBase.inflated_money`](game.campaign.state.base.py.md#gamestatebase-inflated_money), [`render`](game.core.content.py.md#render)

*Called by:* [`open_academy`](#open_academy)

---

<a id="open_academy"></a>

### `open_academy`

`function` | [game/army/military/runtime.py:644](../../game/army/military/runtime.py#L644)

```python
def open_academy(state: GameState, key: str) -> tuple[bool, str]
```

Открывает платную академию и запускает учебный цикл.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `state` | `GameState` |  |  |
| `key` | `str` |  |  |

**Returns:** `tuple[bool, str]`

*Calls:* [`academy_block_reason`](#academy_block_reason), [`academy_state`](#academy_state), [`GameStateBase.get_province`](game.campaign.state.base.py.md#gamestatebase-get_province), [`GameStateBase.inflated_money`](game.campaign.state.base.py.md#gamestatebase-inflated_money), [`render`](game.core.content.py.md#render)

---

<a id="assign_graduate"></a>

### `assign_graduate`

`function` | [game/army/military/runtime.py:669](../../game/army/military/runtime.py#L669)

```python
def assign_graduate(state: GameState, formation_id: str, rank: str) -> tuple[bool, str]
```

Назначает выпускника академии в подразделение, повышая бойца.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `state` | `GameState` |  |  |
| `formation_id` | `str` |  |  |
| `rank` | `str` |  |  |

**Returns:** `tuple[bool, str]`

*Calls:* [`modifier_for`](game.army.military.catalog.py.md#modifier_for), [`formation_units`](#formation_units), [`readiness_for`](#readiness_for), [`refresh_readiness_levels`](#refresh_readiness_levels), [`render`](game.core.content.py.md#render)

---

<a id="tick_turn"></a>

### `tick_turn`

`function` | [game/army/military/runtime.py:719](../../game/army/military/runtime.py#L719)

```python
def tick_turn(state: GameState) -> list[str]
```

Старение бойцов и выпуск академий в конце хода.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `state` | `GameState` |  |  |

**Returns:** `list[str]`

*Calls:* [`academy_state`](#academy_state), [`refresh_readiness_levels`](#refresh_readiness_levels), [`render`](game.core.content.py.md#render)

---

<a id="redeploy_cost_text"></a>

### `redeploy_cost_text`

`function` | [game/army/military/runtime.py:759](../../game/army/military/runtime.py#L759)

```python
def redeploy_cost_text() -> str
```

Цена перевода подразделения между своими округами.

**Returns:** `str`

*Calls:* [`price_text`](game.politics.projects.operations.py.md#price_text)

---

<a id="formation_cost"></a>

### `formation_cost`

`function` | [game/army/military/runtime.py:770](../../game/army/military/runtime.py#L770)

```python
def formation_cost(definition: FormationType, state: GameState | None = None) -> str
```

Цена формирования в едином формате, с инфляцией при наличии состояния.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `definition` | `FormationType` |  |  |
| `state` | `GameState \| None` | `None` |  |

**Returns:** `str`

*Calls:* [`GameStateBase.inflated_money`](game.campaign.state.base.py.md#gamestatebase-inflated_money), [`price_text`](game.politics.projects.operations.py.md#price_text)

---

<a id="composition_shares"></a>

### `composition_shares`

`function` | [game/army/military/runtime.py:797](../../game/army/military/runtime.py#L797)

```python
def composition_shares(sex_shares: Mapping[str, Any] | None = None, age_shares: Mapping[str, Any] | None = None) -> tuple[dict[str, int], dict[str, int]]
```

Нормализует пропорции пола и возраста подразделения.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `sex_shares` | `Mapping[str, Any] \| None` | `None` |  |
| `age_shares` | `Mapping[str, Any] \| None` | `None` |  |

**Returns:** `tuple[dict[str, int], dict[str, int]]`

*Called by:* [`create_formation`](game.army.military.operations.py.md#create_formation), [`formation_block_reason`](#formation_block_reason)

---

<a id="formation_composition"></a>

### `formation_composition`

`function` | [game/army/military/runtime.py:809](../../game/army/military/runtime.py#L809)

```python
def formation_composition(state: GameState, formation: Formation) -> dict[str, object]
```

Фактический половозрастной состав и целевые пропорции формирования.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `state` | `GameState` |  |  |
| `formation` | `Formation` |  |  |

**Returns:** `dict[str, object]`

*Calls:* [`formation_units`](#formation_units)

---

<a id="formation_block_reason"></a>

### `formation_block_reason`

`function` | [game/army/military/runtime.py:859](../../game/army/military/runtime.py#L859)

```python
def formation_block_reason(state: GameState, formation_key: str, district_key: str, unit_ids: Iterable[int] | None = None, child_ids: Iterable[str] | None = None, *, sex_shares: Mapping[str, Any] | None = None, age_shares: Mapping[str, Any] | None = None) -> str
```

Строгая проверка возможности сформировать подразделение.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `state` | `GameState` |  |  |
| `formation_key` | `str` |  |  |
| `district_key` | `str` |  |  |
| `unit_ids` | `Iterable[int] \| None` | `None` |  |
| `child_ids` | `Iterable[str] \| None` | `None` |  |
| `sex_shares` | `Mapping[str, Any] \| None` | `None` |  |
| `age_shares` | `Mapping[str, Any] \| None` | `None` |  |

**Returns:** `str`

*Calls:* [`composition_shares`](#composition_shares), [`placement_reason`](#placement_reason), [`GameStateBase.get_province`](game.campaign.state.base.py.md#gamestatebase-get_province), [`GameStateBase.inflated_money`](game.campaign.state.base.py.md#gamestatebase-inflated_money), [`render`](game.core.content.py.md#render)

*Called by:* [`create_formation`](game.army.military.operations.py.md#create_formation)

---

<a id="shares_from_instances"></a>

### `shares_from_instances`

`function` | [game/army/military/runtime.py:958](../../game/army/military/runtime.py#L958)

```python
def shares_from_instances(instances: Iterable[UnitInstance], kind: str) -> dict[str, int]
```

Доли пола или возраста, соответствующие фактическому составу.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `instances` | `Iterable[UnitInstance]` |  |  |
| `kind` | `str` |  |  |

**Returns:** `dict[str, int]`

---
