# `game.campaign.saves`

> Source: [game/campaign/saves.py:1](../../game/campaign/saves.py#L1) | language `py` | coverage 100.0% | [API index](../index.md)

JSON-сохранения партии в четыре слота: авто + три ручных.

Формат файла::

    {
      "version": 1,
      "saved_at": "2026-12-12T18:00:00+03:00",
      "phase": "map",
      "intro_seen": true,
      "state": { ... GameState.to_dict() ... }
    }

Запись атомарная (временный файл + ``os.replace``), а загрузка тщательно
проверяет данные и превращает любую порчу в понятную `[`SaveError`](#saveerror)`.

## Contents

- **Classes:** [`SaveInfo`](#saveinfo), [`LoadedGame`](#loadedgame), [`SaveRepository`](#saverepository)
- **Exceptions:** [`SaveError`](#saveerror)
- **Functions:** [`save_path`](#save_path), [`list_saves`](#list_saves), [`get_save`](#get_save), [`latest_save`](#latest_save), [`save_game`](#save_game), [`load_game`](#load_game), [`delete_save`](#delete_save), [`autosave`](#autosave)
- **Constants:** [`SAVE_VERSION`](#save_version), [`SAVE_PHASES`](#save_phases), [`AUTO_SLOT`](#auto_slot), [`MANUAL_SLOTS`](#manual_slots), [`ALL_SLOTS`](#all_slots), [`SLOT_LABELS`](#slot_labels)

## Type Diagram

```mermaid
classDiagram
    direction LR
    class SaveError
    <<exception>> SaveError
    class SaveInfo
    SaveInfo : str slot
    SaveInfo : str title
    SaveInfo : int turn
    SaveInfo : str date_label
    SaveInfo : str saved_at
    SaveInfo : str phase
    SaveInfo : float money
    SaveInfo : Path path
    SaveInfo : slot_label()
    SaveInfo : saved_at_label()
    class LoadedGame
    LoadedGame : GameState state
    LoadedGame : str phase
    LoadedGame : bool intro_seen
    LoadedGame : SaveInfo info
    class SaveRepository
    SaveRepository : __init__()
    SaveRepository : directory()
    SaveRepository : path()
    SaveRepository : list()
    SaveRepository : get()
    SaveRepository : latest()
    SaveRepository : save()
    SaveRepository : load()
    SaveRepository : delete()
    SaveRepository : autosave()
```

## Call Graph

Solid arrows stay in this module, dashed arrows leave it.

```mermaid
flowchart LR
    n_game_campaign_saves_py__SaveRepository_get(["SaveRepository.get"])
    n_game_campaign_saves_py__SaveRepository_path(["SaveRepository.path"])
    n_game_campaign_saves_py__SaveRepository_save(["SaveRepository.save"])
    n_game_campaign_saves_py__SaveError(["SaveError"])
    n_game_campaign_saves_py__SaveRepository_load(["SaveRepository.load"])
    n_game_campaign_saves_py__LoadedGame(["LoadedGame"])
    n_game_campaign_saves_py__SaveRepository_delete(["SaveRepository.delete"])
    n_game_campaign_saves_py__SaveRepository_autosave(["SaveRepository.autosave"])
    n_game_campaign_saves_py__SaveRepository_directory(["SaveRepository.directory"])
    n_game_core_storage_py__saves_dir["storage.saves_dir"]
    n_game_campaign_state_serialization_py__GameStateSerialization_to_dict["serialization.GameStateSerialization.to_dict"]
    n_game_core_storage_py__write_json_atomic["storage.write_json_atomic"]
    n_game_campaign_state_serialization_py__GameStateSerialization_from_dict["serialization.GameStateSerialization.from_dict"]
    n_game_campaign_saves_py__SaveRepository_get --> n_game_campaign_saves_py__SaveRepository_path
    n_game_campaign_saves_py__SaveRepository_save --> n_game_campaign_saves_py__SaveError
    n_game_campaign_saves_py__SaveRepository_save --> n_game_campaign_saves_py__SaveRepository_path
    n_game_campaign_saves_py__SaveRepository_load --> n_game_campaign_saves_py__LoadedGame
    n_game_campaign_saves_py__SaveRepository_load --> n_game_campaign_saves_py__SaveError
    n_game_campaign_saves_py__SaveRepository_load --> n_game_campaign_saves_py__SaveRepository_path
    n_game_campaign_saves_py__SaveRepository_delete --> n_game_campaign_saves_py__SaveError
    n_game_campaign_saves_py__SaveRepository_delete --> n_game_campaign_saves_py__SaveRepository_path
    n_game_campaign_saves_py__SaveRepository_autosave --> n_game_campaign_saves_py__SaveRepository_save
    n_game_campaign_saves_py__SaveRepository_directory -.-> n_game_core_storage_py__saves_dir
    n_game_campaign_saves_py__SaveRepository_save -.-> n_game_campaign_state_serialization_py__GameStateSerialization_to_dict
    n_game_campaign_saves_py__SaveRepository_save -.-> n_game_core_storage_py__write_json_atomic
    n_game_campaign_saves_py__SaveRepository_load -.-> n_game_campaign_state_serialization_py__GameStateSerialization_from_dict
```

## Classes

<a id="saveinfo"></a>

### `SaveInfo`

`class` `dataclass` | [game/campaign/saves.py:64](../../game/campaign/saves.py#L64)

Decorators: `@dataclass(frozen=True)`

```python
class SaveInfo
```

Краткое описание слота для экрана сохранений.

**Attributes**

| Name | Type | Default | Description |
|---|---|---|---|
| [`slot`](#saveinfo-slot) | `str` |  |  |
| [`title`](#saveinfo-title) | `str` |  |  |
| [`turn`](#saveinfo-turn) | `int` |  |  |
| [`date_label`](#saveinfo-date_label) | `str` |  |  |
| [`saved_at`](#saveinfo-saved_at) | `str` |  |  |
| [`phase`](#saveinfo-phase) | `str` |  |  |
| [`money`](#saveinfo-money) | `float` |  |  |
| [`path`](#saveinfo-path) | `Path` |  |  |

**Members**

| Member | Kind | Summary |
|---|---|---|
| [`slot_label`](#saveinfo-slot_label) | property | Человекочитаемое имя слота. |
| [`saved_at_label`](#saveinfo-saved_at_label) | property | Дата сохранения без секунд и часового пояса. |

<a id="saveinfo-slot_label"></a>

#### `SaveInfo.slot_label`

`property` | [game/campaign/saves.py:77](../../game/campaign/saves.py#L77)

Decorators: `@property`

```python
def slot_label(self) -> str
```

Человекочитаемое имя слота.

**Returns:** `str`

<a id="saveinfo-saved_at_label"></a>

#### `SaveInfo.saved_at_label`

`property` | [game/campaign/saves.py:83](../../game/campaign/saves.py#L83)

Decorators: `@property`

```python
def saved_at_label(self) -> str
```

Дата сохранения без секунд и часового пояса.

**Returns:** `str`

---

<a id="loadedgame"></a>

### `LoadedGame`

`class` `dataclass` | [game/campaign/saves.py:90](../../game/campaign/saves.py#L90)

Decorators: `@dataclass`

```python
class LoadedGame
```

Результат загрузки: состояние, фаза и описание слота.

**Attributes**

| Name | Type | Default | Description |
|---|---|---|---|
| [`state`](#loadedgame-state) | `GameState` |  |  |
| [`phase`](#loadedgame-phase) | `str` |  |  |
| [`intro_seen`](#loadedgame-intro_seen) | `bool` |  |  |
| [`info`](#loadedgame-info) | `SaveInfo` |  |  |

---

<a id="saverepository"></a>

### `SaveRepository`

`class` | [game/campaign/saves.py:105](../../game/campaign/saves.py#L105)

```python
class SaveRepository
```

Файловое хранилище слотов сохранений.

Экземпляр инкапсулирует каталог и операции над слотами. По умолчанию
каталог берётся из `[`saves_dir`](game.core.storage.py.md#saves_dir)` на момент вызова, поэтому переменная
``PEPEL_DATA_DIR`` продолжает работать. Явный `[`directory`](#saverepository-directory)` удобен для
тестов и альтернативных профилей.

**Members**

| Member | Kind | Summary |
|---|---|---|
| [`__init__`](#saverepository-__init__) | constructor | Создаёт хранилище; ``None`` разрешает каталог слотов лениво. |
| [`directory`](#saverepository-directory) | property | Каталог слотов (создаётся при обращении). |
| [`path`](#saverepository-path) | method | Путь к JSON-файлу слота с проверкой имени. |
| [`list`](#saverepository-list) | method | Все корректные сохранения, свежие сверху; битые пропускаются. |
| [`get`](#saverepository-get) | method | Описание слота или ``None``, если файла нет/он повреждён. |
| [`latest`](#saverepository-latest) | method | Самый свежий корректный слот или ``None``. |
| [`save`](#saverepository-save) | method | Атомарно сохраняет партию и возвращает описание слота. |
| [`load`](#saverepository-load) | method | Загружает состояние, фазу и признак просмотра пролога. |
| [`delete`](#saverepository-delete) | method | Удаляет слот; ``False`` — если файла уже не было. |
| [`autosave`](#saverepository-autosave) | method | Сохраняет партию в автослот. |

<a id="saverepository-__init__"></a>

#### `SaveRepository.__init__`

`constructor` | [game/campaign/saves.py:114](../../game/campaign/saves.py#L114)

```python
def __init__(self, directory: str | Path | None = None) -> None
```

Создаёт хранилище; ``None`` разрешает каталог слотов лениво.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `directory` | `str \| Path \| None` | `None` |  |

*Called by:* [`App.__init__`](game.presentation.app.py.md#app-__init__)

<a id="saverepository-directory"></a>

#### `SaveRepository.directory`

`property` | [game/campaign/saves.py:120](../../game/campaign/saves.py#L120)

Decorators: `@property`

```python
def directory(self) -> Path
```

Каталог слотов (создаётся при обращении).

**Returns:** `Path`

*Calls:* [`saves_dir`](game.core.storage.py.md#saves_dir)

<a id="saverepository-path"></a>

#### `SaveRepository.path`

`method` | [game/campaign/saves.py:127](../../game/campaign/saves.py#L127)

```python
def path(self, slot: str) -> Path
```

Путь к JSON-файлу слота с проверкой имени.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `slot` | `str` |  |  |

**Returns:** `Path`

*Called by:* [`SaveRepository.delete`](#saverepository-delete), [`SaveRepository.get`](#saverepository-get), [`SaveRepository.load`](#saverepository-load), [`SaveRepository.save`](#saverepository-save)

<a id="saverepository-list"></a>

#### `SaveRepository.list`

`method` | [game/campaign/saves.py:188](../../game/campaign/saves.py#L188)

```python
def list(self) -> list[SaveInfo]
```

Все корректные сохранения, свежие сверху; битые пропускаются.

**Returns:** `list[SaveInfo]`

<a id="saverepository-get"></a>

#### `SaveRepository.get`

`method` | [game/campaign/saves.py:208](../../game/campaign/saves.py#L208)

```python
def get(self, slot: str) -> SaveInfo | None
```

Описание слота или ``None``, если файла нет/он повреждён.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `slot` | `str` |  |  |

**Returns:** `SaveInfo | None`

*Calls:* [`SaveRepository.path`](#saverepository-path)

<a id="saverepository-latest"></a>

#### `SaveRepository.latest`

`method` | [game/campaign/saves.py:224](../../game/campaign/saves.py#L224)

```python
def latest(self) -> SaveInfo | None
```

Самый свежий корректный слот или ``None``.

**Returns:** `SaveInfo | None`

*Called by:* [`App.continue_game`](game.presentation.app.py.md#app-continue_game), [`App.has_saves`](game.presentation.app.py.md#app-has_saves)

<a id="saverepository-save"></a>

#### `SaveRepository.save`

`method` | [game/campaign/saves.py:230](../../game/campaign/saves.py#L230)

```python
def save(self, state: GameState, slot: str, *, phase: str = 'map', intro_seen: bool = True) -> SaveInfo
```

Атомарно сохраняет партию и возвращает описание слота.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `state` | `GameState` |  |  |
| `slot` | `str` |  |  |
| `phase` | `str` | `'map'` |  |
| `intro_seen` | `bool` | `True` |  |

**Returns:** `SaveInfo`

**Raises**

- [`SaveError`](#saveerror): (raised in the body, not documented)

*Calls:* [`SaveError`](#saveerror), [`SaveRepository.path`](#saverepository-path), [`GameStateSerialization.to_dict`](game.campaign.state.serialization.py.md#gamestateserialization-to_dict), [`write_json_atomic`](game.core.storage.py.md#write_json_atomic)

*Called by:* [`SaveRepository.autosave`](#saverepository-autosave), [`App.save_slot`](game.presentation.app.py.md#app-save_slot)

<a id="saverepository-load"></a>

#### `SaveRepository.load`

`method` | [game/campaign/saves.py:256](../../game/campaign/saves.py#L256)

```python
def load(self, slot: str) -> LoadedGame
```

Загружает состояние, фазу и признак просмотра пролога.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `slot` | `str` |  |  |

**Returns:** `LoadedGame`

**Raises**

- [`SaveError`](#saveerror): (raised in the body, not documented)

*Calls:* [`LoadedGame`](#loadedgame), [`SaveError`](#saveerror), [`SaveRepository.path`](#saverepository-path), [`GameStateSerialization.from_dict`](game.campaign.state.serialization.py.md#gamestateserialization-from_dict)

*Called by:* [`App.load_slot`](game.presentation.app.py.md#app-load_slot)

<a id="saverepository-delete"></a>

#### `SaveRepository.delete`

`method` | [game/campaign/saves.py:287](../../game/campaign/saves.py#L287)

```python
def delete(self, slot: str) -> bool
```

Удаляет слот; ``False`` — если файла уже не было.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `slot` | `str` |  |  |

**Returns:** `bool`

**Raises**

- [`SaveError`](#saveerror): (raised in the body, not documented)

*Calls:* [`SaveError`](#saveerror), [`SaveRepository.path`](#saverepository-path)

<a id="saverepository-autosave"></a>

#### `SaveRepository.autosave`

`method` | [game/campaign/saves.py:299](../../game/campaign/saves.py#L299)

```python
def autosave(self, state: GameState, *, phase: str = 'map') -> SaveInfo
```

Сохраняет партию в автослот.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `state` | `GameState` |  |  |
| `phase` | `str` | `'map'` |  |

**Returns:** `SaveInfo`

*Calls:* [`SaveRepository.save`](#saverepository-save)

---

## Exceptions

<a id="saveerror"></a>

### `SaveError`

`exception` | [game/campaign/saves.py:59](../../game/campaign/saves.py#L59)

```python
class SaveError(Exception)
```

Bases: `Exception`

Понятная игроку ошибка сохранения/загрузки.

---

## Functions

<a id="save_path"></a>

### `save_path`

`function` | [game/campaign/saves.py:308](../../game/campaign/saves.py#L308)

```python
def save_path(slot: str) -> Path
```

Путь к файлу слота в хранилище по умолчанию.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `slot` | `str` |  |  |

**Returns:** `Path`

---

<a id="list_saves"></a>

### `list_saves`

`function` | [game/campaign/saves.py:314](../../game/campaign/saves.py#L314)

```python
def list_saves() -> list[SaveInfo]
```

Сохранения по умолчанию, свежие сверху.

**Returns:** `list[SaveInfo]`

---

<a id="get_save"></a>

### `get_save`

`function` | [game/campaign/saves.py:320](../../game/campaign/saves.py#L320)

```python
def get_save(slot: str) -> SaveInfo | None
```

Описание слота по умолчанию или ``None``.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `slot` | `str` |  |  |

**Returns:** `SaveInfo | None`

---

<a id="latest_save"></a>

### `latest_save`

`function` | [game/campaign/saves.py:326](../../game/campaign/saves.py#L326)

```python
def latest_save() -> SaveInfo | None
```

Самый свежий слот по умолчанию или ``None``.

**Returns:** `SaveInfo | None`

---

<a id="save_game"></a>

### `save_game`

`function` | [game/campaign/saves.py:332](../../game/campaign/saves.py#L332)

```python
def save_game(state: GameState, slot: str, *, phase: str = 'map', intro_seen: bool = True) -> SaveInfo
```

Сохраняет партию в хранилище по умолчанию.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `state` | `GameState` |  |  |
| `slot` | `str` |  |  |
| `phase` | `str` | `'map'` |  |
| `intro_seen` | `bool` | `True` |  |

**Returns:** `SaveInfo`

---

<a id="load_game"></a>

### `load_game`

`function` | [game/campaign/saves.py:346](../../game/campaign/saves.py#L346)

```python
def load_game(slot: str) -> LoadedGame
```

Загружает слот из хранилища по умолчанию.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `slot` | `str` |  |  |

**Returns:** `LoadedGame`

---

<a id="delete_save"></a>

### `delete_save`

`function` | [game/campaign/saves.py:352](../../game/campaign/saves.py#L352)

```python
def delete_save(slot: str) -> bool
```

Удаляет слот из хранилища по умолчанию.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `slot` | `str` |  |  |

**Returns:** `bool`

---

<a id="autosave"></a>

### `autosave`

`function` | [game/campaign/saves.py:358](../../game/campaign/saves.py#L358)

```python
def autosave(state: GameState, *, phase: str = 'map') -> SaveInfo
```

Сохраняет партию в автослот по умолчанию.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `state` | `GameState` |  |  |
| `phase` | `str` | `'map'` |  |

**Returns:** `SaveInfo`

---

## Constants

<a id="save_version"></a>

### `SAVE_VERSION`

`constant` | [game/campaign/saves.py:29](../../game/campaign/saves.py#L29)

```python
SAVE_VERSION = 1
```

---

<a id="save_phases"></a>

### `SAVE_PHASES`

`constant` | [game/campaign/saves.py:30](../../game/campaign/saves.py#L30)

```python
SAVE_PHASES
```

---

<a id="auto_slot"></a>

### `AUTO_SLOT`

`constant` | [game/campaign/saves.py:46](../../game/campaign/saves.py#L46)

```python
AUTO_SLOT = 'auto'
```

---

<a id="manual_slots"></a>

### `MANUAL_SLOTS`

`constant` | [game/campaign/saves.py:47](../../game/campaign/saves.py#L47)

```python
MANUAL_SLOTS = ('slot1', 'slot2', 'slot3')
```

---

<a id="all_slots"></a>

### `ALL_SLOTS`

`constant` | [game/campaign/saves.py:48](../../game/campaign/saves.py#L48)

```python
ALL_SLOTS = (AUTO_SLOT, *MANUAL_SLOTS)
```

---

<a id="slot_labels"></a>

### `SLOT_LABELS`

`constant` | [game/campaign/saves.py:49](../../game/campaign/saves.py#L49)

```python
SLOT_LABELS
```

---
