# `game.politics.projects.operations`

> Source: [game/politics/projects/operations.py:1](../../game/politics/projects/operations.py#L1) | language `py` | coverage 100.0% | [API index](../index.md)

Исполнение проектов: платные стройки, эффекты, статусы и рост.

Выделено из `[`game.politics.projects`](game.politics.projects.__init__.py.md)`: операции над состоянием и
форматирование цен/эффектов. Каталог и парсеры лежат в ``catalog``.

## Contents

- **Functions:** [`price_text`](#price_text), [`project_price`](#project_price), [`cost_text`](#cost_text), [`turns_text`](#turns_text), [`effect_text`](#effect_text), [`active_records`](#active_records), [`player_effect`](#player_effect), [`enemy_effect`](#enemy_effect), [`manpower_gain`](#manpower_gain), [`completed_keys`](#completed_keys), [`completed_count`](#completed_count), [`building_record`](#building_record), [`project_status`](#project_status), [`normalize_projects`](#normalize_projects), [`validate_projects`](#validate_projects), [`project_block_reason`](#project_block_reason), [`build_project`](#build_project), [`tick_projects`](#tick_projects), [`project_growth_events`](#project_growth_events), [`build_context`](#build_context)

## Call Graph

Solid arrows stay in this module, dashed arrows leave it.

```mermaid
flowchart LR
    n_game_politics_projects_operations_py__cost_text(["cost_text"])
    n_game_politics_projects_operations_py__price_text(["price_text"])
    n_game_politics_projects_operations_py__project_price(["project_price"])
    n_game_politics_projects_operations_py__player_effect(["player_effect"])
    n_game_politics_projects_operations_py__active_records(["active_records"])
    n_game_politics_projects_operations_py__enemy_effect(["enemy_effect"])
    n_game_politics_projects_operations_py__manpower_gain(["manpower_gain"])
    n_game_politics_projects_operations_py__completed_keys(["completed_keys"])
    n_game_politics_projects_operations_py__completed_count(["completed_count"])
    n_game_politics_projects_operations_py__project_status(["project_status"])
    n_game_politics_projects_operations_py__building_record(["building_record"])
    n_game_politics_projects_operations_py__project_block_reason(["project_block_reason"])
    n_game_politics_projects_operations_py__build_project(["build_project"])
    n_game_politics_projects_operations_py__tick_projects(["tick_projects"])
    n_game_politics_projects_operations_py__project_growth_events(["project_growth_events"])
    n_game_politics_projects_operations_py__build_context(["build_context"])
    n_game_agents_fsm_py__FsmLine_render["fsm.FsmLine.render"]
    n_game_politics_projects_inflation_py__inflated_price["inflation.inflated_price"]
    n_game_politics_projects_operations_py__turns_text(["turns_text"])
    n_game_politics_projects_operations_py__effect_text(["effect_text"])
    n_game_campaign_state_base_py__GameStateBase_get_province["base.GameStateBase.get_province"]
    n_game_politics_projects_operations_py__cost_text --> n_game_politics_projects_operations_py__price_text
    n_game_politics_projects_operations_py__cost_text --> n_game_politics_projects_operations_py__project_price
    n_game_politics_projects_operations_py__player_effect --> n_game_politics_projects_operations_py__active_records
    n_game_politics_projects_operations_py__enemy_effect --> n_game_politics_projects_operations_py__active_records
    n_game_politics_projects_operations_py__manpower_gain --> n_game_politics_projects_operations_py__active_records
    n_game_politics_projects_operations_py__completed_keys --> n_game_politics_projects_operations_py__active_records
    n_game_politics_projects_operations_py__completed_count --> n_game_politics_projects_operations_py__completed_keys
    n_game_politics_projects_operations_py__project_status --> n_game_politics_projects_operations_py__building_record
    n_game_politics_projects_operations_py__project_block_reason --> n_game_politics_projects_operations_py__project_price
    n_game_politics_projects_operations_py__project_block_reason --> n_game_politics_projects_operations_py__project_status
    n_game_politics_projects_operations_py__build_project --> n_game_politics_projects_operations_py__price_text
    n_game_politics_projects_operations_py__build_project --> n_game_politics_projects_operations_py__project_block_reason
    n_game_politics_projects_operations_py__build_project --> n_game_politics_projects_operations_py__project_price
    n_game_politics_projects_operations_py__tick_projects --> n_game_politics_projects_operations_py__active_records
    n_game_politics_projects_operations_py__project_growth_events --> n_game_politics_projects_operations_py__manpower_gain
    n_game_politics_projects_operations_py__build_context --> n_game_politics_projects_operations_py__completed_count
    n_game_politics_projects_operations_py__price_text -.-> n_game_agents_fsm_py__FsmLine_render
    n_game_politics_projects_operations_py__project_price -.-> n_game_politics_projects_inflation_py__inflated_price
    n_game_politics_projects_operations_py__turns_text -.-> n_game_agents_fsm_py__FsmLine_render
    n_game_politics_projects_operations_py__effect_text -.-> n_game_agents_fsm_py__FsmLine_render
    n_game_politics_projects_operations_py__project_block_reason -.-> n_game_agents_fsm_py__FsmLine_render
    n_game_politics_projects_operations_py__project_block_reason -.-> n_game_campaign_state_base_py__GameStateBase_get_province
    n_game_politics_projects_operations_py__build_project -.-> n_game_agents_fsm_py__FsmLine_render
    n_game_politics_projects_operations_py__build_project -.-> n_game_campaign_state_base_py__GameStateBase_get_province
```

## Functions

<a id="price_text"></a>

### `price_text`

`function` | [game/politics/projects/operations.py:36](../../game/politics/projects/operations.py#L36)

```python
def price_text(money: int, mana: int) -> str
```

Цена в едином формате из ``projects.json`` (золото и/или мана).

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `money` | `int` |  |  |
| `mana` | `int` |  |  |

**Returns:** `str`

*Calls:* [`FsmLine.render`](game.agents.fsm.py.md#fsmline-render)

*Called by:* [`formation_cost`](game.army.military.runtime.py.md#formation_cost), [`redeploy_cost_text`](game.army.military.runtime.py.md#redeploy_cost_text), [`build_project`](#build_project), [`cost_text`](#cost_text)

---

<a id="project_price"></a>

### `project_price`

`function` | [game/politics/projects/operations.py:49](../../game/politics/projects/operations.py#L49)

```python
def project_price(state: GameState, building: ProjectBuilding) -> tuple[int, int]
```

Текущая цена проекта с учётом инфляции золота.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `state` | `GameState` |  |  |
| `building` | `ProjectBuilding` |  |  |

**Returns:** `tuple[int, int]`

*Calls:* [`inflated_price`](game.politics.projects.inflation.py.md#inflated_price)

*Called by:* [`build_project`](#build_project), [`cost_text`](#cost_text), [`project_block_reason`](#project_block_reason)

---

<a id="cost_text"></a>

### `cost_text`

`function` | [game/politics/projects/operations.py:55](../../game/politics/projects/operations.py#L55)

```python
def cost_text(building: ProjectBuilding, state: GameState | None = None) -> str
```

Цена проекта в едином формате из ``projects.json``.

Без ``state`` возвращается базовая цена каталога; с состоянием — цена с
учётом текущей инфляции.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `building` | `ProjectBuilding` |  |  |
| `state` | `GameState \| None` | `None` |  |

**Returns:** `str`

*Calls:* [`price_text`](#price_text), [`project_price`](#project_price)

---

<a id="turns_text"></a>

### `turns_text`

`function` | [game/politics/projects/operations.py:67](../../game/politics/projects/operations.py#L67)

```python
def turns_text(building: ProjectBuilding) -> str
```

Строка срока строительства проекта.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `building` | `ProjectBuilding` |  |  |

**Returns:** `str`

*Calls:* [`FsmLine.render`](game.agents.fsm.py.md#fsmline-render)

---

<a id="effect_text"></a>

### `effect_text`

`function` | [game/politics/projects/operations.py:82](../../game/politics/projects/operations.py#L82)

```python
def effect_text(building: ProjectBuilding) -> str
```

Человекочитаемый список эффектов проекта.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `building` | `ProjectBuilding` |  |  |

**Returns:** `str`

*Calls:* [`FsmLine.render`](game.agents.fsm.py.md#fsmline-render)

---

<a id="active_records"></a>

### `active_records`

`function` `generator` | [game/politics/projects/operations.py:123](../../game/politics/projects/operations.py#L123)

```python
def active_records(state: GameState) -> Iterator[tuple[ProjectBuilding, dict[str, Any]]]
```

Завершённые проекты в провинциях, всё ещё принадлежащих игроку.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `state` | `GameState` |  |  |

**Returns:** `Iterator[tuple[ProjectBuilding, dict[str, Any]]]`

*Called by:* [`completed_project_count`](game.politics.projects.inflation.py.md#completed_project_count), [`completed_keys`](#completed_keys), [`enemy_effect`](#enemy_effect), [`manpower_gain`](#manpower_gain), [`player_effect`](#player_effect), [`tick_projects`](#tick_projects)

---

<a id="player_effect"></a>

### `player_effect`

`function` | [game/politics/projects/operations.py:145](../../game/politics/projects/operations.py#L145)

```python
def player_effect(state: GameState, name: str) -> float
```

Суммарный дружественный эффект завершённых проектов (с потолком).

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `state` | `GameState` |  |  |
| `name` | `str` |  |  |

**Returns:** `float`

**Raises**

- `ValueError`: (raised in the body, not documented)

*Calls:* [`active_records`](#active_records)

---

<a id="enemy_effect"></a>

### `enemy_effect`

`function` | [game/politics/projects/operations.py:163](../../game/politics/projects/operations.py#L163)

```python
def enemy_effect(state: GameState, target: str, name: str) -> float
```

Суммарный враждебный эффект завершённых проектов против державы.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `state` | `GameState` |  |  |
| `target` | `str` |  |  |
| `name` | `str` |  |  |

**Returns:** `float`

*Calls:* [`active_records`](#active_records)

---

<a id="manpower_gain"></a>

### `manpower_gain`

`function` | [game/politics/projects/operations.py:179](../../game/politics/projects/operations.py#L179)

```python
def manpower_gain(state: GameState) -> dict[str, int]
```

Ежеходный прирост людских ресурсов от завершённых проектов.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `state` | `GameState` |  |  |

**Returns:** `dict[str, int]`

*Calls:* [`active_records`](#active_records)

*Called by:* [`project_growth_events`](#project_growth_events)

---

<a id="completed_keys"></a>

### `completed_keys`

`function` | [game/politics/projects/operations.py:194](../../game/politics/projects/operations.py#L194)

```python
def completed_keys(state: GameState) -> set[str]
```

Ключи проектов, построенных хотя бы в одной провинции игрока.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `state` | `GameState` |  |  |

**Returns:** `set[str]`

*Calls:* [`active_records`](#active_records)

*Called by:* [`completed_count`](#completed_count)

---

<a id="completed_count"></a>

### `completed_count`

`function` | [game/politics/projects/operations.py:200](../../game/politics/projects/operations.py#L200)

```python
def completed_count(state: GameState) -> int
```

Сколько видов проектов уже построено.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `state` | `GameState` |  |  |

**Returns:** `int`

*Calls:* [`completed_keys`](#completed_keys)

*Called by:* [`build_context`](#build_context)

---

<a id="building_record"></a>

### `building_record`

`function` | [game/politics/projects/operations.py:206](../../game/politics/projects/operations.py#L206)

```python
def building_record(state: GameState, province_key: str, building_key: str) -> dict[str, Any] | None
```

Запись о стройке или готовом здании в провинции.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `state` | `GameState` |  |  |
| `province_key` | `str` |  |  |
| `building_key` | `str` |  |  |

**Returns:** `dict[str, Any] | None`

*Called by:* [`project_status`](#project_status)

---

<a id="project_status"></a>

### `project_status`

`function` | [game/politics/projects/operations.py:219](../../game/politics/projects/operations.py#L219)

```python
def project_status(state: GameState, province_key: str, building_key: str) -> str
```

Состояние проекта в провинции: ``none``, ``building`` или ``built``.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `state` | `GameState` |  |  |
| `province_key` | `str` |  |  |
| `building_key` | `str` |  |  |

**Returns:** `str`

*Calls:* [`building_record`](#building_record)

*Called by:* [`project_block_reason`](#project_block_reason)

---

<a id="normalize_projects"></a>

### `normalize_projects`

`function` | [game/politics/projects/operations.py:228](../../game/politics/projects/operations.py#L228)

```python
def normalize_projects(raw: Any, province_keys: set[str]) -> dict[str, dict[str, dict[str, Any]]]
```

Чистит записи проектов для `[`ensure_projects`](game.campaign.state.base.py.md#gamestatebase-ensure_projects)` старых сейвов.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `raw` | `Any` |  |  |
| `province_keys` | `set[str]` |  |  |

**Returns:** `dict[str, dict[str, dict[str, Any]]]`

---

<a id="validate_projects"></a>

### `validate_projects`

`function` | [game/politics/projects/operations.py:260](../../game/politics/projects/operations.py#L260)

```python
def validate_projects(raw: Any, province_keys: set[str]) -> dict[str, dict[str, dict[str, Any]]]
```

Строгая проверка поля `[`projects`](game.campaign.state.base.py.md#gamestatebase-projects)` при загрузке сохранения.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `raw` | `Any` |  |  |
| `province_keys` | `set[str]` |  |  |

**Returns:** `dict[str, dict[str, dict[str, Any]]]`

**Raises**

- `ValueError`: (raised in the body, not documented)

---

<a id="project_block_reason"></a>

### `project_block_reason`

`function` | [game/politics/projects/operations.py:312](../../game/politics/projects/operations.py#L312)

```python
def project_block_reason(state: GameState, building_key: str, province_key: str, target: str | None = None) -> str
```

Причина запрета закладки проекта или пустая строка.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `state` | `GameState` |  |  |
| `building_key` | `str` |  |  |
| `province_key` | `str` |  |  |
| `target` | `str \| None` | `None` |  |

**Returns:** `str`

*Calls:* [`FsmLine.render`](game.agents.fsm.py.md#fsmline-render), [`GameStateBase.get_province`](game.campaign.state.base.py.md#gamestatebase-get_province), [`project_price`](#project_price), [`project_status`](#project_status)

*Called by:* [`build_project`](#build_project)

---

<a id="build_project"></a>

### `build_project`

`function` | [game/politics/projects/operations.py:356](../../game/politics/projects/operations.py#L356)

```python
def build_project(state: GameState, building_key: str, province_key: str, target: str | None = None) -> tuple[bool, str]
```

Закладывает проект в провинции и возвращает ``(успех, сообщение)``.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `state` | `GameState` |  |  |
| `building_key` | `str` |  |  |
| `province_key` | `str` |  |  |
| `target` | `str \| None` | `None` |  |

**Returns:** `tuple[bool, str]`

*Calls:* [`FsmLine.render`](game.agents.fsm.py.md#fsmline-render), [`GameStateBase.get_province`](game.campaign.state.base.py.md#gamestatebase-get_province), [`price_text`](#price_text), [`project_block_reason`](#project_block_reason), [`project_price`](#project_price)

---

<a id="tick_projects"></a>

### `tick_projects`

`function` | [game/politics/projects/operations.py:404](../../game/politics/projects/operations.py#L404)

```python
def tick_projects(state: GameState) -> list[str]
```

Уменьшает сроки строек, завершает объекты и бьёт по стабильности врагов.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `state` | `GameState` |  |  |

**Returns:** `list[str]`

*Calls:* [`FsmLine.render`](game.agents.fsm.py.md#fsmline-render), [`active_records`](#active_records)

---

<a id="project_growth_events"></a>

### `project_growth_events`

`function` | [game/politics/projects/operations.py:480](../../game/politics/projects/operations.py#L480)

```python
def project_growth_events(state: GameState) -> list[str]
```

Начисляет людские ресурсы от завершённых проектов и возвращает текст.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `state` | `GameState` |  |  |

**Returns:** `list[str]`

*Calls:* [`FsmLine.render`](game.agents.fsm.py.md#fsmline-render), [`manpower_gain`](#manpower_gain)

---

<a id="build_context"></a>

### `build_context`

`function` | [game/politics/projects/operations.py:498](../../game/politics/projects/operations.py#L498)

```python
def build_context(state: GameState) -> dict[str, str]
```

Показатели партии и счётчики проектов для шаблонов экрана.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `state` | `GameState` |  |  |

**Returns:** `dict[str, str]`

*Calls:* [`completed_count`](#completed_count)

---
