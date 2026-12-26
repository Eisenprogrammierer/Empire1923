# `game.army.military.operations`

> Source: [game/army/military/operations.py:1](../../game/army/military/operations.py#L1) | language `py` | coverage 100.0% | [API index](../index.md)

Конструктор подразделений, переводы, бои и сохранение военной системы.

Выделено из `[`game.army.military`](game.army.military.__init__.py.md)`: создание/роспуск формирований, переводы
между округами, RPS-бой, нормализация сейва и контекст экрана.

## Contents

- **Functions:** [`create_formation`](#create_formation), [`disband_formation`](#disband_formation), [`adjacent_player_districts`](#adjacent_player_districts), [`move_formation`](#move_formation), [`next_redeploy_target`](#next_redeploy_target), [`rps_multiplier`](#rps_multiplier), [`attack_targets`](#attack_targets), [`attack_district`](#attack_district), [`validate_state_data`](#validate_state_data), [`state_to_dict`](#state_to_dict), [`ensure_state`](#ensure_state), [`build_context`](#build_context)

## Call Graph

Solid arrows stay in this module, dashed arrows leave it.

```mermaid
flowchart LR
    n_game_army_military_operations_py__adjacent_player_districts(["adjacent_player_districts"])
    n_game_army_military_operations_py__attack_targets(["attack_targets"])
    n_game_army_military_operations_py__move_formation(["move_formation"])
    n_game_army_military_operations_py__next_redeploy_target(["next_redeploy_target"])
    n_game_army_military_operations_py__create_formation(["create_formation"])
    n_game_army_military_catalog_py__district_name["catalog.district_name"]
    n_game_army_military_models_py__Formation["models.Formation"]
    n_game_army_military_runtime_py__composition_shares["runtime.composition_shares"]
    n_game_army_military_runtime_py__formation_block_reason["runtime.formation_block_reason"]
    n_game_army_military_runtime_py__normalize_readiness["runtime.normalize_readiness"]
    n_game_campaign_state_base_py__GameStateBase_inflated_money["base.GameStateBase.inflated_money"]
    n_game_core_content_py__render["content.render"]
    n_game_army_military_operations_py__disband_formation(["disband_formation"])
    n_game_army_military_runtime_py__formation_units["runtime.formation_units"]
    n_game_campaign_state_base_py__GameStateBase_get_province["base.GameStateBase.get_province"]
    n_game_army_military_operations_py__attack_district(["attack_district"])
    n_game_army_military_runtime_py__finish_battle_readiness["runtime.finish_battle_readiness"]
    n_game_army_military_operations_py__validate_state_data(["validate_state_data"])
    n_game_army_military_models_py__Formation_from_dict["models.Formation.from_dict"]
    n_game_army_military_models_py__UnitInstance_from_dict["models.UnitInstance.from_dict"]
    n_game_army_military_operations_py__adjacent_player_districts --> n_game_army_military_operations_py__attack_targets
    n_game_army_military_operations_py__move_formation --> n_game_army_military_operations_py__adjacent_player_districts
    n_game_army_military_operations_py__next_redeploy_target --> n_game_army_military_operations_py__adjacent_player_districts
    n_game_army_military_operations_py__create_formation -.-> n_game_army_military_catalog_py__district_name
    n_game_army_military_operations_py__create_formation -.-> n_game_army_military_models_py__Formation
    n_game_army_military_operations_py__create_formation -.-> n_game_army_military_runtime_py__composition_shares
    n_game_army_military_operations_py__create_formation -.-> n_game_army_military_runtime_py__formation_block_reason
    n_game_army_military_operations_py__create_formation -.-> n_game_army_military_runtime_py__normalize_readiness
    n_game_army_military_operations_py__create_formation -.-> n_game_campaign_state_base_py__GameStateBase_inflated_money
    n_game_army_military_operations_py__create_formation -.-> n_game_core_content_py__render
    n_game_army_military_operations_py__disband_formation -.-> n_game_army_military_runtime_py__formation_units
    n_game_army_military_operations_py__disband_formation -.-> n_game_army_military_runtime_py__normalize_readiness
    n_game_army_military_operations_py__disband_formation -.-> n_game_core_content_py__render
    n_game_army_military_operations_py__adjacent_player_districts -.-> n_game_campaign_state_base_py__GameStateBase_get_province
    n_game_army_military_operations_py__move_formation -.-> n_game_army_military_catalog_py__district_name
    n_game_army_military_operations_py__move_formation -.-> n_game_campaign_state_base_py__GameStateBase_get_province
    n_game_army_military_operations_py__move_formation -.-> n_game_core_content_py__render
    n_game_army_military_operations_py__attack_targets -.-> n_game_campaign_state_base_py__GameStateBase_get_province
    n_game_army_military_operations_py__attack_district -.-> n_game_army_military_runtime_py__finish_battle_readiness
    n_game_army_military_operations_py__attack_district -.-> n_game_army_military_runtime_py__formation_units
    n_game_army_military_operations_py__attack_district -.-> n_game_campaign_state_base_py__GameStateBase_get_province
    n_game_army_military_operations_py__attack_district -.-> n_game_core_content_py__render
    n_game_army_military_operations_py__validate_state_data -.-> n_game_army_military_models_py__Formation_from_dict
    n_game_army_military_operations_py__validate_state_data -.-> n_game_army_military_models_py__UnitInstance_from_dict
```

## Functions

<a id="create_formation"></a>

### `create_formation`

`function` | [game/army/military/operations.py:67](../../game/army/military/operations.py#L67)

```python
def create_formation(state: GameState, formation_key: str, district_key: str, *, unit_ids: Iterable[int] | None = None, child_ids: Iterable[str] | None = None, name: str = '', sex_shares: Mapping[str, Any] | None = None, age_shares: Mapping[str, Any] | None = None) -> tuple[bool, str]
```

Создаёт платное подразделение в выбранном округе.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `state` | `GameState` |  |  |
| `formation_key` | `str` |  |  |
| `district_key` | `str` |  |  |
| `unit_ids` | `Iterable[int] \| None` | `None` |  |
| `child_ids` | `Iterable[str] \| None` | `None` |  |
| `name` | `str` | `''` |  |
| `sex_shares` | `Mapping[str, Any] \| None` | `None` |  |
| `age_shares` | `Mapping[str, Any] \| None` | `None` |  |

**Returns:** `tuple[bool, str]`

*Calls:* [`district_name`](game.army.military.catalog.py.md#district_name), [`Formation`](game.army.military.models.py.md#formation), [`composition_shares`](game.army.military.runtime.py.md#composition_shares), [`formation_block_reason`](game.army.military.runtime.py.md#formation_block_reason), [`normalize_readiness`](game.army.military.runtime.py.md#normalize_readiness), [`GameStateBase.inflated_money`](game.campaign.state.base.py.md#gamestatebase-inflated_money), [`render`](game.core.content.py.md#render)

---

<a id="disband_formation"></a>

### `disband_formation`

`function` | [game/army/military/operations.py:181](../../game/army/military/operations.py#L181)

```python
def disband_formation(state: GameState, formation_id: str) -> tuple[bool, str]
```

Расформировывает подразделение игрока, возвращая бойцов в округ.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `state` | `GameState` |  |  |
| `formation_id` | `str` |  |  |

**Returns:** `tuple[bool, str]`

*Calls:* [`formation_units`](game.army.military.runtime.py.md#formation_units), [`normalize_readiness`](game.army.military.runtime.py.md#normalize_readiness), [`render`](game.core.content.py.md#render)

---

<a id="adjacent_player_districts"></a>

### `adjacent_player_districts`

`function` | [game/army/military/operations.py:209](../../game/army/military/operations.py#L209)

```python
def adjacent_player_districts(state: GameState, from_district: str) -> list[Province]
```

Свои военные округа, граничащие с указанным округом.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `state` | `GameState` |  |  |
| `from_district` | `str` |  |  |

**Returns:** `list[Province]`

*Calls:* [`attack_targets`](#attack_targets), [`GameStateBase.get_province`](game.campaign.state.base.py.md#gamestatebase-get_province)

*Called by:* [`move_formation`](#move_formation), [`next_redeploy_target`](#next_redeploy_target)

---

<a id="move_formation"></a>

### `move_formation`

`function` | [game/army/military/operations.py:235](../../game/army/military/operations.py#L235)

```python
def move_formation(state: GameState, formation_id: str, to_district: str) -> tuple[bool, str]
```

Платно переводит корневое подразделение в соседний свой округ.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `state` | `GameState` |  |  |
| `formation_id` | `str` |  |  |
| `to_district` | `str` |  |  |

**Returns:** `tuple[bool, str]`

*Calls:* [`district_name`](game.army.military.catalog.py.md#district_name), [`adjacent_player_districts`](#adjacent_player_districts), [`GameStateBase.get_province`](game.campaign.state.base.py.md#gamestatebase-get_province), [`render`](game.core.content.py.md#render)

---

<a id="next_redeploy_target"></a>

### `next_redeploy_target`

`function` | [game/army/military/operations.py:277](../../game/army/military/operations.py#L277)

```python
def next_redeploy_target(state: GameState, formation: Formation) -> Province | None
```

Следующий подходящий соседний свой округ для перевода.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `state` | `GameState` |  |  |
| `formation` | `Formation` |  |  |

**Returns:** `Province | None`

*Calls:* [`adjacent_player_districts`](#adjacent_player_districts)

---

<a id="rps_multiplier"></a>

### `rps_multiplier`

`function` | [game/army/military/operations.py:287](../../game/army/military/operations.py#L287)

```python
def rps_multiplier(attacker: UnitType, defender: UnitType) -> float
```

Множитель «камень-ножницы-бумага» для пары боевых единиц.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `attacker` | `UnitType` |  |  |
| `defender` | `UnitType` |  |  |

**Returns:** `float`

---

<a id="attack_targets"></a>

### `attack_targets`

`function` | [game/army/military/operations.py:411](../../game/army/military/operations.py#L411)

```python
def attack_targets(state: GameState, from_district: str) -> list[Province]
```

Соседние вражеские округа, доступные для наступления.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `state` | `GameState` |  |  |
| `from_district` | `str` |  |  |

**Returns:** `list[Province]`

*Calls:* [`GameStateBase.get_province`](game.campaign.state.base.py.md#gamestatebase-get_province)

*Called by:* [`adjacent_player_districts`](#adjacent_player_districts)

---

<a id="attack_district"></a>

### `attack_district`

`function` | [game/army/military/operations.py:426](../../game/army/military/operations.py#L426)

```python
def attack_district(state: GameState, from_district: str, to_district: str, attacker_formation_ids: Iterable[str] | None = None) -> tuple[bool, str]
```

Строгая проверка и немедленное разрешение боя за округ.

Инварианты: атакует только игрок из своего округа, цель — соседний
вражеский округ, атакующие формирования находятся в исходном округе,
обороняющиеся — в целевом; обороняющийся не может наступать.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `state` | `GameState` |  |  |
| `from_district` | `str` |  |  |
| `to_district` | `str` |  |  |
| `attacker_formation_ids` | `Iterable[str] \| None` | `None` |  |

**Returns:** `tuple[bool, str]`

*Calls:* [`finish_battle_readiness`](game.army.military.runtime.py.md#finish_battle_readiness), [`formation_units`](game.army.military.runtime.py.md#formation_units), [`GameStateBase.get_province`](game.campaign.state.base.py.md#gamestatebase-get_province), [`render`](game.core.content.py.md#render)

---

<a id="validate_state_data"></a>

### `validate_state_data`

`function` | [game/army/military/operations.py:830](../../game/army/military/operations.py#L830)

```python
def validate_state_data(raw: Any, province_keys: set[str]) -> dict[str, Any]
```

Строго разбирает военный раздел сохранения.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `raw` | `Any` |  |  |
| `province_keys` | `set[str]` |  |  |

**Returns:** `dict[str, Any]`

**Raises**

- `ValueError`: (raised in the body, not documented)

*Calls:* [`Formation.from_dict`](game.army.military.models.py.md#formation-from_dict), [`UnitInstance.from_dict`](game.army.military.models.py.md#unitinstance-from_dict), [`boolean`](game.core.validation.py.md#boolean), [`integer`](game.core.validation.py.md#integer), [`mapping`](game.core.validation.py.md#mapping), [`require_keys`](game.core.validation.py.md#require_keys), [`sequence`](game.core.validation.py.md#sequence)

---

<a id="state_to_dict"></a>

### `state_to_dict`

`function` | [game/army/military/operations.py:903](../../game/army/military/operations.py#L903)

```python
def state_to_dict(state: GameState) -> dict[str, Any]
```

Военный раздел состояния для JSON-сохранения.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `state` | `GameState` |  |  |

**Returns:** `dict[str, Any]`

*Calls:* [`academy_state`](game.army.military.runtime.py.md#academy_state)

---

<a id="ensure_state"></a>

### `ensure_state`

`function` | [game/army/military/operations.py:929](../../game/army/military/operations.py#L929)

```python
def ensure_state(state: GameState) -> None
```

Приводит военную систему состояния к конфигу.

Новые партии и старые сохранения без военного раздела получают стартовые
формирования и гарнизоны; уже загруженные данные мягко нормализуются.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `state` | `GameState` |  |  |

*Calls:* [`normalize_readiness`](game.army.military.runtime.py.md#normalize_readiness)

---

<a id="build_context"></a>

### `build_context`

`function` | [game/army/military/operations.py:973](../../game/army/military/operations.py#L973)

```python
def build_context(state: GameState) -> dict[str, str]
```

Показатели партии и счётчики военной системы для шаблонов.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `state` | `GameState` |  |  |

**Returns:** `dict[str, str]`

*Calls:* [`modifier_for`](game.army.military.catalog.py.md#modifier_for)

---
