"""Платный контент: цены в деньгах/мане, иконки и списание средств."""

from __future__ import annotations

import pytest
from game.decisions import (
    _PURCHASE_ITEMS,
    CATEGORY_ICONS,
    available_decisions,
    execute_decision,
)
from game.spells import SPELLS, _parse_spells
from game.state import (
    STRATEGY_COSTS,
    STRATEGY_DATA,
    STRATEGY_KEYS,
    GameState,
)
from game.strategy import allocate, cost_text
from game.units import UNITS, _parse_units

from game import assets


def test_every_unit_spell_and_order_is_paid_and_has_an_icon():
    assert len(UNITS) >= 82
    assert len(SPELLS) >= 60
    assert len(STRATEGY_KEYS) >= 30
    for key, unit in UNITS.items():
        assert unit.money_cost > 0 or unit.mana_cost > 0, key
        assert assets.icon(unit.icon) is not None, (key, unit.icon)
    for key, spell in SPELLS.items():
        assert spell.cost > 0, key
        assert assets.icon(spell.icon) is not None, (key, spell.icon)
    for key in STRATEGY_KEYS:
        cost = STRATEGY_COSTS[key]
        assert cost["money_cost"] > 0 or cost["mana_cost"] > 0, key
        assert cost_text(key)
        icon = STRATEGY_DATA["icons"][key]
        assert assets.icon(icon) is not None, (key, icon)
    for category, icon in CATEGORY_ICONS.items():
        assert assets.icon(icon) is not None, (category, icon)
    assert len(_PURCHASE_ITEMS) >= 43
    for item in _PURCHASE_ITEMS:
        assert item["money_cost"] > 0 or item["mana_cost"] > 0, item["key"]
        assert item["icon"]
        assert assets.icon(item["icon"]) is not None, item["icon"]


def test_every_config_icon_reference_loads():
    import json
    from pathlib import Path

    root = Path(__file__).resolve().parent.parent
    icons: set[str] = set()

    def walk(value) -> None:
        if isinstance(value, dict):
            for key, item in value.items():
                if key in {"icon", "icons", "category_icons"}:
                    if isinstance(item, str) and item:
                        icons.add(item)
                    elif isinstance(item, dict):
                        icons.update(
                            str(icon) for icon in item.values() if str(icon)
                        )
                else:
                    walk(item)
        elif isinstance(value, list):
            for item in value:
                walk(item)

    for path in sorted((root / "configs").glob("*.json")):
        walk(json.loads(path.read_text(encoding="utf-8")))

    assert icons
    assets.clear_cache()
    try:
        for relative in sorted(icons):
            assert assets.icon(relative) is not None, relative
    finally:
        assets.clear_cache()


def test_parsers_reject_free_content():
    unit_data = {
        "units": {
            "free": {
                "name": "Даром",
                "short": "Д",
                "description": "Бесплатный полк.",
                "money_cost": 0,
                "mana_cost": 0,
                "manpower_cost": {},
                "upkeep": 0,
                "power": 1,
            }
        }
    }
    with pytest.raises(ValueError, match="покупаться"):
        _parse_units(unit_data)

    spell_data = {
        "spells": {
            "free": {
                "name": "Даром",
                "category": "prayer",
                "cost": 0,
                "duration": 1,
                "description": "Бесплатное заклинание.",
                "effect_text": "+10% к сбору налогов",
                "effect": {"modifiers": {"income_multiplier": 1.1}},
            }
        }
    }
    with pytest.raises(ValueError):
        _parse_spells(spell_data)


def test_strategy_order_charges_refunds_and_checks_funds():
    state = GameState()
    money = state.metrics.money
    mana = state.metrics.mana

    ok, _message = allocate(state, "economy", 1)
    assert ok
    assert state.metrics.money == money - STRATEGY_COSTS["economy"]["money_cost"]

    ok, _message = allocate(state, "arcane", 1)
    assert ok
    assert state.metrics.mana == mana - STRATEGY_COSTS["arcane"]["mana_cost"]

    ok, _message = allocate(state, "economy", -1)
    assert ok
    assert state.metrics.money == money

    poor = GameState()
    poor.metrics.money = 0
    poor.metrics.mana = 0
    ok, message = allocate(poor, "economy", 1)
    assert not ok and "золота" in message
    assert poor.strategy["economy"] == 0
    ok, message = allocate(poor, "arcane", 1)
    assert not ok and "маны" in message
    assert poor.strategy["arcane"] == 0


def test_every_decision_shows_a_price_and_tax_spends_money():
    state = GameState()
    decisions = available_decisions(state)
    assert decisions
    assert all(decision.cost_text for decision in decisions)

    tax = next(decision for decision in decisions if decision.key == "tax_up")
    money = state.metrics.money
    ok, _message = execute_decision(state, tax)
    assert ok
    assert state.metrics.money == money - 10


def test_purchase_decree_spends_money_and_applies_effect():
    state = GameState()
    decision = next(
        item for item in available_decisions(state) if item.key == "purchase:volunteers"
    )
    money = state.metrics.money
    people = state.metrics.total_manpower

    ok, message = execute_decision(state, decision)

    assert ok
    assert message in state.log[-1]
    assert state.metrics.money == money - 55
    assert state.metrics.total_manpower == people + 1950

    mana_state = GameState()
    loan = next(
        item
        for item in available_decisions(mana_state)
        if item.key == "purchase:war_loan"
    )
    mana = mana_state.metrics.mana
    money = mana_state.metrics.money
    ok, _message = execute_decision(mana_state, loan)
    assert ok
    assert mana_state.metrics.mana == mana - 22
    assert mana_state.metrics.money == money + 150


def test_empty_resources_disable_all_paid_decisions():
    state = GameState()
    state.metrics.money = 0
    state.metrics.mana = 0
    for decision in available_decisions(state):
        assert not decision.enabled, decision.key
        assert decision.reason, decision.key


def test_every_project_is_paid_and_uses_unique_free_icons():
    from game.projects import CATALOG
    from game.units import UNITS

    icons: list[str] = []
    for tab in CATALOG.tabs:
        if tab.icon:
            icons.append(tab.icon)
            assert assets.icon(tab.icon) is not None, tab.key
    for key, building in CATALOG.buildings.items():
        assert building.money_cost > 0 or building.mana_cost > 0, key
        assert assets.icon(building.icon) is not None, (key, building.icon)
        icons.append(building.icon)
    assert len(icons) == len(set(icons))

    unit_icons = [unit.icon for unit in UNITS.values()]
    assert len(unit_icons) == len(set(unit_icons))
    assert not (set(icons) & set(unit_icons))


def test_config_icon_repetition_limits():
    import json
    from collections import Counter
    from pathlib import Path

    def walk(value, counter: Counter[str]) -> None:
        if isinstance(value, dict):
            for key, item in value.items():
                if key == "icon" and isinstance(item, str) and item:
                    counter[item] += 1
                elif key in {"icons", "category_icons"} and isinstance(
                    item, dict
                ):
                    for icon in item.values():
                        if isinstance(icon, str) and icon:
                            counter[icon] += 1
                else:
                    walk(item, counter)
        elif isinstance(value, list):
            for item in value:
                walk(item, counter)

    root = Path(__file__).resolve().parent.parent
    seen_repeat_across_files = False
    repeated_icons: set[str] = set()
    for path in sorted((root / "configs").glob("*.json")):
        section: Counter[str] = Counter()
        walk(json.loads(path.read_text(encoding="utf-8")), section)
        # В одном разделе/файле одну иконку можно повторить не более одного раза.
        assert max(section.values(), default=0) <= 2, (
            path.name,
            {icon: count for icon, count in section.items() if count > 2},
        )
        if repeated_icons & set(section):
            seen_repeat_across_files = True
        repeated_icons.update(section)
    # Глобального лимита нет: повтор между файлами/разделами допустим.
    assert seen_repeat_across_files


def test_expanded_content_uses_unique_icons_within_each_section():
    spell_icons = [spell.icon for spell in SPELLS.values()]
    order_icons = [STRATEGY_DATA["icons"][key] for key in STRATEGY_KEYS]
    decree_icons = [item["icon"] for item in _PURCHASE_ITEMS]

    assert len(spell_icons) == len(set(spell_icons))
    assert len(order_icons) == len(set(order_icons))
    assert len(decree_icons) == len(set(decree_icons))
    assert all(assets.icon(icon) is not None for icon in decree_icons)
