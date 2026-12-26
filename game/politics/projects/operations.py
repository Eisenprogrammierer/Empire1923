"""Исполнение проектов: платные стройки, эффекты, статусы и рост.

Выделено из ``game.politics.projects``: операции над состоянием и
форматирование цен/эффектов. Каталог и парсеры лежат в ``catalog``.
"""

from __future__ import annotations

from collections.abc import Iterator, Mapping
from typing import TYPE_CHECKING, Any

import game.world.rules as game_rules
from game.core.content import render
from game.politics.projects.catalog import (
    _EFFECT_CAPS,
    CATALOG,
    ProjectBuilding,
)
from game.politics.projects.inflation import inflated_price
from game.world.nations import FOREIGN_NATION_KEYS

if TYPE_CHECKING:
    from game.campaign.state import GameState


# --------------------------------------------------------------- форматирование


def _format_number(value: float) -> str:
    rounded = round(float(value), 2)
    if abs(rounded - round(rounded)) < 1e-9:
        return str(round(rounded))
    return f"{rounded:.2f}".rstrip("0").rstrip(".")


def price_text(money: int, mana: int) -> str:
    """Цена в едином формате из ``projects.json`` (золото и/или мана)."""

    rules = CATALOG.rules
    if money and mana:
        return render(rules.cost_both_format, money=money, mana=mana)
    if money:
        return render(rules.cost_money_format, money=money)
    if mana:
        return render(rules.cost_mana_format, mana=mana)
    return ""


def project_price(state: GameState, building: ProjectBuilding) -> tuple[int, int]:
    """Текущая цена проекта с учётом инфляции золота."""

    return inflated_price(state, building.money_cost, building.mana_cost)


def cost_text(building: ProjectBuilding, state: GameState | None = None) -> str:
    """Цена проекта в едином формате из ``projects.json``.

    Без ``state`` возвращается базовая цена каталога; с состоянием — цена с
    учётом текущей инфляции.
    """

    if state is None:
        return price_text(building.money_cost, building.mana_cost)
    return price_text(*project_price(state, building))


def turns_text(building: ProjectBuilding) -> str:
    """Строка срока строительства проекта."""

    return render(CATALOG.rules.turns_format, turns=building.build_turns)


def _manpower_effect_text(amounts: Mapping[str, int]) -> str:
    parts = [
        f"{int(value)} {game_rules.MANPOWER_LABELS.get(kind, kind).lower()}"
        for kind, value in amounts.items()
        if int(value) > 0
    ]
    return CATALOG.rules.people_separator.join(parts)


def effect_text(building: ProjectBuilding) -> str:
    """Человекочитаемый список эффектов проекта."""

    rules = CATALOG.rules
    parts: list[str] = []
    for name in rules.effect_order:
        if name not in building.effects:
            continue
        value = building.effects[name]
        if name == "manpower_per_turn":
            rendered_value = _manpower_effect_text(value)
            if not rendered_value:
                continue
            parts.append(
                render(
                    rules.effect_formats[name],
                    label=rules.effect_labels[name],
                    value=rendered_value,
                )
            )
            continue
        numeric = float(value)
        parts.append(
            render(
                rules.effect_formats[name],
                label=rules.effect_labels[name],
                value=_format_number(numeric),
                percent=_format_number(numeric * 100),
                per1000=_format_number(numeric * 1000),
            )
        )
    return rules.effects_separator.join(parts)


# --------------------------------------------------------------- состояние


def _province_map(state: GameState) -> dict[str, Any]:
    return {province.key: province for province in state.provinces}


def active_records(state: GameState) -> Iterator[tuple[ProjectBuilding, dict[str, Any]]]:
    """Завершённые проекты в провинциях, всё ещё принадлежащих игроку."""

    provinces = _province_map(state)
    raw = state.projects if isinstance(state.projects, dict) else {}
    for province_key, entries in raw.items():
        province = provinces.get(province_key)
        if province is None or not province.is_player:
            continue
        if not isinstance(entries, dict):
            continue
        for key, record in entries.items():
            if not isinstance(record, dict):
                continue
            if record.get("turns_left", 1) != 0:
                continue
            building = CATALOG.buildings.get(key)
            if building is None:
                continue
            yield building, record


def player_effect(state: GameState, name: str) -> float:
    """Суммарный дружественный эффект завершённых проектов (с потолком)."""

    if name == "manpower_per_turn":
        raise ValueError("manpower_per_turn возвращается через manpower_gain")
    total = 0.0
    for building, _record in active_records(state):
        if building.target != "self":
            continue
        value = building.effects.get(name)
        if isinstance(value, (int, float)) and not isinstance(value, bool):
            total += float(value)
    cap_key = _EFFECT_CAPS.get(name)
    if cap_key is not None:
        total = min(total, float(getattr(CATALOG.rules, cap_key)))
    return max(0.0, total)


def enemy_effect(state: GameState, target: str, name: str) -> float:
    """Суммарный враждебный эффект завершённых проектов против державы."""

    total = 0.0
    for building, record in active_records(state):
        if building.target != "enemy" or record.get("target") != target:
            continue
        value = building.effects.get(name)
        if isinstance(value, (int, float)) and not isinstance(value, bool):
            total += float(value)
    cap_key = _EFFECT_CAPS.get(name)
    if cap_key is not None:
        total = min(total, float(getattr(CATALOG.rules, cap_key)))
    return max(0.0, total)


def manpower_gain(state: GameState) -> dict[str, int]:
    """Ежеходный прирост людских ресурсов от завершённых проектов."""

    result: dict[str, int] = {}
    for building, _record in active_records(state):
        if building.target != "self":
            continue
        amounts = building.effects.get("manpower_per_turn")
        if not isinstance(amounts, dict):
            continue
        for kind, amount in amounts.items():
            result[kind] = result.get(kind, 0) + int(amount)
    return {kind: amount for kind, amount in result.items() if amount > 0}


def completed_keys(state: GameState) -> set[str]:
    """Ключи проектов, построенных хотя бы в одной провинции игрока."""

    return {building.key for building, _record in active_records(state)}


def completed_count(state: GameState) -> int:
    """Сколько видов проектов уже построено."""

    return len(completed_keys(state))


def building_record(
    state: GameState, province_key: str, building_key: str
) -> dict[str, Any] | None:
    """Запись о стройке или готовом здании в провинции."""

    raw = state.projects if isinstance(state.projects, dict) else {}
    entries = raw.get(province_key)
    if not isinstance(entries, dict):
        return None
    record = entries.get(building_key)
    return record if isinstance(record, dict) else None


def project_status(state: GameState, province_key: str, building_key: str) -> str:
    """Состояние проекта в провинции: ``none``, ``building`` или ``built``."""

    record = building_record(state, province_key, building_key)
    if record is None:
        return "none"
    return "building" if int(record.get("turns_left", 1)) > 0 else "built"


def normalize_projects(raw: Any, province_keys: set[str]) -> dict[str, dict[str, dict[str, Any]]]:
    """Чистит записи проектов для ``ensure_projects`` старых сейвов."""

    if not isinstance(raw, dict):
        return {}
    cleaned: dict[str, dict[str, dict[str, Any]]] = {}
    for province_key, entries in raw.items():
        if province_key not in province_keys or not isinstance(entries, dict):
            continue
        for key, record in entries.items():
            building = CATALOG.buildings.get(key)
            if building is None or not isinstance(record, dict):
                continue
            raw_turns = record.get("turns_left", 0)
            if isinstance(raw_turns, bool) or not isinstance(raw_turns, int):
                raw_turns = 0
            turns = max(0, min(CATALOG.rules.build_turns_max, raw_turns))
            target = record.get("target", "")
            if not isinstance(target, str):
                target = ""
            if building.is_enemy:
                if target not in FOREIGN_NATION_KEYS:
                    target = FOREIGN_NATION_KEYS[0]
            else:
                target = ""
            cleaned.setdefault(province_key, {})[key] = {
                "turns_left": turns,
                "target": target,
            }
    return cleaned


def validate_projects(
    raw: Any, province_keys: set[str]
) -> dict[str, dict[str, dict[str, Any]]]:
    """Строгая проверка поля ``projects`` при загрузке сохранения."""

    where = "состояние: projects"
    if not isinstance(raw, dict):
        raise ValueError(f"{where}: ожидался объект")
    result: dict[str, dict[str, dict[str, Any]]] = {}
    for province_key, entries in raw.items():
        if not isinstance(province_key, str) or province_key not in province_keys:
            raise ValueError(f"{where}: неизвестная провинция «{province_key}»")
        if not isinstance(entries, dict):
            raise ValueError(f"{where}.{province_key}: ожидался объект")
        for key, record in entries.items():
            building = CATALOG.buildings.get(key)
            if building is None:
                raise ValueError(f"{where}.{province_key}: неизвестный проект «{key}»")
            if not isinstance(record, dict):
                raise ValueError(f"{where}.{province_key}.{key}: ожидался объект")
            raw_turns = record.get("turns_left", 0)
            if (
                isinstance(raw_turns, bool)
                or not isinstance(raw_turns, int)
                or not 0 <= raw_turns <= CATALOG.rules.build_turns_max
            ):
                raise ValueError(
                    f"{where}.{province_key}.{key}: срок должен быть целым числом "
                    f"от 0 до {CATALOG.rules.build_turns_max}"
                )
            raw_target = record.get("target", "")
            if not isinstance(raw_target, str):
                raise ValueError(f"{where}.{province_key}.{key}: цель должна быть строкой")
            if building.is_enemy:
                if raw_target not in FOREIGN_NATION_KEYS:
                    raise ValueError(
                        f"{where}.{province_key}.{key}: неизвестная цель «{raw_target}»"
                    )
            elif raw_target:
                raise ValueError(
                    f"{where}.{province_key}.{key}: у дружественного проекта не должно быть цели"
                )
            result.setdefault(province_key, {})[key] = {
                "turns_left": raw_turns,
                "target": raw_target,
            }
    return result


# --------------------------------------------------------------- действия


def project_block_reason(
    state: GameState,
    building_key: str,
    province_key: str,
    target: str | None = None,
) -> str:
    """Причина запрета закладки проекта или пустая строка."""

    reasons = CATALOG.reasons
    building = CATALOG.buildings.get(building_key)
    if building is None:
        return reasons["unknown_building"]
    province = state.get_province(province_key)
    if province is None:
        return reasons["province_not_found"]
    if not province.is_player:
        return reasons["not_yours"]
    status = project_status(state, province_key, building_key)
    if status == "building":
        return render(
            reasons["already_building"],
            name=building.name,
            province=province.name,
        )
    if status == "built":
        return render(
            reasons["already_built"],
            name=building.name,
            province=province.name,
        )
    if building.is_enemy:
        resolved = state.project_target if target is None else target
        if not resolved:
            return reasons["no_target"]
        if resolved not in FOREIGN_NATION_KEYS or resolved not in state.nations:
            return reasons["invalid_target"]
    money_cost, mana_cost = project_price(state, building)
    if state.metrics.money < money_cost:
        return render(reasons["not_enough_gold"], cost=money_cost)
    if mana_cost and state.metrics.mana < mana_cost:
        return render(reasons["not_enough_mana"], cost=mana_cost)
    return ""


def build_project(
    state: GameState,
    building_key: str,
    province_key: str,
    target: str | None = None,
) -> tuple[bool, str]:
    """Закладывает проект в провинции и возвращает ``(успех, сообщение)``."""

    building = CATALOG.buildings.get(building_key)
    if building is None:
        return False, CATALOG.reasons["unknown_building"]
    reason = project_block_reason(state, building_key, province_key, target)
    if reason:
        return False, reason
    province = state.get_province(province_key)
    assert province is not None
    resolved_target = ""
    nation_label = ""
    if building.is_enemy:
        resolved_target = state.project_target if target is None else target
        nation = state.nations.get(resolved_target)
        nation_label = nation.name if nation is not None else resolved_target
    money_cost, mana_cost = project_price(state, building)
    if money_cost:
        state.metrics.spend_money(money_cost)
    if mana_cost:
        state.metrics.spend_mana(mana_cost)
    state.projects.setdefault(province_key, {})[building.key] = {
        "turns_left": building.build_turns,
        "target": resolved_target,
    }
    template = (
        CATALOG.messages["build_started_target"]
        if building.is_enemy
        else CATALOG.messages["build_started"]
    )
    message = render(
        template,
        name=building.name,
        province=province.name,
        target=nation_label,
        cost=price_text(money_cost, mana_cost),
        turns=building.build_turns,
    )
    state.log.append(message)
    return True, message


def tick_projects(state: GameState) -> list[str]:
    """Уменьшает сроки строек, завершает объекты и бьёт по стабильности врагов."""

    events: list[str] = []
    provinces = _province_map(state)
    for province_key, entries in list(state.projects.items()):
        province = provinces.get(province_key)
        if province is None or not isinstance(entries, dict):
            continue
        for key in list(entries):
            record = entries.get(key)
            if not isinstance(record, dict):
                continue
            turns = record.get("turns_left", 0)
            if not isinstance(turns, int) or isinstance(turns, bool) or turns <= 0:
                continue
            turns -= 1
            record["turns_left"] = max(0, turns)
            if turns > 0:
                continue
            building = CATALOG.buildings.get(key)
            if building is None:
                continue
            target = record.get("target", "")
            if building.is_enemy:
                nation = state.nations.get(str(target))
                events.append(
                    render(
                        CATALOG.messages["build_done_target"],
                        name=building.name,
                        province=province.name,
                        target=nation.name if nation is not None else str(target),
                    )
                )
            else:
                events.append(
                    render(
                        CATALOG.messages["build_done"],
                        name=building.name,
                        province=province.name,
                    )
                )

    applied: dict[str, float] = {}
    for building, record in list(active_records(state)):
        if building.target != "enemy":
            continue
        loss = float(building.effects.get("enemy_stability_per_turn", 0.0))
        if loss <= 0:
            continue
        target = str(record.get("target", ""))
        nation = state.nations.get(target)
        if nation is None:
            continue
        cap = float(CATALOG.rules.max_enemy_stability_per_turn)
        already = applied.get(target, 0.0)
        allowed = max(0.0, cap - already)
        actual_loss = min(loss, allowed)
        if actual_loss <= 0:
            continue
        before = nation.stability
        nation.stability = max(0.0, min(100.0, before - actual_loss))
        actual = round(before - nation.stability)
        applied[target] = already + actual_loss
        if actual > 0:
            events.append(
                render(
                    CATALOG.messages["enemy_stability_tick"],
                    name=building.name,
                    nation=nation.name,
                    loss=actual,
                )
            )
    return events


def project_growth_events(state: GameState) -> list[str]:
    """Начисляет людские ресурсы от завершённых проектов и возвращает текст."""

    gain = manpower_gain(state)
    if not gain:
        return []
    state.metrics.add_manpower(gain)
    total = sum(gain.values())
    details = _manpower_effect_text(gain)
    return [
        render(
            CATALOG.messages["project_growth"],
            gain=total,
            details=details,
        )
    ]


def build_context(state: GameState) -> dict[str, str]:
    """Показатели партии и счётчики проектов для шаблонов экрана."""

    from game.agents.fsm import build_context as build_council_context

    context = build_council_context(state)
    context["built_projects"] = str(completed_count(state))
    context["total_projects"] = str(len(CATALOG.buildings))
    return context
