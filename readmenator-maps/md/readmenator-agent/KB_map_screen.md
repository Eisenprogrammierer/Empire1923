# Subsystem: map_screen

## game/screens/core/map_screen/__init__.py
- Doc: ruff: noqa: F401
- Layer: presentation
- Language: py
- Symbols:
  - `MapScreen` (class, line 25) `class MapScreen(MapScreenBase, MapScreenMapMixin, MapScreenSideMixin, Screen)`
- Depends on: `game/screens/core/base.py`, `game/screens/core/map_screen/base.py`, `game/screens/core/map_screen/map_view.py`, `game/screens/core/map_screen/side.py`
- Imported by: `game/presentation/app.py`

## game/screens/core/map_screen/base.py
- Doc: visible_settlements: Населённые пункты, попадающие в текущий уровень LOD.
- Layer: presentation
- Language: py
- Symbols:
  - `_owner_border` (function, line 21) `def _owner_border(owner)`
  - `_shade` (function, line 26) `def _shade(color, factor)`
  - `_mix` (function, line 30) `def _mix(first, second, ratio)`
  - `MapScreenBase` (class, line 68) `class MapScreenBase`
  - `__init__` (method, line 73) `def __init__(self, app)`
  - `_layout` (method, line 105) `def _layout(self)`
  - `_base_map_geometry` (method, line 124) `def _base_map_geometry(self, map_rect)`
  - `_base_chart_rect` (method, line 137) `def _base_chart_rect(self, map_rect)`
  - `_map_geometry` (method, line 146) `def _map_geometry(self, map_rect)`
  - `_chart_rect` (method, line 152) `def _chart_rect(self, map_rect)`
  - `_all_settlements` (method, line 155) `def _all_settlements(self)`
  - `visible_settlements` (method, line 168) `def visible_settlements(self)`
  - `_plate_style` (method, line 175) `def _plate_style(self, tier)`
  - `_visible_provinces` (method, line 186) `def _visible_provinces(self)`
  - `visible_provinces` (method, line 193) `def visible_provinces(self)`
  - `zoom_at` (method, line 198) `def zoom_at(self, factor, anchor)`
  - `pan_by` (method, line 209) `def pan_by(self, dx, dy)`
  - `reset_view` (method, line 215) `def reset_view(self)`
  - `_province_rect` (method, line 220) `def _province_rect(self, province, scale, origin)`
  - `_selected` (method, line 232) `def _selected(self)`
  - `_province_at` (method, line 237) `def _province_at(self, pos)`
  - `_select_at` (method, line 271) `def _select_at(self, pos)`
  - `handle_event` (method, line 278) `def handle_event(self, event)`
  - `_develop_selected` (method, line 289) `def _develop_selected(self)`
  - `on_enter` (method, line 296) `def on_enter(self)`
  - `on_new_game` (method, line 299) `def on_new_game(self)`
  - `_ensure_selection` (method, line 307) `def _ensure_selection(self)`
  - `update` (method, line 324) `def update(self, dt)`
- Depends on: `game/campaign/state/__init__.py`, `game/config.py`, `game/mapping/__init__.py`, `game/mapping/map_labels.py`, `game/presentation/__init__.py`, `game/world/__init__.py`, `game/world/mapdata.py`, `game/world/nations.py`, `game/world/settlements.py`
- Imported by: `game/screens/core/map_screen/__init__.py`, `game/screens/core/map_screen/map_view.py`, `game/screens/core/map_screen/side.py`

## game/screens/core/map_screen/map_view.py
- Doc: Отрисовка карты провинций: подложка, поселения и военный оверлей.  Выделено из...
- Layer: presentation
- Language: py
- Symbols:
  - `MapScreenMapMixin` (class, line 35) `class MapScreenMapMixin`
  - `_draw_map` (method, line 38) `def _draw_map(self, surface, map_rect)`
  - `_military_formations_by_district` (method, line 179) `def _military_formations_by_district(self)`
  - `_draw_military_overlay` (method, line 193) `def _draw_military_overlay(self, surface, map_rect, scale, origin, parchment)`
  - `_plate_layout` (method, line 302) `def _plate_layout(self, scale, origin, chart)`
  - `_draw_settlement_plate` (method, line 326) `def _draw_settlement_plate(self, surface, settlement, plate, parchment)`
  - `_draw_province_plate` (method, line 417) `def _draw_province_plate(self, surface, province, plate, parchment)`
  - `_draw_tags` (method, line 443) `def _draw_tags(self, surface, map_rect, parchment)`
  - `_tag` (method, line 460) `def _tag(self, surface, text, pos, parchment, anchor)`
- Depends on: `game/campaign/state/__init__.py`, `game/config.py`, `game/mapping/__init__.py`, `game/mapping/map_labels.py`, `game/presentation/__init__.py`, `game/screens/core/map_screen/base.py`, `game/world/mapdata.py`, `game/world/nations.py`, `game/world/settlements.py`
- Imported by: `game/screens/core/map_screen/__init__.py`

## game/screens/core/map_screen/side.py
- Doc: Боковая панель, хроника и общая отрисовка экрана провинций.  Выделено из...
- Layer: presentation
- Language: py
- Symbols:
  - `MapScreenSideMixin` (class, line 18) `class MapScreenSideMixin`
  - `_draw_side` (method, line 21) `def _draw_side(self, surface, side)`
  - `_draw_log` (method, line 250) `def _draw_log(self, surface, log_rect)`
  - `draw` (method, line 277) `def draw(self, surface)`
- Depends on: `game/campaign/state/__init__.py`, `game/config.py`, `game/presentation/__init__.py`, `game/screens/core/map_screen/base.py`, `game/world/nations.py`
- Imported by: `game/screens/core/map_screen/__init__.py`
