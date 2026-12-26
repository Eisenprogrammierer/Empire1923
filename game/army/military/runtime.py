"""Боевые расчёты, размещение, экземпляры и академии военной системы.

Выделено из ``game.army.military``: функции чтения/изменения состояния,
статусы и мощь формирований, размещение, найм/роспуск, академии и доли
состава. Каталог и операции конструктора/боёв — в соседних модулях.
"""

from __future__ import annotations

import math
from collections import Counter
from collections.abc import Iterable, Mapping
from typing import TYPE_CHECKING, Any

import game.politics.laws as laws_cfg
from game.army.military.catalog import (
    _STATUS_KEYS,
    CATALOG,
    modifier_for,
    modifier_label,
    modifier_multiplier,
    status_def,
)
from game.army.military.models import Formation, FormationType, UnitInstance
from game.army.units import UNITS
from game.core.content import render
from game.society import demography as demography_cfg

if TYPE_CHECKING:
    from game.campaign.state import GameState


def _instances_by_id(state: GameState) -> dict[int, UnitInstance]:
    return {instance.id: instance for instance in state.unit_instances}


def _formations_by_id(state: GameState) -> dict[str, Formation]:
    return {formation.id: formation for formation in state.formations}


def formation_units(
    state: GameState, formation: Formation
) -> list[UnitInstance]:
    """Все бойцы подразделения, включая вложенные дочерние формирования."""

    by_id = _instances_by_id(state)
    result: list[UnitInstance] = []
    seen: set[str] = set()

    def collect(current: Formation) -> None:
        if current.id in seen:
            return
        seen.add(current.id)
        for unit_id in current.unit_ids:
            instance = by_id.get(unit_id)
            if instance is not None:
                result.append(instance)
        for child_id in current.child_ids:
            child = _formations_by_id(state).get(child_id)
            if child is not None and child.district == current.district:
                collect(child)

    collect(formation)
    return result


def _leaf_formations(state: GameState, formation: Formation) -> list[Formation]:
    by_id = _formations_by_id(state)
    result: list[Formation] = []
    seen: set[str] = set()

    def collect(current: Formation) -> None:
        if current.id in seen:
            return
        seen.add(current.id)
        if current.child_ids:
            for child_id in current.child_ids:
                child = by_id.get(child_id)
                if child is not None:
                    collect(child)
        else:
            result.append(current)

    collect(formation)
    return result


def formation_status(state: GameState, formation: Formation) -> str:
    """Статус укомплектованности: insufficient / optimal / excess."""

    definition = CATALOG.formations[formation.type]
    insufficient, optimal, excess = _STATUS_KEYS
    if definition.base:
        units = formation_units(state, formation)
        count = len(units)
        command_ranks = set(CATALOG.modifiers.order[2:5])
        nco_count = sum(
            1 for instance in units if modifier_for(instance) in command_ranks
        )
        soldiers = count - nco_count
        if count < definition.optimal_min or nco_count == 0:
            return insufficient
        if count > definition.optimal_max:
            return excess
        if definition.max_soldiers_per_nco > 0:
            if soldiers > nco_count * definition.max_soldiers_per_nco:
                return excess
        elif soldiers > 0 and nco_count == 0:
            return excess
        return optimal
    children = [child for child in formation.child_ids if child]
    count = len(children)
    if count < definition.optimal_min:
        return insufficient
    if count > definition.optimal_max:
        return excess
    return optimal


def formation_personnel(state: GameState, formation: Formation) -> int:
    """Численность подразделения от штатного размера отделения."""

    definition = CATALOG.formations[formation.type]
    if definition.base:
        return len(formation_units(state, formation)) * CATALOG.rules.squad_staff_size
    by_id = _formations_by_id(state)
    total = 0
    for child_id in formation.child_ids:
        child = by_id.get(child_id)
        if child is not None:
            total += formation_personnel(state, child)
    return total


def formation_attack(state: GameState, formation: Formation) -> float:
    """Базовая атакующая сила подразделения без RPS и рельефа."""

    return _formation_stat(state, formation, "attack")


def formation_defense(state: GameState, formation: Formation) -> float:
    """Базовая оборонительная сила подразделения без RPS и рельефа."""

    return _formation_stat(state, formation, "defense")


def _formation_stat(
    state: GameState, formation: Formation, stat: str
) -> float:
    definition = CATALOG.formations[formation.type]
    if not definition.base:
        by_id = _formations_by_id(state)
        return sum(
            _formation_stat(state, child, stat)
            for child_id in formation.child_ids
            if (child := by_id.get(child_id)) is not None
        )
    status_multiplier = status_def(formation_status(state, formation)).multiplier
    stat_percent = "attack_percent" if stat == "attack" else "defense_percent"
    total = 0.0
    for instance in formation_units(state, formation):
        unit = UNITS.get(instance.unit_key)
        if unit is None:
            continue
        value = unit.attack if stat == "attack" else unit.defense
        quality = (
            demography_cfg.quality_multiplier("strength", instance.strength)
            * demography_cfg.quality_multiplier(
                "intelligence", instance.intelligence
            )
        )
        total += (
            value
            * laws_cfg.unit_stat_multiplier(state, unit.key, stat_percent)
            * modifier_multiplier(instance)
            * status_multiplier
            * quality
        )
    return total


def formation_power(state: GameState, formation: Formation) -> int:
    """Отображаемая боевая сила подразделения."""

    return round(
        (formation_attack(state, formation) + formation_defense(state, formation))
        / 2.0
    )


def formation_modifier_counts(
    state: GameState, formation: Formation
) -> dict[str, int]:
    """Сколько бойцов каждого звания входит в подразделение."""

    counts: Counter[str] = Counter(
        modifier_for(instance) for instance in formation_units(state, formation)
    )
    return {key: counts.get(key, 0) for key in CATALOG.modifiers.order}


def formation_modifiers_text(state: GameState, formation: Formation) -> str:
    """Краткая строка модификаторов подразделения."""

    counts = formation_modifier_counts(state, formation)
    parts = [
        f"{modifier_label(key)} ×{count}"
        for key, count in counts.items()
        if count > 0
    ]
    return ", ".join(parts) if parts else CATALOG.screen["no_modifiers"]


# ------------------------------------------------------------- боеготовность


def readiness_for(instance: UnitInstance) -> str:
    """Категория боеготовности бойца.

    Небоеспособность определяется способностями; боевое крещение переводит
    рекрута/ополченца/кадровика в солдаты, а солдат после более чем
    ``warrior_battles_more_than`` боёв — в воины.
    """

    rules = CATALOG.readiness
    (
        noncombatant,
        _civilian,
        militia,
        recruit,
        cadre,
        soldier,
        warrior,
    ) = rules.order
    if (
        instance.strength == "disabled"
        or instance.intelligence == "mentally_retarded"
    ):
        return noncombatant
    explicit = instance.readiness
    if instance.battles > rules.warrior_battles_more_than:
        return warrior
    if instance.battles > 0:
        return soldier
    if instance.academy > 0:
        return cadre
    if explicit in rules.order and explicit != noncombatant:
        return explicit
    modifiers = CATALOG.modifiers
    if instance.age <= modifiers.recruit_max_age:
        return recruit
    if instance.age < modifiers.nco_min_age:
        return militia
    return cadre


def readiness_label(key: str) -> str:
    """Название категории боеготовности из JSON."""

    return CATALOG.readiness.labels.get(key, key)


def _allocate_readiness(
    total: int, keys: list[str], weights: Mapping[str, float]
) -> dict[str, int]:
    """Целочисленное распределение методом наибольших остатков."""

    result = {key: 0 for key in keys}
    if total <= 0 or not keys:
        return result
    safe = {key: max(0.0, float(weights.get(key, 0.0))) for key in keys}
    summary = sum(safe.values())
    if summary <= 0:
        safe = {key: 1.0 for key in keys}
        summary = float(len(keys))
    exact = {key: total * safe[key] / summary for key in keys}
    for key in keys:
        result[key] = math.floor(exact[key])
    remainder = total - sum(result.values())
    order = sorted(
        keys, key=lambda key: (-(exact[key] - result[key]), keys.index(key))
    )
    for index in range(remainder):
        result[order[index % len(order)]] += 1
    return result


def readiness_counts(state: GameState) -> dict[str, int]:
    """Детерминированное распределение населения по 7 категориям готовности."""

    rules = CATALOG.readiness
    noncombatant = rules.order[0]
    total = max(0, int(state.metrics.total_manpower))
    if total <= 0:
        return {key: 0 for key in rules.order}
    demo = getattr(state, "demography", None)
    sex_age = getattr(demo, "sex_age", {}) if demo is not None else {}
    demography_total = sum(
        int(value) for groups in sex_age.values() for value in groups.values()
    )
    base = max(1, demography_total)
    strength = getattr(demo, "strength", {}) if demo is not None else {}
    intelligence = (
        getattr(demo, "intelligence", {}) if demo is not None else {}
    )
    disabled_share = max(
        0.0, float(strength.get("disabled", 0)) / base
    )
    retarded_share = max(
        0.0, float(intelligence.get("mentally_retarded", 0)) / base
    )
    union = min(
        1.0,
        disabled_share + retarded_share - disabled_share * retarded_share,
    )
    noncombatant_count = max(0, min(total, round(total * union)))
    remaining = total - noncombatant_count
    keys = [key for key in rules.order if key != noncombatant]
    weights = {key: float(rules.weights.get(key, 0.0)) for key in keys}
    for instance in getattr(state, "unit_instances", []) or []:
        if getattr(instance, "owner", "") != "player":
            continue
        category = readiness_for(instance)
        if category in weights:
            weights[category] += rules.army_weight
    pool = getattr(state, "officer_pool", {}) or {}
    graduates = max(0, int(pool.get("officer", 0))) + max(
        0, int(pool.get("general", 0))
    )
    cadre = rules.order[4]
    if cadre in weights:
        weights[cadre] += rules.graduate_weight * graduates
    battles = len(getattr(state, "battles", []) or [])
    warrior = rules.order[6]
    if warrior in weights:
        weights[warrior] += rules.battle_weight * battles
    allocated = _allocate_readiness(remaining, keys, weights)
    allocated[noncombatant] = noncombatant_count
    return {key: int(allocated.get(key, 0)) for key in rules.order}


def refresh_readiness_levels(state: GameState) -> dict[str, int]:
    """Пересчитывает боеготовность населения и сохраняет её в демографию."""

    counts = readiness_counts(state)
    demo = getattr(state, "demography", None)
    if demo is not None and hasattr(demo, "readiness_levels"):
        demo.readiness_levels = counts
    return counts


def normalize_readiness(state: GameState) -> dict[str, int]:
    """Нормализует категории боеготовности всех бойцов и распределение."""

    for instance in state.unit_instances:
        instance.readiness = readiness_for(instance)
    return refresh_readiness_levels(state)


def finish_battle_readiness(
    state: GameState, participant_ids: set[int]
) -> None:
    """Зачисляет бой участникам и меняет их боеготовность по итогам боя."""

    for instance in state.unit_instances:
        if instance.id in participant_ids:
            instance.battles += 1
            instance.readiness = readiness_for(instance)
    refresh_readiness_levels(state)


# ------------------------------------------------------------------ размещение


def _district_has_carrier(state: GameState, district_key: str) -> bool:
    carrier_keys = set(CATALOG.placement["aircraft_carriers"])
    return any(
        instance.district == district_key
        and instance.unit_key in carrier_keys
        for instance in state.unit_instances
    )


def unit_placement_allowed(
    state: GameState, unit_key: str, district_key: str
) -> bool:
    """Проверяет инвариант размещения боевой единицы в округе."""

    unit = UNITS.get(unit_key)
    province = state.get_province(district_key)
    if unit is None or province is None:
        return False
    terrain = province.terrain
    placement = unit.placement
    if placement == "land":
        return terrain in CATALOG.placement["land"]
    if placement == "small_ship":
        return terrain in CATALOG.placement["small_ship"]
    if placement == "capital_ship":
        return terrain in CATALOG.placement["capital_ship"]
    if placement == "aircraft":
        if terrain in CATALOG.placement["aircraft_land"]:
            return True
        if terrain in CATALOG.placement["aircraft_water"]:
            return _district_has_carrier(state, district_key)
        return False
    return False


def placement_reason(
    state: GameState, unit_key: str, district_key: str
) -> str:
    """Причина запрета размещения или пустая строка."""

    province = state.get_province(district_key)
    if province is None:
        return CATALOG.battle.reasons["unknown_district"]
    unit = UNITS.get(unit_key)
    if unit is None:
        return CATALOG.battle.reasons["unknown_formation"]
    if unit_placement_allowed(state, unit_key, district_key):
        return ""
    return render(
        CATALOG.battle.reasons["placement_forbidden"],
        name=unit.name,
        terrain=province.terrain_label,
    )


def _choose_player_district(state: GameState, unit_key: str) -> str:
    preferred = CATALOG.rules.default_district
    province = state.get_province(preferred)
    if (
        province is not None
        and province.is_player
        and unit_placement_allowed(state, unit_key, preferred)
    ):
        return preferred
    for province in state.player_provinces:
        if unit_placement_allowed(state, unit_key, province.key):
            return province.key
    return ""


def recruit_placement_reason(
    state: GameState, unit_key: str, district_key: str | None = None
) -> str:
    """Проверка округа для найма; пустая строка, если размещение возможно."""

    unit = UNITS.get(unit_key)
    if unit is None:
        return CATALOG.battle.reasons["unknown_formation"]
    if district_key:
        province = state.get_province(district_key)
        if province is None:
            return CATALOG.battle.reasons["unknown_district"]
        if not province.is_player:
            return CATALOG.battle.reasons["not_yours"]
        return placement_reason(state, unit_key, district_key)
    if _choose_player_district(state, unit_key):
        return ""
    return render(CATALOG.battle.reasons["no_valid_district"], name=unit.name)


# ------------------------------------------------------------------ экземпляры


def _next_instance_id(state: GameState) -> int:
    return max((instance.id for instance in state.unit_instances), default=0) + 1


def _next_formation_id(state: GameState) -> str:
    used = {formation.id for formation in state.formations}
    number = 1
    while f"f{number}" in used:
        number += 1
    return f"f{number}"


def _make_instance(
    state: GameState,
    unit_key: str,
    owner: str,
    district: str,
    *,
    formation_id: str = "",
    age: int | None = None,
    battles: int | None = None,
    profile: Mapping[str, str] | None = None,
) -> UnitInstance:
    if profile is None:
        try:
            profile = demography_cfg.sample_profile(state)
        except (ValueError, AttributeError):
            profile = {}
    instance = UnitInstance(
        id=_next_instance_id(state),
        unit_key=unit_key,
        owner=owner,
        district=district,
        age=CATALOG.rules.starting_age if age is None else age,
        battles=CATALOG.rules.starting_battles if battles is None else battles,
        academy=0,
        formation_id=formation_id,
        sex=str(profile.get("sex", "male")),
        age_group=str(profile.get("age_group", "young")),
        intelligence=str(profile.get("intelligence", "average")),
        strength=str(profile.get("strength", "average")),
    )
    instance.readiness = readiness_for(instance)
    state.unit_instances.append(instance)
    return instance


def add_recruited_unit(
    state: GameState, unit_key: str, district_key: str | None = None
) -> UnitInstance | None:
    """Создаёт новый экземпляр купленной единицы в подходящем округе."""

    district = district_key or _choose_player_district(state, unit_key)
    if not district or not unit_placement_allowed(state, unit_key, district):
        return None
    instance = _make_instance(
        state, unit_key, "player", district, age=0, battles=0
    )
    refresh_readiness_levels(state)
    return instance


def remove_promoted_unit(state: GameState, unit_key: str) -> bool:
    """Убирает один экземпляр игрока при роспуске боевой единицы."""

    playable = [
        instance
        for instance in state.unit_instances
        if instance.owner == "player" and instance.unit_key == unit_key
    ]
    if not playable:
        return False
    playable.sort(key=lambda item: (item.formation_id != "", item.id))
    target = playable[0]
    detach_instance(state, target)
    if target in state.unit_instances:
        state.unit_instances.remove(target)
    refresh_readiness_levels(state)
    return True


def detach_instance(state: GameState, instance: UnitInstance) -> None:
    """Открепляет бойца от подразделения и чистит опустевшие формирования."""

    if instance.formation_id:
        formation = _formations_by_id(state).get(instance.formation_id)
        if formation is not None and instance.id in formation.unit_ids:
            formation.unit_ids.remove(instance.id)
        instance.formation_id = ""
        if formation is not None:
            _cleanup_formations(state)


def _cleanup_formations(state: GameState) -> None:
    """Удаляет пустые формирования и подчищает ссылки на них."""

    changed = True
    while changed:
        changed = False
        alive = {formation.id for formation in state.formations}
        for formation in state.formations:
            formation.child_ids = [
                child_id for child_id in formation.child_ids if child_id in alive
            ]
        by_id = _formations_by_id(state)
        empty = [
            formation
            for formation in state.formations
            if not formation.unit_ids and not formation.child_ids
        ]
        for formation in empty:
            parent = by_id.get(formation.parent_id)
            if parent is not None and formation.id in parent.child_ids:
                parent.child_ids.remove(formation.id)
            for instance in state.unit_instances:
                if instance.formation_id == formation.id:
                    instance.formation_id = ""
            state.formations.remove(formation)
            changed = True


# -------------------------------------------------------------------- академии


def academy_state(state: GameState, key: str) -> dict[str, Any]:
    """Приводит запись академии к безопасному виду и возвращает её."""

    record = state.academies.get(key)
    if not isinstance(record, dict):
        record = {"active": False, "turns_left": 0}
        state.academies[key] = record
    record.setdefault("active", False)
    record.setdefault("turns_left", 0)
    return record


def academy_is_active(state: GameState, key: str) -> bool:
    """Действует ли академия в данный момент."""

    return bool(academy_state(state, key).get("active", False))


def academy_upkeep(state: GameState) -> int:
    """Суммарное содержание действующих академий за ход."""

    total = 0
    for key in CATALOG.academies_order:
        definition = CATALOG.academies[key]
        if academy_is_active(state, key):
            total += definition.upkeep
    return total


def academy_block_reason(state: GameState, key: str) -> str:
    """Причина, по которой академию нельзя открыть, или пустая строка."""

    definition = CATALOG.academies.get(key)
    if definition is None:
        return CATALOG.battle.reasons["unknown_academy"]
    if academy_is_active(state, key):
        return CATALOG.battle.reasons["academy_active"]
    province = state.get_province(definition.province)
    if province is None or not province.is_player:
        return CATALOG.battle.reasons["academy_province_missing"]
    money_cost = state.inflated_money(definition.money_cost)
    if money_cost and state.metrics.money < money_cost:
        return render(
            CATALOG.battle.reasons["not_enough_gold"], cost=money_cost
        )
    if definition.mana_cost and state.metrics.mana < definition.mana_cost:
        return render(
            CATALOG.battle.reasons["not_enough_mana"], cost=definition.mana_cost
        )
    return ""


def open_academy(state: GameState, key: str) -> tuple[bool, str]:
    """Открывает платную академию и запускает учебный цикл."""

    reason = academy_block_reason(state, key)
    if reason:
        return False, reason
    definition = CATALOG.academies[key]
    money_cost = state.inflated_money(definition.money_cost)
    if money_cost:
        state.metrics.spend_money(money_cost)
    if definition.mana_cost:
        state.metrics.spend_mana(definition.mana_cost)
    record = academy_state(state, key)
    record["active"] = True
    record["turns_left"] = definition.cycle_turns
    province = state.get_province(definition.province)
    message = render(
        CATALOG.messages["academy_opened"],
        name=definition.name,
        province=province.name if province is not None else definition.province,
    )
    state.log.append(message)
    return True, message


def assign_graduate(
    state: GameState, formation_id: str, rank: str
) -> tuple[bool, str]:
    """Назначает выпускника академии в подразделение, повышая бойца."""

    if rank not in state.officer_pool:
        return False, CATALOG.battle.reasons["no_graduates"]
    formation = _formations_by_id(state).get(formation_id)
    if formation is None or formation.owner != "player":
        return False, CATALOG.battle.reasons["unknown_formation"]
    if state.officer_pool.get(rank, 0) <= 0:
        return False, CATALOG.battle.reasons["no_graduates"]
    order = CATALOG.modifiers.order
    recruit, soldier, nco, officer, general = order[:5]
    target: UnitInstance | None = None
    for instance in sorted(
        formation_units(state, formation), key=lambda item: item.id
    ):
        current = modifier_for(instance)
        if rank == "general":
            if instance.academy < 2 and current != general:
                target = instance
                break
        elif (
            instance.academy == 0
            and current in {recruit, soldier, nco, officer}
            and (
                current != officer
                or instance.battles
                <= CATALOG.modifiers.officer_battles_more_than
            )
        ):
            target = instance
            break
    if target is None:
        return False, CATALOG.battle.reasons["no_promotion_target"]
    target.academy = max(target.academy, 2 if rank == "general" else 1)
    target.readiness = readiness_for(target)
    state.officer_pool[rank] = state.officer_pool.get(rank, 0) - 1
    message_key = (
        "general_assigned" if rank == "general" else "officer_assigned"
    )
    refresh_readiness_levels(state)
    message = render(
        CATALOG.messages[message_key], formation=formation.name
    )
    state.log.append(message)
    return True, message


def tick_turn(state: GameState) -> list[str]:
    """Старение бойцов и выпуск академий в конце хода."""

    for instance in state.unit_instances:
        instance.age += 1
    events: list[str] = []
    for key in CATALOG.academies_order:
        definition = CATALOG.academies[key]
        record = academy_state(state, key)
        if not record.get("active", False):
            record["turns_left"] = 0
            continue
        turns_left = int(record.get("turns_left", 0)) - 1
        if turns_left > 0:
            record["turns_left"] = turns_left
            continue
        record["turns_left"] = definition.cycle_turns
        state.officer_pool["officer"] = (
            state.officer_pool.get("officer", 0)
            + definition.officers_per_cycle
        )
        state.officer_pool["general"] = (
            state.officer_pool.get("general", 0)
            + definition.generals_per_cycle
        )
        message = render(
            CATALOG.messages["academy_graduates"],
            name=definition.name,
            officers=definition.officers_per_cycle,
            generals=definition.generals_per_cycle,
        )
        events.append(message)
        state.log.append(message)
    refresh_readiness_levels(state)
    return events


# ------------------------------------------------------------------- конструктор


def redeploy_cost_text() -> str:
    """Цена перевода подразделения между своими округами."""

    from game.politics.projects import price_text

    return price_text(
        CATALOG.rules.redeploy_money_cost,
        CATALOG.rules.redeploy_mana_cost,
    )


def formation_cost(
    definition: FormationType, state: GameState | None = None
) -> str:
    """Цена формирования в едином формате, с инфляцией при наличии состояния."""

    from game.politics.projects import price_text

    money = (
        state.inflated_money(definition.money_cost)
        if state is not None
        else definition.money_cost
    )
    return price_text(money, definition.mana_cost)


def _same_district_children(
    state: GameState, district: str, owner: str
) -> list[Formation]:
    return [
        formation
        for formation in state.formations
        if formation.district == district
        and formation.owner == owner
        and not formation.parent_id
    ]


def composition_shares(
    sex_shares: Mapping[str, Any] | None = None,
    age_shares: Mapping[str, Any] | None = None,
) -> tuple[dict[str, int], dict[str, int]]:
    """Нормализует пропорции пола и возраста подразделения."""

    return (
        demography_cfg.normalize_shares(sex_shares, "sex"),
        demography_cfg.normalize_shares(age_shares, "age"),
    )


def formation_composition(
    state: GameState, formation: Formation
) -> dict[str, object]:
    """Фактический половозрастной состав и целевые пропорции формирования."""

    units = formation_units(state, formation)
    sexes = demography_cfg.CATALOG.sexes.order
    ages = demography_cfg.CATALOG.age_groups.order
    sex_counts = {
        key: sum(1 for item in units if item.sex == key) for key in sexes
    }
    age_counts = {
        key: sum(1 for item in units if item.age_group == key) for key in ages
    }
    return {
        "count": len(units),
        "sex_counts": sex_counts,
        "age_counts": age_counts,
        "sex_shares": dict(formation.sex_shares),
        "age_shares": dict(formation.age_shares),
    }


def _composition_matches(
    state: GameState,
    unit_ids: Iterable[int],
    sex_shares: Mapping[str, int],
    age_shares: Mapping[str, int],
) -> bool:
    by_id = _instances_by_id(state)
    instances = [by_id[item] for item in unit_ids if item in by_id]
    if not instances:
        return True
    sex_actual = {
        key: sum(1 for item in instances if item.sex == key)
        for key in demography_cfg.shares_order("sex")
    }
    age_actual = {
        key: sum(1 for item in instances if item.age_group == key)
        for key in demography_cfg.shares_order("age")
    }
    sex_quota = demography_cfg.quota_counts(len(instances), sex_shares, "sex")
    age_quota = demography_cfg.quota_counts(len(instances), age_shares, "age")
    if sum(sex_actual.values()) != len(instances):
        return False
    if sum(age_actual.values()) != len(instances):
        return False
    return sex_actual == sex_quota and age_actual == age_quota


def formation_block_reason(
    state: GameState,
    formation_key: str,
    district_key: str,
    unit_ids: Iterable[int] | None = None,
    child_ids: Iterable[str] | None = None,
    *,
    sex_shares: Mapping[str, Any] | None = None,
    age_shares: Mapping[str, Any] | None = None,
) -> str:
    """Строгая проверка возможности сформировать подразделение."""

    definition = CATALOG.formations.get(formation_key)
    if definition is None:
        return CATALOG.battle.reasons["unknown_formation"]
    province = state.get_province(district_key)
    if province is None:
        return CATALOG.battle.reasons["unknown_district"]
    if not province.is_player:
        return CATALOG.battle.reasons["not_yours"]
    selected_units = list(unit_ids or [])
    selected_children = list(child_ids or [])
    if not selected_units and not selected_children:
        return CATALOG.battle.reasons["empty_selection"]
    money_cost = state.inflated_money(definition.money_cost)
    if money_cost and state.metrics.money < money_cost:
        return render(
            CATALOG.battle.reasons["not_enough_gold"], cost=money_cost
        )
    if definition.mana_cost and state.metrics.mana < definition.mana_cost:
        return render(
            CATALOG.battle.reasons["not_enough_mana"], cost=definition.mana_cost
        )
    strict_composition = sex_shares is not None or age_shares is not None
    try:
        normalized_sex, normalized_age = composition_shares(
            sex_shares, age_shares
        )
    except ValueError:
        return CATALOG.battle.reasons["invalid_composition"]
    if definition.base:
        if selected_children:
            return CATALOG.battle.reasons["wrong_child"]
        if len(selected_units) != len(set(selected_units)):
            return CATALOG.battle.reasons["already_assigned"]
        by_id = _instances_by_id(state)
        for unit_id in selected_units:
            instance = by_id.get(unit_id)
            if (
                instance is None
                or instance.owner != "player"
                or instance.district != district_key
            ):
                name = (
                    UNITS[instance.unit_key].name
                    if instance is not None and instance.unit_key in UNITS
                    else str(unit_id)
                )
                return render(
                    CATALOG.battle.reasons["unavailable_unit"], name=name
                )
            if instance.formation_id:
                return CATALOG.battle.reasons["already_assigned"]
            unit = UNITS.get(instance.unit_key)
            if unit is None or unit.domain != definition.domain:
                name = unit.name if unit is not None else instance.unit_key
                return render(
                    CATALOG.battle.reasons["wrong_domain"], name=name
                )
            reason = placement_reason(state, instance.unit_key, district_key)
            if reason:
                return reason
        if strict_composition and not _composition_matches(
            state, selected_units, normalized_sex, normalized_age
        ):
            return CATALOG.battle.reasons["composition_mismatch"]
        return ""
    if selected_units:
        return CATALOG.battle.reasons["wrong_domain"]
    if len(selected_children) != len(set(selected_children)):
        return CATALOG.battle.reasons["already_assigned"]
    by_formation = _formations_by_id(state)
    for child_id in selected_children:
        child = by_formation.get(child_id)
        if child is None:
            return CATALOG.battle.reasons["unknown_formation"]
        if (
            child.owner != "player"
            or child.district != district_key
            or child.parent_id
        ):
            return CATALOG.battle.reasons["already_assigned"]
        if child.type != definition.child_type:
            return render(
                CATALOG.battle.reasons["wrong_child"], name=child.name
            )
    return ""


def shares_from_instances(
    instances: Iterable[UnitInstance], kind: str
) -> dict[str, int]:
    """Доли пола или возраста, соответствующие фактическому составу."""

    order = demography_cfg.shares_order(kind)
    items = list(instances)
    counts = {
        key: sum(
            1
            for item in items
            if (item.sex if kind == "sex" else item.age_group) == key
        )
        for key in order
    }
    if not items or sum(counts.values()) <= 0:
        return demography_cfg.default_shares(kind)
    return demography_cfg.quota_counts(100, counts, kind)
