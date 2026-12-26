# `game.screens.realm.projects`

> Source: [game/screens/realm/projects/__init__.py:1](../../game/screens/realm/projects/__init__.py#L1) | language `py` | coverage 100.0% | [API index](../index.md)

Экран «Проекты»: стройки в провинциях и наём боевых единиц.

Публичный фасад пакета: база и разметка — в ``base.py``, события — в
``events.py``, отрисовка — в ``draw.py``. `[`ProjectsScreen`](#projectsscreen)` собирает
миксины по ООП.

## Contents

- **Classes:** [`ProjectsScreen`](#projectsscreen)

## Type Diagram

```mermaid
classDiagram
    direction LR
    class ProjectsScreen
    ProjectsScreen : title
    class ProjectsScreenBase
    ProjectsScreenBase <|-- ProjectsScreen
    class ProjectsScreenEvents
    ProjectsScreenEvents <|-- ProjectsScreen
    class ProjectsScreenDraw
    ProjectsScreenDraw <|-- ProjectsScreen
    class Screen
    Screen <|-- ProjectsScreen
```

## Classes

<a id="projectsscreen"></a>

### `ProjectsScreen`

`class` | [game/screens/realm/projects/__init__.py:41](../../game/screens/realm/projects/__init__.py#L41)

```python
class ProjectsScreen(ProjectsScreenBase, ProjectsScreenEvents, ProjectsScreenDraw, Screen)
```

Bases: [`ProjectsScreenBase`](game.screens.realm.projects.base.py.md#projectsscreenbase), [`ProjectsScreenEvents`](game.screens.realm.projects.events.py.md#projectsscreenevents), [`ProjectsScreenDraw`](game.screens.realm.projects.draw.py.md#projectsscreendraw), [`Screen`](game.screens.core.base.py.md#screen)

Имперские проекты: окна «Строения», «Действия» и «Наём».

**Attributes**

| Name | Type | Default | Description |
|---|---|---|---|
| [`title`](#projectsscreen-title) |  | `_SCREEN['title']` |  |

---
