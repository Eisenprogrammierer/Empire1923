"""Модель последствий законов: разовые эффекты и сила действия во времени.

Однократные последствия принятия и отмены описываются ``OneTimeEffects``
(деньги, мана, людские ресурсы, поддержка, недовольство, стабильность).
Постоянные эффекты закона умножаются на коэффициент ``EffectStrength``:
``constant`` — всегда 1.0, ``decaying`` — убывает на ``step`` за ход до
``floor``, ``growing`` — растёт на ``step`` за ход до ``cap``. Модуль не
зависит от pygame.
"""

from __future__ import annotations

from collections.abc import Mapping, Sequence
from dataclasses import dataclass, field
from typing import Any

import game.politics.actions as politics_cfg
from game.core.validation import integer, mapping, number, require_keys, text
from game.world import rules as world_rules

ONE_TIME_KEYS = frozenset(
    {
        "money",
        "mana",
        "manpower",
        "support_people",
        "support_institutions",
        "discontent",
        "stability",
    }
)
STRENGTH_KEYS = ("mode", "initial", "step", "floor", "cap")
STRENGTH_MODES = ("constant", "decaying", "growing")
MONEY_BOUNDS = (-5000.0, 5000.0)
MANA_BOUNDS = (-500.0, 500.0)
STABILITY_BOUNDS = (-50.0, 50.0)
SUPPORT_BOUNDS = (-100.0, 100.0)
MANPOWER_BOUNDS = (-100000, 100000)
INITIAL_BOUNDS = (0.0, 2.0)
STEP_BOUNDS = (-0.5, 0.5)
FLOOR_BOUNDS = (0.0, 2.0)
CAP_BOUNDS = (0.0, 3.0)


@dataclass(frozen=True)
class OneTimeEffects:
    """Однократные последствия принятия или отмены закона."""

    money: float = 0.0
    mana: float = 0.0
    manpower: dict[str, int] = field(default_factory=dict)
    support_people: dict[str, float] = field(default_factory=dict)
    support_institutions: dict[str, float] = field(default_factory=dict)
    discontent: dict[str, float] = field(default_factory=dict)
    stability: float = 0.0

    def is_empty(self) -> bool:
        """Нет ли ни одного ненулевого разового эффекта."""

        return not (
            self.money
            or self.mana
            or self.stability
            or self.manpower
            or self.support_people
            or self.support_institutions
            or self.discontent
        )

    def to_dict(self) -> dict[str, object]:
        """Представление разовых эффектов в форме JSON."""

        return {
            "money": round(float(self.money), 6),
            "mana": round(float(self.mana), 6),
            "manpower": {key: int(value) for key, value in self.manpower.items()},
            "support_people": {
                key: round(float(value), 6)
                for key, value in self.support_people.items()
            },
            "support_institutions": {
                key: round(float(value), 6)
                for key, value in self.support_institutions.items()
            },
            "discontent": {
                key: round(float(value), 6)
                for key, value in self.discontent.items()
            },
            "stability": round(float(self.stability), 6),
        }


@dataclass(frozen=True)
class EffectStrength:
    """Режим силы постоянных эффектов закона по ходам действия."""

    mode: str
    initial: float = 1.0
    step: float = 0.0
    floor: float = 1.0
    cap: float = 1.0

    def is_constant(self) -> bool:
        """Всегда ли множитель равен единице."""

        return self.mode == "constant"

    def multiplier(self, turns_active: int) -> float:
        """Множитель эффекта на ходе действия ``turns_active`` (с 1)."""

        if (
            isinstance(turns_active, bool)
            or not isinstance(turns_active, int)
            or turns_active < 1
        ):
            raise ValueError("число ходов действия должно быть целым ≥ 1")
        if self.mode == "constant":
            return 1.0
        raw = self.initial + self.step * (turns_active - 1)
        return max(self.floor, min(self.cap, raw))

    def to_dict(self) -> dict[str, object]:
        """Представление режима силы в форме JSON."""

        return {
            "mode": self.mode,
            "initial": round(float(self.initial), 6),
            "step": round(float(self.step), 6),
            "floor": round(float(self.floor), 6),
            "cap": round(float(self.cap), 6),
        }


def _reject_unknown(
    data: Mapping[str, Any], allowed: frozenset[str] | set[str], where: str
) -> None:
    unknown = sorted(set(data) - set(allowed))
    if unknown:
        raise ValueError(f"{where}: неизвестные поля {', '.join(unknown)}")


def _parse_number_map(
    raw: Any,
    where: str,
    allowed: Sequence[str],
    *,
    minimum: float,
    maximum: float,
) -> dict[str, float]:
    data = mapping(raw, where, non_empty=False)
    allowed_set = set(allowed)
    unknown = sorted(set(data) - allowed_set)
    if unknown:
        raise ValueError(f"{where}: неизвестные ключи {', '.join(unknown)}")
    result: dict[str, float] = {}
    for key, value in data.items():
        result[str(key)] = number(
            value,
            f"{where}.{key}",
            minimum=minimum,
            maximum=maximum,
        )
    return result


def _parse_manpower_map(raw: Any, where: str) -> dict[str, int]:
    data = mapping(raw, where, non_empty=False)
    allowed = set(world_rules.MANPOWER_ORDER)
    unknown = sorted(set(data) - allowed)
    if unknown:
        raise ValueError(f"{where}: неизвестные сословия {', '.join(unknown)}")
    minimum, maximum = MANPOWER_BOUNDS
    result: dict[str, int] = {}
    for key, value in data.items():
        result[str(key)] = integer(
            value,
            f"{where}.{key}",
            minimum=minimum,
            maximum=maximum,
        )
    return result


def parse_one_time_effects(raw: Any, where: str) -> OneTimeEffects:
    """Строго разбирает блок ``on_enact`` или ``on_repeal``."""

    data = mapping(raw, where, non_empty=False)
    _reject_unknown(data, ONE_TIME_KEYS, where)
    support = politics_cfg.CATALOG.support
    factions = politics_cfg.CATALOG.factions
    money_min, money_max = MONEY_BOUNDS
    mana_min, mana_max = MANA_BOUNDS
    stability_min, stability_max = STABILITY_BOUNDS
    support_min, support_max = SUPPORT_BOUNDS
    return OneTimeEffects(
        money=number(
            data.get("money", 0.0),
            f"{where}.money",
            minimum=money_min,
            maximum=money_max,
        ),
        mana=number(
            data.get("mana", 0.0),
            f"{where}.mana",
            minimum=mana_min,
            maximum=mana_max,
        ),
        manpower=(
            _parse_manpower_map(data["manpower"], f"{where}.manpower")
            if "manpower" in data
            else {}
        ),
        support_people=(
            _parse_number_map(
                data["support_people"],
                f"{where}.support_people",
                support.people_order,
                minimum=support_min,
                maximum=support_max,
            )
            if "support_people" in data
            else {}
        ),
        support_institutions=(
            _parse_number_map(
                data["support_institutions"],
                f"{where}.support_institutions",
                support.institution_order,
                minimum=support_min,
                maximum=support_max,
            )
            if "support_institutions" in data
            else {}
        ),
        discontent=(
            _parse_number_map(
                data["discontent"],
                f"{where}.discontent",
                factions.order,
                minimum=support_min,
                maximum=support_max,
            )
            if "discontent" in data
            else {}
        ),
        stability=number(
            data.get("stability", 0.0),
            f"{where}.stability",
            minimum=stability_min,
            maximum=stability_max,
        ),
    )


def parse_effect_strength(raw: Any, where: str) -> EffectStrength:
    """Строго разбирает режим силы ``strength`` и его диапазоны."""

    data = mapping(raw, where)
    require_keys(data, STRENGTH_KEYS, where)
    _reject_unknown(data, set(STRENGTH_KEYS), where)
    mode = text(data["mode"], f"{where}.mode")
    if mode not in STRENGTH_MODES:
        raise ValueError(f"{where}.mode: неизвестный режим «{mode}»")
    initial = number(
        data["initial"],
        f"{where}.initial",
        minimum=INITIAL_BOUNDS[0],
        maximum=INITIAL_BOUNDS[1],
    )
    step = number(
        data["step"],
        f"{where}.step",
        minimum=STEP_BOUNDS[0],
        maximum=STEP_BOUNDS[1],
    )
    floor = number(
        data["floor"],
        f"{where}.floor",
        minimum=FLOOR_BOUNDS[0],
        maximum=FLOOR_BOUNDS[1],
    )
    cap = number(
        data["cap"],
        f"{where}.cap",
        minimum=CAP_BOUNDS[0],
        maximum=CAP_BOUNDS[1],
    )
    if floor > initial or initial > cap:
        raise ValueError(
            f"{where}: требуется floor ≤ initial ≤ cap "
            f"({floor} ≤ {initial} ≤ {cap})"
        )
    if mode == "constant":
        if initial != 1.0 or step != 0.0 or floor != 1.0 or cap != 1.0:
            raise ValueError(
                f"{where}: постоянный режим требует initial=floor=cap=1 и step=0"
            )
    elif mode == "decaying":
        if step >= 0.0 or initial <= floor:
            raise ValueError(
                f"{where}: угасающий режим требует step < 0 и initial > floor"
            )
    else:
        if step <= 0.0 or cap <= initial:
            raise ValueError(
                f"{where}: нарастающий режим требует step > 0 и cap > initial"
            )
    return EffectStrength(
        mode=mode,
        initial=initial,
        step=step,
        floor=floor,
        cap=cap,
    )


__all__ = [
    "CAP_BOUNDS",
    "FLOOR_BOUNDS",
    "INITIAL_BOUNDS",
    "MANA_BOUNDS",
    "MANPOWER_BOUNDS",
    "MONEY_BOUNDS",
    "ONE_TIME_KEYS",
    "STABILITY_BOUNDS",
    "STEP_BOUNDS",
    "STRENGTH_KEYS",
    "STRENGTH_MODES",
    "SUPPORT_BOUNDS",
    "EffectStrength",
    "OneTimeEffects",
    "parse_effect_strength",
    "parse_one_time_effects",
]
