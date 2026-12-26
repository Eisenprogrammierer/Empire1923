# `game.campaign.state.models`

> Source: [game/campaign/state/models.py:1](../../game/campaign/state/models.py#L1) | language `py` | coverage 100.0% | [API index](../index.md)

Состояние гранд-стратегии: метрики, провинции, державы, армия, штаб, ходы.

Модуль намеренно не импортирует pygame — состояние можно тестировать
отдельно и сериализовать в сейвы.

## Contents

- **Classes:** [`Province`](#province), [`Metrics`](#metrics), [`ForeignNation`](#foreignnation), [`ActiveEffect`](#activeeffect), [`PoliticalAct`](#politicalact)
- **Functions:** [`default_province_tier`](#default_province_tier), [`default_manpower`](#default_manpower), [`make_provinces`](#make_provinces), [`default_foreign_nations`](#default_foreign_nations)
- **Constants:** [`MANPOWER_LABELS`](#manpower_labels), [`MANPOWER_ORDER`](#manpower_order), [`MONTHS`](#months), [`TERRAIN_LABELS`](#terrain_labels), [`TERRAIN_FLAVOR`](#terrain_flavor), [`OWNER_LABELS`](#owner_labels), [`TRADE_PACT_INCOME`](#trade_pact_income), [`SETTLEMENT_TIERS`](#settlement_tiers), [`SETTLEMENT_TIER_RANK`](#settlement_tier_rank), [`STRATEGY_DATA`](#strategy_data), [`STRATEGY_KEYS`](#strategy_keys), [`STRATEGY_LABELS`](#strategy_labels), [`STRATEGY_DETAILS`](#strategy_details), [`STRATEGY_EFFECTS`](#strategy_effects), [`STRATEGY_COSTS`](#strategy_costs), [`STRATEGY_COST_TEXT`](#strategy_cost_text), [`STRATEGY_ICON_FILES`](#strategy_icon_files), [`STRATEGY_ECONOMY_GOLD`](#strategy_economy_gold), [`STRATEGY_MAGIC_MANA`](#strategy_magic_mana), [`STRATEGY_DIPLOMACY_RELATION`](#strategy_diplomacy_relation), [`STRATEGY_MILITARY_RAID_REDUCTION`](#strategy_military_raid_reduction), [`PROVINCE_TEMPLATES`](#province_templates)

## Type Diagram

```mermaid
classDiagram
    direction LR
    class Province
    Province : str key
    Province : str name
    Province : str terrain
    Province : str owner
    Province : int population
    Province : int income
    Province : int x
    Province : int y
    Province : int w
    Province : int h
    Province : int development
    Province : int build_turns_left
    Province : str tier
    Province : __post_init__()
    Province : is_building()
    Province : target_development()
    Province : tier_rank()
    Province : owner_label()
    Province : terrain_label()
    Province : is_player()
    Province : tax_income()
    Province : to_dict()
    Province : from_dict()
    class Metrics
    Metrics : float money
    Metrics : dict[str, int] manpower
    Metrics : float mana
    Metrics : total_manpower()
    Metrics : spend_money()
    Metrics : spend_mana()
    Metrics : has_manpower()
    Metrics : take_manpower()
    Metrics : add_manpower()
    Metrics : to_dict()
    Metrics : from_dict()
    class ForeignNation
    ForeignNation : str key
    ForeignNation : float money
    ForeignNation : int army
    ForeignNation : float stability
    ForeignNation : int relation
    ForeignNation : str last_action
    ForeignNation : float last_score
    ForeignNation : bool trade_pact
    ForeignNation : int truce_turns
    ForeignNation : str last_interaction
    ForeignNation : __post_init__()
    ForeignNation : config()
    ForeignNation : name()
    ForeignNation : relation_label()
    ForeignNation : to_dict()
    ForeignNation : from_dict()
    class ActiveEffect
    ActiveEffect : str spell
    ActiveEffect : str target
    ActiveEffect : int turns_left
    ActiveEffect : int residual_turns
    ActiveEffect : int residual_left
    ActiveEffect : int upkeep
    ActiveEffect : dict[str, int  float] modifiers
    ActiveEffect : __post_init__()
    ActiveEffect : in_residual()
    ActiveEffect : to_dict()
    ActiveEffect : from_dict()
    class PoliticalAct
    PoliticalAct : str action
    PoliticalAct : str mode
    PoliticalAct : int enacted_turn
    PoliticalAct : int review_turn
    PoliticalAct : __post_init__()
    PoliticalAct : definition()
    PoliticalAct : has_review()
    PoliticalAct : enacted_date()
    PoliticalAct : review_date()
    PoliticalAct : to_dict()
    PoliticalAct : from_dict()
```

## Call Graph

Solid arrows stay in this module, dashed arrows leave it.

```mermaid
flowchart LR
    n_game_campaign_state_models_py__Province___post_init__(["Province.__post_init__"])
    n_game_campaign_state_models_py__default_province_tier(["default_province_tier"])
    n_game_campaign_state_models_py__Province_from_dict(["Province.from_dict"])
    n_game_campaign_state_models_py__make_provinces(["make_provinces"])
    n_game_campaign_state_models_py__Province(["Province"])
    n_game_campaign_state_models_py__Metrics_take_manpower(["Metrics.take_manpower"])
    n_game_campaign_state_models_py__Metrics_has_manpower(["Metrics.has_manpower"])
    n_game_campaign_state_models_py__default_foreign_nations(["default_foreign_nations"])
    n_game_campaign_state_models_py__ForeignNation(["ForeignNation"])
    n_game_campaign_state_models_py__Province_owner_label(["Province.owner_label"])
    n_game_world_nations_py__nation_name["nations.nation_name"]
    n_game_world_nations_py__normalize_owner["nations.normalize_owner"]
    n_game_campaign_state_models_py__PoliticalAct_enacted_date(["PoliticalAct.enacted_date"])
    n_game_world_rules_py__date_label_for_turn["rules.date_label_for_turn"]
    n_game_campaign_state_models_py__PoliticalAct_review_date(["PoliticalAct.review_date"])
    n_game_campaign_state_models_py__Province___post_init__ --> n_game_campaign_state_models_py__default_province_tier
    n_game_campaign_state_models_py__Province_from_dict --> n_game_campaign_state_models_py__default_province_tier
    n_game_campaign_state_models_py__make_provinces --> n_game_campaign_state_models_py__Province
    n_game_campaign_state_models_py__Metrics_take_manpower --> n_game_campaign_state_models_py__Metrics_has_manpower
    n_game_campaign_state_models_py__default_foreign_nations --> n_game_campaign_state_models_py__ForeignNation
    n_game_campaign_state_models_py__Province_owner_label -.-> n_game_world_nations_py__nation_name
    n_game_campaign_state_models_py__Province_from_dict -.-> n_game_world_nations_py__normalize_owner
    n_game_campaign_state_models_py__PoliticalAct_enacted_date -.-> n_game_world_rules_py__date_label_for_turn
    n_game_campaign_state_models_py__PoliticalAct_review_date -.-> n_game_world_rules_py__date_label_for_turn
```

## Classes

<a id="province"></a>

### `Province`

`class` `dataclass` | [game/campaign/state/models.py:236](../../game/campaign/state/models.py#L236)

Decorators: `@dataclass`

```python
class Province
```

Провинция: геометрия, население, доход и уровень развития.

**Attributes**

| Name | Type | Default | Description |
|---|---|---|---|
| [`key`](#province-key) | `str` |  |  |
| [`name`](#province-name) | `str` |  |  |
| [`terrain`](#province-terrain) | `str` |  |  |
| [`owner`](#province-owner) | `str` |  |  |
| [`population`](#province-population) | `int` |  |  |
| [`income`](#province-income) | `int` |  |  |
| [`x`](#province-x) | `int` |  |  |
| [`y`](#province-y) | `int` |  |  |
| [`w`](#province-w) | `int` |  |  |
| [`h`](#province-h) | `int` |  |  |
| [`development`](#province-development) | `int` | `1` |  |
| [`build_turns_left`](#province-build_turns_left) | `int` | `0` |  |
| [`tier`](#province-tier) | `str` | `'city'` |  |

**Members**

| Member | Kind | Summary |
|---|---|---|
| [`__post_init__`](#province-__post_init__) | method | Подставляет допустимый уровень поселения, если сохранён неверный. |
| [`is_building`](#province-is_building) | property | Идёт ли в провинции строительство следующего уровня. |
| [`target_development`](#province-target_development) | property | Уровень развития, который даст завершённая стройка. |
| [`tier_rank`](#province-tier_rank) | property | Порядковый номер уровня населённого пункта (0 — столица). |
| [`owner_label`](#province-owner_label) | property | Название державы-владельца для интерфейса. |
| [`terrain_label`](#province-terrain_label) | property | Локализованное название местности. |
| [`is_player`](#province-is_player) | property | Принадлежит ли провинция игроку. |
| [`tax_income`](#province-tax_income) | method | Налоговый сбор при заданной ставке с учётом развития. |
| [`to_dict`](#province-to_dict) | method | Провинция в формате сохранения. |
| [`from_dict`](#province-from_dict) | classmethod | Восстанавливает провинцию из JSON с проверкой полей. |

<a id="province-__post_init__"></a>

#### `Province.__post_init__`

`method` | [game/campaign/state/models.py:253](../../game/campaign/state/models.py#L253)

```python
def __post_init__(self) -> None
```

Подставляет допустимый уровень поселения, если сохранён неверный.

*Calls:* [`default_province_tier`](#default_province_tier)

<a id="province-is_building"></a>

#### `Province.is_building`

`property` | [game/campaign/state/models.py:260](../../game/campaign/state/models.py#L260)

Decorators: `@property`

```python
def is_building(self) -> bool
```

Идёт ли в провинции строительство следующего уровня.

**Returns:** `bool`

<a id="province-target_development"></a>

#### `Province.target_development`

`property` | [game/campaign/state/models.py:266](../../game/campaign/state/models.py#L266)

Decorators: `@property`

```python
def target_development(self) -> int
```

Уровень развития, который даст завершённая стройка.

**Returns:** `int`

<a id="province-tier_rank"></a>

#### `Province.tier_rank`

`property` | [game/campaign/state/models.py:272](../../game/campaign/state/models.py#L272)

Decorators: `@property`

```python
def tier_rank(self) -> int
```

Порядковый номер уровня населённого пункта (0 — столица).

**Returns:** `int`

<a id="province-owner_label"></a>

#### `Province.owner_label`

`property` | [game/campaign/state/models.py:278](../../game/campaign/state/models.py#L278)

Decorators: `@property`

```python
def owner_label(self) -> str
```

Название державы-владельца для интерфейса.

**Returns:** `str`

*Calls:* [`nation_name`](game.world.nations.py.md#nation_name)

<a id="province-terrain_label"></a>

#### `Province.terrain_label`

`property` | [game/campaign/state/models.py:284](../../game/campaign/state/models.py#L284)

Decorators: `@property`

```python
def terrain_label(self) -> str
```

Локализованное название местности.

**Returns:** `str`

<a id="province-is_player"></a>

#### `Province.is_player`

`property` | [game/campaign/state/models.py:290](../../game/campaign/state/models.py#L290)

Decorators: `@property`

```python
def is_player(self) -> bool
```

Принадлежит ли провинция игроку.

**Returns:** `bool`

<a id="province-tax_income"></a>

#### `Province.tax_income`

`method` | [game/campaign/state/models.py:295](../../game/campaign/state/models.py#L295)

```python
def tax_income(self, tax_rate: float) -> int
```

Налоговый сбор при заданной ставке с учётом развития.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `tax_rate` | `float` |  |  |

**Returns:** `int`

<a id="province-to_dict"></a>

#### `Province.to_dict`

`method` | [game/campaign/state/models.py:301](../../game/campaign/state/models.py#L301)

```python
def to_dict(self) -> dict[str, object]
```

Провинция в формате сохранения.

**Returns:** `dict[str, object]`

<a id="province-from_dict"></a>

#### `Province.from_dict`

`classmethod` | [game/campaign/state/models.py:321](../../game/campaign/state/models.py#L321)

Decorators: `@classmethod`

```python
def from_dict(cls, data: dict[str, object]) -> Province
```

Восстанавливает провинцию из JSON с проверкой полей.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `data` | `dict[str, object]` |  |  |

**Returns:** `Province`

**Raises**

- `ValueError`: (raised in the body, not documented)

*Calls:* [`default_province_tier`](#default_province_tier), [`normalize_owner`](game.world.nations.py.md#normalize_owner)

*Called by:* [`GameStateSerialization.from_dict`](game.campaign.state.serialization.py.md#gamestateserialization-from_dict)

---

<a id="metrics"></a>

### `Metrics`

`class` `dataclass` | [game/campaign/state/models.py:504](../../game/campaign/state/models.py#L504)

Decorators: `@dataclass`

```python
class Metrics
```

Три национальные метрики.

**Attributes**

| Name | Type | Default | Description |
|---|---|---|---|
| [`money`](#metrics-money) | `float` | `rules.STARTING_MONEY` |  |
| [`manpower`](#metrics-manpower) | `dict[str, int]` | `field(default_factory=default_manpower)` |  |
| [`mana`](#metrics-mana) | `float` | `rules.STARTING_MANA` |  |

**Members**

| Member | Kind | Summary |
|---|---|---|
| [`total_manpower`](#metrics-total_manpower) | property | Суммарные людские ресурсы всех сословий. |
| [`spend_money`](#metrics-spend_money) | method | Списывает золото, если его достаточно. |
| [`spend_mana`](#metrics-spend_mana) | method | Списывает ману, если её достаточно. |
| [`has_manpower`](#metrics-has_manpower) | method | Хватает ли людей на все указанные сословия. |
| [`take_manpower`](#metrics-take_manpower) | method | Списывает людей по сословиям; ``False`` — если не хватает. |
| [`add_manpower`](#metrics-add_manpower) | method | Начисляет людей по сословиям. |
| [`to_dict`](#metrics-to_dict) | method | Метрики в формате сохранения. |
| [`from_dict`](#metrics-from_dict) | classmethod | Восстанавливает метрики с проверкой типов и конечности чисел. |

<a id="metrics-total_manpower"></a>

#### `Metrics.total_manpower`

`property` | [game/campaign/state/models.py:512](../../game/campaign/state/models.py#L512)

Decorators: `@property`

```python
def total_manpower(self) -> int
```

Суммарные людские ресурсы всех сословий.

**Returns:** `int`

<a id="metrics-spend_money"></a>

#### `Metrics.spend_money`

`method` | [game/campaign/state/models.py:517](../../game/campaign/state/models.py#L517)

```python
def spend_money(self, amount: float) -> bool
```

Списывает золото, если его достаточно.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `amount` | `float` |  |  |

**Returns:** `bool`

*Called by:* [`GameStateBase.develop_province`](game.campaign.state.base.py.md#gamestatebase-develop_province), [`GameStateBase.recruit`](game.campaign.state.base.py.md#gamestatebase-recruit)

<a id="metrics-spend_mana"></a>

#### `Metrics.spend_mana`

`method` | [game/campaign/state/models.py:525](../../game/campaign/state/models.py#L525)

```python
def spend_mana(self, amount: float) -> bool
```

Списывает ману, если её достаточно.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `amount` | `float` |  |  |

**Returns:** `bool`

*Called by:* [`GameStateBase.recruit`](game.campaign.state.base.py.md#gamestatebase-recruit)

<a id="metrics-has_manpower"></a>

#### `Metrics.has_manpower`

`method` | [game/campaign/state/models.py:533](../../game/campaign/state/models.py#L533)

```python
def has_manpower(self, cost: dict[str, int]) -> bool
```

Хватает ли людей на все указанные сословия.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `cost` | `dict[str, int]` |  |  |

**Returns:** `bool`

*Called by:* [`GameStateBase.recruit_block_reason`](game.campaign.state.base.py.md#gamestatebase-recruit_block_reason), [`Metrics.take_manpower`](#metrics-take_manpower)

<a id="metrics-take_manpower"></a>

#### `Metrics.take_manpower`

`method` | [game/campaign/state/models.py:538](../../game/campaign/state/models.py#L538)

```python
def take_manpower(self, cost: dict[str, int]) -> bool
```

Списывает людей по сословиям; ``False`` — если не хватает.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `cost` | `dict[str, int]` |  |  |

**Returns:** `bool`

*Calls:* [`Metrics.has_manpower`](#metrics-has_manpower)

*Called by:* [`GameStateBase.recruit`](game.campaign.state.base.py.md#gamestatebase-recruit)

<a id="metrics-add_manpower"></a>

#### `Metrics.add_manpower`

`method` | [game/campaign/state/models.py:547](../../game/campaign/state/models.py#L547)

```python
def add_manpower(self, gain: dict[str, int]) -> None
```

Начисляет людей по сословиям.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `gain` | `dict[str, int]` |  |  |

*Called by:* [`GameStateBase.disband`](game.campaign.state.base.py.md#gamestatebase-disband)

<a id="metrics-to_dict"></a>

#### `Metrics.to_dict`

`method` | [game/campaign/state/models.py:553](../../game/campaign/state/models.py#L553)

```python
def to_dict(self) -> dict[str, object]
```

Метрики в формате сохранения.

**Returns:** `dict[str, object]`

<a id="metrics-from_dict"></a>

#### `Metrics.from_dict`

`classmethod` | [game/campaign/state/models.py:565](../../game/campaign/state/models.py#L565)

Decorators: `@classmethod`

```python
def from_dict(cls, data: dict[str, object]) -> Metrics
```

Восстанавливает метрики с проверкой типов и конечности чисел.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `data` | `dict[str, object]` |  |  |

**Returns:** `Metrics`

**Raises**

- `ValueError`: (raised in the body, not documented)

*Called by:* [`GameStateSerialization.from_dict`](game.campaign.state.serialization.py.md#gamestateserialization-from_dict)

---

<a id="foreignnation"></a>

### `ForeignNation`

`class` `dataclass` | [game/campaign/state/models.py:589](../../game/campaign/state/models.py#L589)

Decorators: `@dataclass`

```python
class ForeignNation
```

Изменяемое состояние соседней державы для UtilityAI.

Игрок видит только сводку: казну, армию, стабильность, отношение и
последнее действие. Этого достаточно примитивному ИИ и докладам.

**Attributes**

| Name | Type | Default | Description |
|---|---|---|---|
| [`key`](#foreignnation-key) | `str` |  |  |
| [`money`](#foreignnation-money) | `float` | `0.0` |  |
| [`army`](#foreignnation-army) | `int` | `0` |  |
| [`stability`](#foreignnation-stability) | `float` | `60.0` |  |
| [`relation`](#foreignnation-relation) | `int` | `0` |  |
| [`last_action`](#foreignnation-last_action) | `str` | `''` |  |
| [`last_score`](#foreignnation-last_score) | `float` | `0.0` |  |
| [`trade_pact`](#foreignnation-trade_pact) | `bool` | `False` |  |
| [`truce_turns`](#foreignnation-truce_turns) | `int` | `0` |  |
| [`last_interaction`](#foreignnation-last_interaction) | `str` | `''` |  |

**Members**

| Member | Kind | Summary |
|---|---|---|
| [`__post_init__`](#foreignnation-__post_init__) | method | Нормализует типы и неотрицательные значения полей державы. |
| [`config`](#foreignnation-config) | property | Статическое описание державы из справочника или ``None``. |
| [`name`](#foreignnation-name) | property | Название державы для интерфейса. |
| [`relation_label`](#foreignnation-relation_label) | property | Словесная оценка отношения к игроку. |
| [`to_dict`](#foreignnation-to_dict) | method | Состояние соседа в формате сохранения. |
| [`from_dict`](#foreignnation-from_dict) | classmethod | Восстанавливает состояние соседа из сохранения. |

<a id="foreignnation-__post_init__"></a>

#### `ForeignNation.__post_init__`

`method` | [game/campaign/state/models.py:607](../../game/campaign/state/models.py#L607)

```python
def __post_init__(self) -> None
```

Нормализует типы и неотрицательные значения полей державы.

<a id="foreignnation-config"></a>

#### `ForeignNation.config`

`property` | [game/campaign/state/models.py:620](../../game/campaign/state/models.py#L620)

Decorators: `@property`

```python
def config(self)
```

Статическое описание державы из справочника или ``None``.

<a id="foreignnation-name"></a>

#### `ForeignNation.name`

`property` | [game/campaign/state/models.py:626](../../game/campaign/state/models.py#L626)

Decorators: `@property`

```python
def name(self) -> str
```

Название державы для интерфейса.

**Returns:** `str`

<a id="foreignnation-relation_label"></a>

#### `ForeignNation.relation_label`

`property` | [game/campaign/state/models.py:633](../../game/campaign/state/models.py#L633)

Decorators: `@property`

```python
def relation_label(self) -> str
```

Словесная оценка отношения к игроку.

**Returns:** `str`

<a id="foreignnation-to_dict"></a>

#### `ForeignNation.to_dict`

`method` | [game/campaign/state/models.py:638](../../game/campaign/state/models.py#L638)

```python
def to_dict(self) -> dict[str, object]
```

Состояние соседа в формате сохранения.

**Returns:** `dict[str, object]`

<a id="foreignnation-from_dict"></a>

#### `ForeignNation.from_dict`

`classmethod` | [game/campaign/state/models.py:654](../../game/campaign/state/models.py#L654)

Decorators: `@classmethod`

```python
def from_dict(cls, key: str, data: dict[str, object]) -> ForeignNation
```

Восстанавливает состояние соседа из сохранения.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `key` | `str` |  |  |
| `data` | `dict[str, object]` |  |  |

**Returns:** `ForeignNation`

**Raises**

- `ValueError`: (raised in the body, not documented)

*Called by:* [`GameStateSerialization.from_dict`](game.campaign.state.serialization.py.md#gamestateserialization-from_dict)

---

<a id="activeeffect"></a>

### `ActiveEffect`

`class` `dataclass` | [game/campaign/state/models.py:721](../../game/campaign/state/models.py#L721)

Decorators: `@dataclass`

```python
class ActiveEffect
```

Действующее заклинание: бафф игрока или дебафф чужой державы.

`[`target`](#activeeffect-target)` — пустая строка для чар на собственную державу или ключ
неигровой державы для проклятий и ворожбы. `[`turns_left`](#activeeffect-turns_left)` — сколько
ходов ещё длится основная фаза; после неё `[`residual_left`](#activeeffect-residual_left)` показывает
остаточные ходы. `[`modifiers`](#activeeffect-modifiers)` — нормализованные модификаторы эффекта.

**Attributes**

| Name | Type | Default | Description |
|---|---|---|---|
| [`spell`](#activeeffect-spell) | `str` |  |  |
| [`target`](#activeeffect-target) | `str` | `''` |  |
| [`turns_left`](#activeeffect-turns_left) | `int` | `0` |  |
| [`residual_turns`](#activeeffect-residual_turns) | `int` | `0` |  |
| [`residual_left`](#activeeffect-residual_left) | `int` | `0` |  |
| [`upkeep`](#activeeffect-upkeep) | `int` | `0` |  |
| [`modifiers`](#activeeffect-modifiers) | `dict[str, int \| float]` | `field(default_factory=dict)` |  |

**Members**

| Member | Kind | Summary |
|---|---|---|
| [`__post_init__`](#activeeffect-__post_init__) | method | Приводит числовые поля к безопасным целым значениям. |
| [`in_residual`](#activeeffect-in_residual) | property | Действует ли сейчас остаточная фаза после основной. |
| [`to_dict`](#activeeffect-to_dict) | method | Активный эффект в формате сохранения. |
| [`from_dict`](#activeeffect-from_dict) | classmethod | Восстанавливает активный эффект с проверкой типов полей. |

<a id="activeeffect-__post_init__"></a>

#### `ActiveEffect.__post_init__`

`method` | [game/campaign/state/models.py:738](../../game/campaign/state/models.py#L738)

```python
def __post_init__(self) -> None
```

Приводит числовые поля к безопасным целым значениям.

<a id="activeeffect-in_residual"></a>

#### `ActiveEffect.in_residual`

`property` | [game/campaign/state/models.py:750](../../game/campaign/state/models.py#L750)

Decorators: `@property`

```python
def in_residual(self) -> bool
```

Действует ли сейчас остаточная фаза после основной.

**Returns:** `bool`

<a id="activeeffect-to_dict"></a>

#### `ActiveEffect.to_dict`

`method` | [game/campaign/state/models.py:755](../../game/campaign/state/models.py#L755)

```python
def to_dict(self) -> dict[str, object]
```

Активный эффект в формате сохранения.

**Returns:** `dict[str, object]`

<a id="activeeffect-from_dict"></a>

#### `ActiveEffect.from_dict`

`classmethod` | [game/campaign/state/models.py:769](../../game/campaign/state/models.py#L769)

Decorators: `@classmethod`

```python
def from_dict(cls, data: dict[str, object]) -> ActiveEffect
```

Восстанавливает активный эффект с проверкой типов полей.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `data` | `dict[str, object]` |  |  |

**Returns:** `ActiveEffect`

**Raises**

- `ValueError`: (raised in the body, not documented)

*Called by:* [`GameStateSerialization.from_dict`](game.campaign.state.serialization.py.md#gamestateserialization-from_dict)

---

<a id="politicalact"></a>

### `PoliticalAct`

`class` `dataclass` | [game/campaign/state/models.py:807](../../game/campaign/state/models.py#L807)

Decorators: `@dataclass`

```python
class PoliticalAct
```

Принятый политический акт: действие, режим, даты вступления и проверки.

Записи хранятся в одном из четырёх списков состояния: действующие указы
(`[`active_decrees`](game.campaign.state.base.py.md#gamestatebase-active_decrees)`), принятые законы (`[`enacted_laws`](game.campaign.state.base.py.md#gamestatebase-enacted_laws)`), указы на
проверке Верховного Суда (`[`review_decrees`](game.campaign.state.base.py.md#gamestatebase-review_decrees)`) и отменённые судом указы
(`[`overturned_decrees`](game.campaign.state.base.py.md#gamestatebase-overturned_decrees)`). Режим ``decree``/``law`` и даты в ходах
проверяются при загрузке сохранения.

**Attributes**

| Name | Type | Default | Description |
|---|---|---|---|
| [`action`](#politicalact-action) | `str` |  |  |
| [`mode`](#politicalact-mode) | `str` |  |  |
| [`enacted_turn`](#politicalact-enacted_turn) | `int` |  |  |
| [`review_turn`](#politicalact-review_turn) | `int` | `0` |  |

**Members**

| Member | Kind | Summary |
|---|---|---|
| [`__post_init__`](#politicalact-__post_init__) | method | Приводит поля к безопасным типам. |
| [`definition`](#politicalact-definition) | property | Политическое действие из каталога или ``None``. |
| [`has_review`](#politicalact-has_review) | property | Назначена ли акту судебная проверка. |
| [`enacted_date`](#politicalact-enacted_date) | property | Дата вступления акта в силу. |
| [`review_date`](#politicalact-review_date) | property | Дата судебной проверки или пустая строка. |
| [`to_dict`](#politicalact-to_dict) | method | Политический акт в формате сохранения. |
| [`from_dict`](#politicalact-from_dict) | classmethod | Восстанавливает акт из JSON с проверкой полей и режима. |

<a id="politicalact-__post_init__"></a>

#### `PoliticalAct.__post_init__`

`method` | [game/campaign/state/models.py:822](../../game/campaign/state/models.py#L822)

```python
def __post_init__(self) -> None
```

Приводит поля к безопасным типам.

<a id="politicalact-definition"></a>

#### `PoliticalAct.definition`

`property` | [game/campaign/state/models.py:831](../../game/campaign/state/models.py#L831)

Decorators: `@property`

```python
def definition(self) -> Any
```

Политическое действие из каталога или ``None``.

**Returns:** `Any`

<a id="politicalact-has_review"></a>

#### `PoliticalAct.has_review`

`property` | [game/campaign/state/models.py:837](../../game/campaign/state/models.py#L837)

Decorators: `@property`

```python
def has_review(self) -> bool
```

Назначена ли акту судебная проверка.

**Returns:** `bool`

<a id="politicalact-enacted_date"></a>

#### `PoliticalAct.enacted_date`

`property` | [game/campaign/state/models.py:843](../../game/campaign/state/models.py#L843)

Decorators: `@property`

```python
def enacted_date(self) -> str
```

Дата вступления акта в силу.

**Returns:** `str`

*Calls:* [`date_label_for_turn`](game.world.rules.py.md#date_label_for_turn)

<a id="politicalact-review_date"></a>

#### `PoliticalAct.review_date`

`property` | [game/campaign/state/models.py:849](../../game/campaign/state/models.py#L849)

Decorators: `@property`

```python
def review_date(self) -> str
```

Дата судебной проверки или пустая строка.

**Returns:** `str`

*Calls:* [`date_label_for_turn`](game.world.rules.py.md#date_label_for_turn)

<a id="politicalact-to_dict"></a>

#### `PoliticalAct.to_dict`

`method` | [game/campaign/state/models.py:856](../../game/campaign/state/models.py#L856)

```python
def to_dict(self) -> dict[str, object]
```

Политический акт в формате сохранения.

**Returns:** `dict[str, object]`

<a id="politicalact-from_dict"></a>

#### `PoliticalAct.from_dict`

`classmethod` | [game/campaign/state/models.py:867](../../game/campaign/state/models.py#L867)

Decorators: `@classmethod`

```python
def from_dict(cls, data: dict[str, object]) -> PoliticalAct
```

Восстанавливает акт из JSON с проверкой полей и режима.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `data` | `dict[str, object]` |  |  |

**Returns:** `PoliticalAct`

**Raises**

- `ValueError`: (raised in the body, not documented)

*Called by:* [`GameStateBase.ensure_politics`](game.campaign.state.base.py.md#gamestatebase-ensure_politics)

---

## Functions

<a id="default_province_tier"></a>

### `default_province_tier`

`function` | [game/campaign/state/models.py:55](../../game/campaign/state/models.py#L55)

```python
def default_province_tier(key: str) -> str
```

Уровень населённого пункта провинции по умолчанию (для старых сейвов).

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `key` | `str` |  |  |

**Returns:** `str`

*Called by:* [`Province.__post_init__`](#province-__post_init__), [`Province.from_dict`](#province-from_dict)

---

<a id="default_manpower"></a>

### `default_manpower`

`function` | [game/campaign/state/models.py:377](../../game/campaign/state/models.py#L377)

```python
def default_manpower() -> dict[str, int]
```

Стартовые людские ресурсы по сословиям.

**Returns:** `dict[str, int]`

---

<a id="make_provinces"></a>

### `make_provinces`

`function` | [game/campaign/state/models.py:481](../../game/campaign/state/models.py#L481)

```python
def make_provinces() -> list[Province]
```

Свежие копии провинций из конфига или встроенного набора.

**Returns:** `list[Province]`

*Calls:* [`Province`](#province)

*Called by:* [`GameStateSerialization.from_dict`](game.campaign.state.serialization.py.md#gamestateserialization-from_dict)

---

<a id="default_foreign_nations"></a>

### `default_foreign_nations`

`function` | [game/campaign/state/models.py:705](../../game/campaign/state/models.py#L705)

```python
def default_foreign_nations() -> dict[str, ForeignNation]
```

Стартовое состояние всех неигровых держав.

**Returns:** `dict[str, ForeignNation]`

*Calls:* [`ForeignNation`](#foreignnation)

*Called by:* [`GameStateBase.ensure_nations`](game.campaign.state.base.py.md#gamestatebase-ensure_nations), [`GameStateSerialization.from_dict`](game.campaign.state.serialization.py.md#gamestateserialization-from_dict)

---

## Constants

<a id="manpower_labels"></a>

### `MANPOWER_LABELS`

`constant` | [game/campaign/state/models.py:36](../../game/campaign/state/models.py#L36)

```python
MANPOWER_LABELS = rules.MANPOWER_LABELS
```

---

<a id="manpower_order"></a>

### `MANPOWER_ORDER`

`constant` | [game/campaign/state/models.py:37](../../game/campaign/state/models.py#L37)

```python
MANPOWER_ORDER = rules.MANPOWER_ORDER
```

---

<a id="months"></a>

### `MONTHS`

`constant` | [game/campaign/state/models.py:38](../../game/campaign/state/models.py#L38)

```python
MONTHS = rules.MONTHS
```

---

<a id="terrain_labels"></a>

### `TERRAIN_LABELS`

`constant` | [game/campaign/state/models.py:40](../../game/campaign/state/models.py#L40)

```python
TERRAIN_LABELS = rules.TERRAIN_LABELS
```

---

<a id="terrain_flavor"></a>

### `TERRAIN_FLAVOR`

`constant` | [game/campaign/state/models.py:41](../../game/campaign/state/models.py#L41)

```python
TERRAIN_FLAVOR = rules.TERRAIN_FLAVOR
```

---

<a id="owner_labels"></a>

### `OWNER_LABELS`

`constant` | [game/campaign/state/models.py:42](../../game/campaign/state/models.py#L42)

```python
OWNER_LABELS = NATION_LABELS
```

---

<a id="trade_pact_income"></a>

### `TRADE_PACT_INCOME`

`constant` | [game/campaign/state/models.py:43](../../game/campaign/state/models.py#L43)

```python
TRADE_PACT_INCOME = rules.TRADE_PACT_INCOME
```

---

<a id="settlement_tiers"></a>

### `SETTLEMENT_TIERS`

`constant` | [game/campaign/state/models.py:46](../../game/campaign/state/models.py#L46)

```python
SETTLEMENT_TIERS = rules.SETTLEMENT_TIERS
```

---

<a id="settlement_tier_rank"></a>

### `SETTLEMENT_TIER_RANK`

`constant` | [game/campaign/state/models.py:47](../../game/campaign/state/models.py#L47)

```python
SETTLEMENT_TIER_RANK = {tier: index for index, tier in enumerate(SETTLEMENT_TIERS)}
```

---

<a id="strategy_data"></a>

### `STRATEGY_DATA`

`constant` | [game/campaign/state/models.py:189](../../game/campaign/state/models.py#L189)

```python
STRATEGY_DATA = load_validated('strategy', _DEFAULT_STRATEGY, _parse_strategy)
```

---

<a id="strategy_keys"></a>

### `STRATEGY_KEYS`

`constant` | [game/campaign/state/models.py:190](../../game/campaign/state/models.py#L190)

```python
STRATEGY_KEYS: tuple[str, ...] = tuple(STRATEGY_DATA['keys'])
```

---

<a id="strategy_labels"></a>

### `STRATEGY_LABELS`

`constant` | [game/campaign/state/models.py:191](../../game/campaign/state/models.py#L191)

```python
STRATEGY_LABELS: dict[str, str] = {key: str(STRATEGY_DATA['labels'][key]) for key in STRATEGY_KEYS}
```

---

<a id="strategy_details"></a>

### `STRATEGY_DETAILS`

`constant` | [game/campaign/state/models.py:194](../../game/campaign/state/models.py#L194)

```python
STRATEGY_DETAILS: dict[str, str] = {key: str(STRATEGY_DATA['details'][key]) for key in STRATEGY_KEYS}
```

---

<a id="strategy_effects"></a>

### `STRATEGY_EFFECTS`

`constant` | [game/campaign/state/models.py:198](../../game/campaign/state/models.py#L198)

```python
STRATEGY_EFFECTS: dict[str, dict[str, Any]] = {key: dict(_STRATEGY_EFFECTS[key]) for key in STRATEGY_KEYS}
```

---

<a id="strategy_costs"></a>

### `STRATEGY_COSTS`

`constant` | [game/campaign/state/models.py:201](../../game/campaign/state/models.py#L201)

```python
STRATEGY_COSTS: dict[str, dict[str, int]]
```

---

<a id="strategy_cost_text"></a>

### `STRATEGY_COST_TEXT`

`constant` | [game/campaign/state/models.py:208](../../game/campaign/state/models.py#L208)

```python
STRATEGY_COST_TEXT: dict[str, str] = {str(key): str(value) for key, value in STRATEGY_DATA['cost_text'].items()}
```

---

<a id="strategy_icon_files"></a>

### `STRATEGY_ICON_FILES`

`constant` | [game/campaign/state/models.py:211](../../game/campaign/state/models.py#L211)

```python
STRATEGY_ICON_FILES: dict[str, str] = {str(key): str(value) for key, value in STRATEGY_DATA.get('icons', {}).items()}
```

---

<a id="strategy_economy_gold"></a>

### `STRATEGY_ECONOMY_GOLD`

`constant` | [game/campaign/state/models.py:224](../../game/campaign/state/models.py#L224)

```python
STRATEGY_ECONOMY_GOLD: int = _strategy_effect_amount('economy', 'money_per_order')
```

---

<a id="strategy_magic_mana"></a>

### `STRATEGY_MAGIC_MANA`

`constant` | [game/campaign/state/models.py:225](../../game/campaign/state/models.py#L225)

```python
STRATEGY_MAGIC_MANA: int = _strategy_effect_amount('magic', 'mana_per_order')
```

---

<a id="strategy_diplomacy_relation"></a>

### `STRATEGY_DIPLOMACY_RELATION`

`constant` | [game/campaign/state/models.py:226](../../game/campaign/state/models.py#L226)

```python
STRATEGY_DIPLOMACY_RELATION: int = _strategy_effect_amount('diplomacy', 'relation_per_order')
```

---

<a id="strategy_military_raid_reduction"></a>

### `STRATEGY_MILITARY_RAID_REDUCTION`

`constant` | [game/campaign/state/models.py:229](../../game/campaign/state/models.py#L229)

```python
STRATEGY_MILITARY_RAID_REDUCTION: float = float(STRATEGY_EFFECTS.get('military', {}).get('raid_reduction', 0.0))
```

---

<a id="province_templates"></a>

### `PROVINCE_TEMPLATES`

`constant` | [game/campaign/state/models.py:473](../../game/campaign/state/models.py#L473)

```python
PROVINCE_TEMPLATES: list[Province]
```

---
