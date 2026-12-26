"""Сквозные проверки: новый контент добавляется только правкой JSON."""

from __future__ import annotations

import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

SCRIPT = r"""
import json

import pygame

from game import assets, mapdata
from game.app import App
from game.decisions import (
    CATEGORY_ORDER,
    available_decisions,
    category_icon,
    execute_decision,
)
from game.diplomacy import action_icon
from game.institutions import CATALOG as INSTITUTIONS, build_context as institution_context
from game.nations import FOREIGN_NATION_KEYS, NATION_ORDER, NATIONS
from game import projects as projects_cfg
from game.settlements import SATELLITES, build_settlements
from game.spells import SPELLS
from game.state import GameState, STRATEGY_KEYS
from game.story import intro_slides, report_slides
from game.strategy import (
    allocate,
    apply_strategy_orders,
    effect_text,
    icon_for,
)
from game.units import UNITS

assert "testland" in NATION_ORDER
assert "testland" in FOREIGN_NATION_KEYS
assert NATIONS["testland"].name == "Тестландия"
assert NATIONS["testland"].coat == "republic.jpg"
assert "testland" in mapdata.REGION_SHAPES
assert "testland" in mapdata.CAPITAL_ANCHORS

state = GameState()
province = state.get_province("test_capital")
assert province is not None and province.owner == "testland"
assert "testland" in state.nations
assert any(item.key == "test_village" for item in SATELLITES)
settlements = build_settlements(state.provinces)
assert any(item.key == "test_village" for item in settlements)

assert "dragoons" in UNITS
before_army = state.army.get("dragoons", 0)
ok, message = state.recruit("dragoons")
assert ok and state.army["dragoons"] == before_army + 1, message

assert "blessing" in SPELLS
mana_before = state.metrics.mana
ok, message = state.cast_spell("blessing")
assert ok, message
assert round(state.metrics.mana) == round(mana_before - 10)
assert GameState.from_dict(state.to_dict()).to_dict() == state.to_dict()

assert "armaments" in STRATEGY_KEYS
assert icon_for("armaments") == "lorc/gears"
strategy_state = GameState()
money_before = strategy_state.metrics.money
ok, message = allocate(strategy_state, "armaments", 1)
assert ok, message
assert round(money_before - strategy_state.metrics.money) == 5
events = apply_strategy_orders(strategy_state)
assert round(strategy_state.metrics.money - money_before) == 5
assert any("Арсенал" in event for event in events)
assert "+10" in effect_text(strategy_state, "armaments")

slides = intro_slides(state)
assert slides[-1].key == "intro_custom"
assert slides[-1].title == "Новый слайд"
assert slides[-1].image == "story/prologue_01.png"
report = report_slides(state)
assert any("Тестландия" in slide.text for slide in report)

assert CATEGORY_ORDER == ("Полки", "Подати", "Земли", "Чары", "Ведомства", "Указы")
decisions = available_decisions(state)
assert {item.category for item in decisions} == set(CATEGORY_ORDER)
assert any(item.action == "funding" for item in decisions)
assert category_icon("Подати") == "delapouite/stockpiles"
tax_decision = next(item for item in decisions if item.action == "tax")
ok, message = execute_decision(state, tax_decision)
assert ok, message
assert action_icon("gift") == "delapouite/stockpiles"

assert "test_ministry" in INSTITUTIONS.tab_keys
test_tab = INSTITUTIONS.tab("test_ministry")
test_card_config = test_tab.groups[0].cards[0]
assert test_card_config.funding is not None
assert state.institution_funding.get("test_card") == 1
test_funding_decision = next(
    item
    for item in decisions
    if item.action == "funding" and item.target == "test_card" and item.amount > 0
)
ok, message = execute_decision(state, test_funding_decision)
assert ok and state.institution_funding["test_card"] == 2, message
test_card = test_card_config.rendered(institution_context(state))
assert test_card["facts"] == [("Ход", "1")]

assert "test_extra" in projects_cfg.CATALOG.tab_keys
assert "test_forge" in projects_cfg.CATALOG.buildings
assert "test_sabotage" in projects_cfg.CATALOG.buildings
build_province = state.player_provinces[0]
project_money = state.metrics.money
ok, message = projects_cfg.build_project(state, "test_forge", build_province.key)
assert ok, message
assert round(project_money - state.metrics.money) == 40
assert state.projects[build_province.key]["test_forge"]["turns_left"] == 1
projects_cfg.tick_projects(state)
assert projects_cfg.project_status(state, build_province.key, "test_forge") == "built"
assert round(projects_cfg.player_effect(state, "income_percent"), 2) == 0.05
sabotage_target = FOREIGN_NATION_KEYS[0]
project_mana = state.metrics.mana
ok, message = projects_cfg.build_project(
    state, "test_sabotage", build_province.key, sabotage_target
)
assert ok, message
assert round(project_mana - state.metrics.mana) == 5
assert state.projects[build_province.key]["test_sabotage"]["target"] == sabotage_target

pygame.init()
assert assets.coat("testland", NATIONS["testland"].coat) is not None
app = App()
app.new_game()
for screen_name in (
    "map",
    "world",
    "economy",
    "army",
    "magic",
    "council",
    "decisions",
    "nations",
    "diplomacy",
    "strategy",
    "institutions",
    "projects",
):
    app.go(screen_name)
    app._draw()
projects_screen = app.screens["projects"]
projects_screen.select_tab("test_extra")
projects_screen.update(0)
app._draw()
projects_screen.select_tab("buildings")
projects_screen.update(0)
app._draw()
app.screens["story"].start(report)
app.go("story")
app._draw()
print(json.dumps({
    "nations": len(NATION_ORDER),
    "provinces": len(state.provinces),
    "settlements": len(settlements),
    "units": list(UNITS),
    "spells": list(SPELLS),
    "strategy": list(STRATEGY_KEYS),
    "categories": list(CATEGORY_ORDER),
    "institutions": list(INSTITUTIONS.tab_keys),
    "project_tabs": list(projects_cfg.CATALOG.tab_keys),
    "project_buildings": sorted(projects_cfg.CATALOG.buildings),
    "project_status": projects_cfg.project_status(
        state, build_province.key, "test_forge"
    ),
}, ensure_ascii=False))
"""


def _load(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def _save(path: Path, data: dict) -> None:
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")


def _prepare_content_dir(tmp_path: Path) -> Path:
    config_dir = tmp_path / "configs"
    shutil.copytree(ROOT / "configs", config_dir)

    nations = _load(config_dir / "nations.json")
    nations["order"].append("testland")
    nations["nations"]["testland"] = {
        "name": "Тестландия",
        "short": "Тест",
        "color": [12, 200, 90],
        "ruler": {
            "name": "Альфа",
            "title": "Король",
            "description": "Тестовый правитель.",
        },
        "description": "Новая держава из JSON.",
        "agenda": "Проверить data-driven.",
        "capital": "test_capital",
        "profile": {
            "aggression": 0.5,
            "economy": 0.5,
            "military": 0.5,
            "caution": 0.5,
            "starting_money": 100,
            "starting_army": 10,
            "starting_relation": 0,
        },
        "coat": "republic.jpg",
        "icon": "delapouite/congress",
        "sprite": "shield_player",
    }
    _save(config_dir / "nations.json", nations)

    map_data = _load(config_dir / "map.json")
    map_data["region_shapes"]["testland"] = [
        [0.55, 0.60],
        [0.64, 0.60],
        [0.64, 0.68],
        [0.55, 0.68],
    ]
    map_data["capital_anchors"]["testland"] = [0.595, 0.64]
    _save(config_dir / "map.json", map_data)

    provinces = _load(config_dir / "provinces.json")
    provinces["provinces"].append(
        {
            "key": "test_capital",
            "name": "Тестоград",
            "terrain": "plains",
            "owner": "testland",
            "population": 10000,
            "income": 25,
            "x": 560,
            "y": 380,
            "w": 60,
            "h": 45,
            "development": 1,
            "tier": "capital",
        }
    )
    _save(config_dir / "provinces.json", provinces)

    settlements = _load(config_dir / "settlements.json")
    settlements["satellites"].append(
        {
            "key": "test_village",
            "name": "Тестдёрф",
            "tier": "village",
            "owner": "testland",
            "province": "test_capital",
            "nx": 0.58,
            "ny": 0.645,
        }
    )
    _save(config_dir / "settlements.json", settlements)

    units = _load(config_dir / "units.json")
    units["units"]["dragoons"] = {
        "name": "Драгуны",
        "short": "Д",
        "description": "Конные стрелки.",
        "money_cost": 200,
        "mana_cost": 0,
        "manpower_cost": {"burghers": 100},
        "upkeep": 5,
        "power": 18,
        "icon": "delapouite/knight-banner",
    }
    _save(config_dir / "units.json", units)

    spells = _load(config_dir / "spells.json")
    spells["spells"]["blessing"] = {
        "name": "Благословение",
        "category": "prayer",
        "cost": 10,
        "duration": 2,
        "description": "Благословляет поля: сбор налогов +10%.",
        "effect_text": "+10% к сбору налогов",
        "icon": "sbed/tesla",
        "effect": {"modifiers": {"income_multiplier": 1.1}},
    }
    _save(config_dir / "spells.json", spells)

    strategy = _load(config_dir / "strategy.json")
    strategy["keys"].append("armaments")
    strategy["labels"]["armaments"] = "Арсенал"
    strategy["details"]["armaments"] = "Заводы дают золото."
    strategy["effects"]["armaments"] = {"money_per_order": 10}
    strategy["costs"]["armaments"] = {"money_cost": 5, "mana_cost": 0}
    strategy["effect_text"]["armaments"] = "+{gold} золота"
    strategy["messages"]["armaments"] = "Арсенал: +{gain} золота."
    strategy["icons"]["armaments"] = "lorc/gears"
    _save(config_dir / "strategy.json", strategy)

    story = _load(config_dir / "story.json")
    story["intro"]["slides"].append(
        {
            "key": "intro_custom",
            "kind": "intro",
            "title": "Новый слайд",
            "text": "Слайд из JSON.",
            "art": "ТЕСТ",
            "footer": "Тест",
            "accent": "gold",
            "image": "story/prologue_01.png",
        }
    )
    _save(config_dir / "story.json", story)

    decisions = _load(config_dir / "decisions.json")
    decisions["categories"] = {
        "tax": "Подати",
        "develop": "Земли",
        "recruit": "Полки",
        "spell": "Чары",
        "funding": "Ведомства",
        "purchase": "Указы",
    }
    decisions["category_order"] = [
        "Полки",
        "Подати",
        "Земли",
        "Чары",
        "Ведомства",
        "Указы",
    ]
    decisions["category_icons"] = {
        "Подати": "delapouite/stockpiles",
        "Земли": "delapouite/military-fort",
        "Полки": "cathelineau/great-war-tank",
        "Чары": "sbed/tesla",
        "Ведомства": "lorc/tattered-banner",
        "Указы": "delapouite/walkie-talkie",
    }
    _save(config_dir / "decisions.json", decisions)

    institutions = _load(config_dir / "institutions.json")
    institutions["tabs"].append(
        {
            "key": "test_ministry",
            "title": "Тестовое ведомство",
            "subtitle": "Вкладка из JSON",
            "icon": "lorc/gears",
            "summary": "Ведомство державы {nation}.",
            "groups": [
                {
                    "title": "Отдел",
                    "description": "Группа из JSON.",
                    "columns": 1,
                    "cards": [
                        {
                            "key": "test_card",
                            "name": "Тестовый отдел",
                            "subtitle": "Проверка",
                            "icon": "lorc/gears",
                            "description": "Карточка из JSON.",
                            "facts": [{"label": "Ход", "value": "{turn}"}],
                            "funding": {
                                "upkeep": 2,
                                "effects": {"wellbeing": 1},
                            },
                        }
                    ],
                }
            ],
        }
    )
    _save(config_dir / "institutions.json", institutions)

    projects = _load(config_dir / "projects.json")
    projects["buildings"]["test_forge"] = {
        "key": "test_forge",
        "name": "Тестовая кузница",
        "subtitle": "Проект из JSON",
        "icon": "lorc/gears",
        "description": "Кузница из JSON повышает доход.",
        "target": "self",
        "kind": "building",
        "money_cost": 40,
        "mana_cost": 0,
        "build_turns": 1,
        "effects": {"income_percent": 0.05},
    }
    projects["buildings"]["test_sabotage"] = {
        "key": "test_sabotage",
        "name": "Тестовая диверсия",
        "subtitle": "Враждебный проект из JSON",
        "icon": "sbed/tesla",
        "description": "Диверсия из JSON подрывает стабильность соседа.",
        "target": "enemy",
        "kind": "action",
        "money_cost": 0,
        "mana_cost": 5,
        "build_turns": 2,
        "effects": {"enemy_stability_per_turn": 1},
    }
    projects["groups"].append(
        {
            "title": "Тестовая кузница",
            "description": "Группа строений из JSON.",
            "tab": "buildings",
            "columns": 1,
            "buildings": ["test_forge"],
        }
    )
    projects["groups"].append(
        {
            "title": "Тестовая диверсия",
            "description": "Группа действий из JSON.",
            "tab": "actions",
            "columns": 1,
            "buildings": ["test_sabotage"],
        }
    )
    projects["tabs"].append(
        {
            "key": "test_extra",
            "title": "Тестовая вкладка",
            "subtitle": "Вкладка проектов из JSON",
            "icon": "lorc/gears",
            "summary": "Вкладка, добавленная через JSON.",
            "kind": "buildings",
        }
    )
    _save(config_dir / "projects.json", projects)
    return config_dir


def test_new_content_from_json_works_without_python_changes(tmp_path):
    config_dir = _prepare_content_dir(tmp_path)
    data_dir = tmp_path / "data"
    env = os.environ.copy()
    env["PEPEL_CONFIG_DIR"] = str(config_dir)
    env["PEPEL_DATA_DIR"] = str(data_dir)
    env["SDL_VIDEODRIVER"] = "dummy"
    env["SDL_AUDIODRIVER"] = "dummy"

    result = subprocess.run(
        [sys.executable, "-c", SCRIPT],
        cwd=ROOT,
        env=env,
        capture_output=True,
        text=True,
        timeout=120,
        check=False,
    )

    assert result.returncode == 0, result.stderr
    payload = json.loads(result.stdout.strip().splitlines()[-1])
    assert payload["nations"] == 9
    assert payload["provinces"] == 19
    assert payload["settlements"] == 166
    assert "dragoons" in payload["units"]
    assert "blessing" in payload["spells"]
    assert "armaments" in payload["strategy"]
    assert payload["categories"] == [
        "Полки",
        "Подати",
        "Земли",
        "Чары",
        "Ведомства",
        "Указы",
    ]
    assert "test_ministry" in payload["institutions"]
    assert "test_extra" in payload["project_tabs"]
    assert "test_forge" in payload["project_buildings"]
    assert "test_sabotage" in payload["project_buildings"]
    assert payload["project_status"] == "built"


def test_new_and_changed_screens_keep_texts_in_json():
    import ast

    root = Path(__file__).resolve().parent.parent
    files = [
        "game/screens/politics/support/screen.py",
        "game/screens/realm/army.py",
        "game/screens/realm/institutions.py",
        "game/screens/realm/court.py",
        "game/screens/realm/projects/__init__.py",
        "game/screens/realm/projects/base.py",
        "game/screens/realm/projects/draw.py",
        "game/screens/realm/projects/events.py",
        "game/screens/politics/laws/__init__.py",
        "game/screens/politics/laws/base.py",
        "game/screens/politics/laws/events.py",
        "game/screens/politics/laws/draw.py",
    ]
    offenders: list[str] = []
    for relative in files:
        source = (root / relative).read_text(encoding="utf-8")
        tree = ast.parse(source)
        docstrings = {
            id(node.body[0].value)
            for node in ast.walk(tree)
            if isinstance(
                node,
                (ast.Module, ast.ClassDef, ast.FunctionDef, ast.AsyncFunctionDef),
            )
            and node.body
            and isinstance(node.body[0], ast.Expr)
            and isinstance(node.body[0].value, ast.Constant)
            and isinstance(node.body[0].value.value, str)
        }
        for node in ast.walk(tree):
            if (
                isinstance(node, ast.Constant)
                and isinstance(node.value, str)
                and id(node) not in docstrings
                and any(
                    "\u0430" <= char.lower() <= "\u044f" or char.lower() == "\u0451"
                    for char in node.value
                )
            ):
                offenders.append(f"{relative}:{node.lineno}: {node.value!r}")
    assert not offenders, "тексты экранов должны быть в JSON: " + "; ".join(offenders)
