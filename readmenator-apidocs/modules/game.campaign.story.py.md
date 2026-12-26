# `game.campaign.story`

> Source: [game/campaign/story.py:1](../../game/campaign/story.py#L1) | language `py` | coverage 100.0% | [API index](../index.md)

Слайды пролога и докладов. Без pygame — список слайдов можно тестировать.

Каждый ход состоит из докладов, которые собираются здесь заново из состояния
партии. Поэтому набор слайдов зависит от казны, маны, армии, провинций и
соседей. Тексты, пороги, подписи и список общих гербов (``council_coats``)
загружаются из ``configs/story.json``; упакованный снимок
``game/defaults/story.json`` — фоллбек, если конфига нет. Слайды
``intro.slides`` произвольны; секции `[`reports`](game.campaign.state.base.py.md#gamestatebase-reports)`, пять тревог и пять советов
соответствуют коду, который их собирает.

## Contents

- **Classes:** [`Slide`](#slide)
- **Functions:** [`intro_slides`](#intro_slides), [`report_slides`](#report_slides), [`turn_slides`](#turn_slides)
- **Constants:** [`DEFAULT_STORY`](#default_story), [`DEFAULT_COUNCIL_COATS`](#default_council_coats), [`STORY`](#story), [`COUNCIL_COATS`](#council_coats), [`KINDS`](#kinds), [`THRESHOLDS`](#thresholds), [`INTRO`](#intro), [`REPORTS`](#reports), [`ALARMS`](#alarms), [`ADVICE`](#advice)

## Call Graph

Solid arrows stay in this module, dashed arrows leave it.

```mermaid
flowchart LR
    n_game_campaign_story_py__turn_slides(["turn_slides"])
    n_game_campaign_story_py__report_slides(["report_slides"])
    n_game_campaign_story_py__intro_slides(["intro_slides"])
    n_game_core_content_py__render["content.render"]
    n_game_campaign_story_py__turn_slides --> n_game_campaign_story_py__report_slides
    n_game_campaign_story_py__intro_slides -.-> n_game_core_content_py__render
```

## Classes

<a id="slide"></a>

### `Slide`

`class` `dataclass` | [game/campaign/story.py:183](../../game/campaign/story.py#L183)

Decorators: `@dataclass(frozen=True)`

```python
class Slide
```

Один слайд: заголовок, текст и подпись иллюстрации.

**Attributes**

| Name | Type | Default | Description |
|---|---|---|---|
| [`key`](#slide-key) | `str` |  |  |
| [`kind`](#slide-kind) | `str` |  |  |
| [`title`](#slide-title) | `str` |  |  |
| [`text`](#slide-text) | `str` |  |  |
| [`art`](#slide-art) | `str` |  |  |
| [`footer`](#slide-footer) | `str` | `''` |  |
| [`accent`](#slide-accent) | `str` | `'gold'` |  |
| [`image`](#slide-image) | `str` | `''` |  |

**Members**

| Member | Kind | Summary |
|---|---|---|
| [`kind_label`](#slide-kind_label) | property | Подпись типа слайда из конфига. |

<a id="slide-kind_label"></a>

#### `Slide.kind_label`

`property` | [game/campaign/story.py:196](../../game/campaign/story.py#L196)

Decorators: `@property`

```python
def kind_label(self) -> str
```

Подпись типа слайда из конфига.

**Returns:** `str`

---

## Functions

<a id="intro_slides"></a>

### `intro_slides`

`function` | [game/campaign/story.py:281](../../game/campaign/story.py#L281)

```python
def intro_slides(state: GameState) -> list[Slide]
```

Пролог перед первой партией. Зависит от стартового состояния.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `state` | `GameState` |  |  |

**Returns:** `list[Slide]`

*Calls:* [`render`](game.core.content.py.md#render)

*Called by:* [`App.new_game`](game.presentation.app.py.md#app-new_game)

---

<a id="report_slides"></a>

### `report_slides`

`function` | [game/campaign/story.py:500](../../game/campaign/story.py#L500)

```python
def report_slides(state: GameState) -> list[Slide]
```

Доклады текущего хода. Список вычисляется при каждом вызове.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `state` | `GameState` |  |  |

**Returns:** `list[Slide]`

*Called by:* [`turn_slides`](#turn_slides), [`App.show_turn_reports`](game.presentation.app.py.md#app-show_turn_reports)

---

<a id="turn_slides"></a>

### `turn_slides`

`function` | [game/campaign/story.py:523](../../game/campaign/story.py#L523)

```python
def turn_slides(state: GameState) -> list[Slide]
```

Единая точка входа: что показать в начале хода.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `state` | `GameState` |  |  |

**Returns:** `list[Slide]`

*Calls:* [`report_slides`](#report_slides)

---

## Constants

<a id="default_story"></a>

### `DEFAULT_STORY`

`constant` | [game/campaign/story.py:30](../../game/campaign/story.py#L30)

```python
DEFAULT_STORY: dict[str, Any] = load_packaged('story')
```

---

<a id="default_council_coats"></a>

### `DEFAULT_COUNCIL_COATS`

`constant` | [game/campaign/story.py:31](../../game/campaign/story.py#L31)

```python
DEFAULT_COUNCIL_COATS = ('player', 'raven', 'gallen', 'russy')
```

---

<a id="story"></a>

### `STORY`

`constant` | [game/campaign/story.py:165](../../game/campaign/story.py#L165)

```python
STORY
```

---

<a id="council_coats"></a>

### `COUNCIL_COATS`

`constant` | [game/campaign/story.py:171](../../game/campaign/story.py#L171)

```python
COUNCIL_COATS: tuple[str, ...] = tuple((str(key) for key in STORY.get('council_coats', DEFAULT_COUNCIL_COATS)))
```

---

<a id="kinds"></a>

### `KINDS`

`constant` | [game/campaign/story.py:174](../../game/campaign/story.py#L174)

```python
KINDS = STORY['kinds']
```

---

<a id="thresholds"></a>

### `THRESHOLDS`

`constant` | [game/campaign/story.py:175](../../game/campaign/story.py#L175)

```python
THRESHOLDS = STORY['thresholds']
```

---

<a id="intro"></a>

### `INTRO`

`constant` | [game/campaign/story.py:176](../../game/campaign/story.py#L176)

```python
INTRO = STORY['intro']
```

---

<a id="reports"></a>

### `REPORTS`

`constant` | [game/campaign/story.py:177](../../game/campaign/story.py#L177)

```python
REPORTS = STORY['reports']
```

---

<a id="alarms"></a>

### `ALARMS`

`constant` | [game/campaign/story.py:178](../../game/campaign/story.py#L178)

```python
ALARMS = REPORTS['alarms']
```

---

<a id="advice"></a>

### `ADVICE`

`constant` | [game/campaign/story.py:179](../../game/campaign/story.py#L179)

```python
ADVICE = REPORTS['advice']
```

---
