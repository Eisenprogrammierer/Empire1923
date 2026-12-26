# game/screens/core/map_screen

game/screens/core/map_screen groups 15 files (py) around _point, _polygon, _sprites, _rivers, _parse_map. Диагностика геометрии карты для ручной правки конфигов.  Запуск из корня проекта...

```mermaid
graph LR
    game["game"]
    tests["tests"]
    tests -- "calls into" --> game
```

## game (5.1)

game groups 13 files (py) around _point, _polygon, _sprites, _rivers, _parse_map. Диагностика геометрии карты для ручной правки конфигов.  Запуск из корня проекта...

## tests (5.2)

tests groups 2 files (py) around test_map_issue_string_format, test_clean_map_audit_has_no_errors_or_warnings, test_audit_reports_missing_extra_regions_and_capitals, test_audit_reports_config_and_point_problems, test_audit_reports_settlement_spacing.

**Files**:

- game/mapping/__init__.py
- game/mapping/audit.py
- game/mapping/map_labels.py
- game/mapping/mapview/__init__.py
- game/mapping/mapview/core.py
- game/mapping/mapview/geometry.py
- game/mapping/mapview/scene.py
- game/screens/core/map_screen/__init__.py
- game/screens/core/map_screen/base.py
- game/screens/core/map_screen/map_view.py
- game/screens/core/map_screen/side.py
- game/world/mapdata.py
- game/world/settlements.py
- tests/test_map_audit.py
- tests/test_map_features.py
