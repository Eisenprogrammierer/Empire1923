"""Оперативно-стратегическое планирование: приказы штаба.

Игрок каждый ход отмечает любые направления из ``configs/strategy.json`` —
без общего бюджета и счёта пунктов. Каждый приказ платный: цена задаётся в
``costs.<key>`` (``money_cost`` и/или ``mana_cost``, хотя бы одна больше
нуля) и списывается при включении. Отмена приказа до конца хода возвращает
средства. Приказы применяются в конце хода, до действий соседей, и
сбрасываются на новый ход. Направления, их тексты, цены и эффекты полностью
задаются JSON. Модуль не зависит от pygame.
"""

from __future__ import annotations

from typing import Any

from game.campaign.state import (
    STRATEGY_COST_TEXT,
    STRATEGY_COSTS,
    STRATEGY_DATA,
    STRATEGY_DETAILS,
    STRATEGY_EFFECTS,
    STRATEGY_ICON_FILES,
    STRATEGY_KEYS,
    STRATEGY_LABELS,
    GameState,
)
from game.core.content import render
from game.world import rules
from game.world.nations import FOREIGN_NATION_KEYS

STRATEGY_TITLES = STRATEGY_LABELS
_EFFECTS = STRATEGY_DATA["effect_text"]
_MESSAGES = STRATEGY_DATA["messages"]
_ERRORS = STRATEGY_DATA["errors"]


def icon_for(key: str) -> str:
    """Имя значка направления штаба из ``strategy.json`` (или пустая строка)."""

    return STRATEGY_ICON_FILES.get(key, "")


def _effect_context(effects: dict[str, Any]) -> dict[str, Any]:
    """Подставляет значения эффектов в шаблоны ``effect_text``.

    В контекст попадают точные имена полей эффектов (``money_per_order`` и
    т. п.), а также общие псевдонимы ``gain``, ``amount`` и
    ``gold``/``mana``/``relation``/``percent``, чтобы авторы конфигов могли
    переиспользовать привычные шаблоны.
    """

    context: dict[str, Any] = {str(key): value for key, value in effects.items()}
    if "money_per_order" in effects:
        amount = int(effects["money_per_order"])
        context.update(gold=amount, gain=amount, amount=amount)
    if "mana_per_order" in effects:
        amount = int(effects["mana_per_order"])
        context.update(mana=amount, gain=amount, amount=amount)
    if "relation_per_order" in effects:
        amount = int(effects["relation_per_order"])
        context.update(relation=amount, gain=amount, amount=amount)
    if "manpower_per_order" in effects:
        raw = effects["manpower_per_order"]
        if isinstance(raw, dict):
            for kind, value in raw.items():
                context[str(kind)] = int(value)
            context["manpower"] = sum(int(value) for value in raw.values())
    if "raid_reduction" in effects:
        reduction = float(effects["raid_reduction"])
        context.update(
            percent=round(reduction * 100),
            reduction=reduction,
            amount=reduction,
        )
    return context


def cost_text(key: str) -> str:
    """Цена приказа штаба в деньгах и/или мане из ``strategy.json``."""

    costs = STRATEGY_COSTS.get(key, {})
    money = int(costs.get("money_cost", 0))
    mana = int(costs.get("mana_cost", 0))
    if money and mana:
        template = STRATEGY_COST_TEXT.get("both", "{money} золота + {mana} маны")
        return render(template, money=money, mana=mana)
    if money:
        template = STRATEGY_COST_TEXT.get("money", "{money} золота")
        return render(template, money=money)
    if mana:
        template = STRATEGY_COST_TEXT.get("mana", "{mana} маны")
        return render(template, mana=mana)
    return ""


def allocate(state: GameState, key: str, delta: int) -> tuple[bool, str]:
    """Включает или отменяет приказ штаба. Возвращает (успех, сообщение)."""

    if key not in STRATEGY_KEYS:
        return False, _ERRORS["unknown_direction"]
    if delta not in (-1, 1):
        return False, _ERRORS["unchanged"]

    active = bool(state.strategy.get(key, 0))
    costs = STRATEGY_COSTS.get(key, {})
    money_cost = int(costs.get("money_cost", 0))
    mana_cost = int(costs.get("mana_cost", 0))

    if delta > 0:
        if active:
            return False, _ERRORS["unchanged"]
        if money_cost and state.metrics.money < money_cost:
            template = _ERRORS.get(
                "not_enough_gold", rules.REASONS["not_enough_gold"]
            )
            return False, render(template, cost=money_cost)
        if mana_cost and state.metrics.mana < mana_cost:
            template = _ERRORS.get(
                "not_enough_mana", rules.REASONS["not_enough_mana"]
            )
            return False, render(template, cost=mana_cost)
        if money_cost:
            state.metrics.spend_money(money_cost)
        if mana_cost:
            state.metrics.spend_mana(mana_cost)
        state.strategy[key] = 1
        return True, render(_MESSAGES["order_placed"], label=STRATEGY_TITLES[key])
    if not active:
        return False, _ERRORS["no_order"]
    if money_cost:
        state.metrics.money += money_cost
    if mana_cost:
        state.metrics.mana += mana_cost
    state.strategy[key] = 0
    return True, render(_MESSAGES["order_cancelled"], label=STRATEGY_TITLES[key])


def set_target(state: GameState, key: str) -> tuple[bool, str]:
    """Выбирает державу, на которую направлено дипломатическое давление."""

    if key not in FOREIGN_NATION_KEYS:
        return False, _ERRORS["unknown_target"]
    state.strategy_target = key
    return True, _MESSAGES["target_updated"]


def reset_strategy_orders(state: GameState) -> None:
    """Сбрасывает приказы после применения."""

    state.strategy = {key: 0 for key in STRATEGY_KEYS}


def effect_text(state: GameState, key: str) -> str:
    """Короткая расшифровка эффекта приказа штаба."""

    template = _EFFECTS.get(key, "")
    context = _effect_context(STRATEGY_EFFECTS.get(key, {}))
    context["label"] = STRATEGY_LABELS.get(key, key)
    return render(template, **context)


def _apply_effects(
    state: GameState,
    key: str,
    effects: dict[str, Any],
) -> tuple[bool, dict[str, Any]]:
    """Применяет эффекты одного направления и возвращает контекст события."""

    context: dict[str, Any] = {
        "label": STRATEGY_LABELS.get(key, key),
    }
    produced = False

    if "money_per_order" in effects:
        gain = int(effects["money_per_order"])
        state.metrics.money += gain
        context.update(
            gain=gain,
            gold=gain,
            amount=gain,
            money_per_order=gain,
        )
        produced = True

    if "mana_per_order" in effects:
        gain = int(effects["mana_per_order"])
        state.metrics.mana += gain
        context.update(
            gain=gain,
            mana=gain,
            amount=gain,
            mana_per_order=gain,
        )
        produced = True

    if "manpower_per_order" in effects:
        raw = effects["manpower_per_order"]
        if isinstance(raw, dict):
            gain = {str(kind): int(value) for kind, value in raw.items()}
            state.metrics.add_manpower(gain)
            context.update(gain)
            context["manpower"] = sum(gain.values())
            context["manpower_per_order"] = gain
            produced = True

    if "raid_reduction" in effects:
        reduction = state.raid_damage_reduction
        context.update(
            percent=round(reduction * 100),
            reduction=reduction,
            raid_reduction=float(effects["raid_reduction"]),
        )
        produced = True

    if "relation_per_order" in effects:
        target = state.nations.get(state.strategy_target)
        if target is not None:
            gain = int(effects["relation_per_order"])
            before = target.relation
            target.relation = max(-100, min(100, target.relation + gain))
            actual = target.relation - before
            context.update(
                name=target.name,
                gain=actual,
                actual=actual,
                relation=target.relation,
                amount=actual,
                relation_per_order=gain,
            )
            produced = True

    return produced, context


def apply_strategy_orders(state: GameState) -> list[str]:
    """Применяет приказы штаба и возвращает события для доклада."""

    events: list[str] = []
    for key in STRATEGY_KEYS:
        if not state.strategy.get(key, 0):
            continue
        effects = STRATEGY_EFFECTS.get(key, {})
        produced, context = _apply_effects(state, key, effects)
        if not produced:
            continue
        template = _MESSAGES.get(key)
        if template:
            events.append(render(template, **context))
    return events


def target_label(state: GameState) -> str:
    """Название выбранной цели дипломатического давления."""

    nation = state.nations.get(state.strategy_target)
    return nation.name if nation is not None else _MESSAGES["no_target"]


def detail_for(key: str) -> str:
    """Описание направления штаба из конфига."""

    return STRATEGY_DETAILS.get(key, "")


def label_for(key: str) -> str:
    """Короткое название направления штаба."""

    return STRATEGY_LABELS.get(key, key)
