# game/screens/politics/laws

game/screens/politics/laws groups 22 files (py) around _AliasLoader, __init__, create_module, exec_module, _AliasFinder. Пакет игры: состояние, интерфейс, экраны.  Реализация разложена по подпакетам (core...

```mermaid
graph LR
    game["game"]
    tests["tests"]
    tests -- "depends on" --> game
```

## game (3.1)

game groups 8 files (py) around _AliasLoader, __init__, create_module, exec_module, _AliasFinder. Пакет игры: состояние, интерфейс, экраны.  Реализация разложена по подпакетам (core...

## tests (3.2)

tests groups 14 files (py) around _assert_fits, test_army_quantity_controls_initial_state_and_disabled_without_game, test_army_quantity_field_steps_clamps_blur_and_escape, test_army_multiple_recruit_from_ui_scales_price_reason_and_units, test_army_quantity_resets_on_enter_and_new_game. Новые значки из ``assets/icons``: загрузка, кэш и фоллбек.

**Files**:

- game/__init__.py
- game/politics/laws/__init__.py
- game/politics/laws/effects.py
- game/screens/__init__.py
- game/screens/politics/laws/__init__.py
- game/screens/politics/laws/base.py
- game/screens/politics/laws/draw.py
- game/screens/politics/laws/events.py
- tests/test_army_screen.py
- tests/test_assets.py
- tests/test_content.py
- tests/test_decisions.py
- tests/test_demography.py
- tests/test_fsm.py
- tests/test_inflation.py
- tests/test_institutions.py
- tests/test_military.py
- tests/test_ministries.py
- tests/test_projects.py
- tests/test_state.py
- tests/test_story.py
- tests/test_ui_buttons.py
