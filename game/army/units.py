"""Боевые единицы (юниты): стоимость найма, людские ресурсы и сила.

Данные загружаются из ``configs/units.json`` с фоллбеком на упакованный
снимок ``game/defaults/units.json``. Каждая боевая единица обязательно
покупается за золото и/или ману: ``money_cost`` и ``mana_cost`` не могут
оба быть нулевыми. Необязательное поле ``icon`` задаёт значок юнита.
Модуль не зависит от pygame и состояния партии.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any

from game.core.content import load_packaged, load_validated
from game.core.validation import integer, mapping, text


@dataclass(frozen=True)
class UnitType:
    """Боевая единица: стоимость найма, содержание и боевая сила."""

    key: str
    name: str
    short: str
    description: str
    money_cost: int
    mana_cost: int
    manpower_cost: dict[str, int]
    upkeep: int
    power: int
    icon: str = ""
    domain: str = "land"
    placement: str = "land"
    unit_class: str = "infantry"
    attack: int = 0
    defense: int = 0
    advantage: str = ""
    weakness: str = ""
    specificity: str = ""


DEFAULT_UNITS_DATA: dict[str, Any] = load_packaged("units")


def _unit_to_data(unit: UnitType) -> dict[str, Any]:
    return {
        "name": unit.name,
        "short": unit.short,
        "description": unit.description,
        "money_cost": unit.money_cost,
        "mana_cost": unit.mana_cost,
        "manpower_cost": dict(unit.manpower_cost),
        "upkeep": unit.upkeep,
        "power": unit.power,
        "icon": unit.icon,
        "domain": unit.domain,
        "placement": unit.placement,
        "unit_class": unit.unit_class,
        "attack": unit.attack,
        "defense": unit.defense,
        "advantage": unit.advantage,
        "weakness": unit.weakness,
        "specificity": unit.specificity,
    }



def _parse_units(data: dict[str, Any]) -> dict[str, UnitType]:
    raw_units = mapping(data.get("units"), "units: units")
    units: dict[str, UnitType] = {}
    for key, item in raw_units.items():
        if not isinstance(key, str) or not key:
            raise ValueError("units: ключ боевой единицы должен быть строкой")
        item_data = mapping(item, f"units.{key}")
        raw_manpower = mapping(
            item_data.get("manpower_cost", {}),
            f"units.{key}.manpower_cost",
            non_empty=False,
        )
        manpower = {
            str(kind): integer(
                amount, f"units.{key}.manpower_cost.{kind}", minimum=0
            )
            for kind, amount in raw_manpower.items()
        }
        money_cost = integer(
            item_data.get("money_cost"), f"units.{key}.money_cost", minimum=0
        )
        mana_cost = integer(
            item_data.get("mana_cost"), f"units.{key}.mana_cost", minimum=0
        )
        if money_cost == 0 and mana_cost == 0:
            raise ValueError(
                f"units.{key}: боевая единица должна покупаться за золото или ману"
            )
        power = integer(
            item_data.get("power"), f"units.{key}.power", minimum=0
        )
        domain = text(
            item_data.get("domain", "land"),
            f"units.{key}.domain",
        )
        if domain not in {"land", "sea", "air"}:
            raise ValueError(f"units.{key}.domain: неизвестный домен «{domain}»")
        placement = text(
            item_data.get("placement", "land"),
            f"units.{key}.placement",
        )
        if placement not in {"land", "small_ship", "capital_ship", "aircraft"}:
            raise ValueError(
                f"units.{key}.placement: неизвестное размещение «{placement}»"
            )
        unit_class = text(
            item_data.get("unit_class", "infantry"),
            f"units.{key}.unit_class",
        )
        attack = integer(
            item_data.get("attack", power),
            f"units.{key}.attack",
            minimum=0,
        )
        defense = integer(
            item_data.get("defense", power),
            f"units.{key}.defense",
            minimum=0,
        )
        units[key] = UnitType(
            key=key,
            name=text(item_data.get("name"), f"units.{key}.name"),
            short=text(item_data.get("short"), f"units.{key}.short"),
            description=text(
                item_data.get("description"), f"units.{key}.description"
            ),
            money_cost=money_cost,
            mana_cost=mana_cost,
            manpower_cost=manpower,
            upkeep=integer(item_data.get("upkeep"), f"units.{key}.upkeep", minimum=0),
            power=power,
            icon=text(item_data.get("icon", ""), f"units.{key}.icon", allow_empty=True),
            domain=domain,
            placement=placement,
            unit_class=unit_class,
            attack=attack,
            defense=defense,
            advantage=text(
                item_data.get("advantage", ""),
                f"units.{key}.advantage",
                allow_empty=True,
            ),
            weakness=text(
                item_data.get("weakness", ""),
                f"units.{key}.weakness",
                allow_empty=True,
            ),
            specificity=text(
                item_data.get("specificity", ""),
                f"units.{key}.specificity",
                allow_empty=True,
            ),
        )
    return units


_DEFAULT_UNITS: dict[str, UnitType] = _parse_units(DEFAULT_UNITS_DATA)

UNITS: dict[str, UnitType] = load_validated("units", DEFAULT_UNITS_DATA, _parse_units)
