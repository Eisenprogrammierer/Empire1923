# Subsystem: narrative

## game/screens/narrative/__init__.py
- Layer: presentation
- Language: py

## game/screens/narrative/demography.py
- Doc: handle_escape: ESC закрывает статистику и возвращает на предыдущий экран.
- Layer: presentation
- Language: py
- Symbols:
  - `DemographyScreen` (class, line 31) `class DemographyScreen(Screen)`
  - `__init__` (method, line 36) `def __init__(self, app)`
  - `on_enter` (method, line 56) `def on_enter(self)`
  - `on_new_game` (method, line 61) `def on_new_game(self)`
  - `update` (method, line 67) `def update(self, dt)`
  - `close` (method, line 72) `def close(self)`
  - `handle_escape` (method, line 82) `def handle_escape(self)`
  - `handle_event` (method, line 88) `def handle_event(self, event)`
  - `_summary_rect` (method, line 97) `def _summary_rect(self, content)`
  - `_columns` (method, line 107) `def _columns(self, content)`
  - `_left_panels` (method, line 128) `def _left_panels(self, rect)`
  - `_right_panels` (method, line 142) `def _right_panels(self, rect)`
  - `draw` (method, line 167) `def draw(self, surface)`
  - `_draw_summary` (method, line 226) `def _draw_summary(self, surface, content)`
  - `_draw_population` (method, line 262) `def _draw_population(self, surface, rect)`
  - `_draw_literacy` (method, line 418) `def _draw_literacy(self, surface, rect)`
  - `_draw_quality` (method, line 505) `def _draw_quality(self, surface, rect, kind)`
  - `_draw_readiness` (method, line 605) `def _draw_readiness(self, surface, rect)`
- Depends on: `game/army/__init__.py`, `game/config.py`, `game/core/content.py`, `game/presentation/__init__.py`, `game/screens/core/base.py`, `game/society/__init__.py`
- Imported by: `game/presentation/app.py`

## game/screens/narrative/story.py
- Doc: Полноэкранные слайды: пролог и доклады хода.  Экран ничего не знает о сценарии: он получает...
- Layer: presentation
- Language: py
- Symbols:
  - `StoryScreen` (class, line 30) `class StoryScreen(Screen)`
  - `__init__` (method, line 36) `def __init__(self, app)`
  - `start` (method, line 69) `def start(self, slides, on_complete)`
  - `_sync_buttons` (method, line 85) `def _sync_buttons(self)`
  - `_next` (method, line 91) `def _next(self)`
  - `_prev` (method, line 101) `def _prev(self)`
  - `finish` (method, line 106) `def finish(self)`
  - `handle_escape` (method, line 118) `def handle_escape(self)`
  - `handle_event` (method, line 124) `def handle_event(self, event)`
  - `update` (method, line 134) `def update(self, dt)`
  - `_draw_background` (method, line 139) `def _draw_background(self, surface)`
  - `_coat_icon` (method, line 156) `def _coat_icon(key)`
  - `_rival_key` (method, line 165) `def _rival_key(self, slide)`
  - `_art_theme` (method, line 176) `def _art_theme(self, slide)`
  - `_draw_caption` (method, line 243) `def _draw_caption(self, surface, inner, slide, accent)`
  - `_draw_slide_image` (method, line 263) `def _draw_slide_image(self, surface, inner, slide, accent)`
  - `_draw_illustration` (method, line 298) `def _draw_illustration(self, surface, art_rect, slide, accent)`
  - `_draw_page_dots` (method, line 423) `def _draw_page_dots(self, surface)`
  - `draw` (method, line 436) `def draw(self, surface)`
- Depends on: `game/campaign/story.py`, `game/config.py`, `game/presentation/__init__.py`, `game/screens/core/base.py`, `game/world/nations.py`
- Imported by: `game/presentation/app.py`
