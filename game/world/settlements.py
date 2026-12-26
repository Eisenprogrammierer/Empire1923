"""Населённые пункты карты: центры провинций и малые города/деревни.

Дополнительные поселения описаны в ``configs/settlements.json`` (ключ,
название, уровень, провинция, владелец и нормализованные координаты).
Центры провинций строятся автоматически из провинций и столичных якорей
карты. Модуль не импортирует pygame.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any

from game.core.content import load_packaged, load_validated
from game.core.validation import mapping, number, sequence, text
from game.world.rules import SETTLEMENT_TIERS


@dataclass(frozen=True)
class Settlement:
    """Населённый пункт на карте: центр провинции или малый город/деревня."""

    key: str
    name: str
    tier: str
    owner: str
    province_key: str
    nx: float
    ny: float

    @property
    def tier_rank(self) -> int:
        """Порядковый номер уровня поселения (0 — столица)."""

        from game.campaign.state import SETTLEMENT_TIER_RANK

        return SETTLEMENT_TIER_RANK.get(self.tier, 2)


DEFAULT_SETTLEMENTS_DATA: dict[str, Any] = load_packaged("settlements")


def _parse_settlements(data: dict[str, Any]) -> tuple[Settlement, ...]:
    """Проверяет поселения и ссылки на провинции, державы и уровни."""

    from game.campaign.state import PROVINCE_TEMPLATES
    from game.world.nations import NATIONS

    raw = sequence(data.get("satellites"), "settlements: satellites", non_empty=False)
    provinces = {province.key: province for province in PROVINCE_TEMPLATES}
    seen: set[str] = set()
    result: list[Settlement] = []
    for index, item in enumerate(raw):
        where = f"settlements: satellites[{index}]"
        entry = mapping(item, where)
        key = text(entry.get("key"), f"{where}.key")
        if key in seen:
            raise ValueError(f"settlements: ключ поселения «{key}» повторяется")
        seen.add(key)
        province_key = text(entry.get("province"), f"{where}.province")
        province = provinces.get(province_key)
        if province is None:
            raise ValueError(
                f"{where}: неизвестная провинция «{province_key}»"
            )
        owner = text(entry.get("owner", province.owner), f"{where}.owner")
        if owner not in NATIONS:
            raise ValueError(f"{where}: неизвестная держава «{owner}»")
        if owner != province.owner:
            raise ValueError(
                f"{where}: владелец «{owner}» не совпадает с владельцем "
                f"провинции «{province_key}» ({province.owner})"
            )
        tier = text(entry.get("tier"), f"{where}.tier")
        if tier not in SETTLEMENT_TIERS:
            raise ValueError(
                f"{where}: неизвестный уровень поселения «{tier}» "
                f"(допустимо: {', '.join(SETTLEMENT_TIERS)})"
            )
        result.append(
            Settlement(
                key=key,
                name=text(entry.get("name"), f"{where}.name"),
                tier=tier,
                owner=owner,
                province_key=province_key,
                nx=number(entry.get("nx"), f"{where}.nx", minimum=0, maximum=1),
                ny=number(entry.get("ny"), f"{where}.ny", minimum=0, maximum=1),
            )
        )
    return tuple(result)


SATELLITES: tuple[Settlement, ...] = load_validated(
    "settlements",
    DEFAULT_SETTLEMENTS_DATA,
    _parse_settlements,
    fallback_note="Используются встроенные поселения.",
)

# Совместимый кортеж-представление (key, name, tier, owner, province, nx, ny).
_SATELLITES: tuple[tuple[str, str, str, str, str, float, float], ...] = tuple(
    (
        satellite.key,
        satellite.name,
        satellite.tier,
        satellite.owner,
        satellite.province_key,
        satellite.nx,
        satellite.ny,
    )
    for satellite in SATELLITES
)


def build_settlements(provinces) -> list[Settlement]:
    """Собирает центры провинций и дополнительные поселения для LOD-карты."""

    from game.world.mapdata import CANVAS_H, CANVAS_W, CAPITAL_ANCHORS

    result: list[Settlement] = []
    by_province: dict[str, list[Settlement]] = {}
    for satellite in SATELLITES:
        by_province.setdefault(satellite.province_key, []).append(satellite)
    for province in provinces:
        if province.tier == "capital" and province.owner in CAPITAL_ANCHORS:
            nx, ny = CAPITAL_ANCHORS[province.owner]
        else:
            nx = (province.x + province.w / 2) / CANVAS_W
            ny = (province.y + province.h / 2) / CANVAS_H
        result.append(
            Settlement(
                key=province.key,
                name=province.name,
                tier=province.tier,
                owner=province.owner,
                province_key=province.key,
                nx=float(nx),
                ny=float(ny),
            )
        )
        for satellite in by_province.get(province.key, ()):
            result.append(
                Settlement(
                    key=satellite.key,
                    name=satellite.name,
                    tier=satellite.tier,
                    owner=province.owner,
                    province_key=province.key,
                    nx=satellite.nx,
                    ny=satellite.ny,
                )
            )
    return result
