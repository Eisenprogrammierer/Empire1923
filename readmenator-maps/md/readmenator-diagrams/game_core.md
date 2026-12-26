# game/core

game/core groups 9 files (py) around data_dir, saves_dir, settings_path, write_json_atomic, __getattr__. SettingsStore: ``path=None`` означает стандартный ``settings_path()`` на момент вызова;

```mermaid
graph LR
    game["game"]
    root["root"]
    tests["tests"]
    root -- "depends on" --> game
    tests -- "calls into" --> game
```

## game (6.1)

game groups 4 files (py) around data_dir, saves_dir, settings_path, write_json_atomic, __getattr__. SettingsStore: ``path=None`` означает стандартный ``settings_path()`` на момент вызова;

## root (6.2)

root groups 1 files (py) around main. main: Запускает приложение и корректно обрабатывает Ctrl+C.

## tests (6.3)

tests groups 4 files (py) around data_dir, app, click, _click, press. Общие фикстуры тестов: изолированные данные, headless pygame, помощники.

**Files**:

- game/app.py
- game/core/settings.py
- game/core/storage.py
- game/map_audit.py
- main.py
- tests/conftest.py
- tests/test_app_flow.py
- tests/test_package_layout.py
- tests/test_saves.py
