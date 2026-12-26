# `game.politics.projects.catalog`

> Source: [game/politics/projects/catalog.py:1](../../game/politics/projects/catalog.py#L1) | language `py` | coverage 100.0% | [API index](../index.md)

Имперские проекты: стройки в провинциях, баффы державы и дебаффы соседей.

Весь каталог проектов — вкладки, группы, здания, цены, сроки, эффекты,
подписи и тексты сообщений — живёт в ``configs/projects.json``; упакованный
снимок ``game/defaults/projects.json`` служит безопасным фоллбеком. Наём
боевых единиц во вкладке «Наём» берётся из ``configs/units.json`` и работает через
обычный найм ``GameState.recruit``.

Каждый проект платный: `[`money_cost`](#projectbuilding-money_cost)` и/или `[`mana_cost`](#projectbuilding-mana_cost)` больше нуля.
Здание строится в собственной провинции и после завершения действует
постоянно: дружественные проекты усиливают державу, враждебные — бьют по
выбранной державе-цели (доходу, армии и стабильности). Модуль не зависит
от pygame.

## Contents

- **Classes:** [`ProjectRules`](#projectrules), [`InflationRules`](#inflationrules), [`ProjectBuilding`](#projectbuilding), [`ProjectGroup`](#projectgroup), [`ProjectTab`](#projecttab), [`ProjectCatalog`](#projectcatalog)
- **Constants:** [`DEFAULT_PROJECTS_DATA`](#default_projects_data), [`CATALOG`](#catalog)

## Type Diagram

```mermaid
classDiagram
    direction LR
    class ProjectRules
    ProjectRules : int build_turns_max
    ProjectRules : float max_income_percent
    ProjectRules : float max_army_power_percent
    ProjectRules : float max_expense_reduction
    ProjectRules : float max_birth_rate_bonus
    ProjectRules : float max_death_rate_reduction
    ProjectRules : float max_literacy_bonus
    ProjectRules : float max_raid_reduction
    ProjectRules : float max_enemy_income_reduction
    ProjectRules : float max_enemy_army_reduction
    ProjectRules : float max_enemy_stability_per_turn
    ProjectRules : tuple[str, ] effect_order
    ProjectRules : dict[str, str] effect_labels
    ProjectRules : dict[str, str] effect_formats
    ProjectRules : str effects_separator
    ProjectRules : str cost_money_format
    ProjectRules : str cost_mana_format
    ProjectRules : str cost_both_format
    ProjectRules : str turns_format
    ProjectRules : str price_label
    ProjectRules : str terms_label
    ProjectRules : str effect_label
    ProjectRules : str status_label
    ProjectRules : str target_label
    class InflationRules
    InflationRules : float free_gold
    InflationRules : int free_manpower
    InflationRules : float gold_step
    InflationRules : float gold_step_rate
    InflationRules : float project_rate
    InflationRules : int manpower_step
    InflationRules : float manpower_step_rate
    InflationRules : float max_inflation
    class ProjectBuilding
    ProjectBuilding : str key
    ProjectBuilding : str name
    ProjectBuilding : str subtitle
    ProjectBuilding : str icon
    ProjectBuilding : str description
    ProjectBuilding : str target
    ProjectBuilding : str kind
    ProjectBuilding : int money_cost
    ProjectBuilding : int mana_cost
    ProjectBuilding : int build_turns
    ProjectBuilding : dict[str, Any] effects
    ProjectBuilding : is_enemy()
    ProjectBuilding : is_action()
    class ProjectGroup
    ProjectGroup : str title
    ProjectGroup : str description
    ProjectGroup : str tab
    ProjectGroup : int columns
    ProjectGroup : tuple[str, ] buildings
    class ProjectTab
    ProjectTab : str key
    ProjectTab : str title
    ProjectTab : str subtitle
    ProjectTab : str icon
    ProjectTab : str summary
    ProjectTab : str hint
    ProjectTab : str kind
    class ProjectCatalog
    ProjectCatalog : dict[str, str] screen
    ProjectCatalog : ProjectRules rules
    ProjectCatalog : InflationRules inflation
    ProjectCatalog : dict[str, str] messages
    ProjectCatalog : dict[str, str] reasons
    ProjectCatalog : str initial_tab
    ProjectCatalog : tuple[ProjectTab, ] tabs
    ProjectCatalog : tuple[ProjectGroup, ] groups
    ProjectCatalog : dict[str, ProjectBuilding] buildings
    ProjectCatalog : tab()
    ProjectCatalog : tab_keys()
    ProjectCatalog : tab_of_kind()
    ProjectCatalog : groups_for()
```

## Classes

<a id="projectrules"></a>

### `ProjectRules`

`class` `dataclass` | [game/politics/projects/catalog.py:210](../../game/politics/projects/catalog.py#L210)

Decorators: `@dataclass(frozen=True)`

```python
class ProjectRules
```

Правила, ограничения и шаблоны подписей проектов из JSON.

**Attributes**

| Name | Type | Default | Description |
|---|---|---|---|
| [`build_turns_max`](#projectrules-build_turns_max) | `int` |  |  |
| [`max_income_percent`](#projectrules-max_income_percent) | `float` |  |  |
| [`max_army_power_percent`](#projectrules-max_army_power_percent) | `float` |  |  |
| [`max_expense_reduction`](#projectrules-max_expense_reduction) | `float` |  |  |
| [`max_birth_rate_bonus`](#projectrules-max_birth_rate_bonus) | `float` |  |  |
| [`max_death_rate_reduction`](#projectrules-max_death_rate_reduction) | `float` |  |  |
| [`max_literacy_bonus`](#projectrules-max_literacy_bonus) | `float` |  |  |
| [`max_raid_reduction`](#projectrules-max_raid_reduction) | `float` |  |  |
| [`max_enemy_income_reduction`](#projectrules-max_enemy_income_reduction) | `float` |  |  |
| [`max_enemy_army_reduction`](#projectrules-max_enemy_army_reduction) | `float` |  |  |
| [`max_enemy_stability_per_turn`](#projectrules-max_enemy_stability_per_turn) | `float` |  |  |
| [`effect_order`](#projectrules-effect_order) | `tuple[str, ...]` |  |  |
| [`effect_labels`](#projectrules-effect_labels) | `dict[str, str]` |  |  |
| [`effect_formats`](#projectrules-effect_formats) | `dict[str, str]` |  |  |
| [`effects_separator`](#projectrules-effects_separator) | `str` |  |  |
| [`cost_money_format`](#projectrules-cost_money_format) | `str` |  |  |
| [`cost_mana_format`](#projectrules-cost_mana_format) | `str` |  |  |
| [`cost_both_format`](#projectrules-cost_both_format) | `str` |  |  |
| [`turns_format`](#projectrules-turns_format) | `str` |  |  |
| [`price_label`](#projectrules-price_label) | `str` |  |  |
| [`terms_label`](#projectrules-terms_label) | `str` |  |  |
| [`effect_label`](#projectrules-effect_label) | `str` |  |  |
| [`status_label`](#projectrules-status_label) | `str` |  |  |
| [`target_label`](#projectrules-target_label) | `str` |  |  |
| [`target_fact_format`](#projectrules-target_fact_format) | `str` |  |  |
| [`province_selector_format`](#projectrules-province_selector_format) | `str` |  |  |
| [`target_selector_format`](#projectrules-target_selector_format) | `str` |  |  |
| [`build_label`](#projectrules-build_label) | `str` |  |  |
| [`building_label`](#projectrules-building_label) | `str` |  |  |
| [`built_label`](#projectrules-built_label) | `str` |  |  |
| [`building_note_format`](#projectrules-building_note_format) | `str` |  |  |
| [`built_note_format`](#projectrules-built_note_format) | `str` |  |  |
| [`ready_note_label`](#projectrules-ready_note_label) | `str` |  |  |
| [`recruit_label`](#projectrules-recruit_label) | `str` |  |  |
| [`recruit_price_label`](#projectrules-recruit_price_label) | `str` |  |  |
| [`recruit_people_label`](#projectrules-recruit_people_label) | `str` |  |  |
| [`recruit_power_label`](#projectrules-recruit_power_label) | `str` |  |  |
| [`recruit_upkeep_label`](#projectrules-recruit_upkeep_label) | `str` |  |  |
| [`recruit_count_label`](#projectrules-recruit_count_label) | `str` |  |  |
| [`recruit_people_format`](#projectrules-recruit_people_format) | `str` |  |  |
| [`recruit_power_format`](#projectrules-recruit_power_format) | `str` |  |  |
| [`recruit_upkeep_format`](#projectrules-recruit_upkeep_format) | `str` |  |  |
| [`recruit_count_format`](#projectrules-recruit_count_format) | `str` |  |  |
| [`recruit_ready_label`](#projectrules-recruit_ready_label) | `str` |  |  |
| [`unit_subtitle`](#projectrules-unit_subtitle) | `str` |  |  |
| [`people_separator`](#projectrules-people_separator) | `str` |  |  |
| [`no_provinces`](#projectrules-no_provinces) | `str` |  |  |
| [`no_target`](#projectrules-no_target) | `str` |  |  |

---

<a id="inflationrules"></a>

### `InflationRules`

`class` `dataclass` | [game/politics/projects/catalog.py:264](../../game/politics/projects/catalog.py#L264)

Decorators: `@dataclass(frozen=True)`

```python
class InflationRules
```

Параметры инфляции золотых цен из ``projects.json → inflation``.

**Attributes**

| Name | Type | Default | Description |
|---|---|---|---|
| [`free_gold`](#inflationrules-free_gold) | `float` |  |  |
| [`free_manpower`](#inflationrules-free_manpower) | `int` |  |  |
| [`gold_step`](#inflationrules-gold_step) | `float` |  |  |
| [`gold_step_rate`](#inflationrules-gold_step_rate) | `float` |  |  |
| [`project_rate`](#inflationrules-project_rate) | `float` |  |  |
| [`manpower_step`](#inflationrules-manpower_step) | `int` |  |  |
| [`manpower_step_rate`](#inflationrules-manpower_step_rate) | `float` |  |  |
| [`max_inflation`](#inflationrules-max_inflation) | `float` |  |  |

---

<a id="projectbuilding"></a>

### `ProjectBuilding`

`class` `dataclass` | [game/politics/projects/catalog.py:278](../../game/politics/projects/catalog.py#L278)

Decorators: `@dataclass(frozen=True)`

```python
class ProjectBuilding
```

Здание или враждебный проект, который строится в провинции.

**Attributes**

| Name | Type | Default | Description |
|---|---|---|---|
| [`key`](#projectbuilding-key) | `str` |  |  |
| [`name`](#projectbuilding-name) | `str` |  |  |
| [`subtitle`](#projectbuilding-subtitle) | `str` |  |  |
| [`icon`](#projectbuilding-icon) | `str` |  |  |
| [`description`](#projectbuilding-description) | `str` |  |  |
| [`target`](#projectbuilding-target) | `str` |  |  |
| [`kind`](#projectbuilding-kind) | `str` |  |  |
| [`money_cost`](#projectbuilding-money_cost) | `int` |  |  |
| [`mana_cost`](#projectbuilding-mana_cost) | `int` |  |  |
| [`build_turns`](#projectbuilding-build_turns) | `int` |  |  |
| [`effects`](#projectbuilding-effects) | `dict[str, Any]` |  |  |

**Members**

| Member | Kind | Summary |
|---|---|---|
| [`is_enemy`](#projectbuilding-is_enemy) | property | Направлен ли проект против выбранной державы-цели. |
| [`is_action`](#projectbuilding-is_action) | property | Относится ли проект к окну «Действия», а не «Строения». |

<a id="projectbuilding-is_enemy"></a>

#### `ProjectBuilding.is_enemy`

`property` | [game/politics/projects/catalog.py:294](../../game/politics/projects/catalog.py#L294)

Decorators: `@property`

```python
def is_enemy(self) -> bool
```

Направлен ли проект против выбранной державы-цели.

**Returns:** `bool`

<a id="projectbuilding-is_action"></a>

#### `ProjectBuilding.is_action`

`property` | [game/politics/projects/catalog.py:300](../../game/politics/projects/catalog.py#L300)

Decorators: `@property`

```python
def is_action(self) -> bool
```

Относится ли проект к окну «Действия», а не «Строения».

**Returns:** `bool`

---

<a id="projectgroup"></a>

### `ProjectGroup`

`class` `dataclass` | [game/politics/projects/catalog.py:307](../../game/politics/projects/catalog.py#L307)

Decorators: `@dataclass(frozen=True)`

```python
class ProjectGroup
```

Группа проектов одного окна (`[`tab`](#projectgroup-tab)`).

**Attributes**

| Name | Type | Default | Description |
|---|---|---|---|
| [`title`](#projectgroup-title) | `str` |  |  |
| [`description`](#projectgroup-description) | `str` |  |  |
| [`tab`](#projectgroup-tab) | `str` |  |  |
| [`columns`](#projectgroup-columns) | `int` |  |  |
| [`buildings`](#projectgroup-buildings) | `tuple[str, ...]` |  |  |

---

<a id="projecttab"></a>

### `ProjectTab`

`class` `dataclass` | [game/politics/projects/catalog.py:318](../../game/politics/projects/catalog.py#L318)

Decorators: `@dataclass(frozen=True)`

```python
class ProjectTab
```

Вкладка экрана проектов: стройки или наём боевых единиц.

**Attributes**

| Name | Type | Default | Description |
|---|---|---|---|
| [`key`](#projecttab-key) | `str` |  |  |
| [`title`](#projecttab-title) | `str` |  |  |
| [`subtitle`](#projecttab-subtitle) | `str` |  |  |
| [`icon`](#projecttab-icon) | `str` |  |  |
| [`summary`](#projecttab-summary) | `str` |  |  |
| [`hint`](#projecttab-hint) | `str` |  |  |
| [`kind`](#projecttab-kind) | `str` |  |  |

---

<a id="projectcatalog"></a>

### `ProjectCatalog`

`class` `dataclass` | [game/politics/projects/catalog.py:331](../../game/politics/projects/catalog.py#L331)

Decorators: `@dataclass(frozen=True)`

```python
class ProjectCatalog
```

Проверенный каталог проектов, правил и шаблонов.

**Attributes**

| Name | Type | Default | Description |
|---|---|---|---|
| [`screen`](#projectcatalog-screen) | `dict[str, str]` |  |  |
| [`rules`](#projectcatalog-rules) | `ProjectRules` |  |  |
| [`inflation`](#projectcatalog-inflation) | `InflationRules` |  |  |
| [`messages`](#projectcatalog-messages) | `dict[str, str]` |  |  |
| [`reasons`](#projectcatalog-reasons) | `dict[str, str]` |  |  |
| [`initial_tab`](#projectcatalog-initial_tab) | `str` |  |  |
| [`tabs`](#projectcatalog-tabs) | `tuple[ProjectTab, ...]` |  |  |
| [`groups`](#projectcatalog-groups) | `tuple[ProjectGroup, ...]` |  |  |
| [`buildings`](#projectcatalog-buildings) | `dict[str, ProjectBuilding]` |  |  |

**Members**

| Member | Kind | Summary |
|---|---|---|
| [`tab`](#projectcatalog-tab) | method | Вкладка по ключу. |
| [`tab_keys`](#projectcatalog-tab_keys) | property | Ключи вкладок в порядке JSON. |
| [`tab_of_kind`](#projectcatalog-tab_of_kind) | method | Первая вкладка указанного вида (`[`buildings`](#projectgroup-buildings)` / `[`actions`](game.politics.actions.py.md#politicscatalog-actions)` / ``recruitment``). |
| [`groups_for`](#projectcatalog-groups_for) | method | Группы проектов, привязанные к окну ``tab_key``. |

<a id="projectcatalog-tab"></a>

#### `ProjectCatalog.tab`

`method` | [game/politics/projects/catalog.py:344](../../game/politics/projects/catalog.py#L344)

```python
def tab(self, key: str) -> ProjectTab
```

Вкладка по ключу.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `key` | `str` |  |  |

**Returns:** `ProjectTab`

**Raises**

- `KeyError`: (raised in the body, not documented)

<a id="projectcatalog-tab_keys"></a>

#### `ProjectCatalog.tab_keys`

`property` | [game/politics/projects/catalog.py:353](../../game/politics/projects/catalog.py#L353)

Decorators: `@property`

```python
def tab_keys(self) -> tuple[str, ...]
```

Ключи вкладок в порядке JSON.

**Returns:** `tuple[str, ...]`

<a id="projectcatalog-tab_of_kind"></a>

#### `ProjectCatalog.tab_of_kind`

`method` | [game/politics/projects/catalog.py:358](../../game/politics/projects/catalog.py#L358)

```python
def tab_of_kind(self, kind: str) -> ProjectTab | None
```

Первая вкладка указанного вида (`[`buildings`](#projectgroup-buildings)` / `[`actions`](game.politics.actions.py.md#politicscatalog-actions)` / ``recruitment``).

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `kind` | `str` |  |  |

**Returns:** `ProjectTab | None`

<a id="projectcatalog-groups_for"></a>

#### `ProjectCatalog.groups_for`

`method` | [game/politics/projects/catalog.py:366](../../game/politics/projects/catalog.py#L366)

```python
def groups_for(self, tab_key: str) -> tuple[ProjectGroup, ...]
```

Группы проектов, привязанные к окну ``tab_key``.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `tab_key` | `str` |  |  |

**Returns:** `tuple[ProjectGroup, ...]`

---

## Constants

<a id="default_projects_data"></a>

### `DEFAULT_PROJECTS_DATA`

`constant` | [game/politics/projects/catalog.py:35](../../game/politics/projects/catalog.py#L35)

```python
DEFAULT_PROJECTS_DATA: dict[str, Any] = load_packaged('projects')
```

---

<a id="catalog"></a>

### `CATALOG`

`constant` | [game/politics/projects/catalog.py:787](../../game/politics/projects/catalog.py#L787)

```python
CATALOG
```

---
