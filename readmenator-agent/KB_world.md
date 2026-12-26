# Subsystem: world

## game/world/__init__.py
- Layer: utility
- Language: py
- Imported by: `game/agents/ai.py`, `game/campaign/state/__init__.py`, `game/campaign/state/actions.py`, `game/campaign/state/base.py`, `game/campaign/state/models.py`, `game/campaign/state/serialization.py`, `game/mapping/mapview/core.py`, `game/politics/decisions.py`, `game/politics/laws/consequences.py`, `game/politics/strategy.py`, `game/screens/core/map_screen/base.py`, `game/screens/realm/army.py`, `game/screens/realm/economy.py`, `game/screens/realm/projects/base.py`

## game/world/mapdata.py
- Doc: Геометрия карты Европы 1923 года в духе вселенной Youjo Senki.  Очертания держав, береговые...
- Layer: utility
- Language: py
- Symbols:
  - `_point` (function, line 17) `def _point(value, where)`
  - `_polygon` (function, line 29) `def _polygon(value, where)`
  - `_sprites` (function, line 41) `def _sprites(value, field)`
  - `_rivers` (function, line 58) `def _rivers(value)`
  - `_parse_map` (function, line 70) `def _parse_map(data)`
  - `_load_default_map` (function, line 135) `def _load_default_map()`
  - `_decor` (function, line 180) `def _decor(field)`
- Depends on: `game/core/content.py`, `game/core/validation.py`
- Imported by: `game/mapping/audit.py`, `game/mapping/mapview/geometry.py`, `game/mapping/mapview/scene.py`, `game/screens/command/world.py`, `game/screens/core/map_screen/base.py`, `game/screens/core/map_screen/map_view.py`, `game/world/settlements.py`, `tests/test_map_features.py`

## game/world/nations.py
- Doc: Справочник держав мира: правители, описания и черты ИИ.  Данные загружаются из...
- Layer: utility
- Language: py
- Symbols:
  - `Ruler` (class, line 25) `class Ruler`
  - `AiProfile` (class, line 40) `class AiProfile`
  - `Nation` (class, line 53) `class Nation`
  - `_optional_asset` (function, line 76) `def _optional_asset(item, key, where)`
  - `_nation_to_data` (function, line 120) `def _nation_to_data(nation)`
  - `_parse_nations` (function, line 148) `def _parse_nations(data)`
  - `normalize_owner` (function, line 247) `def normalize_owner(owner)`
  - `nation_for` (function, line 253) `def nation_for(key)`
  - `nation_name` (function, line 259) `def nation_name(key)`
  - `nation_color` (function, line 266) `def nation_color(key)`
  - `relation_label` (function, line 273) `def relation_label(value)`
  - `display` (method, line 33) `def display(self)`
  - `is_player` (method, line 70) `def is_player(self)`
- Depends on: `game/core/content.py`, `game/core/validation.py`
- Imported by: `game/agents/ai.py`, `game/agents/diplomacy.py`, `game/agents/fsm.py`, `game/campaign/spells.py`, `game/campaign/state/__init__.py`, `game/campaign/state/actions.py`, `game/campaign/state/base.py`, `game/campaign/state/models.py`, `game/campaign/state/serialization.py`, `game/campaign/story.py`, `game/mapping/audit.py`, `game/politics/institutions.py`, `game/politics/projects/operations.py`, `game/politics/strategy.py`, `game/screens/command/magic.py`, `game/screens/command/strategy.py`, `game/screens/command/world.py`, `game/screens/core/main_menu.py`, `game/screens/core/map_screen/base.py`, `game/screens/core/map_screen/map_view.py`, `game/screens/core/map_screen/side.py`, `game/screens/narrative/story.py`, `game/screens/politics/council.py`, `game/screens/politics/diplomacy.py`, `game/screens/politics/nations.py`, `game/screens/realm/army.py`, `game/world/settlements.py`

## game/world/rules.py
- Doc: Базовые правила мира: календарь, налоги, развитие, мана и доклады.  Значения загружаются из...
- Layer: business_logic
- Language: py
- Symbols:
  - `RecruitQuantityRules` (class, line 30) `class RecruitQuantityRules`
  - `ArmyScreenRules` (class, line 45) `class ArmyScreenRules`
  - `_strict_section` (function, line 76) `def _strict_section(raw, keys, where)`
  - `_parse_army_screen` (function, line 85) `def _parse_army_screen(raw)`
  - `_parse_rules` (function, line 178) `def _parse_rules(data)`
  - `date_label_for_turn` (function, line 420) `def date_label_for_turn(turn)`
  - `value` (function, line 129) `def value(section, key, path)`
- Depends on: `game/core/content.py`, `game/core/validation.py`
- Imported by: `game/politics/projects/catalog.py`, `game/politics/projects/operations.py`, `game/world/settlements.py`

## game/world/settlements.py
- Doc: Населённые пункты карты: центры провинций и малые города/деревни.  Дополнительные поселения...
- Layer: utility
- Language: py
- Symbols:
  - `Settlement` (class, line 20) `class Settlement`
  - `_parse_settlements` (function, line 43) `def _parse_settlements(data)`
  - `build_settlements` (function, line 116) `def build_settlements(provinces)`
  - `tier_rank` (method, line 32) `def tier_rank(self)`
- Depends on: `game/campaign/state/__init__.py`, `game/core/content.py`, `game/core/validation.py`, `game/world/mapdata.py`, `game/world/nations.py`, `game/world/rules.py`
- Imported by: `game/mapping/audit.py`, `game/mapping/map_labels.py`, `game/screens/core/map_screen/base.py`, `game/screens/core/map_screen/map_view.py`, `tests/test_map_features.py`
