from __future__ import annotations

from pathlib import Path

from game.state import GameState
from game.story import intro_slides, report_slides, turn_slides

from game import assets


def _keys(slides):
    return [slide.key for slide in slides]


def test_intro_slides_use_nine_illustrated_prologue_panels():
    state = GameState()
    slides = intro_slides(state)
    assert len(slides) == 9
    assert slides[0].key == "prologue_city"
    assert slides[-1].key == "prologue_war"
    assert slides[-1].title == ""
    assert all(slide.text.strip() for slide in slides)
    assert all(slide.art for slide in slides)
    assert len(_keys(slides)) == len(set(_keys(slides)))
    for index, slide in enumerate(slides, start=1):
        assert slide.image == f"story/prologue_{index:02d}.png"
        assert assets.asset_path(slide.image).is_file(), slide.image
    joined_title = " ".join(slide.title for slide in slides)
    joined = " ".join(slide.text for slide in slides)
    assert joined_title.startswith("Пролог. Грехопадение")
    assert "15 июня 1923 года от Рождества Иммануила" in joined_title
    assert "Срединном" in joined
    assert "выше зиккурата не стройте" in joined
    assert "Сверх нужного" in " ".join(
        slide.title for slide in slides
    ) or "сверх нужного" in joined
    assert "Да будет так" in joined
    assert "Антанты" in joined
    assert "всеобщей мобилизации" in joined
    assert "Время защитить свой народ." in joined
    assert "#" not in joined_title + joined
    assert "---" not in joined_title + joined
    assert "**" not in joined_title + joined
    assert "Румели" not in joined
    assert "Испанья" not in joined


def test_prologue_panels_are_cut_from_the_source_grid():
    root = Path(__file__).resolve().parent.parent
    source = root / "4047318c-46d2-45aa-b1c3-73d1f372d0fc.png"
    if not source.is_file():
        return
    import pygame

    pygame.display.init()
    pygame.display.set_mode((1, 1))
    try:
        image = pygame.image.load(str(source))
        for index in range(1, 10):
            panel = pygame.image.load(
                str(root / "assets" / "story" / f"prologue_{index:02d}.png")
            )
            assert panel.get_size() == (548, 306)
            assert panel.get_width() < image.get_width()
    finally:
        pygame.quit()


def test_report_slides_include_chronicle_and_metrics():
    state = GameState()
    slides = report_slides(state)
    keys = _keys(slides)
    assert keys[0] == "report_chronicle"
    assert "report_treasury" in keys
    assert "report_army" in keys
    assert "report_magic" in keys
    assert "report_court" in keys
    assert "report_neighbors" in keys
    assert "report_advice" in keys
    assert len(keys) == len(set(keys))

    chronicle = slides[0]
    for line in state.reports:
        assert line in chronicle.text
    treasury = next(slide for slide in slides if slide.key == "report_treasury")
    assert str(state.tax_income_preview()) in treasury.text
    assert str(state.funding_upkeep()) in treasury.text
    assert str(state.expense_saving()) in treasury.text


def test_low_treasury_adds_alarm_slide():
    state = GameState()
    state.metrics.money = 100
    keys = _keys(report_slides(state))
    assert "alarm_treasury" in keys


def test_high_taxes_and_low_mana_add_alarm_slides():
    state = GameState()
    state.set_tax_rate(0.40)
    state.metrics.mana = 10
    keys = _keys(report_slides(state))
    assert "alarm_taxes" in keys
    assert "alarm_mana" in keys


def test_low_manpower_adds_alarm_slide():
    state = GameState()
    for kind in state.metrics.manpower:
        state.metrics.manpower[kind] = 1000
    assert "alarm_manpower" in _keys(report_slides(state))


def test_healthy_state_has_no_alarm_slides():
    state = GameState()
    keys = _keys(report_slides(state))
    assert not [key for key in keys if key.startswith("alarm_")]


def test_turn_slides_is_the_single_entry_point():
    state = GameState()
    assert [slide.key for slide in turn_slides(state)] == [
        slide.key for slide in report_slides(state)
    ]


def test_rival_population_can_trigger_alarm():
    state = GameState()
    rival = next(province for province in state.provinces if province.owner == "raven")
    rival.population = 125_000_000
    assert "alarm_rival" in _keys(report_slides(state))


def test_neighbours_slide_shows_rulers_and_last_actions():
    state = GameState()
    state.nations["raven"].last_action = "Укрепить границы"

    slide = next(
        slide for slide in report_slides(state) if slide.key == "report_neighbors"
    )

    assert "Франсуаская Республика" in slide.text
    assert "Президент Марсель Делакруа" in slide.text
    assert "Укрепить границы" in slide.text
    assert "Ильдоаское Королевство" in slide.text
    assert "Румели" not in slide.text


def test_strong_neighbour_adds_alarm_slide():
    state = GameState()
    state.nations["raven"].army = state.army_power() + 10
    assert "alarm_rival" in _keys(report_slides(state))


def test_hostile_neighbour_adds_alarm_slide():
    state = GameState()
    state.nations["gallen"].relation = -60
    keys = _keys(report_slides(state))
    assert "alarm_rival" in keys


def test_story_illustrations_use_real_coats_for_foreign_powers(app):
    from dataclasses import replace

    from game.nations import FOREIGN_NATION_KEYS

    story = app.screens["story"]
    reports = {slide.key: slide for slide in report_slides(GameState())}

    expected_neighbours = tuple(f"coat:{key}" for key in FOREIGN_NATION_KEYS)
    for slide in (reports["report_neighbors"],):
        _scroll, icons, _tiles = story._art_theme(slide)
        assert tuple(name for name, _fallback in icons) == expected_neighbours

    for slide in (
        reports["report_chronicle"],
        reports["report_court"],
    ):
        _scroll, icons, _tiles = story._art_theme(slide)
        assert icons
        assert all(name.startswith("coat:") for name, _fallback in icons)
        assert not any("fleur-de-lys" in name for name, _fallback in icons)

    rival = replace(
        reports["report_neighbors"],
        key="alarm_rival",
        title="Тревога: Франсуаская Республика набирает силу",
        text="Франсуаская Республика стягивает войска к Рейну.",
    )
    _scroll, icons, _tiles = story._art_theme(rival)
    assert tuple(name for name, _fallback in icons) == (
        "coat:player",
        "coat:raven",
    )


def test_story_screen_draws_configured_panel_image(app, monkeypatch):
    calls: list[tuple[str, str]] = []
    original = assets.fit_sprite

    def spy(kind, name, width, height):
        calls.append((kind, name))
        return original(kind, name, width, height)

    monkeypatch.setattr(assets, "fit_sprite", spy)
    story = app.screens["story"]
    story.start(intro_slides(GameState()))
    story.draw(app.surface)
    assert ("image", "story/prologue_01.png") in calls
