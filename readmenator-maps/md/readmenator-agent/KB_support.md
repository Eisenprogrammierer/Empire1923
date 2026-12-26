# Subsystem: support

## game/screens/politics/support/__init__.py
- Doc: Экран политики: шкалы поддержки народа и институтов из JSON.
- Layer: presentation
- Language: py
- Depends on: `game/screens/politics/support/screen.py`
- Imported by: `game/presentation/app.py`

## game/screens/politics/support/screen.py
- Doc: Экран политики: шкалы поддержки, фракции, переворот и их данные из JSON.  Экран ничего не хранит...
- Layer: presentation
- Language: py
- Symbols:
  - `_format_number` (function, line 57) `def _format_number(value)`
  - `_format_percent` (function, line 66) `def _format_percent(value)`
  - `_tab_label` (function, line 72) `def _tab_label(key)`
  - `PoliticsScreen` (class, line 80) `class PoliticsScreen(Screen)`
  - `__init__` (method, line 85) `def __init__(self, app)`
  - `_build_tabs` (method, line 95) `def _build_tabs(self)`
  - `_sync_tabs` (method, line 132) `def _sync_tabs(self)`
  - `select_tab` (method, line 138) `def select_tab(self, key)`
  - `_body_rect` (method, line 148) `def _body_rect(self)`
  - `_support_entries` (method, line 157) `def _support_entries(self)`
  - `_faction_entries` (method, line 219) `def _faction_entries(self)`
  - `_coup_info` (method, line 267) `def _coup_info(self)`
  - `_layout` (method, line 334) `def _layout(self)`
  - `_faction_layout` (method, line 366) `def _faction_layout(self)`
  - `_coup_rects` (method, line 385) `def _coup_rects(self)`
  - `on_enter` (method, line 394) `def on_enter(self)`
  - `on_new_game` (method, line 398) `def on_new_game(self)`
  - `_sync_notice` (method, line 406) `def _sync_notice(self)`
  - `handle_event` (method, line 440) `def handle_event(self, event)`
  - `update` (method, line 444) `def update(self, dt)`
  - `_draw_header` (method, line 451) `def _draw_header(self, surface)`
  - `_draw_section_heading` (method, line 481) `def _draw_section_heading(self, surface, body, title, hint)`
  - `_draw_row` (method, line 512) `def _draw_row(self, surface, row)`
  - `_draw_faction_card` (method, line 587) `def _draw_faction_card(self, surface, entry, rect)`
  - `_draw_notice` (method, line 687) `def _draw_notice(self, surface, body)`
  - `_draw_support` (method, line 711) `def _draw_support(self, surface, body)`
  - `_draw_factions` (method, line 737) `def _draw_factions(self, surface, body)`
  - `_draw_coup` (method, line 763) `def _draw_coup(self, surface, body)`
  - `draw` (method, line 865) `def draw(self, surface)`
- Depends on: `game/config.py`, `game/core/content.py`, `game/politics/__init__.py`, `game/presentation/__init__.py`, `game/screens/core/base.py`
- Imported by: `game/screens/politics/support/__init__.py`, `tests/test_politics_overview_ui.py`, `tests/test_politics_support_ui.py`
