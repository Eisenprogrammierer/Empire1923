"""Слайды пролога и докладов. Без pygame — список слайдов можно тестировать.

Каждый ход состоит из докладов, которые собираются здесь заново из состояния
партии. Поэтому набор слайдов зависит от казны, маны, армии, провинций и
соседей. Тексты, пороги, подписи и список общих гербов (``council_coats``)
загружаются из ``configs/story.json``; упакованный снимок
``game/defaults/story.json`` — фоллбек, если конфига нет. Слайды
``intro.slides`` произвольны; секции ``reports``, пять тревог и пять советов
соответствуют коду, который их собирает.
"""

from __future__ import annotations

from dataclasses import dataclass, replace
from typing import Any

from game.campaign.state import MANPOWER_LABELS, SPELLS, UNITS, GameState
from game.core.content import load_packaged, load_validated, render
from game.core.validation import (
    mapping,
    number,
    require_keys,
    require_string_values,
    sequence,
    string_sequence,
    text,
)
from game.world.nations import NATIONS

DEFAULT_STORY: dict[str, Any] = load_packaged("story")
DEFAULT_COUNCIL_COATS = ("player", "raven", "gallen", "russy")


_REPORT_SECTIONS = (
    "chronicle",
    "treasury",
    "army",
    "magic",
    "court",
    "neighbors",
    "alarms",
    "advice",
)


def _parse_story(data: dict[str, Any]) -> dict[str, Any]:
    kinds = mapping(data.get("kinds"), "story: kinds")
    require_keys(kinds, ("intro", "report", "alarm", "advice", "default"), "story: kinds")
    require_string_values(kinds, "story: kinds")

    council_coats = string_sequence(
        data.get("council_coats", list(DEFAULT_COUNCIL_COATS)),
        "story: council_coats",
    )
    if not council_coats:
        raise ValueError("story: council_coats не может быть пустым")
    unknown_coats = [key for key in council_coats if key not in NATIONS]
    if unknown_coats:
        raise ValueError(
            "story: council_coats: неизвестные державы "
            + ", ".join(unknown_coats)
        )

    thresholds = mapping(data.get("thresholds"), "story: thresholds")
    require_keys(
        thresholds,
        (
            "money_low",
            "manpower_low",
            "mana_low",
            "tax_high",
            "tax_low",
            "rival_population",
            "rival_army_ratio",
            "rival_relation",
            "hostile_relation",
        ),
        "story: thresholds",
    )
    for key, value in thresholds.items():
        number(value, f"story: thresholds.{key}")

    intro = mapping(data.get("intro"), "story: intro")
    for key in ("neighbors_empty", "neighbor_line", "capital_line", "no_capital"):
        text(intro.get(key), f"story: intro.{key}")
    slides = sequence(intro.get("slides"), "story: intro.slides")
    seen: set[str] = set()
    for index, slide in enumerate(slides):
        where = f"story: intro.slides[{index}]"
        item = mapping(slide, where)
        key = text(item.get("key"), f"{where}.key")
        if key in seen:
            raise ValueError(f"story: ключ слайда «{key}» повторяется")
        seen.add(key)
        for field in ("kind", "text", "art", "accent"):
            text(item.get(field), f"{where}.{field}")
        text(item.get("title", ""), f"{where}.title", allow_empty=True)
        text(item.get("footer", ""), f"{where}.footer", allow_empty=True)
        text(item.get("image", ""), f"{where}.image", allow_empty=True)

    reports = mapping(data.get("reports"), "story: reports")
    require_keys(reports, _REPORT_SECTIONS, "story: reports")
    required = {
        "chronicle": ("key", "empty", "line_prefix"),
        "treasury": ("key", "text"),
        "army": ("key", "empty", "text"),
        "magic": ("key", "used_line", "unused_line", "text"),
        "court": ("key", "leader", "leaders_empty", "text"),
        "neighbors": ("key", "empty", "last_fallback", "line", "note", "text"),
    }
    for name, keys in required.items():
        section = mapping(reports[name], f"story: reports.{name}")
        require_keys(section, keys, f"story: reports.{name}")
        require_string_values(section, f"story: reports.{name}", allow_empty=True)

    alarms = mapping(reports["alarms"], "story: reports.alarms")
    require_keys(
        alarms,
        ("treasury", "manpower", "rival", "mana", "taxes"),
        "story: reports.alarms",
    )
    for name, alarm in alarms.items():
        where = f"story: reports.alarms.{name}"
        item = mapping(alarm, where)
        require_keys(
            item, ("key", "kind", "title", "text", "art", "footer", "accent"), where
        )
        require_string_values(item, where)

    advice = mapping(reports["advice"], "story: reports.advice")
    require_keys(
        advice,
        (
            "key",
            "kind",
            "title",
            "art",
            "footer",
            "tax_target",
            "tax_target_fallback",
            "texts",
            "accents",
        ),
        "story: reports.advice",
    )
    for key in (
        "key",
        "kind",
        "title",
        "art",
        "footer",
        "tax_target",
        "tax_target_fallback",
    ):
        text(advice.get(key), f"story: reports.advice.{key}")
    texts = mapping(advice.get("texts"), "story: reports.advice.texts")
    accents = mapping(advice.get("accents"), "story: reports.advice.accents")
    for name in ("money", "manpower", "mana", "tax", "default"):
        text(texts.get(name), f"story: reports.advice.texts.{name}")
        text(accents.get(name), f"story: reports.advice.accents.{name}")

    return data


STORY = load_validated(
    "story",
    DEFAULT_STORY,
    _parse_story,
    fallback_note="Используются встроенные слайды.",
)
COUNCIL_COATS: tuple[str, ...] = tuple(
    str(key) for key in STORY.get("council_coats", DEFAULT_COUNCIL_COATS)
)
KINDS = STORY["kinds"]
THRESHOLDS = STORY["thresholds"]
INTRO = STORY["intro"]
REPORTS = STORY["reports"]
ALARMS = REPORTS["alarms"]
ADVICE = REPORTS["advice"]


@dataclass(frozen=True)
class Slide:
    """Один слайд: заголовок, текст и подпись иллюстрации."""

    key: str
    kind: str
    title: str
    text: str
    art: str
    footer: str = ""
    accent: str = "gold"
    image: str = ""

    @property
    def kind_label(self) -> str:
        """Подпись типа слайда из конфига."""

        return KINDS.get(self.kind, KINDS.get("default", "Слайд"))


def _fmt(value: float) -> str:
    return f"{round(value):,}".replace(",", " ").replace("-", "−")


def _capital(state: GameState):
    provinces = state.player_provinces
    return max(provinces, key=lambda province: province.income, default=None)


def _rival(state: GameState):
    hostile = [
        nation
        for nation in state.foreign_nations
        if nation.relation <= THRESHOLDS["hostile_relation"]
    ]
    if hostile:
        return max(
            hostile,
            key=lambda nation: (
                state.effective_nation_army(nation.key),
                -nation.relation,
            ),
        )
    return state.strongest_foreign()


def _neighbors_intro(state: GameState) -> str:
    lines: list[str] = []
    for nation in state.foreign_nations:
        config = NATIONS.get(nation.key)
        if config is None:
            continue
        provinces = len(state.nation_provinces(nation.key))
        lines.append(
            render(
                INTRO["neighbor_line"],
                name=config.name,
                ruler=config.ruler.display,
                provinces=provinces,
                army=state.effective_nation_army(nation.key),
                agenda=config.agenda,
            )
        )
    return "\n".join(lines) if lines else INTRO["neighbors_empty"]


def _manpower_line(state: GameState) -> str:
    parts = [
        f"{MANPOWER_LABELS[kind].lower()} — {_fmt(value)}"
        for kind, value in state.metrics.manpower.items()
        if kind in MANPOWER_LABELS and value > 0
    ]
    return ", ".join(parts)


def _army_line(state: GameState) -> str:
    parts = [
        f"{unit.name.lower()} — {state.army.get(key, 0)}"
        for key, unit in UNITS.items()
        if state.army.get(key, 0) > 0
    ]
    return ", ".join(parts) if parts else REPORTS["army"]["empty"]


def _slide_data(data: dict[str, Any], **values: Any) -> Slide:
    text_template = values.get("text", data.get("text", ""))
    footer_template = values.get("footer", data.get("footer", ""))
    return Slide(
        key=str(data["key"]),
        kind=str(data.get("kind", "report")),
        title=render(data.get("title", ""), **values),
        text=render(text_template, **values),
        art=str(data.get("art", "")),
        footer=render(footer_template, **values),
        accent=str(data.get("accent", "gold")),
        image=str(data.get("image", "")),
    )


def intro_slides(state: GameState) -> list[Slide]:
    """Пролог перед первой партией. Зависит от стартового состояния."""

    capital = _capital(state)
    capital_line = (
        render(
            INTRO["capital_line"],
            name=capital.name,
            income=capital.income,
        )
        if capital is not None
        else INTRO["no_capital"]
    )
    values = {
        "nation": state.nation_name,
        "provinces": len(state.player_provinces),
        "money": _fmt(state.metrics.money),
        "capital_line": capital_line,
        "tax_percent": round(state.tax_rate * 100),
        "neighbors": _neighbors_intro(state),
    }
    return [_slide_data(slide, **values) for slide in INTRO["slides"]]


def _chronicle_slide(state: GameState) -> Slide:
    data = REPORTS["chronicle"]
    lines = state.reports or [data["empty"]]
    text = "\n".join(str(data["line_prefix"]) + line for line in lines)
    return _slide_data(
        data,
        turn=state.turn,
        text=text,
        footer=state.date_label,
    )


def _treasury_slide(state: GameState) -> Slide:
    data = REPORTS["treasury"]
    taxes = state.tax_income_preview()
    upkeep = state.army_upkeep()
    ministry_upkeep = state.funding_upkeep()
    saving = state.expense_saving()
    net = taxes - state.total_expenses()
    accent = "gold" if net >= 0 else "danger"
    slide = _slide_data(
        data,
        money=_fmt(state.metrics.money),
        tax_percent=round(state.tax_rate * 100),
        taxes=taxes,
        upkeep=upkeep,
        ministry_upkeep=ministry_upkeep,
        saving=saving,
        sign="+" if net >= 0 else "−",
        net=_fmt(abs(net)),
    )
    return replace(slide, accent=accent)


def _army_slide(state: GameState) -> Slide:
    return _slide_data(
        REPORTS["army"],
        army_line=_army_line(state),
        power=state.army_power(),
        upkeep=state.army_upkeep(),
        manpower_line=_manpower_line(state),
    )


def _magic_slide(state: GameState) -> Slide:
    data = REPORTS["magic"]
    spells = ", ".join(spell.name.lower() for spell in SPELLS.values())
    names: list[str] = []
    for effect in state.active_effects:
        spell = SPELLS.get(effect.spell)
        if spell is not None and spell.name.lower() not in names:
            names.append(spell.name.lower())
    for key in sorted(state.used_spells):
        spell = SPELLS.get(key)
        if spell is not None and spell.name.lower() not in names:
            names.append(spell.name.lower())
    used = ", ".join(names)
    used_line = (
        render(data["used_line"], used=used) if used else data["unused_line"]
    )
    return _slide_data(
        data,
        mana=_fmt(state.metrics.mana),
        regen=state.mana_regen(),
        spells=spells,
        used_line=used_line,
    )


def _court_slide(state: GameState) -> Slide:
    data = REPORTS["court"]
    provinces = sorted(
        state.player_provinces,
        key=lambda province: province.development,
        reverse=True,
    )
    leaders = ", ".join(
        render(data["leader"], name=province.name, level=province.development)
        for province in provinces[:3]
    )
    return _slide_data(
        data,
        provinces=len(provinces),
        leaders=leaders or data["leaders_empty"],
    )


def _neighbors_slide(state: GameState) -> Slide:
    data = REPORTS["neighbors"]
    lines: list[str] = []
    for nation in state.foreign_nations:
        config = NATIONS.get(nation.key)
        if config is None:
            continue
        provinces = state.nation_provinces(nation.key)
        last = nation.last_action.rstrip(".") or data["last_fallback"]
        lines.append(
            render(
                data["line"],
                name=config.name,
                ruler=config.ruler.display,
                provinces=len(provinces),
                army=state.effective_nation_army(nation.key),
                money=_fmt(nation.money),
                relation=nation.relation_label,
                last=last,
            )
        )
    return _slide_data(
        data,
        lines="\n".join(lines) if lines else data["empty"],
        note=data["note"],
    )


def _alarm_slides(state: GameState) -> list[Slide]:
    """Тревожные слайды появляются только при соответствующих условиях."""

    slides: list[Slide] = []
    if state.metrics.money < THRESHOLDS["money_low"]:
        slides.append(
            _slide_data(ALARMS["treasury"], money=_fmt(state.metrics.money))
        )
    if state.metrics.total_manpower < THRESHOLDS["manpower_low"]:
        slides.append(
            _slide_data(ALARMS["manpower"], people=_fmt(state.metrics.total_manpower))
        )
    rival = _rival(state)
    if rival is not None:
        config = NATIONS.get(rival.key)
        population = state.nation_population(rival.key)
        player_power = max(1, state.army_power())
        if config is not None and (
            population > THRESHOLDS["rival_population"]
            or rival.army >= player_power * THRESHOLDS["rival_army_ratio"]
            or rival.relation <= THRESHOLDS["rival_relation"]
        ):
            last = rival.last_action.rstrip(".") or REPORTS["neighbors"]["last_fallback"]
            slides.append(
                _slide_data(
                    ALARMS["rival"],
                    nation=config.name,
                    ruler=config.ruler.display,
                    population=_fmt(population),
                    army=rival.army,
                    relation=rival.relation_label,
                    last=last,
                )
            )
    if state.metrics.mana < THRESHOLDS["mana_low"]:
        slides.append(_slide_data(ALARMS["mana"], mana=_fmt(state.metrics.mana)))
    if state.tax_rate >= THRESHOLDS["tax_high"]:
        slides.append(
            _slide_data(ALARMS["taxes"], tax_percent=round(state.tax_rate * 100))
        )
    return slides


def _advice_slide(state: GameState) -> Slide:
    money = state.metrics.money
    mana = state.metrics.mana
    people = state.metrics.total_manpower
    if money < THRESHOLDS["money_low"]:
        key = "money"
        values: dict[str, Any] = {}
    elif people < THRESHOLDS["manpower_low"]:
        key = "manpower"
        values = {}
    elif mana < THRESHOLDS["mana_low"]:
        key = "mana"
        values = {}
    elif state.tax_rate < THRESHOLDS["tax_low"]:
        key = "tax"
        capital = _capital(state)
        target = (
            render(ADVICE["tax_target"], name=capital.name)
            if capital
            else ADVICE["tax_target_fallback"]
        )
        values = {"target": target}
    else:
        key = "default"
        values = {}
    data = {
        "key": ADVICE["key"],
        "kind": ADVICE["kind"],
        "title": ADVICE["title"],
        "text": ADVICE["texts"][key],
        "art": ADVICE["art"],
        "footer": ADVICE["footer"],
        "accent": ADVICE["accents"].get(key, "ok"),
    }
    return _slide_data(data, **values)


def report_slides(state: GameState) -> list[Slide]:
    """Доклады текущего хода. Список вычисляется при каждом вызове."""

    slides = [
        _chronicle_slide(state),
        _treasury_slide(state),
        _army_slide(state),
        _magic_slide(state),
        _court_slide(state),
        _neighbors_slide(state),
        *_alarm_slides(state),
        _advice_slide(state),
    ]
    seen: set[str] = set()
    unique: list[Slide] = []
    for slide in slides:
        if slide.key in seen:
            continue
        seen.add(slide.key)
        unique.append(slide)
    return unique


def turn_slides(state: GameState) -> list[Slide]:
    """Единая точка входа: что показать в начале хода."""

    return report_slides(state)
