# `game.politics.laws.state`

> Source: [game/politics/laws/state.py:1](../../game/politics/laws/state.py#L1) | language `py` | coverage 100.0% | [API index](../index.md)

Нормализация и строгая проверка состояния законов для сохранений.

Функции работают со списками `[`ActiveLaw`](game.politics.laws.catalog.py.md#activelaw)` и `[`LawBill`](game.politics.laws.catalog.py.md#lawbill)` из состояния
партии: ``normalize_*`` безопасно чистят значения в памяти, а ``parse_*``
строго проверяют JSON сейва и бросают ``ValueError`` при повреждении.
Модуль не зависит от pygame.

## Contents

- **Functions:** [`active_conflict_law`](#active_conflict_law), [`pending_conflict_law`](#pending_conflict_law), [`missing_required_law`](#missing_required_law), [`active_dependent_law`](#active_dependent_law), [`active_complement_law`](#active_complement_law), [`normalize_active_laws`](#normalize_active_laws), [`normalize_law_bills`](#normalize_law_bills), [`parse_active_laws`](#parse_active_laws), [`parse_law_bills`](#parse_law_bills), [`normalize_laws_state`](#normalize_laws_state), [`advance_active_laws`](#advance_active_laws), [`initial_laws_state`](#initial_laws_state)

## Call Graph

Solid arrows stay in this module, dashed arrows leave it.

```mermaid
flowchart LR
    n_game_politics_laws_state_py__normalize_active_laws(["normalize_active_laws"])
    n_game_politics_laws_state_py__active_conflict_law(["active_conflict_law"])
    n_game_politics_laws_state_py__normalize_law_bills(["normalize_law_bills"])
    n_game_politics_laws_state_py__active_dependent_law(["active_dependent_law"])
    n_game_politics_laws_state_py__missing_required_law(["missing_required_law"])
    n_game_politics_laws_state_py__pending_conflict_law(["pending_conflict_law"])
    n_game_politics_laws_state_py__normalize_laws_state(["normalize_laws_state"])
    n_game_politics_laws_state_py__parse_active_laws(["parse_active_laws"])
    n_game_core_validation_py__sequence["validation.sequence"]
    n_game_politics_laws_catalog_py__ActiveLaw_from_dict["catalog.ActiveLaw.from_dict"]
    n_game_politics_laws_state_py__parse_law_bills(["parse_law_bills"])
    n_game_politics_laws_catalog_py__LawBill_from_dict["catalog.LawBill.from_dict"]
    n_game_politics_laws_state_py__initial_laws_state(["initial_laws_state"])
    n_game_politics_laws_catalog_py__ActiveLaw["catalog.ActiveLaw"]
    n_game_politics_laws_state_py__normalize_active_laws --> n_game_politics_laws_state_py__active_conflict_law
    n_game_politics_laws_state_py__normalize_law_bills --> n_game_politics_laws_state_py__active_conflict_law
    n_game_politics_laws_state_py__normalize_law_bills --> n_game_politics_laws_state_py__active_dependent_law
    n_game_politics_laws_state_py__normalize_law_bills --> n_game_politics_laws_state_py__missing_required_law
    n_game_politics_laws_state_py__normalize_law_bills --> n_game_politics_laws_state_py__normalize_active_laws
    n_game_politics_laws_state_py__normalize_law_bills --> n_game_politics_laws_state_py__pending_conflict_law
    n_game_politics_laws_state_py__normalize_laws_state --> n_game_politics_laws_state_py__normalize_active_laws
    n_game_politics_laws_state_py__normalize_laws_state --> n_game_politics_laws_state_py__normalize_law_bills
    n_game_politics_laws_state_py__parse_active_laws -.-> n_game_core_validation_py__sequence
    n_game_politics_laws_state_py__parse_active_laws -.-> n_game_politics_laws_catalog_py__ActiveLaw_from_dict
    n_game_politics_laws_state_py__parse_law_bills -.-> n_game_core_validation_py__sequence
    n_game_politics_laws_state_py__parse_law_bills -.-> n_game_politics_laws_catalog_py__LawBill_from_dict
    n_game_politics_laws_state_py__initial_laws_state -.-> n_game_politics_laws_catalog_py__ActiveLaw
```

## Functions

<a id="active_conflict_law"></a>

### `active_conflict_law`

`function` | [game/politics/laws/state.py:55](../../game/politics/laws/state.py#L55)

```python
def active_conflict_law(law_key: str, active_laws: Any) -> LawDefinition | None
```

Действующий закон, взаимоисключающий указанный закон.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `law_key` | `str` |  |  |
| `active_laws` | `Any` |  |  |

**Returns:** `LawDefinition | None`

*Called by:* [`normalize_active_laws`](#normalize_active_laws), [`normalize_law_bills`](#normalize_law_bills)

---

<a id="pending_conflict_law"></a>

### `pending_conflict_law`

`function` | [game/politics/laws/state.py:77](../../game/politics/laws/state.py#L77)

```python
def pending_conflict_law(law_key: str, law_bills: Any) -> LawDefinition | None
```

Законопроект о принятии закона, конфликтующий с указанным.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `law_key` | `str` |  |  |
| `law_bills` | `Any` |  |  |

**Returns:** `LawDefinition | None`

*Called by:* [`normalize_law_bills`](#normalize_law_bills)

---

<a id="missing_required_law"></a>

### `missing_required_law`

`function` | [game/politics/laws/state.py:100](../../game/politics/laws/state.py#L100)

```python
def missing_required_law(law_key: str, active_laws: Any) -> LawDefinition | None
```

Первый требуемый закон, которого нет среди действующих.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `law_key` | `str` |  |  |
| `active_laws` | `Any` |  |  |

**Returns:** `LawDefinition | None`

*Called by:* [`normalize_law_bills`](#normalize_law_bills)

---

<a id="active_dependent_law"></a>

### `active_dependent_law`

`function` | [game/politics/laws/state.py:115](../../game/politics/laws/state.py#L115)

```python
def active_dependent_law(law_key: str, active_laws: Any) -> LawDefinition | None
```

Действующий закон, который требует указанный закон.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `law_key` | `str` |  |  |
| `active_laws` | `Any` |  |  |

**Returns:** `LawDefinition | None`

*Called by:* [`normalize_law_bills`](#normalize_law_bills)

---

<a id="active_complement_law"></a>

### `active_complement_law`

`function` | [game/politics/laws/state.py:130](../../game/politics/laws/state.py#L130)

```python
def active_complement_law(law_key: str, active_laws: Any) -> LawDefinition | None
```

Действующий закон, дополняющий указанный (в порядке JSON).

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `law_key` | `str` |  |  |
| `active_laws` | `Any` |  |  |

**Returns:** `LawDefinition | None`

---

<a id="normalize_active_laws"></a>

### `normalize_active_laws`

`function` | [game/politics/laws/state.py:148](../../game/politics/laws/state.py#L148)

```python
def normalize_active_laws(raw: Any) -> list[ActiveLaw]
```

Оставляет совместимые действующие законы без повторов по порядку.

Конфликтующие и лишившиеся требуемого закона записи отбрасываются:
так старые сохранения автоматически приводятся к допустимому набору.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `raw` | `Any` |  |  |

**Returns:** `list[ActiveLaw]`

*Calls:* [`active_conflict_law`](#active_conflict_law)

*Called by:* [`normalize_law_bills`](#normalize_law_bills), [`normalize_laws_state`](#normalize_laws_state)

---

<a id="normalize_law_bills"></a>

### `normalize_law_bills`

`function` | [game/politics/laws/state.py:181](../../game/politics/laws/state.py#L181)

```python
def normalize_law_bills(raw: Any, active_laws: list[ActiveLaw] | tuple[ActiveLaw, ...] | None = None) -> list[LawBill]
```

Оставляет корректные законопроекты, согласованные с законами.

Несовместимые с действующими законами, недостающие по требованиям и
взаимно конфликтующие законопроекты отбрасываются, как и отмены законов,
на которых держатся другие действующие законы.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `raw` | `Any` |  |  |
| `active_laws` | `list[ActiveLaw] \| tuple[ActiveLaw, ...] \| None` | `None` |  |

**Returns:** `list[LawBill]`

*Calls:* [`active_conflict_law`](#active_conflict_law), [`active_dependent_law`](#active_dependent_law), [`missing_required_law`](#missing_required_law), [`normalize_active_laws`](#normalize_active_laws), [`pending_conflict_law`](#pending_conflict_law)

*Called by:* [`normalize_laws_state`](#normalize_laws_state)

---

<a id="parse_active_laws"></a>

### `parse_active_laws`

`function` | [game/politics/laws/state.py:224](../../game/politics/laws/state.py#L224)

```python
def parse_active_laws(raw: Any, turn: int) -> list[ActiveLaw]
```

Строго разбирает `[`active_laws`](game.campaign.state.base.py.md#gamestatebase-active_laws)` из сохранения.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `raw` | `Any` |  |  |
| `turn` | `int` |  |  |

**Returns:** `list[ActiveLaw]`

**Raises**

- `ValueError`: (raised in the body, not documented)

*Calls:* [`sequence`](game.core.validation.py.md#sequence), [`ActiveLaw.from_dict`](game.politics.laws.catalog.py.md#activelaw-from_dict)

---

<a id="parse_law_bills"></a>

### `parse_law_bills`

`function` | [game/politics/laws/state.py:279](../../game/politics/laws/state.py#L279)

```python
def parse_law_bills(raw: Any, active_laws: list[ActiveLaw], turn: int, *, legacy_active: Any = ()) -> list[LawBill]
```

Строго разбирает `[`law_bills`](game.campaign.state.base.py.md#gamestatebase-law_bills)` из сохранения.

``legacy_active`` перечисляет законы, отброшенные при миграции старого
набора как несовместимые: законопроекты о них разбираются структурно и
затем отфильтровываются `[`normalize_law_bills`](#normalize_law_bills)`.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `raw` | `Any` |  |  |
| `active_laws` | `list[ActiveLaw]` |  |  |
| `turn` | `int` |  |  |
| `legacy_active` | `Any` | `()` |  |

**Returns:** `list[LawBill]`

**Raises**

- `ValueError`: (raised in the body, not documented)

*Calls:* [`sequence`](game.core.validation.py.md#sequence), [`LawBill.from_dict`](game.politics.laws.catalog.py.md#lawbill-from_dict)

---

<a id="normalize_laws_state"></a>

### `normalize_laws_state`

`function` | [game/politics/laws/state.py:340](../../game/politics/laws/state.py#L340)

```python
def normalize_laws_state(active_laws: Any, law_bills: Any) -> tuple[list[ActiveLaw], list[LawBill]]
```

Нормализует оба списка состояния законов согласованно.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `active_laws` | `Any` |  |  |
| `law_bills` | `Any` |  |  |

**Returns:** `tuple[list[ActiveLaw], list[LawBill]]`

*Calls:* [`normalize_active_laws`](#normalize_active_laws), [`normalize_law_bills`](#normalize_law_bills)

---

<a id="advance_active_laws"></a>

### `advance_active_laws`

`function` | [game/politics/laws/state.py:350](../../game/politics/laws/state.py#L350)

```python
def advance_active_laws(active_laws: list[ActiveLaw]) -> None
```

Увеличивает прогресс силы всех действующих законов на ход.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `active_laws` | `list[ActiveLaw]` |  |  |

---

<a id="initial_laws_state"></a>

### `initial_laws_state`

`function` | [game/politics/laws/state.py:358](../../game/politics/laws/state.py#L358)

```python
def initial_laws_state(turn: int = 1) -> tuple[list[ActiveLaw], list[LawBill]]
```

Стартовые списки для новой партии и старых сохранений.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `turn` | `int` | `1` |  |

**Returns:** `tuple[list[ActiveLaw], list[LawBill]]`

*Calls:* [`ActiveLaw`](game.politics.laws.catalog.py.md#activelaw)

---
