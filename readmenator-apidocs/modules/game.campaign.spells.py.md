# `game.campaign.spells`

> Source: [game/campaign/spells.py:1](../../game/campaign/spells.py#L1) | language `py` | coverage 100.0% | [API index](../index.md)

Заклинания: категории, цена маны, длительность и эффекты.

Заклинания загружаются из ``configs/spells.json``. Каждое заклинание платное:
`[`cost`](#spell-cost)` (мана) должен быть больше нуля. Конфиг делит магию на четыре
категории, механика которых задана кодом:

* ``prayer`` (молитвы) — мгновенно накладывают бафф на державу за ману;
  бафф держится `[`duration`](#spell-duration)` ходов;
* ``ritual`` (ритуалы) — долгоиграющий бафф: пока идёт обряд, каждый ход
  списывается `[`upkeep`](#spell-upkeep)` маны, а после окончания эффект держится ещё
  `[`residual_turns`](#spell-residual_turns)` ходов;
* ``curse`` (проклятия) — мгновенно наносят выбранной державе дебафф
  (``instant``: казна, армия, стабильность);
* ``sorcery`` (ворожба) — долгоиграющий дебафф на выбранную державу с
  поддержанием маны и остаточным эффектом после окончания.

Эффекты описаны данными: баффы и дебаффы задаются ``modifiers``, мгновенные
дебаффы проклятий — ``instant``. Допустимые модификаторы игрока:
``income_multiplier``, ``mana_regen_bonus``, ``army_power_multiplier``,
`[`raid_damage_reduction`](game.campaign.state.base.py.md#gamestatebase-raid_damage_reduction)`, ``sorcery_resistance``; противника:
``income_multiplier``, ``army_multiplier``, ``stability_per_turn``.
``sorcery_resistance`` (доля 0..1) ослабляет негативные эффекты чужой
ворожбы на указанную долю. Тексты карточек, сообщений и
подписи категорий тоже берутся из JSON, поэтому новые заклинания
добавляются правкой конфига без изменения Python-кода.

## Contents

- **Classes:** [`Spell`](#spell), [`SpellCatalog`](#spellcatalog)
- **Functions:** [`category_label`](#category_label), [`category_icon`](#category_icon), [`spells_by_category`](#spells_by_category), [`spell_cost_text`](#spell_cost_text), [`spell_upkeep_text`](#spell_upkeep_text), [`spell_duration_text`](#spell_duration_text), [`spell_meta_text`](#spell_meta_text), [`active_spell_status`](#active_spell_status), [`spell_target_label`](#spell_target_label), [`set_spell_target`](#set_spell_target)
- **Constants:** [`DEFAULT_SPELLS_DATA`](#default_spells_data), [`SPELL_CATEGORY_KEYS`](#spell_category_keys), [`CATALOG`](#catalog), [`SPELLS`](#spells), [`SPELL_CATEGORY_ORDER`](#spell_category_order), [`SPELL_CATEGORIES`](#spell_categories), [`SPELL_TEXTS`](#spell_texts), [`SPELL_MESSAGES`](#spell_messages)

## Type Diagram

```mermaid
classDiagram
    direction LR
    class Spell
    Spell : str key
    Spell : str name
    Spell : str category
    Spell : int cost
    Spell : str description
    Spell : dict[str, Any] effect
    Spell : str icon
    Spell : str effect_text
    Spell : int duration
    Spell : int upkeep
    Spell : int residual_turns
    Spell : hits_enemy()
    Spell : sustained()
    class SpellCatalog
    SpellCatalog : tuple[str, ] order
    SpellCatalog : dict[str, dict[str, str]] categories
    SpellCatalog : dict[str, str] texts
    SpellCatalog : dict[str, str] messages
    SpellCatalog : dict[str, Spell] spells
```

## Call Graph

Solid arrows stay in this module, dashed arrows leave it.

```mermaid
flowchart LR
    n_game_campaign_spells_py__spell_meta_text(["spell_meta_text"])
    n_game_campaign_spells_py__spell_duration_text(["spell_duration_text"])
    n_game_campaign_spells_py__spell_cost_text(["spell_cost_text"])
    n_game_core_content_py__render["content.render"]
    n_game_campaign_spells_py__spell_upkeep_text(["spell_upkeep_text"])
    n_game_campaign_spells_py__active_spell_status(["active_spell_status"])
    n_game_campaign_spells_py__spell_target_label(["spell_target_label"])
    n_game_world_nations_py__nation_name["nations.nation_name"]
    n_game_campaign_spells_py__set_spell_target(["set_spell_target"])
    n_game_campaign_spells_py__spell_meta_text --> n_game_campaign_spells_py__spell_duration_text
    n_game_campaign_spells_py__spell_cost_text -.-> n_game_core_content_py__render
    n_game_campaign_spells_py__spell_upkeep_text -.-> n_game_core_content_py__render
    n_game_campaign_spells_py__spell_duration_text -.-> n_game_core_content_py__render
    n_game_campaign_spells_py__spell_meta_text -.-> n_game_core_content_py__render
    n_game_campaign_spells_py__active_spell_status -.-> n_game_core_content_py__render
    n_game_campaign_spells_py__spell_target_label -.-> n_game_world_nations_py__nation_name
    n_game_campaign_spells_py__set_spell_target -.-> n_game_core_content_py__render
    n_game_campaign_spells_py__set_spell_target -.-> n_game_world_nations_py__nation_name
```

## Classes

<a id="spell"></a>

### `Spell`

`class` `dataclass` | [game/campaign/spells.py:91](../../game/campaign/spells.py#L91)

Decorators: `@dataclass(frozen=True)`

```python
class Spell
```

Заклинание: категория, цена маны, длительность и нормализованный эффект.

**Attributes**

| Name | Type | Default | Description |
|---|---|---|---|
| [`key`](#spell-key) | `str` |  |  |
| [`name`](#spell-name) | `str` |  |  |
| [`category`](#spell-category) | `str` |  |  |
| [`cost`](#spell-cost) | `int` |  |  |
| [`description`](#spell-description) | `str` |  |  |
| [`effect`](#spell-effect) | `dict[str, Any]` | `field(default_factory=dict)` |  |
| [`icon`](#spell-icon) | `str` | `''` |  |
| [`effect_text`](#spell-effect_text) | `str` | `''` |  |
| [`duration`](#spell-duration) | `int` | `0` |  |
| [`upkeep`](#spell-upkeep) | `int` | `0` |  |
| [`residual_turns`](#spell-residual_turns) | `int` | `0` |  |

**Members**

| Member | Kind | Summary |
|---|---|---|
| [`hits_enemy`](#spell-hits_enemy) | property | Направлено ли заклинание на выбранную чужую державу. |
| [`sustained`](#spell-sustained) | property | Требует ли заклинание постоянной траты маны. |

<a id="spell-hits_enemy"></a>

#### `Spell.hits_enemy`

`property` | [game/campaign/spells.py:107](../../game/campaign/spells.py#L107)

Decorators: `@property`

```python
def hits_enemy(self) -> bool
```

Направлено ли заклинание на выбранную чужую державу.

**Returns:** `bool`

<a id="spell-sustained"></a>

#### `Spell.sustained`

`property` | [game/campaign/spells.py:113](../../game/campaign/spells.py#L113)

Decorators: `@property`

```python
def sustained(self) -> bool
```

Требует ли заклинание постоянной траты маны.

**Returns:** `bool`

---

<a id="spellcatalog"></a>

### `SpellCatalog`

`class` `dataclass` | [game/campaign/spells.py:120](../../game/campaign/spells.py#L120)

Decorators: `@dataclass(frozen=True)`

```python
class SpellCatalog
```

Проверенный справочник заклинаний и текстов раздела «Магия».

**Attributes**

| Name | Type | Default | Description |
|---|---|---|---|
| [`order`](#spellcatalog-order) | `tuple[str, ...]` |  |  |
| [`categories`](#spellcatalog-categories) | `dict[str, dict[str, str]]` |  |  |
| [`texts`](#spellcatalog-texts) | `dict[str, str]` |  |  |
| [`messages`](#spellcatalog-messages) | `dict[str, str]` |  |  |
| [`spells`](#spellcatalog-spells) | `dict[str, Spell]` |  |  |

---

## Functions

<a id="category_label"></a>

### `category_label`

`function` | [game/campaign/spells.py:370](../../game/campaign/spells.py#L370)

```python
def category_label(category: str) -> str
```

Подпись категории заклинаний из конфига.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `category` | `str` |  |  |

**Returns:** `str`

---

<a id="category_icon"></a>

### `category_icon`

`function` | [game/campaign/spells.py:376](../../game/campaign/spells.py#L376)

```python
def category_icon(category: str) -> str
```

Имя значка категории заклинаний из конфига.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `category` | `str` |  |  |

**Returns:** `str`

---

<a id="spells_by_category"></a>

### `spells_by_category`

`function` | [game/campaign/spells.py:382](../../game/campaign/spells.py#L382)

```python
def spells_by_category(category: str) -> list[Spell]
```

Заклинания одной категории в порядке объявления в JSON.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `category` | `str` |  |  |

**Returns:** `list[Spell]`

---

<a id="spell_cost_text"></a>

### `spell_cost_text`

`function` | [game/campaign/spells.py:388](../../game/campaign/spells.py#L388)

```python
def spell_cost_text(spell: Spell) -> str
```

Цена заклинания в мане по шаблону ``texts.cost``.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `spell` | `Spell` |  |  |

**Returns:** `str`

*Calls:* [`render`](game.core.content.py.md#render)

---

<a id="spell_upkeep_text"></a>

### `spell_upkeep_text`

`function` | [game/campaign/spells.py:394](../../game/campaign/spells.py#L394)

```python
def spell_upkeep_text(spell: Spell) -> str
```

Стоимость поддержания заклинания за ход.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `spell` | `Spell` |  |  |

**Returns:** `str`

*Calls:* [`render`](game.core.content.py.md#render)

---

<a id="spell_duration_text"></a>

### `spell_duration_text`

`function` | [game/campaign/spells.py:400](../../game/campaign/spells.py#L400)

```python
def spell_duration_text(spell: Spell) -> str
```

Краткая строка о длительности, поддержании и остаточном эффекте.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `spell` | `Spell` |  |  |

**Returns:** `str`

*Calls:* [`render`](game.core.content.py.md#render)

*Called by:* [`spell_meta_text`](#spell_meta_text)

---

<a id="spell_meta_text"></a>

### `spell_meta_text`

`function` | [game/campaign/spells.py:413](../../game/campaign/spells.py#L413)

```python
def spell_meta_text(spell: Spell, target_name: str = '') -> str
```

Строка состояния карточки: цель, длительность, поддержание, остаток.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `spell` | `Spell` |  |  |
| `target_name` | `str` | `''` |  |

**Returns:** `str`

*Calls:* [`spell_duration_text`](#spell_duration_text), [`render`](game.core.content.py.md#render)

---

<a id="active_spell_status"></a>

### `active_spell_status`

`function` | [game/campaign/spells.py:425](../../game/campaign/spells.py#L425)

```python
def active_spell_status(effect: Any) -> str
```

Текст фазы активного эффекта: действует или остаточный период.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `effect` | `Any` |  |  |

**Returns:** `str`

*Calls:* [`render`](game.core.content.py.md#render)

*Called by:* [`build_context`](game.agents.fsm.py.md#build_context)

---

<a id="spell_target_label"></a>

### `spell_target_label`

`function` | [game/campaign/spells.py:438](../../game/campaign/spells.py#L438)

```python
def spell_target_label(state: Any) -> str
```

Название выбранной державы-цели для проклятий и ворожбы.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `state` | `Any` |  |  |

**Returns:** `str`

*Calls:* [`nation_name`](game.world.nations.py.md#nation_name)

---

<a id="set_spell_target"></a>

### `set_spell_target`

`function` | [game/campaign/spells.py:444](../../game/campaign/spells.py#L444)

```python
def set_spell_target(state: Any, key: str) -> tuple[bool, str]
```

Выбирает державу-цель для проклятий и ворожбы.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `state` | `Any` |  |  |
| `key` | `str` |  |  |

**Returns:** `tuple[bool, str]`

*Calls:* [`render`](game.core.content.py.md#render), [`nation_name`](game.world.nations.py.md#nation_name)

---

## Constants

<a id="default_spells_data"></a>

### `DEFAULT_SPELLS_DATA`

`constant` | [game/campaign/spells.py:45](../../game/campaign/spells.py#L45)

```python
DEFAULT_SPELLS_DATA: dict[str, Any] = load_packaged('spells')
```

---

<a id="spell_category_keys"></a>

### `SPELL_CATEGORY_KEYS`

`constant` | [game/campaign/spells.py:47](../../game/campaign/spells.py#L47)

```python
SPELL_CATEGORY_KEYS: tuple[str, ...] = ('prayer', 'ritual', 'curse', 'sorcery')
```

---

<a id="catalog"></a>

### `CATALOG`

`constant` | [game/campaign/spells.py:357](../../game/campaign/spells.py#L357)

```python
CATALOG: SpellCatalog
```

---

<a id="spells"></a>

### `SPELLS`

`constant` | [game/campaign/spells.py:363](../../game/campaign/spells.py#L363)

```python
SPELLS: dict[str, Spell] = CATALOG.spells
```

---

<a id="spell_category_order"></a>

### `SPELL_CATEGORY_ORDER`

`constant` | [game/campaign/spells.py:364](../../game/campaign/spells.py#L364)

```python
SPELL_CATEGORY_ORDER: tuple[str, ...] = CATALOG.order
```

---

<a id="spell_categories"></a>

### `SPELL_CATEGORIES`

`constant` | [game/campaign/spells.py:365](../../game/campaign/spells.py#L365)

```python
SPELL_CATEGORIES: dict[str, dict[str, str]] = CATALOG.categories
```

---

<a id="spell_texts"></a>

### `SPELL_TEXTS`

`constant` | [game/campaign/spells.py:366](../../game/campaign/spells.py#L366)

```python
SPELL_TEXTS: dict[str, str] = CATALOG.texts
```

---

<a id="spell_messages"></a>

### `SPELL_MESSAGES`

`constant` | [game/campaign/spells.py:367](../../game/campaign/spells.py#L367)

```python
SPELL_MESSAGES: dict[str, str] = CATALOG.messages
```

---
