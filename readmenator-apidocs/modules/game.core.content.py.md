# `game.core.content`

> Source: [game/core/content.py:1](../../game/core/content.py#L1) | language `py` | coverage 100.0% | [API index](../index.md)

Загрузка игровых данных из JSON с фоллбеком на встроенные значения.

Все игровые сущности (державы, провинции, войска, заклинания, правила,
слайды, тексты) живут в каталоге ``configs/`` рядом с проектом. Упакованные
снимки ``game/defaults/*.json`` — безопасный фоллбек: если файла нет, он
повреждён или не является JSON-объектом, игра продолжает работать на
снимке и пишет предупреждение в лог.

Каталог можно переопределить переменной окружения ``PEPEL_CONFIG_DIR``.
Частичный JSON объединяется со снимком рекурсивно, поэтому в конфиге
достаточно указать только изменяемые поля.

## Contents

- **Classes:** [`ConfigLoader`](#configloader)
- **Functions:** [`config_dir`](#config_dir), [`defaults_dir`](#defaults_dir), [`read_json_object`](#read_json_object), [`load_packaged`](#load_packaged), [`load_shipped`](#load_shipped), [`deep_merge`](#deep_merge), [`warnings`](#warnings), [`reset_warnings`](#reset_warnings), [`warn`](#warn), [`load_config`](#load_config), [`load_validated`](#load_validated), [`render`](#render)
- **Constants:** [`LOGGER`](#logger), [`T`](#t), [`PROJECT_ROOT`](#project_root)

## Call Graph

Solid arrows stay in this module, dashed arrows leave it.

```mermaid
flowchart LR
    n_game_core_content_py__load_packaged(["load_packaged"])
    n_game_core_content_py__defaults_dir(["defaults_dir"])
    n_game_core_content_py__read_json_object(["read_json_object"])
    n_game_core_content_py__load_shipped(["load_shipped"])
    n_game_core_content_py__config_dir(["config_dir"])
    n_game_core_content_py__deep_merge(["deep_merge"])
    n_game_core_content_py__ConfigLoader_directory(["ConfigLoader.directory"])
    n_game_core_content_py__ConfigLoader_load(["ConfigLoader.load"])
    n_game_core_content_py__ConfigLoader_warn(["ConfigLoader.warn"])
    n_game_core_content_py__ConfigLoader_load_validated(["ConfigLoader.load_validated"])
    n_game_core_content_py__load_packaged --> n_game_core_content_py__defaults_dir
    n_game_core_content_py__load_packaged --> n_game_core_content_py__read_json_object
    n_game_core_content_py__load_shipped --> n_game_core_content_py__config_dir
    n_game_core_content_py__load_shipped --> n_game_core_content_py__deep_merge
    n_game_core_content_py__load_shipped --> n_game_core_content_py__load_packaged
    n_game_core_content_py__load_shipped --> n_game_core_content_py__read_json_object
    n_game_core_content_py__ConfigLoader_directory --> n_game_core_content_py__config_dir
    n_game_core_content_py__ConfigLoader_load --> n_game_core_content_py__ConfigLoader_warn
    n_game_core_content_py__ConfigLoader_load --> n_game_core_content_py__deep_merge
    n_game_core_content_py__ConfigLoader_load_validated --> n_game_core_content_py__ConfigLoader_load
    n_game_core_content_py__ConfigLoader_load_validated --> n_game_core_content_py__ConfigLoader_warn
```

## Classes

<a id="configloader"></a>

### `ConfigLoader`

`class` | [game/core/content.py:115](../../game/core/content.py#L115)

```python
class ConfigLoader
```

Загрузчик JSON-конфигов с фоллбеком и журналом предупреждений.

Экземпляр хранит собственный журнал, поэтому тесты и вложенные загрузчики
не смешивают диагностику. ``directory=None`` означает «каталог из
``PEPEL_CONFIG_DIR`` на момент вызова».

**Members**

| Member | Kind | Summary |
|---|---|---|
| [`__init__`](#configloader-__init__) | constructor | Создаёт загрузчик; ``None`` выбирает `[`config_dir`](#config_dir)` при каждом вызове. |
| [`directory`](#configloader-directory) | property | Каталог конфигов: явный путь или `[`config_dir`](#config_dir)`. |
| [`warnings`](#configloader-warnings) | method | Накопленные предупреждения в порядке поступления. |
| [`reset_warnings`](#configloader-reset_warnings) | method | Очищает журнал предупреждений. |
| [`warn`](#configloader-warn) | method | Запоминает предупреждение и дублирует его в лог. |
| [`load`](#configloader-load) | method | Читает ``<name>.json`` и рекурсивно накладывает на `[`default`](game.world.rules.py.md#recruitquantityrules-default)`. |
| [`load_validated`](#configloader-load_validated) | method | Загружает конфиг, проверяет парсером и откатывается на `[`default`](game.world.rules.py.md#recruitquantityrules-default)`. |

<a id="configloader-__init__"></a>

#### `ConfigLoader.__init__`

`constructor` | [game/core/content.py:123](../../game/core/content.py#L123)

```python
def __init__(self, directory: str | Path | None = None) -> None
```

Создаёт загрузчик; ``None`` выбирает `[`config_dir`](#config_dir)` при каждом вызове.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `directory` | `str \| Path \| None` | `None` |  |

<a id="configloader-directory"></a>

#### `ConfigLoader.directory`

`property` | [game/core/content.py:130](../../game/core/content.py#L130)

Decorators: `@property`

```python
def directory(self) -> Path
```

Каталог конфигов: явный путь или `[`config_dir`](#config_dir)`.

**Returns:** `Path`

*Calls:* [`config_dir`](#config_dir)

<a id="configloader-warnings"></a>

#### `ConfigLoader.warnings`

`method` | [game/core/content.py:135](../../game/core/content.py#L135)

```python
def warnings(self) -> tuple[str, ...]
```

Накопленные предупреждения в порядке поступления.

**Returns:** `tuple[str, ...]`

<a id="configloader-reset_warnings"></a>

#### `ConfigLoader.reset_warnings`

`method` | [game/core/content.py:140](../../game/core/content.py#L140)

```python
def reset_warnings(self) -> None
```

Очищает журнал предупреждений.

<a id="configloader-warn"></a>

#### `ConfigLoader.warn`

`method` | [game/core/content.py:145](../../game/core/content.py#L145)

```python
def warn(self, message: str) -> None
```

Запоминает предупреждение и дублирует его в лог.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `message` | `str` |  |  |

*Called by:* [`ConfigLoader.load`](#configloader-load), [`ConfigLoader.load_validated`](#configloader-load_validated)

<a id="configloader-load"></a>

#### `ConfigLoader.load`

`method` | [game/core/content.py:151](../../game/core/content.py#L151)

```python
def load(self, name: str, default: Mapping[str, Any], *, directory: str | Path | None = None) -> dict[str, Any]
```

Читает ``<name>.json`` и рекурсивно накладывает на `[`default`](game.world.rules.py.md#recruitquantityrules-default)`.

`[`directory`](#configloader-directory)` переопределяет каталог только для этого вызова.
Отсутствие файла — штатный режим; ошибки чтения и разбора дают
предупреждение и копию `[`default`](game.world.rules.py.md#recruitquantityrules-default)`.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `name` | `str` |  |  |
| `default` | `Mapping[str, Any]` |  |  |
| `directory` | `str \| Path \| None` | `None` |  |

**Returns:** `dict[str, Any]`

*Calls:* [`ConfigLoader.warn`](#configloader-warn), [`deep_merge`](#deep_merge)

*Called by:* [`ConfigLoader.load_validated`](#configloader-load_validated)

<a id="configloader-load_validated"></a>

#### `ConfigLoader.load_validated`

`method` | [game/core/content.py:196](../../game/core/content.py#L196)

```python
def load_validated(self, name: str, default: Mapping[str, Any], parser: Callable[[dict[str, Any]], T], *, fallback_note: str = 'Используются встроенные данные.', directory: str | Path | None = None) -> T
```

Загружает конфиг, проверяет парсером и откатывается на `[`default`](game.world.rules.py.md#recruitquantityrules-default)`.

Любая ошибка разбора или проверки данных превращается в
предупреждение и повторный разбор встроенного фоллбека, а не в
падение импорта игры.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `name` | `str` |  |  |
| `default` | `Mapping[str, Any]` |  |  |
| `parser` | `Callable[[dict[str, Any]], T]` |  |  |
| `fallback_note` | `str` | `'Используются встроенные данные.'` |  |
| `directory` | `str \| Path \| None` | `None` |  |

**Returns:** `T`

*Calls:* [`ConfigLoader.load`](#configloader-load), [`ConfigLoader.warn`](#configloader-warn)

---

## Functions

<a id="config_dir"></a>

### `config_dir`

`function` | [game/core/content.py:29](../../game/core/content.py#L29)

```python
def config_dir() -> Path
```

Каталог конфигов: ``PEPEL_CONFIG_DIR`` или ``configs/`` в корне.

**Returns:** `Path`

*Called by:* [`ConfigLoader.directory`](#configloader-directory), [`load_shipped`](#load_shipped)

---

<a id="defaults_dir"></a>

### `defaults_dir`

`function` | [game/core/content.py:36](../../game/core/content.py#L36)

```python
def defaults_dir() -> Path
```

Упакованные копии конфигов для безопасного фоллбека.

**Returns:** `Path`

*Called by:* [`load_packaged`](#load_packaged)

---

<a id="read_json_object"></a>

### `read_json_object`

`function` | [game/core/content.py:42](../../game/core/content.py#L42)

```python
def read_json_object(path: str | Path) -> dict[str, Any]
```

Читает JSON-объект; при любой ошибке возвращает пустой словарь.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `path` | `str \| Path` |  |  |

**Returns:** `dict[str, Any]`

*Called by:* [`load_packaged`](#load_packaged), [`load_shipped`](#load_shipped)

---

<a id="load_packaged"></a>

### `load_packaged`

`function` | [game/core/content.py:52](../../game/core/content.py#L52)

```python
def load_packaged(name: str) -> dict[str, Any]
```

Читает упакованный снимок ``game/defaults/<name>.json``.

Снимки — неприкосновенный запасной набор данных: если пользовательский
``configs/<name>.json`` отсутствует или повреждён, игра продолжает
работать на этих копиях. Отсутствие снимка считается ошибкой сборки.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `name` | `str` |  |  |

**Returns:** `dict[str, Any]`

**Raises**

- `RuntimeError`: (raised in the body, not documented)

*Calls:* [`defaults_dir`](#defaults_dir), [`read_json_object`](#read_json_object)

*Called by:* [`load_shipped`](#load_shipped)

---

<a id="load_shipped"></a>

### `load_shipped`

`function` | [game/core/content.py:67](../../game/core/content.py#L67)

```python
def load_shipped(name: str, parser: Callable[[dict[str, Any]], Any] | None = None) -> dict[str, Any]
```

Возвращает валидный ``configs/<name>.json`` или упакованный снимок.

Пользовательский конфиг рекурсивно накладывается на снимок, поэтому в
``configs`` можно переопределить только часть полей. Если файл отсутствует
или результат не проходит проверку ``parser``, берётся
``game/defaults/<name>.json``. Функция используется для карты, провинций
и поселений, где ``DEFAULT_*`` служит эталоном для тестов синхронности и
одновременно безопасным фоллбеком.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `name` | `str` |  |  |
| `parser` | `Callable[[dict[str, Any]], Any] \| None` | `None` |  |

**Returns:** `dict[str, Any]`

*Calls:* [`config_dir`](#config_dir), [`deep_merge`](#deep_merge), [`load_packaged`](#load_packaged), [`read_json_object`](#read_json_object)

---

<a id="deep_merge"></a>

### `deep_merge`

`function` | [game/core/content.py:101](../../game/core/content.py#L101)

```python
def deep_merge(base: Any, override: Any) -> Any
```

Рекурсивно накладывает ``override`` на ``base``, не меняя аргументы.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `base` | `Any` |  |  |
| `override` | `Any` |  |  |

**Returns:** `Any`

*Called by:* [`ConfigLoader.load`](#configloader-load), [`load_shipped`](#load_shipped)

---

<a id="warnings"></a>

### `warnings`

`function` | [game/core/content.py:223](../../game/core/content.py#L223)

```python
def warnings() -> tuple[str, ...]
```

Предупреждения загрузчика по умолчанию (для диагностики и тестов).

**Returns:** `tuple[str, ...]`

---

<a id="reset_warnings"></a>

### `reset_warnings`

`function` | [game/core/content.py:229](../../game/core/content.py#L229)

```python
def reset_warnings() -> None
```

Очищает журнал загрузчика по умолчанию.

---

<a id="warn"></a>

### `warn`

`function` | [game/core/content.py:235](../../game/core/content.py#L235)

```python
def warn(message: str) -> None
```

Запоминает предупреждение в журнале загрузчика по умолчанию.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `message` | `str` |  |  |

---

<a id="load_config"></a>

### `load_config`

`function` | [game/core/content.py:241](../../game/core/content.py#L241)

```python
def load_config(name: str, default: Mapping[str, Any], *, directory: str | Path | None = None) -> dict[str, Any]
```

Совместимый фасад: `[`ConfigLoader.load`](#configloader-load)` загрузчика по умолчанию.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `name` | `str` |  |  |
| `default` | `Mapping[str, Any]` |  |  |
| `directory` | `str \| Path \| None` | `None` |  |

**Returns:** `dict[str, Any]`

---

<a id="load_validated"></a>

### `load_validated`

`function` | [game/core/content.py:252](../../game/core/content.py#L252)

```python
def load_validated(name: str, default: Mapping[str, Any], parser: Callable[[dict[str, Any]], T], *, fallback_note: str = 'Используются встроенные данные.', directory: str | Path | None = None) -> T
```

Совместимый фасад: `[`ConfigLoader.load_validated`](#configloader-load_validated)` по умолчанию.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `name` | `str` |  |  |
| `default` | `Mapping[str, Any]` |  |  |
| `parser` | `Callable[[dict[str, Any]], T]` |  |  |
| `fallback_note` | `str` | `'Используются встроенные данные.'` |  |
| `directory` | `str \| Path \| None` | `None` |  |

**Returns:** `T`

---

<a id="render"></a>

### `render`

`function` | [game/core/content.py:276](../../game/core/content.py#L276)

```python
def render(template: Any, /, **values: Any) -> str
```

Подставляет значения в шаблон, не падая на незнакомых ключах.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `template` | `Any` |  |  |
| `**values` | `Any` |  |  |

**Returns:** `str`

*Called by:* [`apply_action`](game.agents.ai.py.md#apply_action), [`evaluate_actions`](game.agents.ai.py.md#evaluate_actions), [`run_ai_turns`](game.agents.ai.py.md#run_ai_turns), [`actions_for`](game.agents.diplomacy.py.md#actions_for), [`pact_summary`](game.agents.diplomacy.py.md#pact_summary), [`perform_action`](game.agents.diplomacy.py.md#perform_action), [`tick_diplomacy`](game.agents.diplomacy.py.md#tick_diplomacy), [`district_def`](game.army.military.catalog.py.md#district_def), [`attack_district`](game.army.military.operations.py.md#attack_district), [`create_formation`](game.army.military.operations.py.md#create_formation), [`disband_formation`](game.army.military.operations.py.md#disband_formation), [`move_formation`](game.army.military.operations.py.md#move_formation) and 48 more

---

## Constants

<a id="logger"></a>

### `LOGGER`

`constant` | [game/core/content.py:24](../../game/core/content.py#L24)

```python
LOGGER = logging.getLogger(__name__)
```

---

<a id="t"></a>

### `T`

`constant` | [game/core/content.py:25](../../game/core/content.py#L25)

```python
T = TypeVar('T')
```

---

<a id="project_root"></a>

### `PROJECT_ROOT`

`constant` | [game/core/content.py:26](../../game/core/content.py#L26)

```python
PROJECT_ROOT = Path(__file__).resolve().parent.parent.parent
```

---
