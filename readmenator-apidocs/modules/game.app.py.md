# `game.app`

> Source: [game/app.py:1](../../game/app.py#L1) | language `py` | coverage 100.0% | [API index](../index.md)

Точка входа приложения (совместимый фасад).

## Contents

- **Functions:** [`__getattr__`](#__getattr__)

## Functions

<a id="__getattr__"></a>

### `__getattr__`

`function` | [game/app.py:12](../../game/app.py#L12)

```python
def __getattr__(name: str)
```

Проксирует остальные атрибуты каноническому модулю.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `name` | `str` |  |  |

---
