# `game.army.military.catalog`

> Source: [game/army/military/catalog.py:1](../../game/army/military/catalog.py#L1) | language `py` | coverage 100.0% | [API index](../index.md)

Военная система Империи: округа, подразделения, академии, RPS и бои.

Все сведения о военных округах, типах подразделений, модификаторах,
академиях, правилах размещения, «камне-ножницах-бумаге» и боях живут в
``configs/military.json``; упакованный снимок ``game/defaults/military.json``
служит безопасным фоллбеком. Модуль не зависит от pygame и состояния партии:
он разбирает схему, а операции принимают объект состояния как аргумент.

## Contents

- **Functions:** [`district_def`](#district_def), [`district_name`](#district_name), [`modifier_for`](#modifier_for), [`modifier_label`](#modifier_label), [`modifier_multiplier`](#modifier_multiplier), [`status_def`](#status_def)
- **Constants:** [`DEFAULT_MILITARY_DATA`](#default_military_data), [`CATALOG`](#catalog)

## Call Graph

Solid arrows stay in this module, dashed arrows leave it.

```mermaid
flowchart LR
    n_game_army_military_catalog_py__district_name(["district_name"])
    n_game_army_military_catalog_py__district_def(["district_def"])
    n_game_army_military_catalog_py__modifier_multiplier(["modifier_multiplier"])
    n_game_army_military_catalog_py__modifier_for(["modifier_for"])
    n_game_army_military_models_py__DistrictDef["models.DistrictDef"]
    n_game_campaign_state_base_py__GameStateBase_get_province["base.GameStateBase.get_province"]
    n_game_core_content_py__render["content.render"]
    n_game_army_military_catalog_py__district_name --> n_game_army_military_catalog_py__district_def
    n_game_army_military_catalog_py__modifier_multiplier --> n_game_army_military_catalog_py__modifier_for
    n_game_army_military_catalog_py__district_def -.-> n_game_army_military_models_py__DistrictDef
    n_game_army_military_catalog_py__district_def -.-> n_game_campaign_state_base_py__GameStateBase_get_province
    n_game_army_military_catalog_py__district_def -.-> n_game_core_content_py__render
```

## Functions

<a id="district_def"></a>

### `district_def`

`function` | [game/army/military/catalog.py:894](../../game/army/military/catalog.py#L894)

```python
def district_def(state: GameState | None, key: str) -> DistrictDef
```

Описание военного округа; для новых провинций — безопасный фоллбек.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `state` | `GameState \| None` |  |  |
| `key` | `str` |  |  |

**Returns:** `DistrictDef`

*Calls:* [`DistrictDef`](game.army.military.models.py.md#districtdef), [`GameStateBase.get_province`](game.campaign.state.base.py.md#gamestatebase-get_province), [`render`](game.core.content.py.md#render)

*Called by:* [`district_name`](#district_name)

---

<a id="district_name"></a>

### `district_name`

`function` | [game/army/military/catalog.py:911](../../game/army/military/catalog.py#L911)

```python
def district_name(state: GameState | None, key: str) -> str
```

Название военного округа для интерфейса и сообщений.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `state` | `GameState \| None` |  |  |
| `key` | `str` |  |  |

**Returns:** `str`

*Calls:* [`district_def`](#district_def)

*Called by:* [`create_formation`](game.army.military.operations.py.md#create_formation), [`move_formation`](game.army.military.operations.py.md#move_formation)

---

<a id="modifier_for"></a>

### `modifier_for`

`function` | [game/army/military/catalog.py:917](../../game/army/military/catalog.py#L917)

```python
def modifier_for(instance: UnitInstance) -> str
```

Звание/модификатор бойца по возрасту, боям и академии.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `instance` | `UnitInstance` |  |  |

**Returns:** `str`

*Called by:* [`modifier_multiplier`](#modifier_multiplier), [`build_context`](game.army.military.operations.py.md#build_context), [`assign_graduate`](game.army.military.runtime.py.md#assign_graduate), [`formation_modifier_counts`](game.army.military.runtime.py.md#formation_modifier_counts), [`formation_status`](game.army.military.runtime.py.md#formation_status)

---

<a id="modifier_label"></a>

### `modifier_label`

`function` | [game/army/military/catalog.py:939](../../game/army/military/catalog.py#L939)

```python
def modifier_label(key: str) -> str
```

Человекочитаемое название звания.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `key` | `str` |  |  |

**Returns:** `str`

*Called by:* [`formation_modifiers_text`](game.army.military.runtime.py.md#formation_modifiers_text)

---

<a id="modifier_multiplier"></a>

### `modifier_multiplier`

`function` | [game/army/military/catalog.py:945](../../game/army/military/catalog.py#L945)

```python
def modifier_multiplier(instance: UnitInstance) -> float
```

Множитель боевой силы бойца по его званию.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `instance` | `UnitInstance` |  |  |

**Returns:** `float`

*Calls:* [`modifier_for`](#modifier_for)

---

<a id="status_def"></a>

### `status_def`

`function` | [game/army/military/catalog.py:951](../../game/army/military/catalog.py#L951)

```python
def status_def(key: str) -> StatusDef
```

Статус укомплектованности по ключу.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `key` | `str` |  |  |

**Returns:** `StatusDef`

---

## Constants

<a id="default_military_data"></a>

### `DEFAULT_MILITARY_DATA`

`constant` | [game/army/military/catalog.py:44](../../game/army/military/catalog.py#L44)

```python
DEFAULT_MILITARY_DATA: dict[str, Any] = load_packaged('military')
```

---

<a id="catalog"></a>

### `CATALOG`

`constant` | [game/army/military/catalog.py:883](../../game/army/military/catalog.py#L883)

```python
CATALOG: MilitaryCatalog
```

---
