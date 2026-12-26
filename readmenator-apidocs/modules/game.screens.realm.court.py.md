# `game.screens.realm.court`

> Source: [game/screens/realm/court.py:1](../../game/screens/realm/court.py#L1) | language `py` | coverage 100.0% | [API index](../index.md)

Панель Верховного Суда: статусы актов и решения суда.

Вынесена из `[`game.screens.realm.institutions`](game.screens.realm.institutions.py.md)` в миксин `[`CourtPanelMixin`](#courtpanelmixin)`:
секция показывается на вкладке Верховного Суда, выводит указы на проверке,
отменённые и действующие акты, законы и тексты судебных решений из JSON.

## Contents

- **Classes:** [`CourtPanelMixin`](#courtpanelmixin)
- **Constants:** [`COURT_TAB`](#court_tab), [`COURT_HEADER_H`](#court_header_h), [`COURT_ROW_H`](#court_row_h), [`COURT_ROW_GAP`](#court_row_gap), [`COURT_EMPTY_H`](#court_empty_h)

## Classes

<a id="courtpanelmixin"></a>

### `CourtPanelMixin`

`class` | [game/screens/realm/court.py:31](../../game/screens/realm/court.py#L31)

```python
class CourtPanelMixin
```

Subclasses: [`InstitutionsScreen`](game.screens.realm.institutions.py.md#institutionsscreen)

Секция судебного досье на вкладке Верховного Суда.

---

## Constants

<a id="court_tab"></a>

### `COURT_TAB`

`constant` | [game/screens/realm/court.py:17](../../game/screens/realm/court.py#L17)

```python
COURT_TAB = 'supreme_court'
```

---

<a id="court_header_h"></a>

### `COURT_HEADER_H`

`constant` | [game/screens/realm/court.py:18](../../game/screens/realm/court.py#L18)

```python
COURT_HEADER_H = 48
```

---

<a id="court_row_h"></a>

### `COURT_ROW_H`

`constant` | [game/screens/realm/court.py:19](../../game/screens/realm/court.py#L19)

```python
COURT_ROW_H = 64
```

---

<a id="court_row_gap"></a>

### `COURT_ROW_GAP`

`constant` | [game/screens/realm/court.py:20](../../game/screens/realm/court.py#L20)

```python
COURT_ROW_GAP = 6
```

---

<a id="court_empty_h"></a>

### `COURT_EMPTY_H`

`constant` | [game/screens/realm/court.py:21](../../game/screens/realm/court.py#L21)

```python
COURT_EMPTY_H = 40
```

---
