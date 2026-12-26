# Subsystem: game_screens_politics

## game/screens/politics/__init__.py
- Layer: presentation
- Language: py

## game/screens/politics/council.py
- Doc: Экран совета: разговор с FSM-советником по сценариям из JSON.
- Layer: presentation
- Language: py
- Symbols:
  - `CouncilScreen` (class, line 22) `class CouncilScreen(Screen)`
  - `__init__` (method, line 28) `def __init__(self, app)`
  - `_context` (method, line 85) `def _context(self)`
  - `_reset` (method, line 92) `def _reset(self)`
  - `on_new_game` (method, line 100) `def on_new_game(self)`
  - `_refresh_options` (method, line 103) `def _refresh_options(self)`
  - `_send_current` (method, line 118) `def _send_current(self)`
  - `_send` (method, line 121) `def _send(self, preset)`
  - `_choose` (method, line 136) `def _choose(self, transition)`
  - `handle_event` (method, line 149) `def handle_event(self, event)`
  - `update` (method, line 197) `def update(self, dt)`
  - `_messages_view` (method, line 209) `def _messages_view(self)`
  - `_layout_messages` (method, line 219) `def _layout_messages(self, view)`
  - `_entries_height` (method, line 269) `def _entries_height(entries)`
  - `_max_scroll` (method, line 276) `def _max_scroll(self)`
  - `_positioned_messages` (method, line 282) `def _positioned_messages(self, view)`
  - `_scroll_track` (method, line 331) `def _scroll_track(self, view)`
  - `_scroll_track_hit` (method, line 340) `def _scroll_track_hit(self)`
  - `_scroll_to_pos` (method, line 343) `def _scroll_to_pos(self, y)`
  - `_draw_messages` (method, line 354) `def _draw_messages(self, surface)`
  - `_draw_scrollbar` (method, line 413) `def _draw_scrollbar(self, surface, view, total, max_scroll)`
  - `_draw_chat` (method, line 436) `def _draw_chat(self, surface)`
  - `_draw_portrait` (method, line 505) `def _draw_portrait(self, surface, panel)`
  - `_draw_side` (method, line 598) `def _draw_side(self, surface)`
  - `draw` (method, line 711) `def draw(self, surface)`
- Depends on: `game/agents/fsm.py`, `game/config.py`, `game/core/content.py`, `game/presentation/__init__.py`, `game/screens/core/base.py`, `game/world/nations.py`
- Imported by: `game/presentation/app.py`

## game/screens/politics/decisions.py
- Layer: presentation
- Language: py
- Symbols:
  - `DecisionsScreen` (class, line 23) `class DecisionsScreen(Screen)`
  - `__init__` (method, line 28) `def __init__(self, app)`
  - `_refresh` (method, line 58) `def _refresh(self)`
  - `on_enter` (method, line 61) `def on_enter(self)`
  - `on_new_game` (method, line 65) `def on_new_game(self)`
  - `_end_turn` (method, line 70) `def _end_turn(self)`
  - `_rows` (method, line 76) `def _rows(self)`
  - `_max_scroll` (method, line 91) `def _max_scroll(self)`
  - `_row_rect` (method, line 94) `def _row_rect(self, y)`
  - `_row_button_rect` (method, line 102) `def _row_button_rect(self, row_rect)`
  - `handle_event` (method, line 112) `def handle_event(self, event)`
  - `_apply` (method, line 138) `def _apply(self, decision)`
  - `update` (method, line 147) `def update(self, dt)`
  - `_draw_header` (method, line 157) `def _draw_header(self, surface)`
  - `_draw_decision` (method, line 190) `def _draw_decision(self, surface, row)`
  - `draw` (method, line 272) `def draw(self, surface)`
- Depends on: `game/config.py`, `game/politics/decisions.py`, `game/presentation/__init__.py`, `game/screens/core/base.py`
- Imported by: `game/presentation/app.py`

## game/screens/politics/diplomacy.py
- Layer: presentation
- Language: py
- Symbols:
  - `DiplomacyScreen` (class, line 20) `class DiplomacyScreen(Screen)`
  - `__init__` (method, line 25) `def __init__(self, app)`
  - `select` (method, line 49) `def select(self, key)`
  - `on_enter` (method, line 57) `def on_enter(self)`
  - `on_new_game` (method, line 62) `def on_new_game(self)`
  - `_nation` (method, line 69) `def _nation(self)`
  - `_layout` (method, line 76) `def _layout(self)`
  - `_selector_viewport` (method, line 89) `def _selector_viewport(self)`
  - `_max_scroll` (method, line 98) `def _max_scroll(self)`
  - `_cards` (method, line 105) `def _cards(self)`
  - `_description_rect` (method, line 121) `def _description_rect(self, detail)`
  - `_agenda_rect` (method, line 126) `def _agenda_rect(self, detail)`
  - `_action_rects` (method, line 131) `def _action_rects(self)`
  - `handle_event` (method, line 156) `def handle_event(self, event)`
  - `_apply` (method, line 180) `def _apply(self, action)`
  - `update` (method, line 190) `def update(self, dt)`
  - `_draw_header` (method, line 197) `def _draw_header(self, surface)`
  - `_draw_card` (method, line 219) `def _draw_card(self, surface, key, rect)`
  - `_draw_selector` (method, line 324) `def _draw_selector(self, surface)`
  - `_stat_cell` (method, line 360) `def _stat_cell(self, surface, rect, label, value)`
  - `_draw_detail` (method, line 383) `def _draw_detail(self, surface)`
  - `draw` (method, line 627) `def draw(self, surface)`
- Depends on: `game/agents/diplomacy.py`, `game/config.py`, `game/presentation/__init__.py`, `game/screens/core/base.py`, `game/world/nations.py`
- Imported by: `game/presentation/app.py`

## game/screens/politics/nations.py
- Layer: presentation
- Language: py
- Symbols:
  - `NationsScreen` (class, line 16) `class NationsScreen(Screen)`
  - `__init__` (method, line 21) `def __init__(self, app)`
  - `_max_scroll` (method, line 25) `def _max_scroll(self)`
  - `_cards` (method, line 32) `def _cards(self)`
  - `on_enter` (method, line 53) `def on_enter(self)`
  - `on_new_game` (method, line 56) `def on_new_game(self)`
  - `handle_event` (method, line 60) `def handle_event(self, event)`
  - `_description_rect` (method, line 66) `def _description_rect(self, rect)`
  - `_agenda_rect` (method, line 71) `def _agenda_rect(self, rect)`
  - `_stats` (method, line 76) `def _stats(self, key)`
  - `_draw_card` (method, line 104) `def _draw_card(self, surface, key, rect)`
  - `draw` (method, line 267) `def draw(self, surface)`
- Depends on: `game/agents/diplomacy.py`, `game/config.py`, `game/presentation/__init__.py`, `game/screens/core/base.py`, `game/world/nations.py`
- Imported by: `game/presentation/app.py`
