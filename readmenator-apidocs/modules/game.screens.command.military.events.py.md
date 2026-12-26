# `game.screens.command.military.events`

> Source: [game/screens/command/military/events.py:1](../../game/screens/command/military/events.py#L1) | language `py` | coverage 100.0% | [API index](../index.md)

События экрана обороны: выбор, клики, клавиатура и шаг пропорций.

## Contents

- **Classes:** [`MilitaryScreenEvents`](#militaryscreenevents)

## Call Graph

Solid arrows stay in this module, dashed arrows leave it.

```mermaid
flowchart LR
    n_game_screens_command_military_events_py__MilitaryScreenEvents_on_enter(["MilitaryScreenEvents.on_enter"])
    n_game_screens_command_military_events_py__MilitaryScreenEvents_update(["MilitaryScreenEvents.update"])
    n_game_screens_command_military_events_py__MilitaryScreenEvents_on_new_game(["MilitaryScreenEvents.on_new_game"])
    n_game_core_content_py__render["content.render"]
    n_game_screens_command_military_events_py__MilitaryScreenEvents_on_enter --> n_game_screens_command_military_events_py__MilitaryScreenEvents_update
    n_game_screens_command_military_events_py__MilitaryScreenEvents_on_new_game --> n_game_screens_command_military_events_py__MilitaryScreenEvents_update
    n_game_screens_command_military_events_py__MilitaryScreenEvents_update -.-> n_game_core_content_py__render
```

## Classes

<a id="militaryscreenevents"></a>

### `MilitaryScreenEvents`

`class` | [game/screens/command/military/events.py:17](../../game/screens/command/military/events.py#L17)

```python
class MilitaryScreenEvents
```

Subclasses: [`MilitaryScreen`](game.screens.command.military.__init__.py.md#militaryscreen)

Миксин обновления и обработки событий экрана обороны.

**Members**

| Member | Kind | Summary |
|---|---|---|
| [`on_enter`](#militaryscreenevents-on_enter) | method | Обновляет выбор при входе на экран. |
| [`on_new_game`](#militaryscreenevents-on_new_game) | method | Сбрасывает выбор и прокрутку для новой партии. |
| [`update`](#militaryscreenevents-update) | method | Синхронизирует подписи, доступность кнопок и разметку. |
| [`handle_event`](#militaryscreenevents-handle_event) | method | Обрабатывает клики по вкладкам, кнопкам и прокрутку списков. |

<a id="militaryscreenevents-on_enter"></a>

#### `MilitaryScreenEvents.on_enter`

`method` | [game/screens/command/military/events.py:20](../../game/screens/command/military/events.py#L20)

```python
def on_enter(self) -> None
```

Обновляет выбор при входе на экран.

*Calls:* [`MilitaryScreenEvents.update`](#militaryscreenevents-update)

<a id="militaryscreenevents-on_new_game"></a>

#### `MilitaryScreenEvents.on_new_game`

`method` | [game/screens/command/military/events.py:29](../../game/screens/command/military/events.py#L29)

```python
def on_new_game(self) -> None
```

Сбрасывает выбор и прокрутку для новой партии.

*Calls:* [`MilitaryScreenEvents.update`](#militaryscreenevents-update)

<a id="militaryscreenevents-update"></a>

#### `MilitaryScreenEvents.update`

`method` | [game/screens/command/military/events.py:51](../../game/screens/command/military/events.py#L51)

```python
def update(self, dt: float) -> None
```

Синхронизирует подписи, доступность кнопок и разметку.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `dt` | `float` |  |  |

*Calls:* [`render`](game.core.content.py.md#render)

*Called by:* [`MilitaryScreenEvents.on_enter`](#militaryscreenevents-on_enter), [`MilitaryScreenEvents.on_new_game`](#militaryscreenevents-on_new_game)

<a id="militaryscreenevents-handle_event"></a>

#### `MilitaryScreenEvents.handle_event`

`method` | [game/screens/command/military/events.py:252](../../game/screens/command/military/events.py#L252)

```python
def handle_event(self, event: pygame.event.Event) -> None
```

Обрабатывает клики по вкладкам, кнопкам и прокрутку списков.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `event` | `pygame.event.Event` |  |  |

---
