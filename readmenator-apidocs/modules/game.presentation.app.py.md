# `game.presentation.app`

> Source: [game/presentation/app.py:1](../../game/presentation/app.py#L1) | language `py` | coverage 100.0% | [API index](../index.md)

Приложение: игровой цикл, общий каркас интерфейса, меню паузы.

## Contents

- **Classes:** [`App`](#app)

## Call Graph

Solid arrows stay in this module, dashed arrows leave it.

```mermaid
flowchart LR
    n_game_presentation_app_py__App_toggle_fullscreen(["App.toggle_fullscreen"])
    n_game_presentation_app_py__App_set_fullscreen(["App.set_fullscreen"])
    n_game_presentation_app_py__App_new_game(["App.new_game"])
    n_game_presentation_app_py__App_show_story(["App.show_story"])
    n_game_presentation_app_py__App_go(["App.go"])
    n_game_presentation_app_py__App_show_turn_reports(["App.show_turn_reports"])
    n_game_presentation_app_py__App_end_turn(["App.end_turn"])
    n_game_presentation_app_py__App_load_slot(["App.load_slot"])
    n_game_presentation_app_py__App_continue_game(["App.continue_game"])
    n_game_presentation_app_py__App___init__(["App.__init__"])
    n_game_campaign_saves_py__SaveRepository___init__["saves.SaveRepository.__init__"]
    n_game_core_settings_py__SettingsStore___init__["settings.SettingsStore.__init__"]
    n_game_core_settings_py__SettingsStore_load["settings.SettingsStore.load"]
    n_game_screens_command_magic_py__MagicScreen___init__["magic.MagicScreen.__init__"]
    n_game_screens_command_military___init___py__MilitaryScreen["__init__.MilitaryScreen"]
    n_game_screens_command_strategy_py__StrategyScreen___init__["strategy.StrategyScreen.__init__"]
    n_game_screens_command_world_py__WorldScreen___init__["world.WorldScreen.__init__"]
    n_game_screens_core_main_menu_py__MainMenuScreen___init__["main_menu.MainMenuScreen.__init__"]
    n_game_screens_core_map_screen___init___py__MapScreen["__init__.MapScreen"]
    n_game_screens_core_saves_py__SavesScreen___init__["saves.SavesScreen.__init__"]
    n_game_screens_narrative_demography_py__DemographyScreen___init__["demography.DemographyScreen.__init__"]
    n_game_screens_narrative_story_py__StoryScreen___init__["story.StoryScreen.__init__"]
    n_game_screens_politics_council_py__CouncilScreen___init__["council.CouncilScreen.__init__"]
    n_game_screens_politics_decisions_py__DecisionsScreen___init__["decisions.DecisionsScreen.__init__"]
    n_game_screens_politics_diplomacy_py__DiplomacyScreen___init__["diplomacy.DiplomacyScreen.__init__"]
    n_game_screens_politics_laws___init___py__LawsScreen["__init__.LawsScreen"]
    n_game_presentation_app_py__App_toggle_fullscreen --> n_game_presentation_app_py__App_set_fullscreen
    n_game_presentation_app_py__App_new_game --> n_game_presentation_app_py__App_show_story
    n_game_presentation_app_py__App_show_story --> n_game_presentation_app_py__App_go
    n_game_presentation_app_py__App_show_turn_reports --> n_game_presentation_app_py__App_show_story
    n_game_presentation_app_py__App_end_turn --> n_game_presentation_app_py__App_show_turn_reports
    n_game_presentation_app_py__App_load_slot --> n_game_presentation_app_py__App_go
    n_game_presentation_app_py__App_continue_game --> n_game_presentation_app_py__App_go
    n_game_presentation_app_py__App_continue_game --> n_game_presentation_app_py__App_load_slot
    n_game_presentation_app_py__App___init__ -.-> n_game_campaign_saves_py__SaveRepository___init__
    n_game_presentation_app_py__App___init__ -.-> n_game_core_settings_py__SettingsStore___init__
    n_game_presentation_app_py__App___init__ -.-> n_game_core_settings_py__SettingsStore_load
    n_game_presentation_app_py__App___init__ -.-> n_game_screens_command_magic_py__MagicScreen___init__
    n_game_presentation_app_py__App___init__ -.-> n_game_screens_command_military___init___py__MilitaryScreen
    n_game_presentation_app_py__App___init__ -.-> n_game_screens_command_strategy_py__StrategyScreen___init__
    n_game_presentation_app_py__App___init__ -.-> n_game_screens_command_world_py__WorldScreen___init__
    n_game_presentation_app_py__App___init__ -.-> n_game_screens_core_main_menu_py__MainMenuScreen___init__
    n_game_presentation_app_py__App___init__ -.-> n_game_screens_core_map_screen___init___py__MapScreen
    n_game_presentation_app_py__App___init__ -.-> n_game_screens_core_saves_py__SavesScreen___init__
    n_game_presentation_app_py__App___init__ -.-> n_game_screens_narrative_demography_py__DemographyScreen___init__
    n_game_presentation_app_py__App___init__ -.-> n_game_screens_narrative_story_py__StoryScreen___init__
    n_game_presentation_app_py__App___init__ -.-> n_game_screens_politics_council_py__CouncilScreen___init__
    n_game_presentation_app_py__App___init__ -.-> n_game_screens_politics_decisions_py__DecisionsScreen___init__
    n_game_presentation_app_py__App___init__ -.-> n_game_screens_politics_diplomacy_py__DiplomacyScreen___init__
    n_game_presentation_app_py__App___init__ -.-> n_game_screens_politics_laws___init___py__LawsScreen
```

## Classes

<a id="app"></a>

### `App`

`class` | [game/presentation/app.py:45](../../game/presentation/app.py#L45)

```python
class App
```

Корень приложения: окно, игровой цикл и переходы между экранами.

**Members**

| Member | Kind | Summary |
|---|---|---|
| [`__init__`](#app-__init__) | constructor | Инициализирует pygame, хранилища и экраны. |
| [`content_rect`](#app-content_rect) | method | Рабочая область окна без верхней панели и бокового меню. |
| [`set_fullscreen`](#app-set_fullscreen) | method | Переключает режим и запоминает его. Возвращает фактическое значение. |
| [`toggle_fullscreen`](#app-toggle_fullscreen) | method | Переключает полноэкранный режим и возвращает новое состояние. |
| [`go`](#app-go) | method | Переключает экран, соблюдая блокировку до старта партии. |
| [`new_game`](#app-new_game) | method | Создаёт партию, сбрасывает экраны и запускает пролог. |
| [`show_story`](#app-show_story) | method | Показывает слайды и вызывает ``on_complete`` после последнего. |
| [`show_turn_reports`](#app-show_turn_reports) | method | Собирает доклады текущего хода и открывает экран слайдов. |
| [`end_turn`](#app-end_turn) | method | Завершает ход, делает автосохранение и показывает доклады. |
| [`save_slot`](#app-save_slot) | method | Сохраняет текущую партию и возвращает ``(успех, сообщение)``. |
| [`load_slot`](#app-load_slot) | method | Загружает слот и восстанавливает его экран и фазу. |
| [`continue_game`](#app-continue_game) | method | Продолжает текущую партию или загружает самый свежий слот. |
| [`has_saves`](#app-has_saves) | method | Есть ли хотя бы один корректный слот для «Продолжить». |
| [`run`](#app-run) | method | Главный цикл; ресурсы освобождаются даже при исключении. |

<a id="app-__init__"></a>

#### `App.__init__`

`constructor` | [game/presentation/app.py:48](../../game/presentation/app.py#L48)

```python
def __init__(self) -> None
```

Инициализирует pygame, хранилища и экраны.

*Calls:* [`SaveRepository.__init__`](game.campaign.saves.py.md#saverepository-__init__), [`SettingsStore.__init__`](game.core.settings.py.md#settingsstore-__init__), [`SettingsStore.load`](game.core.settings.py.md#settingsstore-load), [`MagicScreen.__init__`](game.screens.command.magic.py.md#magicscreen-__init__), [`MilitaryScreen`](game.screens.command.military.__init__.py.md#militaryscreen), [`StrategyScreen.__init__`](game.screens.command.strategy.py.md#strategyscreen-__init__), [`WorldScreen.__init__`](game.screens.command.world.py.md#worldscreen-__init__), [`MainMenuScreen.__init__`](game.screens.core.main_menu.py.md#mainmenuscreen-__init__), [`MapScreen`](game.screens.core.map_screen.__init__.py.md#mapscreen), [`SavesScreen.__init__`](game.screens.core.saves.py.md#savesscreen-__init__), [`DemographyScreen.__init__`](game.screens.narrative.demography.py.md#demographyscreen-__init__), [`StoryScreen.__init__`](game.screens.narrative.story.py.md#storyscreen-__init__) and 10 more

*Called by:* [`main`](main.py.md#main)

<a id="app-content_rect"></a>

#### `App.content_rect`

`method` | [game/presentation/app.py:109](../../game/presentation/app.py#L109)

```python
def content_rect(self) -> pygame.Rect
```

Рабочая область окна без верхней панели и бокового меню.

**Returns:** `pygame.Rect`

<a id="app-set_fullscreen"></a>

#### `App.set_fullscreen`

`method` | [game/presentation/app.py:132](../../game/presentation/app.py#L132)

```python
def set_fullscreen(self, value: bool) -> bool
```

Переключает режим и запоминает его. Возвращает фактическое значение.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `value` | `bool` |  |  |

**Returns:** `bool`

*Calls:* [`SettingsStore.save`](game.core.settings.py.md#settingsstore-save)

*Called by:* [`App.toggle_fullscreen`](#app-toggle_fullscreen)

<a id="app-toggle_fullscreen"></a>

#### `App.toggle_fullscreen`

`method` | [game/presentation/app.py:146](../../game/presentation/app.py#L146)

```python
def toggle_fullscreen(self) -> bool
```

Переключает полноэкранный режим и возвращает новое состояние.

**Returns:** `bool`

*Calls:* [`App.set_fullscreen`](#app-set_fullscreen)

<a id="app-go"></a>

#### `App.go`

`method` | [game/presentation/app.py:186](../../game/presentation/app.py#L186)

```python
def go(self, name: str) -> None
```

Переключает экран, соблюдая блокировку до старта партии.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `name` | `str` |  |  |

*Called by:* [`App.continue_game`](#app-continue_game), [`App.load_slot`](#app-load_slot), [`App.show_story`](#app-show_story)

<a id="app-new_game"></a>

#### `App.new_game`

`method` | [game/presentation/app.py:197](../../game/presentation/app.py#L197)

```python
def new_game(self) -> None
```

Создаёт партию, сбрасывает экраны и запускает пролог.

*Calls:* [`GameState`](game.campaign.state.__init__.py.md#gamestate), [`intro_slides`](game.campaign.story.py.md#intro_slides), [`App.show_story`](#app-show_story)

<a id="app-show_story"></a>

#### `App.show_story`

`method` | [game/presentation/app.py:212](../../game/presentation/app.py#L212)

```python
def show_story(self, slides: Sequence[Slide], on_complete: Callable[[], None] | None = None, *, heading: str = '') -> None
```

Показывает слайды и вызывает ``on_complete`` после последнего.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `slides` | `Sequence[Slide]` |  |  |
| `on_complete` | `Callable[[], None] \| None` | `None` |  |
| `heading` | `str` | `''` |  |

*Calls:* [`App.go`](#app-go)

*Called by:* [`App.new_game`](#app-new_game), [`App.show_turn_reports`](#app-show_turn_reports)

<a id="app-show_turn_reports"></a>

#### `App.show_turn_reports`

`method` | [game/presentation/app.py:227](../../game/presentation/app.py#L227)

```python
def show_turn_reports(self) -> None
```

Собирает доклады текущего хода и открывает экран слайдов.

*Calls:* [`report_slides`](game.campaign.story.py.md#report_slides), [`App.show_story`](#app-show_story)

*Called by:* [`App.end_turn`](#app-end_turn)

<a id="app-end_turn"></a>

#### `App.end_turn`

`method` | [game/presentation/app.py:242](../../game/presentation/app.py#L242)

```python
def end_turn(self) -> None
```

Завершает ход, делает автосохранение и показывает доклады.

*Calls:* [`GameStateActions.end_turn`](game.campaign.state.actions.py.md#gamestateactions-end_turn), [`App.show_turn_reports`](#app-show_turn_reports)

<a id="app-save_slot"></a>

#### `App.save_slot`

`method` | [game/presentation/app.py:264](../../game/presentation/app.py#L264)

```python
def save_slot(self, slot: str) -> tuple[bool, str]
```

Сохраняет текущую партию и возвращает ``(успех, сообщение)``.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `slot` | `str` |  |  |

**Returns:** `tuple[bool, str]`

*Calls:* [`SaveRepository.save`](game.campaign.saves.py.md#saverepository-save)

<a id="app-load_slot"></a>

#### `App.load_slot`

`method` | [game/presentation/app.py:277](../../game/presentation/app.py#L277)

```python
def load_slot(self, slot: str) -> tuple[bool, str]
```

Загружает слот и восстанавливает его экран и фазу.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `slot` | `str` |  |  |

**Returns:** `tuple[bool, str]`

*Calls:* [`SaveRepository.load`](game.campaign.saves.py.md#saverepository-load), [`App.go`](#app-go)

*Called by:* [`App.continue_game`](#app-continue_game)

<a id="app-continue_game"></a>

#### `App.continue_game`

`method` | [game/presentation/app.py:292](../../game/presentation/app.py#L292)

```python
def continue_game(self) -> tuple[bool, str]
```

Продолжает текущую партию или загружает самый свежий слот.

**Returns:** `tuple[bool, str]`

*Calls:* [`SaveRepository.latest`](game.campaign.saves.py.md#saverepository-latest), [`App.go`](#app-go), [`App.load_slot`](#app-load_slot)

<a id="app-has_saves"></a>

#### `App.has_saves`

`method` | [game/presentation/app.py:303](../../game/presentation/app.py#L303)

```python
def has_saves(self) -> bool
```

Есть ли хотя бы один корректный слот для «Продолжить».

**Returns:** `bool`

*Calls:* [`SaveRepository.latest`](game.campaign.saves.py.md#saverepository-latest)

<a id="app-run"></a>

#### `App.run`

`method` | [game/presentation/app.py:716](../../game/presentation/app.py#L716)

```python
def run(self) -> None
```

Главный цикл; ресурсы освобождаются даже при исключении.

*Called by:* [`main`](main.py.md#main)

---
