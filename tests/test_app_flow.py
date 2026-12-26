from __future__ import annotations

import os

import pygame
import pytest
from game.saves import AUTO_SLOT, get_save, save_path
from game.settings import Settings, load_settings, save_settings
from game.state import GameState

from game import config as C
from game.app import App


def test_new_game_starts_with_intro_slides(app, finish_story):
    app.new_game()

    assert app.current == "story"
    story = app.screens["story"]
    assert story.slides[0].key == "prologue_city"
    assert len(story.slides) == 9
    assert story.slides[0].image == "story/prologue_01.png"

    finish_story(app)

    assert app.current == "map"
    assert app.state is not None
    assert app.screens["map"].selected_key is not None


def test_escape_skips_intro_then_reports(app, press):
    app.new_game()
    assert app.screens["story"].slides[0].key == "prologue_city"

    press(app, pygame.K_ESCAPE)
    assert app.current == "story"
    assert app.screens["story"].slides[0].key == "report_chronicle"

    press(app, pygame.K_ESCAPE)
    assert app.current == "map"


def test_story_ignores_hidden_navigation(app, press):
    app.new_game()
    press(app, pygame.K_2)
    assert app.current == "story"
    press(app, pygame.K_6)
    assert app.current == "story"


def test_full_turn_flow_map_council_decisions(app, start_game, click, finish_story):
    start_game()
    turn = app.state.turn

    click(app, app.screens["map"].end_turn_btn.rect.center)
    assert app.current == "council"

    click(app, app.screens["council"].next_btn.rect.center)
    assert app.current == "decisions"

    decisions = app.screens["decisions"]
    decisions.update(0)
    assert decisions.decisions

    click(app, decisions.end_btn.rect.center)

    assert app.current == "story"
    assert app.state.turn == turn + 1
    assert app.screens["story"].slides[0].key == "report_chronicle"
    assert get_save(AUTO_SLOT) is not None

    finish_story(app)
    assert app.current == "map"


def test_decisions_screen_button_applies_action(app, start_game, click):
    start_game()
    app.go("decisions")
    screen = app.screens["decisions"]
    screen.update(0)

    target = next(decision for decision in screen.decisions if decision.key == "tax_up")
    row = next(row for row in screen._rows() if row.get("decision") is target)
    button = screen._row_button_rect(screen._row_rect(float(row["y"])))
    before = app.state.tax_rate

    click(app, button.center)

    assert app.state.tax_rate == round(before + 0.05, 2)


def test_saves_screen_saves_and_loads_slot(app, data_dir, start_game, click):
    start_game()
    money = app.state.metrics.money
    app.go("saves")
    screen = app.screens["saves"]
    screen.update(0)
    screen.refresh()

    row = screen._row_rect(1)
    save_action = next(action for action in screen._actions("slot1", row) if action[0] == "save")
    click(app, save_action[2].center)

    assert save_path("slot1").exists()
    info = get_save("slot1")
    assert info is not None
    assert info.money == money

    app.state.metrics.money = 1.0
    screen.refresh()
    load_action = next(action for action in screen._actions("slot1", row) if action[0] == "load")
    click(app, load_action[2].center)

    assert app.current == "map"
    assert app.state.metrics.money == money


def test_menu_continue_loads_latest_save(app, start_game, click):
    start_game()
    app.state = None
    app.go("menu")
    menu = app.screens["menu"]
    menu.update(0)

    assert menu.has_save
    assert menu.buttons[1].enabled

    click(app, menu.buttons[1].rect.center)

    assert app.current == "map"
    assert app.state is not None


def test_pause_resume_and_menu(app, start_game, press, click):
    start_game()
    press(app, pygame.K_ESCAPE)
    assert app.paused

    click(app, app.pause_buttons[0].rect.center)
    assert not app.paused

    press(app, pygame.K_ESCAPE)
    click(app, app.pause_buttons[2].rect.center)

    assert app.current == "menu"
    assert not app.paused
    assert get_save(AUTO_SLOT) is not None


def test_fullscreen_toggle_is_persisted(app):
    assert app.surface.get_size() == (C.WIDTH, C.HEIGHT)

    assert app.set_fullscreen(True) is True
    assert app.fullscreen is True
    assert app.surface.get_size() == (C.WIDTH, C.HEIGHT)
    assert load_settings().fullscreen is True

    assert app.toggle_fullscreen() is False
    assert app.fullscreen is False
    assert load_settings().fullscreen is False


def test_hotkeys_and_metric_click_navigation(app, start_game, press, click):
    start_game()
    press(app, pygame.K_6)
    assert app.current == "decisions"

    press(app, pygame.K_7)
    assert app.current == "nations"

    press(app, pygame.K_8)
    assert app.current == "world"

    press(app, pygame.K_9)
    assert app.current == "diplomacy"

    press(app, pygame.K_0)
    assert app.current == "strategy"

    press(app, pygame.K_MINUS)
    assert app.current == "institutions"

    press(app, pygame.K_EQUALS)
    assert app.current == "projects"

    press(app, pygame.K_l)
    assert app.current == "laws"

    press(app, pygame.K_1)
    assert app.current == "map"

    chip = next(chip for chip in app._metric_chips() if chip[0] == "money")
    click(app, chip[1].center)
    assert app.current == "economy"


def test_laws_entry_is_in_topbar_next_to_resource_chips(app, start_game, click):
    start_game()
    assert all(key != "laws" for key, _label, _hotkey in C.NAV_ITEMS)

    app._draw()
    button = app.topbar_laws_button
    chips = app._metric_chips()
    assert button.enabled
    assert button.label == C.LAWS_TOP_BAR_LABEL
    assert button.icon == C.LAWS_TOP_BAR_ICON
    assert button.rect.right < chips[0][1].left
    assert button.rect.centery == chips[0][1].centery
    assert app.surface.get_at(button.rect.center) is not None

    click(app, button.rect.center)
    assert app.current == "laws"
    assert app.screens["laws"].state is app.state


def test_diplomacy_screen_gift_action(app, start_game, click):
    start_game()
    app.go("diplomacy")
    screen = app.screens["diplomacy"]
    screen.select("gallen")
    action, rect = next(
        (action, rect) for action, rect in screen._action_rects() if action.key == "gift"
    )
    assert action.enabled
    before = app.state.nations["gallen"].relation
    money_before = app.state.metrics.money

    click(app, rect.center)

    assert app.state.nations["gallen"].relation == before + 8
    assert app.state.metrics.money == money_before - 120


def test_strategy_screen_toggles_orders_and_target(app, start_game, click):
    start_game()
    app.go("strategy")
    screen = app.screens["strategy"]

    economy = next(row for row in screen._row_rects() if row[0] == "economy")
    click(app, economy[3].center)
    assert app.state.strategy["economy"] == 1
    click(app, economy[3].center)
    assert app.state.strategy["economy"] == 0

    target = next(rect for key, rect in screen._target_rects() if key == "gallen")
    click(app, target.center)
    assert app.state.strategy_target == "gallen"


def test_magic_screen_selects_target_and_casts(app, start_game, click):
    start_game()
    app.go("magic")
    screen = app.screens["magic"]
    screen.update(0)

    click(app, screen.target_rects["gallen"].center)
    assert app.state.spell_target == "gallen"

    button = screen.cast_buttons["morning_prayer"]
    screen.update(0)
    click(app, button.rect.center)
    assert "morning_prayer" in app.state.used_spells
    assert app.state.effect_active("morning_prayer")
    screen.update(0)
    assert button.label == "Действует"


def test_magic_screen_scroll_reaches_last_spell(app, start_game):
    start_game()
    app.go("magic")
    screen = app.screens["magic"]
    seen: set[str] = set()
    scroll = 0
    while True:
        screen.scroll = scroll
        screen.update(0)
        seen.update(screen._visible_keys())
        if scroll >= screen._max_scroll():
            break
        scroll = min(screen._max_scroll(), scroll + 96)
    assert seen == set(screen._spell_keys)
    assert screen._visible_keys()


def test_world_map_selects_nation_and_opens_diplomacy(app, start_game, click):
    start_game()
    app.go("world")
    screen = app.screens["world"]
    map_rect, _side = screen._layout()
    marker = screen._marker_rect("raven", map_rect)
    screen.select("player")

    click(app, marker.center)
    assert screen.selected == "raven"

    click(app, screen.diplomacy_btn.rect.center)
    assert app.current == "diplomacy"
    assert app.screens["diplomacy"].selected == "raven"


def test_nations_screen_renders_cards(app, start_game):
    start_game()
    app.go("nations")
    assert app.current == "nations"
    app._draw()
    cards = app.screens["nations"]._cards()
    assert [key for key, _rect in cards] == [
        "player",
        "raven",
        "gallen",
        "entente",
        "russy",
        "ildoa",
        "dacia",
        "waldstatte",
    ]
    assert all(rect.width > 300 and rect.height > 250 for _key, rect in cards)
    assert app.screens["nations"]._max_scroll() > 0


def test_all_screens_render_headless(app, start_game):
    start_game()
    for name in (
        "map",
        "economy",
        "army",
        "magic",
        "council",
        "decisions",
        "nations",
        "world",
        "diplomacy",
        "strategy",
        "institutions",
        "projects",
        "politics",
        "laws",
        "military",
        "demography",
        "saves",
    ):
        app.go(name)
        app._draw()

    app.show_turn_reports()
    app._draw()
    assert app.current == "story"


def test_council_fsm_answers_instantly_and_resets(app, start_game):
    start_game()
    app.go("council")
    council = app.screens["council"]
    assert council.fsm.state_key == "root"

    council.input_text = "Что делать с казной?"
    council._send()

    assert council.messages[-1]["role"] == "assistant"
    assert "Казна" in council.messages[-1]["text"]
    assert council.fsm.state_key == "treasury"
    assert not council.quick_buttons[0].label.startswith("Оцени")

    council.reset_btn.on_click()
    assert council.fsm.state_key == "root"
    assert len(council.messages) == 1
    assert council.messages[0]["role"] == "note"


def test_council_chat_scroll_shows_full_last_message_and_reaches_first(
    app, start_game, monkeypatch
):
    start_game()
    app.go("council")
    council = app.screens["council"]
    for _ in range(4):
        council.input_text = "Что делать с казной?"
        council._send()

    app._draw()
    view = council._messages_view()
    visible = view.height - 8
    assert council._content_height > visible
    assert council._max_scroll() > 0
    assert council.scroll == 0.0

    positioned, total, max_scroll = council._positioned_messages(view)
    last = positioned[-1]
    assert view.contains(last["bubble_rect"])
    assert last["bubble_rect"].bottom <= view.bottom - 8
    assert last["label_rect"] is not None
    assert view.contains(last["label_rect"])
    assert total == council._content_height
    assert max_scroll == council._max_scroll()
    assert positioned[0]["bubble_rect"].top < view.top

    # Колесо мыши докручивает до самого первого сообщения.
    monkeypatch.setattr(
        pygame.mouse, "get_pos", lambda: council.chat_rect.center
    )
    for _ in range(80):
        council.handle_event(pygame.event.Event(pygame.MOUSEWHEEL, {"y": 3}))
    assert council.scroll == max_scroll
    app._draw()
    positioned, _total, _max = council._positioned_messages(view)
    first = positioned[0]
    assert first["bubble_rect"].top >= view.top
    assert view.contains(first["bubble_rect"])
    assert positioned[-1]["bubble_rect"].bottom > view.bottom

    # Обратное колесо возвращает к последнему сообщению.
    for _ in range(80):
        council.handle_event(pygame.event.Event(pygame.MOUSEWHEEL, {"y": -3}))
    assert council.scroll == 0.0
    app._draw()
    positioned, _total, _max = council._positioned_messages(view)
    assert view.contains(positioned[-1]["bubble_rect"])


def test_council_scrollbar_drag_scrolls_chat(app, start_game):
    start_game()
    app.go("council")
    council = app.screens["council"]
    for _ in range(4):
        council.input_text = "магия"
        council._send()
    app._draw()
    view = council._messages_view()
    track = council._scroll_track(view)
    down = pygame.event.Event(
        pygame.MOUSEBUTTONDOWN, {"pos": track.midtop, "button": 1}
    )
    council.handle_event(down)
    assert council.scroll == council._max_scroll()
    up = pygame.event.Event(
        pygame.MOUSEBUTTONUP, {"pos": track.midtop, "button": 1}
    )
    council.handle_event(up)
    assert council._dragging_scroll is False


def test_council_fsm_quick_buttons_change_scenario(app, start_game, click):
    start_game()
    app.go("council")
    council = app.screens["council"]
    council.update(0)
    magic_button = next(
        button for button in council.quick_buttons if "магией" in button.label
    )

    click(app, magic_button.rect.center)

    assert council.fsm.state_key == "magic"
    assert council.messages[-1]["role"] == "assistant"
    assert "Мана" in council.messages[-1]["text"]
    assert any("Что применить?" in button.label for button in council.quick_buttons)


def test_broken_save_is_reported_in_ui(app, data_dir, start_game, click):
    start_game()
    save_path("slot1").write_text("{broken", encoding="utf-8")
    app.go("saves")
    screen = app.screens["saves"]
    screen.refresh()
    row = screen._row_rect(1)
    load_action = next(action for action in screen._actions("slot1", row) if action[0] == "load")
    click(app, load_action[2].center)

    assert app.current == "saves"
    notice = screen.current_notice()
    assert notice is not None
    assert "JSON" in notice[0]


def test_load_slot_restores_a_fresh_state(app, data_dir, start_game):
    from game.saves import save_game

    start_game()
    state = app.state
    state.metrics.money = 321.0
    save_game(state, "slot2", phase="council")
    app.state = GameState()

    ok, message = app.load_slot("slot2")

    assert ok, message
    assert app.current == "council"
    assert app.state.metrics.money == 321.0


@pytest.mark.skipif(not getattr(pygame, "IS_CE", False), reason="нужен pygame-ce")
def test_project_runs_on_pygame_ce(app):
    assert app.is_pygame_ce


def test_map_develop_button_respects_development_limit(app, start_game):
    from game import rules

    start_game()
    app.go("map")
    screen = app.screens["map"]
    province = screen._selected()
    assert province is not None

    province.development = rules.DEVELOP_MAX
    screen.update(0)

    assert screen.develop_btn.enabled is False
    assert "Предел" in screen.develop_btn.label


def test_economy_screen_scrolls_overflowing_province_list(app, start_game):
    from dataclasses import replace

    from game import rules

    start_game()
    state = app.state
    state.provinces.append(
        replace(
            state.provinces[-1],
            key="extra_land",
            name="Тестовая марка",
            owner="player",
        )
    )
    app.go("economy")
    screen = app.screens["economy"]
    screen.update(0)

    capacity = screen._rows_view().height // 58
    assert capacity == 10
    assert len(screen.row_buttons) == capacity
    assert screen.row_buttons[-1][0] != "extra_land"

    screen.scroll = screen._max_scroll()
    screen.update(0)
    assert screen.row_buttons[-1][0] == "extra_land"

    # Кнопки берут данные из состояния, поэтому развивать можно и последнюю строку.
    screen._develop("extra_land")
    province = state.get_province("extra_land")
    assert province.is_building
    assert province.build_turns_left == rules.DEVELOP_BUILD_TURNS
    for _ in range(rules.DEVELOP_BUILD_TURNS):
        state.end_turn()
    assert province.development > 1


def test_startup_applies_saved_fullscreen_setting(data_dir):
    save_settings(Settings(fullscreen=True))

    application = App()
    try:
        assert application.fullscreen is True
        assert application.surface.get_size() == (C.WIDTH, C.HEIGHT)
    finally:
        application.set_fullscreen(False)
        pygame.quit()


def test_all_screens_render_without_any_assets(app, start_game, tmp_path, monkeypatch):
    from game import assets

    start_game()
    monkeypatch.setattr(assets, "ASSETS_DIR", tmp_path / "missing_assets")
    assets.clear_cache()
    try:
        for name in (
            "menu",
            "map",
            "economy",
            "army",
            "magic",
            "council",
            "decisions",
            "nations",
            "world",
            "diplomacy",
            "strategy",
            "institutions",
            "projects",
            "politics",
            "laws",
            "military",
            "demography",
            "saves",
        ):
            app.go(name)
            app._draw()
        app.show_turn_reports()
        app._draw()
        assert app.current == "story"
    finally:
        assets.clear_cache()


def test_main_menu_keeps_only_the_imperial_coat(app, monkeypatch):
    from game import assets

    drawn: list[str] = []
    original = assets.draw_coat_card

    def spy(surface, name, rect, **kwargs):
        drawn.append(name)
        return original(surface, name, rect, **kwargs)

    monkeypatch.setattr(assets, "draw_coat_card", spy)
    app.go("menu")
    app._draw()

    assert drawn == ["player"]


def test_scaled_display_uses_smooth_scaling(app):
    assert os.environ.get("SDL_RENDER_SCALE_QUALITY") == "1"
