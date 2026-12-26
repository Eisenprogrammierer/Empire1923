"""Экраны игры: реализация разложена по тематическим подпакетам.

Старые пути импорта вроде ``game.screens.map_screen`` сохранены как ленивые
псевдонимы канонических модулей.
"""

from __future__ import annotations

from game import register_aliases

_ALIASES = {
    "base": "game.screens.core.base",
    "main_menu": "game.screens.core.main_menu",
    "map_screen": "game.screens.core.map_screen",
    "saves": "game.screens.core.saves",
    "economy": "game.screens.realm.economy",
    "army": "game.screens.realm.army",
    "institutions": "game.screens.realm.institutions",
    "projects": "game.screens.realm.projects",
    "council": "game.screens.politics.council",
    "decisions": "game.screens.politics.decisions",
    "diplomacy": "game.screens.politics.diplomacy",
    "nations": "game.screens.politics.nations",
    "magic": "game.screens.command.magic",
    "military": "game.screens.command.military",
    "strategy": "game.screens.command.strategy",
    "world": "game.screens.command.world",
    "story": "game.screens.narrative.story",
}

register_aliases(f"{__name__}.", _ALIASES)
