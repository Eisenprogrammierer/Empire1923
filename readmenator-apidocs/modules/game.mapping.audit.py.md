# `game.mapping.audit`

> Source: [game/mapping/audit.py:1](../../game/mapping/audit.py#L1) | language `py` | coverage 100.0% | [API index](../index.md)

Диагностика геометрии карты для ручной правки конфигов.

Запуск из корня проекта::

    python -m game.map_audit

Проверяются синхронность JSON-конфигов и встроенных снимков, положение
столиц, центров провинций и поселений относительно суши и регионов,
а также минимальные расстояния между поселениями.

## Contents

- **Classes:** [`MapIssue`](#mapissue), [`MapAudit`](#mapaudit)
- **Functions:** [`main`](#main)

## Type Diagram

```mermaid
classDiagram
    direction LR
    class MapIssue
    MapIssue : str severity
    MapIssue : str kind
    MapIssue : str message
    MapIssue : __str__()
    class MapAudit
    MapAudit : __init__()
    MapAudit : run()
```

## Call Graph

Solid arrows stay in this module, dashed arrows leave it.

```mermaid
flowchart LR
    n_game_mapping_audit_py__main(["main"])
    n_game_mapping_audit_py__MapAudit___init__(["MapAudit.__init__"])
    n_game_mapping_audit_py__MapAudit_run(["MapAudit.run"])
    n_game_mapping_audit_py__main --> n_game_mapping_audit_py__MapAudit___init__
    n_game_mapping_audit_py__main --> n_game_mapping_audit_py__MapAudit_run
```

## Classes

<a id="mapissue"></a>

### `MapIssue`

`class` `dataclass` | [game/mapping/audit.py:36](../../game/mapping/audit.py#L36)

Decorators: `@dataclass(frozen=True)`

```python
class MapIssue
```

Одна находка диагностики карты.

**Attributes**

| Name | Type | Default | Description |
|---|---|---|---|
| [`severity`](#mapissue-severity) | `str` |  |  |
| [`kind`](#mapissue-kind) | `str` |  |  |
| [`message`](#mapissue-message) | `str` |  |  |

**Members**

| Member | Kind | Summary |
|---|---|---|
| [`__str__`](#mapissue-__str__) | method | Строка отчёта в формате ``[severity] kind: message``. |

<a id="mapissue-__str__"></a>

#### `MapIssue.__str__`

`method` | [game/mapping/audit.py:43](../../game/mapping/audit.py#L43)

```python
def __str__(self) -> str
```

Строка отчёта в формате ``[severity] kind: message``.

**Returns:** `str`

---

<a id="mapaudit"></a>

### `MapAudit`

`class` | [game/mapping/audit.py:49](../../game/mapping/audit.py#L49)

```python
class MapAudit
```

Проверяет канон карты и подсказывает, что именно поправить.

**Members**

| Member | Kind | Summary |
|---|---|---|
| [`__init__`](#mapaudit-__init__) | constructor | Готовит эталонную карту и порог предупреждения о тесноте поселений. |
| [`run`](#mapaudit-run) | method | Возвращает список ошибок и предупреждений. |

<a id="mapaudit-__init__"></a>

#### `MapAudit.__init__`

`constructor` | [game/mapping/audit.py:52](../../game/mapping/audit.py#L52)

```python
def __init__(self, *, min_settlement_distance: float = 6.0) -> None
```

Готовит эталонную карту и порог предупреждения о тесноте поселений.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `min_settlement_distance` | `float` | `6.0` |  |

*Called by:* [`main`](#main)

<a id="mapaudit-run"></a>

#### `MapAudit.run`

`method` | [game/mapping/audit.py:62](../../game/mapping/audit.py#L62)

```python
def run(self) -> list[MapIssue]
```

Возвращает список ошибок и предупреждений.

**Returns:** `list[MapIssue]`

*Called by:* [`main`](#main)

---

## Functions

<a id="main"></a>

### `main`

`function` | [game/mapping/audit.py:212](../../game/mapping/audit.py#L212)

```python
def main() -> int
```

Печатает отчёт и возвращает код выхода.

**Returns:** `int`

*Calls:* [`MapAudit.__init__`](#mapaudit-__init__), [`MapAudit.run`](#mapaudit-run)

---
