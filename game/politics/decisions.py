"""Динамический перечень доступных решений на текущий ход.

Список не хранится в состоянии: он каждый раз вычисляется из партии
(казна, налоги, провинции, армия, мана). Поэтому после любого действия
он автоматически обновляется.

Категории, пороги, тексты, цены и иконки решений загружаются из
``configs/decisions.json``; упакованный снимок ``game/defaults/decisions.json``
— фоллбек, если файла нет или он повреждён. Названия и порядок категорий
(``categories``, ``category_order``, ``category_icons``) произвольны, а
разделы генерации решений соответствуют коду: ``tax``, ``develop``,
``recruit``, ``spell``, ``funding`` и ``purchase``. Каждое решение платное:
налог, наём, развитие, заклинание, изменение финансирования ведомства или
указ требуют золото и/или ману, а при нехватке средств решение недоступно с
понятной причиной. Финансирование ведомств списывается каждый ход согласно
уровням из ``configs/institutions.json``; решения лишь меняют уровень за
разовую плату. Новые указы добавляются в ``purchase.items`` без правки Python.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any

import game.politics.institutions as institutions_cfg
from game.campaign.state import MANPOWER_LABELS, SPELLS, UNITS, GameState
from game.core.content import load_packaged, load_validated, render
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
from game.world import rules

DEFAULT_DECISIONS: dict[str, Any] = load_packaged("decisions")
_PURCHASE_EFFECT_KEYS = frozenset({"money", "mana", "manpower", "population_loss"})
_COST_FORMAT_KEYS = ("money", "mana", "both")


def _parse_effect(key: str, raw: Any) -> dict[str, Any]:
    """Проверяет эффект указа из ``purchase.items``."""

    data = mapping(raw, f"decisions: purchase.items.{key}.effect")
    unknown = sorted(set(data) - set(_PURCHASE_EFFECT_KEYS))
    if unknown:
        raise ValueError(
            f"decisions: purchase.items.{key}.effect: "
            f"неизвестные поля {', '.join(unknown)}"
        )
    effect: dict[str, Any] = {}
    for field_name in ("money", "mana"):
        if field_name in data:
            effect[field_name] = integer(
                data[field_name],
                f"decisions: purchase.items.{key}.effect.{field_name}",
                minimum=0,
            )
    if "manpower" in data:
        raw_manpower = mapping(
            data["manpower"],
            f"decisions: purchase.items.{key}.effect.manpower",
            non_empty=False,
        )
        effect["manpower"] = {
            str(kind): integer(
                amount,
                f"decisions: purchase.items.{key}.effect.manpower.{kind}",
                minimum=0,
            )
            for kind, amount in raw_manpower.items()
        }
    if "population_loss" in data:
        effect["population_loss"] = integer(
            data["population_loss"],
            f"decisions: purchase.items.{key}.effect.population_loss",
            minimum=0,
        )
    if not effect:
        raise ValueError(
            f"decisions: purchase.items.{key}.effect: нужен хотя бы один эффект"
        )
    return effect


def _parse_purchase_items(data: Any) -> list[dict[str, Any]]:
    """Нормализует список платных указов; ключи уникальны, цена > 0."""

    items = sequence(data, "decisions: purchase.items")
    result: list[dict[str, Any]] = []
    seen: set[str] = set()
    for index, raw_item in enumerate(items):
        where = f"decisions: purchase.items[{index}]"
        item = mapping(raw_item, where)
        key = text(item.get("key"), f"{where}.key")
        if key in seen:
            raise ValueError(f"{where}: ключ указа «{key}» повторяется")
        seen.add(key)
        money_cost = integer(
            item.get("money_cost", 0), f"{where}.money_cost", minimum=0
        )
        mana_cost = integer(
            item.get("mana_cost", 0), f"{where}.mana_cost", minimum=0
        )
        if money_cost == 0 and mana_cost == 0:
            raise ValueError(
                f"{where}: указ должен покупаться за золото или ману"
            )
        result.append(
            {
                "key": key,
                "title": text(item.get("title"), f"{where}.title"),
                "description": text(
                    item.get("description"), f"{where}.description"
                ),
                "money_cost": money_cost,
                "mana_cost": mana_cost,
                "effect": _parse_effect(key, item.get("effect")),
                "message": text(item.get("message"), f"{where}.message"),
                "icon": text(
                    item.get("icon", ""),
                    f"{where}.icon",
                    allow_empty=True,
                ),
            }
        )
    if not result:
        raise ValueError("decisions: purchase.items не может быть пустым")
    return result


def _parse_decisions(data: dict[str, Any]) -> dict[str, Any]:
    """Проверяет разделы решений и обязательные цены."""

    order = string_sequence(data.get("category_order"), "decisions: category_order")
    if len(order) != len(set(order)):
        raise ValueError("decisions: category_order не должен повторяться")
    categories = mapping(data.get("categories"), "decisions: categories")
    section_keys = ("tax", "develop", "recruit", "spell", "funding", "purchase")
    require_keys(categories, section_keys, "decisions: categories")
    for key in section_keys:
        category = text(categories.get(key), f"decisions: categories.{key}")
        if category not in order:
            raise ValueError(
                f"decisions: категория «{category}» раздела «{key}» "
                "отсутствует в category_order"
            )

    cost_formats = mapping(data.get("cost_formats"), "decisions: cost_formats")
    require_keys(cost_formats, _COST_FORMAT_KEYS, "decisions: cost_formats")
    for key in _COST_FORMAT_KEYS:
        text(cost_formats.get(key), f"decisions: cost_formats.{key}")

    tax = mapping(data.get("tax"), "decisions: tax")
    for key in ("step", "up_below", "down_above"):
        number(tax.get(key), f"decisions: tax.{key}", minimum=0)
    require_keys(
        tax,
        (
            "up_title",
            "up_detail",
            "down_title",
            "down_detail",
            "changed",
            "unchanged",
        ),
        "decisions: tax",
    )
    for key in (
        "up_title",
        "up_detail",
        "down_title",
        "down_detail",
        "changed",
        "unchanged",
    ):
        text(tax.get(key), f"decisions: tax.{key}")
    tax_money = integer(
        tax.get("money_cost", 0), "decisions: tax.money_cost", minimum=0
    )
    tax_mana = integer(
        tax.get("mana_cost", 0), "decisions: tax.mana_cost", minimum=0
    )
    if tax_money == 0 and tax_mana == 0:
        raise ValueError("decisions: tax: налоговое решение должно быть платным")

    develop = mapping(data.get("develop"), "decisions: develop")
    require_keys(develop, ("title", "detail", "cost"), "decisions: develop")
    for key in ("title", "detail", "cost"):
        text(develop.get(key), f"decisions: develop.{key}")

    recruit = mapping(data.get("recruit"), "decisions: recruit")
    require_keys(
        recruit, ("title", "detail", "cost", "mana_suffix"), "decisions: recruit"
    )
    for key in ("title", "detail", "cost", "mana_suffix"):
        text(recruit.get(key), f"decisions: recruit.{key}")

    spell = mapping(data.get("spell"), "decisions: spell")
    require_keys(spell, ("title", "cost", "target"), "decisions: spell")
    for key in ("title", "cost", "target"):
        text(spell.get(key), f"decisions: spell.{key}")

    funding = mapping(data.get("funding"), "decisions: funding")
    funding_keys = (
        "money_cost",
        "mana_cost",
        "increase_title",
        "decrease_title",
        "increase_detail",
        "decrease_detail",
        "changed",
        "max_reason",
        "min_reason",
        "unavailable",
    )
    require_keys(funding, funding_keys, "decisions: funding")
    for key in funding_keys:
        if key in {"money_cost", "mana_cost"}:
            continue
        text(funding.get(key), f"decisions: funding.{key}")
    funding_money = integer(
        funding.get("money_cost", 0),
        "decisions: funding.money_cost",
        minimum=0,
    )
    funding_mana = integer(
        funding.get("mana_cost", 0),
        "decisions: funding.mana_cost",
        minimum=0,
    )
    if funding_money == 0 and funding_mana == 0:
        raise ValueError(
            "decisions: funding: решение о финансировании должно быть платным"
        )

    text(data.get("unknown"), "decisions: unknown")
    category_icons = mapping(
        data.get("category_icons", {}),
        "decisions: category_icons",
        non_empty=False,
    )
    require_string_values(category_icons, "decisions: category_icons")

    purchase = mapping(data.get("purchase"), "decisions: purchase")
    purchase = {
        **purchase,
        "items": _parse_purchase_items(purchase.get("items")),
    }
    return {
        **data,
        "funding": {
            **funding,
            "money_cost": funding_money,
            "mana_cost": funding_mana,
        },
        "purchase": purchase,
    }


DECISIONS = load_validated(
    "decisions",
    DEFAULT_DECISIONS,
    _parse_decisions,
    fallback_note="Используются встроенные решения.",
)
CATEGORY_ORDER = tuple(str(item) for item in DECISIONS["category_order"])
_CATEGORIES = {
    str(key): str(value) for key, value in DECISIONS["categories"].items()
}
CATEGORY_ICONS: dict[str, str] = {
    str(key): str(value)
    for key, value in DECISIONS.get("category_icons", {}).items()
}


def category_icon(category: str) -> str:
    """Имя значка категории решений из конфига (или пустая строка)."""

    return CATEGORY_ICONS.get(category, "")


_TAX = DECISIONS["tax"]
_DEVELOP = DECISIONS["develop"]
_RECRUIT = DECISIONS["recruit"]
_SPELL = DECISIONS["spell"]
_FUNDING = DECISIONS["funding"]
_COST_FORMATS = DECISIONS["cost_formats"]
_PURCHASE_ITEMS: list[dict[str, Any]] = list(DECISIONS["purchase"]["items"])
_PURCHASE_BY_KEY: dict[str, dict[str, Any]] = {
    str(item["key"]): item for item in _PURCHASE_ITEMS
}


@dataclass(frozen=True)
class Decision:
    """Готовое к показу решение с ценой, причиной и действием."""

    key: str
    category: str
    title: str
    detail: str
    cost_text: str
    enabled: bool
    reason: str
    action: str
    target: str | None = None
    amount: float = 0.0
    icon: str = ""


def _format_cost(money: int, mana: int) -> str:
    """Единый формат цены из ``decisions.json → cost_formats``."""

    if money and mana:
        return render(
            _COST_FORMATS["both"], money=money, mana=mana
        )
    if money:
        return render(_COST_FORMATS["money"], money=money)
    if mana:
        return render(_COST_FORMATS["mana"], mana=mana)
    return ""


def _affordability_reason(
    state: GameState, money_cost: int, mana_cost: int
) -> str:
    """Причина, по которой не хватает средств на решение (или пусто)."""

    if money_cost and state.metrics.money < money_cost:
        return render(rules.REASONS["not_enough_gold"], cost=money_cost)
    if mana_cost and state.metrics.mana < mana_cost:
        return render(rules.REASONS["not_enough_mana"], cost=mana_cost)
    return ""


def _spend(state: GameState, money_cost: int, mana_cost: int) -> None:
    """Списывает цену решения; вызывающий уже проверил достаточность."""

    if money_cost:
        state.metrics.spend_money(money_cost)
    if mana_cost:
        state.metrics.spend_mana(mana_cost)


def _tax_income_at(state: GameState, rate: float) -> int:
    return sum(province.tax_income(rate) for province in state.player_provinces)


def _tax_decisions(state: GameState) -> list[Decision]:
    decisions: list[Decision] = []
    current_income = state.tax_income_preview()
    money_cost = int(_TAX.get("money_cost", 0))
    mana_cost = int(_TAX.get("mana_cost", 0))
    cost_text = _format_cost(money_cost, mana_cost)
    reason = _affordability_reason(state, money_cost, mana_cost)

    if state.tax_rate < _TAX["up_below"]:
        new_rate = round(state.tax_rate + _TAX["step"], 2)
        new_income = _tax_income_at(state, new_rate)
        decisions.append(
            Decision(
                key="tax_up",
                category=_CATEGORIES["tax"],
                title=render(_TAX["up_title"], percent=round(new_rate * 100)),
                detail=render(
                    _TAX["up_detail"],
                    current=current_income,
                    new=new_income,
                ),
                cost_text=cost_text,
                enabled=not reason,
                reason=reason,
                action="tax",
                amount=_TAX["step"],
            )
        )
    if state.tax_rate > _TAX["down_above"]:
        new_rate = round(state.tax_rate - _TAX["step"], 2)
        new_income = _tax_income_at(state, new_rate)
        decisions.append(
            Decision(
                key="tax_down",
                category=_CATEGORIES["tax"],
                title=render(_TAX["down_title"], percent=round(new_rate * 100)),
                detail=render(
                    _TAX["down_detail"],
                    current=current_income,
                    new=new_income,
                ),
                cost_text=cost_text,
                enabled=not reason,
                reason=reason,
                action="tax",
                amount=-_TAX["step"],
            )
        )
    return decisions


def _province_decisions(state: GameState) -> list[Decision]:
    decisions: list[Decision] = []
    for province in state.player_provinces:
        if province.development >= rules.DEVELOP_MAX:
            continue
        cost = state.develop_cost(province)
        before = province.tax_income(state.tax_rate)
        after = round(
            province.income
            * state.tax_rate
            * (1 + rules.DEVELOP_INCOME_BONUS * province.development)
        )
        reason = state.build_block_reason(province)
        decisions.append(
            Decision(
                key=f"develop:{province.key}",
                category=_CATEGORIES["develop"],
                title=render(_DEVELOP["title"], name=province.name),
                detail=render(
                    _DEVELOP["detail"],
                    level=province.development,
                    next=province.development + 1,
                    turns=rules.DEVELOP_BUILD_TURNS,
                    before=before,
                    after=after,
                ),
                cost_text=render(_DEVELOP["cost"], cost=cost),
                enabled=not reason,
                reason=reason,
                action="develop",
                target=province.key,
            )
        )
    return decisions


def _army_decisions(state: GameState) -> list[Decision]:
    decisions: list[Decision] = []
    for key, unit in UNITS.items():
        reason = state.recruit_block_reason(key)
        manpower = ", ".join(
            f"{amount} {MANPOWER_LABELS.get(kind, kind).lower()}"
            for kind, amount in unit.manpower_cost.items()
        )
        cost = _format_cost(
            state.inflated_money(unit.money_cost), unit.mana_cost
        )
        decisions.append(
            Decision(
                key=f"recruit:{key}",
                category=_CATEGORIES["recruit"],
                title=render(_RECRUIT["title"], unit=unit.name),
                detail=render(
                    _RECRUIT["detail"],
                    description=unit.description,
                    manpower=manpower,
                    upkeep=unit.upkeep,
                ),
                cost_text=cost,
                enabled=not reason,
                reason=reason,
                action="recruit",
                target=key,
                icon=unit.icon,
            )
        )
    return decisions


def _spell_decisions(state: GameState) -> list[Decision]:
    decisions: list[Decision] = []
    target = state.nations.get(state.spell_target)
    target_name = target.name if target is not None else ""
    for key, spell in SPELLS.items():
        reason = state.spell_block_reason(key)
        detail = spell.description
        if spell.hits_enemy and target_name:
            detail = f"{detail} {render(_SPELL['target'], name=target_name)}"
        decisions.append(
            Decision(
                key=f"spell:{key}",
                category=_CATEGORIES["spell"],
                title=render(_SPELL["title"], name=spell.name),
                detail=detail,
                cost_text=render(_SPELL["cost"], cost=spell.cost),
                enabled=not reason,
                reason=reason,
                action="spell",
                target=key,
                icon=spell.icon,
            )
        )
    return decisions


def _funding_decisions(state: GameState, step: int = 1) -> list[Decision]:
    """Решения об изменении финансирования ведомств.

    Разово списывается административная цена решения за каждый шаг
    (``step``), а само содержание ведомства затем удерживается каждый ход
    из казны. Шаг ограничен правилами ``institutions.json → funding``;
    у границы диапазона он уменьшается до оставшегося числа уровней.
    """

    decisions: list[Decision] = []
    rules = institutions_cfg.CATALOG.funding
    step = max(rules.step_min, min(rules.step_max, int(step)))
    base_money = int(_FUNDING["money_cost"])
    base_mana = int(_FUNDING["mana_cost"])
    for card in institutions_cfg.CATALOG.funded_cards():
        funding = card.funding
        assert funding is not None
        current = state.institution_funding.get(
            card.key, rules.initial_level
        )
        if current < rules.max_level:
            next_level = min(current + step, rules.max_level)
            actual = next_level - current
            money_cost = base_money * actual
            mana_cost = base_mana * actual
            block_reason = _affordability_reason(state, money_cost, mana_cost)
            decisions.append(
                Decision(
                    key=f"funding:{card.key}:up",
                    category=_CATEGORIES["funding"],
                    title=render(
                        _FUNDING["increase_title"], name=card.name
                    ),
                    detail=render(
                        _FUNDING["increase_detail"],
                        level=current,
                        next=next_level,
                        max_level=rules.max_level,
                        upkeep=funding.upkeep_for(current),
                        next_upkeep=funding.upkeep_for(next_level),
                        effects=institutions_cfg.funding_effect_text(
                            card, next_level
                        ),
                    ),
                    cost_text=_format_cost(money_cost, mana_cost),
                    enabled=not block_reason,
                    reason=block_reason,
                    action="funding",
                    target=card.key,
                    amount=float(actual),
                    icon=card.icon,
                )
            )
        if current > rules.min_level:
            next_level = max(current - step, rules.min_level)
            actual = current - next_level
            money_cost = base_money * actual
            mana_cost = base_mana * actual
            block_reason = _affordability_reason(state, money_cost, mana_cost)
            decisions.append(
                Decision(
                    key=f"funding:{card.key}:down",
                    category=_CATEGORIES["funding"],
                    title=render(
                        _FUNDING["decrease_title"], name=card.name
                    ),
                    detail=render(
                        _FUNDING["decrease_detail"],
                        level=current,
                        next=next_level,
                        max_level=rules.max_level,
                        upkeep=funding.upkeep_for(current),
                        next_upkeep=funding.upkeep_for(next_level),
                        effects=institutions_cfg.funding_effect_text(
                            card, next_level
                        ),
                    ),
                    cost_text=_format_cost(money_cost, mana_cost),
                    enabled=not block_reason,
                    reason=block_reason,
                    action="funding",
                    target=card.key,
                    amount=-float(actual),
                    icon=card.icon,
                )
            )
    return decisions


def _purchase_decisions(state: GameState) -> list[Decision]:
    """Платные указы из ``decisions.json → purchase.items``."""

    decisions: list[Decision] = []
    for item in _PURCHASE_ITEMS:
        money_cost = int(item["money_cost"])
        mana_cost = int(item["mana_cost"])
        reason = _affordability_reason(state, money_cost, mana_cost)
        decisions.append(
            Decision(
                key=f"purchase:{item['key']}",
                category=_CATEGORIES["purchase"],
                title=str(item["title"]),
                detail=str(item["description"]),
                cost_text=_format_cost(money_cost, mana_cost),
                enabled=not reason,
                reason=reason,
                action="purchase",
                target=str(item["key"]),
                icon=str(item.get("icon", "")),
            )
        )
    return decisions


def available_decisions(
    state: GameState, *, funding_step: int = 1, step: int | None = None
) -> list[Decision]:
    """Собирает и сортирует решения по категориям.

    ``funding_step`` задаёт шаг изменения финансирования ведомств (по
    умолчанию один уровень, как в обычном списке решений); ``step`` —
    короткий псевдоним для того же параметра.
    """

    if step is not None:
        funding_step = int(step)
    decisions = [
        *_tax_decisions(state),
        *_province_decisions(state),
        *_army_decisions(state),
        *_spell_decisions(state),
        *_funding_decisions(state, funding_step),
        *_purchase_decisions(state),
    ]
    order = {category: index for index, category in enumerate(CATEGORY_ORDER)}
    decisions.sort(key=lambda item: order.get(item.category, len(order)))
    return decisions


def enabled_decisions(state: GameState) -> list[Decision]:
    """Только те решения, которые можно выполнить сейчас."""

    return [decision for decision in available_decisions(state) if decision.enabled]


def _execute_purchase(state: GameState, item: dict[str, Any]) -> tuple[bool, str]:
    """Списывает цену указа и применяет его эффект."""

    money_cost = int(item["money_cost"])
    mana_cost = int(item["mana_cost"])
    reason = _affordability_reason(state, money_cost, mana_cost)
    if reason:
        return False, reason
    _spend(state, money_cost, mana_cost)
    effect = item["effect"]
    context: dict[str, Any] = {
        "money": int(effect.get("money", 0)),
        "mana": int(effect.get("mana", 0)),
    }
    if effect.get("manpower"):
        gain = {str(kind): int(value) for kind, value in effect["manpower"].items()}
        state.metrics.add_manpower(gain)
        context.update(gain)
    if effect.get("population_loss"):
        target = max(
            (province for province in state.provinces if not province.is_player),
            key=lambda province: province.income,
            default=None,
        )
        context["where"] = target.name if target is not None else ""
        if target is not None:
            loss = min(target.population, int(effect["population_loss"]))
            target.population -= loss
            context["population_loss"] = loss
    if context["money"]:
        state.metrics.money += context["money"]
    if context["mana"]:
        state.metrics.mana += context["mana"]
    message = render(str(item["message"]), **context)
    state.log.append(message)
    return True, message


def _execute_funding(
    state: GameState, decision: Decision
) -> tuple[bool, str]:
    """Меняет уровень финансирования ведомства за разовую плату."""

    card = institutions_cfg.CATALOG.card(decision.target or "")
    if card is None or card.funding is None:
        return False, _FUNDING["unavailable"]
    rules = institutions_cfg.CATALOG.funding
    current = state.institution_funding.get(card.key, rules.initial_level)
    step = abs(int(decision.amount)) or 1
    step = max(rules.step_min, min(rules.step_max, step))
    delta = 1 if decision.amount >= 0 else -1
    new_level = current + delta * step
    if new_level > rules.max_level:
        return False, _FUNDING["max_reason"]
    if new_level < rules.min_level:
        return False, _FUNDING["min_reason"]
    money_cost = int(_FUNDING["money_cost"]) * step
    mana_cost = int(_FUNDING["mana_cost"]) * step
    reason = _affordability_reason(state, money_cost, mana_cost)
    if reason:
        return False, reason
    _spend(state, money_cost, mana_cost)
    state.ensure_funding()
    state.institution_funding[card.key] = new_level
    message = render(
        _FUNDING["changed"],
        name=card.name,
        level=new_level,
        max_level=rules.max_level,
        upkeep=card.funding.upkeep_for(new_level),
    )
    state.log.append(message)
    return True, message


def execute_decision(state: GameState, decision: Decision) -> tuple[bool, str]:
    """Выполняет решение и возвращает (успех, сообщение для игрока)."""

    if decision.action == "tax":
        money_cost = int(_TAX.get("money_cost", 0))
        mana_cost = int(_TAX.get("mana_cost", 0))
        reason = _affordability_reason(state, money_cost, mana_cost)
        if reason:
            return False, reason
        previous = state.tax_rate
        state.set_tax_rate(previous + decision.amount)
        if abs(state.tax_rate - previous) < 1e-9:
            return False, _TAX["unchanged"]
        _spend(state, money_cost, mana_cost)
        message = render(
            _TAX["changed"],
            before=round(previous * 100),
            after=round(state.tax_rate * 100),
        )
        state.log.append(message)
        return True, message

    if decision.action == "develop":
        return state.develop_province(decision.target or "")

    if decision.action == "recruit":
        return state.recruit(decision.target or "")

    if decision.action == "spell":
        return state.cast_spell(decision.target or "")

    if decision.action == "funding":
        return _execute_funding(state, decision)

    if decision.action == "purchase":
        item = _PURCHASE_BY_KEY.get(decision.target or "")
        if item is None:
            return False, DECISIONS["unknown"]
        return _execute_purchase(state, item)

    return False, DECISIONS["unknown"]
