# `game.core.validation`

> Source: [game/core/validation.py:1](../../game/core/validation.py#L1) | language `py` | coverage 100.0% | [API index](../index.md)

Общие проверки значений из JSON-конфигов и сохранений.

Раньше каждый модуль держал собственный набор функций вида ``_number`` /
``_require_int``. Из-за этого часть полей вообще не проверялась, и
некорректный конфиг мог пройти парсер, а затем уронить игру при импорте
или во время хода. Здесь собраны единые правила: числа конечные, целые —
целые, строки непустые, объекты и списки нужной формы.

Функции бросают ``ValueError`` с уже готовым контекстом ``where`` — вызывающий
модуль добавляет к нему свой префикс и превращает ошибку в фоллбек.

## Contents

- **Functions:** [`number`](#number), [`integer`](#integer), [`boolean`](#boolean), [`text`](#text), [`mapping`](#mapping), [`sequence`](#sequence), [`string_sequence`](#string_sequence), [`require_keys`](#require_keys), [`require_string_values`](#require_string_values)

## Call Graph

Solid arrows stay in this module, dashed arrows leave it.

```mermaid
flowchart LR
    n_game_core_validation_py__string_sequence(["string_sequence"])
    n_game_core_validation_py__sequence(["sequence"])
    n_game_core_validation_py__text(["text"])
    n_game_core_validation_py__require_string_values(["require_string_values"])
    n_game_core_validation_py__string_sequence --> n_game_core_validation_py__sequence
    n_game_core_validation_py__string_sequence --> n_game_core_validation_py__text
    n_game_core_validation_py__require_string_values --> n_game_core_validation_py__text
```

## Functions

<a id="number"></a>

### `number`

`function` | [game/core/validation.py:20](../../game/core/validation.py#L20)

```python
def number(value: Any, where: str, *, minimum: float | None = None, maximum: float | None = None) -> float
```

Проверяет конечное число и возвращает ``float``.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `value` | `Any` |  |  |
| `where` | `str` |  |  |
| `minimum` | `float \| None` | `None` |  |
| `maximum` | `float \| None` | `None` |  |

**Returns:** `float`

**Raises**

- `ValueError`: (raised in the body, not documented)

*Called by:* [`parse_coup`](game.politics.factions.catalog.py.md#parse_coup), [`parse_factions`](game.politics.factions.catalog.py.md#parse_factions), [`validate_coup_state`](game.politics.factions.coup.py.md#validate_coup_state), [`parse_effect_strength`](game.politics.laws.consequences.py.md#parse_effect_strength), [`parse_one_time_effects`](game.politics.laws.consequences.py.md#parse_one_time_effects), [`DemographyState.from_dict`](game.society.demography_core.py.md#demographystate-from_dict)

---

<a id="integer"></a>

### `integer`

`function` | [game/core/validation.py:41](../../game/core/validation.py#L41)

```python
def integer(value: Any, where: str, *, minimum: int | None = None, maximum: int | None = None) -> int
```

Проверяет целое число (``bool`` целым не считается).

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `value` | `Any` |  |  |
| `where` | `str` |  |  |
| `minimum` | `int \| None` | `None` |  |
| `maximum` | `int \| None` | `None` |  |

**Returns:** `int`

**Raises**

- `ValueError`: (raised in the body, not documented)

*Called by:* [`Formation.from_dict`](game.army.military.models.py.md#formation-from_dict), [`UnitInstance.from_dict`](game.army.military.models.py.md#unitinstance-from_dict), [`validate_state_data`](game.army.military.operations.py.md#validate_state_data), [`ActiveLaw.from_dict`](game.politics.laws.catalog.py.md#activelaw-from_dict), [`LawBill.from_dict`](game.politics.laws.catalog.py.md#lawbill-from_dict), [`DemographyState.from_dict`](game.society.demography_core.py.md#demographystate-from_dict)

---

<a id="boolean"></a>

### `boolean`

`function` | [game/core/validation.py:59](../../game/core/validation.py#L59)

```python
def boolean(value: Any, where: str) -> bool
```

Проверяет строго логическое значение (``0``/``1`` не подходят).

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `value` | `Any` |  |  |
| `where` | `str` |  |  |

**Returns:** `bool`

**Raises**

- `ValueError`: (raised in the body, not documented)

*Called by:* [`validate_state_data`](game.army.military.operations.py.md#validate_state_data)

---

<a id="text"></a>

### `text`

`function` | [game/core/validation.py:67](../../game/core/validation.py#L67)

```python
def text(value: Any, where: str, *, allow_empty: bool = False) -> str
```

Проверяет строку; по умолчанию требует непробельное содержимое.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `value` | `Any` |  |  |
| `where` | `str` |  |  |
| `allow_empty` | `bool` | `False` |  |

**Returns:** `str`

**Raises**

- `ValueError`: (raised in the body, not documented)

*Called by:* [`Formation.from_dict`](game.army.military.models.py.md#formation-from_dict), [`UnitInstance.from_dict`](game.army.military.models.py.md#unitinstance-from_dict), [`require_string_values`](#require_string_values), [`string_sequence`](#string_sequence), [`parse_factions`](game.politics.factions.catalog.py.md#parse_factions), [`validate_coup_state`](game.politics.factions.coup.py.md#validate_coup_state), [`ActiveLaw.from_dict`](game.politics.laws.catalog.py.md#activelaw-from_dict), [`LawBill.from_dict`](game.politics.laws.catalog.py.md#lawbill-from_dict), [`parse_effect_strength`](game.politics.laws.consequences.py.md#parse_effect_strength)

---

<a id="mapping"></a>

### `mapping`

`function` | [game/core/validation.py:77](../../game/core/validation.py#L77)

```python
def mapping(value: Any, where: str, *, non_empty: bool = True) -> dict[str, Any]
```

Проверяет JSON-объект и при необходимости его непустоту.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `value` | `Any` |  |  |
| `where` | `str` |  |  |
| `non_empty` | `bool` | `True` |  |

**Returns:** `dict[str, Any]`

**Raises**

- `ValueError`: (raised in the body, not documented)

*Called by:* [`validate_state_data`](game.army.military.operations.py.md#validate_state_data), [`parse_coup`](game.politics.factions.catalog.py.md#parse_coup), [`parse_factions`](game.politics.factions.catalog.py.md#parse_factions), [`validate_coup_state`](game.politics.factions.coup.py.md#validate_coup_state), [`parse_effect_strength`](game.politics.laws.consequences.py.md#parse_effect_strength), [`parse_one_time_effects`](game.politics.laws.consequences.py.md#parse_one_time_effects), [`DemographyState.from_dict`](game.society.demography_core.py.md#demographystate-from_dict)

---

<a id="sequence"></a>

### `sequence`

`function` | [game/core/validation.py:87](../../game/core/validation.py#L87)

```python
def sequence(value: Any, where: str, *, non_empty: bool = True) -> list[Any]
```

Проверяет JSON-массив и при необходимости его непустоту.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `value` | `Any` |  |  |
| `where` | `str` |  |  |
| `non_empty` | `bool` | `True` |  |

**Returns:** `list[Any]`

**Raises**

- `ValueError`: (raised in the body, not documented)

*Called by:* [`Formation.from_dict`](game.army.military.models.py.md#formation-from_dict), [`validate_state_data`](game.army.military.operations.py.md#validate_state_data), [`string_sequence`](#string_sequence), [`parse_factions`](game.politics.factions.catalog.py.md#parse_factions), [`parse_active_laws`](game.politics.laws.state.py.md#parse_active_laws), [`parse_law_bills`](game.politics.laws.state.py.md#parse_law_bills)

---

<a id="string_sequence"></a>

### `string_sequence`

`function` | [game/core/validation.py:97](../../game/core/validation.py#L97)

```python
def string_sequence(value: Any, where: str, *, non_empty: bool = True) -> list[str]
```

Проверяет массив непустых строк и возвращает его копию.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `value` | `Any` |  |  |
| `where` | `str` |  |  |
| `non_empty` | `bool` | `True` |  |

**Returns:** `list[str]`

*Calls:* [`sequence`](#sequence), [`text`](#text)

*Called by:* [`parse_factions`](game.politics.factions.catalog.py.md#parse_factions)

---

<a id="require_keys"></a>

### `require_keys`

`function` | [game/core/validation.py:106](../../game/core/validation.py#L106)

```python
def require_keys(data: Mapping[str, Any], keys: Iterable[str], where: str) -> None
```

Проверяет наличие всех обязательных ключей.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `data` | `Mapping[str, Any]` |  |  |
| `keys` | `Iterable[str]` |  |  |
| `where` | `str` |  |  |

**Raises**

- `ValueError`: (raised in the body, not documented)

*Called by:* [`Formation.from_dict`](game.army.military.models.py.md#formation-from_dict), [`UnitInstance.from_dict`](game.army.military.models.py.md#unitinstance-from_dict), [`validate_state_data`](game.army.military.operations.py.md#validate_state_data), [`parse_coup`](game.politics.factions.catalog.py.md#parse_coup), [`parse_factions`](game.politics.factions.catalog.py.md#parse_factions), [`ActiveLaw.from_dict`](game.politics.laws.catalog.py.md#activelaw-from_dict), [`LawBill.from_dict`](game.politics.laws.catalog.py.md#lawbill-from_dict), [`parse_effect_strength`](game.politics.laws.consequences.py.md#parse_effect_strength), [`DemographyState.from_dict`](game.society.demography_core.py.md#demographystate-from_dict)

---

<a id="require_string_values"></a>

### `require_string_values`

`function` | [game/core/validation.py:118](../../game/core/validation.py#L118)

```python
def require_string_values(data: Mapping[str, Any], where: str, *, allow_empty: bool = False) -> None
```

Проверяет, что все значения объекта — строки.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `data` | `Mapping[str, Any]` |  |  |
| `where` | `str` |  |  |
| `allow_empty` | `bool` | `False` |  |

*Calls:* [`text`](#text)

---
