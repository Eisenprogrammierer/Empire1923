# Subsystem: army

## game/army/__init__.py
- Layer: utility
- Language: py
- Imported by: `game/screens/command/military/base.py`, `game/screens/command/military/draw.py`, `game/screens/command/military/events.py`, `game/screens/command/military/layout.py`, `game/screens/narrative/demography.py`, `game/society/demography_profile.py`, `tests/test_laws.py`

## game/army/units.py
- Doc: Боевые единицы (юниты): стоимость найма, людские ресурсы и сила.  Данные загружаются из...
- Layer: utility
- Language: py
- Symbols:
  - `UnitType` (class, line 20) `class UnitType`
  - `_unit_to_data` (function, line 46) `def _unit_to_data(unit)`
  - `_parse_units` (function, line 69) `def _parse_units(data)`
- Depends on: `game/core/content.py`, `game/core/validation.py`
- Imported by: `game/agents/fsm.py`, `game/army/military/catalog.py`, `game/army/military/models.py`, `game/army/military/operations.py`, `game/army/military/runtime.py`, `game/campaign/state/__init__.py`, `game/campaign/state/base.py`, `game/campaign/state/models.py`, `game/campaign/state/serialization.py`, `game/politics/laws/catalog.py`, `game/screens/command/military/base.py`, `game/screens/command/military/draw.py`, `tests/test_army_screen.py`, `tests/test_inflation.py`, `tests/test_military.py`, `tests/test_paid_content.py`, `tests/test_politics_discontent.py`, `tests/test_projects.py`, `tests/test_projects_recruit_quantity.py`
