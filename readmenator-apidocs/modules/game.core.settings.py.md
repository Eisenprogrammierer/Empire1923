# `game.core.settings`

> Source: [game/core/settings.py:1](../../game/core/settings.py#L1) | language `py` | coverage 100.0% | [API index](../index.md)

Пользовательские настройки (в первую очередь полноэкранный режим).

Файл маленький и необязательный: любая ошибка чтения приводит к настройкам
по умолчанию, чтобы игра могла запуститься.

## Contents

- **Classes:** [`Settings`](#settings), [`SettingsStore`](#settingsstore)
- **Functions:** [`load_settings`](#load_settings), [`save_settings`](#save_settings)

## Type Diagram

```mermaid
classDiagram
    direction LR
    class Settings
    Settings : bool fullscreen
    Settings : to_dict()
    Settings : from_dict()
    class SettingsStore
    SettingsStore : __init__()
    SettingsStore : path()
    SettingsStore : load()
    SettingsStore : save()
```

## Call Graph

Solid arrows stay in this module, dashed arrows leave it.

```mermaid
flowchart LR
    n_game_core_settings_py__SettingsStore_load(["SettingsStore.load"])
    n_game_core_settings_py__Settings(["Settings"])
    n_game_core_settings_py__Settings_from_dict(["Settings.from_dict"])
    n_game_core_settings_py__SettingsStore_save(["SettingsStore.save"])
    n_game_core_settings_py__Settings_to_dict(["Settings.to_dict"])
    n_game_core_settings_py__SettingsStore_path(["SettingsStore.path"])
    n_game_core_storage_py__settings_path["storage.settings_path"]
    n_game_core_storage_py__write_json_atomic["storage.write_json_atomic"]
    n_game_core_settings_py__SettingsStore_load --> n_game_core_settings_py__Settings
    n_game_core_settings_py__SettingsStore_load --> n_game_core_settings_py__Settings_from_dict
    n_game_core_settings_py__SettingsStore_save --> n_game_core_settings_py__Settings_to_dict
    n_game_core_settings_py__SettingsStore_path -.-> n_game_core_storage_py__settings_path
    n_game_core_settings_py__SettingsStore_save -.-> n_game_core_storage_py__write_json_atomic
```

## Classes

<a id="settings"></a>

### `Settings`

`class` `dataclass` | [game/core/settings.py:17](../../game/core/settings.py#L17)

Decorators: `@dataclass`

```python
class Settings
```

Пользовательские настройки, сохраняемые между запусками.

**Attributes**

| Name | Type | Default | Description |
|---|---|---|---|
| [`fullscreen`](#settings-fullscreen) | `bool` | `False` |  |

**Members**

| Member | Kind | Summary |
|---|---|---|
| [`to_dict`](#settings-to_dict) | method | Настройки в формате JSON. |
| [`from_dict`](#settings-from_dict) | classmethod | Безопасно читает настройки из произвольного JSON-значения. |

<a id="settings-to_dict"></a>

#### `Settings.to_dict`

`method` | [game/core/settings.py:22](../../game/core/settings.py#L22)

```python
def to_dict(self) -> dict[str, object]
```

Настройки в формате JSON.

**Returns:** `dict[str, object]`

*Called by:* [`SettingsStore.save`](#settingsstore-save)

<a id="settings-from_dict"></a>

#### `Settings.from_dict`

`classmethod` | [game/core/settings.py:28](../../game/core/settings.py#L28)

Decorators: `@classmethod`

```python
def from_dict(cls, data: object) -> Settings
```

Безопасно читает настройки из произвольного JSON-значения.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `data` | `object` |  |  |

**Returns:** `Settings`

*Called by:* [`SettingsStore.load`](#settingsstore-load)

---

<a id="settingsstore"></a>

### `SettingsStore`

`class` | [game/core/settings.py:37](../../game/core/settings.py#L37)

```python
class SettingsStore
```

Файловое хранилище пользовательских настроек.

``path=None`` означает стандартный `[`settings_path`](game.core.storage.py.md#settings_path)` на момент вызова;
явный путь используется тестами и альтернативными профилями.

**Members**

| Member | Kind | Summary |
|---|---|---|
| [`__init__`](#settingsstore-__init__) | constructor | Создаёт хранилище; ``None`` разрешает путь настроек лениво. |
| [`path`](#settingsstore-path) | property | Путь к JSON-файлу настроек. |
| [`load`](#settingsstore-load) | method | Читает настройки; любая ошибка даёт значения по умолчанию. |
| [`save`](#settingsstore-save) | method | Атомарно записывает настройки; ошибки не роняют игру. |

<a id="settingsstore-__init__"></a>

#### `SettingsStore.__init__`

`constructor` | [game/core/settings.py:44](../../game/core/settings.py#L44)

```python
def __init__(self, path: str | Path | None = None) -> None
```

Создаёт хранилище; ``None`` разрешает путь настроек лениво.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `path` | `str \| Path \| None` | `None` |  |

*Called by:* [`App.__init__`](game.presentation.app.py.md#app-__init__)

<a id="settingsstore-path"></a>

#### `SettingsStore.path`

`property` | [game/core/settings.py:50](../../game/core/settings.py#L50)

Decorators: `@property`

```python
def path(self) -> Path
```

Путь к JSON-файлу настроек.

**Returns:** `Path`

*Calls:* [`settings_path`](game.core.storage.py.md#settings_path)

<a id="settingsstore-load"></a>

#### `SettingsStore.load`

`method` | [game/core/settings.py:55](../../game/core/settings.py#L55)

```python
def load(self) -> Settings
```

Читает настройки; любая ошибка даёт значения по умолчанию.

**Returns:** `Settings`

*Calls:* [`Settings`](#settings), [`Settings.from_dict`](#settings-from_dict)

*Called by:* [`App.__init__`](game.presentation.app.py.md#app-__init__)

<a id="settingsstore-save"></a>

#### `SettingsStore.save`

`method` | [game/core/settings.py:64](../../game/core/settings.py#L64)

```python
def save(self, settings: Settings) -> bool
```

Атомарно записывает настройки; ошибки не роняют игру.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `settings` | `Settings` |  |  |

**Returns:** `bool`

*Calls:* [`Settings.to_dict`](#settings-to_dict), [`write_json_atomic`](game.core.storage.py.md#write_json_atomic)

*Called by:* [`App.set_fullscreen`](game.presentation.app.py.md#app-set_fullscreen)

---

## Functions

<a id="load_settings"></a>

### `load_settings`

`function` | [game/core/settings.py:78](../../game/core/settings.py#L78)

```python
def load_settings() -> Settings
```

Читает настройки из хранилища по умолчанию.

**Returns:** `Settings`

---

<a id="save_settings"></a>

### `save_settings`

`function` | [game/core/settings.py:84](../../game/core/settings.py#L84)

```python
def save_settings(settings: Settings) -> bool
```

Атомарно записывает настройки в хранилище по умолчанию.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `settings` | `Settings` |  |  |

**Returns:** `bool`

---
