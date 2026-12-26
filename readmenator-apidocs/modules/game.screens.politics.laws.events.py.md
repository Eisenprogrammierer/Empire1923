# `game.screens.politics.laws.events`

> Source: [game/screens/politics/laws/events.py:1](../../game/screens/politics/laws/events.py#L1) | language `py` | coverage 50.0% | [API index](../index.md)

События экрана законов: клики, прокрутка, выбор раздела и режима.

## Contents

- **Classes:** [`LawsScreenEvents`](#lawsscreenevents)

## Call Graph

Solid arrows stay in this module, dashed arrows leave it.

```mermaid
flowchart LR
    n_game_screens_politics_laws_events_py__LawsScreenEvents_on_enter(["LawsScreenEvents.on_enter"])
    n_game_screens_politics_laws_events_py__LawsScreenEvents_update(["LawsScreenEvents.update"])
    n_game_screens_politics_laws_events_py__LawsScreenEvents_on_new_game(["LawsScreenEvents.on_new_game"])
    n_game_screens_politics_laws_events_py__LawsScreenEvents_on_enter --> n_game_screens_politics_laws_events_py__LawsScreenEvents_update
    n_game_screens_politics_laws_events_py__LawsScreenEvents_on_new_game --> n_game_screens_politics_laws_events_py__LawsScreenEvents_update
```

## Classes

<a id="lawsscreenevents"></a>

### `LawsScreenEvents`

`class` | [game/screens/politics/laws/events.py:15](../../game/screens/politics/laws/events.py#L15)

```python
class LawsScreenEvents
```

Subclasses: [`LawsScreen`](game.screens.politics.laws.__init__.py.md#lawsscreen)

Миксин обработки ввода экрана законов.

**Members**

| Member | Kind | Summary |
|---|---|---|
| [`handle_event`](#lawsscreenevents-handle_event) | method |  |
| [`on_enter`](#lawsscreenevents-on_enter) | method |  |
| [`on_new_game`](#lawsscreenevents-on_new_game) | method | Сбрасывает раздел, режим, прокрутку и уведомление. |
| [`update`](#lawsscreenevents-update) | method |  |

<a id="lawsscreenevents-handle_event"></a>

#### `LawsScreenEvents.handle_event`

`method` | [game/screens/politics/laws/events.py:34](../../game/screens/politics/laws/events.py#L34)

```python
def handle_event(self, event: pygame.event.Event) -> None
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `event` | `pygame.event.Event` |  |  |

<a id="lawsscreenevents-on_enter"></a>

#### `LawsScreenEvents.on_enter`

`method` | [game/screens/politics/laws/events.py:70](../../game/screens/politics/laws/events.py#L70)

```python
def on_enter(self) -> None
```

*Calls:* [`LawsScreenEvents.update`](#lawsscreenevents-update)

<a id="lawsscreenevents-on_new_game"></a>

#### `LawsScreenEvents.on_new_game`

`method` | [game/screens/politics/laws/events.py:78](../../game/screens/politics/laws/events.py#L78)

```python
def on_new_game(self) -> None
```

Сбрасывает раздел, режим, прокрутку и уведомление.

*Calls:* [`LawsScreenEvents.update`](#lawsscreenevents-update)

<a id="lawsscreenevents-update"></a>

#### `LawsScreenEvents.update`

`method` | [game/screens/politics/laws/events.py:88](../../game/screens/politics/laws/events.py#L88)

```python
def update(self, dt: float) -> None
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `dt` | `float` |  |  |

*Called by:* [`LawsScreenEvents.on_enter`](#lawsscreenevents-on_enter), [`LawsScreenEvents.on_new_game`](#lawsscreenevents-on_new_game)

---
