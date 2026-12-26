"""Имперские законы: каталог, законопроекты и действующие законы.

Публичный фасад пакета: модели и строгий разбор ``configs/laws.json`` живут
в ``catalog.py``, эффекты действующих законов — в ``effects.py``, а строгая
проверка состояния для сохранений — в ``state.py``. Контент меняется только
правкой JSON; упакованный снимок ``game/defaults/laws.json`` — безопасный
фоллбек. Модуль не зависит от pygame.
"""

from __future__ import annotations

from game.politics.laws.catalog import (
    CATALOG,
    DEFAULT_LAWS_DATA,
    ActiveLaw,
    EffectStrength,
    LawAct,
    LawBill,
    LawDefinition,
    LawsCatalog,
    LawSection,
    OneTimeEffects,
    _parse_catalog,
    build_context,
    initial_active_law_keys,
    initial_active_laws,
)
from game.politics.laws.effects import (
    law_rule_effect,
    law_rule_totals,
    unit_modifier_value,
    unit_stat_multiplier,
)
from game.politics.laws.state import (
    active_complement_law,
    active_conflict_law,
    active_dependent_law,
    advance_active_laws,
    initial_laws_state,
    missing_required_law,
    normalize_active_laws,
    normalize_law_bills,
    normalize_laws_state,
    parse_active_laws,
    parse_law_bills,
    pending_conflict_law,
)

__all__ = [
    "CATALOG",
    "DEFAULT_LAWS_DATA",
    "ActiveLaw",
    "EffectStrength",
    "LawAct",
    "LawBill",
    "LawDefinition",
    "LawSection",
    "LawsCatalog",
    "OneTimeEffects",
    "_parse_catalog",
    "active_complement_law",
    "active_conflict_law",
    "active_dependent_law",
    "advance_active_laws",
    "build_context",
    "initial_active_law_keys",
    "initial_active_laws",
    "initial_laws_state",
    "law_rule_effect",
    "law_rule_totals",
    "missing_required_law",
    "normalize_active_laws",
    "normalize_law_bills",
    "normalize_laws_state",
    "parse_active_laws",
    "parse_law_bills",
    "pending_conflict_law",
    "unit_modifier_value",
    "unit_stat_multiplier",
]
