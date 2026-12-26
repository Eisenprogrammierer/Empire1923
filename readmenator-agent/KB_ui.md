# Subsystem: ui

## game/presentation/ui/__init__.py
- Doc: Простые UI-примитивы: шрифты, панели, текст, кнопки и поля ввода.  Публичный фасад пакета...
- Layer: presentation
- Language: py
- Depends on: `game/presentation/ui/drawing.py`, `game/presentation/ui/text.py`, `game/presentation/ui/widgets.py`

## game/presentation/ui/drawing.py
- Doc: Графические примитивы: шрифты, панели, штриховка и плейсхолдеры.  Выделено из...
- Layer: presentation
- Language: py
- Symbols:
  - `find_cyrillic_font` (function, line 16) `def find_cyrillic_font()`
  - `Fonts` (class, line 28) `class Fonts`
  - `format_number` (function, line 49) `def format_number(value)`
  - `draw_panel` (function, line 55) `def draw_panel(surface, rect, fill, border, radius, width)`
  - `draw_hatch` (function, line 72) `def draw_hatch(surface, rect, color, step)`
  - `draw_placeholder` (function, line 89) `def draw_placeholder(surface, fonts, rect, label, color, font_size)`
  - `sprite_label` (function, line 114) `def sprite_label(name)`
  - `draw_gui_or_placeholder` (function, line 120) `def draw_gui_or_placeholder(surface, fonts, name, rect)`
  - `draw_tile_or_placeholder` (function, line 147) `def draw_tile_or_placeholder(surface, fonts, name, rect)`
  - `draw_scroll_or_placeholder` (function, line 174) `def draw_scroll_or_placeholder(surface, fonts, name, rect)`
  - `draw_icon_or_placeholder` (function, line 202) `def draw_icon_or_placeholder(surface, fonts, name, rect)`
  - `draw_bar` (function, line 238) `def draw_bar(surface, rect, ratio, fill_color, background)`
  - `__init__` (method, line 31) `def __init__(self)`
  - `get` (method, line 37) `def get(self, size, bold)`
- Depends on: `game/config.py`, `game/presentation/__init__.py`
- Imported by: `game/presentation/ui/__init__.py`, `game/presentation/ui/text.py`, `game/presentation/ui/widgets.py`

## game/presentation/ui/text.py
- Doc: Текстовые примитивы: перенос, обрезка, подбор кегля и отрисовка строк.  Выделено из...
- Layer: presentation
- Language: py
- Symbols:
  - `draw_text` (function, line 17) `def draw_text(surface, text, font, color, pos, anchor)`
  - `ellipsize` (function, line 33) `def ellipsize(text, font, max_width)`
  - `wrap_text` (function, line 45) `def wrap_text(text, font, max_width)`
  - `FittedText` (class, line 79) `class FittedText`
  - `fit_wrapped_text` (function, line 144) `def fit_wrapped_text(text, fonts, max_width, max_height)`
  - `draw_fitted_text` (function, line 185) `def draw_fitted_text(surface, text, fonts, color, rect)`
  - `fit_text_line` (function, line 213) `def fit_text_line(text, fonts, max_width)`
  - `draw_wrapped` (function, line 234) `def draw_wrapped(surface, text, font, color, rect, line_gap)`
  - `__init__` (method, line 82) `def __init__(self, font, font_size, lines, line_gap)`
  - `line_height` (method, line 95) `def line_height(self)`
  - `width` (method, line 101) `def width(self)`
  - `height` (method, line 107) `def height(self)`
  - `is_truncated` (method, line 113) `def is_truncated(self)`
  - `text` (method, line 119) `def text(self)`
  - `draw` (method, line 124) `def draw(self, surface, color, rect)`
- Depends on: `game/presentation/ui/drawing.py`
- Imported by: `game/presentation/ui/__init__.py`, `game/presentation/ui/widgets.py`

## game/presentation/ui/widgets.py
- Doc: Виджеты интерфейса: кнопка, поле ввода и заголовок секции.  Выделено из...
- Layer: presentation
- Language: py
- Symbols:
  - `Button` (class, line 22) `class Button`
  - `InputField` (class, line 192) `class InputField`
  - `SectionTitle` (class, line 312) `class SectionTitle`
  - `__init__` (method, line 25) `def __init__(self, rect, label, on_click)`
  - `handle_event` (method, line 47) `def handle_event(self, event)`
  - `has_icon` (method, line 65) `def has_icon(self)`
  - `icon_size` (method, line 70) `def icon_size(self)`
  - `available_label_width` (method, line 75) `def available_label_width(self)`
  - `required_width` (method, line 85) `def required_width(cls, label, fonts)`
  - `draw` (method, line 111) `def draw(self, surface, fonts, mouse_pos)`
  - `__init__` (method, line 200) `def __init__(self, rect, text)`
  - `contains` (method, line 225) `def contains(self, pos)`
  - `set_text` (method, line 230) `def set_text(self, text)`
  - `handle_key` (method, line 235) `def handle_key(self, event)`
  - `draw` (method, line 265) `def draw(self, surface, fonts)`
  - `draw` (method, line 316) `def draw(surface, fonts, pos, text, width, color, font_size, icon)`
- Depends on: `game/config.py`, `game/presentation/__init__.py`, `game/presentation/ui/drawing.py`, `game/presentation/ui/text.py`
- Imported by: `game/presentation/ui/__init__.py`
