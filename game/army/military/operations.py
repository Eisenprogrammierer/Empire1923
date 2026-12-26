"""Конструктор подразделений, переводы, бои и сохранение военной системы.

Выделено из ``game.army.military``: создание/роспуск формирований, переводы
между округами, RPS-бой, нормализация сейва и контекст экрана.
"""

from __future__ import annotations

from collections.abc import Iterable, Mapping
from typing import TYPE_CHECKING, Any

from game.army.military.catalog import (
    CATALOG,
    district_name,
    modifier_for,
    modifier_multiplier,
    status_def,
)
from game.army.military.models import Formation, FormationType, UnitInstance
from game.army.military.runtime import (
    _choose_player_district,
    _cleanup_formations,
    _formations_by_id,
    _instances_by_id,
    _leaf_formations,
    _make_instance,
    _next_formation_id,
    academy_state,
    composition_shares,
    detach_instance,
    finish_battle_readiness,
    formation_block_reason,
    formation_status,
    formation_units,
    normalize_readiness,
    shares_from_instances,
    unit_placement_allowed,
)
from game.army.units import UNITS, UnitType
from game.core.content import render
from game.core.validation import (
    boolean,
    integer,
    mapping,
    require_keys,
    sequence,
)

if TYPE_CHECKING:
    from game.campaign.state import GameState, Province


def _next_formation_name(state: GameState, definition: FormationType) -> str:
    count = sum(
        1
        for formation in state.formations
        if formation.type == definition.key and formation.owner == "player"
    )
    number = min(CATALOG.rules.max_name_number, count + 1)
    return render(
        CATALOG.rules.formation_name_format,
        name=definition.name,
        number=number,
    )


def create_formation(
    state: GameState,
    formation_key: str,
    district_key: str,
    *,
    unit_ids: Iterable[int] | None = None,
    child_ids: Iterable[str] | None = None,
    name: str = "",
    sex_shares: Mapping[str, Any] | None = None,
    age_shares: Mapping[str, Any] | None = None,
) -> tuple[bool, str]:
    """Создаёт платное подразделение в выбранном округе."""

    selected_units = list(unit_ids or [])
    selected_children = list(child_ids or [])
    reason = formation_block_reason(
        state,
        formation_key,
        district_key,
        selected_units,
        selected_children,
        sex_shares=sex_shares,
        age_shares=age_shares,
    )
    if reason:
        return False, reason
    normalized_sex, normalized_age = composition_shares(
        sex_shares, age_shares
    )
    definition = CATALOG.formations[formation_key]
    money_cost = state.inflated_money(definition.money_cost)
    if money_cost:
        state.metrics.spend_money(money_cost)
    if definition.mana_cost:
        state.metrics.spend_mana(definition.mana_cost)
    formation_id = _next_formation_id(state)
    formation_name = name.strip() or _next_formation_name(state, definition)
    formation = Formation(
        id=formation_id,
        type=formation_key,
        name=formation_name,
        owner="player",
        district=district_key,
        unit_ids=list(selected_units) if definition.base else [],
        child_ids=[] if definition.base else list(selected_children),
        sex_shares=normalized_sex,
        age_shares=normalized_age,
    )
    if definition.base:
        by_id = _instances_by_id(state)
        for unit_id in selected_units:
            instance = by_id.get(unit_id)
            if instance is not None:
                instance.formation_id = formation_id
    else:
        by_formation = _formations_by_id(state)
        for child_id in selected_children:
            child = by_formation.get(child_id)
            if child is not None:
                child.parent_id = formation_id
    normalize_readiness(state)
    state.formations.append(formation)
    message = render(
        CATALOG.messages["formation_created"],
        name=formation.name,
        district=district_name(state, district_key),
    )
    state.log.append(message)
    return True, message


def _remove_formation_tree(state: GameState, formation_id: str) -> None:
    """Удаляет формирование со всеми дочерними формированиями и бойцами."""

    by_id = _formations_by_id(state)
    root = by_id.get(formation_id)
    if root is None:
        return
    to_remove: list[Formation] = []
    seen: set[str] = set()

    def collect(formation: Formation) -> None:
        if formation.id in seen:
            return
        seen.add(formation.id)
        to_remove.append(formation)
        for child_id in formation.child_ids:
            child = by_id.get(child_id)
            if child is not None:
                collect(child)

    collect(root)
    remove_ids = {formation.id for formation in to_remove}
    remove_units = {
        unit_id
        for formation in to_remove
        for unit_id in formation.unit_ids
    }
    parent = by_id.get(root.parent_id) if root.parent_id else None
    if parent is not None and root.id in parent.child_ids:
        parent.child_ids.remove(root.id)
    state.formations = [
        formation
        for formation in state.formations
        if formation.id not in remove_ids
    ]
    state.unit_instances = [
        instance
        for instance in state.unit_instances
        if instance.id not in remove_units
    ]
    normalize_readiness(state)


def disband_formation(state: GameState, formation_id: str) -> tuple[bool, str]:
    """Расформировывает подразделение игрока, возвращая бойцов в округ."""

    formation = _formations_by_id(state).get(formation_id)
    if (
        formation is None
        or formation.owner != "player"
        or formation.parent_id
    ):
        return False, CATALOG.battle.reasons["unknown_formation"]
    for unit in formation_units(state, formation):
        unit.formation_id = ""
    for child_id in list(formation.child_ids):
        child = _formations_by_id(state).get(child_id)
        if child is not None:
            child.parent_id = ""
    state.formations = [
        item for item in state.formations if item.id != formation.id
    ]
    _cleanup_formations(state)
    normalize_readiness(state)
    message = render(
        CATALOG.messages["formation_disbanded"], name=formation.name
    )
    state.log.append(message)
    return True, message


def adjacent_player_districts(state: GameState, from_district: str) -> list[Province]:
    """Свои военные округа, граничащие с указанным округом."""

    source = state.get_province(from_district)
    if source is None or not source.is_player:
        return []
    neighbors = set(CATALOG.adjacency.get(from_district, ()))
    for key, values in CATALOG.adjacency.items():
        if from_district in values:
            neighbors.add(key)
    result: list[Province] = []
    for key in sorted(neighbors):
        province = state.get_province(key)
        if province is not None and province.is_player and key != from_district:
            result.append(province)
    # Сначала округа, у которых есть вражеские соседи: так войска быстрее
    # попадают на фронт.
    result.sort(
        key=lambda item: (
            0 if attack_targets(state, item.key) else 1,
            item.key,
        )
    )
    return result


def move_formation(
    state: GameState, formation_id: str, to_district: str
) -> tuple[bool, str]:
    """Платно переводит корневое подразделение в соседний свой округ."""

    reasons = CATALOG.battle.reasons
    by_id = _formations_by_id(state)
    formation = by_id.get(formation_id)
    if formation is None or formation.owner != "player":
        return False, reasons["unknown_formation"]
    if formation.parent_id:
        return False, reasons["move_child_forbidden"]
    target = state.get_province(to_district)
    if target is None:
        return False, reasons["unknown_district"]
    if not target.is_player:
        return False, reasons["not_yours"]
    if formation.district == to_district:
        return False, reasons["same_district"]
    allowed = {item.key for item in adjacent_player_districts(state, formation.district)}
    if to_district not in allowed:
        return False, reasons["not_adjacent"]
    money = CATALOG.rules.redeploy_money_cost
    mana = CATALOG.rules.redeploy_mana_cost
    if money and state.metrics.money < money:
        return False, render(reasons["not_enough_gold"], cost=money)
    if mana and state.metrics.mana < mana:
        return False, render(reasons["not_enough_mana"], cost=mana)
    if money:
        state.metrics.spend_money(money)
    if mana:
        state.metrics.spend_mana(mana)
    _move_formation_tree(state, [formation.id], to_district)
    message = render(
        CATALOG.messages["formation_moved"],
        name=formation.name,
        district=district_name(state, to_district),
    )
    state.log.append(message)
    return True, message


def next_redeploy_target(state: GameState, formation: Formation) -> Province | None:
    """Следующий подходящий соседний свой округ для перевода."""

    targets = adjacent_player_districts(state, formation.district)
    return targets[0] if targets else None


# ------------------------------------------------------------------- RPS и бои


def rps_multiplier(attacker: UnitType, defender: UnitType) -> float:
    """Множитель «камень-ножницы-бумага» для пары боевых единиц."""

    if attacker.advantage and defender.unit_class == attacker.advantage:
        return CATALOG.advantage_multiplier
    if attacker.weakness and defender.unit_class == attacker.weakness:
        return CATALOG.weakness_multiplier
    return CATALOG.neutral_multiplier


def _unit_rps_against(unit: UnitType, enemy_units: list[UnitType]) -> float:
    if not enemy_units:
        return CATALOG.neutral_multiplier
    return sum(rps_multiplier(unit, enemy) for enemy in enemy_units) / len(
        enemy_units
    )


def _combat_components(
    state: GameState, formation: Formation
) -> list[tuple[UnitInstance, float]]:
    """Бойцы формирования с множителем статуса их базового подразделения."""

    result: list[tuple[UnitInstance, float]] = []
    for leaf in _leaf_formations(state, formation):
        status_multiplier = status_def(
            formation_status(state, leaf)
        ).multiplier
        for instance in formation_units(state, leaf):
            result.append((instance, status_multiplier))
    return result


def _side_power(
    state: GameState,
    formations: list[Formation],
    enemy_formations: list[Formation],
    stat: str,
) -> int:
    enemy_units: list[UnitType] = []
    for enemy_formation in enemy_formations:
        for instance in formation_units(state, enemy_formation):
            unit = UNITS.get(instance.unit_key)
            if unit is not None:
                enemy_units.append(unit)
    total = 0.0
    for formation in formations:
        for instance, status_multiplier in _combat_components(state, formation):
            unit = UNITS.get(instance.unit_key)
            if unit is None:
                continue
            value = unit.attack if stat == "attack" else unit.defense
            total += (
                value
                * modifier_multiplier(instance)
                * status_multiplier
                * _unit_rps_against(unit, enemy_units)
            )
    return round(total)


def _apply_casualties(
    state: GameState,
    formation_ids: list[str],
    ratio: float,
    *,
    keep_one: bool = False,
) -> list[int]:
    """Выводит из строя долю бойцов указанных формирований.

    ``keep_one`` оставляет хотя бы одного бойца в строю: победитель,
    занявший округ, не может потерять весь отряд при малой численности.
    """

    by_id = _formations_by_id(state)
    units: list[UnitInstance] = []
    for formation_id in formation_ids:
        formation = by_id.get(formation_id)
        if formation is not None:
            units.extend(formation_units(state, formation))
    unique = sorted({instance.id: instance for instance in units}.values(), key=lambda item: item.id)
    if not unique or ratio <= 0:
        return []
    count = max(1, int(len(unique) * ratio))
    limit = len(unique) - 1 if keep_one else len(unique)
    count = min(count, max(0, limit))
    if count <= 0:
        return []
    lost = [instance.id for instance in unique[-count:]]
    lost_set = set(lost)
    for instance in unique:
        if instance.id in lost_set:
            detach_instance(state, instance)
            if instance in state.unit_instances:
                state.unit_instances.remove(instance)
    _cleanup_formations(state)
    return lost


def _move_formation_tree(
    state: GameState, formation_ids: Iterable[str], district: str
) -> None:
    """Переносит формирования со всеми дочерними подразделениями и бойцами."""

    by_id = _formations_by_id(state)
    by_instance = _instances_by_id(state)
    pending = list(formation_ids)
    seen: set[str] = set()
    while pending:
        formation_id = pending.pop()
        if formation_id in seen:
            continue
        seen.add(formation_id)
        formation = by_id.get(formation_id)
        if formation is None:
            continue
        formation.district = district
        pending.extend(formation.child_ids)
        for unit_id in formation.unit_ids:
            instance = by_instance.get(unit_id)
            if instance is not None:
                instance.district = district


def attack_targets(state: GameState, from_district: str) -> list[Province]:
    """Соседние вражеские округа, доступные для наступления."""

    province = state.get_province(from_district)
    if province is None or not province.is_player:
        return []
    neighbors = CATALOG.adjacency.get(from_district, ())
    targets: list[Province] = []
    for key in neighbors:
        target = state.get_province(key)
        if target is not None and not target.is_player:
            targets.append(target)
    return targets


def attack_district(
    state: GameState,
    from_district: str,
    to_district: str,
    attacker_formation_ids: Iterable[str] | None = None,
) -> tuple[bool, str]:
    """Строгая проверка и немедленное разрешение боя за округ.

    Инварианты: атакует только игрок из своего округа, цель — соседний
    вражеский округ, атакующие формирования находятся в исходном округе,
    обороняющиеся — в целевом; обороняющийся не может наступать.
    """

    reasons = CATALOG.battle.reasons
    source = state.get_province(from_district)
    target = state.get_province(to_district)
    if source is None or target is None:
        return False, reasons["unknown_province"]
    if from_district == to_district:
        return False, reasons["same_district"]
    adjacency = CATALOG.adjacency.get(from_district, ())
    reverse = CATALOG.adjacency.get(to_district, ())
    if to_district not in adjacency and from_district not in reverse:
        return False, reasons["not_adjacent"]
    if not source.is_player:
        return False, reasons["not_yours"]
    if target.is_player:
        return False, reasons["same_district"]
    by_id = _formations_by_id(state)
    requested = list(attacker_formation_ids) if attacker_formation_ids is not None else None
    if requested is not None:
        if len(requested) != len(set(requested)):
            return False, reasons["already_assigned"]
        attackers: list[Formation] = []
        for formation_id in requested:
            formation = by_id.get(formation_id)
            if formation is None:
                return False, reasons["unknown_formation"]
            if formation.district == to_district:
                return False, reasons["defender_cannot_attack"]
            if formation.owner != "player":
                return False, reasons["not_yours"]
            if formation.district != from_district:
                return False, reasons["wrong_district"]
            if formation.parent_id:
                return False, reasons["already_assigned"]
            attackers.append(formation)
    else:
        attackers = [
            formation
            for formation in state.formations
            if formation.district == from_district
            and formation.owner == "player"
            and not formation.parent_id
        ]
    if not attackers:
        return False, reasons["no_attacker"]
    attackers = [formation for formation in attackers if formation.id in by_id]
    defenders = [
        formation
        for formation in state.formations
        if formation.district == to_district
        and formation.owner != "player"
        and not formation.parent_id
    ]
    if not defenders:
        return False, reasons["no_defender"]
    attacker_ids = [formation.id for formation in attackers]
    defender_ids = [formation.id for formation in defenders]
    if set(attacker_ids) & set(defender_ids):
        return False, reasons["defender_cannot_attack"]
    attack_score = round(
        _side_power(state, attackers, defenders, "attack")
        * CATALOG.battle.attack_weight
    )
    terrain = target.terrain
    defense_factor = 1.0 + CATALOG.battle.terrain_defense.get(terrain, 0.0)
    defense_score = round(
        _side_power(state, defenders, attackers, "defense")
        * CATALOG.battle.defense_weight
        * defense_factor
    )
    participants = list(attackers) + list(defenders)
    participant_instances = {
        instance.id
        for formation in participants
        for instance in formation_units(state, formation)
    }
    attacker_won = attack_score > defense_score
    if attacker_won:
        winner_id = "player"
        lost_defenders = [formation.id for formation in defenders]
        _apply_casualties(state, lost_defenders, 1.0)
        _apply_casualties(
            state,
            [formation_id for formation_id in attacker_ids if formation_id in _formations_by_id(state)],
            CATALOG.battle.winner_loss_ratio,
            keep_one=True,
        )
        _move_formation_tree(state, attacker_ids, to_district)
        target.owner = "player"
        message = render(
            CATALOG.battle.messages["won"],
            province=target.name,
            attacker_power=attack_score,
            defender_power=defense_score,
        )
    else:
        winner_id = target.owner
        _apply_casualties(
            state,
            [formation_id for formation_id in attacker_ids if formation_id in _formations_by_id(state)],
            CATALOG.battle.loser_loss_ratio,
        )
        _apply_casualties(
            state,
            [formation_id for formation_id in defender_ids if formation_id in _formations_by_id(state)],
            CATALOG.battle.winner_loss_ratio,
            keep_one=True,
        )
        message = render(
            CATALOG.battle.messages["lost"],
            province=target.name,
            attacker_power=attack_score,
            defender_power=defense_score,
        )
    finish_battle_readiness(state, participant_instances)
    state.battles.append(
        {
            "turn": state.turn,
            "from": from_district,
            "to": to_district,
            "attacker_formations": attacker_ids,
            "defender_formations": defender_ids,
            "attacker_power": attack_score,
            "defender_power": defense_score,
            "winner": winner_id,
            "captured": attacker_won,
        }
    )
    state.battles = state.battles[-30:]
    state.log.append(message)
    return True, message


# --------------------------------------------------------------- состояние/сейвы


def _normalize_academies(state: GameState) -> None:
    cleaned: dict[str, dict[str, Any]] = {}
    for key in CATALOG.academies_order:
        definition = CATALOG.academies[key]
        raw = state.academies.get(key) if isinstance(state.academies, dict) else None
        if not isinstance(raw, dict):
            raw = {}
        active = bool(raw.get("active", False))
        turns_left = raw.get("turns_left", definition.cycle_turns if active else 0)
        if isinstance(turns_left, bool) or not isinstance(turns_left, int):
            turns_left = definition.cycle_turns if active else 0
        if not active:
            turns_left = 0
        else:
            turns_left = max(0, min(definition.cycle_turns, turns_left))
        cleaned[key] = {"active": active, "turns_left": turns_left}
    state.academies = cleaned


def _normalize_pool(pool: Any) -> dict[str, int]:
    source = pool if isinstance(pool, Mapping) else {}
    result: dict[str, int] = {}
    for key in ("officer", "general"):
        raw = source.get(key, 0)
        if isinstance(raw, bool) or not isinstance(raw, int) or raw < 0:
            raw = 0
        result[key] = raw
    return result


def _seed_state(state: GameState) -> None:
    """Создаёт стартовые подразделения, гарнизоны и свободные боевые единицы."""

    state.unit_instances = []
    state.formations = []
    state.officer_pool = {"officer": 0, "general": 0}
    state.academies = {}
    state.battles = []
    remaining = {
        key: max(0, int(count))
        for key, count in state.army.items()
        if key in UNITS and int(count) > 0
    }
    for spec in CATALOG.starting_formations:
        province = state.get_province(str(spec["province"]))
        if province is None:
            continue
        formation_id = _next_formation_id(state)
        unit_ids: list[int] = []
        for unit_key, amount in spec["units"].items():
            available = remaining.get(unit_key, 0)
            take = min(available, int(amount))
            if take <= 0:
                continue
            if not unit_placement_allowed(state, unit_key, province.key):
                continue
            remaining[unit_key] = available - take
            for _ in range(take):
                instance = _make_instance(
                    state,
                    unit_key,
                    "player",
                    province.key,
                    formation_id=formation_id,
                    age=CATALOG.rules.starting_age,
                    battles=CATALOG.rules.starting_battles,
                )
                unit_ids.append(instance.id)
        if unit_ids:
            by_id = _instances_by_id(state)
            seeded_units = [by_id[i] for i in unit_ids if i in by_id]
            state.formations.append(
                Formation(
                    id=formation_id,
                    type=str(spec["type"]),
                    name=str(spec["name"]),
                    owner="player",
                    district=province.key,
                    unit_ids=unit_ids,
                    sex_shares=shares_from_instances(seeded_units, "sex"),
                    age_shares=shares_from_instances(seeded_units, "age"),
                )
            )
    for unit_key, amount in remaining.items():
        district = _choose_player_district(state, unit_key)
        if not district:
            fallback = state.get_province(CATALOG.rules.default_district)
            if fallback is not None and fallback.is_player:
                district = fallback.key
            elif state.player_provinces:
                district = state.player_provinces[0].key
        if not district:
            continue
        for _ in range(amount):
            _make_instance(
                state,
                unit_key,
                "player",
                district,
                age=CATALOG.rules.starting_age,
                battles=CATALOG.rules.starting_battles,
            )
    for spec in CATALOG.garrisons:
        province = state.get_province(str(spec["province"]))
        if province is None:
            continue
        formation_id = _next_formation_id(state)
        unit_ids = []
        for unit_key, amount in spec["units"].items():
            if unit_key not in UNITS:
                continue
            if not unit_placement_allowed(state, unit_key, province.key):
                continue
            for _ in range(int(amount)):
                instance = _make_instance(
                    state,
                    unit_key,
                    province.owner,
                    province.key,
                    formation_id=formation_id,
                    age=CATALOG.rules.starting_age,
                    battles=CATALOG.rules.starting_battles,
                )
                unit_ids.append(instance.id)
        if unit_ids:
            by_id = _instances_by_id(state)
            seeded_units = [by_id[i] for i in unit_ids if i in by_id]
            state.formations.append(
                Formation(
                    id=formation_id,
                    type=str(spec["type"]),
                    name=str(spec["name"]),
                    owner=province.owner,
                    district=province.key,
                    unit_ids=unit_ids,
                    sex_shares=shares_from_instances(seeded_units, "sex"),
                    age_shares=shares_from_instances(seeded_units, "age"),
                )
            )
    _normalize_academies(state)
    state.military_seeded = True


def _validate_military_graph(
    state: GameState, provinces: set[str]
) -> None:
    """Проверяет целостность ссылок между бойцами и формированиями."""

    instances = {instance.id: instance for instance in state.unit_instances}
    formations = {formation.id: formation for formation in state.formations}
    if len(instances) != len(state.unit_instances):
        raise ValueError("military.instances: идентификаторы повторяются")
    if len(formations) != len(state.formations):
        raise ValueError("military.formations: идентификаторы повторяются")
    for instance in state.unit_instances:
        if instance.district not in provinces:
            raise ValueError(
                f"military.instances: неизвестный округ «{instance.district}»"
            )
        if instance.formation_id:
            formation = formations.get(instance.formation_id)
            if formation is None:
                raise ValueError(
                    "military.instances: ссылка на неизвестное подразделение"
                )
            if instance.id not in formation.unit_ids:
                raise ValueError(
                    "military.formations: боец не указан в составе подразделения"
                )
    for formation in state.formations:
        if formation.district not in provinces:
            raise ValueError(
                f"military.formations: неизвестный округ «{formation.district}»"
            )
        definition = CATALOG.formations[formation.type]
        if definition.base:
            if formation.child_ids:
                raise ValueError(
                    "military.formations: базовое подразделение не имеет дочерних"
                )
            if not formation.unit_ids:
                raise ValueError("military.formations: пустое подразделение")
            for unit_id in formation.unit_ids:
                instance = instances.get(unit_id)
                if instance is None:
                    raise ValueError(
                        "military.formations: ссылка на неизвестного бойца"
                    )
                if instance.formation_id != formation.id:
                    raise ValueError(
                        "military.formations: боец не привязан к подразделению"
                    )
                if (
                    instance.district != formation.district
                    or instance.owner != formation.owner
                ):
                    raise ValueError(
                        "military.formations: боец в другом округе или у другой стороны"
                    )
                unit = UNITS.get(instance.unit_key)
                if unit is not None and unit.domain != definition.domain:
                    raise ValueError(
                        "military.formations: домен бойца не совпадает с подразделением"
                    )
        else:
            if formation.unit_ids:
                raise ValueError(
                    "military.formations: составное подразделение не содержит бойцов напрямую"
                )
            if not formation.child_ids:
                raise ValueError("military.formations: пустое подразделение")
            for child_id in formation.child_ids:
                child = formations.get(child_id)
                if child is None:
                    raise ValueError(
                        "military.formations: ссылка на неизвестное дочернее подразделение"
                    )
                if child.parent_id != formation.id:
                    raise ValueError(
                        "military.formations: дочернее подразделение не привязано к родителю"
                    )
                if (
                    child.district != formation.district
                    or child.owner != formation.owner
                ):
                    raise ValueError(
                        "military.formations: дочернее подразделение в другом округе"
                    )
                if child.type != definition.child_type:
                    raise ValueError(
                        "military.formations: неверный тип дочернего подразделения"
                    )
        if formation.parent_id:
            parent = formations.get(formation.parent_id)
            if parent is None or formation.id not in parent.child_ids:
                raise ValueError(
                    "military.formations: родитель не указан в связях"
                )
    seen: set[str] = set()
    visiting: set[str] = set()

    def visit(formation_id: str) -> None:
        if formation_id in visiting:
            raise ValueError("military.formations: циклическая иерархия")
        if formation_id in seen:
            return
        visiting.add(formation_id)
        for child_id in formations[formation_id].child_ids:
            visit(child_id)
        visiting.remove(formation_id)
        seen.add(formation_id)

    for formation_id in formations:
        visit(formation_id)


def validate_state_data(
    raw: Any, province_keys: set[str]
) -> dict[str, Any]:
    """Строго разбирает военный раздел сохранения."""

    data = mapping(raw, "military")
    require_keys(
        data,
        ("seeded", "instances", "formations", "officer_pool", "academies", "battles"),
        "military",
    )
    seeded = boolean(data["seeded"], "military.seeded")
    raw_instances = sequence(
        data["instances"], "military.instances", non_empty=False
    )
    instances: list[UnitInstance] = []
    for index, item in enumerate(raw_instances):
        if not isinstance(item, dict):
            raise ValueError("military.instances: ожидался объект")
        instances.append(UnitInstance.from_dict(item))
    raw_formations = sequence(
        data["formations"], "military.formations", non_empty=False
    )
    formations: list[Formation] = []
    for item in raw_formations:
        if not isinstance(item, dict):
            raise ValueError("military.formations: ожидался объект")
        formations.append(Formation.from_dict(item))
    pool = mapping(data["officer_pool"], "military.officer_pool", non_empty=False)
    for key in ("officer", "general"):
        if key not in pool:
            raise ValueError(f"military.officer_pool: нет поля {key}")
        integer(pool[key], f"military.officer_pool.{key}", minimum=0)
    academies_raw = mapping(data["academies"], "military.academies", non_empty=False)
    academies: dict[str, dict[str, Any]] = {}
    for key, item in academies_raw.items():
        if key not in CATALOG.academies:
            raise ValueError(f"military.academies: неизвестная академия «{key}»")
        definition = CATALOG.academies[key]
        entry = mapping(item, f"military.academies.{key}")
        require_keys(entry, ("active", "turns_left"), f"military.academies.{key}")
        active = boolean(entry["active"], f"military.academies.{key}.active")
        turns_left = integer(
            entry["turns_left"],
            f"military.academies.{key}.turns_left",
            minimum=0,
            maximum=definition.cycle_turns,
        )
        academies[key] = {"active": active, "turns_left": turns_left}
    raw_battles = sequence(data["battles"], "military.battles", non_empty=False)
    battles: list[dict[str, Any]] = []
    for item in raw_battles:
        if not isinstance(item, dict):
            raise ValueError("military.battles: ожидался объект")
        battles.append(dict(item))
    class _Holder:
        pass

    holder = _Holder()
    holder.unit_instances = instances
    holder.formations = formations
    holder.battles = battles[-30:]
    _validate_military_graph(holder, province_keys)
    return {
        "seeded": seeded,
        "unit_instances": instances,
        "formations": formations,
        "officer_pool": _normalize_pool(pool),
        "academies": academies,
        "battles": battles[-30:],
    }


def state_to_dict(state: GameState) -> dict[str, Any]:
    """Военный раздел состояния для JSON-сохранения."""

    return {
        "seeded": bool(state.military_seeded),
        "instances": [instance.to_dict() for instance in state.unit_instances],
        "formations": [formation.to_dict() for formation in state.formations],
        "officer_pool": {
            "officer": int(state.officer_pool.get("officer", 0)),
            "general": int(state.officer_pool.get("general", 0)),
        },
        "academies": {
            key: {
                "active": bool(
                    academy_state(state, key).get("active", False)
                ),
                "turns_left": int(
                    academy_state(state, key).get("turns_left", 0)
                ),
            }
            for key in CATALOG.academies_order
        },
        "battles": [dict(record) for record in state.battles[-30:]],
    }


def ensure_state(state: GameState) -> None:
    """Приводит военную систему состояния к конфигу.

    Новые партии и старые сохранения без военного раздела получают стартовые
    формирования и гарнизоны; уже загруженные данные мягко нормализуются.
    """

    province_keys = {province.key for province in state.provinces}
    if not isinstance(state.unit_instances, list):
        state.unit_instances = []
    if not isinstance(state.formations, list):
        state.formations = []
    if not isinstance(state.battles, list):
        state.battles = []
    state.officer_pool = _normalize_pool(state.officer_pool)
    if not isinstance(state.academies, dict):
        state.academies = {}
    _normalize_academies(state)
    if not state.military_seeded:
        _seed_state(state)
        normalize_readiness(state)
        return
    known_units = {instance.id for instance in state.unit_instances}
    known_formations = {formation.id for formation in state.formations}
    for formation in state.formations:
        formation.unit_ids = [
            unit_id for unit_id in formation.unit_ids if unit_id in known_units
        ]
        formation.child_ids = [
            child_id for child_id in formation.child_ids if child_id in known_formations
        ]
        if formation.district not in province_keys:
            formation.district = CATALOG.rules.default_district
    for instance in state.unit_instances:
        if instance.formation_id and instance.formation_id not in known_formations:
            instance.formation_id = ""
    battles: list[dict[str, Any]] = []
    for record in state.battles:
        if isinstance(record, dict):
            battles.append(dict(record))
    state.battles = battles[-30:]
    normalize_readiness(state)


def build_context(state: GameState) -> dict[str, str]:
    """Показатели партии и счётчики военной системы для шаблонов."""

    player_formations = [
        formation for formation in state.formations if formation.owner == "player"
    ]
    officers = sum(
        1
        for instance in state.unit_instances
        if instance.owner == "player" and modifier_for(instance) == "officer"
    )
    generals = sum(
        1
        for instance in state.unit_instances
        if instance.owner == "player" and modifier_for(instance) == "general"
    )
    return {
        "turn": str(state.turn),
        "date": state.date_label,
        "districts": str(len(state.player_provinces)),
        "formations": str(len(player_formations)),
        "officers": str(officers + int(state.officer_pool.get("officer", 0))),
        "generals": str(generals + int(state.officer_pool.get("general", 0))),
        "officer_pool": str(state.officer_pool.get("officer", 0)),
        "general_pool": str(state.officer_pool.get("general", 0)),
    }
