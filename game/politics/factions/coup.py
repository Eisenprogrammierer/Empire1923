"""Переворот фракций: вероятность, детерминированный бросок и состояние.

Формула вероятности берёт параметры из ``politics.json → coup.probability``:
недовольство фракции, нормированное финансирование ведомства
``funding_key`` в диапазоне ``funding_min..funding_max`` и взвешенную
поддержку слоёв по ``other_support_weights``. Результат ограничивается
``min..max``. Бросок вычисляется детерминированно из хода и фракции и
сохраняется вместе с попыткой, чтобы загрузка сейва не меняла исход.

Модуль не зависит от pygame и от ``game.politics.actions``.
"""

from __future__ import annotations

import hashlib
from collections.abc import Mapping
from dataclasses import dataclass
from typing import Any

from game.core.validation import (
    boolean,
    integer,
    mapping,
    number,
    require_keys,
    text,
)
from game.politics.factions.catalog import (
    _OUTCOME_RULE_KEYS,
    CoupProbabilityRules,
    CoupRules,
    FactionRules,
)

_ATTEMPT_KEYS = ("faction", "turn", "chance", "roll", "success")
_COUP_STATE_KEYS = ("attempted_factions", "last_attempt", "rule_effects")
_ROLL_MODULUS = 1_000_000


@dataclass(frozen=True)
class CoupAttempt:
    """Сохранённая попытка переворота: фракция, шанс, бросок и исход."""

    faction: str
    turn: int
    chance: float
    roll: float
    success: bool


def coup_threshold(rules: CoupRules) -> float:
    """Порог недовольства, при котором начинается переворот."""

    return float(rules.extreme_discontent) + float(rules.trigger_margin)


def _fraction(value: float, minimum: float, maximum: float) -> float:
    """Нормирует величину в диапазоне ``minimum..maximum`` к ``0..1``."""

    span = float(maximum) - float(minimum)
    if span <= 0:
        return 0.0
    return max(0.0, min(1.0, (float(value) - float(minimum)) / span))


def clamp_probability(
    value: float, rules: CoupProbabilityRules
) -> float:
    """Ограничивает вероятность диапазоном ``min..max`` из JSON."""

    return round(max(rules.min, min(rules.max, float(value))), 6)


def coup_probability(
    rules: CoupRules,
    factions: FactionRules,
    support_rules: Any,
    *,
    discontent: float,
    funding_level: object,
    support_people: Mapping[str, float],
) -> float:
    """Вероятность успеха переворота по формуле из ``politics.json``."""

    probability = rules.probability
    discontent_share = _fraction(
        discontent,
        factions.discontent_min,
        factions.discontent_max,
    )
    if isinstance(funding_level, bool) or not isinstance(
        funding_level, (int, float)
    ):
        funding_value = float(probability.funding_min)
    else:
        funding_value = float(funding_level)
    funding_share = _fraction(
        funding_value,
        probability.funding_min,
        probability.funding_max,
    )
    weighted_support = 0.0
    for key, weight in rules.other_support_weights.items():
        support = float(support_people.get(key, support_rules.min))
        weighted_support += float(weight) * _fraction(
            support, support_rules.min, support_rules.max
        )
    raw = (
        probability.base
        + probability.discontent_weight * discontent_share
        + probability.funding_weight * funding_share
        + probability.other_support_weight * weighted_support
    )
    return clamp_probability(raw, probability)


def coup_roll(faction: str, turn: int) -> float:
    """Детерминированный бросок ``0..0.999999`` из фракции и хода."""

    payload = f"coup:{faction}:{int(turn)}".encode()
    digest = hashlib.sha256(payload).digest()
    return (
        int.from_bytes(digest[:8], "big") % _ROLL_MODULUS
    ) / _ROLL_MODULUS


def serialize_coup_state(
    attempted_factions: list[str],
    last_attempt: CoupAttempt | None,
    rule_effects: Mapping[str, float],
) -> dict[str, object]:
    """Собирает раздел ``coup`` для JSON-сохранения."""

    attempt: dict[str, object] | None
    if last_attempt is None:
        attempt = None
    else:
        attempt = {
            "faction": last_attempt.faction,
            "turn": int(last_attempt.turn),
            "chance": round(float(last_attempt.chance), 6),
            "roll": round(float(last_attempt.roll), 6),
            "success": bool(last_attempt.success),
        }
    return {
        "attempted_factions": list(attempted_factions),
        "last_attempt": attempt,
        "rule_effects": {
            key: round(float(value), 6)
            for key, value in sorted(rule_effects.items())
        },
    }


def _parse_attempt(
    raw: object,
    where: str,
    rules: CoupRules,
    factions: FactionRules,
    current_turn: int | None = None,
) -> CoupAttempt:
    data = mapping(raw, where)
    require_keys(data, _ATTEMPT_KEYS, where)
    unknown = sorted(set(data) - set(_ATTEMPT_KEYS))
    if unknown:
        raise ValueError(
            f"{where}: неизвестные поля {', '.join(unknown)}"
        )
    faction = text(data["faction"], f"{where}.faction")
    if faction not in factions.factions:
        raise ValueError(
            f"{where}.faction: неизвестная фракция «{faction}»"
        )
    turn = integer(data["turn"], f"{where}.turn", minimum=1)
    if current_turn is not None and turn > current_turn:
        raise ValueError(
            f"{where}.turn: ход {turn} позже текущего хода {current_turn}"
        )
    probability = rules.probability
    chance = number(
        data["chance"],
        f"{where}.chance",
        minimum=probability.min,
        maximum=probability.max,
    )
    roll = number(
        data["roll"], f"{where}.roll", minimum=0.0, maximum=1.0
    )
    if roll >= 1.0:
        raise ValueError(f"{where}.roll: должен быть меньше 1")
    expected_roll = coup_roll(faction, turn)
    if abs(roll - expected_roll) > 1e-6:
        raise ValueError(
            f"{where}.roll: не совпадает с детерминированным броском"
        )
    success = boolean(data["success"], f"{where}.success")
    if success != (roll < chance):
        raise ValueError(
            f"{where}.success: исход не соответствует броску и шансу"
        )
    return CoupAttempt(
        faction=faction,
        turn=turn,
        chance=chance,
        roll=roll,
        success=success,
    )


def validate_coup_state(
    raw: object,
    rules: CoupRules,
    factions: FactionRules,
    current_turn: int | None = None,
) -> tuple[list[str], CoupAttempt | None, dict[str, float]]:
    """Строго проверяет раздел ``coup`` из сохранения."""

    where = "состояние: coup"
    data = mapping(raw, where)
    if set(data) != set(_COUP_STATE_KEYS):
        raise ValueError(
            f"{where}: должны быть только поля "
            f"{', '.join(_COUP_STATE_KEYS)}"
        )

    raw_attempted = data["attempted_factions"]
    if not isinstance(raw_attempted, list) or not all(
        isinstance(item, str) for item in raw_attempted
    ):
        raise ValueError(
            f"{where}.attempted_factions: должно быть списком строк"
        )
    if len(raw_attempted) != len(set(raw_attempted)):
        raise ValueError(
            f"{where}.attempted_factions: ключи фракций повторяются"
        )
    attempted: list[str] = []
    for key in raw_attempted:
        if key not in factions.factions:
            raise ValueError(
                f"{where}.attempted_factions: неизвестная фракция «{key}»"
            )
        attempted.append(key)

    raw_attempt = data["last_attempt"]
    if raw_attempt is None:
        last_attempt = None
    else:
        last_attempt = _parse_attempt(
            raw_attempt,
            f"{where}.last_attempt",
            rules,
            factions,
            current_turn,
        )

    raw_rules = mapping(
        data["rule_effects"], f"{where}.rule_effects", non_empty=False
    )
    rule_effects: dict[str, float] = {}
    for key, value in raw_rules.items():
        name = text(key, f"{where}.rule_effects: ключ")
        if name not in _OUTCOME_RULE_KEYS:
            raise ValueError(
                f"{where}.rule_effects.{name}: неизвестное правило"
            )
        rule_effects[name] = round(
            number(value, f"{where}.rule_effects.{name}"), 6
        )
    if last_attempt is None and (attempted or rule_effects):
        raise ValueError(
            f"{where}: при наличии попыток last_attempt обязателен"
        )
    return attempted, last_attempt, rule_effects
