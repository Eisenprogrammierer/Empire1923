# Subsystem: game_screens_politics_laws

## game/screens/politics/laws/__init__.py
- Doc: Экран «Законы»: разделы законопроектов и действующих законов.  Публичный фасад пакета: разметка...
- Layer: presentation
- Language: py
- Symbols:
  - `LawsScreen` (class, line 21) `class LawsScreen(LawsScreenBase, LawsScreenEvents, LawsScreenDraw, Screen)`
- Depends on: `game/screens/core/base.py`, `game/screens/politics/laws/base.py`, `game/screens/politics/laws/draw.py`, `game/screens/politics/laws/events.py`
- Imported by: `game/presentation/app.py`, `tests/test_laws.py`, `tests/test_ui_buttons.py`

## game/screens/politics/laws/base.py
- Doc: База экрана законов: разметка, данные карточек, вкладки и кнопки.  Экран не хранит копий текстов...
- Layer: presentation
- Language: py
- Symbols:
  - `_format_number` (function, line 44) `def _format_number(value)`
  - `_format_percent` (function, line 53) `def _format_percent(value)`
  - `LawsScreenBase` (class, line 59) `class LawsScreenBase`
  - `__init__` (method, line 62) `def __init__(self, app)`
  - `_build_section_tabs` (method, line 110) `def _build_section_tabs(self)`
  - `_build_mode_tabs` (method, line 155) `def _build_mode_tabs(self)`
  - `_action_width` (method, line 181) `def _action_width(self)`
  - `_sync_tabs` (method, line 201) `def _sync_tabs(self)`
  - `_disable_action_buttons` (method, line 210) `def _disable_action_buttons(self)`
  - `select_section` (method, line 216) `def select_section(self, key)`
  - `select_mode` (method, line 227) `def select_mode(self, mode)`
  - `_cost_text` (method, line 240) `def _cost_text(self, money, mana)`
  - `_composition_text` (method, line 255) `def _composition_text(self, active_law, bill, note)`
  - `_card_data` (method, line 287) `def _card_data(self, law, active_law, bill)`
  - `_visible_entries` (method, line 350) `def _visible_entries(self)`
  - `_card_button_rect` (method, line 383) `def _card_button_rect(self, rect)`
  - `_layout` (method, line 391) `def _layout(self)`
  - `_max_scroll` (method, line 417) `def _max_scroll(self)`
  - `_scroll_track` (method, line 421) `def _scroll_track(self)`
  - `_scroll_track_hit` (method, line 429) `def _scroll_track_hit(self)`
  - `_scroll_to_pos` (method, line 432) `def _scroll_to_pos(self, y)`
  - `_hit_card_button` (method, line 442) `def _hit_card_button(self, pos)`
- Depends on: `game/config.py`, `game/core/content.py`, `game/politics/laws/__init__.py`, `game/presentation/__init__.py`
- Imported by: `game/screens/politics/laws/__init__.py`, `game/screens/politics/laws/draw.py`, `game/screens/politics/laws/events.py`

## game/screens/politics/laws/draw.py
- Layer: presentation
- Language: py
- Symbols:
  - `LawsScreenDraw` (class, line 21) `class LawsScreenDraw`
  - `_draw_header` (method, line 24) `def _draw_header(self, surface)`
  - `_draw_top_hints` (method, line 52) `def _draw_top_hints(self, surface)`
  - `_draw_list_heading` (method, line 83) `def _draw_list_heading(self, surface, count)`
  - `_draw_card` (method, line 127) `def _draw_card(self, surface, item)`
  - `_draw_scrollbar` (method, line 283) `def _draw_scrollbar(self, surface, total)`
  - `_draw_notice` (method, line 308) `def _draw_notice(self, surface)`
  - `draw` (method, line 330) `def draw(self, surface)`
- Depends on: `game/config.py`, `game/core/content.py`, `game/politics/laws/__init__.py`, `game/presentation/__init__.py`, `game/screens/politics/laws/base.py`
- Imported by: `game/screens/politics/laws/__init__.py`

## game/screens/politics/laws/events.py
- Layer: presentation
- Language: py
- Symbols:
  - `LawsScreenEvents` (class, line 15) `class LawsScreenEvents`
  - `_submit` (method, line 18) `def _submit(self, law_key, action)`
  - `_propose` (method, line 28) `def _propose(self, law_key)`
  - `_repeal` (method, line 31) `def _repeal(self, law_key)`
  - `handle_event` (method, line 34) `def handle_event(self, event)`
  - `on_enter` (method, line 70) `def on_enter(self)`
  - `on_new_game` (method, line 78) `def on_new_game(self)`
  - `update` (method, line 88) `def update(self, dt)`
- Depends on: `game/screens/politics/laws/base.py`
- Imported by: `game/screens/politics/laws/__init__.py`
