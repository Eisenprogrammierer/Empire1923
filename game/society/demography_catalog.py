"""Примитивная демография Империи: пол, возраст, ум, сила, учёба и спорт.

Все пороги, доли, коэффициенты и тексты задаются в ``configs/demography.json``
(с упакованным снимком ``game/defaults/demography.json``). Модуль не зависит
от pygame: он только разбирает конфиг, ведёт отдельное состояние демографии
в ``GameState`` и возвращает показатели для экранов и ведомств.
"""

from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass
from typing import Any

from game.core.content import load_packaged, load_validated
from game.core.validation import (
    integer,
    mapping,
    number,
    require_keys,
    require_string_values,
    sequence,
    string_sequence,
    text,
)

DEFAULT_DEMOGRAPHY_DATA: dict[str, Any] = load_packaged("demography")

_SCREEN_KEYS = (
    "header",
    "subtitle",
    "close_label",
    "population_title",
    "intelligence_title",
    "literacy_title",
    "readiness_title",
    "strength_title",
    "summary_title",
    "total_label",
    "people_column",
    "share_column",
    "summary_population_format",
    "summary_education_format",
    "summary_dynamics_format",
    "summary_funding_format",
    "summary_service_format",
    "quality_value_format",
    "hint",
)

_TOP_KEYS = (
    "age_groups",
    "sexes",
    "intelligence",
    "strength",
    "demography",
    "education",
    "literacy",
    "service",
    "composition",
    "formats",
    "messages",
    "screen",
)


@dataclass(frozen=True)
class AgeGroupRules:
    """Возрастные группы и их доли в населении."""

    order: tuple[str, ...]
    labels: dict[str, str]
    short_labels: dict[str, str]
    min_age: dict[str, int]
    shares: dict[str, float]
    military_allowed: tuple[str, ...]
    transition_per_turn: dict[str, float]
    mortality_weights: dict[str, float]


@dataclass(frozen=True)
class SexRules:
    """Пол и распределение рождений по полу."""

    order: tuple[str, ...]
    labels: dict[str, str]
    shares: dict[str, float]
    birth_shares: dict[str, float]


@dataclass(frozen=True)
class GaussianRules:
    """Пороговое гауссово распределение способностей."""

    mean: float
    sigma: float
    thresholds: tuple[float, ...]


@dataclass(frozen=True)
class QualityRules:
    """Категории способности (ум или сила) с множителями."""

    order: tuple[str, ...]
    labels: dict[str, str]
    descriptions: dict[str, str]
    gaussian: GaussianRules
    multipliers: dict[str, float]


@dataclass(frozen=True)
class DemographicRules:
    """Рождаемость, смертность и их связь с финансированием ведомств."""

    base_birth_rate: float
    base_death_rate: float
    birth_rate_per_welfare_level: float
    birth_rate_per_education_level: float
    birth_rate_per_development: float
    death_rate_reduction_per_healthcare_level: float
    death_rate_reduction_per_welfare_level: float
    death_rate_reduction_per_education_level: float
    death_rate_reduction_per_development: float
    development_base: float
    min_birth_rate: float
    min_death_rate: float


@dataclass(frozen=True)
class EducationRules:
    """Грамотность, учащиеся, спортсмены и коэффициенты учёбы/спорта."""

    base_literacy: float
    max_literacy: float
    literacy_gain_base: float
    literacy_gain_per_level: float
    literacy_per_education_level: float
    literacy_per_development: float
    children_student_share: float
    young_student_share: float
    student_share_per_education_level: float
    study_base: float
    study_per_education_level: float
    athletes_base_share: float
    athletes_share_per_education_level: float
    athletes_share_per_healthcare_level: float
    sport_base: float
    sport_per_education_level: float
    sport_per_healthcare_level: float


@dataclass(frozen=True)
class LiteracyRules:
    """Семикатегорийная грамотность: веса и сдвиг с ростом образования."""

    order: tuple[str, ...]
    labels: dict[str, str]
    descriptions: dict[str, str]
    weights: dict[str, float]
    progress_gain: dict[str, float]


@dataclass(frozen=True)
class ServiceRules:
    """Базовые требования призыва и категории непригодности из JSON."""

    base_min_age: int
    min_age_limit: int
    max_age_limit: int
    disabled_category: str
    unfit_intelligence_category: str


@dataclass(frozen=True)
class CompositionRules:
    """Пресеты долей пола и возраста для конструктора подразделений."""

    age_order: tuple[str, ...]
    sex_order: tuple[str, ...]
    step: int
    step_min: int
    step_max: int
    sex_presets: tuple[dict[str, int], ...]
    age_presets: tuple[dict[str, int], ...]


@dataclass(frozen=True)
class DemographyCatalog:
    """Разобранный и проверенный конфиг демографии."""

    age_groups: AgeGroupRules
    sexes: SexRules
    intelligence: QualityRules
    strength: QualityRules
    demography: DemographicRules
    education: EducationRules
    literacy: LiteracyRules
    service: ServiceRules
    composition: CompositionRules
    formats: dict[str, str]
    messages: dict[str, str]
    screen: dict[str, str]


def _parse_distribution(values: Any, order: Sequence[str], where: str) -> dict[str, float]:
    """Разбирает доли по ключам и проверяет, что сумма равна единице."""

    data = mapping(values, where)
    if set(data) != set(order):
        missing = sorted(set(order) - set(data))
        extra = sorted(set(data) - set(order))
        detail = ", ".join(missing + extra)
        raise ValueError(f"{where}: ключи должны совпадать с order ({detail})")
    result = {
        key: number(data[key], f"{where}.{key}", minimum=0.0) for key in order
    }
    total = sum(result.values())
    if abs(total - 1.0) > 1e-6:
        raise ValueError(f"{where}: сумма долей должна быть 1.0, а не {total}")
    return result


def _parse_quality(raw: Any, where: str) -> QualityRules:
    data = mapping(raw, where)
    order = tuple(string_sequence(data.get("order"), f"{where}.order"))
    if len(order) != len(set(order)):
        raise ValueError(f"{where}.order: категории повторяются")
    labels = mapping(data.get("labels"), f"{where}.labels")
    descriptions = mapping(data.get("descriptions"), f"{where}.descriptions")
    multipliers = mapping(data.get("multipliers"), f"{where}.multipliers")
    for section, name in (
        (labels, "labels"),
        (descriptions, "descriptions"),
        (multipliers, "multipliers"),
    ):
        if set(section) != set(order):
            raise ValueError(f"{where}.{name}: ключи должны совпадать с order")
    require_string_values(labels, f"{where}.labels")
    require_string_values(descriptions, f"{where}.descriptions")
    gaussian_raw = mapping(data.get("gaussian"), f"{where}.gaussian")
    require_keys(gaussian_raw, ("mean", "sigma", "thresholds"), f"{where}.gaussian")
    mean = number(gaussian_raw["mean"], f"{where}.gaussian.mean")
    sigma = number(gaussian_raw["sigma"], f"{where}.gaussian.sigma", minimum=0.0001)
    raw_thresholds = sequence(
        gaussian_raw["thresholds"], f"{where}.gaussian.thresholds"
    )
    if len(raw_thresholds) != len(order) - 1:
        raise ValueError(
            f"{where}.gaussian.thresholds: нужно {len(order) - 1} порогов"
        )
    thresholds = tuple(
        number(item, f"{where}.gaussian.thresholds[{index}]")
        for index, item in enumerate(raw_thresholds)
    )
    if list(thresholds) != sorted(thresholds):
        raise ValueError(f"{where}.gaussian.thresholds: пороги должны возрастать")
    return QualityRules(
        order=order,
        labels={key: str(labels[key]) for key in order},
        descriptions={key: str(descriptions[key]) for key in order},
        gaussian=GaussianRules(mean=mean, sigma=sigma, thresholds=thresholds),
        multipliers={
            key: number(
                multipliers[key],
                f"{where}.multipliers.{key}",
                minimum=0.01,
            )
            for key in order
        },
    )


def _parse_literacy(raw: Any, where: str) -> LiteracyRules:
    """Проверяет категории грамотности, базовые веса и сдвиг прогресса."""

    data = mapping(raw, where)
    keys = ("order", "labels", "descriptions", "weights", "progress_gain")
    require_keys(data, keys, where)
    unknown = sorted(set(data) - set(keys))
    if unknown:
        raise ValueError(f"{where}: неизвестные поля {', '.join(unknown)}")
    order = tuple(string_sequence(data["order"], f"{where}.order"))
    if not order or len(order) != len(set(order)):
        raise ValueError(f"{where}.order: категории повторяются или пусты")
    labels = mapping(data["labels"], f"{where}.labels")
    descriptions = mapping(data["descriptions"], f"{where}.descriptions")
    weights_raw = mapping(data["weights"], f"{where}.weights")
    gains_raw = mapping(data["progress_gain"], f"{where}.progress_gain")
    for section, name in (
        (labels, "labels"),
        (descriptions, "descriptions"),
        (weights_raw, "weights"),
        (gains_raw, "progress_gain"),
    ):
        if set(section) != set(order):
            raise ValueError(f"{where}.{name}: ключи должны совпадать с order")
    require_string_values(labels, f"{where}.labels")
    require_string_values(descriptions, f"{where}.descriptions")
    weights = {
        key: number(weights_raw[key], f"{where}.weights.{key}", minimum=0.0)
        for key in order
    }
    total = sum(weights.values())
    if abs(total - 1.0) > 1e-6:
        raise ValueError(
            f"{where}.weights: сумма весов должна быть 1.0, а не {total}"
        )
    gains = {
        key: number(gains_raw[key], f"{where}.progress_gain.{key}")
        for key in order
    }
    for key in order:
        if weights[key] + gains[key] < -1e-9:
            raise ValueError(
                f"{where}.progress_gain.{key}: вес категории станет "
                "отрицательным"
            )
    if not any(value != 0 for value in gains.values()):
        raise ValueError(f"{where}.progress_gain: нужен хотя бы один сдвиг")
    return LiteracyRules(
        order=order,
        labels={key: str(labels[key]) for key in order},
        descriptions={key: str(descriptions[key]) for key in order},
        weights=weights,
        progress_gain=gains,
    )


def _parse_config(data: dict[str, Any]) -> DemographyCatalog:
    """Строго проверяет JSON демографии."""

    mapping(data, "demography")
    require_keys(data, _TOP_KEYS, "demography")
    unknown = sorted(set(data) - set(_TOP_KEYS))
    if unknown:
        raise ValueError(f"demography: неизвестные поля {', '.join(unknown)}")

    ages_raw = mapping(data["age_groups"], "demography: age_groups")
    age_order = tuple(
        string_sequence(ages_raw.get("order"), "demography: age_groups.order")
    )
    if len(age_order) != len(set(age_order)) or not age_order:
        raise ValueError("demography: age_groups.order: группы повторяются")
    labels = mapping(ages_raw.get("labels"), "demography: age_groups.labels")
    short_labels = mapping(
        ages_raw.get("short_labels"), "demography: age_groups.short_labels"
    )
    min_age = mapping(ages_raw.get("min_age"), "demography: age_groups.min_age")
    transition = mapping(
        ages_raw.get("transition_per_turn"),
        "demography: age_groups.transition_per_turn",
    )
    mortality = mapping(
        ages_raw.get("mortality_weights"),
        "demography: age_groups.mortality_weights",
    )
    for section, name in (
        (labels, "labels"),
        (short_labels, "short_labels"),
        (min_age, "min_age"),
        (mortality, "mortality_weights"),
    ):
        if set(section) != set(age_order):
            raise ValueError(
                f"demography: age_groups.{name}: ключи должны совпадать с order"
            )
    require_string_values(labels, "demography: age_groups.labels")
    require_string_values(short_labels, "demography: age_groups.short_labels")
    age_shares = _parse_distribution(
        ages_raw.get("shares"), age_order, "demography: age_groups.shares"
    )
    military_allowed = tuple(
        string_sequence(
            ages_raw.get("military_allowed"),
            "demography: age_groups.military_allowed",
        )
    )
    for key in military_allowed:
        if key not in age_order:
            raise ValueError(
                f"demography: age_groups.military_allowed: неизвестная группа «{key}»"
            )
    if "children" in military_allowed:
        raise ValueError("demography: дети не могут служить в армии")
    if set(transition) - set(age_order) - {age_order[-1]}:
        raise ValueError(
            "demography: age_groups.transition_per_turn: неизвестная группа"
        )
    # Последняя группа не переходит дальше; допускаем отсутствие её ключа.
    for key in age_order[:-1]:
        if key not in transition:
            raise ValueError(
                f"demography: age_groups.transition_per_turn: нет группы «{key}»"
            )
    ages = AgeGroupRules(
        order=age_order,
        labels={key: str(labels[key]) for key in age_order},
        short_labels={key: str(short_labels[key]) for key in age_order},
        min_age={
            key: integer(
                min_age[key], f"demography: age_groups.min_age.{key}", minimum=0
            )
            for key in age_order
        },
        shares=age_shares,
        military_allowed=military_allowed,
        transition_per_turn={
            key: number(
                transition[key],
                f"demography: age_groups.transition_per_turn.{key}",
                minimum=0.0,
                maximum=1.0,
            )
            for key in age_order
            if key in transition
        },
        mortality_weights={
            key: number(
                mortality[key],
                f"demography: age_groups.mortality_weights.{key}",
                minimum=0.0,
            )
            for key in age_order
        },
    )

    sexes_raw = mapping(data["sexes"], "demography: sexes")
    sex_order = tuple(
        string_sequence(sexes_raw.get("order"), "demography: sexes.order")
    )
    if "male" not in sex_order or len(sex_order) != len(set(sex_order)):
        raise ValueError("demography: sexes.order: нужны male и female без повторов")
    sex_labels = mapping(sexes_raw.get("labels"), "demography: sexes.labels")
    if set(sex_labels) != set(sex_order):
        raise ValueError("demography: sexes.labels: ключи должны совпадать с order")
    require_string_values(sex_labels, "demography: sexes.labels")
    sexes = SexRules(
        order=sex_order,
        labels={key: str(sex_labels[key]) for key in sex_order},
        shares=_parse_distribution(
            sexes_raw.get("shares"), sex_order, "demography: sexes.shares"
        ),
        birth_shares=_parse_distribution(
            sexes_raw.get("birth_shares"),
            sex_order,
            "demography: sexes.birth_shares",
        ),
    )

    demo_raw = mapping(data["demography"], "demography: demography")
    demo_keys = (
        "base_birth_rate",
        "base_death_rate",
        "birth_rate_per_welfare_level",
        "birth_rate_per_education_level",
        "birth_rate_per_development",
        "death_rate_reduction_per_healthcare_level",
        "death_rate_reduction_per_welfare_level",
        "death_rate_reduction_per_education_level",
        "death_rate_reduction_per_development",
        "development_base",
        "min_birth_rate",
        "min_death_rate",
    )
    require_keys(demo_raw, demo_keys, "demography: demography")
    unknown_demo = sorted(set(demo_raw) - set(demo_keys))
    if unknown_demo:
        raise ValueError(
            "demography: demography: неизвестные поля "
            + ", ".join(unknown_demo)
        )
    rules_map = {
        key: number(
            demo_raw[key],
            f"demography: demography.{key}",
            minimum=0.0,
        )
        for key in demo_keys
    }
    demo = DemographicRules(
        base_birth_rate=rules_map["base_birth_rate"],
        base_death_rate=rules_map["base_death_rate"],
        birth_rate_per_welfare_level=rules_map["birth_rate_per_welfare_level"],
        birth_rate_per_education_level=rules_map[
            "birth_rate_per_education_level"
        ],
        birth_rate_per_development=rules_map["birth_rate_per_development"],
        death_rate_reduction_per_healthcare_level=rules_map[
            "death_rate_reduction_per_healthcare_level"
        ],
        death_rate_reduction_per_welfare_level=rules_map[
            "death_rate_reduction_per_welfare_level"
        ],
        death_rate_reduction_per_education_level=rules_map[
            "death_rate_reduction_per_education_level"
        ],
        death_rate_reduction_per_development=rules_map[
            "death_rate_reduction_per_development"
        ],
        development_base=rules_map["development_base"],
        min_birth_rate=rules_map["min_birth_rate"],
        min_death_rate=rules_map["min_death_rate"],
    )
    if (
        demo.death_rate_reduction_per_healthcare_level
        + demo.death_rate_reduction_per_welfare_level
        > demo.base_death_rate
        and demo.min_death_rate <= 0
    ):
        raise ValueError("demography: смертность не может стать отрицательной")

    edu_raw = mapping(data["education"], "demography: education")
    edu_keys = (
        "base_literacy",
        "max_literacy",
        "literacy_gain_base",
        "literacy_gain_per_level",
        "literacy_per_education_level",
        "literacy_per_development",
        "children_student_share",
        "young_student_share",
        "student_share_per_education_level",
        "study_base",
        "study_per_education_level",
        "athletes_base_share",
        "athletes_share_per_education_level",
        "athletes_share_per_healthcare_level",
        "sport_base",
        "sport_per_education_level",
        "sport_per_healthcare_level",
    )
    require_keys(edu_raw, edu_keys, "demography: education")
    edu_values = {
        key: number(
            edu_raw[key],
            f"demography: education.{key}",
            minimum=0.0,
        )
        for key in edu_keys
    }
    for key in (
        "base_literacy",
        "max_literacy",
        "literacy_per_education_level",
        "literacy_per_development",
        "children_student_share",
        "young_student_share",
        "student_share_per_education_level",
        "athletes_base_share",
        "athletes_share_per_education_level",
        "athletes_share_per_healthcare_level",
    ):
        if edu_values[key] > 1.0:
            raise ValueError(f"demography: education.{key} не может быть больше 1")
    if edu_values["base_literacy"] > edu_values["max_literacy"]:
        raise ValueError(
            "demography: education.base_literacy не может превышать max_literacy"
        )
    education = EducationRules(**edu_values)
    literacy = _parse_literacy(data["literacy"], "demography: literacy")

    comp_raw = mapping(data["composition"], "demography: composition")
    require_keys(
        comp_raw,
        ("age_order", "sex_order", "step", "step_min", "step_max", "presets"),
        "demography: composition",
    )
    unknown_comp = sorted(
        set(comp_raw)
        - {"age_order", "sex_order", "step", "step_min", "step_max", "presets"}
    )
    if unknown_comp:
        raise ValueError(
            "demography: composition: неизвестные поля "
            + ", ".join(unknown_comp)
        )
    comp_step_min = integer(
        comp_raw["step_min"], "demography: composition.step_min", minimum=1
    )
    comp_step_max = integer(
        comp_raw["step_max"],
        "demography: composition.step_max",
        minimum=comp_step_min,
        maximum=100,
    )
    comp_step = integer(
        comp_raw["step"],
        "demography: composition.step",
        minimum=comp_step_min,
        maximum=comp_step_max,
    )
    comp_age_order = tuple(
        string_sequence(comp_raw["age_order"], "demography: composition.age_order")
    )
    comp_sex_order = tuple(
        string_sequence(comp_raw["sex_order"], "demography: composition.sex_order")
    )
    if set(comp_age_order) - set(age_order) or set(comp_age_order) & {"children"}:
        raise ValueError("demography: composition.age_order: недопустимые возрасты")
    if set(comp_sex_order) - set(sex_order):
        raise ValueError("demography: composition.sex_order: недопустимые полы")
    if "children" in comp_age_order or not comp_age_order:
        raise ValueError("demography: composition.age_order: дети не служат")
    presets_raw = mapping(comp_raw["presets"], "demography: composition.presets")
    require_keys(presets_raw, ("sex", "age"), "demography: composition.presets")

    def _presets(
        raw: Any, order: tuple[str, ...], where: str
    ) -> tuple[dict[str, int], ...]:
        items = sequence(raw, where)
        result: list[dict[str, int]] = []
        for index, item in enumerate(items):
            data_item = mapping(item, f"{where}[{index}]")
            if set(data_item) != set(order):
                raise ValueError(
                    f"{where}[{index}]: ключи должны совпадать с {order}"
                )
            values = {
                key: integer(
                    data_item[key], f"{where}[{index}].{key}", minimum=0, maximum=100
                )
                for key in order
            }
            if sum(values.values()) != 100:
                raise ValueError(f"{where}[{index}]: сумма долей должна быть 100")
            result.append(values)
        if not result:
            raise ValueError(f"{where}: нужен хотя бы один пресет")
        return tuple(result)

    composition = CompositionRules(
        age_order=comp_age_order,
        sex_order=comp_sex_order,
        step=comp_step,
        step_min=comp_step_min,
        step_max=comp_step_max,
        sex_presets=_presets(
            presets_raw["sex"],
            comp_sex_order,
            "demography: composition.presets.sex",
        ),
        age_presets=_presets(
            presets_raw["age"],
            comp_age_order,
            "demography: composition.presets.age",
        ),
    )

    strength_rules = _parse_quality(data["strength"], "demography: strength")
    service_raw = mapping(data["service"], "demography: service")
    service_keys = (
        "base_min_age",
        "min_age_limit",
        "max_age_limit",
        "disabled_category",
        "unfit_intelligence_category",
    )
    require_keys(service_raw, service_keys, "demography: service")
    unknown_service = sorted(set(service_raw) - set(service_keys))
    if unknown_service:
        raise ValueError(
            "demography: service: неизвестные поля "
            + ", ".join(unknown_service)
        )
    service_min = integer(
        service_raw["min_age_limit"],
        "demography: service.min_age_limit",
        minimum=0,
        maximum=100,
    )
    service_max = integer(
        service_raw["max_age_limit"],
        "demography: service.max_age_limit",
        minimum=service_min,
        maximum=120,
    )
    service_base = integer(
        service_raw["base_min_age"],
        "demography: service.base_min_age",
        minimum=service_min,
        maximum=service_max,
    )
    disabled_category = text(
        service_raw["disabled_category"],
        "demography: service.disabled_category",
    )
    if disabled_category not in strength_rules.order:
        raise ValueError(
            "demography: service.disabled_category: неизвестная категория "
            f"«{disabled_category}»"
        )
    unfit_category = text(
        service_raw["unfit_intelligence_category"],
        "demography: service.unfit_intelligence_category",
    )
    intelligence_rules = _parse_quality(
        data["intelligence"], "demography: intelligence"
    )
    if unfit_category not in intelligence_rules.order:
        raise ValueError(
            "demography: service.unfit_intelligence_category: неизвестная "
            f"категория «{unfit_category}»"
        )
    service = ServiceRules(
        base_min_age=service_base,
        min_age_limit=service_min,
        max_age_limit=service_max,
        disabled_category=disabled_category,
        unfit_intelligence_category=unfit_category,
    )

    formats_raw = mapping(data["formats"], "demography: formats")
    require_keys(
        formats_raw,
        ("people", "percent", "per_1000", "signed", "progress"),
        "demography: formats",
    )
    require_string_values(formats_raw, "demography: formats")
    messages_raw = mapping(data["messages"], "demography: messages")
    require_keys(
        messages_raw, ("tick", "education", "growth"), "demography: messages"
    )
    require_string_values(messages_raw, "demography: messages")
    screen_raw = mapping(data["screen"], "demography: screen")
    require_keys(screen_raw, _SCREEN_KEYS, "demography: screen")
    unknown_screen = sorted(set(screen_raw) - set(_SCREEN_KEYS))
    if unknown_screen:
        raise ValueError(
            "demography: screen: неизвестные поля "
            + ", ".join(unknown_screen)
        )
    require_string_values(screen_raw, "demography: screen")
    return DemographyCatalog(
        age_groups=ages,
        sexes=sexes,
        intelligence=intelligence_rules,
        strength=strength_rules,
        demography=demo,
        education=education,
        literacy=literacy,
        service=service,
        composition=composition,
        formats={str(k): str(v) for k, v in formats_raw.items()},
        messages={str(k): str(v) for k, v in messages_raw.items()},
        screen={str(k): str(v) for k, v in screen_raw.items()},
    )


CATALOG: DemographyCatalog = load_validated(
    "demography",
    DEFAULT_DEMOGRAPHY_DATA,
    _parse_config,
    fallback_note="Используются встроенные сведения о демографии.",
)
