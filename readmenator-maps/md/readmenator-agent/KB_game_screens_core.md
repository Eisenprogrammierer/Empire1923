# Subsystem: game_screens_core

## game/screens/core/__init__.py
- Layer: presentation
- Language: py

## game/screens/core/base.py
- Doc: state: Текущее состояние партии или ``None`` до её старта.
- Layer: presentation
- Language: py
- Symbols:
  - `Screen` (class, line 10) `class Screen`
  - `__init__` (method, line 17) `def __init__(self, app)`
  - `state` (method, line 24) `def state(self)`
  - `content_rect` (method, line 29) `def content_rect(self)`
  - `on_enter` (method, line 36) `def on_enter(self)`
  - `on_new_game` (method, line 39) `def on_new_game(self)`
  - `handle_event` (method, line 42) `def handle_event(self, event)`
  - `update` (method, line 45) `def update(self, dt)`
  - `draw` (method, line 48) `def draw(self, surface)`
  - `notify` (method, line 53) `def notify(self, message)`
  - `current_notice` (method, line 60) `def current_notice(self)`
  - `handle_buttons` (method, line 69) `def handle_buttons(self, event, buttons)`
  - `draw_buttons` (method, line 77) `def draw_buttons(self, surface, buttons)`
- Depends on: `game/config.py`
- Imported by: `game/screens/command/magic.py`, `game/screens/command/military/__init__.py`, `game/screens/command/strategy.py`, `game/screens/command/world.py`, `game/screens/core/main_menu.py`, `game/screens/core/map_screen/__init__.py`, `game/screens/core/saves.py`, `game/screens/narrative/demography.py`, `game/screens/narrative/story.py`, `game/screens/politics/council.py`, `game/screens/politics/decisions.py`, `game/screens/politics/diplomacy.py`, `game/screens/politics/laws/__init__.py`, `game/screens/politics/nations.py`, `game/screens/politics/support/screen.py`, `game/screens/realm/army.py`, `game/screens/realm/economy.py`, `game/screens/realm/institutions.py`, `game/screens/realm/projects/__init__.py`

## game/screens/core/main_menu.py
- Layer: presentation
- Language: py
- Symbols:
  - `MainMenuScreen` (class, line 13) `class MainMenuScreen(Screen)`
  - `__init__` (method, line 19) `def __init__(self, app)`
  - `on_enter` (method, line 58) `def on_enter(self)`
  - `_new_game` (method, line 61) `def _new_game(self)`
  - `_continue` (method, line 64) `def _continue(self)`
  - `_saves` (method, line 69) `def _saves(self)`
  - `_quit` (method, line 72) `def _quit(self)`
  - `update` (method, line 75) `def update(self, dt)`
  - `handle_event` (method, line 78) `def handle_event(self, event)`
  - `_draw_background` (method, line 83) `def _draw_background(self, surface)`
  - `_draw_key_art` (method, line 99) `def _draw_key_art(self, surface)`
  - `draw` (method, line 197) `def draw(self, surface)`
- Depends on: `game/config.py`, `game/presentation/__init__.py`, `game/screens/core/base.py`, `game/world/nations.py`
- Imported by: `game/presentation/app.py`

## game/screens/core/saves.py
- Layer: presentation
- Language: py
- Symbols:
  - `SavesScreen` (class, line 24) `class SavesScreen(Screen)`
  - `__init__` (method, line 29) `def __init__(self, app)`
  - `show_chrome` (method, line 43) `def show_chrome(self)`
  - `refresh` (method, line 50) `def refresh(self)`
  - `on_enter` (method, line 60) `def on_enter(self)`
  - `on_new_game` (method, line 63) `def on_new_game(self)`
  - `_back` (method, line 66) `def _back(self)`
  - `_row_rect` (method, line 71) `def _row_rect(self, index)`
  - `_actions` (method, line 80) `def _actions(self, slot, row)`
  - `handle_event` (method, line 93) `def handle_event(self, event)`
  - `_save` (method, line 113) `def _save(self, slot)`
  - `_load` (method, line 118) `def _load(self, slot)`
  - `_delete` (method, line 124) `def _delete(self, slot)`
  - `update` (method, line 136) `def update(self, dt)`
  - `_draw_row` (method, line 141) `def _draw_row(self, surface, index, slot)`
  - `draw` (method, line 245) `def draw(self, surface)`
- Depends on: `game/campaign/saves.py`, `game/config.py`, `game/core/storage.py`, `game/presentation/__init__.py`, `game/screens/core/base.py`
- Imported by: `game/presentation/app.py`
