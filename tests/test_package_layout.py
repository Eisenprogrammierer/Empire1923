"""Структура пакетов ``game`` и совместимость старых путей импорта."""

from __future__ import annotations

import importlib
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

ROOT_ALIASES = {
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

SCREEN_ALIASES = {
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


def test_every_game_package_has_at_most_five_python_modules():
    directories = [ROOT / "game"]
    directories.extend(
        path
        for path in (ROOT / "game").rglob("*")
        if path.is_dir() and path.name != "__pycache__"
    )
    for directory in sorted(directories):
        files = sorted(path.name for path in directory.glob("*.py"))
        if not files:
            continue
        assert len(files) <= 5, f"{directory.relative_to(ROOT)}: {files}"
    screens_packages = sorted(
        path
        for path in (ROOT / "game" / "screens").iterdir()
        if path.is_dir() and path.name != "__pycache__"
    )
    assert len(screens_packages) >= 4


def test_every_game_module_is_at_most_one_thousand_lines():
    modules = sorted((ROOT / "game").rglob("*.py"))
    assert modules
    oversized = {
        str(path.relative_to(ROOT)): len(path.read_text().splitlines())
        for path in modules
        if len(path.read_text().splitlines()) > 1000
    }
    assert not oversized, f"модули длиннее 1000 строк: {oversized}"


def test_legacy_import_paths_are_lazy_aliases_of_canonical_modules():
    assert len(ROOT_ALIASES) == 26
    for old, canonical in ROOT_ALIASES.items():
        assert importlib.import_module(f"game.{old}") is importlib.import_module(
            canonical
        ), old
    for old, canonical in SCREEN_ALIASES.items():
        assert importlib.import_module(
            f"game.screens.{old}"
        ) is importlib.import_module(canonical), old

    # Корневые entrypoint-модули остаются на месте ради main.py и python -m.
    from game.app import App
    from game.map_audit import MapAudit, main

    assert App is importlib.import_module("game.presentation.app").App
    assert MapAudit is importlib.import_module("game.mapping.audit").MapAudit
    assert callable(main)


def test_plain_import_game_does_not_eagerly_import_pygame():
    script = (
        "import sys\n"
        "import game\n"
        "assert 'pygame' not in sys.modules, 'pygame imported eagerly'\n"
        "from game.state import GameState\n"
        "assert GameState().turn == 1\n"
    )
    result = subprocess.run(
        [sys.executable, "-c", script],
        cwd=ROOT,
        capture_output=True,
        text=True,
        timeout=60,
        check=False,
    )
    assert result.returncode == 0, result.stderr
