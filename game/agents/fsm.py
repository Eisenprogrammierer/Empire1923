"""Конечный автомат (FSM) для офлайн-советника: сценарии из JSON.

Модуль заменяет обращение к языковой модели заранее заданными переходами и
ответами. Все сценарии, ключевые слова, ветвления, условия и тексты лежат в
``configs/council.json``; код только разбирает схему, переключает состояния и
подставляет текущие показатели державы. Модуль не зависит от pygame.
"""

from __future__ import annotations

import math
from collections.abc import Mapping
from dataclasses import dataclass
from typing import Any

from game.army.units import UNITS
from game.campaign.spells import SPELLS, active_spell_status
from game.campaign.state import STRATEGY_KEYS, STRATEGY_LABELS, GameState
from game.core.content import load_packaged, load_validated, render
from game.core.validation import (
    mapping,
    require_keys,
    sequence,
    string_sequence,
    text,
)
from game.world.nations import nation_name

DEFAULT_COUNCIL_DATA: dict[str, Any] = load_packaged("council")

_TOP_KEYS = frozenset(
    {
        "screen",
        "greeting",
        "initial_state",
        "scenarios",
        "states",
        "global_transitions",
        "fallback",
    }
)
_SCREEN_KEYS = (
    "header",
    "subtitle",
    "placeholder",
    "input_hint",
    "role_user",
    "role_assistant",
    "step_title",
    "suggestions_title",
    "reset_label",
    "side_title",
    "side_mode",
    "side_note",
    "state_line",
    "empty_options",
    "officer_name",
    "officer_rank",
    "send_label",
    "next_label",
)
_SCENARIO_KEYS = frozenset({"key", "label", "entry", "keywords", "description"})
_TRANSITION_KEYS = frozenset({"keywords", "target", "label"})
_STATE_KEYS = frozenset({"label", "lines", "transitions"})
_CONDITION_OPS = frozenset({"<", "<=", ">", ">=", "==", "!="})


def _normalize(value: str) -> str:
    """Нижний регистр без «ё» и лишних пробелов для сопоставления фраз."""

    return " ".join(value.casefold().replace("ё", "е").split())


def _as_number(value: Any) -> float | None:
    """Превращает значение контекста или JSON в число для условий."""

    if isinstance(value, bool) or value is None:
        return None
    if isinstance(value, (int, float)):
        return float(value)
    if isinstance(value, str):
        cleaned = value.replace("\u00a0", "").replace(" ", "").replace("%", "")
        if not cleaned:
            return None
        try:
            return float(cleaned)
        except ValueError:
            return None
    return None


@dataclass(frozen=True)
class FsmCondition:
    """Условие показа строки ответа по показателю из контекста."""

    key: str
    op: str
    value: float | str

    def matches(self, context: Mapping[str, Any]) -> bool:
        """Выполняется ли условие при текущем контексте."""

        left = _as_number(context.get(self.key))
        right_value = context.get(self.value) if isinstance(self.value, str) else self.value
        right = _as_number(right_value)
        if left is None or right is None:
            return False
        if self.op == "<":
            return left < right
        if self.op == "<=":
            return left <= right
        if self.op == ">":
            return left > right
        if self.op == ">=":
            return left >= right
        if self.op == "==":
            return left == right
        return left != right


@dataclass(frozen=True)
class FsmLine:
    """Строка ответа состояния: безусловная или с условием ``when``."""

    text: str
    when: FsmCondition | None = None

    def render(self, context: Mapping[str, Any]) -> str | None:
        """Текст строки или ``None``, если условие не выполнено."""

        if self.when is not None and not self.when.matches(context):
            return None
        return render(self.text, **context)


@dataclass(frozen=True)
class FsmTransition:
    """Переход автомата по ключевым словам в другое состояние."""

    target: str
    keywords: tuple[str, ...]
    label: str = ""

    def matches(self, text: str) -> bool:
        """Подходит ли введённая фраза под ключевые слова перехода."""

        normalized = _normalize(text)
        if not normalized:
            return False
        if any(_normalize(keyword) in normalized for keyword in self.keywords):
            return True
        return bool(self.label) and _normalize(self.label) == normalized


@dataclass(frozen=True)
class FsmScenario:
    """Входная точка заранее предусмотренного сценария советника."""

    key: str
    label: str
    entry: str
    keywords: tuple[str, ...]
    description: str = ""

    def transition(self) -> FsmTransition:
        """Переход из начального состояния к первому шагу сценария."""

        return FsmTransition(target=self.entry, keywords=self.keywords, label=self.label)

    def matches(self, text: str) -> bool:
        """Запускает ли фраза этот сценарий из любого состояния."""

        return self.transition().matches(text)


@dataclass(frozen=True)
class FsmState:
    """Состояние автомата: подпись, строки ответа и переходы."""

    key: str
    label: str
    lines: tuple[FsmLine, ...]
    transitions: tuple[FsmTransition, ...]

    def reply(self, context: Mapping[str, Any]) -> str:
        """Собирает ответ состояния с учётом условий и показателей."""

        rendered = [line.render(context) for line in self.lines]
        return "\n".join(item for item in rendered if item)

    def match(self, user_text: str) -> FsmTransition | None:
        """Первый подходящий переход из этого состояния."""

        for transition in self.transitions:
            if transition.matches(user_text):
                return transition
        return None


@dataclass(frozen=True)
class FsmCatalog:
    """Проверенный справочник состояний, сценариев и текстов советника."""

    screen: dict[str, str]
    greeting: str
    initial_state: str
    scenarios: tuple[FsmScenario, ...]
    states: dict[str, FsmState]
    global_transitions: tuple[FsmTransition, ...]
    fallback: str

    def state(self, key: str) -> FsmState:
        """Состояние по ключу."""

        return self.states[key]

    def scenario_for(self, entry: str) -> FsmScenario | None:
        """Сценарий, начинающийся с указанного состояния, если он есть."""

        for scenario in self.scenarios:
            if scenario.entry == entry:
                return scenario
        return None


def _parse_screen(raw: Any) -> dict[str, str]:
    data = mapping(raw, "council: screen")
    require_keys(data, _SCREEN_KEYS, "council: screen")
    unknown = sorted(set(data) - set(_SCREEN_KEYS))
    if unknown:
        raise ValueError(f"council: screen: неизвестные поля {', '.join(unknown)}")
    return {key: text(data[key], f"council: screen.{key}") for key in _SCREEN_KEYS}


def _parse_transition(raw: Any, where: str) -> FsmTransition:
    data = mapping(raw, where)
    require_keys(data, ("keywords", "target"), where)
    unknown = sorted(set(data) - _TRANSITION_KEYS)
    if unknown:
        raise ValueError(f"{where}: неизвестные поля {', '.join(unknown)}")
    keywords = tuple(
        string_sequence(data["keywords"], f"{where}.keywords")
    )
    target = text(data["target"], f"{where}.target")
    label = text(data.get("label", ""), f"{where}.label", allow_empty=True)
    return FsmTransition(target=target, keywords=keywords, label=label)


def _parse_condition(raw: Any, where: str) -> FsmCondition:
    data = mapping(raw, where)
    require_keys(data, ("key", "op", "value"), where)
    unknown = sorted(set(data) - {"key", "op", "value"})
    if unknown:
        raise ValueError(f"{where}: неизвестные поля {', '.join(unknown)}")
    key = text(data["key"], f"{where}.key")
    op = text(data["op"], f"{where}.op")
    if op not in _CONDITION_OPS:
        raise ValueError(
            f"{where}.op: допустимы только {', '.join(sorted(_CONDITION_OPS))}"
        )
    raw_value = data["value"]
    if isinstance(raw_value, bool) or not isinstance(raw_value, (int, float, str)):
        raise ValueError(f"{where}.value: ожидается число или имя показателя")
    if isinstance(raw_value, str):
        value: float | str = text(raw_value, f"{where}.value")
    else:
        value = float(raw_value)
        if not math.isfinite(value):
            raise ValueError(f"{where}.value: число должно быть конечным")
    return FsmCondition(key=key, op=op, value=value)


def _parse_line(raw: Any, where: str) -> FsmLine:
    if isinstance(raw, str):
        return FsmLine(text=text(raw, where))
    data = mapping(raw, where)
    require_keys(data, ("text",), where)
    unknown = sorted(set(data) - {"when", "text"})
    if unknown:
        raise ValueError(f"{where}: неизвестные поля {', '.join(unknown)}")
    line_text = text(data["text"], f"{where}.text")
    condition = None
    if "when" in data:
        condition = _parse_condition(data["when"], f"{where}.when")
    return FsmLine(text=line_text, when=condition)


def _parse_state(key: str, raw: Any) -> FsmState:
    where = f"council: states.{key}"
    data = mapping(raw, where)
    require_keys(data, ("label", "lines"), where)
    unknown = sorted(set(data) - _STATE_KEYS)
    if unknown:
        raise ValueError(f"{where}: неизвестные поля {', '.join(unknown)}")
    label = text(data["label"], f"{where}.label")
    raw_lines = sequence(data["lines"], f"{where}.lines")
    lines = tuple(
        _parse_line(item, f"{where}.lines[{index}]")
        for index, item in enumerate(raw_lines)
    )
    if not any(line.when is None for line in lines):
        raise ValueError(
            f"{where}: нужна хотя бы одна строка ответа без условия when"
        )
    raw_transitions = sequence(
        data.get("transitions", []),
        f"{where}.transitions",
        non_empty=False,
    )
    transitions = tuple(
        _parse_transition(item, f"{where}.transitions[{index}]")
        for index, item in enumerate(raw_transitions)
    )
    return FsmState(
        key=key,
        label=label,
        lines=lines,
        transitions=transitions,
    )


def _parse_scenario(raw: Any, where: str) -> FsmScenario:
    data = mapping(raw, where)
    require_keys(data, ("key", "label", "entry", "keywords"), where)
    unknown = sorted(set(data) - _SCENARIO_KEYS)
    if unknown:
        raise ValueError(f"{where}: неизвестные поля {', '.join(unknown)}")
    return FsmScenario(
        key=text(data["key"], f"{where}.key"),
        label=text(data["label"], f"{where}.label"),
        entry=text(data["entry"], f"{where}.entry"),
        keywords=tuple(string_sequence(data["keywords"], f"{where}.keywords")),
        description=text(
            data.get("description", ""),
            f"{where}.description",
            allow_empty=True,
        ),
    )


def _parse_catalog(data: dict[str, Any]) -> FsmCatalog:
    """Разбирает и проверяет JSON-описание FSM-советника."""

    mapping(data, "council")
    require_keys(data, sorted(_TOP_KEYS), "council")
    unknown = sorted(set(data) - _TOP_KEYS)
    if unknown:
        raise ValueError(f"council: неизвестные поля {', '.join(unknown)}")
    screen = _parse_screen(data["screen"])
    greeting = text(data["greeting"], "council: greeting")
    initial_state = text(data["initial_state"], "council: initial_state")
    fallback = text(data["fallback"], "council: fallback")

    raw_states = mapping(data["states"], "council: states")
    states: dict[str, FsmState] = {}
    for key, raw_state in raw_states.items():
        key_text = text(key, "council: states: ключ состояния")
        states[key_text] = _parse_state(key_text, raw_state)
    if initial_state not in states:
        raise ValueError(
            f"council: initial_state «{initial_state}» отсутствует в states"
        )

    raw_scenarios = sequence(data["scenarios"], "council: scenarios")
    scenarios: list[FsmScenario] = []
    seen_scenarios: set[str] = set()
    for index, raw_scenario in enumerate(raw_scenarios):
        scenario = _parse_scenario(raw_scenario, f"council: scenarios[{index}]")
        if scenario.key in seen_scenarios:
            raise ValueError(f"council: сценарий «{scenario.key}» повторяется")
        seen_scenarios.add(scenario.key)
        if scenario.entry not in states:
            raise ValueError(
                f"council: scenarios[{index}].entry «{scenario.entry}» отсутствует в states"
            )
        scenarios.append(scenario)

    raw_global = sequence(
        data["global_transitions"],
        "council: global_transitions",
        non_empty=False,
    )
    global_transitions = tuple(
        _parse_transition(item, f"council: global_transitions[{index}]")
        for index, item in enumerate(raw_global)
    )

    for scope, transitions in (
        ("global_transitions", global_transitions),
        *(
            (f"states.{key}.transitions", state.transitions)
            for key, state in states.items()
        ),
    ):
        for transition in transitions:
            if transition.target not in states:
                raise ValueError(
                    f"council: {scope}: цель «{transition.target}» отсутствует в states"
                )

    return FsmCatalog(
        screen=screen,
        greeting=greeting,
        initial_state=initial_state,
        scenarios=tuple(scenarios),
        states=states,
        global_transitions=global_transitions,
        fallback=fallback,
    )


CATALOG = load_validated(
    "council",
    DEFAULT_COUNCIL_DATA,
    _parse_catalog,
    fallback_note="Используются встроенные сценарии советника.",
)


class FiniteStateMachine:
    """Детерминированный FSM-советник с заранее заданными сценариями."""

    def __init__(self, catalog: FsmCatalog = CATALOG) -> None:
        """Создаёт автомат в начальном состоянии справочника."""

        self.catalog = catalog
        self.state_key = catalog.initial_state

    @property
    def state(self) -> FsmState:
        """Текущее состояние автомата."""

        return self.catalog.states[self.state_key]

    @property
    def is_initial(self) -> bool:
        """Находится ли автомат в начальном состоянии."""

        return self.state_key == self.catalog.initial_state

    def reset(self) -> str:
        """Возвращает автомат в начало и отдаёт приветствие."""

        self.state_key = self.catalog.initial_state
        return self.catalog.greeting

    def options(self) -> list[tuple[str, FsmTransition]]:
        """Подписанные переходы для кнопок быстрых вопросов."""

        result: list[tuple[str, FsmTransition]] = []
        seen_targets: set[str] = set()
        if self.is_initial:
            for scenario in self.catalog.scenarios:
                result.append((scenario.label, scenario.transition()))
                seen_targets.add(scenario.entry)
        else:
            for transition in self.state.transitions:
                if not transition.label:
                    continue
                result.append((transition.label, transition))
                seen_targets.add(transition.target)
        for transition in self.catalog.global_transitions:
            if not transition.label:
                continue
            if transition.target == self.state_key or transition.target in seen_targets:
                continue
            result.append((transition.label, transition))
            seen_targets.add(transition.target)
        return result

    def choose(self, transition: FsmTransition, context: Mapping[str, Any]) -> str:
        """Выполняет выбранный переход и возвращает ответ нового состояния."""

        self.state_key = transition.target
        return self.state.reply(context)

    def handle(self, user_text: str, context: Mapping[str, Any]) -> str:
        """Обрабатывает фразу: переход по ключевым словам или запасной ответ."""

        if not user_text.strip():
            return self.state.reply(context)
        transition = self.state.match(user_text)
        if transition is None:
            for scenario in self.catalog.scenarios:
                if scenario.matches(user_text):
                    transition = scenario.transition()
                    break
        if transition is None:
            for item in self.catalog.global_transitions:
                if item.matches(user_text):
                    transition = item
                    break
        if transition is None:
            return render(self.catalog.fallback, **context)
        return self.choose(transition, context)


def _format_number(value: float) -> str:
    """Компактное число без лишнего нуля после запятой."""

    rounded = round(float(value), 1)
    if abs(rounded - round(rounded)) < 0.05:
        return str(round(rounded))
    return f"{rounded:.1f}"


def _format_people(value: int) -> str:
    """Численность с пробелами между разрядами."""

    return f"{int(value):,}".replace(",", " ")


def build_context(state: GameState) -> dict[str, str]:
    """Показатели партии для шаблонов и условий FSM-сценариев."""

    income = state.tax_income_preview()
    upkeep = state.army_upkeep()
    ministry_upkeep = state.funding_upkeep()
    saving = state.expense_saving()
    expenses = state.total_expenses()
    balance = income - expenses
    strongest = state.strongest_foreign()
    strongest_army = (
        state.effective_nation_army(strongest.key) if strongest is not None else 0
    )
    army_power = state.army_power()
    active_effects: list[str] = []
    for effect in state.active_effects:
        spell = SPELLS.get(effect.spell)
        name = spell.name if spell is not None else effect.spell
        if effect.target:
            name = f"{name} → {nation_name(effect.target)}"
        status_text = active_spell_status(effect)
        active_effects.append(f"{name} ({status_text})" if status_text else name)
    orders = [
        STRATEGY_LABELS[key]
        for key in STRATEGY_KEYS
        if state.strategy.get(key, 0)
    ]
    construction = [
        f"{province.name} ({province.build_turns_left} х.)"
        for province in state.player_provinces
        if province.is_building
    ]
    trade_pacts = [nation.name for nation in state.foreign_nations if nation.trade_pact]
    army_parts = [
        f"{UNITS[key].name}: {count}"
        for key, count in state.army.items()
        if key in UNITS and count > 0
    ]
    affordable = sum(
        1 for key in SPELLS if not state.spell_block_reason(key)
    )
    return {
        "turn": str(state.turn),
        "date": state.date_label,
        "nation": state.nation_name,
        "money": _format_number(state.metrics.money),
        "income": str(income),
        "upkeep": str(upkeep),
        "army_upkeep": str(upkeep),
        "ministry_upkeep": str(ministry_upkeep),
        "saving": str(saving),
        "expenses": str(expenses),
        "balance": str(balance),
        "deficit": str(max(0, -balance)),
        "tax_percent": str(round(state.tax_rate * 100)),
        "mana": _format_number(state.metrics.mana),
        "mana_regen": str(state.mana_regen()),
        "army": str(army_power),
        "manpower": _format_people(state.metrics.total_manpower),
        "provinces": str(len(state.player_provinces)),
        "active_count": str(len(state.active_effects)),
        "active_effects": "; ".join(active_effects) or "нет",
        "spell_target": nation_name(state.spell_target),
        "affordable_spells": str(affordable),
        "spells_count": str(len(SPELLS)),
        "strategy_orders": ", ".join(orders) or "нет",
        "strategy_count": str(state.strategy_spent),
        "diplomacy_target": nation_name(state.strategy_target),
        "raid_reduction": str(round(state.raid_damage_reduction * 100)),
        "foreign_count": str(len(state.foreign_nations)),
        "negative_relations": str(
            sum(1 for nation in state.foreign_nations if nation.relation < 0)
        ),
        "strongest_neighbor": strongest.name if strongest is not None else "нет",
        "strongest_army": str(strongest_army),
        "strongest_relation": (
            strongest.relation_label if strongest is not None else "—"
        ),
        "foreign_army_max": str(strongest_army),
        "army_gap": str(max(0, strongest_army - army_power)),
        "construction_count": str(len(construction)),
        "construction": "; ".join(construction) or "нет",
        "trade_pact_count": str(len(trade_pacts)),
        "trade_pacts": ", ".join(trade_pacts) or "нет",
        "army_composition": "; ".join(army_parts) or "нет полков",
    }
