# `game.core.storage`

> Source: [game/core/storage.py:1](../../game/core/storage.py#L1) | language `py` | coverage 100.0% | [API index](../index.md)

Расположение пользовательских данных: сохранений и настроек.

По умолчанию всё лежит в каталоге ``data/`` рядом с проектом. Для тестов и
нестандартных установок путь переопределяется переменной ``PEPEL_DATA_DIR``.
Каталог создаётся лениво, при первом обращении.

## Contents

- **Functions:** [`data_dir`](#data_dir), [`saves_dir`](#saves_dir), [`settings_path`](#settings_path), [`write_json_atomic`](#write_json_atomic)
- **Constants:** [`PROJECT_ROOT`](#project_root)

## Call Graph

Solid arrows stay in this module, dashed arrows leave it.

```mermaid
flowchart LR
    n_game_core_storage_py__saves_dir(["saves_dir"])
    n_game_core_storage_py__data_dir(["data_dir"])
    n_game_core_storage_py__settings_path(["settings_path"])
    n_game_core_storage_py__saves_dir --> n_game_core_storage_py__data_dir
    n_game_core_storage_py__settings_path --> n_game_core_storage_py__data_dir
```

## Functions

<a id="data_dir"></a>

### `data_dir`

`function` | [game/core/storage.py:18](../../game/core/storage.py#L18)

```python
def data_dir() -> Path
```

Корневой каталог данных (создаётся при обращении).

**Returns:** `Path`

*Called by:* [`saves_dir`](#saves_dir), [`settings_path`](#settings_path)

---

<a id="saves_dir"></a>

### `saves_dir`

`function` | [game/core/storage.py:27](../../game/core/storage.py#L27)

```python
def saves_dir() -> Path
```

Каталог слотов сохранений (создаётся при обращении).

**Returns:** `Path`

*Calls:* [`data_dir`](#data_dir)

*Called by:* [`SaveRepository.directory`](game.campaign.saves.py.md#saverepository-directory), [`SavesScreen.draw`](game.screens.core.saves.py.md#savesscreen-draw)

---

<a id="settings_path"></a>

### `settings_path`

`function` | [game/core/storage.py:35](../../game/core/storage.py#L35)

```python
def settings_path() -> Path
```

Путь к файлу пользовательских настроек.

**Returns:** `Path`

*Calls:* [`data_dir`](#data_dir)

*Called by:* [`SettingsStore.path`](game.core.settings.py.md#settingsstore-path)

---

<a id="write_json_atomic"></a>

### `write_json_atomic`

`function` | [game/core/storage.py:41](../../game/core/storage.py#L41)

```python
def write_json_atomic(path: Path, payload: Any) -> None
```

Пишет JSON во временный файл и атомарно заменяет ``path``.

Временный файл удаляется при любой ошибке, поэтому рядом с сохранением
не остаётся мусора. Исключение пробрасывается вызывающему коду: он решает,
показать ошибку игроку (сохранения) или молча продолжить (настройки).

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `path` | `Path` |  |  |
| `payload` | `Any` |  |  |

*Called by:* [`SaveRepository.save`](game.campaign.saves.py.md#saverepository-save), [`SettingsStore.save`](game.core.settings.py.md#settingsstore-save)

---

## Constants

<a id="project_root"></a>

### `PROJECT_ROOT`

`constant` | [game/core/storage.py:15](../../game/core/storage.py#L15)

```python
PROJECT_ROOT = Path(__file__).resolve().parent.parent.parent
```

---
