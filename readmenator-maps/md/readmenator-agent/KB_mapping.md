# Subsystem: mapping

## game/mapping/__init__.py
- Layer: utility
- Language: py
- Imported by: `game/mapping/audit.py`, `game/screens/command/world.py`, `game/screens/core/map_screen/base.py`, `game/screens/core/map_screen/map_view.py`, `tests/test_map_audit.py`

## game/mapping/audit.py
- Doc: Диагностика геометрии карты для ручной правки конфигов.  Запуск из корня проекта::  python -m...
- Layer: utility
- Language: py
- Symbols:
  - `MapIssue` (class, line 36) `class MapIssue`
  - `MapAudit` (class, line 49) `class MapAudit`
  - `main` (function, line 212) `def main()`
  - `__str__` (method, line 43) `def __str__(self)`
  - `__init__` (method, line 52) `def __init__(self)`
  - `run` (method, line 62) `def run(self)`
  - `_check_config_sync` (method, line 73) `def _check_config_sync(self)`
  - `_check_regions` (method, line 93) `def _check_regions(self)`
  - `_check_capitals` (method, line 115) `def _check_capitals(self)`
  - `_check_provinces` (method, line 134) `def _check_provinces(self)`
  - `_check_settlements` (method, line 154) `def _check_settlements(self)`
  - `_check_point` (method, line 182) `def _check_point(self, label, point, owner)`
- Depends on: `game/campaign/state/__init__.py`, `game/core/content.py`, `game/mapping/__init__.py`, `game/world/mapdata.py`, `game/world/nations.py`, `game/world/settlements.py`
- Imported by: `game/map_audit.py`, `tests/test_map_audit.py`

## game/mapping/map_labels.py
- Doc: Раскладка подписей населённых пунктов на карте провинций.  Экран передаёт видимые поселения...
- Layer: utility
- Language: py
- Symbols:
  - `PlateStyle` (class, line 22) `class PlateStyle`
  - `SettlementPlateLayout` (class, line 31) `class SettlementPlateLayout`
  - `__init__` (method, line 45) `def __init__(self, fonts)`
  - `layout` (method, line 62) `def layout(self, settlements)`
  - `_offset_key` (method, line 133) `def _offset_key(offset)`
  - `_sort_key` (method, line 138) `def _sort_key(settlement, selected_key, style_for)`
  - `_reserved_rects` (method, line 155) `def _reserved_rects(self, chart, bounds)`
  - `_find_plate` (method, line 196) `def _find_plate(self, anchor, width, height, offsets, bounds, placed, reserved)`
  - `_scan_plate` (method, line 213) `def _scan_plate(self, width, height, bounds, placed, reserved)`
  - `_fits` (method, line 229) `def _fits(candidate, bounds, placed, reserved)`
- Depends on: `game/mapping/mapview/__init__.py`, `game/world/settlements.py`
- Imported by: `game/screens/core/map_screen/base.py`, `game/screens/core/map_screen/map_view.py`
