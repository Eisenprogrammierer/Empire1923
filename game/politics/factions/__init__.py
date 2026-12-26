"""Правила недовольства фракций и переворота из ``politics.json``."""

from game.politics.factions.catalog import (
    CoupOutcome,
    CoupProbabilityRules,
    CoupRules,
    FactionDebuff,
    FactionDefinition,
    FactionRules,
    FactionTexts,
    FactionThresholds,
    parse_coup,
    parse_factions,
)
from game.politics.factions.coup import (
    CoupAttempt,
    clamp_probability,
    coup_probability,
    coup_roll,
    coup_threshold,
    serialize_coup_state,
    validate_coup_state,
)

__all__ = [
    "CoupAttempt",
    "CoupOutcome",
    "CoupProbabilityRules",
    "CoupRules",
    "FactionDebuff",
    "FactionDefinition",
    "FactionRules",
    "FactionTexts",
    "FactionThresholds",
    "clamp_probability",
    "coup_probability",
    "coup_roll",
    "coup_threshold",
    "parse_coup",
    "parse_factions",
    "serialize_coup_state",
    "validate_coup_state",
]
