"""Справочник держав мира: правители, описания и черты ИИ.

Данные загружаются из ``configs/nations.json``; если файла нет или он
повреждён, используются встроенные плейсхолдеры. Модуль не импортирует
pygame и не зависит от состояния партии.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any

from game.core.content import load_packaged, load_validated
from game.core.validation import (
    integer,
    mapping,
    number,
    sequence,
    string_sequence,
    text,
)


@dataclass(frozen=True)
class Ruler:
    """Правитель державы: имя, титул и короткая характеристика."""

    name: str
    title: str
    description: str

    @property
    def display(self) -> str:
        """Титул и имя одной строкой."""

        return f"{self.title} {self.name}"


@dataclass(frozen=True)
class AiProfile:
    """Веса примитивного UtilityAI и стартовые ресурсы соседа."""

    aggression: float
    economy: float
    military: float
    caution: float
    starting_money: float
    starting_army: int
    starting_relation: int


@dataclass(frozen=True)
class Nation:
    """Статическое описание державы из ``nations.json``."""

    key: str
    name: str
    short: str
    color: tuple[int, int, int]
    ruler: Ruler
    description: str
    agenda: str
    capital: str
    profile: AiProfile
    coat: str = ""
    icon: str = ""
    sprite: str = ""

    @property
    def is_player(self) -> bool:
        """Управляется ли держава игроком."""

        return self.key == "player"


def _optional_asset(item: dict[str, Any], key: str, where: str) -> str:
    """Необязательное имя файла/значка из конфига (пустая строка по умолчанию)."""

    return text(item.get(key, ""), f"{where}.{key}", allow_empty=True)


DEFAULT_NATIONS_DATA: dict[str, Any] = load_packaged("nations")


DEFAULT_NATIONS: dict[str, Nation] = {
    key: Nation(
        key=key,
        name=item["name"],
        short=item["short"],
        color=(item["color"][0], item["color"][1], item["color"][2]),
        ruler=Ruler(
            name=item["ruler"]["name"],
            title=item["ruler"]["title"],
            description=item["ruler"]["description"],
        ),
        description=item["description"],
        agenda=item["agenda"],
        capital=item["capital"],
        profile=AiProfile(
            aggression=item["profile"]["aggression"],
            economy=item["profile"]["economy"],
            military=item["profile"]["military"],
            caution=item["profile"]["caution"],
            starting_money=item["profile"]["starting_money"],
            starting_army=item["profile"]["starting_army"],
            starting_relation=item["profile"]["starting_relation"],
        ),
        coat=str(item.get("coat", "")),
        icon=str(item.get("icon", "")),
        sprite=str(item.get("sprite", "")),
    )
    for key, item in DEFAULT_NATIONS_DATA["nations"].items()
}

DEFAULT_RELATION_BANDS: tuple[tuple[int, str], ...] = tuple(
    (band["min"], band["label"]) for band in DEFAULT_NATIONS_DATA["relation_bands"]
)


def _nation_to_data(nation: Nation) -> dict[str, Any]:
    return {
        "name": nation.name,
        "short": nation.short,
        "color": list(nation.color),
        "ruler": {
            "name": nation.ruler.name,
            "title": nation.ruler.title,
            "description": nation.ruler.description,
        },
        "description": nation.description,
        "agenda": nation.agenda,
        "capital": nation.capital,
        "profile": {
            "aggression": nation.profile.aggression,
            "economy": nation.profile.economy,
            "military": nation.profile.military,
            "caution": nation.profile.caution,
            "starting_money": nation.profile.starting_money,
            "starting_army": nation.profile.starting_army,
            "starting_relation": nation.profile.starting_relation,
        },
        "coat": nation.coat,
        "icon": nation.icon,
        "sprite": nation.sprite,
    }


def _parse_nations(data: dict[str, Any]) -> tuple[
    dict[str, Nation], tuple[str, ...], dict[str, str], tuple[tuple[int, str], ...]
]:
    order = string_sequence(data.get("order"), "nations: order")
    if len(order) != len(set(order)):
        raise ValueError("nations: ключи держав не должны повторяться")
    if "player" not in order:
        raise ValueError("nations: в списке держав нет player")

    raw_nations = mapping(data.get("nations"), "nations: nations")

    nations: dict[str, Nation] = {}
    for key in order:
        if key not in raw_nations:
            raise ValueError(f"nations: нет данных державы «{key}»")
        item = mapping(raw_nations[key], f"nations.{key}")
        where = f"nations.{key}"
        ruler_data = mapping(item.get("ruler"), f"{where}.ruler")
        profile_data = mapping(item.get("profile"), f"{where}.profile")
        raw_color = sequence(item.get("color"), f"{where}.color")
        if len(raw_color) != 3:
            raise ValueError(f"{where}: цвет должен быть списком из трёх чисел 0–255")
        color = tuple(
            integer(channel, f"{where}.color[{index}]", minimum=0, maximum=255)
            for index, channel in enumerate(raw_color)
        )
        profile = AiProfile(
            aggression=number(profile_data.get("aggression"), f"{where}.profile.aggression"),
            economy=number(profile_data.get("economy"), f"{where}.profile.economy"),
            military=number(profile_data.get("military"), f"{where}.profile.military"),
            caution=number(profile_data.get("caution"), f"{where}.profile.caution"),
            starting_money=number(
                profile_data.get("starting_money"),
                f"{where}.profile.starting_money",
                minimum=0,
            ),
            starting_army=integer(
                profile_data.get("starting_army"),
                f"{where}.profile.starting_army",
                minimum=0,
            ),
            starting_relation=integer(
                profile_data.get("starting_relation"),
                f"{where}.profile.starting_relation",
                minimum=-100,
                maximum=100,
            ),
        )
        nations[key] = Nation(
            key=key,
            name=text(item.get("name"), f"{where}.name"),
            short=text(item.get("short"), f"{where}.short"),
            color=(color[0], color[1], color[2]),
            ruler=Ruler(
                name=text(ruler_data.get("name"), f"{where}.ruler.name"),
                title=text(ruler_data.get("title"), f"{where}.ruler.title"),
                description=text(
                    ruler_data.get("description"), f"{where}.ruler.description"
                ),
            ),
            description=text(item.get("description"), f"{where}.description"),
            agenda=text(item.get("agenda"), f"{where}.agenda"),
            capital=text(item.get("capital"), f"{where}.capital"),
            profile=profile,
            coat=_optional_asset(item, "coat", where),
            icon=_optional_asset(item, "icon", where),
            sprite=_optional_asset(item, "sprite", where),
        )

    raw_aliases = mapping(data.get("aliases", {}), "nations: aliases", non_empty=False)
    aliases = {
        old: new
        for old, new in raw_aliases.items()
        if isinstance(old, str) and isinstance(new, str) and new in nations
    }

    raw_bands = sequence(data.get("relation_bands"), "nations: relation_bands")
    bands: list[tuple[int, str]] = []
    for index, band in enumerate(raw_bands):
        band_data = mapping(band, f"nations: relation_bands[{index}]")
        minimum = integer(band_data.get("min"), f"nations: relation_bands[{index}].min")
        label = text(band_data.get("label"), f"nations: relation_bands[{index}].label")
        bands.append((minimum, label))
    bands.sort(key=lambda item: item[0], reverse=True)

    return nations, tuple(order), aliases, tuple(bands)


NATIONS, NATION_ORDER, OWNER_ALIASES, RELATION_BANDS = load_validated(
    "nations", DEFAULT_NATIONS_DATA, _parse_nations
)

FOREIGN_NATION_KEYS = tuple(
    key for key in NATION_ORDER if key != "player"
)
NATION_LABELS = {key: nation.name for key, nation in NATIONS.items()}
NATION_COLORS = {key: nation.color for key, nation in NATIONS.items()}


def normalize_owner(owner: str) -> str:
    """Приводит старые ключи владельцев к новым ключам держав."""

    return OWNER_ALIASES.get(owner, owner)


def nation_for(key: str) -> Nation | None:
    """Держава по ключу или ``None``."""

    return NATIONS.get(key)


def nation_name(key: str) -> str:
    """Название державы или безопасная заглушка."""

    nation = NATIONS.get(key)
    return nation.name if nation is not None else "Неизвестно"


def nation_color(key: str) -> tuple[int, int, int]:
    """Цвет державы или нейтральный цвет для неизвестного ключа."""

    nation = NATIONS.get(key)
    return nation.color if nation is not None else (88, 100, 126)


def relation_label(value: int) -> str:
    """Словесная оценка отношения соседа к игроку."""

    for minimum, label in RELATION_BANDS:
        if value >= minimum:
            return label
    return RELATION_BANDS[-1][1] if RELATION_BANDS else "неизвестно"
