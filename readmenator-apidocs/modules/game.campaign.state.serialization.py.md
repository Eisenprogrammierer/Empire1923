# `game.campaign.state.serialization`

> Source: [game/campaign/state/serialization.py:1](../../game/campaign/state/serialization.py#L1) | language `py` | coverage 100.0% | [API index](../index.md)

Сериализация и загрузка состояния партии.

Выделено из `[`game.campaign.state`](game.campaign.state.__init__.py.md)` в миксин `[`GameStateSerialization`](#gamestateserialization)`:
`[`to_dict`](#gamestateserialization-to_dict)`/`[`from_dict`](#gamestateserialization-from_dict)` со строгой проверкой всех разделов сохранения.

## Contents

- **Classes:** [`GameStateSerialization`](#gamestateserialization)

## Call Graph

Solid arrows stay in this module, dashed arrows leave it.

```mermaid
flowchart LR
    n_game_campaign_state_serialization_py__GameStateSerialization_to_dict(["GameStateSerialization.to_dict"])
    n_game_politics_factions_coup_py__serialize_coup_state["coup.serialize_coup_state"]
    n_game_campaign_state_serialization_py__GameStateSerialization_from_dict(["GameStateSerialization.from_dict"])
    n_game_campaign_state_models_py__ActiveEffect_from_dict["models.ActiveEffect.from_dict"]
    n_game_campaign_state_models_py__ForeignNation_from_dict["models.ForeignNation.from_dict"]
    n_game_campaign_state_models_py__Metrics_from_dict["models.Metrics.from_dict"]
    n_game_campaign_state_models_py__Province_from_dict["models.Province.from_dict"]
    n_game_campaign_state_models_py__default_foreign_nations["models.default_foreign_nations"]
    n_game_campaign_state_models_py__make_provinces["models.make_provinces"]
    n_game_politics_factions_coup_py__validate_coup_state["coup.validate_coup_state"]
    n_game_campaign_state_serialization_py__GameStateSerialization_to_dict -.-> n_game_politics_factions_coup_py__serialize_coup_state
    n_game_campaign_state_serialization_py__GameStateSerialization_from_dict -.-> n_game_campaign_state_models_py__ActiveEffect_from_dict
    n_game_campaign_state_serialization_py__GameStateSerialization_from_dict -.-> n_game_campaign_state_models_py__ForeignNation_from_dict
    n_game_campaign_state_serialization_py__GameStateSerialization_from_dict -.-> n_game_campaign_state_models_py__Metrics_from_dict
    n_game_campaign_state_serialization_py__GameStateSerialization_from_dict -.-> n_game_campaign_state_models_py__Province_from_dict
    n_game_campaign_state_serialization_py__GameStateSerialization_from_dict -.-> n_game_campaign_state_models_py__default_foreign_nations
    n_game_campaign_state_serialization_py__GameStateSerialization_from_dict -.-> n_game_campaign_state_models_py__make_provinces
    n_game_campaign_state_serialization_py__GameStateSerialization_from_dict -.-> n_game_politics_factions_coup_py__validate_coup_state
```

## Classes

<a id="gamestateserialization"></a>

### `GameStateSerialization`

`class` | [game/campaign/state/serialization.py:285](../../game/campaign/state/serialization.py#L285)

```python
class GameStateSerialization
```

Subclasses: [`GameState`](game.campaign.state.__init__.py.md#gamestate)

Миксин сохранения и восстановления партии.

**Members**

| Member | Kind | Summary |
|---|---|---|
| [`to_dict`](#gamestateserialization-to_dict) | method | Полное состояние партии для JSON-сохранения. |
| [`from_dict`](#gamestateserialization-from_dict) | classmethod | Восстанавливает партию из JSON-словаря. |

<a id="gamestateserialization-to_dict"></a>

#### `GameStateSerialization.to_dict`

`method` | [game/campaign/state/serialization.py:288](../../game/campaign/state/serialization.py#L288)

```python
def to_dict(self) -> dict[str, object]
```

Полное состояние партии для JSON-сохранения.

**Returns:** `dict[str, object]`

*Calls:* [`serialize_coup_state`](game.politics.factions.coup.py.md#serialize_coup_state)

*Called by:* [`SaveRepository.save`](game.campaign.saves.py.md#saverepository-save)

<a id="gamestateserialization-from_dict"></a>

#### `GameStateSerialization.from_dict`

`classmethod` | [game/campaign/state/serialization.py:369](../../game/campaign/state/serialization.py#L369)

Decorators: `@classmethod`

```python
def from_dict(cls, data: dict[str, object]) -> GameState
```

Восстанавливает партию из JSON-словаря.

Некорректные данные приводят к ``ValueError`` — вызывающий код
(модуль сохранений) превращает её в понятную ошибку загрузки.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `data` | `dict[str, object]` |  |  |

**Returns:** `GameState`

**Raises**

- `ValueError`: (raised in the body, not documented)

*Calls:* [`ActiveEffect.from_dict`](game.campaign.state.models.py.md#activeeffect-from_dict), [`ForeignNation.from_dict`](game.campaign.state.models.py.md#foreignnation-from_dict), [`Metrics.from_dict`](game.campaign.state.models.py.md#metrics-from_dict), [`Province.from_dict`](game.campaign.state.models.py.md#province-from_dict), [`default_foreign_nations`](game.campaign.state.models.py.md#default_foreign_nations), [`make_provinces`](game.campaign.state.models.py.md#make_provinces), [`validate_coup_state`](game.politics.factions.coup.py.md#validate_coup_state)

*Called by:* [`SaveRepository.load`](game.campaign.saves.py.md#saverepository-load)

---
