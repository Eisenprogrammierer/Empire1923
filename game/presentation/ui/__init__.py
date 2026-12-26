"""Простые UI-примитивы: шрифты, панели, текст, кнопки и поля ввода.

Публичный фасад пакета: чистые данные плейсхолдеров — в ``data.py``,
текстовые примитивы — в ``text.py``, графические примитивы и фоллбеки — в
``drawing.py``, интерактивные виджеты — в ``widgets.py``. Все прежние имена
доступны из ``game.presentation.ui``.
"""

from __future__ import annotations

from game.presentation.ui.data import (
    SPRITE_LABELS,
)
from game.presentation.ui.drawing import (
    Fonts,
    draw_bar,
    draw_gui_or_placeholder,
    draw_hatch,
    draw_icon_or_placeholder,
    draw_panel,
    draw_placeholder,
    draw_scroll_or_placeholder,
    draw_tile_or_placeholder,
    find_cyrillic_font,
    format_number,
    sprite_label,
)
from game.presentation.ui.text import (
    FittedText,
    draw_fitted_text,
    draw_text,
    draw_wrapped,
    ellipsize,
    fit_text_line,
    fit_wrapped_text,
    wrap_text,
)
from game.presentation.ui.widgets import (
    Button,
    InputField,
    SectionTitle,
)

__all__ = [
    "SPRITE_LABELS",
    "Button",
    "FittedText",
    "Fonts",
    "InputField",
    "SectionTitle",
    "draw_bar",
    "draw_fitted_text",
    "draw_gui_or_placeholder",
    "draw_hatch",
    "draw_icon_or_placeholder",
    "draw_panel",
    "draw_placeholder",
    "draw_scroll_or_placeholder",
    "draw_text",
    "draw_tile_or_placeholder",
    "draw_wrapped",
    "ellipsize",
    "find_cyrillic_font",
    "fit_text_line",
    "fit_wrapped_text",
    "format_number",
    "sprite_label",
    "wrap_text",
]
