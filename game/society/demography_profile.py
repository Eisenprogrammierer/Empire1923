"""Контекст, сводка и половозрастной профиль демографии Империи.

Выделено из ``game.society.demography``: строковые показатели для экранов,
числовая сводка, доли и выбор профиля бойца.
"""

from __future__ import annotations

from collections.abc import Mapping, Sequence
from typing import TYPE_CHECKING, Any

from game.core.content import render
from game.society.demography_catalog import CATALOG
from game.society.demography_core import (
    DemographyState,
    _allocate,
    _funding_level,
    age_totals_after,
    average_development,
    format_per_1000,
    format_percent,
    format_signed,
    format_value,
    gaussian_probabilities,
    initial_state,
    refresh_population,
)

if TYPE_CHECKING:
    from game.campaign.state import GameState


# --------------------------------------------------------------- контекст


def build_context(state: GameState) -> dict[str, str]:
    """Строковые показатели демографии, образования и спорта для шаблонов."""

    refresh_population(state)
    from game.army import military as military_cfg

    readiness = military_cfg.refresh_readiness_levels(state)
    demo: DemographyState = state.demography
    fmt = CATALOG.formats
    ages = CATALOG.age_groups
    sexes = CATALOG.sexes
    education_level = _funding_level(state, "education")
    healthcare_level = _funding_level(state, "healthcare")
    welfare_level = _funding_level(state, "social_welfare")
    total = demo.total
    context: dict[str, str] = {
        "population": format_value(total, fmt["people"]),
        "population_raw": str(total),
        "births": format_value(demo.births, fmt["people"]),
        "deaths": format_value(demo.deaths, fmt["people"]),
        "natural_growth": format_signed(demo.natural_growth, fmt),
        "birth_rate": format_per_1000(demo.birth_rate, fmt["per_1000"]),
        "death_rate": format_per_1000(demo.death_rate, fmt["per_1000"]),
        "birth_rate_value": f"{demo.birth_rate * 1000.0:.1f}",
        "death_rate_value": f"{demo.death_rate * 1000.0:.1f}",
        "literacy": format_percent(demo.literacy, fmt["percent"]),
        "students": format_value(demo.students, fmt["people"]),
        "athletes": format_value(demo.athletes, fmt["people"]),
        "education_level": str(education_level),
        "healthcare_level": str(healthcare_level),
        "welfare_level": str(welfare_level),
        "study": f"{demo.study:.1f}",
        "sport": f"{demo.sport:.1f}",
        "development": f"{average_development(state):.2f}",
        "study_progress": render(fmt["progress"], value=f"{demo.study:.1f}"),
        "sport_progress": render(fmt["progress"], value=f"{demo.sport:.1f}"),
        "disabled": format_value(
            int(demo.strength.get(CATALOG.service.disabled_category, 0)),
            fmt["people"],
        ),
        "disabled_share": format_percent(demo.disabled_share, fmt["percent"]),
        "unfit": format_value(demo.unfit, fmt["people"]),
        "unfit_share": format_percent(demo.unfit_share, fmt["percent"]),
        "fit_for_service": format_value(demo.fit_for_service, fmt["people"]),
        "fit_share": format_percent(demo.fit_share, fmt["percent"]),
        "conscription_age": str(demo.conscription_age),
    }
    for age in ages.order:
        value = age_totals_after(demo, age)
        context[age] = format_value(value, fmt["people"])
        context[f"age_{age}"] = context[age]
        context[f"share_{age}"] = format_percent(
            value / total if total else 0.0, fmt["percent"]
        )
    for sex in sexes.order:
        value = sum(demo.sex_age.get(sex, {}).values())
        context[sex] = format_value(value, fmt["people"])
        context[f"sex_{sex}"] = context[sex]
        context[f"share_{sex}"] = format_percent(
            value / total if total else 0.0, fmt["percent"]
        )
    literacy_data = demo.literacy_levels
    for key in CATALOG.literacy.order:
        value = int(literacy_data.get(key, 0))
        context[f"literacy_{key}"] = format_value(value, fmt["people"])
        context[f"share_literacy_{key}"] = format_percent(
            value / total if total else 0.0, fmt["percent"]
        )
    for rules, prefix in (
        (CATALOG.intelligence, "intelligence"),
        (CATALOG.strength, "strength"),
    ):
        source = (
            demo.intelligence
            if prefix == "intelligence"
            else demo.strength
        )
        for key in rules.order:
            value = int(source.get(key, 0))
            context[f"{prefix}_{key}"] = format_value(value, fmt["people"])
            context[key] = context[f"{prefix}_{key}"]
    for key in military_cfg.CATALOG.readiness.order:
        value = int(readiness.get(key, 0))
        context[f"readiness_{key}"] = format_value(value, fmt["people"])
        context[f"share_readiness_{key}"] = format_percent(
            value / total if total else 0.0, fmt["percent"]
        )
    context["smart_and_genius"] = format_value(
        int(demo.intelligence.get("smart", 0))
        + int(demo.intelligence.get("genius", 0)),
        fmt["people"],
    )
    context["strong_and_champions"] = format_value(
        int(demo.strength.get("strong", 0))
        + int(demo.strength.get("champions", 0)),
        fmt["people"],
    )
    return context


def summary(state: GameState) -> dict[str, Any]:
    """Числовые показатели для тестов, экранов и военного конструктора."""

    refresh_population(state)
    from game.army import military as military_cfg

    readiness = military_cfg.refresh_readiness_levels(state)
    demo: DemographyState = state.demography
    return {
        "total": demo.total,
        "sex_age": {
            sex: dict(demo.sex_age.get(sex, {})) for sex in CATALOG.sexes.order
        },
        "intelligence": dict(demo.intelligence),
        "strength": dict(demo.strength),
        "literacy_levels": dict(demo.literacy_levels),
        "readiness_levels": dict(readiness),
        "literacy": demo.literacy,
        "students": demo.students,
        "athletes": demo.athletes,
        "births": demo.births,
        "deaths": demo.deaths,
        "natural_growth": demo.natural_growth,
        "study": demo.study,
        "sport": demo.sport,
        "birth_rate": demo.birth_rate,
        "death_rate": demo.death_rate,
        "development": average_development(state),
        "disabled": int(
            demo.strength.get(CATALOG.service.disabled_category, 0)
        ),
        "disabled_share": demo.disabled_share,
        "unfit": demo.unfit,
        "unfit_share": demo.unfit_share,
        "fit_for_service": demo.fit_for_service,
        "fit_share": demo.fit_share,
        "conscription_age": demo.conscription_age,
    }


# ----------------------------------------------------- половозрастной профиль


def default_shares(kind: str) -> dict[str, int]:
    """Начальные доли пола или возраста из первого пресета JSON."""

    composition = CATALOG.composition
    source = (
        composition.sex_presets if kind == "sex" else composition.age_presets
    )
    return dict(source[0])


def shares_order(kind: str) -> tuple[str, ...]:
    """Порядок ключей долей для пола или возраста."""

    composition = CATALOG.composition
    return composition.sex_order if kind == "sex" else composition.age_order


def normalize_shares(
    raw: Mapping[str, Any] | None, kind: str
) -> dict[str, int]:
    """Проверяет и нормализует доли пола или возраста (сумма 100)."""

    order = shares_order(kind)
    if raw is None:
        return default_shares(kind)
    if not isinstance(raw, Mapping):
        raise ValueError("доли должны быть объектом")
    if set(raw) != set(order):
        raise ValueError(
            f"доли {kind}: ключи должны совпадать с {', '.join(order)}"
        )
    result: dict[str, int] = {}
    for key in order:
        value = raw[key]
        if isinstance(value, bool) or not isinstance(value, int):
            raise ValueError(f"доля {key} должна быть целым числом")
        if not 0 <= value <= 100:
            raise ValueError(f"доля {key} должна быть от 0 до 100")
        result[key] = value
    if sum(result.values()) != 100:
        raise ValueError(f"сумма долей {kind} должна быть 100")
    return result


def cycle_preset(current: Mapping[str, Any] | None, kind: str) -> dict[str, int]:
    """Следующий пресет долей по кругу (для кнопок конструктора)."""

    presets = (
        CATALOG.composition.sex_presets
        if kind == "sex"
        else CATALOG.composition.age_presets
    )
    normalized = normalize_shares(current, kind)
    normalized_list = [dict(item) for item in presets]
    if normalized in normalized_list:
        index = normalized_list.index(normalized)
        return dict(normalized_list[(index + 1) % len(normalized_list)])
    # Нестандартная ручная пропорция: переходим к первому пресету.
    for index, preset in enumerate(normalized_list):
        if preset != normalized:
            return dict(preset)
    return dict(normalized_list[0])


def quota_counts(total: int, shares: Mapping[str, int], kind: str) -> dict[str, int]:
    """Сколько бойцов каждой категории требуется при заданных долях."""

    order = shares_order(kind)
    return _allocate(total, order, {key: shares.get(key, 0) for key in order})


def sample_profile(
    state: GameState,
    *,
    sex: str | None = None,
    age_group: str | None = None,
    intelligence: str | None = None,
    strength: str | None = None,
) -> dict[str, str]:
    """Подбирает пол, возраст и способности нового бойца по населению.

    Явно переданные значения проверяются; иначе используется
    детерминированная выборка по долям военнообязанных и гауссовым
    распределениям (счётчик берётся из числа уже существующих экземпляров).
    """

    refresh_population(state)
    demo: DemographyState = state.demography
    index = len(getattr(state, "unit_instances", []))
    ages = CATALOG.age_groups
    sexes = CATALOG.sexes

    if sex is not None:
        if sex not in sexes.order:
            raise ValueError(f"неизвестный пол «{sex}»")
        chosen_sex = sex
    else:
        weights = {
            key: sum(demo.sex_age.get(key, {}).values()) for key in sexes.order
        }
        chosen_sex = _weighted_pick(sexes.order, weights, index)

    military_ages = [age for age in ages.order if age in ages.military_allowed]
    if age_group is not None:
        if age_group not in military_ages:
            raise ValueError(f"возраст «{age_group}» не допускается к службе")
        chosen_age = age_group
    else:
        weights_age = {
            key: demo.sex_age.get(chosen_sex, {}).get(key, 0)
            for key in military_ages
        }
        if sum(weights_age.values()) <= 0:
            weights_age = {key: ages.shares.get(key, 0.0) for key in military_ages}
        chosen_age = _weighted_pick(military_ages, weights_age, index)

    int_order = CATALOG.intelligence.order
    str_order = CATALOG.strength.order
    if intelligence is not None:
        if intelligence not in int_order:
            raise ValueError(f"неизвестный уровень ума «{intelligence}»")
        chosen_int = intelligence
    else:
        chosen_int = _weighted_pick(
            int_order,
            {key: demo.intelligence.get(key, 0) for key in int_order},
            index,
            fallback=gaussian_probabilities(CATALOG.intelligence),
        )
    if strength is not None:
        if strength not in str_order:
            raise ValueError(f"неизвестный уровень силы «{strength}»")
        chosen_str = strength
    else:
        chosen_str = _weighted_pick(
            str_order,
            {key: demo.strength.get(key, 0) for key in str_order},
            index,
            fallback=gaussian_probabilities(CATALOG.strength),
        )
    return {
        "sex": chosen_sex,
        "age_group": chosen_age,
        "intelligence": chosen_int,
        "strength": chosen_str,
    }


def _weighted_pick(
    keys: Sequence[str],
    weights: Mapping[str, float],
    index: int,
    *,
    fallback: Mapping[str, float] | None = None,
) -> str:
    """Детерминированно выбирает категорию по весам с учётом индекса."""

    if not keys:
        return ""
    safe = {key: max(0.0, float(weights.get(key, 0.0))) for key in keys}
    total = sum(safe.values())
    if total <= 0:
        if fallback is not None:
            safe = {key: max(0.0, float(fallback.get(key, 0.0))) for key in keys}
            total = sum(safe.values())
        if total <= 0:
            safe = {key: 1.0 for key in keys}
            total = float(len(keys))
    # Золотое сечение равномерно разносит детерминированные выборки по шкале.
    point = ((index * 0.6180339887498949) % 1.0) * total
    cumulative = 0.0
    for key in keys:
        cumulative += safe[key]
        if point < cumulative:
            return key
    return keys[-1]


def quality_multiplier(kind: str, key: str) -> float:
    """Множитель способности (ума или силы) по категории."""

    rules = CATALOG.intelligence if kind == "intelligence" else CATALOG.strength
    return rules.multipliers.get(key, 1.0)


def validate_state_data(raw: Any, total: int | None = None) -> DemographyState:
    """Вход для строгого разбора раздела сохранения."""

    return DemographyState.from_dict(raw, total=total)


def initial_state_from_total(total: int) -> DemographyState:
    """Начальная демография по численности (для старых сейвов без раздела)."""

    class _Metrics:
        def __init__(self, value: int) -> None:
            self.manpower = {"peasants": max(0, int(value))}

        @property
        def total_manpower(self) -> int:
            return sum(self.manpower.values())

    class _Holder:
        def __init__(self, value: int) -> None:
            self.metrics = _Metrics(value)
            self.institution_funding: dict[str, int] = {}
            self.provinces: list[object] = []
            self.projects: dict[str, object] = {}

    return initial_state(_Holder(total))  # type: ignore[arg-type]
