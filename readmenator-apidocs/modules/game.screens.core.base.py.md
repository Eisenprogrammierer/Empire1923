# `game.screens.core.base`

> Source: [game/screens/core/base.py:1](../../game/screens/core/base.py#L1) | language `py` | coverage 92.9% | [API index](../index.md)

Базовый экран и общие помощники.

## Contents

- **Classes:** [`Screen`](#screen)

## Classes

<a id="screen"></a>

### `Screen`

`class` | [game/screens/core/base.py:10](../../game/screens/core/base.py#L10)

```python
class Screen
```

Subclasses: [`MagicScreen`](game.screens.command.magic.py.md#magicscreen), [`MilitaryScreen`](game.screens.command.military.__init__.py.md#militaryscreen), [`StrategyScreen`](game.screens.command.strategy.py.md#strategyscreen), [`WorldScreen`](game.screens.command.world.py.md#worldscreen), [`MainMenuScreen`](game.screens.core.main_menu.py.md#mainmenuscreen), [`MapScreen`](game.screens.core.map_screen.__init__.py.md#mapscreen), [`SavesScreen`](game.screens.core.saves.py.md#savesscreen), [`DemographyScreen`](game.screens.narrative.demography.py.md#demographyscreen), [`StoryScreen`](game.screens.narrative.story.py.md#storyscreen), [`CouncilScreen`](game.screens.politics.council.py.md#councilscreen), [`DecisionsScreen`](game.screens.politics.decisions.py.md#decisionsscreen), [`DiplomacyScreen`](game.screens.politics.diplomacy.py.md#diplomacyscreen), [`LawsScreen`](game.screens.politics.laws.__init__.py.md#lawsscreen), [`NationsScreen`](game.screens.politics.nations.py.md#nationsscreen), [`PoliticsScreen`](game.screens.politics.support.screen.py.md#politicsscreen), [`ArmyScreen`](game.screens.realm.army.py.md#armyscreen), [`EconomyScreen`](game.screens.realm.economy.py.md#economyscreen), [`InstitutionsScreen`](game.screens.realm.institutions.py.md#institutionsscreen), [`ProjectsScreen`](game.screens.realm.projects.__init__.py.md#projectsscreen)

Базовый экран: жизненный цикл, уведомления и общие кнопки.

**Attributes**

| Name | Type | Default | Description |
|---|---|---|---|
| [`show_chrome`](#screen-show_chrome) |  | `True` |  |
| [`captures_text`](#screen-captures_text) |  | `False` |  |
| [`title`](#screen-title) |  | `''` |  |

**Members**

| Member | Kind | Summary |
|---|---|---|
| [`__init__`](#screen-__init__) | constructor |  |
| [`state`](#screen-state) | property | Текущее состояние партии или ``None`` до её старта. |
| [`content_rect`](#screen-content_rect) | method | Рабочая область окна, общая для всех экранов. |
| [`on_enter`](#screen-on_enter) | method | Вызывается при каждом переходе на экран. |
| [`on_new_game`](#screen-on_new_game) | method | Вызывается при старте новой партии. |
| [`handle_event`](#screen-handle_event) | method | Обрабатывает ввод; переопределяется конкретным экраном. |
| [`update`](#screen-update) | method | Обновляет состояние экрана за ``dt`` секунд. |
| [`draw`](#screen-draw) | method | Рисует экран на общей поверхности приложения. |
| [`notify`](#screen-notify) | method | Показывает временное сообщение на экране. |
| [`current_notice`](#screen-current_notice) | method | Активное сообщение и его цвет или ``None`` после таймаута. |
| [`handle_buttons`](#screen-handle_buttons) | method | Передаёт событие кнопкам; ``True`` — если одна из них сработала. |
| [`draw_buttons`](#screen-draw_buttons) | method | Рисует переданные кнопки общим шрифтом приложения. |

<a id="screen-__init__"></a>

#### `Screen.__init__`

`constructor` | [game/screens/core/base.py:17](../../game/screens/core/base.py#L17)

```python
def __init__(self, app) -> None
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `app` |  |  |  |

<a id="screen-state"></a>

#### `Screen.state`

`property` | [game/screens/core/base.py:24](../../game/screens/core/base.py#L24)

Decorators: `@property`

```python
def state(self)
```

Текущее состояние партии или ``None`` до её старта.

<a id="screen-content_rect"></a>

#### `Screen.content_rect`

`method` | [game/screens/core/base.py:29](../../game/screens/core/base.py#L29)

```python
def content_rect(self) -> pygame.Rect
```

Рабочая область окна, общая для всех экранов.

**Returns:** `pygame.Rect`

*Called by:* [`MagicScreen.__init__`](game.screens.command.magic.py.md#magicscreen-__init__), [`WorldScreen.__init__`](game.screens.command.world.py.md#worldscreen-__init__), [`SavesScreen.__init__`](game.screens.core.saves.py.md#savesscreen-__init__), [`SavesScreen.draw`](game.screens.core.saves.py.md#savesscreen-draw), [`DemographyScreen.__init__`](game.screens.narrative.demography.py.md#demographyscreen-__init__), [`DemographyScreen.draw`](game.screens.narrative.demography.py.md#demographyscreen-draw), [`CouncilScreen.__init__`](game.screens.politics.council.py.md#councilscreen-__init__), [`DecisionsScreen.__init__`](game.screens.politics.decisions.py.md#decisionsscreen-__init__), [`DecisionsScreen.draw`](game.screens.politics.decisions.py.md#decisionsscreen-draw), [`DiplomacyScreen.__init__`](game.screens.politics.diplomacy.py.md#diplomacyscreen-__init__), [`NationsScreen.draw`](game.screens.politics.nations.py.md#nationsscreen-draw), [`ArmyScreen.__init__`](game.screens.realm.army.py.md#armyscreen-__init__) and 3 more

<a id="screen-on_enter"></a>

#### `Screen.on_enter`

`method` | [game/screens/core/base.py:36](../../game/screens/core/base.py#L36)

```python
def on_enter(self) -> None
```

Вызывается при каждом переходе на экран.

<a id="screen-on_new_game"></a>

#### `Screen.on_new_game`

`method` | [game/screens/core/base.py:39](../../game/screens/core/base.py#L39)

```python
def on_new_game(self) -> None
```

Вызывается при старте новой партии.

<a id="screen-handle_event"></a>

#### `Screen.handle_event`

`method` | [game/screens/core/base.py:42](../../game/screens/core/base.py#L42)

```python
def handle_event(self, event: pygame.event.Event) -> None
```

Обрабатывает ввод; переопределяется конкретным экраном.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `event` | `pygame.event.Event` |  |  |

<a id="screen-update"></a>

#### `Screen.update`

`method` | [game/screens/core/base.py:45](../../game/screens/core/base.py#L45)

```python
def update(self, dt: float) -> None
```

Обновляет состояние экрана за ``dt`` секунд.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `dt` | `float` |  |  |

<a id="screen-draw"></a>

#### `Screen.draw`

`method` | [game/screens/core/base.py:48](../../game/screens/core/base.py#L48)

```python
def draw(self, surface: pygame.Surface) -> None
```

Рисует экран на общей поверхности приложения.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `surface` | `pygame.Surface` |  |  |

<a id="screen-notify"></a>

#### `Screen.notify`

`method` | [game/screens/core/base.py:53](../../game/screens/core/base.py#L53)

```python
def notify(self, message: str, *, error: bool = False) -> None
```

Показывает временное сообщение на экране.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `message` | `str` |  |  |
| `error` | `bool` | `False` |  |

<a id="screen-current_notice"></a>

#### `Screen.current_notice`

`method` | [game/screens/core/base.py:60](../../game/screens/core/base.py#L60)

```python
def current_notice(self) -> tuple[str, tuple[int, int, int]] | None
```

Активное сообщение и его цвет или ``None`` после таймаута.

**Returns:** `tuple[str, tuple[int, int, int]] | None`

*Called by:* [`MainMenuScreen.draw`](game.screens.core.main_menu.py.md#mainmenuscreen-draw), [`SavesScreen.draw`](game.screens.core.saves.py.md#savesscreen-draw), [`DecisionsScreen.draw`](game.screens.politics.decisions.py.md#decisionsscreen-draw)

<a id="screen-handle_buttons"></a>

#### `Screen.handle_buttons`

`method` | [game/screens/core/base.py:69](../../game/screens/core/base.py#L69)

```python
def handle_buttons(self, event: pygame.event.Event, buttons) -> bool
```

Передаёт событие кнопкам; ``True`` — если одна из них сработала.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `event` | `pygame.event.Event` |  |  |
| `buttons` |  |  |  |

**Returns:** `bool`

*Called by:* [`MagicScreen.handle_event`](game.screens.command.magic.py.md#magicscreen-handle_event), [`StrategyScreen.handle_event`](game.screens.command.strategy.py.md#strategyscreen-handle_event), [`WorldScreen.handle_event`](game.screens.command.world.py.md#worldscreen-handle_event), [`MainMenuScreen.handle_event`](game.screens.core.main_menu.py.md#mainmenuscreen-handle_event), [`SavesScreen.handle_event`](game.screens.core.saves.py.md#savesscreen-handle_event), [`DemographyScreen.handle_event`](game.screens.narrative.demography.py.md#demographyscreen-handle_event), [`StoryScreen.handle_event`](game.screens.narrative.story.py.md#storyscreen-handle_event), [`CouncilScreen.handle_event`](game.screens.politics.council.py.md#councilscreen-handle_event), [`DecisionsScreen.handle_event`](game.screens.politics.decisions.py.md#decisionsscreen-handle_event), [`DiplomacyScreen.handle_event`](game.screens.politics.diplomacy.py.md#diplomacyscreen-handle_event), [`PoliticsScreen.handle_event`](game.screens.politics.support.screen.py.md#politicsscreen-handle_event), [`ArmyScreen.handle_event`](game.screens.realm.army.py.md#armyscreen-handle_event) and 2 more

<a id="screen-draw_buttons"></a>

#### `Screen.draw_buttons`

`method` | [game/screens/core/base.py:77](../../game/screens/core/base.py#L77)

```python
def draw_buttons(self, surface: pygame.Surface, buttons) -> None
```

Рисует переданные кнопки общим шрифтом приложения.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `surface` | `pygame.Surface` |  |  |
| `buttons` |  |  |  |

---
