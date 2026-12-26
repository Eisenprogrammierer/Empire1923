# Subsystem: game

## game/__init__.py
- Doc: Пакет игры: состояние, интерфейс, экраны.  Реализация разложена по подпакетам (core, world...
- Layer: utility
- Language: py
- Symbols:
  - `_AliasLoader` (class, line 49) `class _AliasLoader(Loader)`
  - `_AliasFinder` (class, line 62) `class _AliasFinder(MetaPathFinder)`
  - `register_aliases` (function, line 82) `def register_aliases(prefix, aliases)`
  - `__init__` (method, line 52) `def __init__(self, target)`
  - `create_module` (method, line 55) `def create_module(self, spec)`
  - `exec_module` (method, line 58) `def exec_module(self, module)`
  - `__init__` (method, line 65) `def __init__(self, prefix, aliases)`
  - `find_spec` (method, line 69) `def find_spec(self, fullname, path, target)`
- Imported by: `game/screens/__init__.py`, `tests/test_app_flow.py`, `tests/test_army_screen.py`, `tests/test_assets.py`, `tests/test_content.py`, `tests/test_decisions.py`, `tests/test_demography.py`, `tests/test_fsm.py`, `tests/test_inflation.py`, `tests/test_institutions.py`, `tests/test_laws.py`, `tests/test_map_features.py`, `tests/test_military.py`, `tests/test_ministries.py`, `tests/test_paid_content.py`, `tests/test_politics.py`, `tests/test_projects.py`, `tests/test_projects_recruit_quantity.py`, `tests/test_state.py`, `tests/test_story.py`, `tests/test_text_fit.py`, `tests/test_ui_buttons.py`

## game/app.py
- Layer: utility
- Language: py
- Symbols:
  - `__getattr__` (function, line 12) `def __getattr__(name)`
  - `__dir__` (function, line 18) `def __dir__()`
- Depends on: `game/presentation/__init__.py`
- Imported by: `main.py`, `tests/conftest.py`, `tests/test_app_flow.py`, `tests/test_package_layout.py`

## game/config.py
- Layer: infrastructure
- Language: py
- Depends on: `game/politics/actions.py`, `game/politics/laws/__init__.py`
- Imported by: `game/presentation/app.py`, `game/presentation/ui/drawing.py`, `game/presentation/ui/widgets.py`, `game/screens/command/magic.py`, `game/screens/command/military/draw.py`, `game/screens/command/strategy.py`, `game/screens/command/world.py`, `game/screens/core/base.py`, `game/screens/core/main_menu.py`, `game/screens/core/map_screen/base.py`, `game/screens/core/map_screen/map_view.py`, `game/screens/core/map_screen/side.py`, `game/screens/core/saves.py`, `game/screens/narrative/demography.py`, `game/screens/narrative/story.py`, `game/screens/politics/council.py`, `game/screens/politics/decisions.py`, `game/screens/politics/diplomacy.py`, `game/screens/politics/laws/base.py`, `game/screens/politics/laws/draw.py`, `game/screens/politics/nations.py`, `game/screens/politics/support/screen.py`, `game/screens/realm/army.py`, `game/screens/realm/court.py`, `game/screens/realm/economy.py`, `game/screens/realm/institutions.py`, `game/screens/realm/projects/draw.py`, `tests/test_politics_overview_ui.py`, `tests/test_politics_support_ui.py`, `tests/test_politics_ui.py`

## game/map_audit.py
- Doc: Диагностика геометрии карты (совместимый фасад для ``python -m``).
- Layer: utility
- Language: py
- Depends on: `game/mapping/audit.py`
- Imported by: `tests/test_package_layout.py`
