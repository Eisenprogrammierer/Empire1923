# Subsystem: core

## game/core/__init__.py
- Layer: utility
- Language: py

## game/core/content.py
- Doc: Загрузка игровых данных из JSON с фоллбеком на встроенные значения.  Все игровые сущности...
- Layer: utility
- Language: py
- Symbols:
  - `config_dir` (function, line 29) `def config_dir()`
  - `defaults_dir` (function, line 36) `def defaults_dir()`
  - `read_json_object` (function, line 42) `def read_json_object(path)`
  - `load_packaged` (function, line 52) `def load_packaged(name)`
  - `load_shipped` (function, line 67) `def load_shipped(name, parser)`
  - `deep_merge` (function, line 101) `def deep_merge(base, override)`
  - `ConfigLoader` (class, line 115) `class ConfigLoader`
  - `warnings` (function, line 223) `def warnings()`
  - `reset_warnings` (function, line 229) `def reset_warnings()`
  - `warn` (function, line 235) `def warn(message)`
  - `load_config` (function, line 241) `def load_config(name, default)`
  - `load_validated` (function, line 252) `def load_validated(name, default, parser)`
  - `_SafeValues` (class, line 271) `class _SafeValues(dict)`
  - `render` (function, line 276) `def render()`
  - `__init__` (method, line 123) `def __init__(self, directory)`
  - `directory` (method, line 130) `def directory(self)`
  - `warnings` (method, line 135) `def warnings(self)`
  - `reset_warnings` (method, line 140) `def reset_warnings(self)`
  - `warn` (method, line 145) `def warn(self, message)`
  - `load` (method, line 151) `def load(self, name, default)`
  - `load_validated` (method, line 196) `def load_validated(self, name, default, parser)`
  - `__missing__` (method, line 272) `def __missing__(self, key)`
- Imported by: `game/agents/ai.py`, `game/agents/diplomacy.py`, `game/agents/fsm.py`, `game/army/military/catalog.py`, `game/army/military/operations.py`, `game/army/military/runtime.py`, `game/army/units.py`, `game/campaign/spells.py`, `game/campaign/state/actions.py`, `game/campaign/state/base.py`, `game/campaign/state/models.py`, `game/campaign/story.py`, `game/mapping/audit.py`, `game/politics/actions.py`, `game/politics/decisions.py`, `game/politics/factions/state.py`, `game/politics/institutions.py`, `game/politics/laws/catalog.py`, `game/politics/projects/catalog.py`, `game/politics/projects/operations.py`, `game/politics/strategy.py`, `game/screens/command/magic.py`, `game/screens/command/military/base.py`, `game/screens/command/military/draw.py`, `game/screens/command/military/events.py`, `game/screens/narrative/demography.py`, `game/screens/politics/council.py`, `game/screens/politics/laws/base.py`, `game/screens/politics/laws/draw.py`, `game/screens/politics/support/screen.py`, `game/screens/realm/army.py`, `game/screens/realm/court.py`, `game/screens/realm/institutions.py`, `game/screens/realm/projects/base.py`, `game/screens/realm/projects/draw.py`, `game/screens/realm/projects/events.py`, `game/society/demography_catalog.py`, `game/society/demography_core.py`, `game/society/demography_profile.py`, `game/world/mapdata.py`, `game/world/nations.py`, `game/world/rules.py`, `game/world/settlements.py`, `tests/test_institutions.py`, `tests/test_laws.py`, `tests/test_politics.py`, `tests/test_politics_coup.py`, `tests/test_politics_court.py`, `tests/test_politics_enactment.py`, `tests/test_politics_overview_ui.py`, `tests/test_politics_support.py`, `tests/test_politics_support_ui.py`, `tests/test_politics_ui.py`

## game/core/settings.py
- Doc: SettingsStore: ``path=None`` означает стандартный ``settings_path()`` на момент вызова;
- Layer: infrastructure
- Language: py
- Symbols:
  - `Settings` (class, line 17) `class Settings`
  - `SettingsStore` (class, line 37) `class SettingsStore`
  - `load_settings` (function, line 78) `def load_settings()`
  - `save_settings` (function, line 84) `def save_settings(settings)`
  - `to_dict` (method, line 22) `def to_dict(self)`
  - `from_dict` (method, line 28) `def from_dict(cls, data)`
  - `__init__` (method, line 44) `def __init__(self, path)`
  - `path` (method, line 50) `def path(self)`
  - `load` (method, line 55) `def load(self)`
  - `save` (method, line 64) `def save(self, settings)`
- Depends on: `game/core/storage.py`
- Imported by: `game/presentation/app.py`, `tests/test_app_flow.py`, `tests/test_saves.py`

## game/core/storage.py
- Doc: Расположение пользовательских данных: сохранений и настроек.  По умолчанию всё лежит в каталоге...
- Layer: data_access
- Language: py
- Symbols:
  - `data_dir` (function, line 18) `def data_dir()`
  - `saves_dir` (function, line 27) `def saves_dir()`
  - `settings_path` (function, line 35) `def settings_path()`
  - `write_json_atomic` (function, line 41) `def write_json_atomic(path, payload)`
- Imported by: `game/campaign/saves.py`, `game/core/settings.py`, `game/screens/core/saves.py`, `tests/test_saves.py`

## game/core/validation.py
- Doc: Общие проверки значений из JSON-конфигов и сохранений.  Раньше каждый модуль держал собственный...
- Layer: utility
- Language: py
- Symbols:
  - `number` (function, line 20) `def number(value, where)`
  - `integer` (function, line 41) `def integer(value, where)`
  - `boolean` (function, line 59) `def boolean(value, where)`
  - `text` (function, line 67) `def text(value, where)`
  - `mapping` (function, line 77) `def mapping(value, where)`
  - `sequence` (function, line 87) `def sequence(value, where)`
  - `string_sequence` (function, line 97) `def string_sequence(value, where)`
  - `require_keys` (function, line 106) `def require_keys(data, keys, where)`
  - `require_string_values` (function, line 118) `def require_string_values(data, where)`
- Imported by: `game/agents/ai.py`, `game/agents/diplomacy.py`, `game/agents/fsm.py`, `game/army/military/catalog.py`, `game/army/military/models.py`, `game/army/military/operations.py`, `game/army/units.py`, `game/campaign/spells.py`, `game/campaign/state/models.py`, `game/campaign/state/serialization.py`, `game/campaign/story.py`, `game/politics/actions.py`, `game/politics/decisions.py`, `game/politics/factions/catalog.py`, `game/politics/factions/coup.py`, `game/politics/institutions.py`, `game/politics/laws/catalog.py`, `game/politics/laws/consequences.py`, `game/politics/laws/state.py`, `game/politics/projects/catalog.py`, `game/society/demography_catalog.py`, `game/society/demography_core.py`, `game/world/mapdata.py`, `game/world/nations.py`, `game/world/rules.py`, `game/world/settlements.py`, `tests/test_validation.py`
