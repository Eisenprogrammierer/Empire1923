# game/core

*Community 5 | 9 files | cohesion 0.60*

## Definition

This community groups 9 file(s) rooted at `tests` with dominant language py (cohesion 0.60). Central symbols: `Settings`, `SettingsStore`, `__dir__`, `__getattr__`, `__init__`, `_click`, `_finish`, `_press`. Core file: `tests/test_app_flow.py` (32 symbols). Documented purpose: Расположение пользовательских данных: сохранений и настроек.  По умолчанию всё лежит в каталоге ``data/`` рядом с проектом. Для тестов и нестандартных установок.

## Files

| File | Language | Layer | Symbols | Doc |
|------|----------|-------|---------|-----|
| `game/app.py` | py | utility | 2 | yes |
| `game/core/settings.py` | py | infrastructure | 10 | yes |
| `game/core/storage.py` | py | data_access | 4 | yes |
| `game/map_audit.py` | py | utility | 0 | yes |
| `main.py` | py | utility | 1 | yes |
| `tests/conftest.py` | py | testing | 10 | yes |
| `tests/test_app_flow.py` | py | testing | 32 | no |
| `tests/test_package_layout.py` | py | testing | 4 | yes |
| `tests/test_saves.py` | py | testing | 20 | no |

## Key Symbols

- `__getattr__` (function, `game/app.py:12`) `def __getattr__(name)` - Проксирует остальные атрибуты каноническому модулю.
- `__dir__` (function, `game/app.py:18`) `def __dir__()`
- `Settings` (class, `game/core/settings.py:17`) `class Settings` - Пользовательские настройки, сохраняемые между запусками.
- `to_dict` (method, `game/core/settings.py:22`) `def to_dict(self)` - Настройки в формате JSON.
- `from_dict` (method, `game/core/settings.py:28`) `def from_dict(cls, data)` - Безопасно читает настройки из произвольного JSON-значения.
- `SettingsStore` (class, `game/core/settings.py:37`) `class SettingsStore` - Файловое хранилище пользовательских настроек.
- `__init__` (method, `game/core/settings.py:44`) `def __init__(self, path)` - Создаёт хранилище; ``None`` разрешает путь настроек лениво.
- `path` (method, `game/core/settings.py:50`) `def path(self)` - Путь к JSON-файлу настроек.
- `load` (method, `game/core/settings.py:55`) `def load(self)` - Читает настройки; любая ошибка даёт значения по умолчанию.
- `save` (method, `game/core/settings.py:64`) `def save(self, settings)` - Атомарно записывает настройки; ошибки не роняют игру.
- `load_settings` (function, `game/core/settings.py:78`) `def load_settings()` - Читает настройки из хранилища по умолчанию.
- `save_settings` (function, `game/core/settings.py:84`) `def save_settings(settings)` - Атомарно записывает настройки в хранилище по умолчанию.
- `data_dir` (function, `game/core/storage.py:18`) `def data_dir()` - Корневой каталог данных (создаётся при обращении).
- `saves_dir` (function, `game/core/storage.py:27`) `def saves_dir()` - Каталог слотов сохранений (создаётся при обращении).
- `settings_path` (function, `game/core/storage.py:35`) `def settings_path()` - Путь к файлу пользовательских настроек.
- `write_json_atomic` (function, `game/core/storage.py:41`) `def write_json_atomic(path, payload)` - Пишет JSON во временный файл и атомарно заменяет ``path``.
- `main` (function, `main.py:10`) `def main()` - Запускает приложение и корректно обрабатывает Ctrl+C.
- `data_dir` (function, `tests/conftest.py:17`) `def data_dir(tmp_path, monkeypatch)`
- `app` (function, `tests/conftest.py:24`) `def app(data_dir)`
- `click` (function, `tests/conftest.py:31`) `def click()`
- `_click` (function, `tests/conftest.py:32`) `def _click(application, pos)`
- `press` (function, `tests/conftest.py:45`) `def press()`
- `_press` (function, `tests/conftest.py:46`) `def _press(application, key, unicode)`
- `finish_story` (function, `tests/conftest.py:59`) `def finish_story(click)` - Прокликивает все текущие слайды, пока не откроется другой экран.
- `_finish` (function, `tests/conftest.py:62`) `def _finish(application, max_clicks)`
- `start_game` (function, `tests/conftest.py:74`) `def start_game(app, finish_story)` - Новая партия с пропуском пролога и докладов — сразу карта.
- `_start` (function, `tests/conftest.py:77`) `def _start()`
- `test_new_game_starts_with_intro_slides` (function, `tests/test_app_flow.py:15`) `def test_new_game_starts_with_intro_slides(app, finish_story)`
- `test_escape_skips_intro_then_reports` (function, `tests/test_app_flow.py:31`) `def test_escape_skips_intro_then_reports(app, press)`
- `test_story_ignores_hidden_navigation` (function, `tests/test_app_flow.py:43`) `def test_story_ignores_hidden_navigation(app, press)`

## Internal vs External Edges

- Internal resolved imports (EXTRACTED): 9
- Cross-boundary resolved imports (EXTRACTED): 10

## Connections

- [EXTRACTED] depends_on community 5 <-> 1 (strength 0.9): Extracted import edge crosses communities: game/app.py imports game/presentation/__init__.py.
- [EXTRACTED] depends_on community 5 <-> 4 (strength 0.9): Extracted import edge crosses communities: game/map_audit.py imports game/mapping/audit.py.
- [EXTRACTED] depends_on community 5 <-> 2 (strength 0.9): Extracted import edge crosses communities: tests/test_app_flow.py imports game/__init__.py.

## Risks

- [taint high] `tests/test_package_layout.py` -> `tests/test_package_layout.py` via `subprocess` (0 hops)
- [taint high] `tests/test_package_layout.py` -> `game/app.py` via `subprocess` (1 hops)
- [taint high] `tests/test_package_layout.py` -> `game/map_audit.py` via `subprocess` (1 hops)
- [taint high] `tests/test_package_layout.py` -> `game/presentation/__init__.py` via `subprocess` (2 hops)
- [taint high] `tests/test_package_layout.py` -> `game/mapping/audit.py` via `subprocess` (2 hops)
- [taint high] `tests/test_package_layout.py` -> `game/core/content.py` via `subprocess` (3 hops)
- [taint high] `tests/test_package_layout.py` -> `game/world/mapdata.py` via `subprocess` (3 hops)
- [taint high] `tests/test_package_layout.py` -> `game/world/nations.py` via `subprocess` (3 hops)
- [taint high] `tests/test_package_layout.py` -> `game/campaign/state/__init__.py` via `subprocess` (3 hops)
- [taint high] `tests/test_package_layout.py` -> `game/mapping/__init__.py` via `subprocess` (3 hops)
- [taint high] `tests/test_package_layout.py` -> `game/world/settlements.py` via `subprocess` (3 hops)
- [taint high] `tests/test_package_layout.py` -> `game/core/validation.py` via `subprocess` (4 hops)
- [taint high] `tests/test_package_layout.py` -> `game/politics/factions/state.py` via `subprocess` (4 hops)
- [taint high] `tests/test_package_layout.py` -> `game/campaign/state/serialization.py` via `subprocess` (4 hops)
- [taint high] `tests/test_package_layout.py` -> `game/campaign/state/models.py` via `subprocess` (4 hops)

## Open Questions

- Why do 2 file(s) lack file-level docs (e.g. `tests/test_app_flow.py`)? What purpose do they serve?
- Is the dangerous import `subprocess` in `tests/test_package_layout.py` still required, or can it be isolated?
- What would break if the most connected file in game/core changed?
- Should game/core be split, given cohesion 0.60?

## Sources

- `game/app.py`
- `game/core/settings.py`
- `game/core/storage.py`
- `game/map_audit.py`
- `main.py`
- `tests/conftest.py`
- `tests/test_app_flow.py`
- `tests/test_package_layout.py`
- `tests/test_saves.py`
