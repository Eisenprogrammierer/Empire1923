"""Эффекты действующих законов: правила державы и модификаторы юнитов.

Законопроекты здесь не учитываются: действуют только записи из
``GameState.active_laws``. Эффекты суммируются по каталогу из
``configs/laws.json``; отменённый или ещё не принятый закон ничего не меняет.
Модуль не зависит от pygame.
"""

from __future__ import annotations

from collections.abc import Iterable, Mapping
from typing import Any

from game.politics.laws.catalog import CATALOG, ActiveLaw


def _active_law_entries(
    active_laws: Iterable[object] | None,
) -> list[tuple[str, int]]:
    """Пары «ключ закона — ходов действия» из записей состояния."""

    entries: list[tuple[str, int]] = []
    for record in active_laws or ():
        if isinstance(record, ActiveLaw):
            entries.append((record.law, record.turns_active))
        elif isinstance(record, str):
            entries.append((record, 1))
        elif isinstance(record, Mapping):
            key = str(record.get("law", ""))
            raw = record.get("turns_active", 1)
            turns = raw if isinstance(raw, int) and not isinstance(raw, bool) else 1
            entries.append((key, max(1, turns)))
        else:
            key = str(getattr(record, "law", ""))
            raw = getattr(record, "turns_active", 1)
            turns = raw if isinstance(raw, int) and not isinstance(raw, bool) else 1
            entries.append((key, max(1, turns)))
    return entries


def law_rule_totals(active_laws: Iterable[object] | None) -> dict[str, float]:
    """Суммарные изменения правил с учётом силы действующих законов."""

    totals: dict[str, float] = {}
    for key, turns_active in _active_law_entries(active_laws):
        definition = CATALOG.law(key)
        if definition is None:
            continue
        scale = definition.effect_scale(turns_active)
        for rule, value in definition.rule_effects.items():
            totals[rule] = totals.get(rule, 0.0) + float(value) * scale
    return totals


def law_rule_effect(state: Any, rule: str) -> float:
    """Итоговое значение одного правила от действующих законов."""

    return law_rule_totals(getattr(state, "active_laws", ())).get(rule, 0.0)


def unit_modifier_value(
    state: Any, unit_key: str, stat: str
) -> float:
    """Суммарная доля модификатора закона с учётом силы его эффекта."""

    total = 0.0
    for key, turns_active in _active_law_entries(
        getattr(state, "active_laws", ())
    ):
        definition = CATALOG.law(key)
        if definition is None:
            continue
        modifiers = definition.unit_modifiers.get(unit_key, {})
        value = modifiers.get(stat)
        if value is not None:
            total += float(value) * definition.effect_scale(turns_active)
    return total


def unit_stat_multiplier(state: Any, unit_key: str, stat: str) -> float:
    """Множитель характеристики юнита с учётом действующих законов."""

    return max(0.0, 1.0 + unit_modifier_value(state, unit_key, stat))


__all__ = [
    "law_rule_effect",
    "law_rule_totals",
    "unit_modifier_value",
    "unit_stat_multiplier",
]
