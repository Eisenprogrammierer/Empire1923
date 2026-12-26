"""Состояние гранд-стратегии: метрики, провинции, державы, армия, штаб, ходы.

Модуль намеренно не импортирует pygame — состояние можно тестировать
отдельно и сериализовать в сейвы.
"""

from __future__ import annotations

import math
from dataclasses import dataclass, field
from typing import Any

import game.politics.actions as politics_cfg
from game.army.units import UNITS, UnitType  # noqa: F401  (публичный реэкспорт)
from game.campaign.spells import SPELL_MESSAGES, SPELLS, Spell  # noqa: F401  (реэкспорт)
from game.core.content import load_packaged, load_shipped, load_validated
from game.core.validation import (
    integer,
    mapping,
    number,
    require_keys,
    require_string_values,
    string_sequence,
    text,
)
from game.world import rules
from game.world.nations import (
    FOREIGN_NATION_KEYS,
    NATION_LABELS,
    NATIONS,
    nation_name,
    normalize_owner,
    relation_label,
)

MANPOWER_LABELS = rules.MANPOWER_LABELS
MANPOWER_ORDER = rules.MANPOWER_ORDER
MONTHS = rules.MONTHS
date_label_for_turn = rules.date_label_for_turn
TERRAIN_LABELS = rules.TERRAIN_LABELS
TERRAIN_FLAVOR = rules.TERRAIN_FLAVOR
OWNER_LABELS = NATION_LABELS
TRADE_PACT_INCOME = rules.TRADE_PACT_INCOME

# Уровни населённых пунктов для LOD карты: порядок задаётся в rules.json.
SETTLEMENT_TIERS = rules.SETTLEMENT_TIERS
SETTLEMENT_TIER_RANK = {tier: index for index, tier in enumerate(SETTLEMENT_TIERS)}
_FALLBACK_PROVINCE_TIERS: dict[str, str] = {
    str(item["key"]): str(item.get("tier", "city"))
    for item in load_packaged("provinces").get("provinces", [])
    if isinstance(item, dict) and isinstance(item.get("key"), str)
}


def default_province_tier(key: str) -> str:
    """Уровень населённого пункта провинции по умолчанию (для старых сейвов)."""

    templates = globals().get("PROVINCE_TEMPLATES")
    if templates:
        for province in templates:
            if province.key == key:
                return province.tier
    return _FALLBACK_PROVINCE_TIERS.get(key, SETTLEMENT_TIERS[len(SETTLEMENT_TIERS) // 2] if SETTLEMENT_TIERS else "city")

_DEFAULT_STRATEGY: dict[str, Any] = load_packaged("strategy")
_STRATEGY_EFFECT_FIELDS = (
    "money_per_order",
    "mana_per_order",
    "relation_per_order",
    "manpower_per_order",
    "raid_reduction",
)
_STRATEGY_COST_FIELDS = ("money_cost", "mana_cost")
_STRATEGY_COST_TEXT_KEYS = ("money", "mana", "both")


def _parse_strategy(data: dict[str, Any]) -> dict[str, Any]:
    """Проверяет направления штаба, их эффекты и обязательные цены.

    Число и ключи направлений задаёт JSON. У каждого направления должны быть
    ``costs.<key>`` с ``money_cost``/``mana_cost``: хотя бы одна цена больше
    нуля. Бесплатных приказов штаба нет.
    """

    keys = string_sequence(data.get("keys"), "strategy: keys")
    if len(keys) != len(set(keys)):
        raise ValueError("strategy: ключи направлений повторяются")

    labels = mapping(data.get("labels"), "strategy: labels")
    details = mapping(data.get("details"), "strategy: details")
    effects = mapping(data.get("effects"), "strategy: effects")
    effect_text = mapping(data.get("effect_text"), "strategy: effect_text")
    messages = mapping(data.get("messages"), "strategy: messages")
    errors = mapping(data.get("errors"), "strategy: errors")
    costs = mapping(data.get("costs"), "strategy: costs")
    cost_text = mapping(data.get("cost_text"), "strategy: cost_text")
    icons = mapping(data.get("icons", {}), "strategy: icons", non_empty=False)
    require_string_values(icons, "strategy: icons")

    require_keys(
        messages,
        ("order_placed", "order_cancelled", "target_updated", "no_target"),
        "strategy: messages",
    )
    require_keys(
        errors,
        ("unknown_direction", "unchanged", "no_order", "unknown_target"),
        "strategy: errors",
    )
    require_keys(cost_text, _STRATEGY_COST_TEXT_KEYS, "strategy: cost_text")
    for name in _STRATEGY_COST_TEXT_KEYS:
        text(cost_text.get(name), f"strategy: cost_text.{name}")
    require_string_values(messages, "strategy: messages")
    require_string_values(errors, "strategy: errors")

    for key in keys:
        for section, where in (
            (labels, "labels"),
            (details, "details"),
            (effects, "effects"),
            (effect_text, "effect_text"),
            (messages, "messages"),
            (costs, "costs"),
        ):
            if key not in section:
                raise ValueError(f"strategy: {where}: нет направления «{key}»")
        text(labels[key], f"strategy: labels.{key}")
        text(details[key], f"strategy: details.{key}")
        text(effect_text[key], f"strategy: effect_text.{key}")
        text(messages[key], f"strategy: messages.{key}")

        cost = mapping(costs[key], f"strategy: costs.{key}")
        unknown_cost = sorted(set(cost) - set(_STRATEGY_COST_FIELDS))
        if unknown_cost:
            raise ValueError(
                f"strategy: costs.{key}: неизвестные поля {', '.join(unknown_cost)}"
            )
        money_cost = integer(
            cost.get("money_cost", 0),
            f"strategy: costs.{key}.money_cost",
            minimum=0,
        )
        mana_cost = integer(
            cost.get("mana_cost", 0),
            f"strategy: costs.{key}.mana_cost",
            minimum=0,
        )
        if money_cost == 0 and mana_cost == 0:
            raise ValueError(
                f"strategy: costs.{key}: приказ должен покупаться за золото или ману"
            )

        effect = mapping(effects[key], f"strategy: effects.{key}", non_empty=False)
        unknown = sorted(set(effect) - set(_STRATEGY_EFFECT_FIELDS))
        if unknown:
            raise ValueError(
                f"strategy: effects.{key}: неизвестные эффекты {', '.join(unknown)}"
            )
        if not effect:
            raise ValueError(
                f"strategy: effects.{key}: нужен хотя бы один эффект "
                f"({', '.join(_STRATEGY_EFFECT_FIELDS)})"
            )
        for name in ("money_per_order", "mana_per_order", "relation_per_order"):
            if name in effect:
                integer(effect[name], f"strategy: effects.{key}.{name}", minimum=0)
        if "manpower_per_order" in effect:
            raw_manpower = mapping(
                effect["manpower_per_order"],
                f"strategy: effects.{key}.manpower_per_order",
                non_empty=False,
            )
            for kind, amount in raw_manpower.items():
                integer(
                    amount,
                    f"strategy: effects.{key}.manpower_per_order.{kind}",
                    minimum=0,
                )
        if "raid_reduction" in effect:
            number(
                effect["raid_reduction"],
                f"strategy: effects.{key}.raid_reduction",
                minimum=0,
                maximum=1,
            )
    return data


STRATEGY_DATA = load_validated("strategy", _DEFAULT_STRATEGY, _parse_strategy)
STRATEGY_KEYS: tuple[str, ...] = tuple(STRATEGY_DATA["keys"])
STRATEGY_LABELS: dict[str, str] = {
    key: str(STRATEGY_DATA["labels"][key]) for key in STRATEGY_KEYS
}
STRATEGY_DETAILS: dict[str, str] = {
    key: str(STRATEGY_DATA["details"][key]) for key in STRATEGY_KEYS
}
_STRATEGY_EFFECTS = STRATEGY_DATA["effects"]
STRATEGY_EFFECTS: dict[str, dict[str, Any]] = {
    key: dict(_STRATEGY_EFFECTS[key]) for key in STRATEGY_KEYS
}
STRATEGY_COSTS: dict[str, dict[str, int]] = {
    key: {
        "money_cost": int(STRATEGY_DATA["costs"][key].get("money_cost", 0)),
        "mana_cost": int(STRATEGY_DATA["costs"][key].get("mana_cost", 0)),
    }
    for key in STRATEGY_KEYS
}
STRATEGY_COST_TEXT: dict[str, str] = {
    str(key): str(value) for key, value in STRATEGY_DATA["cost_text"].items()
}
STRATEGY_ICON_FILES: dict[str, str] = {
    str(key): str(value)
    for key, value in STRATEGY_DATA.get("icons", {}).items()
}


def _strategy_effect_amount(key: str, field: str, default: int = 0) -> int:
    effect = STRATEGY_EFFECTS.get(key, {})
    if field not in effect:
        return default
    return int(effect[field])


STRATEGY_ECONOMY_GOLD: int = _strategy_effect_amount("economy", "money_per_order")
STRATEGY_MAGIC_MANA: int = _strategy_effect_amount("magic", "mana_per_order")
STRATEGY_DIPLOMACY_RELATION: int = _strategy_effect_amount(
    "diplomacy", "relation_per_order"
)
STRATEGY_MILITARY_RAID_REDUCTION: float = float(
    STRATEGY_EFFECTS.get("military", {}).get("raid_reduction", 0.0)
)
_LEGACY_STRATEGY_MAX: int = 3


@dataclass
class Province:
    """Провинция: геометрия, население, доход и уровень развития."""

    key: str
    name: str
    terrain: str
    owner: str
    population: int
    income: int
    x: int
    y: int
    w: int
    h: int
    development: int = 1
    build_turns_left: int = 0
    tier: str = "city"

    def __post_init__(self) -> None:
        """Подставляет допустимый уровень поселения, если сохранён неверный."""

        if self.tier not in SETTLEMENT_TIERS:
            self.tier = default_province_tier(self.key)

    @property
    def is_building(self) -> bool:
        """Идёт ли в провинции строительство следующего уровня."""

        return self.build_turns_left > 0

    @property
    def target_development(self) -> int:
        """Уровень развития, который даст завершённая стройка."""

        return min(rules.DEVELOP_MAX, self.development + 1)

    @property
    def tier_rank(self) -> int:
        """Порядковый номер уровня населённого пункта (0 — столица)."""

        return SETTLEMENT_TIER_RANK.get(self.tier, 2)

    @property
    def owner_label(self) -> str:
        """Название державы-владельца для интерфейса."""

        return nation_name(self.owner)

    @property
    def terrain_label(self) -> str:
        """Локализованное название местности."""

        return TERRAIN_LABELS.get(self.terrain, self.terrain)

    @property
    def is_player(self) -> bool:
        """Принадлежит ли провинция игроку."""

        return self.owner == "player"

    def tax_income(self, tax_rate: float) -> int:
        """Налоговый сбор при заданной ставке с учётом развития."""

        factor = 1.0 + rules.DEVELOP_INCOME_BONUS * (self.development - 1)
        return round(self.income * tax_rate * factor)

    def to_dict(self) -> dict[str, object]:
        """Провинция в формате сохранения."""

        return {
            "key": self.key,
            "name": self.name,
            "terrain": self.terrain,
            "owner": self.owner,
            "population": self.population,
            "income": self.income,
            "x": self.x,
            "y": self.y,
            "w": self.w,
            "h": self.h,
            "development": self.development,
            "build_turns_left": self.build_turns_left,
            "tier": self.tier,
        }

    @classmethod
    def from_dict(cls, data: dict[str, object]) -> Province:
        """Восстанавливает провинцию из JSON с проверкой полей."""

        where = "провинция"
        if not isinstance(data, dict):
            raise ValueError("провинция: ожидался JSON-объект")
        terrain = _json_str(data, "terrain", where=where)
        if terrain not in TERRAIN_LABELS:
            raise ValueError(f"провинция: неизвестный тип местности «{terrain}»")
        owner = normalize_owner(_json_str(data, "owner", where=where))
        if owner not in NATIONS:
            raise ValueError(f"провинция: неизвестный владелец «{owner}»")
        development = _json_int(
            data,
            "development",
            minimum=1,
            default=1,
            where=where,
        )
        if development > rules.DEVELOP_MAX:
            raise ValueError(
                f"провинция: развитие не может превышать {rules.DEVELOP_MAX}"
            )
        build_turns_left = _json_int(
            data,
            "build_turns_left",
            minimum=0,
            default=0,
            where=where,
        )
        if build_turns_left > rules.DEVELOP_BUILD_TURNS:
            raise ValueError(
                "провинция: срок стройки не может превышать "
                f"{rules.DEVELOP_BUILD_TURNS} ходов"
            )
        key = _json_str(data, "key", where=where)
        raw_tier = data.get("tier", default_province_tier(key))
        if not isinstance(raw_tier, str) or raw_tier not in SETTLEMENT_TIERS:
            raise ValueError(f"провинция: неизвестный уровень населённого пункта «{raw_tier}»")
        return cls(
            key=key,
            name=_json_str(data, "name", where=where),
            terrain=terrain,
            owner=owner,
            population=_json_int(data, "population", minimum=0, where=where),
            income=_json_int(data, "income", minimum=0, where=where),
            x=_json_int(data, "x", where=where),
            y=_json_int(data, "y", where=where),
            w=_json_int(data, "w", minimum=1, where=where),
            h=_json_int(data, "h", minimum=1, where=where),
            development=development,
            build_turns_left=build_turns_left,
            tier=raw_tier,
        )


def default_manpower() -> dict[str, int]:
    """Стартовые людские ресурсы по сословиям."""

    return dict(rules.MANPOWER_START)


def _json_int(
    data: dict[str, object],
    key: str,
    *,
    minimum: int | None = None,
    default: int | None = None,
    where: str = "сохранение",
) -> int:
    if key not in data:
        if default is not None:
            return default
        raise ValueError(f"{where}: отсутствует поле «{key}»")
    value = data[key]
    if isinstance(value, bool) or not isinstance(value, int):
        raise ValueError(f"{where}: поле «{key}» должно быть целым числом")
    if minimum is not None and value < minimum:
        raise ValueError(f"{where}: поле «{key}» не может быть меньше {minimum}")
    return value


def _json_number(
    data: dict[str, object],
    key: str,
    *,
    default: float | None = None,
    where: str = "сохранение",
) -> float:
    if key not in data:
        if default is not None:
            return default
        raise ValueError(f"{where}: отсутствует поле «{key}»")
    value = data[key]
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise ValueError(f"{where}: поле «{key}» должно быть числом")
    number = float(value)
    if not math.isfinite(number):
        raise ValueError(f"{where}: поле «{key}» должно быть конечным числом")
    return number


def _json_str(
    data: dict[str, object],
    key: str,
    *,
    default: str | None = None,
    where: str = "сохранение",
) -> str:
    if key not in data:
        if default is not None:
            return default
        raise ValueError(f"{where}: отсутствует поле «{key}»")
    value = data[key]
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"{where}: поле «{key}» должно быть непустой строкой")
    return value


def _parse_provinces(data: dict[str, Any]) -> list[Province]:
    raw = data.get("provinces")
    if not isinstance(raw, list) or not raw:
        raise ValueError("provinces: поле «provinces» должно быть непустым списком")
    provinces: list[Province] = []
    seen: set[str] = set()
    for index, item in enumerate(raw):
        if not isinstance(item, dict):
            raise ValueError(f"provinces[{index}]: ожидался объект")
        try:
            province = Province.from_dict(item)
        except (KeyError, TypeError, ValueError) as exc:
            raise ValueError(f"provinces[{index}]: {exc}") from exc
        if province.key in seen:
            raise ValueError(f"provinces: ключ «{province.key}» повторяется")
        seen.add(province.key)
        provinces.append(province)
    return provinces


def _load_default_provinces() -> dict[str, Any]:
    """Снимок ``configs/provinces.json`` с откатом на упакованный default.

    Провинции правятся в JSON-конфиге; ``_DEFAULT_PROVINCES_DATA`` остаётся
    его проверенной копией для фоллбэка и тестов синхронности.
    """

    return load_shipped("provinces", _parse_provinces)


_DEFAULT_PROVINCES_DATA: dict[str, Any] = _load_default_provinces()


PROVINCE_TEMPLATES: list[Province] = load_validated(
    "provinces",
    _DEFAULT_PROVINCES_DATA,
    _parse_provinces,
    fallback_note="Используются встроенные провинции.",
)


def make_provinces() -> list[Province]:
    """Свежие копии провинций из конфига или встроенного набора."""

    return [
        Province(
            key=province.key,
            name=province.name,
            terrain=province.terrain,
            owner=province.owner,
            population=province.population,
            income=province.income,
            x=province.x,
            y=province.y,
            w=province.w,
            h=province.h,
            development=province.development,
            tier=province.tier,
        )
        for province in PROVINCE_TEMPLATES
    ]


@dataclass
class Metrics:
    """Три национальные метрики."""

    money: float = rules.STARTING_MONEY
    manpower: dict[str, int] = field(default_factory=default_manpower)
    mana: float = rules.STARTING_MANA

    @property
    def total_manpower(self) -> int:
        """Суммарные людские ресурсы всех сословий."""

        return sum(max(0, value) for value in self.manpower.values())

    def spend_money(self, amount: float) -> bool:
        """Списывает золото, если его достаточно."""

        if amount < 0 or self.money < amount:
            return False
        self.money -= amount
        return True

    def spend_mana(self, amount: float) -> bool:
        """Списывает ману, если её достаточно."""

        if amount < 0 or self.mana < amount:
            return False
        self.mana -= amount
        return True

    def has_manpower(self, cost: dict[str, int]) -> bool:
        """Хватает ли людей на все указанные сословия."""

        return all(self.manpower.get(kind, 0) >= amount for kind, amount in cost.items())

    def take_manpower(self, cost: dict[str, int]) -> bool:
        """Списывает людей по сословиям; ``False`` — если не хватает."""

        if not self.has_manpower(cost):
            return False
        for kind, amount in cost.items():
            self.manpower[kind] = self.manpower.get(kind, 0) - amount
        return True

    def add_manpower(self, gain: dict[str, int]) -> None:
        """Начисляет людей по сословиям."""

        for kind, amount in gain.items():
            self.manpower[kind] = self.manpower.get(kind, 0) + amount

    def to_dict(self) -> dict[str, object]:
        """Метрики в формате сохранения."""

        return {
            "money": self.money,
            "mana": self.mana,
            "manpower": {
                kind: int(self.manpower.get(kind, 0)) for kind in MANPOWER_ORDER
            },
        }

    @classmethod
    def from_dict(cls, data: dict[str, object]) -> Metrics:
        """Восстанавливает метрики с проверкой типов и конечности чисел."""
        where = "метрики"
        if not isinstance(data, dict):
            raise ValueError("метрики: ожидался JSON-объект")
        raw_manpower = data.get("manpower")
        if not isinstance(raw_manpower, dict):
            raise ValueError("метрики: поле «manpower» должно быть словарём")
        manpower: dict[str, int] = {}
        for kind in MANPOWER_ORDER:
            value = raw_manpower.get(kind, 0)
            if isinstance(value, bool) or not isinstance(value, int) or value < 0:
                raise ValueError(
                    f"метрики: людские ресурсы «{kind}» должны быть целым числом ≥ 0"
                )
            manpower[kind] = value
        return cls(
            money=_json_number(data, "money", where=where),
            mana=_json_number(data, "mana", where=where),
            manpower=manpower,
        )


@dataclass
class ForeignNation:
    """Изменяемое состояние соседней державы для UtilityAI.

    Игрок видит только сводку: казну, армию, стабильность, отношение и
    последнее действие. Этого достаточно примитивному ИИ и докладам.
    """

    key: str
    money: float = 0.0
    army: int = 0
    stability: float = 60.0
    relation: int = 0
    last_action: str = ""
    last_score: float = 0.0
    trade_pact: bool = False
    truce_turns: int = 0
    last_interaction: str = ""

    def __post_init__(self) -> None:
        """Нормализует типы и неотрицательные значения полей державы."""

        self.money = float(self.money)
        self.army = max(0, int(self.army))
        self.stability = max(0.0, min(100.0, float(self.stability)))
        self.relation = max(-100, min(100, int(self.relation)))
        self.last_score = max(0.0, float(self.last_score))
        self.trade_pact = bool(self.trade_pact)
        self.truce_turns = max(0, min(12, int(self.truce_turns)))
        self.last_interaction = str(self.last_interaction)

    @property
    def config(self):
        """Статическое описание державы из справочника или ``None``."""

        return NATIONS.get(self.key)

    @property
    def name(self) -> str:
        """Название державы для интерфейса."""

        nation = self.config
        return nation.name if nation is not None else self.key

    @property
    def relation_label(self) -> str:
        """Словесная оценка отношения к игроку."""

        return relation_label(self.relation)

    def to_dict(self) -> dict[str, object]:
        """Состояние соседа в формате сохранения."""

        return {
            "money": round(self.money, 2),
            "army": self.army,
            "stability": round(self.stability, 2),
            "relation": self.relation,
            "last_action": self.last_action,
            "last_score": round(self.last_score, 2),
            "trade_pact": self.trade_pact,
            "truce_turns": self.truce_turns,
            "last_interaction": self.last_interaction,
        }

    @classmethod
    def from_dict(cls, key: str, data: dict[str, object]) -> ForeignNation:
        """Восстанавливает состояние соседа из сохранения."""

        where = f"держава «{key}»"
        if not isinstance(data, dict):
            raise ValueError(f"{where}: ожидался JSON-объект")
        if key not in NATIONS or key == "player":
            raise ValueError(f"{where}: неизвестная неигровая держава")

        stability = _json_number(data, "stability", default=60.0, where=where)
        relation = _json_int(data, "relation", default=0, where=where)
        if not 0.0 <= stability <= 100.0:
            raise ValueError(f"{where}: стабильность должна быть от 0 до 100")
        if not -100 <= relation <= 100:
            raise ValueError(f"{where}: отношение должно быть от −100 до 100")

        last_action = data.get("last_action", "")
        if not isinstance(last_action, str):
            raise ValueError(f"{where}: поле «last_action» должно быть строкой")
        last_score = _json_number(data, "last_score", default=0.0, where=where)
        if last_score < 0:
            raise ValueError(f"{where}: поле «last_score» не может быть отрицательным")

        trade_pact = data.get("trade_pact", False)
        if not isinstance(trade_pact, bool):
            raise ValueError(f"{where}: поле «trade_pact» должно быть логическим")
        truce_turns = _json_int(
            data, "truce_turns", minimum=0, default=0, where=where
        )
        if truce_turns > 12:
            raise ValueError(f"{where}: перемирие не может длиться дольше 12 ходов")
        last_interaction = data.get("last_interaction", "")
        if not isinstance(last_interaction, str):
            raise ValueError(
                f"{where}: поле «last_interaction» должно быть строкой"
            )

        return cls(
            key=key,
            money=_json_number(data, "money", where=where),
            army=_json_int(data, "army", minimum=0, where=where),
            stability=stability,
            relation=relation,
            last_action=last_action,
            last_score=last_score,
            trade_pact=trade_pact,
            truce_turns=truce_turns,
            last_interaction=last_interaction,
        )


def default_foreign_nations() -> dict[str, ForeignNation]:
    """Стартовое состояние всех неигровых держав."""

    result: dict[str, ForeignNation] = {}
    for key in FOREIGN_NATION_KEYS:
        profile = NATIONS[key].profile
        result[key] = ForeignNation(
            key=key,
            money=profile.starting_money,
            army=profile.starting_army,
            relation=profile.starting_relation,
        )
    return result


@dataclass
class ActiveEffect:
    """Действующее заклинание: бафф игрока или дебафф чужой державы.

    ``target`` — пустая строка для чар на собственную державу или ключ
    неигровой державы для проклятий и ворожбы. ``turns_left`` — сколько
    ходов ещё длится основная фаза; после неё ``residual_left`` показывает
    остаточные ходы. ``modifiers`` — нормализованные модификаторы эффекта.
    """

    spell: str
    target: str = ""
    turns_left: int = 0
    residual_turns: int = 0
    residual_left: int = 0
    upkeep: int = 0
    modifiers: dict[str, int | float] = field(default_factory=dict)

    def __post_init__(self) -> None:
        """Приводит числовые поля к безопасным целым значениям."""

        self.turns_left = max(0, int(self.turns_left))
        self.residual_turns = max(0, int(self.residual_turns))
        self.residual_left = max(0, int(self.residual_left))
        self.upkeep = max(0, int(self.upkeep))
        self.modifiers = {
            str(key): value for key, value in dict(self.modifiers).items()
        }

    @property
    def in_residual(self) -> bool:
        """Действует ли сейчас остаточная фаза после основной."""

        return self.turns_left == 0 and self.residual_left > 0

    def to_dict(self) -> dict[str, object]:
        """Активный эффект в формате сохранения."""

        return {
            "spell": self.spell,
            "target": self.target,
            "turns_left": self.turns_left,
            "residual_turns": self.residual_turns,
            "residual_left": self.residual_left,
            "upkeep": self.upkeep,
            "modifiers": dict(self.modifiers),
        }

    @classmethod
    def from_dict(cls, data: dict[str, object]) -> ActiveEffect:
        """Восстанавливает активный эффект с проверкой типов полей."""

        where = "активный эффект"
        if not isinstance(data, dict):
            raise ValueError(f"{where}: ожидался JSON-объект")
        spell = _json_str(data, "spell", where=where)
        target = data.get("target", "")
        if not isinstance(target, str):
            raise ValueError(f"{where}: поле «target» должно быть строкой")
        if target and target not in FOREIGN_NATION_KEYS:
            raise ValueError(f"{where}: неизвестная держава-цель «{target}»")
        raw_modifiers = data.get("modifiers", {})
        if not isinstance(raw_modifiers, dict):
            raise ValueError(f"{where}: поле «modifiers» должно быть словарём")
        modifiers: dict[str, int | float] = {}
        for key in raw_modifiers:
            modifiers[str(key)] = _json_number(
                raw_modifiers, str(key), where=f"{where}: modifiers"
            )
        return cls(
            spell=spell,
            target=target,
            turns_left=_json_int(
                data, "turns_left", minimum=0, default=0, where=where
            ),
            residual_turns=_json_int(
                data, "residual_turns", minimum=0, default=0, where=where
            ),
            residual_left=_json_int(
                data, "residual_left", minimum=0, default=0, where=where
            ),
            upkeep=_json_int(data, "upkeep", minimum=0, default=0, where=where),
            modifiers=modifiers,
        )


@dataclass
class PoliticalAct:
    """Принятый политический акт: действие, режим, даты вступления и проверки.

    Записи хранятся в одном из четырёх списков состояния: действующие указы
    (``active_decrees``), принятые законы (``enacted_laws``), указы на
    проверке Верховного Суда (``review_decrees``) и отменённые судом указы
    (``overturned_decrees``). Режим ``decree``/``law`` и даты в ходах
    проверяются при загрузке сохранения.
    """

    action: str
    mode: str
    enacted_turn: int
    review_turn: int = 0

    def __post_init__(self) -> None:
        """Приводит поля к безопасным типам."""

        self.action = str(self.action)
        self.mode = str(self.mode)
        self.enacted_turn = max(1, int(self.enacted_turn))
        self.review_turn = max(0, int(self.review_turn))

    @property
    def definition(self) -> Any:
        """Политическое действие из каталога или ``None``."""

        return politics_cfg.CATALOG.action(self.action)

    @property
    def has_review(self) -> bool:
        """Назначена ли акту судебная проверка."""

        return self.review_turn > 0

    @property
    def enacted_date(self) -> str:
        """Дата вступления акта в силу."""

        return date_label_for_turn(self.enacted_turn)

    @property
    def review_date(self) -> str:
        """Дата судебной проверки или пустая строка."""

        if not self.review_turn:
            return ""
        return date_label_for_turn(self.review_turn)

    def to_dict(self) -> dict[str, object]:
        """Политический акт в формате сохранения."""

        return {
            "action": self.action,
            "mode": self.mode,
            "enacted_turn": self.enacted_turn,
            "review_turn": self.review_turn,
        }

    @classmethod
    def from_dict(cls, data: dict[str, object]) -> PoliticalAct:
        """Восстанавливает акт из JSON с проверкой полей и режима."""

        where = "политический акт"
        if not isinstance(data, dict):
            raise ValueError(f"{where}: ожидался JSON-объект")
        allowed = frozenset(
            {"action", "mode", "enacted_turn", "review_turn"}
        )
        unknown = sorted(set(data) - allowed)
        if unknown:
            raise ValueError(
                f"{where}: неизвестные поля {', '.join(unknown)}"
            )
        for key in ("action", "mode", "enacted_turn", "review_turn"):
            if key not in data:
                raise ValueError(f"{where}: отсутствует поле «{key}»")
        action = _json_str(data, "action", where=where)
        mode = _json_str(data, "mode", where=where)
        if mode not in {"decree", "law"}:
            raise ValueError(f"{where}: неизвестный режим «{mode}»")
        return cls(
            action=action,
            mode=mode,
            enacted_turn=_json_int(
                data, "enacted_turn", minimum=1, where=where
            ),
            review_turn=_json_int(
                data, "review_turn", minimum=0, where=where
            ),
        )
