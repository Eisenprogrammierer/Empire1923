"""Политические действия и каталог политики: JSON, режимы, суд и контекст."""

from __future__ import annotations

import copy
import json

import pytest

from game import assets, content
from game.campaign.state import GameState, PoliticalAct, date_label_for_turn
from game.core.content import render
from game.politics import actions
from game.politics.actions import (
    CATALOG,
    DEFAULT_POLITICS_DATA,
    actions_for_mode,
    build_context,
)


def _data() -> dict:
    return copy.deepcopy(DEFAULT_POLITICS_DATA)


def _action(data: dict, key: str) -> dict:
    return next(item for item in data["actions"]["items"] if item["key"] == key)


def test_catalog_parses_actions_support_court_and_texts():
    assert CATALOG.action_keys == tuple(
        item["key"] for item in DEFAULT_POLITICS_DATA["actions"]["items"]
    )
    assert len(CATALOG.actions) == len(CATALOG.action_keys) == 10
    assert set(CATALOG.screen) == set(actions._SCREEN_TEXT_KEYS)
    assert CATALOG.mode_labels == {"decree": "Указ", "law": "Закон"}
    assert CATALOG.support.people_order == (
        "workers",
        "peasants",
        "intelligentsia",
        "military",
        "clergy",
        "officials",
    )
    assert CATALOG.support.institution_order == (
        "supreme_council",
        "government",
        "army",
        "synod",
        "court",
    )
    assert CATALOG.support.recalculation.period_turns == 48
    assert CATALOG.court.review_turns_default == 5
    assert CATALOG.reasons["no_game"]
    assert CATALOG.messages["court_overturned"]
    press = CATALOG.actions["press_censorship"]
    assert press.modes == ("decree", "law")
    assert press.decree_allowed and not press.law_required
    assert press.money_cost == 90 and press.mana_cost == 15
    assert press.unconstitutional_risk == pytest.approx(0.45)
    assert press.review_turns == 4
    assert press.people_support["intelligentsia"] == -8
    assert press.institution_support["government"] == 2
    assert press.rule_effects["stability_per_turn"] == 1.0
    land = CATALOG.action("land_reform")
    assert land is not None
    assert land.modes == ("law",)
    assert land.law_required and not land.decree_allowed
    assert land.unconstitutional_risk == 0.0
    assert land.review_turns == 0
    assert CATALOG.action("missing") is None


def test_every_action_is_paid_and_catalog_icons_load():
    action_icons = [CATALOG.actions[key].icon for key in CATALOG.action_keys]
    assert len(action_icons) == len(set(action_icons))
    assert all(icon.strip() for icon in action_icons)
    for action in CATALOG.actions.values():
        assert action.money_cost > 0 or action.mana_cost > 0, action.key
        assert action.icon
        assert all(isinstance(v, int) for v in action.people_support.values())
        assert all(isinstance(v, int) for v in action.institution_support.values())
    support_icons = [
        item.icon for item in CATALOG.support.people.values()
    ] + [item.icon for item in CATALOG.support.institutions.values()]
    assert all(icon.strip() for icon in support_icons)
    assets.clear_cache()
    try:
        for icon in sorted(set(action_icons + support_icons)):
            assert assets.icon(icon) is not None, icon
    finally:
        assets.clear_cache()


def test_actions_for_mode_returns_law_only_decree_only_and_mixed():
    law_keys = [action.key for action in actions_for_mode("law")]
    decree_keys = [action.key for action in actions_for_mode("decree")]
    assert "land_reform" in law_keys
    assert "land_reform" not in decree_keys
    assert "education_reform" not in decree_keys
    assert "martial_law" in decree_keys
    assert "martial_law" not in law_keys
    for key in (
        "press_censorship",
        "labor_charter",
        "emergency_tax",
        "church_policy",
        "industrial_plan",
    ):
        assert key in law_keys and key in decree_keys
    assert all(action.decree_allowed for action in actions_for_mode("decree"))
    assert all("law" in action.modes for action in actions_for_mode("law"))
    assert law_keys == [
        key
        for key in CATALOG.action_keys
        if "law" in CATALOG.actions[key].modes
    ]
    with pytest.raises(ValueError, match="режим"):
        actions_for_mode("veto")


def test_build_context_supplies_all_state_hint_values():
    state = GameState()
    context = build_context(state)
    assert context["turn"] == "1"
    assert context["date"] == state.date_label
    assert context["nation"] == state.nation_name
    assert context["active_actions"] == "0"
    assert context["discontent_factions"] == "0"
    hint = render(CATALOG.screen["state_hint"], **context)
    assert "{" not in hint and "}" not in hint
    assert "Ход 1" in hint
    assert "актов: 0" in hint
    for key in CATALOG.screen:
        assert CATALOG.screen[key].strip()


def test_duplicate_actions_and_order_mismatch_are_rejected():
    data = _data()
    data["actions"]["items"].append(copy.deepcopy(data["actions"]["items"][0]))
    with pytest.raises(ValueError, match="повторяется"):
        actions._parse_catalog(data)

    data = _data()
    data["actions"]["order"].remove("land_reform")
    with pytest.raises(ValueError, match="order"):
        actions._parse_catalog(data)

    data = _data()
    data["actions"]["order"].append("unknown_action")
    with pytest.raises(ValueError, match="order"):
        actions._parse_catalog(data)

    data = _data()
    data["actions"]["order"].append("land_reform")
    with pytest.raises(ValueError, match="повторяются"):
        actions._parse_catalog(data)


@pytest.mark.parametrize(
    "modes",
    [["veto"], ["decree", "decree"], []],
)
def test_invalid_action_modes_are_rejected(modes):
    data = _data()
    _action(data, "press_censorship")["modes"] = modes
    with pytest.raises(ValueError):
        actions._parse_catalog(data)


def test_action_mode_flags_must_match_modes():
    data = _data()
    _action(data, "land_reform")["decree_allowed"] = True
    with pytest.raises(ValueError, match="decree_allowed"):
        actions._parse_catalog(data)

    data = _data()
    _action(data, "land_reform")["law_required"] = False
    with pytest.raises(ValueError, match="law_required"):
        actions._parse_catalog(data)

    data = _data()
    _action(data, "press_censorship")["decree_allowed"] = False
    with pytest.raises(ValueError, match="decree_allowed"):
        actions._parse_catalog(data)

    data = _data()
    _action(data, "martial_law")["law_required"] = True
    with pytest.raises(ValueError, match="law_required"):
        actions._parse_catalog(data)


@pytest.mark.parametrize(
    ("money_cost", "mana_cost"),
    [(0, 0), (-1, 0), (0, -5), (1.5, 0), (True, 0)],
)
def test_action_costs_must_be_paid_integers(money_cost, mana_cost):
    data = _data()
    action = _action(data, "press_censorship")
    action["money_cost"] = money_cost
    action["mana_cost"] = mana_cost
    with pytest.raises(ValueError):
        actions._parse_catalog(data)


def test_unconstitutional_risk_and_court_delays_are_validated():
    data = _data()
    _action(data, "press_censorship")["unconstitutional_risk"] = 1.01
    with pytest.raises(ValueError):
        actions._parse_catalog(data)

    data = _data()
    _action(data, "press_censorship")["unconstitutional_risk"] = -0.1
    with pytest.raises(ValueError):
        actions._parse_catalog(data)

    data = _data()
    _action(data, "press_censorship")["review_turns"] = 13
    with pytest.raises(ValueError, match="review_turns"):
        actions._parse_catalog(data)

    data = _data()
    _action(data, "press_censorship")["review_turns"] = 0
    with pytest.raises(ValueError, match="review_turns"):
        actions._parse_catalog(data)

    data = _data()
    _action(data, "martial_law")["review_turns"] = 2
    with pytest.raises(ValueError, match="review_turns"):
        actions._parse_catalog(data)

    data = _data()
    land = _action(data, "land_reform")
    land["unconstitutional_risk"] = 0.2
    land["review_turns"] = 4
    with pytest.raises(ValueError, match="указа"):
        actions._parse_catalog(data)


def test_action_icons_must_be_unique_and_non_empty():
    data = _data()
    _action(data, "labor_charter")["icon"] = _action(
        data, "press_censorship"
    )["icon"]
    with pytest.raises(ValueError, match="иконка"):
        actions._parse_catalog(data)

    data = _data()
    _action(data, "press_censorship")["icon"] = ""
    with pytest.raises(ValueError):
        actions._parse_catalog(data)

    data = _data()
    del _action(data, "press_censorship")["icon"]
    with pytest.raises(ValueError):
        actions._parse_catalog(data)


def test_action_effects_and_fields_are_validated():
    data = _data()
    _action(data, "press_censorship")["effects"]["support"]["people"][
        "unknown"
    ] = 1
    with pytest.raises(ValueError, match="категория"):
        actions._parse_catalog(data)

    data = _data()
    _action(data, "press_censorship")["effects"]["support"]["institutions"][
        "unknown"
    ] = 1
    with pytest.raises(ValueError, match="институт"):
        actions._parse_catalog(data)

    data = _data()
    _action(data, "press_censorship")["effects"]["rules"]["stability_per_turn"] = "x"
    with pytest.raises(ValueError, match="числом"):
        actions._parse_catalog(data)

    data = _data()
    _action(data, "press_censorship")["effects"] = {"rules": {}}
    with pytest.raises(ValueError, match="эффект"):
        actions._parse_catalog(data)

    data = _data()
    _action(data, "press_censorship")["unexpected"] = 1
    with pytest.raises(ValueError, match="неизвестные поля"):
        actions._parse_catalog(data)

    data = _data()
    del _action(data, "press_censorship")["name"]
    with pytest.raises(ValueError):
        actions._parse_catalog(data)


def test_support_scales_describe_categories_institutions_and_formats():
    support = CATALOG.support
    raw = DEFAULT_POLITICS_DATA["support"]
    assert support.min == raw["min"] == 0
    assert support.max == raw["max"] == 100
    assert support.value_format == raw["value_format"]
    assert support.delta_format == raw["delta_format"]
    assert render(
        support.value_format, value=55, max=int(support.max)
    ) == "55 / 100"
    assert render(
        support.delta_format, sign="-", delta=8
    ) == "-8"

    assert support.people_order == tuple(raw["people_order"])
    assert support.people_order == (
        "workers",
        "peasants",
        "intelligentsia",
        "military",
        "clergy",
        "officials",
    )
    assert support.institution_order == tuple(raw["institution_order"])
    assert support.institution_order == (
        "supreme_council",
        "government",
        "army",
        "synod",
        "court",
    )
    for key in support.people_order:
        item = support.people[key]
        source = raw["people"][key]
        assert item.key == key
        assert item.label == source["label"]
        assert item.icon == source["icon"]
        assert item.initial == source["initial"]
        assert support.min <= item.initial <= support.max
    for key in support.institution_order:
        item = support.institutions[key]
        source = raw["institutions"][key]
        assert item.key == key
        assert item.label == source["label"]
        assert item.icon == source["icon"]
        assert item.initial == source["initial"]
        assert support.min <= item.initial <= support.max
        assert item.elected is source["elected"]
        assert list(item.weights) == list(support.people_order)
        assert item.weights == source["weights"]
        assert sum(item.weights.values()) == pytest.approx(1.0)
        assert all(weight >= 0 for weight in item.weights.values())
    elected = tuple(
        key
        for key in support.institution_order
        if support.institutions[key].elected
    )
    assert elected == support.recalculation.institutions
    action_only = tuple(
        key
        for key in support.institution_order
        if not support.institutions[key].elected
    )
    assert action_only == support.recalculation.action_only_institutions


def test_support_scales_validation_rejects_broken_weights_and_bounds():
    data = _data()
    data["support"]["institutions"]["government"]["weights"]["workers"] = 0.5
    with pytest.raises(ValueError, match="сумма весов"):
        actions._parse_catalog(data)

    data = _data()
    del data["support"]["institutions"]["court"]["weights"]["officials"]
    with pytest.raises(ValueError, match="все категории народа"):
        actions._parse_catalog(data)

    data = _data()
    data["support"]["institutions"]["army"]["weights"]["workers"] = -0.1
    with pytest.raises(ValueError):
        actions._parse_catalog(data)

    data = _data()
    data["support"]["people"]["officials"]["initial"] = -1
    with pytest.raises(ValueError):
        actions._parse_catalog(data)

    data = _data()
    data["support"]["people_order"] = []
    with pytest.raises(ValueError):
        actions._parse_catalog(data)

    data = _data()
    data["support"]["value_format"] = ""
    with pytest.raises(ValueError, match="value_format"):
        actions._parse_catalog(data)


def test_recalculation_lists_must_match_elected_institutions():
    data = _data()
    data["support"]["institutions"]["army"]["elected"] = True
    with pytest.raises(ValueError, match="выборные"):
        actions._parse_catalog(data)

    data = _data()
    data["support"]["institutions"]["court"]["elected"] = False
    with pytest.raises(ValueError, match="выборные"):
        actions._parse_catalog(data)

    data = _data()
    data["support"]["recalculation"]["institutions"] = [
        "supreme_council",
        "government",
    ]
    data["support"]["recalculation"]["action_only_institutions"] = [
        "army",
        "synod",
        "court",
    ]
    with pytest.raises(ValueError, match="выборные"):
        actions._parse_catalog(data)


def test_support_and_court_sections_are_validated():
    data = _data()
    data["support"]["people"]["workers"]["initial"] = 101
    with pytest.raises(ValueError):
        actions._parse_catalog(data)

    data = _data()
    data["support"]["institution_order"].append("workers")
    with pytest.raises(ValueError):
        actions._parse_catalog(data)

    data = _data()
    data["support"]["recalculation"]["institutions"].append("army")
    with pytest.raises(ValueError, match="одновременно"):
        actions._parse_catalog(data)

    data = _data()
    data["court"]["review_turns_default"] = 99
    with pytest.raises(ValueError):
        actions._parse_catalog(data)

    data = _data()
    data["court"]["review_turns_max"] = 2
    with pytest.raises(ValueError):
        actions._parse_catalog(data)

    data = _data()
    data["court"]["overturn_support"]["people"]["unknown"] = 1
    with pytest.raises(ValueError, match="категория"):
        actions._parse_catalog(data)

    data = _data()
    del data["messages"]["court_overturned"]
    with pytest.raises(ValueError):
        actions._parse_catalog(data)


def test_missing_and_unknown_top_level_sections_are_rejected():
    data = _data()
    del data["court"]
    with pytest.raises(ValueError):
        actions._parse_catalog(data)

    data = _data()
    data["extra"] = {}
    with pytest.raises(ValueError, match="неизвестные поля"):
        actions._parse_catalog(data)


def test_icon_repetition_limits_are_enforced_by_parser():
    data = _data()
    for key in ("workers", "peasants", "intelligentsia"):
        data["support"]["people"][key]["icon"] = "lorc/gears"
    with pytest.raises(ValueError, match="лимита"):
        actions._parse_catalog(data)

    data = _data()
    icon = data["actions"]["items"][0]["icon"]
    data["support"]["people"]["workers"]["icon"] = icon
    data["support"]["people"]["peasants"]["icon"] = icon
    # Одинаковая иконка в разных разделах допустима, если в каждом не более двух.
    parsed = actions._parse_catalog(data)
    assert parsed.actions["land_reform"].icon == icon
    assert parsed.support.people["workers"].icon == icon
    assert parsed.support.people["peasants"].icon == icon


def test_missing_politics_config_uses_packaged_snapshot(tmp_path):
    loader = content.ConfigLoader(tmp_path)
    catalog = loader.load_validated(
        "politics", DEFAULT_POLITICS_DATA, actions._parse_catalog
    )
    assert not loader.warnings()
    assert catalog.action_keys == CATALOG.action_keys
    assert catalog.actions["land_reform"].name == "Земельная реформа"


def test_partial_politics_config_merges_with_snapshot(tmp_path):
    (tmp_path / "politics.json").write_text(
        json.dumps(
            {"screen": {"header": "Новый заголовок"}},
            ensure_ascii=False,
        ),
        encoding="utf-8",
    )
    loader = content.ConfigLoader(tmp_path)
    catalog = loader.load_validated(
        "politics", DEFAULT_POLITICS_DATA, actions._parse_catalog
    )
    assert not loader.warnings()
    assert catalog.screen["header"] == "Новый заголовок"
    assert catalog.screen["subtitle"] == CATALOG.screen["subtitle"]
    assert catalog.action_keys == CATALOG.action_keys


def test_invalid_or_corrupt_politics_config_falls_back_with_warning(tmp_path):
    data = _data()
    _action(data, "press_censorship")["unconstitutional_risk"] = 2.0
    (tmp_path / "politics.json").write_text(
        json.dumps(data, ensure_ascii=False), encoding="utf-8"
    )
    loader = content.ConfigLoader(tmp_path)
    catalog = loader.load_validated(
        "politics", DEFAULT_POLITICS_DATA, actions._parse_catalog
    )
    assert loader.warnings()
    assert "politics.json" in loader.warnings()[0]
    assert catalog.action_keys == CATALOG.action_keys
    assert catalog.actions["press_censorship"].unconstitutional_risk == pytest.approx(
        0.45
    )

    (tmp_path / "politics.json").write_text("{ nope", encoding="utf-8")
    loader.reset_warnings()
    catalog = loader.load_validated(
        "politics", DEFAULT_POLITICS_DATA, actions._parse_catalog
    )
    assert loader.warnings()
    assert catalog.action_keys == CATALOG.action_keys


def _political_state() -> GameState:
    state = GameState()
    state.active_decrees.append(PoliticalAct("martial_law", "decree", 1, 0))
    state.enacted_laws.append(PoliticalAct("land_reform", "law", 1, 0))
    state.review_decrees.append(
        PoliticalAct("press_censorship", "decree", 1, 5)
    )
    state.ensure_demography()
    return state


def test_political_acts_default_empty_and_keep_dates():
    state = GameState()
    assert state.active_decrees == []
    assert state.enacted_laws == []
    assert state.review_decrees == []
    assert state.overturned_decrees == []
    assert state.active_political_acts() == []

    act = PoliticalAct("press_censorship", "decree", 1, 5)
    assert act.enacted_date == date_label_for_turn(1)
    assert act.review_date == date_label_for_turn(5)
    assert act.has_review and act.definition is CATALOG.actions["press_censorship"]
    assert PoliticalAct("land_reform", "law", 1, 0).review_date == ""
    assert not PoliticalAct("land_reform", "law", 1, 0).has_review
    assert act.to_dict() == {
        "action": "press_censorship",
        "mode": "decree",
        "enacted_turn": 1,
        "review_turn": 5,
    }
    assert PoliticalAct.from_dict(act.to_dict()) == act


def test_political_acts_roundtrip_through_save_payload():
    state = _political_state()
    payload = state.to_dict()
    assert payload["active_decrees"] == [
        {
            "action": "martial_law",
            "mode": "decree",
            "enacted_turn": 1,
            "review_turn": 0,
        }
    ]
    assert payload["enacted_laws"] == [
        {
            "action": "land_reform",
            "mode": "law",
            "enacted_turn": 1,
            "review_turn": 0,
        }
    ]
    assert payload["review_decrees"] == [
        {
            "action": "press_censorship",
            "mode": "decree",
            "enacted_turn": 1,
            "review_turn": 5,
        }
    ]

    restored = GameState.from_dict(payload)
    assert restored.to_dict() == payload
    assert restored.active_decrees == state.active_decrees
    assert restored.enacted_laws == state.enacted_laws
    assert restored.review_decrees == state.review_decrees


def test_old_save_without_political_fields_loads_empty_lists():
    payload = GameState().to_dict()
    for field in (
        "active_decrees",
        "enacted_laws",
        "review_decrees",
        "overturned_decrees",
    ):
        payload.pop(field)

    restored = GameState.from_dict(payload)

    assert restored.active_decrees == []
    assert restored.enacted_laws == []
    assert restored.review_decrees == []
    assert restored.overturned_decrees == []
    assert restored.to_dict()["active_decrees"] == []
    assert restored.to_dict()["enacted_laws"] == []
    assert restored.to_dict()["review_decrees"] == []
    assert restored.to_dict()["overturned_decrees"] == []


def test_political_accessors_sum_active_rules_and_report_sections():
    state = _political_state()
    assert [act.action for act in state.active_political_acts()] == [
        "martial_law",
        "land_reform",
        "press_censorship",
    ]
    assert state.political_action_section("martial_law") == "active_decree"
    assert state.political_action_section("land_reform") == "active_law"
    assert state.political_action_section("press_censorship") == "on_review"
    assert state.political_action_section("education_reform") == ""

    assert state.political_rule_effects() == {
        "army_power_percent": 0.05,
        "birth_rate_bonus": 0.002,
        "stability_per_turn": 1.0,
    }
    assert state.political_rule_effect("army_power_percent") == pytest.approx(0.05)
    assert state.political_rule_effect("income_percent") == 0.0

    combined = GameState()
    combined.enacted_laws.extend(
        [
            PoliticalAct("labor_charter", "law", 1, 0),
            PoliticalAct("industrial_plan", "law", 1, 0),
        ]
    )
    assert combined.political_rule_effect("income_percent") == pytest.approx(0.06)
    assert combined.political_rule_effect("expense_reduction") == pytest.approx(
        0.02
    )


def test_political_act_upheld_decree_can_keep_review_date():
    state = GameState()
    state.active_decrees.append(
        PoliticalAct("press_censorship", "decree", 1, 5)
    )
    restored = GameState.from_dict(state.to_dict())
    assert restored.active_decrees[0].review_turn == 5
    assert restored.political_rule_effect("stability_per_turn") == pytest.approx(1.0)


def test_build_context_counts_active_political_acts():
    state = _political_state()
    context = build_context(state)
    assert context["active_actions"] == "3"
    assert context["discontent_factions"] == "0"
    hint = render(CATALOG.screen["state_hint"], **context)
    assert "актов: 3" in hint


def test_political_act_sections_must_be_lists():
    for section, bad in (
        ("active_decrees", {}),
        ("enacted_laws", "нет"),
        ("review_decrees", None),
        ("overturned_decrees", 1),
    ):
        payload = GameState().to_dict()
        payload[section] = bad
        with pytest.raises(ValueError, match="списком"):
            GameState.from_dict(payload)


def test_political_act_records_must_be_objects_with_required_fields():
    payload = _political_state().to_dict()
    payload["active_decrees"] = [1]
    with pytest.raises(ValueError, match="объект"):
        GameState.from_dict(payload)

    payload = _political_state().to_dict()
    payload["active_decrees"][0].pop("mode")
    with pytest.raises(ValueError, match="mode"):
        GameState.from_dict(payload)

    payload = _political_state().to_dict()
    payload["active_decrees"][0]["extra"] = 1
    with pytest.raises(ValueError, match="неизвестные поля"):
        GameState.from_dict(payload)


@pytest.mark.parametrize(
    ("mutator", "match"),
    [
        (
            lambda payload: payload["active_decrees"][0].update(
                action="unknown"
            ),
            "неизвестное действие",
        ),
        (
            lambda payload: payload["active_decrees"][0].update(mode="law"),
            "режим",
        ),
        (
            lambda payload: payload["active_decrees"][0].update(mode="veto"),
            "режим",
        ),
        (
            lambda payload: payload["active_decrees"][0].update(
                action="land_reform"
            ),
            "указом",
        ),
        (
            lambda payload: payload["enacted_laws"][0].update(
                action="martial_law"
            ),
            "законом",
        ),
        (
            lambda payload: payload["review_decrees"][0].update(
                action="martial_law", review_turn=5
            ),
            "не подлежит",
        ),
        (
            lambda payload: payload["active_decrees"][0].update(
                review_turn=5
            ),
            "нет судебного риска",
        ),
        (
            lambda payload: payload["review_decrees"][0].update(review_turn=0),
            "позже",
        ),
        (
            lambda payload: payload["review_decrees"][0].update(review_turn=6),
            "равняться",
        ),
        (
            lambda payload: payload["enacted_laws"][0].update(review_turn=3),
            "судебной проверки",
        ),
        (
            lambda payload: payload["active_decrees"][0].update(
                enacted_turn=2
            ),
            "позже текущего хода",
        ),
        (
            lambda payload: payload["active_decrees"][0].update(
                enacted_turn=0
            ),
            "меньше",
        ),
        (
            lambda payload: payload["active_decrees"][0].update(
                enacted_turn=True
            ),
            "целым числом",
        ),
        (
            lambda payload: payload["review_decrees"][0].update(
                review_turn=-1
            ),
            "меньше",
        ),
        (
            lambda payload: payload["review_decrees"][0].update(
                review_turn="5"
            ),
            "целым числом",
        ),
    ],
)
def test_broken_political_act_records_are_rejected(mutator, match):
    payload = _political_state().to_dict()
    mutator(payload)
    with pytest.raises(ValueError, match=match):
        GameState.from_dict(payload)


def test_duplicate_political_actions_are_rejected():
    payload = _political_state().to_dict()
    payload["active_decrees"].append(copy.deepcopy(payload["active_decrees"][0]))
    with pytest.raises(ValueError, match="уже указано"):
        GameState.from_dict(payload)

    payload = _political_state().to_dict()
    payload["active_decrees"].append(
        {
            "action": "press_censorship",
            "mode": "decree",
            "enacted_turn": 1,
            "review_turn": 5,
        }
    )
    with pytest.raises(ValueError, match="уже указано"):
        GameState.from_dict(payload)
