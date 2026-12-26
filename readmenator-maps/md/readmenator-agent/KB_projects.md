# Subsystem: projects

## game/politics/projects/__init__.py
- Doc: ruff: noqa: F401
- Layer: utility
- Language: py
- Depends on: `game/politics/projects/catalog.py`, `game/politics/projects/inflation.py`, `game/politics/projects/operations.py`
- Imported by: `game/army/military/runtime.py`, `game/campaign/state/actions.py`, `game/campaign/state/base.py`, `game/campaign/state/serialization.py`, `game/screens/command/military/draw.py`, `game/screens/realm/projects/base.py`, `game/screens/realm/projects/draw.py`, `game/screens/realm/projects/events.py`, `game/society/demography_core.py`, `tests/test_politics_coup.py`, `tests/test_projects_recruit_quantity.py`

## game/politics/projects/catalog.py
- Doc: Имперские проекты: стройки в провинциях, баффы державы и дебаффы соседей.  Весь каталог проектов...
- Layer: utility
- Language: py
- Symbols:
  - `ProjectRules` (class, line 210) `class ProjectRules`
  - `InflationRules` (class, line 264) `class InflationRules`
  - `ProjectBuilding` (class, line 278) `class ProjectBuilding`
  - `ProjectGroup` (class, line 307) `class ProjectGroup`
  - `ProjectTab` (class, line 318) `class ProjectTab`
  - `ProjectCatalog` (class, line 331) `class ProjectCatalog`
  - `_parse_screen` (function, line 372) `def _parse_screen(raw)`
  - `_parse_rules` (function, line 381) `def _parse_rules(raw)`
  - `_parse_inflation` (function, line 525) `def _parse_inflation(raw)`
  - `_parse_text_section` (function, line 564) `def _parse_text_section(raw, keys, where)`
  - `_parse_effects` (function, line 573) `def _parse_effects(raw, where)`
  - `_validate_effect_caps` (function, line 607) `def _validate_effect_caps(effects, rules, where)`
  - `_parse_building` (function, line 619) `def _parse_building(raw, where, rules)`
  - `_parse_catalog` (function, line 662) `def _parse_catalog(data)`
  - `is_enemy` (method, line 294) `def is_enemy(self)`
  - `is_action` (method, line 300) `def is_action(self)`
  - `tab` (method, line 344) `def tab(self, key)`
  - `tab_keys` (method, line 353) `def tab_keys(self)`
  - `tab_of_kind` (method, line 358) `def tab_of_kind(self, kind)`
  - `groups_for` (method, line 366) `def groups_for(self, tab_key)`
- Depends on: `game/core/content.py`, `game/core/validation.py`, `game/world/rules.py`
- Imported by: `game/politics/projects/__init__.py`, `game/politics/projects/inflation.py`, `game/politics/projects/operations.py`

## game/politics/projects/inflation.py
- Doc: Инфляция золотых цен: прозрачный детерминированный множитель.  Параметры формулы живут в...
- Layer: utility
- Language: py
- Symbols:
  - `completed_project_count` (function, line 28) `def completed_project_count(state)`
  - `inflation_parts` (function, line 36) `def inflation_parts(state)`
  - `inflation_rate` (function, line 60) `def inflation_rate(state)`
  - `inflation_multiplier` (function, line 66) `def inflation_multiplier(state)`
  - `inflated_money` (function, line 72) `def inflated_money(state, base_cost)`
  - `inflated_price` (function, line 80) `def inflated_price(state, money, mana)`
- Depends on: `game/campaign/state/__init__.py`, `game/politics/projects/catalog.py`, `game/politics/projects/operations.py`
- Imported by: `game/politics/projects/__init__.py`, `game/politics/projects/operations.py`

## game/politics/projects/operations.py
- Doc: Исполнение проектов: платные стройки, эффекты, статусы и рост.  Выделено из...
- Layer: utility
- Language: py
- Symbols:
  - `_format_number` (function, line 29) `def _format_number(value)`
  - `price_text` (function, line 36) `def price_text(money, mana)`
  - `project_price` (function, line 49) `def project_price(state, building)`
  - `cost_text` (function, line 55) `def cost_text(building, state)`
  - `turns_text` (function, line 67) `def turns_text(building)`
  - `_manpower_effect_text` (function, line 73) `def _manpower_effect_text(amounts)`
  - `effect_text` (function, line 82) `def effect_text(building)`
  - `_province_map` (function, line 119) `def _province_map(state)`
  - `active_records` (function, line 123) `def active_records(state)`
  - `player_effect` (function, line 145) `def player_effect(state, name)`
  - `enemy_effect` (function, line 163) `def enemy_effect(state, target, name)`
  - `manpower_gain` (function, line 179) `def manpower_gain(state)`
  - `completed_keys` (function, line 194) `def completed_keys(state)`
  - `completed_count` (function, line 200) `def completed_count(state)`
  - `building_record` (function, line 206) `def building_record(state, province_key, building_key)`
  - `project_status` (function, line 219) `def project_status(state, province_key, building_key)`
  - `normalize_projects` (function, line 228) `def normalize_projects(raw, province_keys)`
  - `validate_projects` (function, line 260) `def validate_projects(raw, province_keys)`
  - `project_block_reason` (function, line 312) `def project_block_reason(state, building_key, province_key, target)`
  - `build_project` (function, line 356) `def build_project(state, building_key, province_key, target)`
  - `tick_projects` (function, line 404) `def tick_projects(state)`
  - `project_growth_events` (function, line 480) `def project_growth_events(state)`
  - `build_context` (function, line 498) `def build_context(state)`
- Depends on: `game/agents/fsm.py`, `game/campaign/state/__init__.py`, `game/core/content.py`, `game/politics/projects/catalog.py`, `game/politics/projects/inflation.py`, `game/world/nations.py`, `game/world/rules.py`
- Imported by: `game/politics/projects/__init__.py`, `game/politics/projects/inflation.py`
