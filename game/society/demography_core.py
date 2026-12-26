"""Состояние демографии и демографические расчёты Империи.

Выделено из ``game.society.demography``: структура состояния, синхронизация
с метриками, ход, рождение/смертность и форматирование показателей.
"""

from __future__ import annotations

import math
from collections.abc import Mapping, Sequence
from dataclasses import dataclass, field
from typing import TYPE_CHECKING, Any

import game.politics.projects as projects_cfg
from game.core.content import render
from game.core.validation import integer, mapping, number, require_keys
from game.society.demography_catalog import CATALOG, QualityRules

if TYPE_CHECKING:
    from game.campaign.state import GameState


# ------------------------------------------------------------------ состояние


@dataclass
class DemographyState:
    """Сохраняемое состояние демографии игрока."""

    sex_age: dict[str, dict[str, int]] = field(default_factory=dict)
    intelligence: dict[str, int] = field(default_factory=dict)
    strength: dict[str, int] = field(default_factory=dict)
    literacy_levels: dict[str, int] = field(default_factory=dict)
    readiness_levels: dict[str, int] = field(default_factory=dict)
    literacy: float = 0.0
    students: int = 0
    athletes: int = 0
    births: int = 0
    deaths: int = 0
    natural_growth: int = 0
    study: float = 1.0
    sport: float = 1.0
    birth_rate: float = 0.0
    death_rate: float = 0.0
    disabled_share: float = 0.0
    unfit_share: float = 0.0
    unfit: int = 0
    fit_for_service: int = 0
    fit_share: float = 0.0
    conscription_age: int = CATALOG.service.base_min_age

    @property
    def total(self) -> int:
        """Численность населения по половозрастным группам."""

        return sum(
            sum(groups.values()) for groups in self.sex_age.values()
        )

    def to_dict(self) -> dict[str, Any]:
        """Представление для сохранения."""

        return {
            "sex_age": {
                sex: {
                    age: int(self.sex_age.get(sex, {}).get(age, 0))
                    for age in CATALOG.age_groups.order
                }
                for sex in CATALOG.sexes.order
            },
            "intelligence": {
                key: int(self.intelligence.get(key, 0))
                for key in CATALOG.intelligence.order
            },
            "strength": {
                key: int(self.strength.get(key, 0))
                for key in CATALOG.strength.order
            },
            "literacy_levels": {
                key: int(self.literacy_levels.get(key, 0))
                for key in CATALOG.literacy.order
            },
            "readiness_levels": {
                key: int(self.readiness_levels.get(key, 0))
                for key in self.readiness_levels
            },
            "literacy": round(float(self.literacy), 6),
            "students": int(self.students),
            "athletes": int(self.athletes),
            "births": int(self.births),
            "deaths": int(self.deaths),
            "natural_growth": int(self.natural_growth),
            "study": round(float(self.study), 6),
            "sport": round(float(self.sport), 6),
            "birth_rate": round(float(self.birth_rate), 6),
            "death_rate": round(float(self.death_rate), 6),
            "disabled_share": round(float(self.disabled_share), 6),
            "unfit_share": round(float(self.unfit_share), 6),
            "unfit": int(self.unfit),
            "fit_for_service": int(self.fit_for_service),
            "fit_share": round(float(self.fit_share), 6),
            "conscription_age": int(self.conscription_age),
        }

    @classmethod
    def from_dict(cls, raw: Any, total: int | None = None) -> DemographyState:
        """Строгий разбор демографии из сохранения."""

        data = mapping(raw, "demography")
        require_keys(
            data,
            (
                "sex_age",
                "intelligence",
                "strength",
                "literacy",
                "students",
                "athletes",
                "births",
                "deaths",
                "natural_growth",
                "study",
                "sport",
                "birth_rate",
                "death_rate",
            ),
            "demography",
        )
        sex_age_raw = mapping(data["sex_age"], "demography.sex_age")
        if set(sex_age_raw) != set(CATALOG.sexes.order):
            raise ValueError("demography.sex_age: неверный набор полов")
        sex_age: dict[str, dict[str, int]] = {}
        for sex in CATALOG.sexes.order:
            groups = mapping(sex_age_raw[sex], f"demography.sex_age.{sex}")
            if set(groups) != set(CATALOG.age_groups.order):
                raise ValueError(
                    f"demography.sex_age.{sex}: неверный набор возрастов"
                )
            sex_age[sex] = {
                age: integer(
                    groups[age],
                    f"demography.sex_age.{sex}.{age}",
                    minimum=0,
                )
                for age in CATALOG.age_groups.order
            }
        intelligence_raw = mapping(data["intelligence"], "demography.intelligence")
        if set(intelligence_raw) != set(CATALOG.intelligence.order):
            raise ValueError("demography.intelligence: неверные категории")
        intelligence = {
            key: integer(
                intelligence_raw[key],
                f"demography.intelligence.{key}",
                minimum=0,
            )
            for key in CATALOG.intelligence.order
        }
        strength_raw = mapping(data["strength"], "demography.strength")
        if set(strength_raw) != set(CATALOG.strength.order):
            raise ValueError("demography.strength: неверные категории")
        strength = {
            key: integer(
                strength_raw[key],
                f"demography.strength.{key}",
                minimum=0,
            )
            for key in CATALOG.strength.order
        }
        raw_levels = data.get("literacy_levels")
        if raw_levels is None:
            # Старые сохранения не хранили категории грамотности:
            # распределение будет пересчитано детерминированно в ensure().
            literacy_levels: dict[str, int] = {}
        else:
            levels_raw = mapping(raw_levels, "demography.literacy_levels")
            if set(levels_raw) != set(CATALOG.literacy.order):
                raise ValueError(
                    "demography.literacy_levels: неверные категории"
                )
            literacy_levels = {
                key: integer(
                    levels_raw[key],
                    f"demography.literacy_levels.{key}",
                    minimum=0,
                )
                for key in CATALOG.literacy.order
            }
        raw_ready = data.get("readiness_levels")
        if raw_ready is None:
            readiness_levels: dict[str, int] = {}
        else:
            from game.army.military.catalog import (
                CATALOG as MILITARY_CATALOG,
            )

            ready_raw = mapping(
                raw_ready, "demography.readiness_levels"
            )
            if set(ready_raw) != set(MILITARY_CATALOG.readiness.order):
                raise ValueError(
                    "demography.readiness_levels: неверные категории"
                )
            readiness_levels = {
                key: integer(
                    ready_raw[key],
                    f"demography.readiness_levels.{key}",
                    minimum=0,
                )
                for key in MILITARY_CATALOG.readiness.order
            }
        literacy = number(
            data["literacy"],
            "demography.literacy",
            minimum=0.0,
            maximum=1.0,
        )
        pop_total = sum(sum(group.values()) for group in sex_age.values())
        if total is not None and pop_total != total:
            # Сейв мог быть создан до синхронизации; мягко пересчитываем по metrics.
            pass
        shares: dict[str, float] = {}
        for key in ("disabled_share", "unfit_share", "fit_share"):
            shares[key] = (
                number(data[key], f"demography.{key}", minimum=0.0, maximum=1.0)
                if key in data
                else 0.0
            )
        counts: dict[str, int] = {}
        for key in ("unfit", "fit_for_service"):
            counts[key] = (
                integer(data[key], f"demography.{key}", minimum=0)
                if key in data
                else 0
            )
        conscription_age = (
            integer(
                data["conscription_age"],
                "demography.conscription_age",
                minimum=CATALOG.service.min_age_limit,
                maximum=CATALOG.service.max_age_limit,
            )
            if "conscription_age" in data
            else CATALOG.service.base_min_age
        )
        return cls(
            sex_age=sex_age,
            intelligence=intelligence,
            strength=strength,
            literacy_levels=literacy_levels,
            readiness_levels=readiness_levels,
            literacy=literacy,
            students=integer(data["students"], "demography.students", minimum=0),
            athletes=integer(data["athletes"], "demography.athletes", minimum=0),
            births=integer(data["births"], "demography.births", minimum=0),
            deaths=integer(data["deaths"], "demography.deaths", minimum=0),
            natural_growth=integer(
                data["natural_growth"], "demography.natural_growth"
            ),
            study=number(data["study"], "demography.study", minimum=0.0),
            sport=number(data["sport"], "demography.sport", minimum=0.0),
            birth_rate=number(
                data["birth_rate"], "demography.birth_rate", minimum=0.0
            ),
            death_rate=number(
                data["death_rate"], "demography.death_rate", minimum=0.0
            ),
            disabled_share=shares["disabled_share"],
            unfit_share=shares["unfit_share"],
            unfit=counts["unfit"],
            fit_for_service=counts["fit_for_service"],
            fit_share=shares["fit_share"],
            conscription_age=conscription_age,
        )


# --------------------------------------------------------------- вычисления


def _allocate(total: int, keys: Sequence[str], weights: Mapping[str, float]) -> dict[str, int]:
    """Распределяет целое число по весам методом наибольших остатков."""

    keys = list(keys)
    result = {key: 0 for key in keys}
    if total <= 0 or not keys:
        return result
    safe = {key: max(0.0, float(weights.get(key, 0.0))) for key in keys}
    summary = sum(safe.values())
    if summary <= 0:
        safe = {key: 1.0 for key in keys}
        summary = float(len(keys))
    exact = {key: total * safe[key] / summary for key in keys}
    for key in keys:
        result[key] = math.floor(exact[key])
    remainder = total - sum(result.values())
    order = sorted(
        keys,
        key=lambda key: (-(exact[key] - result[key]), keys.index(key)),
    )
    for index in range(remainder):
        result[order[index % len(order)]] += 1
    return result


def _normal_cdf(value: float, mean: float, sigma: float) -> float:
    """Функция распределения нормальной величины."""

    return 0.5 * (1.0 + math.erf((value - mean) / (sigma * math.sqrt(2.0))))


def gaussian_probabilities(rules: QualityRules) -> dict[str, float]:
    """Вероятности категорий качества по гауссовым порогам."""

    mean = rules.gaussian.mean
    sigma = rules.gaussian.sigma
    bounds = (-math.inf, *rules.gaussian.thresholds, math.inf)
    result: dict[str, float] = {}
    for index, key in enumerate(rules.order):
        low = bounds[index]
        high = bounds[index + 1]
        cdf_low = 0.0 if math.isinf(low) else _normal_cdf(low, mean, sigma)
        cdf_high = 1.0 if math.isinf(high) else _normal_cdf(high, mean, sigma)
        result[key] = max(0.0, cdf_high - cdf_low)
    total = sum(result.values())
    if total > 0:
        result = {key: value / total for key, value in result.items()}
    return result


def _quality_counts(rules: QualityRules, total: int) -> dict[str, int]:
    """Целочисленное распределение категорий качества."""

    return _allocate(total, rules.order, gaussian_probabilities(rules))


def _funding_level(state: GameState, key: str) -> int:
    """Уровень финансирования ведомства (0, если ведомства нет)."""

    value = getattr(state, "institution_funding", {}).get(key, 0)
    if isinstance(value, bool) or not isinstance(value, int):
        return 0
    return max(0, value)


def _political_rule(state: GameState, key: str) -> float:
    """Значение правила законов/указов без падения на упрощённых состояниях."""

    getter = getattr(state, "political_rule_effect", None)
    return float(getter(key)) if callable(getter) else 0.0


def _strength_weights(state: GameState) -> dict[str, float]:
    """Веса физических категорий с поправкой законов на долю инвалидов."""

    rules = CATALOG.strength
    weights = gaussian_probabilities(rules)
    key = CATALOG.service.disabled_category
    delta = _political_rule(state, "disabled_share_delta")
    if delta and key in weights:
        others = [name for name in rules.order if name != key]
        other_total = sum(weights[name] for name in others)
        weights[key] = max(0.0, min(1.0, weights[key] + delta))
        remaining = 1.0 - weights[key]
        if other_total > 0:
            for name in others:
                weights[name] *= remaining / other_total
        elif others:
            for name in others:
                weights[name] = remaining / len(others)
    return weights


def _strength_counts(state: GameState, total: int) -> dict[str, int]:
    """Целочисленное распределение силы с эффектами законов."""

    return _allocate(total, CATALOG.strength.order, _strength_weights(state))


def _eligible_for_service_age(demo: DemographyState, age: int) -> int:
    """Численность населения призывного возраста с учётом порога из JSON."""

    rules = CATALOG.age_groups
    service = CATALOG.service
    result = 0.0
    for index, group in enumerate(rules.order):
        lower = float(rules.min_age[group])
        if index + 1 < len(rules.order):
            upper = float(rules.min_age[rules.order[index + 1]])
        else:
            upper = float(max(service.max_age_limit, int(lower) + 1))
        if upper <= lower:
            continue
        fraction = max(
            0.0, min(1.0, (upper - max(lower, float(age))) / (upper - lower))
        )
        if fraction <= 0.0:
            continue
        count = sum(int(demo.sex_age.get(sex, {}).get(group, 0)) for sex in CATALOG.sexes.order)
        result += count * fraction
    return round(result)


def _refresh_service_stats(state: GameState, demo: DemographyState) -> None:
    """Пересчитывает инвалидов, непригодных, годных к службе и возраст призыва."""

    service = CATALOG.service
    total = demo.total
    disabled = int(demo.strength.get(service.disabled_category, 0))
    retarded = int(demo.intelligence.get(service.unfit_intelligence_category, 0))
    if total > 0:
        disabled_share = max(0.0, min(1.0, disabled / total))
        retarded_share = max(0.0, min(1.0, retarded / total))
    else:
        disabled_share = retarded_share = 0.0
    unfit_share = max(
        0.0,
        min(1.0, disabled_share + retarded_share - disabled_share * retarded_share),
    )
    age = service.base_min_age + round(
        _political_rule(state, "conscription_age_delta")
    )
    age = max(service.min_age_limit, min(service.max_age_limit, age))
    eligible = _eligible_for_service_age(demo, age)
    fit_rate = max(
        0.0,
        min(1.0, 1.0 - unfit_share + _political_rule(state, "fit_share_bonus")),
    )
    fit = max(0, min(eligible, round(eligible * fit_rate)))
    demo.disabled_share = round(disabled_share, 6)
    demo.unfit_share = round(unfit_share, 6)
    demo.unfit = max(0, min(total, round(total * unfit_share)))
    demo.fit_for_service = fit
    demo.fit_share = round(fit / total, 6) if total > 0 else 0.0
    demo.conscription_age = age


def average_development(state: GameState) -> float:
    """Средний уровень развития провинций с поправкой законов."""

    provinces = [
        province
        for province in getattr(state, "provinces", [])
        if getattr(province, "is_player", False)
    ]
    if not provinces:
        value = CATALOG.demography.development_base
    else:
        value = sum(
            float(province.development) for province in provinces
        ) / len(provinces)
    return max(0.0, value + _political_rule(state, "development_bonus"))


def _development_excess(state: GameState) -> float:
    """Превышение развития провинций над базовым уровнем из JSON."""

    base = CATALOG.demography.development_base
    return max(0.0, average_development(state) - base)


def literacy_value(state: GameState) -> float:
    """Расчётная грамотность от образования, развития и проектов."""

    rules = CATALOG.education
    education = _funding_level(state, "education")
    development = _development_excess(state)
    project_bonus = projects_cfg.player_effect(state, "literacy_bonus")
    value = (
        rules.base_literacy
        + rules.literacy_per_education_level * education
        + rules.literacy_per_development * development
        + project_bonus
        + _political_rule(state, "literacy_bonus")
    )
    return max(0.0, min(rules.max_literacy, value))


def literacy_progress(state: GameState) -> float:
    """Прогресс грамотности 0..1 относительно базы и максимума из JSON."""

    rules = CATALOG.education
    span = rules.max_literacy - rules.base_literacy
    if span <= 0:
        return 0.0
    return max(0.0, min(1.0, (literacy_value(state) - rules.base_literacy) / span))


def literacy_weights(state: GameState) -> dict[str, float]:
    """Веса семи категорий грамотности с учётом прогресса образования."""

    rules = CATALOG.literacy
    progress = literacy_progress(state)
    return {
        key: max(0.0, rules.weights[key] + rules.progress_gain[key] * progress)
        for key in rules.order
    }


def literacy_counts(state: GameState, total: int) -> dict[str, int]:
    """Детерминированное распределение категорий грамотности по населению."""

    return _allocate(
        max(0, int(total)), CATALOG.literacy.order, literacy_weights(state)
    )


def rates_for(state: GameState) -> tuple[float, float]:
    """Расчётные коэффициенты рождаемости и смертности за ход."""

    rules = CATALOG.demography
    welfare = _funding_level(state, "social_welfare")
    healthcare = _funding_level(state, "healthcare")
    education = _funding_level(state, "education")
    development = _development_excess(state)
    birth_rate = max(
        rules.min_birth_rate,
        rules.base_birth_rate
        + rules.birth_rate_per_welfare_level * welfare
        + rules.birth_rate_per_education_level * education
        + rules.birth_rate_per_development * development
        + projects_cfg.player_effect(state, "birth_rate_bonus")
        + _political_rule(state, "birth_rate_bonus"),
    )
    death_rate = max(
        rules.min_death_rate,
        rules.base_death_rate
        - rules.death_rate_reduction_per_healthcare_level * healthcare
        - rules.death_rate_reduction_per_welfare_level * welfare
        - rules.death_rate_reduction_per_education_level * education
        - rules.death_rate_reduction_per_development * development
        - projects_cfg.player_effect(state, "death_rate_reduction")
        - _political_rule(state, "death_rate_reduction"),
    )
    return birth_rate, death_rate


def _manpower_growth_multiplier(state: GameState) -> float:
    """Множитель естественного прироста людских ресурсов от законов."""

    effect = _political_rule(state, "manpower_growth_percent")
    return max(0.0, 1.0 + float(effect))


def _education_metrics(
    state: GameState, sex_age: Mapping[str, Mapping[str, int]]
) -> tuple[float, int, int, float, float]:
    """Возвращает (грамотность-прирост, учащихся, спортсменов, учёба, спорт)."""

    rules = CATALOG.education
    education = _funding_level(state, "education")
    healthcare = _funding_level(state, "healthcare")
    children = sum(
        sex_age.get(sex, {}).get("children", 0) for sex in CATALOG.sexes.order
    )
    young = sum(
        sex_age.get(sex, {}).get("young", 0) for sex in CATALOG.sexes.order
    )
    total = sum(
        sum(group.values()) for group in sex_age.values()
    )
    child_share = min(
        1.0,
        rules.children_student_share
        + rules.student_share_per_education_level * education,
    )
    young_share = min(
        1.0,
        rules.young_student_share
        + rules.student_share_per_education_level * education,
    )
    students = round(children * child_share) + round(young * young_share)
    athlete_share = min(
        1.0,
        rules.athletes_base_share
        + rules.athletes_share_per_education_level * education
        + rules.athletes_share_per_healthcare_level * healthcare,
    )
    athletes = round(total * athlete_share)
    study = rules.study_base + rules.study_per_education_level * education
    sport = (
        rules.sport_base
        + rules.sport_per_education_level * education
        + rules.sport_per_healthcare_level * healthcare
    )
    return float(children), students, athletes, study, sport


def _apply_education(
    state: GameState, demo: DemographyState, *, gain_literacy: bool
) -> None:
    """Пересчитывает учащихся, спортсменов, коэффициенты и грамотность.

    Грамотность — детерминированная функция финансирования образования,
    развития провинций и завершённых проектов, поэтому пересчитывается
    сразу при изменении условий, без ожидания хода. Параметр
    ``gain_literacy`` сохранён для совместимости сигнатуры.
    """

    rules = CATALOG.education
    education = _funding_level(state, "education")
    children, students, athletes, study, sport = _education_metrics(
        state, demo.sex_age
    )
    demo.students = max(0, min(demo.total, students))
    demo.athletes = max(0, min(demo.total, athletes))
    demo.study = round(study, 4)
    demo.sport = round(sport, 4)
    demo.literacy = literacy_value(state)
    demo.literacy_levels = literacy_counts(state, demo.total)
    _refresh_service_stats(state, demo)
    _ = children, education, gain_literacy, rules


def initial_state(state: GameState) -> DemographyState:
    """Строит начальную демографию по общей численности подданных."""

    total = max(0, int(state.metrics.total_manpower))
    ages = CATALOG.age_groups
    sexes = CATALOG.sexes
    sex_totals = _allocate(total, sexes.order, sexes.shares)
    sex_age = {
        sex: _allocate(sex_totals[sex], ages.order, ages.shares)
        for sex in sexes.order
    }
    birth_rate, death_rate = rates_for(state)
    births, deaths = _projected_movement(
        total, birth_rate, death_rate, _manpower_growth_multiplier(state)
    )
    demo = DemographyState(
        sex_age=sex_age,
        intelligence=_quality_counts(CATALOG.intelligence, total),
        strength=_strength_counts(state, total),
        literacy=CATALOG.education.base_literacy,
        births=births,
        deaths=deaths,
        natural_growth=births - deaths,
        birth_rate=birth_rate,
        death_rate=death_rate,
    )
    _apply_education(state, demo, gain_literacy=False)
    return demo


def _projected_movement(
    total: int,
    birth_rate: float,
    death_rate: float,
    growth_multiplier: float = 1.0,
) -> tuple[int, int]:
    """Расчётные рождения и смерти текущего населения по его коэффициентам.

    Показатели нужны уже на старте и после смены финансирования, до первого
    хода: иначе при рождаемости выше смертности экран показывал бы нулевое
    естественное движение.
    """

    safe_total = max(0, int(total))
    base_births = round(safe_total * birth_rate)
    deaths = min(safe_total, round(safe_total * death_rate))
    natural = round((base_births - deaths) * max(0.0, float(growth_multiplier)))
    births = max(0, deaths + natural)
    return births, deaths


def _sync_movement(
    demo: DemographyState,
    total: int,
    birth_rate: float,
    death_rate: float,
    growth_multiplier: float = 1.0,
) -> None:
    """Обновляет расчётное естественное движение под текущие условия."""

    births, deaths = _projected_movement(
        total, birth_rate, death_rate, growth_multiplier
    )
    demo.births = births
    demo.deaths = deaths
    demo.natural_growth = births - deaths
    demo.birth_rate = birth_rate
    demo.death_rate = death_rate


def _sync_population(demo: DemographyState, total: int) -> None:
    """Мягко масштабирует половозрастные группы под официальную численность."""

    current = demo.total
    if current == total:
        return
    if total <= 0:
        for sex in CATALOG.sexes.order:
            for age in CATALOG.age_groups.order:
                demo.sex_age.setdefault(sex, {})[age] = 0
        return
    if current <= 0:
        ages = CATALOG.age_groups
        sexes = CATALOG.sexes
        sex_totals = _allocate(total, sexes.order, sexes.shares)
        demo.sex_age = {
            sex: _allocate(sex_totals[sex], ages.order, ages.shares)
            for sex in sexes.order
        }
        return
    sex_totals: dict[str, int] = {}
    for sex in CATALOG.sexes.order:
        sex_old_total = sum(demo.sex_age.get(sex, {}).values())
        sex_totals[sex] = round(total * sex_old_total / current)
    diff = total - sum(sex_totals.values())
    if diff:
        for sex in CATALOG.sexes.order:
            if diff == 0:
                break
            step = 1 if diff > 0 else -1
            if sex_totals[sex] + step >= 0:
                sex_totals[sex] += step
                diff -= step
    for sex in CATALOG.sexes.order:
        old_sex = demo.sex_age.get(sex, {})
        old_sum = sum(old_sex.values())
        if old_sum > 0:
            weights = {age: old_sex.get(age, 0) for age in CATALOG.age_groups.order}
        else:
            weights = CATALOG.age_groups.shares
        demo.sex_age[sex] = _allocate(
            sex_totals[sex], CATALOG.age_groups.order, weights
        )


def ensure(state: GameState) -> None:
    """Приводит демографию в состояние, совместимое с конфигом и метриками."""

    demo = getattr(state, "demography", None)
    if not isinstance(demo, DemographyState):
        demo = initial_state(state)
        state.demography = demo
        return
    # Проверяем ключи и мягко восстанавливаем отсутствующие группы.
    cleaned_sex_age: dict[str, dict[str, int]] = {}
    for sex in CATALOG.sexes.order:
        group_raw = (
            demo.sex_age.get(sex, {}) if isinstance(demo.sex_age, dict) else {}
        )
        cleaned_sex_age[sex] = {
            age: _safe_non_negative(group_raw.get(age, 0))
            for age in CATALOG.age_groups.order
        }
    demo.sex_age = cleaned_sex_age
    for rules, field_name in (
        (CATALOG.intelligence, "intelligence"),
        (CATALOG.strength, "strength"),
    ):
        current = getattr(demo, field_name)
        if not isinstance(current, dict):
            current = {}
        setattr(
            demo,
            field_name,
            {
                key: _safe_non_negative(current.get(key, 0))
                for key in rules.order
            },
        )
    levels_current = getattr(demo, "literacy_levels", None)
    if not isinstance(levels_current, dict):
        levels_current = {}
    demo.literacy_levels = {
        key: _safe_non_negative(levels_current.get(key, 0))
        for key in CATALOG.literacy.order
    }
    demo.literacy = max(
        0.0, min(CATALOG.education.max_literacy, float(demo.literacy or 0.0))
    )
    total = max(0, int(state.metrics.total_manpower))
    if demo.total <= 0 and total > 0:
        fresh = initial_state(state)
        state.demography = fresh
        return
    if demo.total != total:
        _sync_population(demo, total)
        demo.intelligence = _quality_counts(CATALOG.intelligence, total)
        demo.strength = _strength_counts(state, total)
        _apply_education(state, demo, gain_literacy=False)
    demo.literacy_levels = literacy_counts(state, total)
    demo.birth_rate, demo.death_rate = rates_for(state)
    _refresh_service_stats(state, demo)


def _safe_non_negative(value: Any) -> int:
    if isinstance(value, bool) or not isinstance(value, int) or value < 0:
        return 0
    return value


def refresh_population(state: GameState) -> None:
    """Синхронизирует демографию с текущей численностью подданных."""

    ensure(state)
    demo: DemographyState = state.demography
    total = max(0, int(state.metrics.total_manpower))
    _sync_population(demo, total)
    demo.intelligence = _quality_counts(CATALOG.intelligence, total)
    demo.strength = _strength_counts(state, total)
    _apply_education(state, demo, gain_literacy=False)
    birth_rate, death_rate = rates_for(state)
    _sync_movement(
        demo, total, birth_rate, death_rate, _manpower_growth_multiplier(state)
    )


def _apply_manpower_delta(state: GameState, delta: int) -> None:
    """Передаёт естественное движение в сословия metrics.manpower."""

    if delta == 0:
        return
    keys = list(state.metrics.manpower)
    if delta > 0:
        weights = {
            key: max(0, int(state.metrics.manpower.get(key, 0))) for key in keys
        }
        if sum(weights.values()) <= 0:
            weights = {key: (1.0 if key == "peasants" else 0.0) for key in keys}
        shares = _allocate(delta, keys, weights)
        for key, amount in shares.items():
            state.metrics.manpower[key] = (
                int(state.metrics.manpower.get(key, 0)) + amount
            )
    else:
        loss = -delta
        current = {key: max(0, int(state.metrics.manpower.get(key, 0))) for key in keys}
        total = sum(current.values())
        if total <= 0:
            return
        remove = _allocate(min(loss, total), keys, current)
        for key, amount in remove.items():
            state.metrics.manpower[key] = max(
                0, int(state.metrics.manpower.get(key, 0)) - amount
            )


def tick(state: GameState) -> list[str]:
    """Проводит демографический ход и возвращает события для доклада."""

    ensure(state)
    refresh_population(state)
    demo: DemographyState = state.demography
    ages = CATALOG.age_groups
    sexes = CATALOG.sexes

    birth_rate, death_rate = rates_for(state)
    total_before = demo.total
    births, deaths = _projected_movement(
        total_before,
        birth_rate,
        death_rate,
        _manpower_growth_multiplier(state),
    )

    # Смертность по возрастным группам пропорциональна численности и весу.
    age_totals = {
        age: sum(
            demo.sex_age.get(sex, {}).get(age, 0) for sex in sexes.order
        )
        for age in ages.order
    }
    age_weights = {
        age: age_totals[age] * ages.mortality_weights.get(age, 1.0)
        for age in ages.order
    }
    deaths_by_age = _allocate(deaths, ages.order, age_weights)
    for age, amount in deaths_by_age.items():
        _remove_age(amount, age, demo)

    # Переход между возрастами.
    for index, age in enumerate(ages.order[:-1]):
        rate = ages.transition_per_turn.get(age, 0.0)
        if rate <= 0:
            continue
        next_age = ages.order[index + 1]
        moving = min(
            age_totals_after(demo, age),
            round(age_totals_after(demo, age) * rate),
        )
        for sex in sexes.order:
            group_count = demo.sex_age[sex].get(age, 0)
            move_sex = min(group_count, moving)
            demo.sex_age[sex][age] -= move_sex
            demo.sex_age[sex][next_age] += move_sex
            moving -= move_sex
            if moving <= 0:
                break

    # Новорождённые распределяются по полу и попадают в группу детей.
    birth_by_sex = _allocate(births, sexes.order, sexes.birth_shares)
    children_age = ages.order[0]
    for sex, amount in birth_by_sex.items():
        demo.sex_age[sex][children_age] += amount

    natural = births - deaths
    demo.births = births
    demo.deaths = deaths
    demo.natural_growth = natural
    demo.birth_rate = birth_rate
    demo.death_rate = death_rate
    _apply_manpower_delta(state, natural)
    demo.intelligence = _quality_counts(CATALOG.intelligence, demo.total)
    demo.strength = _strength_counts(state, demo.total)
    _apply_education(state, demo, gain_literacy=True)

    fmt = CATALOG.formats
    events = [
        render(
            CATALOG.messages["tick"],
            births=format_value(births, fmt["people"]),
            deaths=format_value(deaths, fmt["people"]),
            natural=format_signed(natural, fmt),
        ),
        render(
            CATALOG.messages["education"],
            literacy=format_percent(demo.literacy, fmt["percent"]),
            students=format_value(demo.students, fmt["people"]),
            athletes=format_value(demo.athletes, fmt["people"]),
        ),
    ]
    if natural != 0:
        events.append(
            render(
                CATALOG.messages["growth"],
                natural=format_signed(natural, fmt),
            )
        )
    return events


def age_totals_after(demo: DemographyState, age: str) -> int:
    """Численность возрастной группы во всех полах."""

    return sum(
        demo.sex_age.get(sex, {}).get(age, 0) for sex in CATALOG.sexes.order
    )


def _remove_age(amount: int, age: str, demo: DemographyState) -> None:
    """Списывает умерших из возрастной группы пропорционально полу."""

    if amount <= 0:
        return
    counts = {
        sex: demo.sex_age.get(sex, {}).get(age, 0)
        for sex in CATALOG.sexes.order
    }
    total = sum(counts.values())
    if total <= 0:
        return
    if amount >= total:
        for sex in CATALOG.sexes.order:
            demo.sex_age[sex][age] = 0
        return
    removed = _allocate(min(amount, total), CATALOG.sexes.order, counts)
    for sex, count in removed.items():
        demo.sex_age[sex][age] = max(0, demo.sex_age[sex].get(age, 0) - count)


# ------------------------------------------------------------ форматирование


def format_value(value: int, template: str) -> str:
    """Подставляет целое число в шаблон формата."""

    formatted = f"{int(value):,}".replace(",", " ")
    return render(template, value=formatted)


def format_percent(ratio: float, template: str) -> str:
    """Переводит долю 0..1 в проценты для шаблона."""

    percent = round(float(ratio) * 100.0, 1)
    label = str(int(percent)) if abs(percent - round(percent)) < 1e-9 else f"{percent:.1f}"
    return render(template, percent=label)


def format_per_1000(rate: float, template: str) -> str:
    """Коэффициент за ход в пересчёте на 1000 человек."""

    value = round(float(rate) * 1000.0, 1)
    label = str(int(value)) if abs(value - round(value)) < 1e-9 else f"{value:.1f}"
    return render(template, value=label)


def format_signed(value: int, formats: Mapping[str, str]) -> str:
    """Естественное движение со знаком и пробелами между разрядами."""

    number_value = int(value)
    if number_value > 0:
        label = f"+{number_value:,}".replace(",", " ")
    elif number_value < 0:
        label = f"−{abs(number_value):,}".replace(",", " ")
    else:
        label = "0"
    return render(formats["signed"], value=label)
