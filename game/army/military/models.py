"""Модели военной системы: правила, каталог, экземпляры и формирования.

Выделено из ``game.army.military``: датаклассы конфига и сохраняемые
сущности ``UnitInstance`` / ``Formation`` без загрузки JSON.
"""

from __future__ import annotations

from collections.abc import Mapping
from dataclasses import dataclass, field
from typing import Any

from game.army.units import UNITS
from game.core.validation import (
    integer,
    require_keys,
    sequence,
    text,
)
from game.society import demography as demography_cfg


@dataclass(frozen=True)
class MilitaryRules:
    """Базовые численные правила военной системы из JSON."""

    squad_staff_size: int
    starting_age: int
    starting_battles: int
    default_district: str
    unknown_district_name: str
    unknown_district_description: str
    max_name_number: int
    formation_name_format: str
    redeploy_money_cost: int
    redeploy_mana_cost: int


@dataclass(frozen=True)
class ModifierRules:
    """Правила званий и множители боевой силы юнитов."""

    order: tuple[str, ...]
    recruit_max_age: int
    nco_min_age: int
    officer_battles_more_than: int
    general_battles_more_than: int
    labels: dict[str, str]
    descriptions: dict[str, str]
    multipliers: dict[str, float]


@dataclass(frozen=True)
class ReadinessRules:
    """Семь категорий боеготовности и их детерминированные веса."""

    order: tuple[str, ...]
    labels: dict[str, str]
    descriptions: dict[str, str]
    weights: dict[str, float]
    army_weight: float
    graduate_weight: float
    battle_weight: float
    warrior_battles_more_than: int


@dataclass(frozen=True)
class StatusDef:
    """Статус укомплектованности подразделения."""

    label: str
    description: str
    multiplier: float


@dataclass(frozen=True)
class DistrictDef:
    """Военный округ: одна провинция — один округ."""

    province: str
    name: str
    description: str


@dataclass(frozen=True)
class FormationType:
    """Тип подразделения из конструктора (13 типов в базовом конфиге)."""

    key: str
    name: str
    description: str
    icon: str
    domain: str
    base: bool
    child_type: str
    optimal_min: int
    optimal_max: int
    max_soldiers_per_nco: int
    money_cost: int
    mana_cost: int


@dataclass(frozen=True)
class AcademyDef:
    """Офицерская академия: открытие, содержание и выпуск за цикл."""

    key: str
    name: str
    description: str
    icon: str
    province: str
    domain: str
    money_cost: int
    mana_cost: int
    upkeep: int
    cycle_turns: int
    officers_per_cycle: int
    generals_per_cycle: int


@dataclass(frozen=True)
class BattleRules:
    """Правила боёв: веса, рельеф, потери, сообщения и причины отказа."""

    attack_weight: float
    defense_weight: float
    terrain_defense: dict[str, float]
    winner_loss_ratio: float
    loser_loss_ratio: float
    messages: dict[str, str]
    reasons: dict[str, str]
    placement_reasons: dict[str, str]
    battle_rule_note: str


@dataclass(frozen=True)
class MilitaryTab:
    """Вкладка экрана военного министерства."""

    key: str
    title: str
    icon: str


@dataclass(frozen=True)
class MilitaryCatalog:
    """Разобранный и проверенный военный конфиг."""

    screen: dict[str, str]
    tabs: tuple[MilitaryTab, ...]
    initial_tab: str
    rules: MilitaryRules
    modifiers: ModifierRules
    readiness: ReadinessRules
    statuses: dict[str, StatusDef]
    rps_classes: dict[str, str]
    advantage_multiplier: float
    weakness_multiplier: float
    neutral_multiplier: float
    placement: dict[str, list[str]]
    districts: dict[str, DistrictDef]
    formations_order: tuple[str, ...]
    formations: dict[str, FormationType]
    academies_order: tuple[str, ...]
    academies: dict[str, AcademyDef]
    starting_formations: tuple[dict[str, Any], ...]
    garrisons: tuple[dict[str, Any], ...]
    adjacency: dict[str, tuple[str, ...]]
    battle: BattleRules
    messages: dict[str, str]

    @property
    def tab_keys(self) -> tuple[str, ...]:
        """Ключи вкладок в порядке конфига."""

        return tuple(tab.key for tab in self.tabs)

    def tab(self, key: str) -> MilitaryTab:
        """Вкладка по ключу; при ошибке — первая вкладка."""

        for tab in self.tabs:
            if tab.key == key:
                return tab
        return self.tabs[0]


@dataclass
class UnitInstance:
    """Экземпляр купленной боевой единицы."""

    id: int
    unit_key: str
    owner: str
    district: str
    age: int = 0
    battles: int = 0
    academy: int = 0
    formation_id: str = ""
    sex: str = "male"
    age_group: str = "young"
    intelligence: str = "average"
    strength: str = "average"
    readiness: str = ""

    def to_dict(self) -> dict[str, Any]:
        """Представление для сохранения."""

        return {
            "id": self.id,
            "unit_key": self.unit_key,
            "owner": self.owner,
            "district": self.district,
            "age": self.age,
            "battles": self.battles,
            "academy": self.academy,
            "formation_id": self.formation_id,
            "sex": self.sex,
            "age_group": self.age_group,
            "intelligence": self.intelligence,
            "strength": self.strength,
            "readiness": self.readiness,
        }

    @classmethod
    def from_dict(cls, data: Mapping[str, Any]) -> UnitInstance:
        """Строгий разбор экземпляра из сохранения."""

        require_keys(
            data,
            (
                "id",
                "unit_key",
                "owner",
                "district",
                "age",
                "battles",
                "academy",
                "formation_id",
            ),
            "military.instances",
        )
        unit_key = text(data["unit_key"], "military.instances.unit_key")
        if unit_key not in UNITS:
            raise ValueError(
                f"military.instances: неизвестная боевая единица «{unit_key}»"
            )
        sex = text(
            data.get("sex", "male"), "military.instances.sex"
        )
        if sex not in demography_cfg.CATALOG.sexes.order:
            raise ValueError(f"military.instances: неизвестный пол «{sex}»")
        age_group = text(
            data.get("age_group", "young"),
            "military.instances.age_group",
        )
        ages = demography_cfg.CATALOG.age_groups
        if age_group not in ages.order:
            raise ValueError(
                f"military.instances: неизвестная возрастная группа «{age_group}»"
            )
        if age_group not in ages.military_allowed:
            raise ValueError(
                f"military.instances: возрастная группа «{age_group}» не служит"
            )
        intelligence = text(
            data.get("intelligence", "average"),
            "military.instances.intelligence",
        )
        if intelligence not in demography_cfg.CATALOG.intelligence.order:
            raise ValueError(
                f"military.instances: неизвестный ум «{intelligence}»"
            )
        strength = text(
            data.get("strength", "average"),
            "military.instances.strength",
        )
        if strength not in demography_cfg.CATALOG.strength.order:
            raise ValueError(
                f"military.instances: неизвестная сила «{strength}»"
            )
        readiness = text(
            data.get("readiness", ""),
            "military.instances.readiness",
            allow_empty=True,
        )
        if readiness:
            from game.army.military.catalog import CATALOG

            if readiness not in CATALOG.readiness.order:
                raise ValueError(
                    f"military.instances: неизвестная боеготовность «{readiness}»"
                )
        return cls(
            id=integer(
                data["id"], "military.instances.id", minimum=1
            ),
            unit_key=unit_key,
            owner=text(data["owner"], "military.instances.owner"),
            district=text(data["district"], "military.instances.district"),
            age=integer(
                data["age"], "military.instances.age", minimum=0
            ),
            battles=integer(
                data["battles"], "military.instances.battles", minimum=0
            ),
            academy=integer(
                data["academy"], "military.instances.academy", minimum=0, maximum=2
            ),
            formation_id=text(
                data["formation_id"],
                "military.instances.formation_id",
                allow_empty=True,
            ),
            sex=sex,
            age_group=age_group,
            intelligence=intelligence,
            strength=strength,
            readiness=readiness,
        )


@dataclass
class Formation:
    """Подразделение: базовое из бойцов или составное из дочерних."""

    id: str
    type: str
    name: str
    owner: str
    district: str
    unit_ids: list[int] = field(default_factory=list)
    child_ids: list[str] = field(default_factory=list)
    parent_id: str = ""
    sex_shares: dict[str, int] = field(
        default_factory=lambda: demography_cfg.default_shares("sex")
    )
    age_shares: dict[str, int] = field(
        default_factory=lambda: demography_cfg.default_shares("age")
    )

    def to_dict(self) -> dict[str, Any]:
        """Представление для сохранения."""

        return {
            "id": self.id,
            "type": self.type,
            "name": self.name,
            "owner": self.owner,
            "district": self.district,
            "unit_ids": list(self.unit_ids),
            "child_ids": list(self.child_ids),
            "parent_id": self.parent_id,
            "sex_shares": dict(self.sex_shares),
            "age_shares": dict(self.age_shares),
        }

    @classmethod
    def from_dict(cls, data: Mapping[str, Any]) -> Formation:
        """Строгий разбор подразделения из сохранения."""

        require_keys(
            data,
            (
                "id",
                "type",
                "name",
                "owner",
                "district",
                "unit_ids",
                "child_ids",
                "parent_id",
            ),
            "military.formations",
        )
        from game.army.military.catalog import CATALOG

        formation_type = text(data["type"], "military.formations.type")
        if formation_type not in CATALOG.formations:
            raise ValueError(
                f"military.formations: неизвестный тип «{formation_type}»"
            )
        raw_units = sequence(
            data["unit_ids"], "military.formations.unit_ids", non_empty=False
        )
        raw_children = sequence(
            data["child_ids"], "military.formations.child_ids", non_empty=False
        )
        try:
            sex_shares = demography_cfg.normalize_shares(
                data.get("sex_shares"), "sex"
            )
            age_shares = demography_cfg.normalize_shares(
                data.get("age_shares"), "age"
            )
        except ValueError as exc:
            raise ValueError(f"military.formations: {exc}") from exc
        return cls(
            id=text(data["id"], "military.formations.id"),
            type=formation_type,
            name=text(data["name"], "military.formations.name"),
            owner=text(data["owner"], "military.formations.owner"),
            district=text(data["district"], "military.formations.district"),
            unit_ids=[
                integer(item, "military.formations.unit_ids", minimum=1)
                for item in raw_units
            ],
            child_ids=[text(item, "military.formations.child_ids") for item in raw_children],
            parent_id=text(
                data["parent_id"],
                "military.formations.parent_id",
                allow_empty=True,
            ),
            sex_shares=sex_shares,
            age_shares=age_shares,
        )
