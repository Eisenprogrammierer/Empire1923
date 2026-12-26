"""Заклинания: категории, цена маны, длительность и эффекты.

Заклинания загружаются из ``configs/spells.json``. Каждое заклинание платное:
``cost`` (мана) должен быть больше нуля. Конфиг делит магию на четыре
категории, механика которых задана кодом:

* ``prayer`` (молитвы) — мгновенно накладывают бафф на державу за ману;
  бафф держится ``duration`` ходов;
* ``ritual`` (ритуалы) — долгоиграющий бафф: пока идёт обряд, каждый ход
  списывается ``upkeep`` маны, а после окончания эффект держится ещё
  ``residual_turns`` ходов;
* ``curse`` (проклятия) — мгновенно наносят выбранной державе дебафф
  (``instant``: казна, армия, стабильность);
* ``sorcery`` (ворожба) — долгоиграющий дебафф на выбранную державу с
  поддержанием маны и остаточным эффектом после окончания.

Эффекты описаны данными: баффы и дебаффы задаются ``modifiers``, мгновенные
дебаффы проклятий — ``instant``. Допустимые модификаторы игрока:
``income_multiplier``, ``mana_regen_bonus``, ``army_power_multiplier``,
``raid_damage_reduction``, ``sorcery_resistance``; противника:
``income_multiplier``, ``army_multiplier``, ``stability_per_turn``.
``sorcery_resistance`` (доля 0..1) ослабляет негативные эффекты чужой
ворожбы на указанную долю. Тексты карточек, сообщений и
подписи категорий тоже берутся из JSON, поэтому новые заклинания
добавляются правкой конфига без изменения Python-кода.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from game.core.content import load_packaged, load_validated, render
from game.core.validation import (
    integer,
    mapping,
    number,
    require_keys,
    require_string_values,
    string_sequence,
    text,
)
from game.world.nations import FOREIGN_NATION_KEYS, nation_name

DEFAULT_SPELLS_DATA: dict[str, Any] = load_packaged("spells")

SPELL_CATEGORY_KEYS: tuple[str, ...] = ("prayer", "ritual", "curse", "sorcery")
_ENEMY_CATEGORIES = frozenset({"curse", "sorcery"})
_SUSTAINED_CATEGORIES = frozenset({"ritual", "sorcery"})
_PLAYER_MODIFIER_KEYS = frozenset(
    {
        "income_multiplier",
        "mana_regen_bonus",
        "army_power_multiplier",
        "raid_damage_reduction",
        "sorcery_resistance",
    }
)
_ENEMY_MODIFIER_KEYS = frozenset(
    {"income_multiplier", "army_multiplier", "stability_per_turn"}
)
_INSTANT_KEYS = frozenset({"stability", "army", "money"})
_EFFECT_KEYS = frozenset({"modifiers", "instant"})
_REQUIRED_TEXTS = (
    "cost",
    "upkeep",
    "duration",
    "residual",
    "active_status",
    "residual_status",
    "target_prefix",
    "active_empty",
    "active_more",
    "target_updated",
)
_REQUIRED_MESSAGES = (
    "cast_prayer",
    "cast_ritual",
    "cast_curse",
    "cast_sorcery",
    "upkeep_paid",
    "upkeep_failed",
    "residual_start",
    "expired",
    "stability_tick",
    "unknown_target",
)


@dataclass(frozen=True)
class Spell:
    """Заклинание: категория, цена маны, длительность и нормализованный эффект."""

    key: str
    name: str
    category: str
    cost: int
    description: str
    effect: dict[str, Any] = field(default_factory=dict)
    icon: str = ""
    effect_text: str = ""
    duration: int = 0
    upkeep: int = 0
    residual_turns: int = 0

    @property
    def hits_enemy(self) -> bool:
        """Направлено ли заклинание на выбранную чужую державу."""

        return self.category in _ENEMY_CATEGORIES

    @property
    def sustained(self) -> bool:
        """Требует ли заклинание постоянной траты маны."""

        return self.category in _SUSTAINED_CATEGORIES


@dataclass(frozen=True)
class SpellCatalog:
    """Проверенный справочник заклинаний и текстов раздела «Магия»."""

    order: tuple[str, ...]
    categories: dict[str, dict[str, str]]
    texts: dict[str, str]
    messages: dict[str, str]
    spells: dict[str, Spell]


def _parse_categories(
    order_raw: Any, categories_raw: Any
) -> tuple[tuple[str, ...], dict[str, dict[str, str]]]:
    order = tuple(string_sequence(order_raw, "spells: category_order"))
    if len(order) != len(set(order)):
        raise ValueError("spells: category_order не должен повторяться")
    if set(order) != set(SPELL_CATEGORY_KEYS):
        raise ValueError(
            "spells: category_order должен содержать категории "
            f"{', '.join(SPELL_CATEGORY_KEYS)}"
        )
    raw_categories = mapping(categories_raw, "spells: categories")
    categories: dict[str, dict[str, str]] = {}
    for category in order:
        item = mapping(raw_categories.get(category), f"spells: categories.{category}")
        unknown = sorted(set(item) - {"label", "description", "icon"})
        if unknown:
            raise ValueError(
                f"spells: categories.{category}: неизвестные поля {', '.join(unknown)}"
            )
        categories[category] = {
            "label": text(item.get("label"), f"spells: categories.{category}.label"),
            "description": text(
                item.get("description"),
                f"spells: categories.{category}.description",
            ),
            "icon": text(
                item.get("icon", ""),
                f"spells: categories.{category}.icon",
                allow_empty=True,
            ),
        }
    return order, categories


def _parse_texts(raw: Any, where: str, keys: tuple[str, ...]) -> dict[str, str]:
    data = mapping(raw, where)
    require_keys(data, keys, where)
    require_string_values(data, where)
    return {str(name): str(value) for name, value in data.items()}


def _parse_modifiers(
    category: str, key: str, raw: Any
) -> dict[str, int | float]:
    allowed = _ENEMY_MODIFIER_KEYS if category in _ENEMY_CATEGORIES else _PLAYER_MODIFIER_KEYS
    data = mapping(raw, f"spells.{key}.effect.modifiers")
    unknown = sorted(set(data) - allowed)
    if unknown:
        raise ValueError(
            f"spells.{key}.effect.modifiers: неизвестные поля {', '.join(unknown)}"
        )
    modifiers: dict[str, int | float] = {}
    for name, value in data.items():
        where = f"spells.{key}.effect.modifiers.{name}"
        if name in {"mana_regen_bonus", "stability_per_turn"}:
            modifiers[name] = integer(value, where, minimum=-100, maximum=100)
        elif name in {"raid_damage_reduction", "sorcery_resistance"}:
            modifiers[name] = number(value, where, minimum=0.0, maximum=1.0)
        else:
            modifiers[name] = number(value, where, minimum=0.01, maximum=5.0)
    return modifiers


def _parse_instant(key: str, raw: Any) -> dict[str, int]:
    data = mapping(raw, f"spells.{key}.effect.instant")
    unknown = sorted(set(data) - _INSTANT_KEYS)
    if unknown:
        raise ValueError(
            f"spells.{key}.effect.instant: неизвестные поля {', '.join(unknown)}"
        )
    return {
        str(name): integer(
            value,
            f"spells.{key}.effect.instant.{name}",
            minimum=-1_000_000,
            maximum=1_000_000,
        )
        for name, value in data.items()
    }


def _parse_effect(key: str, category: str, raw: Any) -> dict[str, Any]:
    data = mapping(raw, f"spells.{key}.effect", non_empty=False)
    unknown = sorted(set(data) - _EFFECT_KEYS)
    if unknown:
        raise ValueError(
            f"spells.{key}.effect: неизвестные поля {', '.join(unknown)}"
        )
    effect: dict[str, Any] = {}
    if "modifiers" in data:
        effect["modifiers"] = _parse_modifiers(category, key, data["modifiers"])
    if "instant" in data:
        if category not in _ENEMY_CATEGORIES:
            raise ValueError(
                f"spells.{key}: эффект instant допустим только для проклятий и ворожбы"
            )
        effect["instant"] = _parse_instant(key, data["instant"])
    return effect


def _validate_category_effect(
    key: str,
    category: str,
    effect: dict[str, Any],
    duration: int,
    upkeep: int,
    residual_turns: int,
) -> None:
    modifiers = effect.get("modifiers", {})
    instant = effect.get("instant", {})
    where = f"spells.{key}"
    if category == "prayer":
        if duration < 1:
            raise ValueError(f"{where}: молитва должна длиться хотя бы 1 ход")
        if upkeep or residual_turns:
            raise ValueError(f"{where}: у молитвы нет поддержания и остатка")
        if not modifiers:
            raise ValueError(f"{where}: молитва должна давать бафф (modifiers)")
    elif category == "ritual":
        if not modifiers:
            raise ValueError(f"{where}: ритуал должен давать бафф (modifiers)")
        if duration < 1:
            raise ValueError(f"{where}: ритуал должен длиться хотя бы 1 ход")
        if upkeep < 1:
            raise ValueError(f"{where}: ритуал должен тратить ману каждый ход (upkeep)")
        if residual_turns < 1:
            raise ValueError(
                f"{where}: у ритуала должен быть остаточный эффект (residual_turns)"
            )
    elif category == "curse":
        if not instant:
            raise ValueError(
                f"{where}: проклятие должно мгновенно давать дебафф (instant)"
            )
        if upkeep or residual_turns:
            raise ValueError(f"{where}: у проклятия нет поддержания и остатка")
        if modifiers and duration < 1:
            raise ValueError(f"{where}: для модификаторов проклятия нужна duration")
        if not modifiers and duration != 0:
            raise ValueError(f"{where}: duration без modifiers не имеет смысла")
    elif category == "sorcery":
        if not modifiers:
            raise ValueError(
                f"{where}: ворожба должна давать дебафф (modifiers)"
            )
        if duration < 1:
            raise ValueError(f"{where}: ворожба должна длиться хотя бы 1 ход")
        if upkeep < 1:
            raise ValueError(
                f"{where}: ворожба должна тратить ману каждый ход (upkeep)"
            )
        if residual_turns < 1:
            raise ValueError(
                f"{where}: у ворожбы должен быть остаточный эффект (residual_turns)"
            )


def _parse_spell(key: str, raw: Any) -> Spell:
    item = mapping(raw, f"spells.{key}")
    category = text(item.get("category"), f"spells.{key}.category")
    if category not in SPELL_CATEGORY_KEYS:
        raise ValueError(f"spells.{key}: неизвестная категория «{category}»")
    duration = integer(
        item.get("duration", 0), f"spells.{key}.duration", minimum=0, maximum=99
    )
    upkeep = integer(
        item.get("upkeep", 0), f"spells.{key}.upkeep", minimum=0, maximum=999
    )
    residual_turns = integer(
        item.get("residual_turns", 0),
        f"spells.{key}.residual_turns",
        minimum=0,
        maximum=99,
    )
    effect = _parse_effect(key, category, item.get("effect", {}))
    _validate_category_effect(
        key, category, effect, duration, upkeep, residual_turns
    )
    return Spell(
        key=key,
        name=text(item.get("name"), f"spells.{key}.name"),
        category=category,
        cost=integer(item.get("cost"), f"spells.{key}.cost", minimum=1),
        description=text(item.get("description"), f"spells.{key}.description"),
        effect=effect,
        icon=text(item.get("icon", ""), f"spells.{key}.icon", allow_empty=True),
        effect_text=text(item.get("effect_text"), f"spells.{key}.effect_text"),
        duration=duration,
        upkeep=upkeep,
        residual_turns=residual_turns,
    )


def _parse_catalog(data: dict[str, Any]) -> SpellCatalog:
    """Проверяет метаданные категорий, тексты и все заклинания."""

    order, categories = _parse_categories(
        data.get("category_order"), data.get("categories")
    )
    texts = _parse_texts(data.get("texts"), "spells: texts", _REQUIRED_TEXTS)
    messages = _parse_texts(
        data.get("messages"), "spells: messages", _REQUIRED_MESSAGES
    )
    raw_spells = mapping(data.get("spells"), "spells: spells")
    spells: dict[str, Spell] = {}
    for key, item in raw_spells.items():
        if not isinstance(key, str) or not key:
            raise ValueError("spells: ключ заклинания должен быть строкой")
        spells[key] = _parse_spell(key, item)
    return SpellCatalog(
        order=order,
        categories=categories,
        texts=texts,
        messages=messages,
        spells=spells,
    )


def _parse_spells(data: dict[str, Any]) -> dict[str, Spell]:
    """Разбирает конфиг и возвращает словарь заклинаний (для тестов и загрузчика)."""

    return _parse_catalog(data).spells


_DEFAULT_CATALOG: SpellCatalog = _parse_catalog(DEFAULT_SPELLS_DATA)

CATALOG: SpellCatalog = load_validated(
    "spells",
    DEFAULT_SPELLS_DATA,
    _parse_catalog,
    fallback_note="Используются встроенные заклинания.",
)
SPELLS: dict[str, Spell] = CATALOG.spells
SPELL_CATEGORY_ORDER: tuple[str, ...] = CATALOG.order
SPELL_CATEGORIES: dict[str, dict[str, str]] = CATALOG.categories
SPELL_TEXTS: dict[str, str] = CATALOG.texts
SPELL_MESSAGES: dict[str, str] = CATALOG.messages


def category_label(category: str) -> str:
    """Подпись категории заклинаний из конфига."""

    return SPELL_CATEGORIES.get(category, {}).get("label", category)


def category_icon(category: str) -> str:
    """Имя значка категории заклинаний из конфига."""

    return SPELL_CATEGORIES.get(category, {}).get("icon", "")


def spells_by_category(category: str) -> list[Spell]:
    """Заклинания одной категории в порядке объявления в JSON."""

    return [spell for spell in SPELLS.values() if spell.category == category]


def spell_cost_text(spell: Spell) -> str:
    """Цена заклинания в мане по шаблону ``texts.cost``."""

    return render(SPELL_TEXTS["cost"], cost=spell.cost)


def spell_upkeep_text(spell: Spell) -> str:
    """Стоимость поддержания заклинания за ход."""

    return render(SPELL_TEXTS["upkeep"], upkeep=spell.upkeep)


def spell_duration_text(spell: Spell) -> str:
    """Краткая строка о длительности, поддержании и остаточном эффекте."""

    parts: list[str] = []
    if spell.duration:
        parts.append(render(SPELL_TEXTS["duration"], turns=spell.duration))
    if spell.upkeep:
        parts.append(render(SPELL_TEXTS["upkeep"], upkeep=spell.upkeep))
    if spell.residual_turns:
        parts.append(render(SPELL_TEXTS["residual"], turns=spell.residual_turns))
    return " · ".join(parts)


def spell_meta_text(spell: Spell, target_name: str = "") -> str:
    """Строка состояния карточки: цель, длительность, поддержание, остаток."""

    parts: list[str] = []
    if spell.hits_enemy and target_name:
        parts.append(render(SPELL_TEXTS["target_prefix"], name=target_name))
    duration = spell_duration_text(spell)
    if duration:
        parts.append(duration)
    return " · ".join(parts)


def active_spell_status(effect: Any) -> str:
    """Текст фазы активного эффекта: действует или остаточный период."""

    if effect.turns_left > 0:
        status = render(SPELL_TEXTS["active_status"], turns=effect.turns_left)
        if effect.upkeep:
            status += " · " + render(SPELL_TEXTS["upkeep"], upkeep=effect.upkeep)
        return status
    if effect.residual_left > 0:
        return render(SPELL_TEXTS["residual_status"], turns=effect.residual_left)
    return ""


def spell_target_label(state: Any) -> str:
    """Название выбранной державы-цели для проклятий и ворожбы."""

    return nation_name(getattr(state, "spell_target", ""))


def set_spell_target(state: Any, key: str) -> tuple[bool, str]:
    """Выбирает державу-цель для проклятий и ворожбы."""

    if key not in FOREIGN_NATION_KEYS:
        return False, SPELL_MESSAGES["unknown_target"]
    state.spell_target = key
    message = render(SPELL_TEXTS["target_updated"], name=nation_name(key))
    return True, message
