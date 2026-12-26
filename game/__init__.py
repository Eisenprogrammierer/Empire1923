"""Пакет игры: состояние, интерфейс, экраны.

Реализация разложена по подпакетам (core, world, campaign, army, politics,
agents, mapping, presentation, screens). Старые пути импорта вроде
``game.state``, ``game.units`` или ``game.assets`` сохранены как ленивые
псевдонимы: они подгружают канонический модуль при первом обращении и не
импортируют pygame и экраны при простом ``import game``.
"""

from __future__ import annotations

import importlib
import importlib.abc
import importlib.util
import sys
from collections.abc import Mapping
from types import ModuleType

_ALIASES = {
    "content": "game.core.content",
    "validation": "game.core.validation",
    "storage": "game.core.storage",
    "settings": "game.core.settings",
    "rules": "game.world.rules",
    "nations": "game.world.nations",
    "mapdata": "game.world.mapdata",
    "settlements": "game.world.settlements",
    "state": "game.campaign.state",
    "spells": "game.campaign.spells",
    "story": "game.campaign.story",
    "saves": "game.campaign.saves",
    "units": "game.army.units",
    "military": "game.army.military",
    "demography": "game.society.demography",
    "institutions": "game.politics.institutions",
    "projects": "game.politics.projects",
    "decisions": "game.politics.decisions",
    "strategy": "game.politics.strategy",
    "diplomacy": "game.agents.diplomacy",
    "ai": "game.agents.ai",
    "fsm": "game.agents.fsm",
    "mapview": "game.mapping.mapview",
    "map_labels": "game.mapping.map_labels",
    "assets": "game.presentation.assets",
    "ui": "game.presentation.ui",
}


class _AliasLoader(importlib.abc.Loader):
    """Загружает канонический модуль вместо устаревшего имени."""

    def __init__(self, target: str) -> None:
        self._target = target

    def create_module(self, spec: importlib.machinery.ModuleSpec) -> ModuleType:
        return importlib.import_module(self._target)

    def exec_module(self, module: ModuleType) -> None:
        """Канонический модуль уже выполнен при импорте."""


class _AliasFinder(importlib.abc.MetaPathFinder):
    """Находит устаревшие имена модулей по таблице псевдонимов."""

    def __init__(self, prefix: str, aliases: Mapping[str, str]) -> None:
        self._prefix = prefix
        self._aliases = aliases

    def find_spec(
        self, fullname: str, path: object = None, target: object = None
    ) -> importlib.machinery.ModuleSpec | None:
        if not fullname.startswith(self._prefix):
            return None
        key = fullname[len(self._prefix):]
        canonical = self._aliases.get(key)
        if canonical is None:
            return None
        loader = _AliasLoader(canonical)
        return importlib.util.spec_from_loader(fullname, loader)


def register_aliases(prefix: str, aliases: Mapping[str, str]) -> None:
    """Устанавливает ленивые псевдонимы модулей для пакета ``prefix``."""

    if not any(isinstance(finder, _AliasFinder) and finder._prefix == prefix for finder in sys.meta_path):
        sys.meta_path.append(_AliasFinder(prefix, aliases))


register_aliases(f"{__name__}.", _ALIASES)

__all__ = ["register_aliases"]
