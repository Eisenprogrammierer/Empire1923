"""Имперские законы: каталог, законопроекты, суд, эффекты, экран и сейвы."""

from __future__ import annotations

import copy
import json
from pathlib import Path

import pygame
import pytest
from game.state import GameState

from game import assets
from game.army import military as military_cfg
from game.core.content import render
from game.politics import laws as laws_cfg
from game.politics.actions import CATALOG as POLITICS
from game.politics.laws import (
    CATALOG,
    DEFAULT_LAWS_DATA,
    ActiveLaw,
    LawBill,
    build_context,
    initial_laws_state,
    normalize_laws_state,
    parse_active_laws,
    parse_law_bills,
)
from game.screens.politics.laws import MODE_ACTIVE, MODE_BILLS


def _parse(data):
    return laws_cfg._parse_catalog(data)


def test_catalog_sections_laws_initial_and_icons():
    assert CATALOG.section_order == ("economic", "military", "social")
    assert CATALOG.law_keys == tuple(
        item["key"] for item in DEFAULT_LAWS_DATA["laws"]["items"]
    )
    assert len(CATALOG.laws) == 51
    assert CATALOG.section("economic").label
    assert CATALOG.section("military").tab
    assert CATALOG.section("social").description
    assert CATALOG.screen["topbar_label"]
    assert assets.icon(CATALOG.screen["topbar_icon"]) is not None
    assert CATALOG.initial_active_keys() == (
        "free_trade",
        "war_requisitions",
        "artillery_doctrine",
        "synod_concordat",
        "secular_curriculum",
    )
    assert CATALOG.initial_active == tuple(CATALOG.initial_active)

    for key in CATALOG.section_order:
        section = CATALOG.section(key)
        assert section is not None
        assert assets.icon(section.icon) is not None, section.icon
        laws = CATALOG.laws_in_section(key)
        assert len(laws) == 17
        assert all(law.section == key for law in laws)

    for key, law in CATALOG.laws.items():
        assert law.key == key
        assert law.name and law.summary and law.description
        assert law.effect_text
        assert law.money_cost > 0 or law.mana_cost > 0
        assert law.repeal_money_cost > 0 or law.repeal_mana_cost > 0
        assert 0.0 <= law.introduction_risk <= 1.0
        assert 0.0 <= law.repeal_risk <= 1.0
        assert law.has_effects()
        assert assets.icon(law.icon) is not None, law.icon
        if law.introduction_risk > 0:
            assert (
                POLITICS.court.review_turns_min
                <= law.review_turns
                <= POLITICS.court.review_turns_max
            )
        else:
            assert law.review_turns == 0
        if law.repeal_risk > 0:
            assert (
                POLITICS.court.review_turns_min
                <= law.repeal_review_turns
                <= POLITICS.court.review_turns_max
            )
        else:
            assert law.repeal_review_turns == 0

    for section in CATALOG.section_order:
        section_icons: dict[str, int] = {}
        section_icons[CATALOG.section(section).icon] = 1
        for law in CATALOG.laws.values():
            if law.section == section:
                section_icons[law.icon] = section_icons.get(law.icon, 0) + 1
        assert max(section_icons.values(), default=0) <= 2

    assert CATALOG.law("guild_charter").rule_effects == {"income_percent": 0.03}
    assert CATALOG.law("artillery_doctrine").rule_effects == {}
    assert CATALOG.law("artillery_doctrine").unit_modifiers["artillery"] == {
        "attack_percent": 0.1,
        "defense_percent": 0.05,
        "power_percent": 0.1,
    }
    assert CATALOG.law("mages_guild").rule_effects == {"mana_regen": 1}
    assert "mages" in CATALOG.law("mages_guild").unit_modifiers
    modes = {law.strength.mode for law in CATALOG.laws.values()}
    assert modes == {"constant", "decaying", "growing"}
    for key, law in CATALOG.laws.items():
        assert not law.on_enact.is_empty(), key
        assert not law.on_repeal.is_empty(), key
        strength = law.strength
        assert strength.floor <= strength.initial <= strength.cap
        assert law.effect_scale(1) == pytest.approx(strength.initial)
        if strength.mode == "constant":
            assert strength.initial == strength.floor == strength.cap == 1.0
            assert strength.step == 0.0
            assert law.effect_scale(50) == 1.0
        elif strength.mode == "decaying":
            assert strength.step < 0.0
            assert strength.initial > strength.floor >= 0.0
            assert law.effect_scale(10_000) == pytest.approx(strength.floor)
        else:
            assert strength.step > 0.0
            assert strength.cap > strength.initial >= strength.floor
            assert law.effect_scale(10_000) == pytest.approx(strength.cap)
    guild = CATALOG.law("guild_charter")
    assert guild.on_enact.money == -45
    assert guild.on_enact.discontent == {"workers": 3.0}
    assert guild.on_repeal.money == -25
    assert CATALOG.law("rail_tariff").strength.mode == "growing"
    assert CATALOG.law("state_warehouses").strength.mode == "decaying"
    assert CATALOG.law("war_requisitions").on_enact.manpower["peasants"] < 0
    assert CATALOG.law("fortress_charter").on_enact.stability > 0
    assert set(CATALOG.reasons) == {
        "unknown_law",
        "already_active",
        "not_active",
        "already_pending",
        "not_enough_gold",
        "not_enough_mana",
        "invalid_action",
        "conflict",
        "conflict_pending",
        "missing_required",
    }
    assert set(CATALOG.messages) == {
        "bill_submitted",
        "repeal_submitted",
        "bill_adopted",
        "bill_rejected",
        "repeal_adopted",
        "repeal_rejected",
        "bill_rejected_conflict",
        "bill_rejected_required",
        "bill_adopted_complement",
    }
    assert set(CATALOG.relations) == {
        "excludes_label",
        "requires_label",
        "complements_label",
        "excludes_hint",
        "requires_hint",
        "complements_hint",
        "symmetry_rule",
        "self_reference_rule",
        "unknown_key_rule",
    }
    assert all(CATALOG.relations.values())
    assert CATALOG.law("guild_charter").conflicts_with("free_trade")
    assert CATALOG.law("guild_charter").synergizes_with("state_warehouses")
    assert CATALOG.law("mechanized_corps").needs("rail_tariff")
    for key, law in CATALOG.laws.items():
        assert len(law.excludes) == len(set(law.excludes))
        assert len(law.requires) == len(set(law.requires))
        assert len(law.complements) == len(set(law.complements))
        assert key not in {
            *law.excludes,
            *law.requires,
            *law.complements,
        }
        assert set(law.excludes).isdisjoint(law.requires)
        assert set(law.excludes).isdisjoint(law.complements)
        for other in (*law.excludes, *law.requires, *law.complements):
            assert other in CATALOG.laws, (key, other)
        for other in law.excludes:
            assert key in CATALOG.law(other).excludes, (key, other)
        for other in law.complements:
            assert key in CATALOG.law(other).complements, (key, other)
    for key in CATALOG.initial_active:
        law = CATALOG.law(key)
        assert not set(law.excludes) & set(CATALOG.initial_active)
        assert set(law.requires) <= set(CATALOG.initial_active)

    context = build_context(GameState())
    assert context["active_laws"] == "5"
    assert context["pending_bills"] == "0"
    assert "turn" in context


def test_laws_json_is_pretty_printed_and_synced_with_snapshot():
    root = Path(__file__).resolve().parent.parent
    config_text = (root / "configs" / "laws.json").read_text(encoding="utf-8")
    snapshot_text = (root / "game" / "defaults" / "laws.json").read_text(
        encoding="utf-8"
    )
    data = json.loads(config_text)
    expected = json.dumps(data, ensure_ascii=False, indent=2) + "\n"
    assert config_text == expected
    assert snapshot_text == expected


def test_parser_rejects_unknown_invalid_and_unpaid_content():
    bad = copy.deepcopy(DEFAULT_LAWS_DATA)
    bad["extra"] = 1
    with pytest.raises(ValueError, match="неизвестные поля"):
        _parse(bad)

    bad = copy.deepcopy(DEFAULT_LAWS_DATA)
    del bad["screen"]["header"]
    with pytest.raises(ValueError):
        _parse(bad)

    bad = copy.deepcopy(DEFAULT_LAWS_DATA)
    bad["screen"]["extra"] = "x"
    with pytest.raises(ValueError, match="неизвестные поля"):
        _parse(bad)

    bad = copy.deepcopy(DEFAULT_LAWS_DATA)
    bad["sections"]["order"] = ["economic", "military"]
    with pytest.raises(ValueError, match="состав не совпадает"):
        _parse(bad)

    bad = copy.deepcopy(DEFAULT_LAWS_DATA)
    bad["laws"]["items"][0]["section"] = "nowhere"
    with pytest.raises(ValueError, match="неизвестный раздел"):
        _parse(bad)

    bad = copy.deepcopy(DEFAULT_LAWS_DATA)
    del bad["laws"]["items"][0]["description"]
    with pytest.raises(ValueError):
        _parse(bad)

    bad = copy.deepcopy(DEFAULT_LAWS_DATA)
    item = bad["laws"]["items"][0]
    item["money_cost"] = 0
    item["mana_cost"] = 0
    with pytest.raises(ValueError, match="стоить"):
        _parse(bad)

    bad = copy.deepcopy(DEFAULT_LAWS_DATA)
    item = bad["laws"]["items"][0]
    item["repeal_money_cost"] = 0
    item["repeal_mana_cost"] = 0
    with pytest.raises(ValueError, match="отмена"):
        _parse(bad)

    bad = copy.deepcopy(DEFAULT_LAWS_DATA)
    bad["laws"]["items"][0]["effects"]["rules"] = {"unknown": 0.1}
    with pytest.raises(ValueError, match="неизвестное правило"):
        _parse(bad)

    bad = copy.deepcopy(DEFAULT_LAWS_DATA)
    bad["laws"]["items"][0]["effects"]["unit_modifiers"] = {
        "dragon": {"attack_percent": 0.1}
    }
    with pytest.raises(ValueError, match="неизвестная боевая единица"):
        _parse(bad)

    bad = copy.deepcopy(DEFAULT_LAWS_DATA)
    bad["laws"]["items"][0]["effects"]["unit_modifiers"] = {
        "infantry": {"luck": 0.1}
    }
    with pytest.raises(ValueError, match="неизвестный модификатор"):
        _parse(bad)

    bad = copy.deepcopy(DEFAULT_LAWS_DATA)
    bad["laws"]["items"][0]["effects"] = {
        "rules": {},
        "unit_modifiers": {},
        "on_enact": {},
        "on_repeal": {},
        "strength": {
            "mode": "constant",
            "initial": 1.0,
            "step": 0.0,
            "floor": 1.0,
            "cap": 1.0,
        },
    }
    with pytest.raises(ValueError, match="нужен хотя бы один эффект"):
        _parse(bad)

    bad = copy.deepcopy(DEFAULT_LAWS_DATA)
    bad["laws"]["items"][0]["introduction_risk"] = 1.5
    with pytest.raises(ValueError):
        _parse(bad)

    bad = copy.deepcopy(DEFAULT_LAWS_DATA)
    bad["laws"]["items"][0]["review_turns"] = POLITICS.court.review_turns_max + 1
    with pytest.raises(ValueError, match="срок рассмотрения"):
        _parse(bad)

    bad = copy.deepcopy(DEFAULT_LAWS_DATA)
    bad["laws"]["items"][0]["introduction_risk"] = 0.0
    with pytest.raises(ValueError, match="при нулевом риске"):
        _parse(bad)

    bad = copy.deepcopy(DEFAULT_LAWS_DATA)
    bad["laws"]["items"].append(copy.deepcopy(bad["laws"]["items"][0]))
    with pytest.raises(ValueError, match="повторяется"):
        _parse(bad)

    bad = copy.deepcopy(DEFAULT_LAWS_DATA)
    bad["laws"]["order"].append("extra_law")
    with pytest.raises(ValueError, match="order"):
        _parse(bad)

    bad = copy.deepcopy(DEFAULT_LAWS_DATA)
    bad["initial_active"].append("unknown_law")
    with pytest.raises(ValueError, match="неизвестный закон"):
        _parse(bad)

    bad = copy.deepcopy(DEFAULT_LAWS_DATA)
    bad["initial_active"].append(bad["initial_active"][0])
    with pytest.raises(ValueError, match="повторяются"):
        _parse(bad)

    bad = copy.deepcopy(DEFAULT_LAWS_DATA)
    bad["relations"]["extra"] = "x"
    with pytest.raises(ValueError, match="неизвестные поля"):
        _parse(bad)

    bad = copy.deepcopy(DEFAULT_LAWS_DATA)
    del bad["laws"]["items"][0]["excludes"]
    with pytest.raises(ValueError):
        _parse(bad)

    bad = copy.deepcopy(DEFAULT_LAWS_DATA)
    bad["laws"]["items"][0]["excludes"].append(bad["laws"]["items"][0]["key"])
    with pytest.raises(ValueError, match="сам на себя"):
        _parse(bad)

    bad = copy.deepcopy(DEFAULT_LAWS_DATA)
    bad["laws"]["items"][0]["requires"].append("unknown_law")
    with pytest.raises(ValueError, match="неизвестный закон"):
        _parse(bad)

    bad = copy.deepcopy(DEFAULT_LAWS_DATA)
    bad["laws"]["items"][0]["requires"] = ["rail_tariff", "rail_tariff"]
    with pytest.raises(ValueError, match="повторяются"):
        _parse(bad)

    bad = copy.deepcopy(DEFAULT_LAWS_DATA)
    guild = bad["laws"]["items"][0]
    guild["excludes"] = ["rail_tariff"]
    with pytest.raises(ValueError, match="несимметрична"):
        _parse(bad)

    bad = copy.deepcopy(DEFAULT_LAWS_DATA)
    guild = bad["laws"]["items"][0]
    guild["complements"] = ["rail_tariff"]
    with pytest.raises(ValueError, match="несимметрична"):
        _parse(bad)

    bad = copy.deepcopy(DEFAULT_LAWS_DATA)
    items = {item["key"]: item for item in bad["laws"]["items"]}
    items["rail_tariff"]["requires"] = ["treasury_unity"]
    with pytest.raises(ValueError, match="циклическая зависимость"):
        _parse(bad)

    bad = copy.deepcopy(DEFAULT_LAWS_DATA)
    items = {item["key"]: item for item in bad["laws"]["items"]}
    items["guild_charter"]["requires"] = ["free_trade"]
    with pytest.raises(ValueError, match="требует"):
        _parse(bad)

    bad = copy.deepcopy(DEFAULT_LAWS_DATA)
    items = {item["key"]: item for item in bad["laws"]["items"]}
    items["guild_charter"]["complements"] = ["free_trade"]
    items["free_trade"]["complements"] = ["guild_charter"]
    with pytest.raises(ValueError, match="исключает и дополняет"):
        _parse(bad)

    bad = copy.deepcopy(DEFAULT_LAWS_DATA)
    items = {item["key"]: item for item in bad["laws"]["items"]}
    items["artifact_law"] = {
        **copy.deepcopy(items["synod_concordat"]),
        "key": "artifact_law",
        "name": "Старинный закон",
        "icon": "test/artifact-icon",
        "excludes": ["free_trade"],
        "requires": [],
        "complements": [],
    }
    items["free_trade"]["excludes"].append("artifact_law")
    bad["laws"]["items"].append(items["artifact_law"])
    bad["laws"]["order"].append("artifact_law")
    bad["initial_active"].append("artifact_law")
    with pytest.raises(ValueError, match="взаимоисключают"):
        _parse(bad)

    bad = copy.deepcopy(DEFAULT_LAWS_DATA)
    items = {item["key"]: item for item in bad["laws"]["items"]}
    items["synod_concordat"]["requires"] = ["rail_tariff"]
    with pytest.raises(ValueError, match="нужен закон"):
        _parse(bad)

    bad = copy.deepcopy(DEFAULT_LAWS_DATA)
    shared = bad["laws"]["items"][0]["icon"]
    for index in (1, 2):
        bad["laws"]["items"][index]["icon"] = shared
    with pytest.raises(ValueError, match="иконки повторяются"):
        _parse(bad)

    bad = copy.deepcopy(DEFAULT_LAWS_DATA)
    section_icon = bad["sections"]["items"]["economic"]["icon"]
    laws_in_section = [
        item for item in bad["laws"]["items"] if item["section"] == "economic"
    ]
    laws_in_section[0]["icon"] = section_icon
    _parse(bad)
    laws_in_section[1]["icon"] = section_icon
    with pytest.raises(ValueError, match="иконки повторяются"):
        _parse(bad)

    allowed = copy.deepcopy(DEFAULT_LAWS_DATA)
    shared = "test/shared-icon"
    economic = [
        item for item in allowed["laws"]["items"] if item["section"] == "economic"
    ]
    military = [
        item for item in allowed["laws"]["items"] if item["section"] == "military"
    ]
    for index in (0, 1):
        economic[index]["icon"] = shared
        military[index]["icon"] = shared
    parsed = _parse(allowed)
    assert sum(1 for law in parsed.laws.values() if law.icon == shared) == 4


def test_effect_model_fields_ranges_modes_and_one_time_only_law():
    bad = copy.deepcopy(DEFAULT_LAWS_DATA)
    del bad["laws"]["items"][0]["effects"]["on_enact"]
    with pytest.raises(ValueError, match="нет полей"):
        _parse(bad)

    bad = copy.deepcopy(DEFAULT_LAWS_DATA)
    bad["laws"]["items"][0]["effects"]["on_enact"]["extra"] = 1
    with pytest.raises(ValueError, match="неизвестные поля"):
        _parse(bad)

    bad = copy.deepcopy(DEFAULT_LAWS_DATA)
    bad["laws"]["items"][0]["effects"]["on_enact"]["money"] = 99999
    with pytest.raises(ValueError, match="money"):
        _parse(bad)

    bad = copy.deepcopy(DEFAULT_LAWS_DATA)
    bad["laws"]["items"][0]["effects"]["on_enact"]["mana"] = "много"
    with pytest.raises(ValueError, match="mana"):
        _parse(bad)

    bad = copy.deepcopy(DEFAULT_LAWS_DATA)
    bad["laws"]["items"][0]["effects"]["on_enact"]["stability"] = -999
    with pytest.raises(ValueError, match="stability"):
        _parse(bad)

    bad = copy.deepcopy(DEFAULT_LAWS_DATA)
    bad["laws"]["items"][0]["effects"]["on_enact"]["manpower"] = {
        "dragon": -10
    }
    with pytest.raises(ValueError, match="неизвестные сословия"):
        _parse(bad)

    bad = copy.deepcopy(DEFAULT_LAWS_DATA)
    bad["laws"]["items"][0]["effects"]["on_enact"]["manpower"] = {
        "peasants": 1.5
    }
    with pytest.raises(ValueError, match="целым"):
        _parse(bad)

    bad = copy.deepcopy(DEFAULT_LAWS_DATA)
    bad["laws"]["items"][0]["effects"]["on_enact"]["support_people"] = {
        "nobles": 1
    }
    with pytest.raises(ValueError, match="неизвестные ключи"):
        _parse(bad)

    bad = copy.deepcopy(DEFAULT_LAWS_DATA)
    bad["laws"]["items"][0]["effects"]["on_enact"]["support_institutions"] = {
        "senate": 1
    }
    with pytest.raises(ValueError, match="неизвестные ключи"):
        _parse(bad)

    bad = copy.deepcopy(DEFAULT_LAWS_DATA)
    bad["laws"]["items"][0]["effects"]["on_repeal"]["discontent"] = {
        "nobles": 2
    }
    with pytest.raises(ValueError, match="неизвестные ключи"):
        _parse(bad)

    bad = copy.deepcopy(DEFAULT_LAWS_DATA)
    bad["laws"]["items"][0]["effects"]["on_repeal"]["support_people"] = {
        "workers": 101
    }
    with pytest.raises(ValueError, match="support_people"):
        _parse(bad)

    bad = copy.deepcopy(DEFAULT_LAWS_DATA)
    strength = bad["laws"]["items"][0]["effects"]["strength"]
    strength["mode"] = "wild"
    with pytest.raises(ValueError, match="неизвестный режим"):
        _parse(bad)

    bad = copy.deepcopy(DEFAULT_LAWS_DATA)
    strength = bad["laws"]["items"][0]["effects"]["strength"]
    strength["extra"] = 1
    with pytest.raises(ValueError, match="неизвестные поля"):
        _parse(bad)

    bad = copy.deepcopy(DEFAULT_LAWS_DATA)
    strength = bad["laws"]["items"][0]["effects"]["strength"]
    del strength["cap"]
    with pytest.raises(ValueError, match="нет полей"):
        _parse(bad)

    bad = copy.deepcopy(DEFAULT_LAWS_DATA)
    strength = bad["laws"]["items"][0]["effects"]["strength"]
    strength["initial"] = 1.5
    strength["floor"] = 1.0
    strength["cap"] = 1.5
    with pytest.raises(ValueError, match="постоянный режим"):
        _parse(bad)

    bad = copy.deepcopy(DEFAULT_LAWS_DATA)
    strength = bad["laws"]["items"][0]["effects"]["strength"]
    strength.update(
        {"mode": "decaying", "initial": 1.0, "step": 0.1, "floor": 0.4, "cap": 1.0}
    )
    with pytest.raises(ValueError, match="угасающий режим"):
        _parse(bad)

    bad = copy.deepcopy(DEFAULT_LAWS_DATA)
    strength = bad["laws"]["items"][0]["effects"]["strength"]
    strength.update(
        {"mode": "growing", "initial": 1.0, "step": 0.1, "floor": 1.0, "cap": 1.0}
    )
    with pytest.raises(ValueError, match="нарастающий режим"):
        _parse(bad)

    bad = copy.deepcopy(DEFAULT_LAWS_DATA)
    strength = bad["laws"]["items"][0]["effects"]["strength"]
    strength.update(
        {"mode": "growing", "initial": 1.0, "step": 0.1, "floor": 1.5, "cap": 2.0}
    )
    with pytest.raises(ValueError, match="floor"):
        _parse(bad)

    bad = copy.deepcopy(DEFAULT_LAWS_DATA)
    strength = bad["laws"]["items"][0]["effects"]["strength"]
    strength.update(
        {"mode": "growing", "initial": 1.0, "step": 0.5, "floor": 1.0, "cap": 9.0}
    )
    with pytest.raises(ValueError, match="cap"):
        _parse(bad)

    only_one_time = copy.deepcopy(DEFAULT_LAWS_DATA)
    effects = only_one_time["laws"]["items"][0]["effects"]
    effects["rules"] = {}
    effects["unit_modifiers"] = {}
    effects["on_repeal"] = {}
    parsed = _parse(only_one_time)
    law = parsed.law("guild_charter")
    assert law is not None
    assert law.rule_effects == {}
    assert law.unit_modifiers == {}
    assert not law.on_enact.is_empty()
    assert law.has_effects()
    assert law.on_enact.to_dict()["money"] == -45
    assert law.strength.to_dict()["mode"] == "constant"
    assert law.strength.multiplier(1) == 1.0
    with pytest.raises(ValueError, match="ходов"):
        law.strength.multiplier(0)

    growing = copy.deepcopy(DEFAULT_LAWS_DATA)
    strength = growing["laws"]["items"][0]["effects"]["strength"]
    strength.update(
        {"mode": "growing", "initial": 0.5, "step": 0.25, "floor": 0.25, "cap": 1.0}
    )
    law = _parse(growing).law("guild_charter")
    assert law is not None
    assert law.effect_scale(1) == pytest.approx(0.5)
    assert law.effect_scale(2) == pytest.approx(0.75)
    assert law.effect_scale(3) == pytest.approx(1.0)
    assert law.effect_scale(50) == pytest.approx(1.0)

    decaying = copy.deepcopy(DEFAULT_LAWS_DATA)
    strength = decaying["laws"]["items"][0]["effects"]["strength"]
    strength.update(
        {"mode": "decaying", "initial": 1.0, "step": -0.25, "floor": 0.4, "cap": 1.0}
    )
    law = _parse(decaying).law("guild_charter")
    assert law is not None
    assert law.effect_scale(1) == pytest.approx(1.0)
    assert law.effect_scale(2) == pytest.approx(0.75)
    assert law.effect_scale(3) == pytest.approx(0.5)
    assert law.effect_scale(50) == pytest.approx(0.4)


def test_initial_state_serialization_and_old_saves():
    state = GameState()
    assert state.active_laws == initial_laws_state()[0]
    assert [law.law for law in state.active_laws] == list(CATALOG.initial_active)
    assert all(law.enacted_turn == 1 for law in state.active_laws)
    assert state.law_bills == []
    assert state.political_rule_effects() == {}

    state.turn = 3
    state.active_laws.append(ActiveLaw("rail_tariff", 2))
    state.ensure_demography()
    state.law_bills = [
        LawBill("state_warehouses", "enact", 2, 6),
        LawBill("free_trade", "repeal", 3, 6),
    ]
    payload = state.to_dict()
    loaded = GameState.from_dict(payload)
    assert loaded.to_dict() == payload
    assert loaded.active_laws == state.active_laws
    assert loaded.law_bills == state.law_bills

    old = GameState().to_dict()
    old.pop("active_laws")
    old.pop("law_bills")
    migrated = GameState.from_dict(old)
    assert migrated.active_laws == initial_laws_state()[0]
    assert migrated.law_bills == []

    old = GameState().to_dict()
    old.pop("law_bills")
    migrated = GameState.from_dict(old)
    assert migrated.active_laws == initial_laws_state()[0]
    assert migrated.law_bills == []

    normalized_active, normalized_bills = normalize_laws_state(
        [
            ActiveLaw("free_trade", 1),
            ActiveLaw("free_trade", 2),
            ActiveLaw("war_requisitions", 1),
            {"law": "unknown", "enacted_turn": 1},
            "broken",
        ],
        [
            LawBill("rail_tariff", "enact", 1, 6),
            LawBill("rail_tariff", "enact", 2, 7),
            LawBill("free_trade", "enact", 1, 5),
            LawBill("war_requisitions", "enact", 1, 4),
            LawBill("war_requisitions", "repeal", 1, 3),
            {"law": "unknown", "kind": "enact"},
        ],
    )
    assert [law.law for law in normalized_active] == [
        "free_trade",
        "war_requisitions",
    ]
    assert [(bill.law, bill.kind) for bill in normalized_bills] == [
        ("rail_tariff", "enact"),
        ("war_requisitions", "repeal"),
    ]

    state = GameState()
    state.active_laws = [
        ActiveLaw("free_trade", 1),
        ActiveLaw("free_trade", 2),
        {"law": "unknown", "enacted_turn": 1},
    ]
    state.law_bills = [
        LawBill("free_trade", "enact", 1, 5),
        LawBill("rail_tariff", "enact", 1, 6),
    ]
    state.ensure_politics()
    assert [law.law for law in state.active_laws] == ["free_trade"]
    assert [bill.law for bill in state.law_bills] == ["rail_tariff"]


def test_strict_state_parsers_and_save_validation():
    with pytest.raises(ValueError):
        parse_active_laws([], 1)
    with pytest.raises(ValueError, match="неизвестный закон"):
        parse_active_laws([{"law": "unknown", "enacted_turn": 1}], 1)
    with pytest.raises(ValueError, match="неизвестные поля"):
        ActiveLaw.from_dict({"law": "free_trade", "enacted_turn": 1, "extra": 1})
    with pytest.raises(ValueError, match="позже"):
        parse_active_laws([{"law": "free_trade", "enacted_turn": 5}], 3)
    with pytest.raises(ValueError, match="уже указан"):
        parse_active_laws(
            [
                {"law": "free_trade", "enacted_turn": 1},
                {"law": "free_trade", "enacted_turn": 2},
            ],
            3,
        )
    with pytest.raises(ValueError, match="ход вступления"):
        ActiveLaw("free_trade", 0)

    active = [ActiveLaw("free_trade", 1)]
    with pytest.raises(ValueError, match="ожидался JSON-объект"):
        parse_law_bills(["broken"], active, 5)
    with pytest.raises(ValueError, match="неизвестный закон"):
        parse_law_bills(
            [
                {
                    "law": "unknown",
                    "kind": "enact",
                    "proposed_turn": 1,
                    "decision_turn": 2,
                }
            ],
            active,
            5,
        )
    with pytest.raises(ValueError, match="неизвестный вид"):
        LawBill("rail_tariff", "promise", 1, 6)
    with pytest.raises(ValueError, match="срок решения"):
        parse_law_bills(
            [
                {
                    "law": "rail_tariff",
                    "kind": "enact",
                    "proposed_turn": 1,
                    "decision_turn": 2,
                }
            ],
            active,
            5,
        )
    with pytest.raises(ValueError, match="позже"):
        parse_law_bills(
            [
                {
                    "law": "rail_tariff",
                    "kind": "enact",
                    "proposed_turn": 4,
                    "decision_turn": 9,
                }
            ],
            active,
            3,
        )
    with pytest.raises(ValueError, match="уже внесён"):
        parse_law_bills(
            [
                {
                    "law": "rail_tariff",
                    "kind": "enact",
                    "proposed_turn": 1,
                    "decision_turn": 6,
                },
                {
                    "law": "rail_tariff",
                    "kind": "enact",
                    "proposed_turn": 1,
                    "decision_turn": 6,
                },
            ],
            active,
            5,
        )
    with pytest.raises(ValueError, match="уже действует"):
        parse_law_bills(
            [
                {
                    "law": "free_trade",
                    "kind": "enact",
                    "proposed_turn": 1,
                    "decision_turn": 5,
                }
            ],
            active,
            5,
        )
    with pytest.raises(ValueError, match="не действует"):
        parse_law_bills(
            [
                {
                    "law": "rail_tariff",
                    "kind": "repeal",
                    "proposed_turn": 1,
                    "decision_turn": 4,
                }
            ],
            active,
            5,
        )

    bad = GameState().to_dict()
    bad["active_laws"] = [{"law": "unknown", "enacted_turn": 1}]
    with pytest.raises(ValueError):
        GameState.from_dict(bad)

    bad = GameState().to_dict()
    bad["law_bills"] = [
        {
            "law": "rail_tariff",
            "kind": "enact",
            "proposed_turn": 1,
            "decision_turn": 2,
        }
    ]
    with pytest.raises(ValueError):
        GameState.from_dict(bad)


def test_propose_and_repeal_validation_costs_and_messages():
    state = GameState()
    state.metrics.money = 10000.0
    state.metrics.mana = 1000.0
    rail = CATALOG.law("rail_tariff")
    assert rail is not None
    money_before = state.metrics.money

    ok, message = state.propose_law("rail_tariff")
    assert ok
    assert state.metrics.money == money_before - rail.money_cost
    assert state.law_bills == [
        LawBill("rail_tariff", "enact", 1, 1 + rail.review_turns)
    ]
    expected = render(
        CATALOG.messages["bill_submitted"],
        name=rail.name,
        turns=rail.review_turns,
    )
    assert message == expected
    assert state.log[-1] == expected
    assert state.law_bills[0].is_repeal is False
    assert state.law_bills[0].action == "rail_tariff"

    money_before = state.metrics.money
    ok, message = state.propose_law("rail_tariff")
    assert not ok
    assert message == CATALOG.reasons["already_pending"]
    assert state.metrics.money == money_before

    ok, message = state.propose_law("unknown")
    assert not ok
    assert message == CATALOG.reasons["unknown_law"]
    ok, message = state.propose_law("free_trade")
    assert not ok
    assert message == CATALOG.reasons["already_active"]
    ok, message = state.repeal_law("rail_tariff")
    assert not ok
    assert message == CATALOG.reasons["not_active"]
    assert (
        state.law_bill_block_reason("free_trade", "invalid")
        == CATALOG.reasons["invalid_action"]
    )

    free_trade = CATALOG.law("free_trade")
    assert free_trade is not None
    money_before = state.metrics.money
    ok, message = state.repeal_law("free_trade")
    assert ok
    assert state.metrics.money == money_before - free_trade.repeal_money_cost
    assert state.law_bills[-1] == LawBill(
        "free_trade", "repeal", 1, 1 + free_trade.repeal_review_turns
    )
    assert state.law_bills[-1].is_repeal is True
    assert message == render(
        CATALOG.messages["repeal_submitted"],
        name=free_trade.name,
        turns=free_trade.repeal_review_turns,
    )

    money_before = state.metrics.money
    ok, message = state.repeal_law("free_trade")
    assert not ok
    assert message == CATALOG.reasons["already_pending"]
    assert state.metrics.money == money_before

    poor = GameState()
    poor.metrics.money = 0.0
    poor.metrics.mana = 1000.0
    ok, message = poor.propose_law("rail_tariff")
    assert not ok
    assert message == render(
        CATALOG.reasons["not_enough_gold"], cost=rail.money_cost
    )
    assert poor.law_bills == []
    assert poor.metrics.money == 0.0

    no_mana = GameState()
    no_mana.metrics.money = 10000.0
    no_mana.metrics.mana = 0.0
    roads = CATALOG.law("pilgrimage_roads")
    assert roads is not None
    ok, message = no_mana.propose_law("pilgrimage_roads")
    assert not ok
    assert message == render(
        CATALOG.reasons["not_enough_mana"], cost=roads.mana_cost
    )
    assert no_mana.law_bills == []

    paid = GameState()
    paid.metrics.money = 1000.0
    paid.metrics.mana = 100.0
    ok, message = paid.propose_law("pilgrimage_roads")
    assert ok
    assert paid.metrics.money == 1000.0 - roads.money_cost
    assert paid.metrics.mana == 100.0 - roads.mana_cost
    assert message == render(
        CATALOG.messages["bill_submitted"],
        name=roads.name,
        turns=roads.review_turns,
    )


def test_review_law_bills_enacts_rejects_and_repeals():
    court = POLITICS.court
    guild = CATALOG.law("guild_charter")
    assert guild is not None
    free_trade = CATALOG.law("free_trade")
    assert free_trade is not None

    rejected = GameState()
    rejected.active_laws = []
    rejected.turn = 5
    rejected.law_bills = [LawBill("guild_charter", "enact", 1, 5)]
    assert court.should_overturn(
        "guild_charter", guild.introduction_risk, 1, 5
    )
    events = rejected.review_law_bills()
    assert rejected.law_bills == []
    assert rejected.active_laws == []
    assert events == [
        render(CATALOG.messages["bill_rejected"], name=guild.name)
    ]

    adopted = GameState()
    adopted.active_laws = []
    adopted.turn = 6
    adopted.law_bills = [LawBill("guild_charter", "enact", 2, 6)]
    assert not court.should_overturn(
        "guild_charter", guild.introduction_risk, 2, 6
    )
    events = adopted.review_law_bills()
    assert adopted.law_bills == []
    assert adopted.active_laws == [ActiveLaw("guild_charter", 6)]
    assert events == [
        render(CATALOG.messages["bill_adopted"], name=guild.name)
    ]
    assert adopted.political_rule_effect("income_percent") == pytest.approx(0.03)

    pending = GameState()
    pending.active_laws = []
    pending.turn = 4
    bill = LawBill("guild_charter", "enact", 2, 6)
    pending.law_bills = [bill]
    assert pending.review_law_bills() == []
    assert pending.law_bills == [bill]

    repeal_rejected = GameState()
    repeal_rejected.active_laws = [ActiveLaw("free_trade", 1)]
    repeal_rejected.turn = 5
    repeal_rejected.law_bills = [LawBill("free_trade", "repeal", 2, 5)]
    assert court.should_overturn(
        "free_trade", free_trade.repeal_risk, 2, 5
    )
    events = repeal_rejected.review_law_bills()
    assert repeal_rejected.law_bills == []
    assert [law.law for law in repeal_rejected.active_laws] == ["free_trade"]
    assert events == [
        render(CATALOG.messages["repeal_rejected"], name=free_trade.name)
    ]

    repeal_adopted = GameState()
    repeal_adopted.active_laws = [ActiveLaw("free_trade", 1)]
    repeal_adopted.turn = 4
    repeal_adopted.law_bills = [LawBill("free_trade", "repeal", 1, 4)]
    assert not court.should_overturn(
        "free_trade", free_trade.repeal_risk, 1, 4
    )
    events = repeal_adopted.review_law_bills()
    assert repeal_adopted.law_bills == []
    assert repeal_adopted.active_laws == []
    assert events == [
        render(CATALOG.messages["repeal_adopted"], name=free_trade.name)
    ]


def test_end_turn_reviews_due_law_bills():
    state = GameState()
    state.active_laws = []
    state.turn = 4
    state.law_bills = [LawBill("guild_charter", "enact", 1, 5)]
    guild = CATALOG.law("guild_charter")
    assert guild is not None
    events = state.end_turn()
    assert state.turn == 5
    assert state.law_bills == []
    assert "guild_charter" not in [law.law for law in state.active_laws]
    expected = render(CATALOG.messages["bill_rejected"], name=guild.name)
    assert expected in events
    assert expected in state.reports


def test_law_effects_on_economy_mana_demography_and_army():
    base = GameState()
    base.active_laws = []
    assert base.political_rule_effects() == {}
    start = GameState()
    assert start.political_rule_effects() == {}

    treasury = GameState()
    treasury.active_laws = [ActiveLaw("treasury_unity", 1)]
    assert treasury.political_rule_effect("income_percent") == pytest.approx(0.04)
    assert treasury.political_rule_effect("expense_reduction") == pytest.approx(0.01)
    assert treasury.tax_income_preview() > base.tax_income_preview()
    assert treasury.expense_reduction_fraction() > base.expense_reduction_fraction()
    assert treasury.total_expenses() < base.total_expenses()

    tariffs = GameState()
    tariffs.active_laws = [ActiveLaw("rail_tariff", 1)]
    assert tariffs.tax_income_preview() > base.tax_income_preview()
    assert tariffs.expense_reduction_fraction() > base.expense_reduction_fraction()

    parishes = GameState()
    parishes.active_laws = [ActiveLaw("public_parishes", 1)]
    assert parishes.mana_regen() == base.mana_regen() + 2
    secular = GameState()
    secular.active_laws = [ActiveLaw("secular_curriculum", 1)]
    assert secular.mana_regen() == base.mana_regen() - 1
    concordat = GameState()
    concordat.active_laws = [ActiveLaw("synod_concordat", 1)]
    assert concordat.mana_regen() == base.mana_regen() + 1

    base_growth = base.demography_summary()["natural_growth"]
    frontier = GameState()
    frontier.active_laws = [ActiveLaw("frontier_militia", 1)]
    conscription = GameState()
    conscription.active_laws = [ActiveLaw("conscription_act", 1)]
    frontier_growth = frontier.demography_summary()["natural_growth"]
    conscription_growth = conscription.demography_summary()["natural_growth"]
    assert base_growth < frontier_growth < conscription_growth

    assert laws_cfg.unit_modifier_value(
        conscription, "infantry", "attack_percent"
    ) == 0.0
    assert laws_cfg.unit_stat_multiplier(
        conscription, "infantry", "attack_percent"
    ) == 1.0
    veteran = GameState()
    veteran.active_laws = [ActiveLaw("veteran_legion", 1)]
    assert laws_cfg.unit_modifier_value(
        veteran, "infantry", "attack_percent"
    ) == pytest.approx(0.1)
    assert laws_cfg.unit_modifier_value(
        veteran, "infantry", "defense_percent"
    ) == pytest.approx(0.08)
    assert laws_cfg.unit_modifier_value(
        veteran, "infantry", "power_percent"
    ) == pytest.approx(0.08)
    assert laws_cfg.unit_modifier_value(
        veteran, "cavalry", "attack_percent"
    ) == 0.0
    assert laws_cfg.unit_stat_multiplier(
        veteran, "infantry", "attack_percent"
    ) == pytest.approx(1.1)

    base_power = base.army_power()
    assert veteran.army_power() > base_power
    assert conscription.army_power() == base_power

    target = None
    for formation in base.formations:
        if any(
            instance.unit_key == "infantry"
            for instance in military_cfg.formation_units(base, formation)
        ):
            target = formation
            break
    assert target is not None
    base_attack = military_cfg.formation_attack(base, target)
    base_defense = military_cfg.formation_defense(base, target)
    assert military_cfg.formation_attack(veteran, target) > base_attack
    assert military_cfg.formation_defense(veteran, target) > base_defense

    pending = GameState()
    pending.active_laws = []
    pending.law_bills = [LawBill("veteran_legion", "enact", 1, 6)]
    assert pending.political_rule_effects() == {}
    assert pending.army_power() == base_power
    assert military_cfg.formation_attack(pending, target) == pytest.approx(
        base_attack
    )


def _button(app, screen, key: str) -> dict[str, object]:
    items, _total = screen._layout()
    return next(item for item in items if item["key"] == key)


def test_laws_screen_sections_modes_scroll_and_actions(app, start_game):
    start_game()
    state = app.state
    assert state is not None
    state.metrics.money = 10000.0
    state.metrics.mana = 1000.0
    app.go("laws")
    screen = app.screens["laws"]
    screen.update(0)
    app._draw()
    assert app.current == "laws"

    assert [key for key, _button_ in screen.section_buttons] == list(
        CATALOG.section_order
    )
    assert [button.label for _key, button in screen.section_buttons] == [
        CATALOG.section(key).tab for key in CATALOG.section_order
    ]
    assert [button.label for _mode, button in screen.mode_buttons] == [
        CATALOG.screen["bills_title"],
        CATALOG.screen["active_title"],
    ]
    assert screen.active_section == "economic"
    assert screen.active_mode == MODE_BILLS
    assert screen.section_buttons[0][1].accent is True
    assert screen.mode_buttons[0][1].accent is True
    assert screen.section_buttons[1][1].enabled
    assert screen.mode_buttons[1][1].enabled

    items, total = screen._layout()
    assert total > 0
    assert [item["key"] for item in items] == [
        "guild_charter",
        "rail_tariff",
        "treasury_unity",
        "port_tariff",
        "state_warehouses",
        "public_works",
        "open_budget",
        "price_controls",
        "motor_transport",
        "imperial_bank",
        "rural_credit",
        "oil_monopoly",
        "artisan_cooperatives",
        "victory_loans",
        "industrial_orders",
    ]
    assert all(item["action"] == "enact" for item in items)
    by_key = {item["key"]: item for item in items}
    assert by_key["rail_tariff"]["enabled"] is True
    assert by_key["guild_charter"]["enabled"] is False
    assert by_key["treasury_unity"]["enabled"] is False
    assert by_key["guild_charter"]["note"]
    assert all(item["button"].rect.width > 0 for item in items)

    screen.select_mode(MODE_ACTIVE)
    screen.update(0)
    items, _total = screen._layout()
    assert [item["key"] for item in items] == [
        "free_trade",
        "war_requisitions",
    ]
    assert all(item["action"] == "repeal" for item in items)
    assert all(item["badge"] == CATALOG.screen["active_badge"] for item in items)
    app._draw()

    screen.select_section("military")
    screen.update(0)
    items, total = screen._layout()
    assert [item["key"] for item in items] == ["artillery_doctrine"]
    assert total < screen.view_rect.height
    screen.select_mode(MODE_BILLS)
    screen.update(0)
    items, total = screen._layout()
    assert [item["key"] for item in items] == [
        "conscription_act",
        "veteran_legion",
        "frontier_militia",
        "officer_academies",
        "fortress_charter",
        "mechanized_corps",
        "officer_code",
        "glider_landing",
        "ballistics_school",
        "military_police",
        "submarine_warfare",
        "air_fleet",
        "trench_warfare",
        "armored_trains",
        "general_staff",
        "gas_corps",
    ]
    assert total > screen.view_rect.height
    assert screen._max_scroll() > 0
    app._draw()

    screen.select_section("social")
    screen.update(0)
    assert screen.scroll == 0.0
    items, _total = screen._layout()
    assert [item["key"] for item in items] == [
        "public_parishes",
        "mages_guild",
        "pilgrimage_roads",
        "veterans_care",
        "child_protection",
        "mass_sport",
        "birth_bounties",
        "eugenic_selection",
        "social_mobility",
        "imperial_university",
        "press_charter",
        "war_censorship",
        "public_health",
        "monastic_orders",
        "imperial_academy",
    ]
    screen.select_mode(MODE_ACTIVE)
    screen.update(0)
    items, _total = screen._layout()
    assert [item["key"] for item in items] == [
        "synod_concordat",
        "secular_curriculum",
    ]

    # Клик по вкладкам разделов и режимов.
    screen.select_section("economic")
    screen.select_mode(MODE_BILLS)
    screen.update(0)
    milestone = screen.section_buttons[1][1].rect.center
    pygame.event.post(
        pygame.event.Event(pygame.MOUSEBUTTONDOWN, {"pos": milestone, "button": 1})
    )
    app._handle_events()
    assert screen.active_section == "military"
    screen.update(0)
    mode_point = screen.mode_buttons[1][1].rect.center
    pygame.event.post(
        pygame.event.Event(pygame.MOUSEBUTTONDOWN, {"pos": mode_point, "button": 1})
    )
    app._handle_events()
    assert screen.active_mode == MODE_ACTIVE
    assert screen.scroll == 0.0

    # Прокрутка колесом и ограничение диапазона.
    screen.select_mode(MODE_BILLS)
    screen.update(0)
    pygame.mouse.set_pos(screen.content_rect().center)
    pygame.event.post(pygame.event.Event(pygame.MOUSEWHEEL, {"x": 0, "y": -3}))
    app._handle_events()
    assert screen.scroll > 0
    screen.scroll = screen._max_scroll() + 500
    screen.update(0)
    assert screen.scroll == pytest.approx(screen._max_scroll())
    screen.scroll = -10
    screen.update(0)
    assert screen.scroll == 0.0

    # Перетаскивание скроллбара.
    screen.update(0)
    track = screen._scroll_track()
    pygame.event.post(
        pygame.event.Event(
            pygame.MOUSEBUTTONDOWN,
            {"pos": (track.centerx, track.bottom), "button": 1},
        )
    )
    app._handle_events()
    assert screen._dragging_scroll is True
    assert screen.scroll == pytest.approx(screen._max_scroll())
    pygame.event.post(
        pygame.event.Event(
            pygame.MOUSEBUTTONUP,
            {"pos": (track.centerx, track.bottom), "button": 1},
        )
    )
    app._handle_events()
    assert screen._dragging_scroll is False
    screen.scroll = 0.0
    screen.update(0)

    # Клик по доступной карточке законопроекта вносит его в Совет.
    screen.select_section("economic")
    screen.select_mode(MODE_BILLS)
    screen.update(0)
    rail = CATALOG.law("rail_tariff")
    assert rail is not None
    item = _button(app, screen, "rail_tariff")
    button_rect = item["button_rect"]
    assert screen.view_rect.colliderect(button_rect)
    money_before = state.metrics.money
    pygame.event.post(
        pygame.event.Event(
            pygame.MOUSEBUTTONDOWN,
            {"pos": button_rect.center, "button": 1},
        )
    )
    app._handle_events()
    assert state.metrics.money == money_before - rail.money_cost
    assert [bill.law for bill in state.law_bills] == ["rail_tariff"]
    expected = render(
        CATALOG.messages["bill_submitted"],
        name=rail.name,
        turns=rail.review_turns,
    )
    assert screen.notice == expected
    assert screen.current_notice() is not None
    app._draw()

    screen.update(0)
    pending_item = _button(app, screen, "rail_tariff")
    assert pending_item["enabled"] is False
    assert pending_item["note_color"]
    assert pending_item["button"].enabled is False
    money_before = state.metrics.money
    pygame.event.post(
        pygame.event.Event(
            pygame.MOUSEBUTTONDOWN,
            {"pos": pending_item["button_rect"].center, "button": 1},
        )
    )
    app._handle_events()
    assert state.metrics.money == money_before
    assert len(state.law_bills) == 1

    # Вкладка действующих законов вносит законопроект об отмене.
    mode_point = screen.mode_buttons[1][1].rect.center
    pygame.event.post(
        pygame.event.Event(
            pygame.MOUSEBUTTONDOWN, {"pos": mode_point, "button": 1}
        )
    )
    app._handle_events()
    screen.update(0)
    free_trade = CATALOG.law("free_trade")
    assert free_trade is not None
    active_item = _button(app, screen, "free_trade")
    assert active_item["action"] == "repeal"
    assert screen.view_rect.colliderect(active_item["button_rect"])
    money_before = state.metrics.money
    pygame.event.post(
        pygame.event.Event(
            pygame.MOUSEBUTTONDOWN,
            {"pos": active_item["button_rect"].center, "button": 1},
        )
    )
    app._handle_events()
    assert state.metrics.money == money_before - free_trade.repeal_money_cost
    assert [(bill.law, bill.kind) for bill in state.law_bills] == [
        ("rail_tariff", "enact"),
        ("free_trade", "repeal"),
    ]
    assert screen.notice == render(
        CATALOG.messages["repeal_submitted"],
        name=free_trade.name,
        turns=free_trade.repeal_review_turns,
    )
    app._draw()


def test_laws_screen_without_game_disables_buttons_and_draws(app):
    screen = app.screens["laws"]
    screen.update(0)
    assert all(
        not button.enabled for _key, button in screen.section_buttons
    )
    assert all(not button.enabled for _mode, button in screen.mode_buttons)
    assert all(not button.enabled for button in screen.bill_buttons.values())
    assert all(not button.enabled for button in screen.repeal_buttons.values())
    assert screen._layout()[0] == []

    pygame.event.post(pygame.event.Event(pygame.MOUSEWHEEL, {"x": 0, "y": -3}))
    screen.handle_event(pygame.event.Event(pygame.MOUSEMOTION, {"pos": (10, 10)}))
    screen.draw(app.surface)
    screen.on_new_game()
    assert screen.active_section == CATALOG.section_order[0]
    assert screen.active_mode == MODE_BILLS
    assert screen.scroll == 0.0


def test_demographic_rule_effects_are_validated_summed_and_applied():
    data = copy.deepcopy(DEFAULT_LAWS_DATA)
    item = data["laws"]["items"][0]
    item["effects"]["rules"] = {
        "birth_rate_bonus": 0.002,
        "death_rate_reduction": 0.0004,
        "literacy_bonus": 0.03,
        "development_bonus": 0.2,
        "disabled_share_delta": -0.03,
        "conscription_age_delta": -1,
        "fit_share_bonus": 0.04,
    }
    parsed = _parse(data)
    law = parsed.law(item["key"])
    assert law is not None
    assert law.rule_effects["disabled_share_delta"] == pytest.approx(-0.03)
    assert law.rule_effects["conscription_age_delta"] == pytest.approx(-1)

    for key, value in (
        ("death_rate_reduction", 1.0),
        ("literacy_bonus", 1.0),
        ("development_bonus", 5.0),
        ("disabled_share_delta", -1.0),
        ("conscription_age_delta", 20.0),
        ("fit_share_bonus", 1.0),
    ):
        bad = copy.deepcopy(DEFAULT_LAWS_DATA)
        bad["laws"]["items"][0]["effects"]["rules"] = {key: value}
        with pytest.raises(ValueError, match=key):
            _parse(bad)

    eugenic = GameState()
    eugenic.active_laws = [ActiveLaw("eugenic_selection", 1)]
    assert eugenic.political_rule_effect("disabled_share_delta") == pytest.approx(
        -0.03
    )
    assert eugenic.political_rule_effect("fit_share_bonus") == pytest.approx(0.04)
    assert eugenic.political_rule_effect("death_rate_reduction") == pytest.approx(
        0.0003
    )
    base = GameState()
    base.active_laws = []
    works = GameState()
    works.active_laws = [ActiveLaw("public_works", 1)]
    assert works.demography_summary()["development"] == pytest.approx(
        base.demography_summary()["development"] + 0.2
    )
    assert works.demography_summary()["literacy"] > base.demography_summary()[
        "literacy"
    ]


def _accepted_law_bill(law_key: str, kind: str = "enact") -> LawBill:
    law = CATALOG.law(law_key)
    assert law is not None
    court = POLITICS.court
    if kind == "enact":
        risk = law.introduction_risk
        review = law.review_turns
    else:
        risk = law.repeal_risk
        review = law.repeal_review_turns
    for proposed in range(1, 80):
        decision = proposed + review
        if not court.should_overturn(law_key, risk, proposed, decision):
            return LawBill(law_key, kind, proposed, decision)
    raise AssertionError(f"no accepted {kind} bill for {law_key}")


def test_law_one_time_effects_on_enact_and_repeal():
    guild = CATALOG.law("guild_charter")
    assert guild is not None
    bill = _accepted_law_bill("guild_charter")
    state = GameState()
    state.active_laws = []
    state.turn = bill.decision_turn
    state.law_bills = [bill]
    money_before = state.metrics.money
    workers_before = state.support_people["workers"]
    peasants_before = state.support_people["peasants"]
    government_before = state.support_institutions["government"]
    events = state.review_law_bills()
    assert events == [render(CATALOG.messages["bill_adopted"], name=guild.name)]
    assert state.metrics.money == pytest.approx(
        money_before + guild.on_enact.money
    )
    delta = (
        guild.on_enact.support_people.get("workers", 0.0)
        - guild.on_enact.discontent.get("workers", 0.0)
    )
    assert state.support_people["workers"] == pytest.approx(workers_before + delta)
    assert state.support_people["peasants"] == pytest.approx(
        peasants_before + guild.on_enact.support_people["peasants"]
    )
    assert state.support_institutions["government"] == pytest.approx(
        government_before + guild.on_enact.support_institutions["government"]
    )
    assert state.faction_discontent_value("workers") == pytest.approx(
        100.0 - state.support_people["workers"]
    )

    fortress = CATALOG.law("fortress_charter")
    assert fortress is not None
    bill = _accepted_law_bill("fortress_charter")
    state = GameState()
    state.active_laws = []
    state.turn = bill.decision_turn
    state.law_bills = [bill]
    stability_before = state.stability
    peasants = state.metrics.manpower["peasants"]
    burghers = state.metrics.manpower["burghers"]
    state.review_law_bills()
    assert state.stability == pytest.approx(
        min(100.0, stability_before + fortress.on_enact.stability)
    )
    assert state.metrics.manpower["peasants"] == (
        peasants + fortress.on_enact.manpower["peasants"]
    )
    assert state.metrics.manpower["burghers"] == (
        burghers + fortress.on_enact.manpower["burghers"]
    )

    free_trade = CATALOG.law("free_trade")
    assert free_trade is not None
    repeal = _accepted_law_bill("free_trade", "repeal")
    state = GameState()
    state.active_laws = [ActiveLaw("free_trade", 1, 1)]
    state.turn = repeal.decision_turn
    state.law_bills = [repeal]
    money_before = state.metrics.money
    workers_before = state.support_people["workers"]
    government_before = state.support_institutions["government"]
    events = state.review_law_bills()
    assert events == [
        render(CATALOG.messages["repeal_adopted"], name=free_trade.name)
    ]
    assert state.active_laws == []
    assert state.metrics.money == pytest.approx(
        money_before + free_trade.on_repeal.money
    )
    assert state.support_people["workers"] == pytest.approx(
        workers_before + free_trade.on_repeal.support_people["workers"]
    )
    assert state.support_institutions["government"] == pytest.approx(
        government_before
        + free_trade.on_repeal.support_institutions["government"]
    )

    mages = CATALOG.law("mages_guild")
    assert mages is not None
    bill = _accepted_law_bill("mages_guild")
    state = GameState()
    state.active_laws = [
        ActiveLaw("secular_curriculum", 1),
        ActiveLaw("social_mobility", 1),
    ]
    state.turn = bill.decision_turn
    state.law_bills = [bill]
    state.metrics.mana = 10.0
    money_before = state.metrics.money
    state.review_law_bills()
    assert state.metrics.mana == 0.0
    assert state.metrics.money == pytest.approx(
        money_before + mages.on_enact.money
    )


def test_law_strength_progress_in_end_turn_and_saves():
    state = GameState()
    state.active_laws = [ActiveLaw("rail_tariff", 1, 1)]
    assert state.political_rule_effect("income_percent") == pytest.approx(0.02)
    assert state.political_rule_effect("expense_reduction") == pytest.approx(
        0.015
    )
    state.end_turn()
    assert state.turn == 2
    assert state.active_laws[0].turns_active == 2
    assert state.active_laws[0].effect_scale() == pytest.approx(1.05)
    assert state.political_rule_effect("income_percent") == pytest.approx(0.021)
    assert state.political_rule_effect("expense_reduction") == pytest.approx(
        0.01575
    )
    stacked = GameState()
    stacked.active_laws = [
        ActiveLaw("rail_tariff", 1, 2),
        ActiveLaw("treasury_unity", 1, 1),
    ]
    assert stacked.political_rule_effect("income_percent") == pytest.approx(
        0.02 * 1.05 + 0.04
    )
    assert stacked.political_rule_effect("expense_reduction") == pytest.approx(
        0.015 * 1.05 + 0.01
    )

    veteran = GameState()
    veteran.active_laws = [ActiveLaw("veteran_legion", 1, 11)]
    assert veteran.active_laws[0].effect_scale() == pytest.approx(0.4)
    assert laws_cfg.unit_modifier_value(
        veteran, "infantry", "attack_percent"
    ) == pytest.approx(0.04)
    assert laws_cfg.unit_modifier_value(
        veteran, "infantry", "power_percent"
    ) == pytest.approx(0.032)

    payload = state.to_dict()
    assert payload["active_laws"][0]["turns_active"] == 2
    loaded = GameState.from_dict(payload)
    assert loaded.active_laws == state.active_laws
    assert loaded.to_dict() == payload

    old = state.to_dict()
    old["turn"] = 4
    old["active_laws"] = [{"law": "rail_tariff", "enacted_turn": 2}]
    migrated = GameState.from_dict(old)
    assert migrated.active_laws == [ActiveLaw("rail_tariff", 2, 3)]
    assert parse_active_laws(
        [{"law": "rail_tariff", "enacted_turn": 2}], 4
    ) == [ActiveLaw("rail_tariff", 2, 3)]
    with pytest.raises(ValueError, match="больше"):
        parse_active_laws(
            [
                {
                    "law": "rail_tariff",
                    "enacted_turn": 2,
                    "turns_active": 5,
                }
            ],
            4,
        )
    with pytest.raises(ValueError, match="ходов действия"):
        ActiveLaw("rail_tariff", 1, 0)

    legacy = state.to_dict()
    legacy.pop("stability")
    assert GameState.from_dict(legacy).stability == 60.0
    broken = state.to_dict()
    broken["stability"] = 101.0
    with pytest.raises(ValueError, match="стабильность"):
        GameState.from_dict(broken)


def test_law_bill_relations_block_reject_and_complement():
    guild = CATALOG.law("guild_charter")
    free_trade = CATALOG.law("free_trade")
    treasury = CATALOG.law("treasury_unity")
    rail = CATALOG.law("rail_tariff")
    warehouses = CATALOG.law("state_warehouses")
    war = CATALOG.law("war_requisitions")
    assert all(
        law is not None
        for law in (guild, free_trade, treasury, rail, warehouses, war)
    )

    state = GameState()
    state.metrics.money = 10000.0
    state.metrics.mana = 1000.0
    money_before = state.metrics.money
    ok, message = state.propose_law("guild_charter")
    assert not ok
    assert message == render(
        CATALOG.reasons["conflict"],
        name=guild.name,
        conflict=free_trade.name,
    )
    assert state.law_bills == []
    assert state.metrics.money == money_before

    ok, message = state.propose_law("treasury_unity")
    assert not ok
    assert message == render(
        CATALOG.reasons["missing_required"],
        name=treasury.name,
        required=rail.name,
    )
    assert state.law_bills == []
    assert state.metrics.money == money_before

    state.active_laws = []
    state.law_bills = [LawBill("guild_charter", "enact", 1, 5)]
    assert state.law_bill_block_reason(
        "free_trade", "enact"
    ) == render(
        CATALOG.reasons["conflict_pending"],
        name=free_trade.name,
        conflict=guild.name,
    )
    state.law_bills = []

    conflict_state = GameState()
    conflict_state.active_laws = [ActiveLaw("free_trade", 1)]
    conflict_state.turn = 5
    conflict_state.law_bills = [
        LawBill("guild_charter", "enact", 1, 5)
    ]
    money_before = conflict_state.metrics.money
    events = conflict_state.review_law_bills()
    assert events == [
        render(
            CATALOG.messages["bill_rejected_conflict"],
            name=guild.name,
            conflict=free_trade.name,
        )
    ]
    assert [law.law for law in conflict_state.active_laws] == [
        "free_trade"
    ]
    assert conflict_state.metrics.money == money_before
    assert conflict_state.law_bills == []

    required_state = GameState()
    required_state.active_laws = []
    required_state.turn = 6
    required_state.law_bills = [
        LawBill("treasury_unity", "enact", 1, 6)
    ]
    events = required_state.review_law_bills()
    assert events == [
        render(
            CATALOG.messages["bill_rejected_required"],
            name=treasury.name,
            required=rail.name,
        )
    ]
    assert required_state.active_laws == []
    assert required_state.law_bills == []

    complement_bill = _accepted_law_bill("state_warehouses")
    complement_state = GameState()
    complement_state.active_laws = [
        ActiveLaw("rail_tariff", 1),
        ActiveLaw("war_requisitions", 1),
    ]
    complement_state.turn = complement_bill.decision_turn
    complement_state.law_bills = [complement_bill]
    events = complement_state.review_law_bills()
    assert events == [
        render(
            CATALOG.messages["bill_adopted_complement"],
            name=warehouses.name,
            partner=war.name,
        )
    ]
    assert [law.law for law in complement_state.active_laws] == [
        "rail_tariff",
        "war_requisitions",
        "state_warehouses",
    ]

    dependent_state = GameState()
    dependent_state.active_laws = [
        ActiveLaw("rail_tariff", 1),
        ActiveLaw("treasury_unity", 1),
    ]
    assert dependent_state.law_bill_block_reason(
        "rail_tariff", "repeal"
    ) == render(
        CATALOG.reasons["missing_required"],
        name=treasury.name,
        required=rail.name,
    )


def test_law_compatibility_checked_on_load_and_migration():
    state = GameState()
    state.turn = 5
    state.active_laws = [
        ActiveLaw("free_trade", 1),
        ActiveLaw("guild_charter", 2),
        ActiveLaw("treasury_unity", 3),
    ]
    state.law_bills = [
        LawBill("guild_charter", "enact", 1, 5),
        LawBill("treasury_unity", "enact", 1, 6),
        LawBill("rail_tariff", "enact", 1, 6),
        LawBill("free_trade", "repeal", 1, 4),
    ]
    loaded = GameState.from_dict(state.to_dict())
    assert [law.law for law in loaded.active_laws] == ["free_trade"]
    assert [(bill.law, bill.kind) for bill in loaded.law_bills] == [
        ("rail_tariff", "enact"),
        ("free_trade", "repeal"),
    ]

    active, bills = normalize_laws_state(
        [ActiveLaw("war_requisitions", 1)],
        [
            LawBill("guild_charter", "enact", 1, 5),
            LawBill("free_trade", "enact", 1, 5),
            LawBill("war_requisitions", "repeal", 1, 4),
        ],
    )
    assert [law.law for law in active] == ["war_requisitions"]
    assert [(bill.law, bill.kind) for bill in bills] == [
        ("guild_charter", "enact"),
        ("war_requisitions", "repeal"),
    ]


def test_law_effects_on_ministries_treasury_and_inflation():
    base = GameState()
    base.active_laws = []
    treasury = GameState()
    treasury.active_laws = [ActiveLaw("treasury_unity", 1, 1)]
    assert treasury.funding_upkeep() == base.funding_upkeep()
    assert (
        treasury.expense_reduction_fraction()
        > base.expense_reduction_fraction()
    )
    assert treasury.expense_saving() > base.expense_saving()
    assert treasury.total_expenses() < base.total_expenses()
    assert treasury.tax_income_preview() > base.tax_income_preview()
    assert treasury.mana_regen() == base.mana_regen()

    guild = CATALOG.law("guild_charter")
    assert guild is not None
    bill = _accepted_law_bill("guild_charter")
    rich = GameState()
    rich.active_laws = []
    rich.metrics.money = 9000.0
    rich.turn = bill.decision_turn
    rich.law_bills = [bill]
    inflation_before = rich.inflation_rate()
    rich.review_law_bills()
    assert rich.metrics.money < 9000.0
    assert rich.inflation_rate() < inflation_before
