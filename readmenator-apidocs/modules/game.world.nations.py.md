# `game.world.nations`

> Source: [game/world/nations.py:1](../../game/world/nations.py#L1) | language `py` | coverage 100.0% | [API index](../index.md)

Справочник держав мира: правители, описания и черты ИИ.

Данные загружаются из ``configs/nations.json``; если файла нет или он
повреждён, используются встроенные плейсхолдеры. Модуль не импортирует
pygame и не зависит от состояния партии.

## Contents

- **Classes:** [`Ruler`](#ruler), [`AiProfile`](#aiprofile), [`Nation`](#nation)
- **Functions:** [`normalize_owner`](#normalize_owner), [`nation_for`](#nation_for), [`nation_name`](#nation_name), [`nation_color`](#nation_color), [`relation_label`](#relation_label)
- **Constants:** [`DEFAULT_NATIONS_DATA`](#default_nations_data), [`DEFAULT_NATIONS`](#default_nations), [`DEFAULT_RELATION_BANDS`](#default_relation_bands), [`FOREIGN_NATION_KEYS`](#foreign_nation_keys), [`NATION_LABELS`](#nation_labels), [`NATION_COLORS`](#nation_colors)

## Type Diagram

```mermaid
classDiagram
    direction LR
    class Ruler
    Ruler : str name
    Ruler : str title
    Ruler : str description
    Ruler : display()
    class AiProfile
    AiProfile : float aggression
    AiProfile : float economy
    AiProfile : float military
    AiProfile : float caution
    AiProfile : float starting_money
    AiProfile : int starting_army
    AiProfile : int starting_relation
    class Nation
    Nation : str key
    Nation : str name
    Nation : str short
    Nation : tuple[int, int, int] color
    Nation : Ruler ruler
    Nation : str description
    Nation : str agenda
    Nation : str capital
    Nation : AiProfile profile
    Nation : str coat
    Nation : str icon
    Nation : str sprite
    Nation : is_player()
```

## Classes

<a id="ruler"></a>

### `Ruler`

`class` `dataclass` | [game/world/nations.py:25](../../game/world/nations.py#L25)

Decorators: `@dataclass(frozen=True)`

```python
class Ruler
```

Правитель державы: имя, титул и короткая характеристика.

**Attributes**

| Name | Type | Default | Description |
|---|---|---|---|
| [`name`](#ruler-name) | `str` |  |  |
| [`title`](#ruler-title) | `str` |  |  |
| [`description`](#ruler-description) | `str` |  |  |

**Members**

| Member | Kind | Summary |
|---|---|---|
| [`display`](#ruler-display) | property | Титул и имя одной строкой. |

<a id="ruler-display"></a>

#### `Ruler.display`

`property` | [game/world/nations.py:33](../../game/world/nations.py#L33)

Decorators: `@property`

```python
def display(self) -> str
```

Титул и имя одной строкой.

**Returns:** `str`

---

<a id="aiprofile"></a>

### `AiProfile`

`class` `dataclass` | [game/world/nations.py:40](../../game/world/nations.py#L40)

Decorators: `@dataclass(frozen=True)`

```python
class AiProfile
```

Веса примитивного UtilityAI и стартовые ресурсы соседа.

**Attributes**

| Name | Type | Default | Description |
|---|---|---|---|
| [`aggression`](#aiprofile-aggression) | `float` |  |  |
| [`economy`](#aiprofile-economy) | `float` |  |  |
| [`military`](#aiprofile-military) | `float` |  |  |
| [`caution`](#aiprofile-caution) | `float` |  |  |
| [`starting_money`](#aiprofile-starting_money) | `float` |  |  |
| [`starting_army`](#aiprofile-starting_army) | `int` |  |  |
| [`starting_relation`](#aiprofile-starting_relation) | `int` |  |  |

---

<a id="nation"></a>

### `Nation`

`class` `dataclass` | [game/world/nations.py:53](../../game/world/nations.py#L53)

Decorators: `@dataclass(frozen=True)`

```python
class Nation
```

Статическое описание державы из ``nations.json``.

**Attributes**

| Name | Type | Default | Description |
|---|---|---|---|
| [`key`](#nation-key) | `str` |  |  |
| [`name`](#nation-name) | `str` |  |  |
| [`short`](#nation-short) | `str` |  |  |
| [`color`](#nation-color) | `tuple[int, int, int]` |  |  |
| [`ruler`](#nation-ruler) | `Ruler` |  |  |
| [`description`](#nation-description) | `str` |  |  |
| [`agenda`](#nation-agenda) | `str` |  |  |
| [`capital`](#nation-capital) | `str` |  |  |
| [`profile`](#nation-profile) | `AiProfile` |  |  |
| [`coat`](#nation-coat) | `str` | `''` |  |
| [`icon`](#nation-icon) | `str` | `''` |  |
| [`sprite`](#nation-sprite) | `str` | `''` |  |

**Members**

| Member | Kind | Summary |
|---|---|---|
| [`is_player`](#nation-is_player) | property | Управляется ли держава игроком. |

<a id="nation-is_player"></a>

#### `Nation.is_player`

`property` | [game/world/nations.py:70](../../game/world/nations.py#L70)

Decorators: `@property`

```python
def is_player(self) -> bool
```

Управляется ли держава игроком.

**Returns:** `bool`

---

## Functions

<a id="normalize_owner"></a>

### `normalize_owner`

`function` | [game/world/nations.py:247](../../game/world/nations.py#L247)

```python
def normalize_owner(owner: str) -> str
```

Приводит старые ключи владельцев к новым ключам держав.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `owner` | `str` |  |  |

**Returns:** `str`

*Called by:* [`Province.from_dict`](game.campaign.state.models.py.md#province-from_dict)

---

<a id="nation_for"></a>

### `nation_for`

`function` | [game/world/nations.py:253](../../game/world/nations.py#L253)

```python
def nation_for(key: str) -> Nation | None
```

Держава по ключу или ``None``.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `key` | `str` |  |  |

**Returns:** `Nation | None`

---

<a id="nation_name"></a>

### `nation_name`

`function` | [game/world/nations.py:259](../../game/world/nations.py#L259)

```python
def nation_name(key: str) -> str
```

Название державы или безопасная заглушка.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `key` | `str` |  |  |

**Returns:** `str`

*Called by:* [`build_context`](game.agents.fsm.py.md#build_context), [`set_spell_target`](game.campaign.spells.py.md#set_spell_target), [`spell_target_label`](game.campaign.spells.py.md#spell_target_label), [`Province.owner_label`](game.campaign.state.models.py.md#province-owner_label)

---

<a id="nation_color"></a>

### `nation_color`

`function` | [game/world/nations.py:266](../../game/world/nations.py#L266)

```python
def nation_color(key: str) -> tuple[int, int, int]
```

Цвет державы или нейтральный цвет для неизвестного ключа.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `key` | `str` |  |  |

**Returns:** `tuple[int, int, int]`

---

<a id="relation_label"></a>

### `relation_label`

`function` | [game/world/nations.py:273](../../game/world/nations.py#L273)

```python
def relation_label(value: int) -> str
```

Словесная оценка отношения соседа к игроку.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `value` | `int` |  |  |

**Returns:** `str`

---

## Constants

<a id="default_nations_data"></a>

### `DEFAULT_NATIONS_DATA`

`constant` | [game/world/nations.py:82](../../game/world/nations.py#L82)

```python
DEFAULT_NATIONS_DATA: dict[str, Any] = load_packaged('nations')
```

---

<a id="default_nations"></a>

### `DEFAULT_NATIONS`

`constant` | [game/world/nations.py:85](../../game/world/nations.py#L85)

```python
DEFAULT_NATIONS: dict[str, Nation]
```

---

<a id="default_relation_bands"></a>

### `DEFAULT_RELATION_BANDS`

`constant` | [game/world/nations.py:115](../../game/world/nations.py#L115)

```python
DEFAULT_RELATION_BANDS: tuple[tuple[int, str], ...]
```

---

<a id="foreign_nation_keys"></a>

### `FOREIGN_NATION_KEYS`

`constant` | [game/world/nations.py:240](../../game/world/nations.py#L240)

```python
FOREIGN_NATION_KEYS = tuple((key for key in NATION_ORDER if key != 'player'))
```

---

<a id="nation_labels"></a>

### `NATION_LABELS`

`constant` | [game/world/nations.py:243](../../game/world/nations.py#L243)

```python
NATION_LABELS = {key: nation.name for key, nation in NATIONS.items()}
```

---

<a id="nation_colors"></a>

### `NATION_COLORS`

`constant` | [game/world/nations.py:244](../../game/world/nations.py#L244)

```python
NATION_COLORS = {key: nation.color for key, nation in NATIONS.items()}
```

---
