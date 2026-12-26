# `game`

> Source: [game/__init__.py:1](../../game/__init__.py#L1) | language `py` | coverage 100.0% | [API index](../index.md)

Пакет игры: состояние, интерфейс, экраны.

Реализация разложена по подпакетам (core, world, campaign, army, politics,
agents, mapping, presentation, screens). Старые пути импорта вроде
``game.state``, ``game.units`` или ``game.assets`` сохранены как ленивые
псевдонимы: они подгружают канонический модуль при первом обращении и не
импортируют pygame и экраны при простом ``import game``.

## Contents

- **Functions:** [`register_aliases`](#register_aliases)

## Functions

<a id="register_aliases"></a>

### `register_aliases`

`function` | [game/__init__.py:82](../../game/__init__.py#L82)

```python
def register_aliases(prefix: str, aliases: Mapping[str, str]) -> None
```

Устанавливает ленивые псевдонимы модулей для пакета ``prefix``.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `prefix` | `str` |  |  |
| `aliases` | `Mapping[str, str]` |  |  |

---
