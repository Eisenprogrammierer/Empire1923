"""Ключевые ведомства Империи: парламент, правительство, суд, прокуратура и Синод.

Содержимое вкладок, карточек, подписей и фактов живёт в
``configs/institutions.json``; упакованный снимок
``game/defaults/institutions.json`` служит безопасным фоллбеком. Модуль не
зависит от pygame: он только разбирает и проверяет схему, а также собирает
контекст показателей державы для шаблонов.
"""

from __future__ import annotations

from collections.abc import Mapping
from dataclasses import dataclass
from typing import TYPE_CHECKING, Any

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
from game.world.nations import NATIONS

if TYPE_CHECKING:
    from game.campaign.state import GameState

DEFAULT_INSTITUTIONS_DATA: dict[str, Any] = load_packaged("institutions")

_TOP_KEYS = frozenset({"screen", "funding", "initial_tab", "tabs"})
_FUNDING_EFFECT_KEYS = frozenset(
    {"army_power_bonus", "wellbeing", "prestige", "expense_reduction"}
)
_SCREEN_KEYS = (
    "title",
    "header",
    "subtitle",
    "summary_title",
    "state_hint",
    "scroll_hint",
    "empty",
    "no_game",
)
_TAB_KEYS = frozenset({"key", "title", "subtitle", "icon", "summary", "groups"})
_GROUP_KEYS = frozenset({"title", "description", "columns", "cards"})
_CARD_KEYS = frozenset(
    {
        "key",
        "name",
        "subtitle",
        "icon",
        "description",
        "facts",
        "stats",
        "funding",
        "action",
        "action_label",
    }
)
_FACT_KEYS = frozenset({"label", "value"})
_FUNDING_CARD_KEYS = frozenset({"upkeep", "effects"})
_FUNDING_RULE_KEYS = (
    "min_level",
    "max_level",
    "initial_level",
    "step_min",
    "step_max",
    "step_default",
    "max_expense_reduction",
    "mana_per_wellbeing",
    "mana_per_prestige",
    "effect_order",
    "effect_labels",
    "effect_formats",
    "effects_separator",
    "funding_label",
    "effect_label",
    "level_format",
    "upkeep_format",
    "funded_format",
    "free_label",
    "no_effect_label",
    "decrease_label",
    "increase_label",
    "step_cost_format",
    "step_label",
    "step_placeholder",
)


@dataclass(frozen=True)
class FundingRules:
    """Правила и подписи финансирования ведомств из JSON."""

    min_level: int
    max_level: int
    initial_level: int
    step_min: int
    step_max: int
    step_default: int
    max_expense_reduction: float
    mana_per_wellbeing: float
    mana_per_prestige: float
    effect_order: tuple[str, ...]
    effect_labels: dict[str, str]
    effect_formats: dict[str, str]
    effects_separator: str
    funding_label: str
    effect_label: str
    level_format: str
    upkeep_format: str
    funded_format: str
    free_label: str
    no_effect_label: str
    decrease_label: str
    increase_label: str
    step_cost_format: str
    step_label: str
    step_placeholder: str


@dataclass(frozen=True)
class InstitutionFunding:
    """Финансирование одного ведомства: содержание за уровень и эффекты."""

    upkeep: int
    effects: dict[str, float]

    def upkeep_for(self, level: int) -> int:
        """Содержание ведомства за ход при указанном уровне."""

        return max(0, int(level)) * self.upkeep


@dataclass(frozen=True)
class InstitutionFact:
    """Строка «показатель — значение» в карточке ведомства."""

    label: str
    value: str

    def render(self, context: Mapping[str, Any]) -> tuple[str, str]:
        """Подставляет показатели державы в подпись и значение."""

        return (
            render(self.label, **context),
            render(self.value, **context),
        )


@dataclass(frozen=True)
class InstitutionCard:
    """Карточка ведомства, палаты или министерства."""

    key: str
    name: str
    subtitle: str
    icon: str
    description: str
    facts: tuple[InstitutionFact, ...]
    stats: tuple[InstitutionFact, ...] = ()
    funding: InstitutionFunding | None = None
    action: str = ""
    action_label: str = ""

    def rendered(
        self,
        context: Mapping[str, Any],
        funding_level: int | None = None,
    ) -> dict[str, Any]:
        """Тексты карточки с подставленными показателями державы.

        Если у карточки есть финансирование и передан его уровень, к фактам
        добавляются строки «Финансирование» и «Эффект».
        """

        facts = [fact.render(context) for fact in self.facts]
        stats = [stat.render(context) for stat in self.stats]
        if funding_level is not None and self.funding is not None:
            facts.extend(funding_card_facts(self, funding_level))
        return {
            "key": self.key,
            "name": render(self.name, **context),
            "subtitle": render(self.subtitle, **context),
            "icon": self.icon,
            "description": render(self.description, **context),
            "facts": facts,
            "stats": stats,
        }


@dataclass(frozen=True)
class InstitutionGroup:
    """Группа однотипных ведомств (палаты, республиканские/провинциальные)."""

    title: str
    description: str
    columns: int
    cards: tuple[InstitutionCard, ...]


@dataclass(frozen=True)
class InstitutionTab:
    """Вкладка ключевого ведомства со сводкой и группами карточек."""

    key: str
    title: str
    subtitle: str
    icon: str
    summary: str
    groups: tuple[InstitutionGroup, ...]


@dataclass(frozen=True)
class InstitutionCatalog:
    """Проверенный справочник вкладок и карточек ведомств."""

    screen: dict[str, str]
    funding: FundingRules
    initial_tab: str
    tabs: tuple[InstitutionTab, ...]

    def tab(self, key: str) -> InstitutionTab:
        """Вкладка по ключу."""

        for tab in self.tabs:
            if tab.key == key:
                return tab
        raise KeyError(key)

    @property
    def tab_keys(self) -> tuple[str, ...]:
        """Ключи вкладок в порядке JSON."""

        return tuple(tab.key for tab in self.tabs)

    def funded_cards(self) -> tuple[InstitutionCard, ...]:
        """Все ведомства, доступные для финансирования, в порядке JSON."""

        cards: list[InstitutionCard] = []
        for tab in self.tabs:
            for group in tab.groups:
                cards.extend(
                    card for card in group.cards if card.funding is not None
                )
        return tuple(cards)

    def card(self, key: str) -> InstitutionCard | None:
        """Карточка ведомства по ключу или ``None``."""

        for tab in self.tabs:
            for group in tab.groups:
                for card in group.cards:
                    if card.key == key:
                        return card
        return None


def _parse_screen(raw: Any) -> dict[str, str]:
    data = mapping(raw, "institutions: screen")
    require_keys(data, _SCREEN_KEYS, "institutions: screen")
    unknown = sorted(set(data) - set(_SCREEN_KEYS))
    if unknown:
        raise ValueError(
            f"institutions: screen: неизвестные поля {', '.join(unknown)}"
        )
    return {
        key: text(data[key], f"institutions: screen.{key}")
        for key in _SCREEN_KEYS
    }


def _parse_fact(raw: Any, where: str) -> InstitutionFact:
    data = mapping(raw, where)
    require_keys(data, ("label", "value"), where)
    unknown = sorted(set(data) - _FACT_KEYS)
    if unknown:
        raise ValueError(f"{where}: неизвестные поля {', '.join(unknown)}")
    return InstitutionFact(
        label=text(data["label"], f"{where}.label"),
        value=text(data["value"], f"{where}.value"),
    )


def _parse_funding_rules(raw: Any) -> FundingRules:
    """Проверяет общие правила финансирования ведомств."""

    where = "institutions: funding"
    data = mapping(raw, where, non_empty=False)
    require_keys(data, _FUNDING_RULE_KEYS, where)
    unknown = sorted(set(data) - set(_FUNDING_RULE_KEYS))
    if unknown:
        raise ValueError(f"{where}: неизвестные поля {', '.join(unknown)}")
    min_level = integer(data["min_level"], f"{where}.min_level", minimum=0)
    max_level = integer(
        data["max_level"], f"{where}.max_level", minimum=min_level
    )
    initial_level = integer(
        data["initial_level"],
        f"{where}.initial_level",
        minimum=min_level,
        maximum=max_level,
    )
    if max_level == min_level:
        raise ValueError(f"{where}: диапазон уровней не должен быть пустым")
    step_min = integer(data["step_min"], f"{where}.step_min", minimum=1)
    step_max = integer(
        data["step_max"], f"{where}.step_max", minimum=step_min
    )
    if step_max > max_level - min_level:
        raise ValueError(
            f"{where}.step_max: шаг не может превышать диапазон уровней"
        )
    step_default = integer(
        data["step_default"],
        f"{where}.step_default",
        minimum=step_min,
        maximum=step_max,
    )
    max_expense_reduction = number(
        data["max_expense_reduction"],
        f"{where}.max_expense_reduction",
        minimum=0.0,
        maximum=1.0,
    )
    mana_per_wellbeing = number(
        data["mana_per_wellbeing"],
        f"{where}.mana_per_wellbeing",
        minimum=0.0,
    )
    mana_per_prestige = number(
        data["mana_per_prestige"],
        f"{where}.mana_per_prestige",
        minimum=0.0,
    )
    effect_order = string_sequence(
        data["effect_order"], f"{where}.effect_order"
    )
    if len(effect_order) != len(set(effect_order)):
        raise ValueError(f"{where}.effect_order: эффекты повторяются")
    unsupported = sorted(set(effect_order) - _FUNDING_EFFECT_KEYS)
    if unsupported:
        raise ValueError(
            f"{where}.effect_order: неизвестные эффекты {', '.join(unsupported)}"
        )
    effect_labels = mapping(
        data["effect_labels"], f"{where}.effect_labels"
    )
    effect_formats = mapping(
        data["effect_formats"], f"{where}.effect_formats"
    )
    for section, name in (
        (effect_labels, "effect_labels"),
        (effect_formats, "effect_formats"),
    ):
        require_keys(section, effect_order, f"{where}.{name}")
        if set(section) != set(effect_order):
            extra = sorted(set(section) - set(effect_order))
            raise ValueError(
                f"{where}.{name}: лишние ключи {', '.join(extra)}"
            )
        require_string_values(section, f"{where}.{name}")
    return FundingRules(
        min_level=min_level,
        max_level=max_level,
        initial_level=initial_level,
        step_min=step_min,
        step_max=step_max,
        step_default=step_default,
        max_expense_reduction=max_expense_reduction,
        mana_per_wellbeing=mana_per_wellbeing,
        mana_per_prestige=mana_per_prestige,
        effect_order=tuple(effect_order),
        effect_labels={
            key: str(effect_labels[key]) for key in effect_order
        },
        effect_formats={
            key: str(effect_formats[key]) for key in effect_order
        },
        effects_separator=text(
            data["effects_separator"], f"{where}.effects_separator"
        ),
        funding_label=text(
            data["funding_label"], f"{where}.funding_label"
        ),
        effect_label=text(data["effect_label"], f"{where}.effect_label"),
        level_format=text(data["level_format"], f"{where}.level_format"),
        upkeep_format=text(data["upkeep_format"], f"{where}.upkeep_format"),
        funded_format=text(data["funded_format"], f"{where}.funded_format"),
        free_label=text(data["free_label"], f"{where}.free_label"),
        no_effect_label=text(
            data["no_effect_label"], f"{where}.no_effect_label"
        ),
        decrease_label=text(
            data["decrease_label"], f"{where}.decrease_label"
        ),
        increase_label=text(
            data["increase_label"], f"{where}.increase_label"
        ),
        step_cost_format=text(
            data["step_cost_format"], f"{where}.step_cost_format"
        ),
        step_label=text(data["step_label"], f"{where}.step_label"),
        step_placeholder=text(
            data["step_placeholder"], f"{where}.step_placeholder"
        ),
    )


def _parse_funding(raw: Any, where: str) -> InstitutionFunding:
    """Проверяет блок финансирования конкретного ведомства."""

    data = mapping(raw, where)
    require_keys(data, sorted(_FUNDING_CARD_KEYS), where)
    unknown = sorted(set(data) - _FUNDING_CARD_KEYS)
    if unknown:
        raise ValueError(f"{where}: неизвестные поля {', '.join(unknown)}")
    upkeep = integer(data["upkeep"], f"{where}.upkeep", minimum=1)
    raw_effects = mapping(data["effects"], f"{where}.effects")
    effects: dict[str, float] = {}
    for name, value in raw_effects.items():
        if name not in _FUNDING_EFFECT_KEYS:
            raise ValueError(
                f"{where}.effects: неизвестный эффект «{name}»"
            )
        maximum = 1.0 if name == "expense_reduction" else None
        amount = number(
            value,
            f"{where}.effects.{name}",
            minimum=0.0,
            maximum=maximum,
        )
        if amount > 0:
            effects[name] = amount
    if not effects:
        raise ValueError(f"{where}.effects: нужен хотя бы один эффект > 0")
    return InstitutionFunding(upkeep=upkeep, effects=effects)


def _parse_card(raw: Any, where: str) -> InstitutionCard:
    data = mapping(raw, where)
    require_keys(
        data,
        _CARD_KEYS
        - {
            "subtitle",
            "icon",
            "facts",
            "stats",
            "funding",
            "action",
            "action_label",
        },
        where,
    )
    unknown = sorted(set(data) - _CARD_KEYS)
    if unknown:
        raise ValueError(f"{where}: неизвестные поля {', '.join(unknown)}")
    raw_facts = sequence(data.get("facts", []), f"{where}.facts", non_empty=False)
    facts = tuple(
        _parse_fact(item, f"{where}.facts[{index}]")
        for index, item in enumerate(raw_facts)
    )
    raw_stats = sequence(data.get("stats", []), f"{where}.stats", non_empty=False)
    stats = tuple(
        _parse_fact(item, f"{where}.stats[{index}]")
        for index, item in enumerate(raw_stats)
    )
    card_funding = (
        _parse_funding(data["funding"], f"{where}.funding")
        if "funding" in data
        else None
    )
    action = text(data.get("action", ""), f"{where}.action", allow_empty=True)
    action_label = text(
        data.get("action_label", ""),
        f"{where}.action_label",
        allow_empty=True,
    )
    if action and not action_label:
        raise ValueError(f"{where}: для action нужен action_label")
    if action_label and not action:
        raise ValueError(f"{where}: action_label задан без action")
    return InstitutionCard(
        key=text(data["key"], f"{where}.key"),
        name=text(data["name"], f"{where}.name"),
        subtitle=text(
            data.get("subtitle", ""),
            f"{where}.subtitle",
            allow_empty=True,
        ),
        icon=text(data.get("icon", ""), f"{where}.icon", allow_empty=True),
        description=text(data["description"], f"{where}.description"),
        facts=facts,
        stats=stats,
        funding=card_funding,
        action=action,
        action_label=action_label,
    )


def _parse_group(raw: Any, where: str) -> tuple[InstitutionGroup, list[str]]:
    data = mapping(raw, where)
    require_keys(data, ("title", "description", "cards"), where)
    unknown = sorted(set(data) - _GROUP_KEYS)
    if unknown:
        raise ValueError(f"{where}: неизвестные поля {', '.join(unknown)}")
    columns = integer(
        data.get("columns", 2),
        f"{where}.columns",
        minimum=1,
        maximum=3,
    )
    raw_cards = sequence(data["cards"], f"{where}.cards")
    cards: list[InstitutionCard] = []
    seen: list[str] = []
    for index, raw_card in enumerate(raw_cards):
        card = _parse_card(raw_card, f"{where}.cards[{index}]")
        if card.key in seen:
            raise ValueError(
                f"{where}: карточка «{card.key}» повторяется"
            )
        seen.append(card.key)
        cards.append(card)
    return (
        InstitutionGroup(
            title=text(data["title"], f"{where}.title"),
            description=text(
                data["description"], f"{where}.description"
            ),
            columns=columns,
            cards=tuple(cards),
        ),
        seen,
    )


def _parse_tab(raw: Any, where: str) -> tuple[InstitutionTab, list[str]]:
    data = mapping(raw, where)
    require_keys(data, _TAB_KEYS - {"subtitle", "icon", "summary"}, where)
    unknown = sorted(set(data) - _TAB_KEYS)
    if unknown:
        raise ValueError(f"{where}: неизвестные поля {', '.join(unknown)}")
    raw_groups = sequence(data["groups"], f"{where}.groups")
    groups: list[InstitutionGroup] = []
    card_keys: list[str] = []
    for index, raw_group in enumerate(raw_groups):
        group, keys = _parse_group(raw_group, f"{where}.groups[{index}]")
        for key in keys:
            if key in card_keys:
                raise ValueError(
                    f"{where}: карточка «{key}» повторяется на вкладке"
                )
        card_keys.extend(keys)
        groups.append(group)
    return (
        InstitutionTab(
            key=text(data["key"], f"{where}.key"),
            title=text(data["title"], f"{where}.title"),
            subtitle=text(
                data.get("subtitle", ""),
                f"{where}.subtitle",
                allow_empty=True,
            ),
            icon=text(data.get("icon", ""), f"{where}.icon", allow_empty=True),
            summary=text(
                data.get("summary", ""),
                f"{where}.summary",
                allow_empty=True,
            ),
            groups=tuple(groups),
        ),
        card_keys,
    )


def _parse_catalog(data: dict[str, Any]) -> InstitutionCatalog:
    """Разбирает и проверяет JSON-описание ведомств."""

    mapping(data, "institutions")
    require_keys(data, sorted(_TOP_KEYS), "institutions")
    unknown = sorted(set(data) - _TOP_KEYS)
    if unknown:
        raise ValueError(
            f"institutions: неизвестные поля {', '.join(unknown)}"
        )
    screen = _parse_screen(data["screen"])
    funding = _parse_funding_rules(data["funding"])
    initial_tab = text(data["initial_tab"], "institutions: initial_tab")
    raw_tabs = sequence(data["tabs"], "institutions: tabs")
    tabs: list[InstitutionTab] = []
    seen_tabs: list[str] = []
    seen_cards: list[str] = []
    for index, raw_tab in enumerate(raw_tabs):
        tab, card_keys = _parse_tab(raw_tab, f"institutions: tabs[{index}]")
        if tab.key in seen_tabs:
            raise ValueError(
                f"institutions: вкладка «{tab.key}» повторяется"
            )
        for key in card_keys:
            if key in seen_cards:
                raise ValueError(
                    f"institutions: карточка «{key}» повторяется"
                )
        seen_tabs.append(tab.key)
        seen_cards.extend(card_keys)
        tabs.append(tab)
    if initial_tab not in seen_tabs:
        raise ValueError(
            f"institutions: initial_tab «{initial_tab}» отсутствует в tabs"
        )
    return InstitutionCatalog(
        screen=screen,
        funding=funding,
        initial_tab=initial_tab,
        tabs=tuple(tabs),
    )


CATALOG = load_validated(
    "institutions",
    DEFAULT_INSTITUTIONS_DATA,
    _parse_catalog,
    fallback_note="Используются встроенные сведения о ведомствах.",
)


def _format_people(value: int) -> str:
    """Численность с пробелами между разрядами."""

    return f"{int(value):,}".replace(",", " ")


def _format_effect_number(value: float) -> str:
    """Аккуратное число эффекта: целые без дробной части, иначе 0.1."""

    rounded = round(float(value), 2)
    if abs(rounded - round(rounded)) < 1e-9:
        return str(round(rounded))
    return f"{rounded:.2f}".rstrip("0").rstrip(".")


def default_funding_levels() -> dict[str, int]:
    """Начальные уровни финансирования для всех платных ведомств."""

    initial = CATALOG.funding.initial_level
    return {card.key: initial for card in CATALOG.funded_cards()}


def clamp_funding_level(level: int) -> int:
    """Ограничивает уровень финансирования допустимыми границами."""

    rules = CATALOG.funding
    return max(rules.min_level, min(rules.max_level, int(level)))


def funding_upkeep(levels: Mapping[str, int]) -> int:
    """Суммарное содержание финансируемых ведомств за ход."""

    rules = CATALOG.funding
    total = 0
    for card in CATALOG.funded_cards():
        assert card.funding is not None
        raw = levels.get(card.key, rules.initial_level)
        if isinstance(raw, bool) or not isinstance(raw, int):
            raw = rules.initial_level
        total += card.funding.upkeep_for(clamp_funding_level(raw))
    return total


def funding_effects(levels: Mapping[str, int]) -> dict[str, float]:
    """Суммарные эффекты ведомств по всем направлениям."""

    rules = CATALOG.funding
    totals = {name: 0.0 for name in rules.effect_order}
    for card in CATALOG.funded_cards():
        assert card.funding is not None
        raw = levels.get(card.key, rules.initial_level)
        if isinstance(raw, bool) or not isinstance(raw, int):
            raw = rules.initial_level
        level = clamp_funding_level(raw)
        if level <= 0:
            continue
        for name, value in card.funding.effects.items():
            if name in totals:
                totals[name] += value * level
    return totals


def funding_mana_bonus(levels: Mapping[str, int]) -> int:
    """Прибавка маны за ход от благополучия народа и престижа державы."""

    rules = CATALOG.funding
    effects = funding_effects(levels)
    raw = (
        effects.get("wellbeing", 0.0) * rules.mana_per_wellbeing
        + effects.get("prestige", 0.0) * rules.mana_per_prestige
    )
    return max(0, round(raw))


def funding_expense_reduction(levels: Mapping[str, int]) -> float:
    """Доля экономии общих расходов благодаря эффективной работе ведомств."""

    rules = CATALOG.funding
    value = funding_effects(levels).get("expense_reduction", 0.0)
    return max(0.0, min(rules.max_expense_reduction, value))


def funding_effect_text(
    card: InstitutionCard, level: int | None = None
) -> str:
    """Человекочитаемый эффект ведомства при текущем уровне."""

    funding = card.funding
    if funding is None:
        return ""
    rules = CATALOG.funding
    current = (
        rules.initial_level if level is None else clamp_funding_level(level)
    )
    parts: list[str] = []
    for name in rules.effect_order:
        per_level = funding.effects.get(name, 0.0)
        total = per_level * current
        if total <= 1e-9:
            continue
        parts.append(
            render(
                rules.effect_formats[name],
                label=rules.effect_labels[name],
                value=_format_effect_number(total),
                percent=_format_effect_number(total * 100),
            )
        )
    return rules.effects_separator.join(parts) if parts else rules.no_effect_label


def funding_level_text(card: InstitutionCard, level: int) -> str:
    """Строка уровня финансирования ведомства."""

    rules = CATALOG.funding
    return render(
        rules.level_format,
        level=clamp_funding_level(level),
        max_level=rules.max_level,
    )


def funding_status_text(card: InstitutionCard, level: int) -> str:
    """Короткая строка состояния финансирования для карточки ведомства."""

    rules = CATALOG.funding
    current = clamp_funding_level(level)
    if card.funding is None:
        return ""
    cost = card.funding.upkeep_for(current)
    if current <= 0 or cost <= 0:
        return rules.free_label
    return render(
        rules.funded_format,
        level=current,
        max_level=rules.max_level,
        cost=cost,
    )


def funding_upkeep_text(card: InstitutionCard, level: int) -> str:
    """Строка содержания ведомства за ход при уровне ``level``."""

    rules = CATALOG.funding
    if card.funding is None:
        return ""
    current = clamp_funding_level(level)
    cost = card.funding.upkeep_for(current)
    if current <= 0 or cost <= 0:
        return rules.free_label
    return render(rules.upkeep_format, cost=cost)


def funding_card_facts(
    card: InstitutionCard, level: int
) -> list[tuple[str, str]]:
    """Дополнительные строки карточки: финансирование и эффект."""

    if card.funding is None:
        return []
    rules = CATALOG.funding
    return [
        (rules.funding_label, funding_status_text(card, level)),
        (rules.effect_label, funding_effect_text(card, level)),
    ]


def build_context(state: GameState) -> dict[str, str]:
    """Показатели партии для шаблонов ведомств."""

    from game.agents.fsm import build_context as build_council_context
    from game.society import demography as demography_cfg

    context = build_council_context(state)
    context.update(demography_cfg.build_context(state))
    clergy = int(state.metrics.manpower.get("clergy", 0))
    context["clergy"] = _format_people(clergy)
    player = NATIONS.get("player")
    capital_key = player.capital if player is not None else ""
    capital = state.get_province(capital_key) if capital_key else None
    context["capital"] = capital.name if capital is not None else "—"
    return context
