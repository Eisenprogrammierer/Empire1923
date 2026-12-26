# `game.army.military.models`

> Source: [game/army/military/models.py:1](../../game/army/military/models.py#L1) | language `py` | coverage 100.0% | [API index](../index.md)

Модели военной системы: правила, каталог, экземпляры и формирования.

Выделено из `[`game.army.military`](game.army.military.__init__.py.md)`: датаклассы конфига и сохраняемые
сущности `[`UnitInstance`](#unitinstance)` / `[`Formation`](#formation)` без загрузки JSON.

## Contents

- **Classes:** [`MilitaryRules`](#militaryrules), [`ModifierRules`](#modifierrules), [`ReadinessRules`](#readinessrules), [`StatusDef`](#statusdef), [`DistrictDef`](#districtdef), [`FormationType`](#formationtype), [`AcademyDef`](#academydef), [`BattleRules`](#battlerules), [`MilitaryTab`](#militarytab), [`MilitaryCatalog`](#militarycatalog), [`UnitInstance`](#unitinstance), [`Formation`](#formation)

## Type Diagram

```mermaid
classDiagram
    direction LR
    class MilitaryRules
    MilitaryRules : int squad_staff_size
    MilitaryRules : int starting_age
    MilitaryRules : int starting_battles
    MilitaryRules : str default_district
    MilitaryRules : str unknown_district_name
    MilitaryRules : str unknown_district_description
    MilitaryRules : int max_name_number
    MilitaryRules : str formation_name_format
    MilitaryRules : int redeploy_money_cost
    MilitaryRules : int redeploy_mana_cost
    class ModifierRules
    ModifierRules : tuple[str, ] order
    ModifierRules : int recruit_max_age
    ModifierRules : int nco_min_age
    ModifierRules : int officer_battles_more_than
    ModifierRules : int general_battles_more_than
    ModifierRules : dict[str, str] labels
    ModifierRules : dict[str, str] descriptions
    ModifierRules : dict[str, float] multipliers
    class ReadinessRules
    ReadinessRules : tuple[str, ] order
    ReadinessRules : dict[str, str] labels
    ReadinessRules : dict[str, str] descriptions
    ReadinessRules : dict[str, float] weights
    ReadinessRules : float army_weight
    ReadinessRules : float graduate_weight
    ReadinessRules : float battle_weight
    ReadinessRules : int warrior_battles_more_than
    class StatusDef
    StatusDef : str label
    StatusDef : str description
    StatusDef : float multiplier
    class DistrictDef
    DistrictDef : str province
    DistrictDef : str name
    DistrictDef : str description
    class FormationType
    FormationType : str key
    FormationType : str name
    FormationType : str description
    FormationType : str icon
    FormationType : str domain
    FormationType : bool base
    FormationType : str child_type
    FormationType : int optimal_min
    FormationType : int optimal_max
    FormationType : int max_soldiers_per_nco
    FormationType : int money_cost
    FormationType : int mana_cost
    class AcademyDef
    AcademyDef : str key
    AcademyDef : str name
    AcademyDef : str description
    AcademyDef : str icon
    AcademyDef : str province
    AcademyDef : str domain
    AcademyDef : int money_cost
    AcademyDef : int mana_cost
    AcademyDef : int upkeep
    AcademyDef : int cycle_turns
    AcademyDef : int officers_per_cycle
    AcademyDef : int generals_per_cycle
    class BattleRules
    BattleRules : float attack_weight
    BattleRules : float defense_weight
    BattleRules : dict[str, float] terrain_defense
    BattleRules : float winner_loss_ratio
    BattleRules : float loser_loss_ratio
    BattleRules : dict[str, str] messages
    BattleRules : dict[str, str] reasons
    BattleRules : dict[str, str] placement_reasons
    BattleRules : str battle_rule_note
    class MilitaryTab
    MilitaryTab : str key
    MilitaryTab : str title
    MilitaryTab : str icon
    class MilitaryCatalog
    MilitaryCatalog : dict[str, str] screen
    MilitaryCatalog : tuple[MilitaryTab, ] tabs
    MilitaryCatalog : str initial_tab
    MilitaryCatalog : MilitaryRules rules
    MilitaryCatalog : ModifierRules modifiers
    MilitaryCatalog : ReadinessRules readiness
    MilitaryCatalog : dict[str, StatusDef] statuses
    MilitaryCatalog : dict[str, str] rps_classes
    MilitaryCatalog : float advantage_multiplier
    MilitaryCatalog : float weakness_multiplier
    MilitaryCatalog : float neutral_multiplier
    MilitaryCatalog : dict[str, list[str]] placement
    MilitaryCatalog : dict[str, DistrictDef] districts
    MilitaryCatalog : tuple[str, ] formations_order
    MilitaryCatalog : dict[str, FormationType] formations
    MilitaryCatalog : tuple[str, ] academies_order
    MilitaryCatalog : dict[str, AcademyDef] academies
    MilitaryCatalog : tuple[dict[str, Any], ] starting_formations
    MilitaryCatalog : tuple[dict[str, Any], ] garrisons
    MilitaryCatalog : dict[str, tuple[str, ]] adjacency
    MilitaryCatalog : BattleRules battle
    MilitaryCatalog : dict[str, str] messages
    MilitaryCatalog : tab_keys()
    MilitaryCatalog : tab()
    class UnitInstance
    UnitInstance : int id
    UnitInstance : str unit_key
    UnitInstance : str owner
    UnitInstance : str district
    UnitInstance : int age
    UnitInstance : int battles
    UnitInstance : int academy
    UnitInstance : str formation_id
    UnitInstance : str sex
    UnitInstance : str age_group
    UnitInstance : str intelligence
    UnitInstance : str strength
    UnitInstance : str readiness
    UnitInstance : to_dict()
    UnitInstance : from_dict()
    class Formation
    Formation : str id
    Formation : str type
    Formation : str name
    Formation : str owner
    Formation : str district
    Formation : list[int] unit_ids
    Formation : list[str] child_ids
    Formation : str parent_id
    Formation : dict[str, int] sex_shares
    Formation : dict[str, int] age_shares
    Formation : to_dict()
    Formation : from_dict()
```

## Call Graph

Solid arrows stay in this module, dashed arrows leave it.

```mermaid
flowchart LR
    n_game_army_military_models_py__UnitInstance_from_dict(["UnitInstance.from_dict"])
    n_game_core_validation_py__integer["validation.integer"]
    n_game_core_validation_py__require_keys["validation.require_keys"]
    n_game_core_validation_py__text["validation.text"]
    n_game_army_military_models_py__Formation_from_dict(["Formation.from_dict"])
    n_game_core_validation_py__sequence["validation.sequence"]
    n_game_army_military_models_py__UnitInstance_from_dict -.-> n_game_core_validation_py__integer
    n_game_army_military_models_py__UnitInstance_from_dict -.-> n_game_core_validation_py__require_keys
    n_game_army_military_models_py__UnitInstance_from_dict -.-> n_game_core_validation_py__text
    n_game_army_military_models_py__Formation_from_dict -.-> n_game_core_validation_py__integer
    n_game_army_military_models_py__Formation_from_dict -.-> n_game_core_validation_py__require_keys
    n_game_army_military_models_py__Formation_from_dict -.-> n_game_core_validation_py__sequence
    n_game_army_military_models_py__Formation_from_dict -.-> n_game_core_validation_py__text
```

## Classes

<a id="militaryrules"></a>

### `MilitaryRules`

`class` `dataclass` | [game/army/military/models.py:24](../../game/army/military/models.py#L24)

Decorators: `@dataclass(frozen=True)`

```python
class MilitaryRules
```

Базовые численные правила военной системы из JSON.

**Attributes**

| Name | Type | Default | Description |
|---|---|---|---|
| [`squad_staff_size`](#militaryrules-squad_staff_size) | `int` |  |  |
| [`starting_age`](#militaryrules-starting_age) | `int` |  |  |
| [`starting_battles`](#militaryrules-starting_battles) | `int` |  |  |
| [`default_district`](#militaryrules-default_district) | `str` |  |  |
| [`unknown_district_name`](#militaryrules-unknown_district_name) | `str` |  |  |
| [`unknown_district_description`](#militaryrules-unknown_district_description) | `str` |  |  |
| [`max_name_number`](#militaryrules-max_name_number) | `int` |  |  |
| [`formation_name_format`](#militaryrules-formation_name_format) | `str` |  |  |
| [`redeploy_money_cost`](#militaryrules-redeploy_money_cost) | `int` |  |  |
| [`redeploy_mana_cost`](#militaryrules-redeploy_mana_cost) | `int` |  |  |

---

<a id="modifierrules"></a>

### `ModifierRules`

`class` `dataclass` | [game/army/military/models.py:40](../../game/army/military/models.py#L40)

Decorators: `@dataclass(frozen=True)`

```python
class ModifierRules
```

Правила званий и множители боевой силы юнитов.

**Attributes**

| Name | Type | Default | Description |
|---|---|---|---|
| [`order`](#modifierrules-order) | `tuple[str, ...]` |  |  |
| [`recruit_max_age`](#modifierrules-recruit_max_age) | `int` |  |  |
| [`nco_min_age`](#modifierrules-nco_min_age) | `int` |  |  |
| [`officer_battles_more_than`](#modifierrules-officer_battles_more_than) | `int` |  |  |
| [`general_battles_more_than`](#modifierrules-general_battles_more_than) | `int` |  |  |
| [`labels`](#modifierrules-labels) | `dict[str, str]` |  |  |
| [`descriptions`](#modifierrules-descriptions) | `dict[str, str]` |  |  |
| [`multipliers`](#modifierrules-multipliers) | `dict[str, float]` |  |  |

---

<a id="readinessrules"></a>

### `ReadinessRules`

`class` `dataclass` | [game/army/military/models.py:54](../../game/army/military/models.py#L54)

Decorators: `@dataclass(frozen=True)`

```python
class ReadinessRules
```

Семь категорий боеготовности и их детерминированные веса.

**Attributes**

| Name | Type | Default | Description |
|---|---|---|---|
| [`order`](#readinessrules-order) | `tuple[str, ...]` |  |  |
| [`labels`](#readinessrules-labels) | `dict[str, str]` |  |  |
| [`descriptions`](#readinessrules-descriptions) | `dict[str, str]` |  |  |
| [`weights`](#readinessrules-weights) | `dict[str, float]` |  |  |
| [`army_weight`](#readinessrules-army_weight) | `float` |  |  |
| [`graduate_weight`](#readinessrules-graduate_weight) | `float` |  |  |
| [`battle_weight`](#readinessrules-battle_weight) | `float` |  |  |
| [`warrior_battles_more_than`](#readinessrules-warrior_battles_more_than) | `int` |  |  |

---

<a id="statusdef"></a>

### `StatusDef`

`class` `dataclass` | [game/army/military/models.py:68](../../game/army/military/models.py#L68)

Decorators: `@dataclass(frozen=True)`

```python
class StatusDef
```

Статус укомплектованности подразделения.

**Attributes**

| Name | Type | Default | Description |
|---|---|---|---|
| [`label`](#statusdef-label) | `str` |  |  |
| [`description`](#statusdef-description) | `str` |  |  |
| [`multiplier`](#statusdef-multiplier) | `float` |  |  |

---

<a id="districtdef"></a>

### `DistrictDef`

`class` `dataclass` | [game/army/military/models.py:77](../../game/army/military/models.py#L77)

Decorators: `@dataclass(frozen=True)`

```python
class DistrictDef
```

Военный округ: одна провинция — один округ.

**Attributes**

| Name | Type | Default | Description |
|---|---|---|---|
| [`province`](#districtdef-province) | `str` |  |  |
| [`name`](#districtdef-name) | `str` |  |  |
| [`description`](#districtdef-description) | `str` |  |  |

---

<a id="formationtype"></a>

### `FormationType`

`class` `dataclass` | [game/army/military/models.py:86](../../game/army/military/models.py#L86)

Decorators: `@dataclass(frozen=True)`

```python
class FormationType
```

Тип подразделения из конструктора (13 типов в базовом конфиге).

**Attributes**

| Name | Type | Default | Description |
|---|---|---|---|
| [`key`](#formationtype-key) | `str` |  |  |
| [`name`](#formationtype-name) | `str` |  |  |
| [`description`](#formationtype-description) | `str` |  |  |
| [`icon`](#formationtype-icon) | `str` |  |  |
| [`domain`](#formationtype-domain) | `str` |  |  |
| [`base`](#formationtype-base) | `bool` |  |  |
| [`child_type`](#formationtype-child_type) | `str` |  |  |
| [`optimal_min`](#formationtype-optimal_min) | `int` |  |  |
| [`optimal_max`](#formationtype-optimal_max) | `int` |  |  |
| [`max_soldiers_per_nco`](#formationtype-max_soldiers_per_nco) | `int` |  |  |
| [`money_cost`](#formationtype-money_cost) | `int` |  |  |
| [`mana_cost`](#formationtype-mana_cost) | `int` |  |  |

---

<a id="academydef"></a>

### `AcademyDef`

`class` `dataclass` | [game/army/military/models.py:104](../../game/army/military/models.py#L104)

Decorators: `@dataclass(frozen=True)`

```python
class AcademyDef
```

Офицерская академия: открытие, содержание и выпуск за цикл.

**Attributes**

| Name | Type | Default | Description |
|---|---|---|---|
| [`key`](#academydef-key) | `str` |  |  |
| [`name`](#academydef-name) | `str` |  |  |
| [`description`](#academydef-description) | `str` |  |  |
| [`icon`](#academydef-icon) | `str` |  |  |
| [`province`](#academydef-province) | `str` |  |  |
| [`domain`](#academydef-domain) | `str` |  |  |
| [`money_cost`](#academydef-money_cost) | `int` |  |  |
| [`mana_cost`](#academydef-mana_cost) | `int` |  |  |
| [`upkeep`](#academydef-upkeep) | `int` |  |  |
| [`cycle_turns`](#academydef-cycle_turns) | `int` |  |  |
| [`officers_per_cycle`](#academydef-officers_per_cycle) | `int` |  |  |
| [`generals_per_cycle`](#academydef-generals_per_cycle) | `int` |  |  |

---

<a id="battlerules"></a>

### `BattleRules`

`class` `dataclass` | [game/army/military/models.py:122](../../game/army/military/models.py#L122)

Decorators: `@dataclass(frozen=True)`

```python
class BattleRules
```

Правила боёв: веса, рельеф, потери, сообщения и причины отказа.

**Attributes**

| Name | Type | Default | Description |
|---|---|---|---|
| [`attack_weight`](#battlerules-attack_weight) | `float` |  |  |
| [`defense_weight`](#battlerules-defense_weight) | `float` |  |  |
| [`terrain_defense`](#battlerules-terrain_defense) | `dict[str, float]` |  |  |
| [`winner_loss_ratio`](#battlerules-winner_loss_ratio) | `float` |  |  |
| [`loser_loss_ratio`](#battlerules-loser_loss_ratio) | `float` |  |  |
| [`messages`](#battlerules-messages) | `dict[str, str]` |  |  |
| [`reasons`](#battlerules-reasons) | `dict[str, str]` |  |  |
| [`placement_reasons`](#battlerules-placement_reasons) | `dict[str, str]` |  |  |
| [`battle_rule_note`](#battlerules-battle_rule_note) | `str` |  |  |

---

<a id="militarytab"></a>

### `MilitaryTab`

`class` `dataclass` | [game/army/military/models.py:137](../../game/army/military/models.py#L137)

Decorators: `@dataclass(frozen=True)`

```python
class MilitaryTab
```

Вкладка экрана военного министерства.

**Attributes**

| Name | Type | Default | Description |
|---|---|---|---|
| [`key`](#militarytab-key) | `str` |  |  |
| [`title`](#militarytab-title) | `str` |  |  |
| [`icon`](#militarytab-icon) | `str` |  |  |

---

<a id="militarycatalog"></a>

### `MilitaryCatalog`

`class` `dataclass` | [game/army/military/models.py:146](../../game/army/military/models.py#L146)

Decorators: `@dataclass(frozen=True)`

```python
class MilitaryCatalog
```

Разобранный и проверенный военный конфиг.

**Attributes**

| Name | Type | Default | Description |
|---|---|---|---|
| [`screen`](#militarycatalog-screen) | `dict[str, str]` |  |  |
| [`tabs`](#militarycatalog-tabs) | `tuple[MilitaryTab, ...]` |  |  |
| [`initial_tab`](#militarycatalog-initial_tab) | `str` |  |  |
| [`rules`](#militarycatalog-rules) | `MilitaryRules` |  |  |
| [`modifiers`](#militarycatalog-modifiers) | `ModifierRules` |  |  |
| [`readiness`](#militarycatalog-readiness) | `ReadinessRules` |  |  |
| [`statuses`](#militarycatalog-statuses) | `dict[str, StatusDef]` |  |  |
| [`rps_classes`](#militarycatalog-rps_classes) | `dict[str, str]` |  |  |
| [`advantage_multiplier`](#militarycatalog-advantage_multiplier) | `float` |  |  |
| [`weakness_multiplier`](#militarycatalog-weakness_multiplier) | `float` |  |  |
| [`neutral_multiplier`](#militarycatalog-neutral_multiplier) | `float` |  |  |
| [`placement`](#militarycatalog-placement) | `dict[str, list[str]]` |  |  |
| [`districts`](#militarycatalog-districts) | `dict[str, DistrictDef]` |  |  |
| [`formations_order`](#militarycatalog-formations_order) | `tuple[str, ...]` |  |  |
| [`formations`](#militarycatalog-formations) | `dict[str, FormationType]` |  |  |
| [`academies_order`](#militarycatalog-academies_order) | `tuple[str, ...]` |  |  |
| [`academies`](#militarycatalog-academies) | `dict[str, AcademyDef]` |  |  |
| [`starting_formations`](#militarycatalog-starting_formations) | `tuple[dict[str, Any], ...]` |  |  |
| [`garrisons`](#militarycatalog-garrisons) | `tuple[dict[str, Any], ...]` |  |  |
| [`adjacency`](#militarycatalog-adjacency) | `dict[str, tuple[str, ...]]` |  |  |
| [`battle`](#militarycatalog-battle) | `BattleRules` |  |  |
| [`messages`](#militarycatalog-messages) | `dict[str, str]` |  |  |

**Members**

| Member | Kind | Summary |
|---|---|---|
| [`tab_keys`](#militarycatalog-tab_keys) | property | Ключи вкладок в порядке конфига. |
| [`tab`](#militarycatalog-tab) | method | Вкладка по ключу; при ошибке — первая вкладка. |

<a id="militarycatalog-tab_keys"></a>

#### `MilitaryCatalog.tab_keys`

`property` | [game/army/military/models.py:173](../../game/army/military/models.py#L173)

Decorators: `@property`

```python
def tab_keys(self) -> tuple[str, ...]
```

Ключи вкладок в порядке конфига.

**Returns:** `tuple[str, ...]`

<a id="militarycatalog-tab"></a>

#### `MilitaryCatalog.tab`

`method` | [game/army/military/models.py:178](../../game/army/military/models.py#L178)

```python
def tab(self, key: str) -> MilitaryTab
```

Вкладка по ключу; при ошибке — первая вкладка.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `key` | `str` |  |  |

**Returns:** `MilitaryTab`

---

<a id="unitinstance"></a>

### `UnitInstance`

`class` `dataclass` | [game/army/military/models.py:188](../../game/army/military/models.py#L188)

Decorators: `@dataclass`

```python
class UnitInstance
```

Экземпляр купленной боевой единицы.

**Attributes**

| Name | Type | Default | Description |
|---|---|---|---|
| [`id`](#unitinstance-id) | `int` |  |  |
| [`unit_key`](#unitinstance-unit_key) | `str` |  |  |
| [`owner`](#unitinstance-owner) | `str` |  |  |
| [`district`](#unitinstance-district) | `str` |  |  |
| [`age`](#unitinstance-age) | `int` | `0` |  |
| [`battles`](#unitinstance-battles) | `int` | `0` |  |
| [`academy`](#unitinstance-academy) | `int` | `0` |  |
| [`formation_id`](#unitinstance-formation_id) | `str` | `''` |  |
| [`sex`](#unitinstance-sex) | `str` | `'male'` |  |
| [`age_group`](#unitinstance-age_group) | `str` | `'young'` |  |
| [`intelligence`](#unitinstance-intelligence) | `str` | `'average'` |  |
| [`strength`](#unitinstance-strength) | `str` | `'average'` |  |
| [`readiness`](#unitinstance-readiness) | `str` | `''` |  |

**Members**

| Member | Kind | Summary |
|---|---|---|
| [`to_dict`](#unitinstance-to_dict) | method | Представление для сохранения. |
| [`from_dict`](#unitinstance-from_dict) | classmethod | Строгий разбор экземпляра из сохранения. |

<a id="unitinstance-to_dict"></a>

#### `UnitInstance.to_dict`

`method` | [game/army/military/models.py:205](../../game/army/military/models.py#L205)

```python
def to_dict(self) -> dict[str, Any]
```

Представление для сохранения.

**Returns:** `dict[str, Any]`

<a id="unitinstance-from_dict"></a>

#### `UnitInstance.from_dict`

`classmethod` | [game/army/military/models.py:225](../../game/army/military/models.py#L225)

Decorators: `@classmethod`

```python
def from_dict(cls, data: Mapping[str, Any]) -> UnitInstance
```

Строгий разбор экземпляра из сохранения.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `data` | `Mapping[str, Any]` |  |  |

**Returns:** `UnitInstance`

**Raises**

- `ValueError`: (raised in the body, not documented)

*Calls:* [`integer`](game.core.validation.py.md#integer), [`require_keys`](game.core.validation.py.md#require_keys), [`text`](game.core.validation.py.md#text)

*Called by:* [`validate_state_data`](game.army.military.operations.py.md#validate_state_data)

---

<a id="formation"></a>

### `Formation`

`class` `dataclass` | [game/army/military/models.py:323](../../game/army/military/models.py#L323)

Decorators: `@dataclass`

```python
class Formation
```

Подразделение: базовое из бойцов или составное из дочерних.

**Attributes**

| Name | Type | Default | Description |
|---|---|---|---|
| [`id`](#formation-id) | `str` |  |  |
| [`type`](#formation-type) | `str` |  |  |
| [`name`](#formation-name) | `str` |  |  |
| [`owner`](#formation-owner) | `str` |  |  |
| [`district`](#formation-district) | `str` |  |  |
| [`unit_ids`](#formation-unit_ids) | `list[int]` | `field(default_factory=list)` |  |
| [`child_ids`](#formation-child_ids) | `list[str]` | `field(default_factory=list)` |  |
| [`parent_id`](#formation-parent_id) | `str` | `''` |  |
| [`sex_shares`](#formation-sex_shares) | `dict[str, int]` | `field(default_factory=lambda: demography_cfg.default_shares('sex'))` |  |
| [`age_shares`](#formation-age_shares) | `dict[str, int]` | `field(default_factory=lambda: demography_cfg.default_shares('age'))` |  |

**Members**

| Member | Kind | Summary |
|---|---|---|
| [`to_dict`](#formation-to_dict) | method | Представление для сохранения. |
| [`from_dict`](#formation-from_dict) | classmethod | Строгий разбор подразделения из сохранения. |

<a id="formation-to_dict"></a>

#### `Formation.to_dict`

`method` | [game/army/military/models.py:341](../../game/army/military/models.py#L341)

```python
def to_dict(self) -> dict[str, Any]
```

Представление для сохранения.

**Returns:** `dict[str, Any]`

<a id="formation-from_dict"></a>

#### `Formation.from_dict`

`classmethod` | [game/army/military/models.py:358](../../game/army/military/models.py#L358)

Decorators: `@classmethod`

```python
def from_dict(cls, data: Mapping[str, Any]) -> Formation
```

Строгий разбор подразделения из сохранения.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `data` | `Mapping[str, Any]` |  |  |

**Returns:** `Formation`

**Raises**

- `ValueError`: (raised in the body, not documented)

*Calls:* [`integer`](game.core.validation.py.md#integer), [`require_keys`](game.core.validation.py.md#require_keys), [`sequence`](game.core.validation.py.md#sequence), [`text`](game.core.validation.py.md#text)

*Called by:* [`validate_state_data`](game.army.military.operations.py.md#validate_state_data)

---
