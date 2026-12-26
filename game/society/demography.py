"""Примитивная демография Империи: пол, возраст, ум, сила, учёба и спорт.

Публичный фасад пакета: конфиг и правила лежат в ``demography_catalog``,
состояние и расчёты — в ``demography_core``, контекст и профили — в
``demography_profile``. Все пороги, доли, коэффициенты и тексты задаются в
``configs/demography.json``; упакованный снимок
``game/defaults/demography.json`` служит безопасным фоллбеком. Модуль не
зависит от pygame.
"""

from __future__ import annotations

from collections.abc import Mapping

from game.society.demography_catalog import (
    CATALOG,
    DEFAULT_DEMOGRAPHY_DATA,
    AgeGroupRules,
    CompositionRules,
    DemographicRules,
    DemographyCatalog,
    EducationRules,
    GaussianRules,
    LiteracyRules,
    QualityRules,
    SexRules,
)
from game.society.demography_core import (
    DemographyState,
    age_totals_after,
    average_development,
    ensure,
    format_per_1000,
    format_percent,
    format_signed,
    format_value,
    gaussian_probabilities,
    initial_state,
    literacy_counts,
    literacy_progress,
    literacy_value,
    literacy_weights,
    rates_for,
    refresh_population,
    tick,
)
from game.society.demography_profile import (
    build_context,
    cycle_preset,
    default_shares,
    initial_state_from_total,
    normalize_shares,
    quality_multiplier,
    quota_counts,
    sample_profile,
    shares_order,
    summary,
    validate_state_data,
)

DEMOGRAPHIC_RULE_KEYS = frozenset(
    {
        "birth_rate_bonus",
        "death_rate_reduction",
        "literacy_bonus",
        "development_bonus",
        "disabled_share_delta",
        "conscription_age_delta",
        "fit_share_bonus",
        "manpower_growth_percent",
    }
)


def affects_demography(rules: Mapping[str, float]) -> bool:
    """Есть ли среди правил закона демографические эффекты."""

    return any(float(rules.get(key, 0.0)) != 0.0 for key in DEMOGRAPHIC_RULE_KEYS)

__all__ = [
    "CATALOG",
    "DEFAULT_DEMOGRAPHY_DATA",
    "DEMOGRAPHIC_RULE_KEYS",
    "AgeGroupRules",
    "CompositionRules",
    "DemographicRules",
    "DemographyCatalog",
    "DemographyState",
    "EducationRules",
    "GaussianRules",
    "LiteracyRules",
    "QualityRules",
    "SexRules",
    "affects_demography",
    "age_totals_after",
    "average_development",
    "build_context",
    "cycle_preset",
    "default_shares",
    "ensure",
    "format_per_1000",
    "format_percent",
    "format_signed",
    "format_value",
    "gaussian_probabilities",
    "initial_state",
    "initial_state_from_total",
    "literacy_counts",
    "literacy_progress",
    "literacy_value",
    "literacy_weights",
    "normalize_shares",
    "quality_multiplier",
    "quota_counts",
    "rates_for",
    "refresh_population",
    "sample_profile",
    "shares_order",
    "summary",
    "tick",
    "validate_state_data",
]
