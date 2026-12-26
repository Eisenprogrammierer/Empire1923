# ruff: noqa: F401
"""Состояние гранд-стратегии: метрики, провинции, державы, армия, штаб, ходы.

Публичный фасад пакета: модели и конфиги — в ``models.py``, базовые операции
— в ``base.py``, магия и ход — в ``actions.py``, сохранение — в
``serialization.py``. ``GameState`` собирает миксины по ООП. Модуль намеренно
не импортирует pygame — состояние можно тестировать отдельно и сериализовать
в сейвы.
"""

from __future__ import annotations

from dataclasses import dataclass

from game.army.units import UNITS, UnitType
from game.campaign.spells import SPELL_MESSAGES, SPELLS, Spell
from game.campaign.state.actions import GameStateActions
from game.campaign.state.base import GameStateBase
from game.campaign.state.models import (
    _DEFAULT_PROVINCES_DATA,
    _DEFAULT_STRATEGY,
    _FALLBACK_PROVINCE_TIERS,
    _LEGACY_STRATEGY_MAX,
    _STRATEGY_COST_FIELDS,
    _STRATEGY_COST_TEXT_KEYS,
    _STRATEGY_EFFECT_FIELDS,
    _STRATEGY_EFFECTS,
    MANPOWER_LABELS,
    MANPOWER_ORDER,
    MONTHS,
    OWNER_LABELS,
    PROVINCE_TEMPLATES,
    SETTLEMENT_TIER_RANK,
    SETTLEMENT_TIERS,
    STRATEGY_COST_TEXT,
    STRATEGY_COSTS,
    STRATEGY_DATA,
    STRATEGY_DETAILS,
    STRATEGY_DIPLOMACY_RELATION,
    STRATEGY_ECONOMY_GOLD,
    STRATEGY_EFFECTS,
    STRATEGY_ICON_FILES,
    STRATEGY_KEYS,
    STRATEGY_LABELS,
    STRATEGY_MAGIC_MANA,
    STRATEGY_MILITARY_RAID_REDUCTION,
    TERRAIN_FLAVOR,
    TERRAIN_LABELS,
    TRADE_PACT_INCOME,
    ActiveEffect,
    ForeignNation,
    Metrics,
    PoliticalAct,
    Province,
    _json_int,
    _json_number,
    _json_str,
    _load_default_provinces,
    _parse_provinces,
    _parse_strategy,
    _strategy_effect_amount,
    date_label_for_turn,
    default_foreign_nations,
    default_manpower,
    default_province_tier,
    make_provinces,
)
from game.campaign.state.serialization import GameStateSerialization
from game.politics.factions.state import GameStateFactionsMixin
from game.world import rules
from game.world.nations import (
    FOREIGN_NATION_KEYS,
    NATION_LABELS,
    NATIONS,
    nation_name,
    normalize_owner,
    relation_label,
)


@dataclass
class GameState(GameStateBase, GameStateActions, GameStateSerialization, GameStateFactionsMixin):
    """Полное изменяемое состояние партии и основные игровые операции."""


__all__ = [
    "MANPOWER_LABELS",
    "MANPOWER_ORDER",
    "MONTHS",
    "OWNER_LABELS",
    "PROVINCE_TEMPLATES",
    "SETTLEMENT_TIERS",
    "SETTLEMENT_TIER_RANK",
    "SPELLS",
    "SPELL_MESSAGES",
    "STRATEGY_COSTS",
    "STRATEGY_COST_TEXT",
    "STRATEGY_DATA",
    "STRATEGY_DETAILS",
    "STRATEGY_DIPLOMACY_RELATION",
    "STRATEGY_ECONOMY_GOLD",
    "STRATEGY_EFFECTS",
    "STRATEGY_ICON_FILES",
    "STRATEGY_KEYS",
    "STRATEGY_LABELS",
    "STRATEGY_MAGIC_MANA",
    "STRATEGY_MILITARY_RAID_REDUCTION",
    "TERRAIN_FLAVOR",
    "TERRAIN_LABELS",
    "TRADE_PACT_INCOME",
    "UNITS",
    "ActiveEffect",
    "ForeignNation",
    "GameState",
    "GameStateActions",
    "GameStateBase",
    "GameStateSerialization",
    "Metrics",
    "PoliticalAct",
    "Province",
    "Spell",
    "UnitType",
    "date_label_for_turn",
    "default_foreign_nations",
    "default_manpower",
    "default_province_tier",
    "make_provinces",
]
