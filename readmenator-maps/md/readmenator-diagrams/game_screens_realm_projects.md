# game/screens/realm/projects

game/screens/realm/projects groups 20 files (py) around config_dir, defaults_dir, read_json_object, load_packaged, load_shipped. Загрузка игровых данных из JSON с фоллбеком на встроенные значения.  Все игровые...

```mermaid
graph LR
    game["game"]
    tests["tests"]
    tests -- "calls into" --> game
```

## game (4.1)

game groups 13 files (py) around config_dir, defaults_dir, read_json_object, load_packaged, load_shipped. Загрузка игровых данных из JSON с фоллбеком на встроенные значения.  Все игровые...

## tests (4.2)

tests groups 7 files (py) around _parse, test_catalog_sections_laws_initial_and_icons, test_laws_json_is_pretty_printed_and_synced_with_snapshot, test_parser_rejects_unknown_invalid_and_unpaid_content, test_effect_model_fields_ranges_modes_and_one_time_only_law. Политические действия и каталог политики: JSON, режимы, суд и контекст.

**Files**:

- game/core/content.py
- game/politics/__init__.py
- game/politics/projects/__init__.py
- game/politics/projects/catalog.py
- game/politics/projects/inflation.py
- game/politics/projects/operations.py
- game/screens/politics/support/__init__.py
- game/screens/politics/support/screen.py
- game/screens/realm/projects/__init__.py
- game/screens/realm/projects/base.py
- game/screens/realm/projects/draw.py
- game/screens/realm/projects/events.py
- game/world/rules.py
- tests/test_laws.py
- tests/test_politics.py
- tests/test_politics_court.py
- tests/test_politics_overview_ui.py
- tests/test_politics_support.py
- tests/test_politics_support_ui.py
- tests/test_projects_recruit_quantity.py
