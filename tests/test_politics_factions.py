"""Фракции, недовольство и переворот: JSON-схема и проверка каталога."""

from __future__ import annotations

import copy

import pytest

from game.politics import actions
from game.politics import institutions as institutions_cfg
from game.politics.actions import CATALOG, DEFAULT_POLITICS_DATA
from game.politics.factions import (
    CoupOutcome,
    CoupProbabilityRules,
    CoupRules,
    FactionDebuff,
    FactionDefinition,
    FactionRules,
    FactionThresholds,
)
from game.politics.factions.catalog import _OUTCOME_RULE_KEYS


def _data() -> dict:
    return copy.deepcopy(DEFAULT_POLITICS_DATA)


def _faction(data: dict, key: str) -> dict:
    return data["factions"]["items"][key]


def _debuff(data: dict, faction: str, index: int) -> dict:
    return data["factions"]["items"][faction]["debuffs"][index]


def test_factions_catalog_parses_scales_thresholds_and_debuff_levels():
    raw = DEFAULT_POLITICS_DATA["factions"]
    rules = CATALOG.factions
    assert isinstance(rules, FactionRules)
    assert rules.discontent_min == raw["discontent_min"] == 0
    assert rules.discontent_max == raw["discontent_max"] == 100
    assert rules.discontent_source == raw["discontent_source"] == 100
    assert rules.order == tuple(raw["order"])
    assert set(rules.order) == set(CATALOG.support.people_order)
    assert len(rules.factions) == len(rules.order) == 6
    assert rules.thresholds == FactionThresholds(
        unrest=raw["thresholds"]["unrest"],
        discontent=raw["thresholds"]["discontent"],
        extreme=raw["thresholds"]["extreme"],
    )
    assert (
        rules.thresholds.unrest
        < rules.thresholds.discontent
        < rules.thresholds.extreme
    )

    seen_debuffs: set[str] = set()
    seen_support_keys: set[str] = set()
    for key in rules.order:
        faction = rules.factions[key]
        source = raw["items"][key]
        assert isinstance(faction, FactionDefinition)
        assert faction.key == key
        assert faction.label == source["label"]
        assert faction.support_key == source["support_key"] == key
        assert faction.support_key in CATALOG.support.people
        assert faction.support_key not in seen_support_keys
        seen_support_keys.add(faction.support_key)
        assert faction.thresholds == FactionThresholds(
            unrest=source["thresholds"]["unrest"],
            discontent=source["thresholds"]["discontent"],
            extreme=source["thresholds"]["extreme"],
        )
        assert (
            rules.discontent_min
            <= faction.thresholds.unrest
            < faction.thresholds.discontent
            < faction.thresholds.extreme
            <= rules.discontent_max
        )
        assert len(faction.debuffs) == len(source["debuffs"]) == 2
        previous = None
        for index, debuff in enumerate(faction.debuffs):
            item = source["debuffs"][index]
            assert isinstance(debuff, FactionDebuff)
            assert debuff.key == item["key"]
            assert debuff.label == item["label"]
            assert debuff.description == item["description"]
            assert debuff.min_discontent == item["min_discontent"]
            assert debuff.key not in seen_debuffs
            seen_debuffs.add(debuff.key)
            assert debuff.effects == {
                name: float(value) for name, value in item["effects"].items()
            }
            assert set(debuff.effects) <= {
                "income_multiplier",
                "army_power_multiplier",
                "mana_regen_bonus",
                "stability_per_turn",
            }
            assert debuff.effects
            if previous is not None:
                assert debuff.min_discontent > previous
            previous = debuff.min_discontent

    assert [d.key for d in rules.factions["workers"].debuffs] == [
        "workers_unrest",
        "workers_strike",
    ]
    assert rules.factions["workers"].debuffs[1].effects == {
        "income_multiplier": 0.93,
        "army_power_multiplier": 0.98,
    }
    assert rules.factions["military"].debuffs[1].effects[
        "stability_per_turn"
    ] == -1.0


def test_coup_catalog_parses_probability_formula_and_outcomes():
    raw = DEFAULT_POLITICS_DATA["coup"]
    coup = CATALOG.coup
    assert isinstance(coup, CoupRules)
    assert coup.extreme_discontent == raw["extreme_discontent"] == 75
    assert coup.trigger_margin == raw["trigger_margin"] == 0
    assert coup.extreme_discontent >= max(
        faction.thresholds.extreme for faction in CATALOG.factions.factions.values()
    )

    probability = coup.probability
    source_probability = raw["probability"]
    assert isinstance(probability, CoupProbabilityRules)
    assert probability.base == source_probability["base"]
    assert probability.discontent_weight == source_probability["discontent_weight"]
    assert probability.funding_key == source_probability["funding_key"]
    assert probability.funding_key == "internal_affairs"
    assert probability.funding_min == source_probability["funding_min"] == 0
    assert probability.funding_max == source_probability["funding_max"] == 3
    assert probability.funding_weight == source_probability["funding_weight"]
    assert (
        probability.other_support_weight
        == source_probability["other_support_weight"]
    )
    assert probability.min == source_probability["min"]
    assert probability.max == source_probability["max"]
    assert 0.0 <= probability.min < probability.max <= 1.0

    funding_rules = institutions_cfg.CATALOG.funding
    funded_keys = {
        card.key for card in institutions_cfg.CATALOG.funded_cards()
    }
    assert probability.funding_key in funded_keys
    assert funding_rules.min_level <= probability.funding_min
    assert probability.funding_max <= funding_rules.max_level
    assert probability.funding_min < probability.funding_max

    assert coup.other_support_weights == {
        key: float(value)
        for key, value in raw["other_support_weights"].items()
    }
    assert list(coup.other_support_weights) == list(CATALOG.support.people_order)
    assert sum(coup.other_support_weights.values()) == pytest.approx(1.0)
    assert all(weight >= 0 for weight in coup.other_support_weights.values())

    for outcome_name in ("success", "failure"):
        outcome = getattr(coup, outcome_name)
        source = raw[outcome_name]
        assert isinstance(outcome, CoupOutcome)
        assert outcome.message_key == source["message_key"]
        assert outcome.message_key in CATALOG.messages
        assert outcome.people_support == source["support"]["people"]
        assert (
            outcome.institution_support
            == source["support"]["institutions"]
        )
        assert outcome.rule_effects == {
            key: float(value) for key, value in source["rules"].items()
        }
        assert set(outcome.people_support) <= set(CATALOG.support.people)
        assert set(outcome.institution_support) <= set(
            CATALOG.support.institutions
        )
        assert set(outcome.rule_effects) <= _OUTCOME_RULE_KEYS
        assert outcome.people_support or outcome.institution_support or outcome.rule_effects
        assert all(type(value) is int for value in outcome.people_support.values())
        assert all(
            type(value) is int for value in outcome.institution_support.values()
        )
        assert all(
            isinstance(value, float) for value in outcome.rule_effects.values()
        )

    assert coup.success.message_key == "coup_success"
    assert coup.success.rule_effects == {
        "income_percent": -0.05,
        "expense_reduction": -0.03,
    }
    assert coup.success.people_support["officials"] == -8
    assert coup.success.institution_support["government"] == -15
    assert coup.failure.message_key == "coup_failed"
    assert coup.failure.rule_effects == {"income_percent": 0.02}
    assert coup.failure.people_support["officials"] == 5
    assert coup.failure.institution_support["government"] == 5


@pytest.mark.parametrize(
    ("mutator", "match"),
    [
        (
            lambda data: data["factions"].update(
                discontent_max=data["factions"]["discontent_min"]
            ),
            "discontent_max",
        ),
        (
            lambda data: data["factions"].update(discontent_source=101),
            "discontent_source",
        ),
        (
            lambda data: data["factions"]["order"].append("workers"),
            "повторяются",
        ),
        (
            lambda data: data["factions"]["order"].remove("officials"),
            "шкалам поддержки",
        ),
        (
            lambda data: data["factions"]["items"].pop("workers"),
            "order",
        ),
        (
            lambda data: _faction(data, "workers").update(support_key="unknown"),
            "неизвестная шкала",
        ),
        (
            lambda data: _faction(data, "workers").update(
                support_key="peasants"
            ),
            "уже используется",
        ),
        (
            lambda data: _faction(data, "workers")["thresholds"].update(
                unrest=60
            ),
            "возрастать",
        ),
        (
            lambda data: _faction(data, "workers")["thresholds"].update(
                extreme=101
            ),
            "больше",
        ),
        (
            lambda data: _faction(data, "workers")["debuffs"][0].update(
                key="peasant_unrest"
            ),
            "повторяется",
        ),
        (
            lambda data: _debuff(data, "workers", 1).update(
                min_discontent=35
            ),
            "строго возрастать",
        ),
        (
            lambda data: _debuff(data, "workers", 0).update(
                min_discontent=-1
            ),
            "меньше",
        ),
        (
            lambda data: _debuff(data, "workers", 0)["effects"].update(
                income_multiplier=-0.1
            ),
            "меньше",
        ),
        (
            lambda data: _debuff(data, "workers", 0)["effects"].update(
                unknown=1
            ),
            "неизвестный эффект",
        ),
        (
            lambda data: _debuff(data, "workers", 0).update(effects={}),
            "объектом",
        ),
        (
            lambda data: _faction(data, "workers")["debuffs"].clear(),
            "списком",
        ),
        (
            lambda data: _faction(data, "workers").update(extra=1),
            "неизвестные поля",
        ),
    ],
)
def test_factions_validation_rejects_broken_schema(mutator, match):
    data = _data()
    mutator(data)
    with pytest.raises(ValueError, match=match):
        actions._parse_catalog(data)


@pytest.mark.parametrize(
    ("mutator", "match"),
    [
        (
            lambda data: data["coup"].update(extreme_discontent=70),
            "ниже крайнего",
        ),
        (
            lambda data: data["coup"].update(extreme_discontent=101),
            "больше",
        ),
        (
            lambda data: data["coup"].update(trigger_margin=-1),
            "меньше",
        ),
        (
            lambda data: data["coup"].update(trigger_margin=30),
            "больше",
        ),
        (
            lambda data: data["coup"]["probability"].update(
                funding_key="unknown"
            ),
            "неизвестное финансируемое",
        ),
        (
            lambda data: data["coup"]["probability"].update(funding_min=3),
            "funding_max",
        ),
        (
            lambda data: data["coup"]["probability"].update(funding_max=4),
            "больше",
        ),
        (
            lambda data: data["coup"]["probability"].update(base=1.2),
            "больше",
        ),
        (
            lambda data: data["coup"]["probability"].update(min=0.95),
            "min",
        ),
        (
            lambda data: data["coup"]["probability"].update(
                funding_weight=-20
            ),
            "меньше",
        ),
        (
            lambda data: data["coup"]["other_support_weights"].pop("workers"),
            "всех категорий",
        ),
        (
            lambda data: data["coup"]["other_support_weights"].update(workers=0.5),
            "сумма весов",
        ),
        (
            lambda data: data["coup"]["other_support_weights"].update(workers=-0.1),
            "меньше",
        ),
        (
            lambda data: data["coup"]["success"].update(message_key="missing"),
            "неизвестное сообщение",
        ),
        (
            lambda data: data["coup"]["success"]["support"]["people"].update(
                unknown=1
            ),
            "неизвестная категория",
        ),
        (
            lambda data: data["coup"]["success"]["support"]["institutions"].update(
                unknown=1
            ),
            "неизвестный институт",
        ),
        (
            lambda data: data["coup"]["success"]["rules"].update(unknown=0.1),
            "неизвестное правило",
        ),
        (
            lambda data: data["coup"]["success"].update(
                support={}, rules={}
            ),
            "хотя бы один эффект",
        ),
        (
            lambda data: data["coup"].update(extra=1),
            "неизвестные поля",
        ),
    ],
)
def test_coup_validation_rejects_broken_schema(mutator, match):
    data = _data()
    mutator(data)
    with pytest.raises(ValueError, match=match):
        actions._parse_catalog(data)
