from __future__ import annotations

import pytest
from game.nations import (
    FOREIGN_NATION_KEYS,
    NATION_ORDER,
    NATIONS,
    nation_name,
    normalize_owner,
    relation_label,
)
from game.state import GameState, make_provinces


def test_registry_has_player_and_seven_foreign_powers():
    assert NATION_ORDER == (
        "player",
        "raven",
        "gallen",
        "entente",
        "russy",
        "ildoa",
        "dacia",
        "waldstatte",
    )
    assert FOREIGN_NATION_KEYS == (
        "raven",
        "gallen",
        "entente",
        "russy",
        "ildoa",
        "dacia",
        "waldstatte",
    )
    assert set(NATIONS) == set(NATION_ORDER)
    assert NATIONS["player"].is_player
    assert not any(NATIONS[key].is_player for key in FOREIGN_NATION_KEYS)


def test_every_nation_has_placeholder_identity():
    for key, nation in NATIONS.items():
        assert nation.key == key
        assert nation.name.strip()
        assert nation.short.strip()
        assert nation.description.strip()
        assert nation.agenda.strip()
        assert nation.ruler.name.strip()
        assert nation.ruler.title.strip()
        assert nation.ruler.description.strip()
        assert " " in nation.ruler.display


def test_every_province_belongs_to_a_known_nation():
    for province in make_provinces():
        assert province.owner in NATIONS
        assert province.owner_label == nation_name(province.owner)


def test_all_foreign_nations_own_at_least_one_province():
    state = GameState()
    for key in FOREIGN_NATION_KEYS:
        assert state.nation_provinces(key), key


def test_legacy_owner_names_are_normalized():
    assert normalize_owner("rival") == "raven"
    assert normalize_owner("free") == "gallen"
    assert normalize_owner("player") == "player"
    assert "salt" not in NATIONS
    assert "ispagna" not in NATIONS
    assert normalize_owner("salt") not in NATIONS


def test_relation_labels_cover_the_scale():
    assert relation_label(80) == "союз"
    assert relation_label(30) == "дружелюбие"
    assert relation_label(0) == "нейтралитет"
    assert relation_label(-20) == "напряжение"
    assert relation_label(-80) == "вражда"


def test_nation_helpers_aggregate_provinces():
    state = GameState()
    raven = state.nation_state("raven")
    assert raven is not None
    assert state.nation_population("raven") == 22_000_000 + 16_000_000
    assert state.nation_income("raven") == 60 + 60
    assert state.strongest_foreign() is raven
    assert state.nation_state("player") is None


def test_nation_populations_match_1923_europe_with_lore_adjustments():
    state = GameState()
    expected = {
        # Германия, Австрия, Чехия, Словакия, Закарпатье, Венгрия, Словения,
        # Хорватия, Босния, Воеводина, Польша, Дания, южная Швеция,
        # Эльзас-Лотарингия.
        "player": 134_000_000,
        # Франция 1923 года без Эльзаса-Лотарингии.
        "raven": 38_000_000,
        # Великобритания и удерживаемая Ирландия.
        "gallen": 47_000_000,
        # Скандинавия без Дании и южной Швеции и Финляндия.
        "entente": 10_600_000,
        # СССР без польских земель.
        "russy": 146_000_000,
        # Италия 1923 года.
        "ildoa": 39_000_000,
        # Великая Румыния 1923 года.
        "dacia": 17_000_000,
        # Швейцария 1923 года.
        "waldstatte": 4_000_000,
    }
    assert {
        key: state.nation_population(key) for key in expected
    } == expected
    assert sum(expected.values()) == 435_600_000


def test_foreign_nations_are_serialized_with_state():
    state = GameState()
    state.nations["raven"].army = 77
    state.nations["raven"].last_action = "Набег: Золотая Гавань"
    state.nations["raven"].trade_pact = True
    state.nations["raven"].truce_turns = 2
    state.nations["raven"].last_interaction = "заключил торговый пакт"
    state.nations["gallen"].relation = 42

    payload = state.to_dict()
    restored = GameState.from_dict(payload)

    assert restored.to_dict() == payload
    assert restored.nations["raven"].army == 77
    assert restored.nations["raven"].last_action == "Набег: Золотая Гавань"
    assert restored.nations["raven"].trade_pact is True
    assert restored.nations["raven"].truce_turns == 2
    assert restored.nations["raven"].last_interaction == "заключил торговый пакт"
    assert restored.nations["gallen"].relation == 42
    assert set(restored.nations) == set(FOREIGN_NATION_KEYS)


def test_legacy_foreign_nation_gets_diplomacy_defaults():
    payload = GameState().to_dict()
    for key in FOREIGN_NATION_KEYS:
        payload["nations"][key].pop("trade_pact", None)
        payload["nations"][key].pop("truce_turns", None)
        payload["nations"][key].pop("last_interaction", None)

    restored = GameState.from_dict(payload)

    for nation in restored.foreign_nations:
        assert nation.trade_pact is False
        assert nation.truce_turns == 0
        assert nation.last_interaction == ""


def test_legacy_payload_gets_new_nations_and_provinces():
    """Сохранение старого формата не должно падать после расширения карты."""

    legacy = GameState().to_dict()
    del legacy["nations"]
    legacy["provinces"] = [
        item
        for item in legacy["provinces"]
        if item["key"] not in {"obsidian_watch", "laurel_coast"}
    ]
    for item in legacy["provinces"]:
        if item["owner"] == "raven":
            item["owner"] = "rival"
        elif item["owner"] == "gallen":
            item["owner"] = "free"

    restored = GameState.from_dict(legacy)

    assert set(restored.nations) == set(FOREIGN_NATION_KEYS)
    assert restored.get_province("obsidian_watch") is not None
    assert restored.get_province("laurel_coast") is not None
    assert restored.get_province("thorn_pass").owner == "raven"
    assert restored.get_province("salt_coast") is None
    assert restored.get_province("free_gallen").owner == "gallen"


def test_broken_nation_payload_is_rejected():
    payload = GameState().to_dict()
    payload["nations"]["raven"]["army"] = -1
    with pytest.raises(ValueError):
        GameState.from_dict(payload)

    payload = GameState().to_dict()
    payload["nations"]["unknown"] = {"money": 1, "army": 1}
    with pytest.raises(ValueError):
        GameState.from_dict(payload)

    payload = GameState().to_dict()
    payload["nations"]["raven"]["stability"] = 400
    with pytest.raises(ValueError):
        GameState.from_dict(payload)

    payload = GameState().to_dict()
    payload["nations"]["raven"]["trade_pact"] = "да"
    with pytest.raises(ValueError):
        GameState.from_dict(payload)

    payload = GameState().to_dict()
    payload["nations"]["raven"]["truce_turns"] = -1
    with pytest.raises(ValueError):
        GameState.from_dict(payload)


def test_removed_powers_and_provinces_are_absent():
    state = GameState()
    assert {"salt", "ispagna"}.isdisjoint(NATIONS)
    assert {"salt", "ispagna"}.isdisjoint({p.owner for p in state.provinces})
    assert state.get_province("salt_coast") is None
    assert state.get_province("sunset_hills") is None
    assert len(state.provinces) == 18
