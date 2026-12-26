# `game.society.demography`

> Source: [game/society/demography.py:1](../../game/society/demography.py#L1) | language `py` | coverage 100.0% | [API index](../index.md)

Примитивная демография Империи: пол, возраст, ум, сила, учёба и спорт.

Публичный фасад пакета: конфиг и правила лежат в ``demography_catalog``,
состояние и расчёты — в ``demography_core``, контекст и профили — в
``demography_profile``. Все пороги, доли, коэффициенты и тексты задаются в
``configs/demography.json``; упакованный снимок
``game/defaults/demography.json`` служит безопасным фоллбеком. Модуль не
зависит от pygame.

## Contents

- **Functions:** [`affects_demography`](#affects_demography)
- **Constants:** [`DEMOGRAPHIC_RULE_KEYS`](#demographic_rule_keys)

## Functions

<a id="affects_demography"></a>

### `affects_demography`

`function` | [game/society/demography.py:75](../../game/society/demography.py#L75)

```python
def affects_demography(rules: Mapping[str, float]) -> bool
```

Есть ли среди правил закона демографические эффекты.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `rules` | `Mapping[str, float]` |  |  |

**Returns:** `bool`

---

## Constants

<a id="demographic_rule_keys"></a>

### `DEMOGRAPHIC_RULE_KEYS`

`constant` | [game/society/demography.py:61](../../game/society/demography.py#L61)

```python
DEMOGRAPHIC_RULE_KEYS
```

---
