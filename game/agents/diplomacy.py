"""Дипломатия: подарки, торговые пакты, перемирия и требование дани.

Действия влияют на отношение соседа и его дальнейшее поведение. Все
стоимости, эффекты, тексты и иконки загружаются из ``configs/diplomacy.json``.
``action_order`` должен содержать ровно четыре поддерживаемых кодом действия
(``gift``, ``trade``, ``truce``, ``tribute``), а ``messages`` — все ключи,
которые читают обработчики; ``icons`` необязательны. Всё вычисляется из
состояния и не зависит от pygame, поэтому дипломатию легко тестировать
отдельно от интерфейса.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any

from game.campaign.state import TRADE_PACT_INCOME, ForeignNation, GameState
from game.core.content import load_packaged, load_validated, render
from game.core.validation import (
    integer,
    mapping,
    number,
    require_keys,
    require_string_values,
    string_sequence,
)
from game.world.nations import FOREIGN_NATION_KEYS, NATIONS

DEFAULT_DIPLOMACY: dict[str, Any] = load_packaged("diplomacy")


_MESSAGE_KEYS = (
    "unknown_nation",
    "unknown_action",
    "disabled",
    "gift_title",
    "gift_detail",
    "gift_cost",
    "gift_limit",
    "gift_result",
    "trade_title",
    "trade_detail",
    "trade_cost",
    "trade_exists",
    "trade_min_relation",
    "trade_result",
    "truce_title",
    "truce_detail",
    "truce_cost",
    "truce_active",
    "truce_min_relation",
    "truce_result",
    "tribute_title",
    "tribute_detail",
    "tribute_cost",
    "tribute_empty",
    "tribute_power",
    "tribute_result",
    "tribute_no_money",
    "not_enough_gold",
    "last_gift",
    "last_trade",
    "last_truce",
    "last_tribute",
    "last_truce_expired",
    "pact_trade",
    "pact_truce",
    "pact_none",
    "tick_trade",
    "tick_truce",
    "tick_expired",
)


def _parse_diplomacy(data: dict[str, Any]) -> dict[str, Any]:
    order = string_sequence(data.get("action_order"), "diplomacy: action_order")
    if len(order) != 4 or set(order) != {"gift", "trade", "truce", "tribute"}:
        raise ValueError(
            "diplomacy: action_order должен содержать gift, trade, truce, tribute"
        )
    gift = mapping(data.get("gift"), "diplomacy: gift")
    trade = mapping(data.get("trade"), "diplomacy: trade")
    truce = mapping(data.get("truce"), "diplomacy: truce")
    tribute = mapping(data.get("tribute"), "diplomacy: tribute")
    messages = mapping(data.get("messages"), "diplomacy: messages")
    require_keys(messages, _MESSAGE_KEYS, "diplomacy: messages")
    require_string_values(messages, "diplomacy: messages")

    integer(gift.get("cost"), "diplomacy: gift.cost", minimum=0)
    integer(gift.get("relation"), "diplomacy: gift.relation")
    integer(
        gift.get("relation_limit"),
        "diplomacy: gift.relation_limit",
        minimum=-100,
        maximum=100,
    )
    integer(trade.get("cost"), "diplomacy: trade.cost", minimum=0)
    integer(trade.get("relation"), "diplomacy: trade.relation")
    integer(trade.get("min_relation"), "diplomacy: trade.min_relation")
    integer(truce.get("cost"), "diplomacy: truce.cost", minimum=0)
    integer(truce.get("relation"), "diplomacy: truce.relation")
    integer(truce.get("min_relation"), "diplomacy: truce.min_relation")
    integer(truce.get("turns"), "diplomacy: truce.turns", minimum=1, maximum=12)
    integer(tribute.get("relation"), "diplomacy: tribute.relation")
    integer(tribute.get("stability"), "diplomacy: tribute.stability")
    integer(tribute.get("min_money"), "diplomacy: tribute.min_money", minimum=0)
    number(tribute.get("money_ratio"), "diplomacy: tribute.money_ratio", minimum=0)
    number(tribute.get("power_ratio"), "diplomacy: tribute.power_ratio", minimum=0)
    icons = mapping(data.get("icons", {}), "diplomacy: icons", non_empty=False)
    require_string_values(icons, "diplomacy: icons")
    return data


DIPLOMACY = load_validated(
    "diplomacy",
    DEFAULT_DIPLOMACY,
    _parse_diplomacy,
    fallback_note="Используются встроенные правила дипломатии.",
)
ACTION_ORDER: tuple[str, ...] = tuple(str(item) for item in DIPLOMACY["action_order"])
_GIFT = DIPLOMACY["gift"]
_TRADE = DIPLOMACY["trade"]
_TRUCE = DIPLOMACY["truce"]
_TRIBUTE = DIPLOMACY["tribute"]
MESSAGES = DIPLOMACY["messages"]
ACTION_ICONS: dict[str, str] = {
    str(key): str(value)
    for key, value in DIPLOMACY.get("icons", {}).items()
}


def action_icon(action_key: str) -> str:
    """Имя значка дипломатического действия из конфига (или пустая строка)."""

    return ACTION_ICONS.get(action_key, "")

GIFT_COST: int = int(_GIFT["cost"])
GIFT_RELATION: int = int(_GIFT["relation"])
TRADE_COST: int = int(_TRADE["cost"])
TRADE_RELATION: int = int(_TRADE["relation"])
TRUCE_COST: int = int(_TRUCE["cost"])
TRUCE_RELATION: int = int(_TRUCE["relation"])
TRUCE_TURNS: int = int(_TRUCE["turns"])
TRIBUTE_RELATION: int = int(_TRIBUTE["relation"])
TRIBUTE_STABILITY: int = int(_TRIBUTE["stability"])
TRIBUTE_MIN: int = int(_TRIBUTE["min_money"])


@dataclass(frozen=True)
class DiplomacyAction:
    """Действие дипломатии с ценой, доступностью и причиной отказа."""

    key: str
    title: str
    detail: str
    cost_text: str
    enabled: bool
    reason: str = ""


def _action(key: str, **kwargs) -> DiplomacyAction:
    return DiplomacyAction(key=key, **kwargs)


def _tribute_amount(nation: ForeignNation) -> int:
    return max(TRIBUTE_MIN, round(nation.money * _TRIBUTE["money_ratio"]))


def _not_enough_gold(cost: int) -> str:
    return render(MESSAGES["not_enough_gold"], cost=cost)


def actions_for(state: GameState, nation_key: str) -> list[DiplomacyAction]:
    """Все дипломатические действия для державы и причины блокировки."""

    nation = state.nations.get(nation_key)
    if nation is None or nation_key not in FOREIGN_NATION_KEYS:
        return []

    money = state.metrics.money
    power = state.army_power()
    required = max(
        1, round(state.effective_nation_army(nation_key) * _TRIBUTE["power_ratio"])
    )
    tribute = _tribute_amount(nation)

    gift_enabled = money >= GIFT_COST and nation.relation < _GIFT["relation_limit"]
    if nation.relation >= _GIFT["relation_limit"]:
        gift_reason = MESSAGES["gift_limit"]
    else:
        gift_reason = _not_enough_gold(GIFT_COST)

    trade_enabled = (
        money >= TRADE_COST
        and nation.relation >= _TRADE["min_relation"]
        and not nation.trade_pact
    )
    if nation.trade_pact:
        trade_reason = MESSAGES["trade_exists"]
    elif nation.relation < _TRADE["min_relation"]:
        trade_reason = render(
            MESSAGES["trade_min_relation"], min_relation=_TRADE["min_relation"]
        )
    else:
        trade_reason = _not_enough_gold(TRADE_COST)

    truce_enabled = (
        money >= TRUCE_COST
        and nation.relation >= _TRUCE["min_relation"]
        and nation.truce_turns == 0
    )
    if nation.truce_turns > 0:
        truce_reason = render(MESSAGES["truce_active"], turns=nation.truce_turns)
    elif nation.relation < _TRUCE["min_relation"]:
        truce_reason = MESSAGES["truce_min_relation"]
    else:
        truce_reason = _not_enough_gold(TRUCE_COST)

    tribute_enabled = power >= required and nation.money >= TRIBUTE_MIN
    if nation.money < TRIBUTE_MIN:
        tribute_reason = MESSAGES["tribute_empty"]
    else:
        tribute_reason = render(
            MESSAGES["tribute_power"], required=required, power=power
        )

    actions = {
        "gift": _action(
            "gift",
            title=MESSAGES["gift_title"],
            detail=render(MESSAGES["gift_detail"], relation=GIFT_RELATION),
            cost_text=render(MESSAGES["gift_cost"], cost=GIFT_COST),
            enabled=gift_enabled,
            reason="" if gift_enabled else gift_reason,
        ),
        "trade": _action(
            "trade",
            title=MESSAGES["trade_title"],
            detail=render(
                MESSAGES["trade_detail"],
                relation=TRADE_RELATION,
                income=TRADE_PACT_INCOME,
            ),
            cost_text=render(MESSAGES["trade_cost"], cost=TRADE_COST),
            enabled=trade_enabled,
            reason="" if trade_enabled else trade_reason,
        ),
        "truce": _action(
            "truce",
            title=MESSAGES["truce_title"],
            detail=render(
                MESSAGES["truce_detail"],
                turns=TRUCE_TURNS,
                relation=TRUCE_RELATION,
            ),
            cost_text=render(MESSAGES["truce_cost"], cost=TRUCE_COST),
            enabled=truce_enabled,
            reason="" if truce_enabled else truce_reason,
        ),
        "tribute": _action(
            "tribute",
            title=MESSAGES["tribute_title"],
            detail=render(
                MESSAGES["tribute_detail"],
                amount=tribute,
                relation=TRIBUTE_RELATION,
                stability=TRIBUTE_STABILITY,
            ),
            cost_text=MESSAGES["tribute_cost"],
            enabled=tribute_enabled,
            reason="" if tribute_enabled else tribute_reason,
        ),
    }
    return [actions[key] for key in ACTION_ORDER]


def find_action(
    state: GameState, nation_key: str, action_key: str
) -> DiplomacyAction | None:
    """Находит действие по ключу или ``None``."""

    return next(
        (action for action in actions_for(state, nation_key) if action.key == action_key),
        None,
    )


def perform_action(
    state: GameState, nation_key: str, action_key: str
) -> tuple[bool, str]:
    """Выполняет дипломатическое действие и пишет его в хронику."""

    nation = state.nations.get(nation_key)
    if nation is None or nation_key not in NATIONS or nation_key == "player":
        return False, MESSAGES["unknown_nation"]

    action = find_action(state, nation_key, action_key)
    if action is None:
        return False, MESSAGES["unknown_action"]
    if not action.enabled:
        return False, action.reason or MESSAGES["disabled"]

    config = NATIONS[nation_key]

    if action_key == "gift":
        state.metrics.spend_money(GIFT_COST)
        nation.relation = min(
            int(_GIFT["relation_limit"]), nation.relation + GIFT_RELATION
        )
        nation.last_interaction = MESSAGES["last_gift"]
        message = render(
            MESSAGES["gift_result"],
            nation=config.name,
            relation=GIFT_RELATION,
            total=nation.relation,
        )
    elif action_key == "trade":
        state.metrics.spend_money(TRADE_COST)
        nation.trade_pact = True
        nation.relation = min(
            int(_GIFT["relation_limit"]), nation.relation + TRADE_RELATION
        )
        nation.last_interaction = MESSAGES["last_trade"]
        message = render(
            MESSAGES["trade_result"],
            nation=config.name,
            income=TRADE_PACT_INCOME,
        )
    elif action_key == "truce":
        state.metrics.spend_money(TRUCE_COST)
        nation.truce_turns = TRUCE_TURNS
        nation.relation = min(
            int(_GIFT["relation_limit"]), nation.relation + TRUCE_RELATION
        )
        nation.last_interaction = MESSAGES["last_truce"]
        message = render(
            MESSAGES["truce_result"],
            nation=config.name,
            turns=TRUCE_TURNS,
        )
    elif action_key == "tribute":
        amount = min(_tribute_amount(nation), round(nation.money))
        if amount <= 0:
            return False, MESSAGES["tribute_no_money"]
        nation.money -= amount
        state.metrics.money += amount
        nation.relation = max(-100, nation.relation + TRIBUTE_RELATION)
        nation.stability = max(0.0, nation.stability + TRIBUTE_STABILITY)
        nation.last_interaction = MESSAGES["last_tribute"]
        message = render(
            MESSAGES["tribute_result"],
            nation=config.name,
            amount=amount,
            relation=TRIBUTE_RELATION,
            total=nation.relation,
        )

    state.log.append(message)
    return True, message


def tick_diplomacy(state: GameState) -> list[str]:
    """Начисляет доход по пактам и уменьшает срок перемирий."""

    events: list[str] = []
    for key in FOREIGN_NATION_KEYS:
        nation = state.nations.get(key)
        if nation is None:
            continue
        config = NATIONS[key]

        if nation.trade_pact:
            state.metrics.money += TRADE_PACT_INCOME
            events.append(
                render(
                    MESSAGES["tick_trade"],
                    nation=config.name,
                    income=TRADE_PACT_INCOME,
                )
            )

        if nation.truce_turns > 0:
            nation.truce_turns -= 1
            if nation.truce_turns > 0:
                events.append(
                    render(
                        MESSAGES["tick_truce"],
                        nation=config.name,
                        turns=nation.truce_turns,
                    )
                )
            else:
                events.append(
                    render(MESSAGES["tick_expired"], nation=config.name)
                )
                nation.last_interaction = MESSAGES["last_truce_expired"]

    return events


def pact_summary(nation: ForeignNation) -> str:
    """Короткая строка о действующих договорах для интерфейса."""

    parts: list[str] = []
    if nation.trade_pact:
        parts.append(MESSAGES["pact_trade"])
    if nation.truce_turns > 0:
        parts.append(render(MESSAGES["pact_truce"], turns=nation.truce_turns))
    return ", ".join(parts) if parts else MESSAGES["pact_none"]
