"""Примитивный UtilityAI для соседних держав.

Каждая неигровая держава в конце хода оценивает несколько действий:
развить провинцию, нанять войска, собрать пошлины, укрепить границы или
совершить рейд. Действие с наибольшей полезностью выполняется, а его
результат попадает в доклады игрока.

Все веса, стоимости и тексты загружаются из ``configs/ai.json``.
``action_order`` должен содержать ровно пять поддерживаемых кодом действий
(``develop``, ``recruit``, ``tax``, ``fortify``, ``raid``), а ``messages`` —
все ключи сообщений, которые читают обработчики. Порядок, параметры и
тексты при этом задаются JSON. Модуль намеренно не использует pygame и
случайность: одинаковое состояние всегда даёт одинаковое решение, поэтому
ИИ легко тестировать.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any

from game.campaign.state import GameState, Province
from game.core.content import load_packaged, load_validated, render
from game.core.validation import (
    integer,
    mapping,
    number,
    require_keys,
    require_string_values,
    string_sequence,
)
from game.world import rules
from game.world.nations import FOREIGN_NATION_KEYS, NATIONS

DEFAULT_AI: dict[str, Any] = load_packaged("ai")


_MESSAGE_KEYS = (
    "develop_title",
    "develop_cost_reason",
    "develop_lost",
    "develop_prefix",
    "develop",
    "recruit_title",
    "recruit_cost_reason",
    "recruit",
    "tax_title",
    "tax_empty_reason",
    "tax",
    "fortify_title",
    "fortify_reason",
    "fortify",
    "raid_title",
    "raid_target_title",
    "raid_no_target",
    "raid_truce",
    "raid_relation",
    "raid_power",
    "raid_missed",
    "raid",
    "raid_shield",
    "unknown",
    "waits",
    "waits_action",
)


def _parse_ai(data: dict[str, Any]) -> dict[str, Any]:
    order = string_sequence(data.get("action_order"), "ai: action_order")
    if len(order) != 5 or set(order) != {
        "develop",
        "recruit",
        "tax",
        "fortify",
        "raid",
    }:
        raise ValueError("ai: action_order должен содержать все пять действий")
    costs = mapping(data.get("costs"), "ai: costs")
    limits = mapping(data.get("limits"), "ai: limits")
    develop = mapping(data.get("develop"), "ai: develop")
    recruit = mapping(data.get("recruit"), "ai: recruit")
    tax = mapping(data.get("tax"), "ai: tax")
    fortify = mapping(data.get("fortify"), "ai: fortify")
    raid = mapping(data.get("raid"), "ai: raid")
    messages = mapping(data.get("messages"), "ai: messages")
    require_keys(messages, _MESSAGE_KEYS, "ai: messages")
    require_string_values(messages, "ai: messages")

    for key in ("recruit", "fortify", "develop_base"):
        integer(costs.get(key), f"ai: costs.{key}", minimum=0)
    max_development = integer(
        limits.get("max_development"), "ai: limits.max_development", minimum=1
    )
    if max_development > rules.DEVELOP_MAX:
        raise ValueError(
            "ai: limits.max_development не может превышать "
            f"rules.development.max ({rules.DEVELOP_MAX})"
        )

    for key in (
        "income_bonus",
        "score_income_weight",
        "score_base",
        "score_new_bonus",
        "score_old_bonus",
        "score_cost_weight",
    ):
        number(develop.get(key), f"ai: develop.{key}", minimum=0)
    integer(
        develop.get("population_gain"), "ai: develop.population_gain", minimum=0
    )
    integer(
        develop.get("new_development_max"),
        "ai: develop.new_development_max",
        minimum=0,
    )

    for key in (
        "score_base",
        "threat_cap",
        "threat_weight",
        "aggression_base",
        "aggression_relation",
    ):
        number(recruit.get(key), f"ai: recruit.{key}", minimum=0)
    for key in ("army_base", "army_aggression"):
        integer(recruit.get(key), f"ai: recruit.{key}", minimum=0)

    for key in (
        "score_base",
        "score_constant",
        "income_reserve",
        "pressure_low",
        "pressure_high",
        "stability_limit",
        "stability_weight",
        "levy_rate",
        "stability_loss",
    ):
        number(tax.get(key), f"ai: tax.{key}", minimum=0)
    integer(tax.get("money_reserve"), "ai: tax.money_reserve", minimum=0)
    integer(tax.get("levy_min"), "ai: tax.levy_min", minimum=0)

    for key in (
        "stability_cap",
        "stability_weight",
        "threat_weight",
        "hostile_bonus",
        "stability_gain",
    ):
        number(fortify.get(key), f"ai: fortify.{key}", minimum=0)
    number(fortify.get("hostile_relation"), "ai: fortify.hostile_relation")

    for key in (
        "power_ratio",
        "score_base",
        "relation_weight",
        "advantage_weight",
        "money_ratio",
    ):
        number(raid.get(key), f"ai: raid.{key}", minimum=0)
    for key in (
        "power_floor",
        "population_base",
        "population_army",
        "money_flat",
        "money_cap",
        "relation_loss",
    ):
        integer(raid.get(key), f"ai: raid.{key}", minimum=0)
    number(raid.get("relation_max"), "ai: raid.relation_max")
    return data


AI = load_validated(
    "ai",
    DEFAULT_AI,
    _parse_ai,
    fallback_note="Используется встроенный ИИ.",
)
ACTION_ORDER: tuple[str, ...] = tuple(str(item) for item in AI["action_order"])
COSTS = AI["costs"]
LIMITS = AI["limits"]
DEVELOP = AI["develop"]
RECRUIT = AI["recruit"]
TAX = AI["tax"]
FORTIFY = AI["fortify"]
RAID = AI["raid"]
MESSAGES = AI["messages"]

RECRUIT_COST: int = int(COSTS["recruit"])
FORTIFY_COST: int = int(COSTS["fortify"])
MAX_DEVELOPMENT: int = int(LIMITS["max_development"])


@dataclass(frozen=True)
class AiAction:
    """Оценённое действие соседа."""

    key: str
    title: str
    score: float
    enabled: bool
    reason: str = ""
    target: str | None = None


def _best_develop_target(provinces: list[Province]) -> Province | None:
    """Самая дешёвая и доходная провинция для вложения."""

    candidates = [
        province
        for province in provinces
        if province.development < MAX_DEVELOPMENT
    ]
    if not candidates:
        return None
    return min(candidates, key=lambda p: (p.development, -p.income, p.name))


def _develop_cost(province: Province) -> int:
    return int(COSTS["develop_base"]) * province.development


def _raid_target(state: GameState) -> Province | None:
    return max(state.player_provinces, key=lambda p: p.income, default=None)


def evaluate_actions(state: GameState, nation_key: str) -> list[AiAction]:
    """Возвращает все действия соседа, отсортированные по полезности."""

    nation = state.nations[nation_key]
    config = NATIONS[nation_key]
    profile = config.profile
    provinces = state.nation_provinces(nation_key)
    income = state.nation_income(nation_key)
    player_power = max(1, state.army_power())
    power = max(1, state.effective_nation_army(nation_key))
    threat = player_power / power
    actions: list[AiAction] = []

    # 1. Развитие провинции: долгосрочный доход.
    target = _best_develop_target(provinces)
    if target is not None:
        cost = _develop_cost(target)
        gain = max(1, round(target.income * DEVELOP["income_bonus"]))
        enabled = nation.money >= cost
        score = (
            profile.economy * (gain * DEVELOP["score_income_weight"] + DEVELOP["score_base"])
            + (
                DEVELOP["score_new_bonus"]
                if target.development <= DEVELOP["new_development_max"]
                else DEVELOP["score_old_bonus"]
            )
            - cost * DEVELOP["score_cost_weight"]
        )
        if not enabled:
            score = 0.0
        actions.append(
            AiAction(
                key="develop",
                title=render(MESSAGES["develop_title"], name=target.name),
                score=score,
                enabled=enabled,
                reason="" if enabled else render(
                    MESSAGES["develop_cost_reason"], cost=cost
                ),
                target=target.key,
            )
        )

    # 2. Найм: армия нужна и для обороны, и для рейдов.
    recruit_enabled = nation.money >= RECRUIT_COST
    recruit_score = (
        profile.military
        * (
            RECRUIT["score_base"]
            + min(RECRUIT["threat_cap"], threat * RECRUIT["threat_weight"])
        )
        + profile.aggression
        * (
            RECRUIT["aggression_base"]
            + max(0, -nation.relation) * RECRUIT["aggression_relation"]
        )
    )
    if not recruit_enabled:
        recruit_score = 0.0
    actions.append(
        AiAction(
            key="recruit",
            title=MESSAGES["recruit_title"],
            score=recruit_score,
            enabled=recruit_enabled,
            reason="" if recruit_enabled else render(
                MESSAGES["recruit_cost_reason"], cost=RECRUIT_COST
            ),
        )
    )

    # 3. Пошлины: быстрые деньги ценой стабильности.
    tax_enabled = income > 0
    money_pressure = (
        TAX["pressure_low"]
        if nation.money < max(TAX["money_reserve"], income * TAX["income_reserve"])
        else TAX["pressure_high"]
    )
    tax_score = (
        profile.economy * (TAX["score_base"] * money_pressure + TAX["score_constant"])
        - max(0.0, nation.stability - TAX["stability_limit"]) * TAX["stability_weight"]
    )
    if not tax_enabled:
        tax_score = 0.0
    actions.append(
        AiAction(
            key="tax",
            title=MESSAGES["tax_title"],
            score=tax_score,
            enabled=tax_enabled,
            reason="" if tax_enabled else MESSAGES["tax_empty_reason"],
        )
    )

    # 4. Укрепление: полезно, когда стабильность низка или сосед силён.
    fortify_enabled = (
        nation.money >= FORTIFY_COST and nation.stability < FORTIFY["stability_cap"]
    )
    fortify_score = (
        profile.caution
        * (
            (100.0 - nation.stability) * FORTIFY["stability_weight"]
            + max(0.0, threat - 1.0) * FORTIFY["threat_weight"]
        )
        + (
            FORTIFY["hostile_bonus"]
            if nation.relation < FORTIFY["hostile_relation"]
            else 0.0
        )
    )
    if not fortify_enabled:
        fortify_score = 0.0
    actions.append(
        AiAction(
            key="fortify",
            title=MESSAGES["fortify_title"],
            score=fortify_score,
            enabled=fortify_enabled,
            reason="" if fortify_enabled else MESSAGES["fortify_reason"],
        )
    )

    # 5. Набег: только при заметном перевесе и враждебном отношении.
    prey = _raid_target(state)
    raid_power = max(RAID["power_floor"], round(player_power * RAID["power_ratio"]))
    raid_enabled = (
        prey is not None
        and state.effective_nation_army(nation_key) >= raid_power
        and nation.relation <= RAID["relation_max"]
        and nation.truce_turns == 0
    )
    if raid_enabled:
        advantage = max(0.0, (power - player_power) / player_power)
        raid_score = (
            profile.aggression
            * (
                RAID["score_base"]
                + max(0, -nation.relation) * RAID["relation_weight"]
            )
            + advantage * RAID["advantage_weight"]
        )
    else:
        raid_score = 0.0
    if prey is None:
        raid_reason = MESSAGES["raid_no_target"]
    elif nation.truce_turns > 0:
        raid_reason = render(MESSAGES["raid_truce"], turns=nation.truce_turns)
    elif nation.relation > RAID["relation_max"]:
        raid_reason = MESSAGES["raid_relation"]
    else:
        raid_reason = render(MESSAGES["raid_power"], power=raid_power)
    actions.append(
        AiAction(
            key="raid",
            title=(
                render(MESSAGES["raid_target_title"], name=prey.name)
                if prey is not None
                else MESSAGES["raid_title"]
            ),
            score=raid_score,
            enabled=raid_enabled,
            reason="" if raid_enabled else raid_reason,
            target=prey.key if prey is not None else None,
        )
    )

    return sorted(
        actions,
        key=lambda action: (-action.score, ACTION_ORDER.index(action.key)),
    )


def choose_action(state: GameState, nation_key: str) -> AiAction | None:
    """Выбирает лучшее доступное действие или ``None``."""

    for action in evaluate_actions(state, nation_key):
        if action.enabled and action.score > 0:
            return action
    return None


def apply_action(state: GameState, nation_key: str, action: AiAction) -> str:
    """Выполняет действие и возвращает строку для доклада."""

    nation = state.nations[nation_key]
    config = NATIONS[nation_key]

    if action.key == "develop":
        province = state.get_province(action.target or "")
        if province is None or province.owner != nation_key:
            return render(MESSAGES["develop_lost"], nation=config.name)
        cost = _develop_cost(province)
        nation.money -= cost
        province.development += 1
        province.population += int(DEVELOP["population_gain"])
        prefix = (
            ""
            if province.name == config.name
            else render(MESSAGES["develop_prefix"], nation=config.name)
        )
        return render(
            MESSAGES["develop"],
            prefix=prefix,
            name=province.name,
            level=province.development,
            cost=cost,
        )

    if action.key == "recruit":
        before = nation.army
        nation.money -= RECRUIT_COST
        gain = RECRUIT["army_base"] + round(
            config.profile.aggression * RECRUIT["army_aggression"]
        )
        nation.army += gain
        return render(
            MESSAGES["recruit"],
            nation=config.name,
            before=before,
            after=nation.army,
            cost=RECRUIT_COST,
        )

    if action.key == "tax":
        income = state.nation_income(nation_key)
        levy = max(TAX["levy_min"], round(income * TAX["levy_rate"]))
        stability_before = round(nation.stability)
        nation.money += levy
        nation.stability = max(0.0, nation.stability - TAX["stability_loss"])
        return render(
            MESSAGES["tax"],
            nation=config.name,
            levy=levy,
            stability_before=stability_before,
            stability_after=round(nation.stability),
        )

    if action.key == "fortify":
        stability_before = round(nation.stability)
        nation.money -= FORTIFY_COST
        nation.stability = min(
            100.0, nation.stability + FORTIFY["stability_gain"]
        )
        return render(
            MESSAGES["fortify"],
            nation=config.name,
            stability_before=stability_before,
            stability_after=round(nation.stability),
            cost=FORTIFY_COST,
        )

    if action.key == "raid":
        target = state.get_province(action.target or "")
        if target is None or not target.is_player:
            return render(MESSAGES["raid_missed"], nation=config.name)
        loss = min(
            target.population,
            RAID["population_base"]
            + state.effective_nation_army(nation_key) * RAID["population_army"],
        )
        reduction = state.raid_damage_reduction
        if reduction > 0:
            loss = round(loss * (1.0 - reduction))
        stolen = min(
            round(state.metrics.money * RAID["money_ratio"]) + RAID["money_flat"],
            RAID["money_cap"],
        )
        target.population = max(0, target.population - loss)
        state.metrics.money = max(0.0, state.metrics.money - stolen)
        nation.money += stolen
        nation.relation = max(-100, nation.relation - RAID["relation_loss"])
        shield = (
            render(MESSAGES["raid_shield"], percent=round(reduction * 100))
            if reduction > 0
            else ""
        )
        return render(
            MESSAGES["raid"],
            nation=config.name,
            name=target.name,
            loss=loss,
            stolen=stolen,
            shield=shield,
        )

    return render(MESSAGES["unknown"], nation=config.name)


def run_ai_turns(state: GameState) -> list[str]:
    """Даёт ход каждой неигровой державе. Возвращает события для доклада."""

    events: list[str] = []
    for key in FOREIGN_NATION_KEYS:
        nation = state.nations.get(key)
        if nation is None:
            continue
        action = choose_action(state, key)
        if action is None:
            nation.last_action = MESSAGES["waits_action"]
            nation.last_score = 0.0
            events.append(render(MESSAGES["waits"], nation=NATIONS[key].name))
            continue
        message = apply_action(state, key, action)
        nation.last_action = action.title
        nation.last_score = round(action.score, 1)
        events.append(message)
    return events
