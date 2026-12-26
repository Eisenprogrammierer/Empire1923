# `game.screens.realm.projects.events`

> Source: [game/screens/realm/projects/events.py:1](../../game/screens/realm/projects/events.py#L1) | language `py` | coverage 50.0% | [API index](../index.md)

События экрана проектов: клики, прокрутка и обновление кнопок.

Выделено из `[`game.screens.realm.projects`](game.screens.realm.projects.__init__.py.md)` в миксин `[`ProjectsScreenEvents`](#projectsscreenevents)`.

## Contents

- **Classes:** [`ProjectsScreenEvents`](#projectsscreenevents)

## Call Graph

Solid arrows stay in this module, dashed arrows leave it.

```mermaid
flowchart LR
    n_game_screens_realm_projects_events_py__ProjectsScreenEvents_handle_event(["ProjectsScreenEvents.handle_event"])
    n_game_screens_realm_projects_events_py__ProjectsScreenEvents_update(["ProjectsScreenEvents.update"])
    n_game_core_content_py__render["content.render"]
    n_game_screens_realm_projects_events_py__ProjectsScreenEvents_handle_event --> n_game_screens_realm_projects_events_py__ProjectsScreenEvents_update
    n_game_screens_realm_projects_events_py__ProjectsScreenEvents_update -.-> n_game_core_content_py__render
```

## Classes

<a id="projectsscreenevents"></a>

### `ProjectsScreenEvents`

`class` | [game/screens/realm/projects/events.py:18](../../game/screens/realm/projects/events.py#L18)

```python
class ProjectsScreenEvents
```

Subclasses: [`ProjectsScreen`](game.screens.realm.projects.__init__.py.md#projectsscreen)

Миксин обработки ввода и обновления экрана проектов.

**Members**

| Member | Kind | Summary |
|---|---|---|
| [`handle_event`](#projectsscreenevents-handle_event) | method |  |
| [`update`](#projectsscreenevents-update) | method |  |

<a id="projectsscreenevents-handle_event"></a>

#### `ProjectsScreenEvents.handle_event`

`method` | [game/screens/realm/projects/events.py:21](../../game/screens/realm/projects/events.py#L21)

```python
def handle_event(self, event: pygame.event.Event) -> None
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `event` | `pygame.event.Event` |  |  |

*Calls:* [`ProjectsScreenEvents.update`](#projectsscreenevents-update)

<a id="projectsscreenevents-update"></a>

#### `ProjectsScreenEvents.update`

`method` | [game/screens/realm/projects/events.py:81](../../game/screens/realm/projects/events.py#L81)

```python
def update(self, dt: float) -> None
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `dt` | `float` |  |  |

*Calls:* [`render`](game.core.content.py.md#render)

*Called by:* [`ProjectsScreenEvents.handle_event`](#projectsscreenevents-handle_event)

---
