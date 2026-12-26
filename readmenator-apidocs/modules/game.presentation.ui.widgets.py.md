# `game.presentation.ui.widgets`

> Source: [game/presentation/ui/widgets.py:1](../../game/presentation/ui/widgets.py#L1) | language `py` | coverage 100.0% | [API index](../index.md)

Виджеты интерфейса: кнопка, поле ввода и заголовок секции.

Выделено из `[`game.presentation.ui`](game.presentation.ui.__init__.py.md)`: интерактивные элементы с разметкой,
фокусом и отрисовкой через общие примитивы и ассеты.

## Contents

- **Classes:** [`Button`](#button), [`InputField`](#inputfield), [`SectionTitle`](#sectiontitle)

## Type Diagram

```mermaid
classDiagram
    direction LR
    class Button
    Button : __init__()
    Button : handle_event()
    Button : ICON_GAP
    Button : MIN_FONT_SIZE
    Button : has_icon()
    Button : icon_size()
    Button : available_label_width()
    Button : required_width()
    Button : draw()
    class InputField
    InputField : __init__()
    InputField : contains()
    InputField : set_text()
    InputField : handle_key()
    InputField : draw()
    class SectionTitle
    SectionTitle : draw()
```

## Call Graph

Solid arrows stay in this module, dashed arrows leave it.

```mermaid
flowchart LR
    n_game_presentation_ui_widgets_py__Button_available_label_width(["Button.available_label_width"])
    n_game_presentation_ui_widgets_py__Button_has_icon(["Button.has_icon"])
    n_game_presentation_ui_widgets_py__Button_icon_size(["Button.icon_size"])
    n_game_presentation_ui_widgets_py__Button_draw(["Button.draw"])
    n_game_presentation_assets_py__icon["assets.icon"]
    n_game_presentation_assets_py__button_margins["assets.button_margins"]
    n_game_presentation_ui_widgets_py__Button_required_width(["Button.required_width"])
    n_game_presentation_ui_drawing_py__Fonts_get["drawing.Fonts.get"]
    n_game_presentation_assets_py__draw_button["assets.draw_button"]
    n_game_presentation_assets_py__draw_icon["assets.draw_icon"]
    n_game_presentation_ui_drawing_py__draw_panel["drawing.draw_panel"]
    n_game_presentation_ui_text_py__fit_text_line["text.fit_text_line"]
    n_game_presentation_ui_widgets_py__InputField_draw(["InputField.draw"])
    n_game_presentation_ui_text_py__draw_text["text.draw_text"]
    n_game_presentation_ui_widgets_py__SectionTitle_draw(["SectionTitle.draw"])
    n_game_presentation_ui_widgets_py__Button_available_label_width --> n_game_presentation_ui_widgets_py__Button_has_icon
    n_game_presentation_ui_widgets_py__Button_available_label_width --> n_game_presentation_ui_widgets_py__Button_icon_size
    n_game_presentation_ui_widgets_py__Button_draw --> n_game_presentation_ui_widgets_py__Button_has_icon
    n_game_presentation_ui_widgets_py__Button_draw --> n_game_presentation_ui_widgets_py__Button_icon_size
    n_game_presentation_ui_widgets_py__Button_has_icon -.-> n_game_presentation_assets_py__icon
    n_game_presentation_ui_widgets_py__Button_available_label_width -.-> n_game_presentation_assets_py__button_margins
    n_game_presentation_ui_widgets_py__Button_required_width -.-> n_game_presentation_assets_py__icon
    n_game_presentation_ui_widgets_py__Button_required_width -.-> n_game_presentation_ui_drawing_py__Fonts_get
    n_game_presentation_ui_widgets_py__Button_draw -.-> n_game_presentation_assets_py__button_margins
    n_game_presentation_ui_widgets_py__Button_draw -.-> n_game_presentation_assets_py__draw_button
    n_game_presentation_ui_widgets_py__Button_draw -.-> n_game_presentation_assets_py__draw_icon
    n_game_presentation_ui_widgets_py__Button_draw -.-> n_game_presentation_ui_drawing_py__draw_panel
    n_game_presentation_ui_widgets_py__Button_draw -.-> n_game_presentation_ui_text_py__fit_text_line
    n_game_presentation_ui_widgets_py__InputField_draw -.-> n_game_presentation_ui_drawing_py__Fonts_get
    n_game_presentation_ui_widgets_py__InputField_draw -.-> n_game_presentation_ui_drawing_py__draw_panel
    n_game_presentation_ui_widgets_py__InputField_draw -.-> n_game_presentation_ui_text_py__draw_text
    n_game_presentation_ui_widgets_py__SectionTitle_draw -.-> n_game_presentation_assets_py__draw_icon
    n_game_presentation_ui_widgets_py__SectionTitle_draw -.-> n_game_presentation_ui_drawing_py__Fonts_get
```

## Classes

<a id="button"></a>

### `Button`

`class` | [game/presentation/ui/widgets.py:22](../../game/presentation/ui/widgets.py#L22)

```python
class Button
```

Кнопка с колбэком. Клик срабатывает по нажатию ЛКМ.

**Attributes**

| Name | Type | Default | Description |
|---|---|---|---|
| [`ICON_GAP`](#button-icon_gap) |  | `4` |  |
| [`MIN_FONT_SIZE`](#button-min_font_size) |  | `8` |  |

**Members**

| Member | Kind | Summary |
|---|---|---|
| [`__init__`](#button-__init__) | constructor | Создаёт кнопку с подписью, колбэком и необязательным значком. |
| [`handle_event`](#button-handle_event) | method | Вызывает колбэк по ЛКМ; ``True`` — если кнопка сработала. |
| [`has_icon`](#button-has_icon) | method | Есть ли у кнопки реально загружаемый значок. |
| [`icon_size`](#button-icon_size) | method | Размер значка кнопки по высоте. |
| [`available_label_width`](#button-available_label_width) | method | Ширина, доступная подписи внутри безопасных полей рамки. |
| [`required_width`](#button-required_width) | classmethod | Минимальная ширина кнопки, чтобы подпись и значок не залезали на орнамент рамки. |
| [`draw`](#button-draw) | method | Рисует кнопку с учётом наведения и доступности. |

<a id="button-__init__"></a>

#### `Button.__init__`

`constructor` | [game/presentation/ui/widgets.py:25](../../game/presentation/ui/widgets.py#L25)

```python
def __init__(self, rect: pygame.Rect | tuple[int, int, int, int], label: str, on_click=None, *, accent: bool = False, enabled: bool = True, font_size: int = 17, icon: str | None = None) -> None
```

Создаёт кнопку с подписью, колбэком и необязательным значком.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `rect` | `pygame.Rect \| tuple[int, int, int, int]` |  |  |
| `label` | `str` |  |  |
| `on_click` |  | `None` |  |
| `accent` | `bool` | `False` |  |
| `enabled` | `bool` | `True` |  |
| `font_size` | `int` | `17` |  |
| `icon` | `str \| None` | `None` |  |

<a id="button-handle_event"></a>

#### `Button.handle_event`

`method` | [game/presentation/ui/widgets.py:47](../../game/presentation/ui/widgets.py#L47)

```python
def handle_event(self, event: pygame.event.Event) -> bool
```

Вызывает колбэк по ЛКМ; ``True`` — если кнопка сработала.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `event` | `pygame.event.Event` |  |  |

**Returns:** `bool`

<a id="button-has_icon"></a>

#### `Button.has_icon`

`method` | [game/presentation/ui/widgets.py:65](../../game/presentation/ui/widgets.py#L65)

```python
def has_icon(self) -> bool
```

Есть ли у кнопки реально загружаемый значок.

**Returns:** `bool`

*Calls:* [`icon`](game.presentation.assets.py.md#icon)

*Called by:* [`Button.available_label_width`](#button-available_label_width), [`Button.draw`](#button-draw)

<a id="button-icon_size"></a>

#### `Button.icon_size`

`method` | [game/presentation/ui/widgets.py:70](../../game/presentation/ui/widgets.py#L70)

```python
def icon_size(self) -> int
```

Размер значка кнопки по высоте.

**Returns:** `int`

*Called by:* [`Button.available_label_width`](#button-available_label_width), [`Button.draw`](#button-draw)

<a id="button-available_label_width"></a>

#### `Button.available_label_width`

`method` | [game/presentation/ui/widgets.py:75](../../game/presentation/ui/widgets.py#L75)

```python
def available_label_width(self) -> int
```

Ширина, доступная подписи внутри безопасных полей рамки.

**Returns:** `int`

*Calls:* [`button_margins`](game.presentation.assets.py.md#button_margins), [`Button.has_icon`](#button-has_icon), [`Button.icon_size`](#button-icon_size)

<a id="button-required_width"></a>

#### `Button.required_width`

`classmethod` | [game/presentation/ui/widgets.py:85](../../game/presentation/ui/widgets.py#L85)

Decorators: `@classmethod`

```python
def required_width(cls, label: str, fonts: Fonts, *, font_size: int, accent: bool = False, icon: str | None = None, height: int = 32) -> int
```

Минимальная ширина кнопки, чтобы подпись и значок не залезали на орнамент рамки.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `label` | `str` |  |  |
| `fonts` | `Fonts` |  |  |
| `font_size` | `int` |  |  |
| `accent` | `bool` | `False` |  |
| `icon` | `str \| None` | `None` |  |
| `height` | `int` | `32` |  |

**Returns:** `int`

*Calls:* [`icon`](game.presentation.assets.py.md#icon), [`Fonts.get`](game.presentation.ui.drawing.py.md#fonts-get)

<a id="button-draw"></a>

#### `Button.draw`

`method` | [game/presentation/ui/widgets.py:111](../../game/presentation/ui/widgets.py#L111)

```python
def draw(self, surface: pygame.Surface, fonts: Fonts, mouse_pos: tuple[int, int] | None = None) -> None
```

Рисует кнопку с учётом наведения и доступности.

Подпись и значок размещаются внутри безопасных полей рамки. Если
подпись не помещается при штатном кегле, она плавно уменьшается;
многоточие остаётся крайней мерой.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `surface` | `pygame.Surface` |  |  |
| `fonts` | `Fonts` |  |  |
| `mouse_pos` | `tuple[int, int] \| None` | `None` |  |

*Calls:* [`button_margins`](game.presentation.assets.py.md#button_margins), [`draw_button`](game.presentation.assets.py.md#draw_button), [`draw_icon`](game.presentation.assets.py.md#draw_icon), [`draw_panel`](game.presentation.ui.drawing.py.md#draw_panel), [`fit_text_line`](game.presentation.ui.text.py.md#fit_text_line), [`Button.has_icon`](#button-has_icon), [`Button.icon_size`](#button-icon_size)

*Called by:* [`SavesScreen.draw`](game.screens.core.saves.py.md#savesscreen-draw), [`DemographyScreen.draw`](game.screens.narrative.demography.py.md#demographyscreen-draw), [`StoryScreen.draw`](game.screens.narrative.story.py.md#storyscreen-draw), [`CouncilScreen.draw`](game.screens.politics.council.py.md#councilscreen-draw), [`DecisionsScreen.draw`](game.screens.politics.decisions.py.md#decisionsscreen-draw), [`EconomyScreen.draw`](game.screens.realm.economy.py.md#economyscreen-draw)

---

<a id="inputfield"></a>

### `InputField`

`class` | [game/presentation/ui/widgets.py:192](../../game/presentation/ui/widgets.py#L192)

```python
class InputField
```

Небольшое поле ввода для числового шага.

Экран сам управляет фокусом: клик по полю делает его активным, а
`[`handle_key`](#inputfield-handle_key)` разбирает нажатия клавиш, пока поле в фокусе. Поле умеет
принимать только цифры (для шагов) и показывает подсказку-плейсхолдер.

**Members**

| Member | Kind | Summary |
|---|---|---|
| [`__init__`](#inputfield-__init__) | constructor | Создаёт поле с начальным текстом и ограничениями ввода. |
| [`contains`](#inputfield-contains) | method | Попадает ли точка внутрь поля. |
| [`set_text`](#inputfield-set_text) | method | Меняет текст без вызова обработчика изменения. |
| [`handle_key`](#inputfield-handle_key) | method | Обрабатывает нажатие клавиши в активном поле. |
| [`draw`](#inputfield-draw) | method | Рисует рамку поля, текст или подсказку и курсор при фокусе. |

<a id="inputfield-__init__"></a>

#### `InputField.__init__`

`constructor` | [game/presentation/ui/widgets.py:200](../../game/presentation/ui/widgets.py#L200)

```python
def __init__(self, rect: pygame.Rect | tuple[int, int, int, int], text: str = '', *, placeholder: str = '', max_length: int = 3, digits_only: bool = True, font_size: int = 13, on_change=None, on_submit=None) -> None
```

Создаёт поле с начальным текстом и ограничениями ввода.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `rect` | `pygame.Rect \| tuple[int, int, int, int]` |  |  |
| `text` | `str` | `''` |  |
| `placeholder` | `str` | `''` |  |
| `max_length` | `int` | `3` |  |
| `digits_only` | `bool` | `True` |  |
| `font_size` | `int` | `13` |  |
| `on_change` |  | `None` |  |
| `on_submit` |  | `None` |  |

<a id="inputfield-contains"></a>

#### `InputField.contains`

`method` | [game/presentation/ui/widgets.py:225](../../game/presentation/ui/widgets.py#L225)

```python
def contains(self, pos: tuple[int, int]) -> bool
```

Попадает ли точка внутрь поля.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `pos` | `tuple[int, int]` |  |  |

**Returns:** `bool`

*Called by:* [`ArmyScreen.handle_event`](game.screens.realm.army.py.md#armyscreen-handle_event), [`InstitutionsScreen.handle_event`](game.screens.realm.institutions.py.md#institutionsscreen-handle_event)

<a id="inputfield-set_text"></a>

#### `InputField.set_text`

`method` | [game/presentation/ui/widgets.py:230](../../game/presentation/ui/widgets.py#L230)

```python
def set_text(self, text: str) -> None
```

Меняет текст без вызова обработчика изменения.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `text` | `str` |  |  |

*Called by:* [`ArmyScreen.on_enter`](game.screens.realm.army.py.md#armyscreen-on_enter), [`ArmyScreen.on_new_game`](game.screens.realm.army.py.md#armyscreen-on_new_game), [`ArmyScreen.set_recruit_quantity`](game.screens.realm.army.py.md#armyscreen-set_recruit_quantity), [`InstitutionsScreen.on_new_game`](game.screens.realm.institutions.py.md#institutionsscreen-on_new_game), [`InstitutionsScreen.set_funding_step`](game.screens.realm.institutions.py.md#institutionsscreen-set_funding_step), [`ProjectsScreenBase.set_recruit_quantity`](game.screens.realm.projects.base.py.md#projectsscreenbase-set_recruit_quantity)

<a id="inputfield-handle_key"></a>

#### `InputField.handle_key`

`method` | [game/presentation/ui/widgets.py:235](../../game/presentation/ui/widgets.py#L235)

```python
def handle_key(self, event: pygame.event.Event) -> bool
```

Обрабатывает нажатие клавиши в активном поле.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `event` | `pygame.event.Event` |  |  |

**Returns:** `bool`

*Called by:* [`ArmyScreen.handle_event`](game.screens.realm.army.py.md#armyscreen-handle_event), [`InstitutionsScreen.handle_event`](game.screens.realm.institutions.py.md#institutionsscreen-handle_event)

<a id="inputfield-draw"></a>

#### `InputField.draw`

`method` | [game/presentation/ui/widgets.py:265](../../game/presentation/ui/widgets.py#L265)

```python
def draw(self, surface: pygame.Surface, fonts: Fonts, *, color: tuple[int, int, int] = C.TEXT) -> pygame.Rect
```

Рисует рамку поля, текст или подсказку и курсор при фокусе.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `surface` | `pygame.Surface` |  |  |
| `fonts` | `Fonts` |  |  |
| `color` | `tuple[int, int, int]` | `C.TEXT` |  |

**Returns:** `pygame.Rect`

*Calls:* [`Fonts.get`](game.presentation.ui.drawing.py.md#fonts-get), [`draw_panel`](game.presentation.ui.drawing.py.md#draw_panel), [`draw_text`](game.presentation.ui.text.py.md#draw_text)

---

<a id="sectiontitle"></a>

### `SectionTitle`

`class` | [game/presentation/ui/widgets.py:312](../../game/presentation/ui/widgets.py#L312)

```python
class SectionTitle
```

Заголовок секции с тонкой линией.

**Members**

| Member | Kind | Summary |
|---|---|---|
| [`draw`](#sectiontitle-draw) | staticmethod | Рисует заголовок с необязательным значком, линией и возвращает высоту. |

<a id="sectiontitle-draw"></a>

#### `SectionTitle.draw`

`staticmethod` | [game/presentation/ui/widgets.py:316](../../game/presentation/ui/widgets.py#L316)

Decorators: `@staticmethod`

```python
def draw(surface: pygame.Surface, fonts: Fonts, pos: tuple[int, int], text: str, width: int, color: tuple[int, int, int] = C.GOLD, font_size: int = 15, icon: str | None = None) -> int
```

Рисует заголовок с необязательным значком, линией и возвращает высоту.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `surface` | `pygame.Surface` |  |  |
| `fonts` | `Fonts` |  |  |
| `pos` | `tuple[int, int]` |  |  |
| `text` | `str` |  |  |
| `width` | `int` |  |  |
| `color` | `tuple[int, int, int]` | `C.GOLD` |  |
| `font_size` | `int` | `15` |  |
| `icon` | `str \| None` | `None` |  |

**Returns:** `int`

*Calls:* [`draw_icon`](game.presentation.assets.py.md#draw_icon), [`Fonts.get`](game.presentation.ui.drawing.py.md#fonts-get)

*Called by:* [`SavesScreen.draw`](game.screens.core.saves.py.md#savesscreen-draw), [`DecisionsScreen.draw`](game.screens.politics.decisions.py.md#decisionsscreen-draw)

---
