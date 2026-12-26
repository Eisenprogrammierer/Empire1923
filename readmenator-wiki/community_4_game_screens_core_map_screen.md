# game/screens/core/map_screen

*Community 4 | 15 files | cohesion 0.50*

## Definition

This community groups 15 file(s) rooted at `game/screens/core/map_screen` with dominant language py (cohesion 0.50). Central symbols: `MapAudit`, `MapCamera`, `MapIssue`, `MapScreen`, `MapScreenBase`, `MapScreenMapMixin`, `MapScreenSideMixin`, `MapViewport`. Core file: `game/screens/core/map_screen/base.py` (28 symbols). Documented purpose: Диагностика геометрии карты для ручной правки конфигов.  Запуск из корня проекта::  python -m game.map_audit  Проверяются синхронность JSON-конфигов и встроенны.

## Files

| File | Language | Layer | Symbols | Doc |
|------|----------|-------|---------|-----|
| `game/mapping/__init__.py` | py | utility | 0 | yes |
| `game/mapping/audit.py` | py | utility | 12 | yes |
| `game/mapping/map_labels.py` | py | utility | 10 | yes |
| `game/mapping/mapview/__init__.py` | py | utility | 0 | yes |
| `game/mapping/mapview/core.py` | py | utility | 23 | yes |
| `game/mapping/mapview/geometry.py` | py | utility | 13 | yes |
| `game/mapping/mapview/scene.py` | py | utility | 25 | yes |
| `game/screens/core/map_screen/__init__.py` | py | presentation | 1 | yes |
| `game/screens/core/map_screen/base.py` | py | presentation | 28 | yes |
| `game/screens/core/map_screen/map_view.py` | py | presentation | 9 | yes |
| `game/screens/core/map_screen/side.py` | py | presentation | 4 | yes |
| `game/world/mapdata.py` | py | utility | 7 | yes |
| `game/world/settlements.py` | py | utility | 4 | yes |
| `tests/test_map_audit.py` | py | testing | 6 | yes |
| `tests/test_map_features.py` | py | testing | 17 | no |

## Key Symbols

- `MapIssue` (class, `game/mapping/audit.py:36`) `class MapIssue` - Одна находка диагностики карты.
- `__str__` (method, `game/mapping/audit.py:43`) `def __str__(self)` - Строка отчёта в формате ``[severity] kind: message``.
- `MapAudit` (class, `game/mapping/audit.py:49`) `class MapAudit` - Проверяет канон карты и подсказывает, что именно поправить.
- `__init__` (method, `game/mapping/audit.py:52`) `def __init__(self)` - Готовит эталонную карту и порог предупреждения о тесноте поселений.
- `run` (method, `game/mapping/audit.py:62`) `def run(self)` - Возвращает список ошибок и предупреждений.
- `_check_config_sync` (method, `game/mapping/audit.py:73`) `def _check_config_sync(self)`
- `_check_regions` (method, `game/mapping/audit.py:93`) `def _check_regions(self)`
- `_check_capitals` (method, `game/mapping/audit.py:115`) `def _check_capitals(self)`
- `_check_provinces` (method, `game/mapping/audit.py:134`) `def _check_provinces(self)`
- `_check_settlements` (method, `game/mapping/audit.py:154`) `def _check_settlements(self)`
- `_check_point` (method, `game/mapping/audit.py:182`) `def _check_point(self, label, point, owner)`
- `main` (function, `game/mapping/audit.py:212`) `def main()` - Печатает отчёт и возвращает код выхода.
- `PlateStyle` (class, `game/mapping/map_labels.py:22`) `class PlateStyle` - Размеры и шрифт одной плашки населённого пункта.
- `SettlementPlateLayout` (class, `game/mapping/map_labels.py:31`) `class SettlementPlateLayout` - Ищет непересекающиеся позиции плашек вокруг якорей поселений.
- `__init__` (method, `game/mapping/map_labels.py:45`) `def __init__(self, fonts)` - Создаёт раскладчик и кэширует шрифты служебных подписей.
- `layout` (method, `game/mapping/map_labels.py:62`) `def layout(self, settlements)` - Возвращает плашки, которые помещаются без наложений.
- `_offset_key` (method, `game/mapping/map_labels.py:133`) `def _offset_key(offset)`
- `_sort_key` (method, `game/mapping/map_labels.py:138`) `def _sort_key(settlement, selected_key, style_for)`
- `_reserved_rects` (method, `game/mapping/map_labels.py:155`) `def _reserved_rects(self, chart, bounds)`
- `_find_plate` (method, `game/mapping/map_labels.py:196`) `def _find_plate(self, anchor, width, height, offsets, bounds, placed, reserved)`
- `_scan_plate` (method, `game/mapping/map_labels.py:213`) `def _scan_plate(self, width, height, bounds, placed, reserved)`
- `_fits` (method, `game/mapping/map_labels.py:229`) `def _fits(candidate, bounds, placed, reserved)`
- `lod_level_for_zoom` (function, `game/mapping/mapview/core.py:36`) `def lod_level_for_zoom(zoom)` - Индекс максимального видимого уровня LOD (0 — только столицы).
- `visible_tiers` (function, `game/mapping/mapview/core.py:46`) `def visible_tiers(zoom)` - Какие уровни населённых пунктов показывать при данном масштабе.
- `settlement_visible` (function, `game/mapping/mapview/core.py:52`) `def settlement_visible(province_or_tier, zoom)` - Попадает ли населённый пункт в текущий уровень детализации.
- `visible_provinces` (function, `game/mapping/mapview/core.py:67`) `def visible_provinces(provinces, zoom)` - Провинции, чьи населённые пункты видны при масштабе ``zoom``.
- `visible_settlements` (function, `game/mapping/mapview/core.py:77`) `def visible_settlements(settlements, zoom)` - Синоним :func:`visible_provinces` для списка поселений/провинций.
- `MapCamera` (class, `game/mapping/mapview/core.py:92`) `class MapCamera` - Камера карты: масштаб и сдвиг в нормализованных координатах мира.
- `__init__` (method, `game/mapping/mapview/core.py:95`) `def __init__(self, zoom, center_x, center_y)` - Создаёт камеру и зажимает стартовые масштаб и центр в допустимые границы.
- `reset` (method, `game/mapping/mapview/core.py:113`) `def reset(self)` - Возвращает исходный масштаб и центрирование.

## Internal vs External Edges

- Internal resolved imports (EXTRACTED): 36
- Cross-boundary resolved imports (EXTRACTED): 34

## Connections

- [EXTRACTED] depends_on community 5 <-> 4 (strength 0.9): Extracted import edge crosses communities: game/map_audit.py imports game/mapping/audit.py.
- [EXTRACTED] depends_on community 4 <-> 0 (strength 0.9): Extracted import edge crosses communities: game/mapping/audit.py imports game/campaign/state/__init__.py.
- [EXTRACTED] depends_on community 4 <-> 3 (strength 0.9): Extracted import edge crosses communities: game/mapping/audit.py imports game/core/content.py.
- [EXTRACTED] depends_on community 4 <-> 1 (strength 0.9): Extracted import edge crosses communities: game/mapping/audit.py imports game/world/nations.py.
- [EXTRACTED] depends_on community 4 <-> 2 (strength 0.9): Extracted import edge crosses communities: tests/test_map_features.py imports game/__init__.py.

## Risks

- [taint high] `tests/test_package_layout.py` -> `game/mapping/audit.py` via `subprocess` (2 hops)
- [taint high] `tests/test_package_layout.py` -> `game/world/mapdata.py` via `subprocess` (3 hops)
- [taint high] `tests/test_package_layout.py` -> `game/mapping/__init__.py` via `subprocess` (3 hops)
- [taint high] `tests/test_package_layout.py` -> `game/world/settlements.py` via `subprocess` (3 hops)

## Open Questions

- Why do 1 file(s) lack file-level docs (e.g. `tests/test_map_features.py`)? What purpose do they serve?
- What would break if the most connected file in game/screens/core/map_screen changed?
- Should game/screens/core/map_screen be split, given cohesion 0.50?

## Sources

- `game/mapping/__init__.py`
- `game/mapping/audit.py`
- `game/mapping/map_labels.py`
- `game/mapping/mapview/__init__.py`
- `game/mapping/mapview/core.py`
- `game/mapping/mapview/geometry.py`
- `game/mapping/mapview/scene.py`
- `game/screens/core/map_screen/__init__.py`
- `game/screens/core/map_screen/base.py`
- `game/screens/core/map_screen/map_view.py`
- `game/screens/core/map_screen/side.py`
- `game/world/mapdata.py`
- `game/world/settlements.py`
- `tests/test_map_audit.py`
- `tests/test_map_features.py`
