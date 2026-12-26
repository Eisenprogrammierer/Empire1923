"""Подписи кнопок на всех экранах должны помещаться без многоточий."""

from __future__ import annotations

from game.nations import FOREIGN_NATION_KEYS, NATION_ORDER
from game.projects import CATALOG as PROJECTS
from game.story import intro_slides

from game import rules, ui
from game.politics.laws import CATALOG as LAWS
from game.screens.politics.laws import MODE_ACTIVE, MODE_BILLS


def _iter_buttons(value):
    if isinstance(value, ui.Button):
        yield value
    elif isinstance(value, dict):
        for item in value.values():
            yield from _iter_buttons(item)
    elif isinstance(value, (list, tuple)):
        for item in value:
            yield from _iter_buttons(item)


def _assert_fits(app, button: ui.Button, where: str) -> None:
    font = app.fonts.get(button.font_size, bold=button.accent)
    limit = button.available_label_width()
    assert limit > 0, where
    assert ui.ellipsize(button.label, font, limit) == button.label, (
        f"{where}: подпись {button.label!r} не помещается в {limit}px "
        f"(нужно {font.size(button.label)[0]}px)"
    )


def _assert_screen_buttons(app, name: str, label: str = "") -> None:
    screen = app.screens[name]
    for attr, value in vars(screen).items():
        if attr.startswith("__"):
            continue
        for index, button in enumerate(_iter_buttons(value)):
            _assert_fits(app, button, f"{label or name}.{attr}[{index}]")


def test_all_screen_and_pause_button_labels_fit(app, start_game):
    app.go("menu")
    app.screens["menu"].update(0)
    _assert_screen_buttons(app, "menu")

    start_game()
    for name in app.screens:
        app.go(name)
        app.screens[name].update(0)
        _assert_screen_buttons(app, name)

    for index, button in enumerate(app.pause_buttons):
        _assert_fits(app, button, f"pause[{index}]")


def test_economy_and_map_dynamic_labels_fit(app, start_game):
    start_game()
    state = app.state
    assert state is not None
    saved = {province.key: province.development for province in state.provinces}
    saved_builds = {
        province.key: province.build_turns_left for province in state.provinces
    }

    app.go("economy")
    economy = app.screens["economy"]
    for province in state.player_provinces:
        province.development = rules.DEVELOP_MAX - 1
    for scroll in range(len(state.provinces)):
        economy.scroll = scroll
        economy.update(0)
        assert economy.row_buttons
        for key, button in economy.row_buttons:
            _assert_fits(app, button, f"economy[{key}]")

    economy.scroll = 0
    economy.update(0)
    for key, button in economy.row_buttons:
        province = state.get_province(key)
        assert province is not None
        if province.is_player:
            province.development = rules.DEVELOP_MAX
            economy.update(0)
            _assert_fits(app, button, f"economy[{key}].max")
            break

    for province in state.provinces:
        province.development = saved[province.key]

    # Активная стройка тоже должна оставлять читаемую подпись кнопки.
    for province in state.player_provinces:
        province.build_turns_left = rules.DEVELOP_BUILD_TURNS
    for scroll in range(len(state.provinces)):
        economy.scroll = scroll
        economy.update(0)
        for key, button in economy.row_buttons:
            _assert_fits(app, button, f"economy[{key}].building")

    app.go("map")
    map_screen = app.screens["map"]
    for province in state.provinces:
        map_screen.selected_key = province.key
        map_screen.update(0)
        _assert_fits(app, map_screen.develop_btn, f"map[{province.key}].building")

    for province in state.provinces:
        province.build_turns_left = saved_builds[province.key]

    for province in state.player_provinces:
        map_screen.selected_key = province.key
        for development in (1, rules.DEVELOP_MAX - 1, rules.DEVELOP_MAX):
            province.development = development
            map_screen.update(0)
            _assert_fits(
                app,
                map_screen.develop_btn,
                f"map[{province.key}, dev={development}]",
            )
    for province in state.provinces:
        province.development = saved[province.key]


def test_dynamic_states_buttons_fit(app, start_game):
    start_game()
    state = app.state
    assert state is not None

    app.go("world")
    world = app.screens["world"]
    for key in NATION_ORDER:
        world.selected = key
        world.update(0)
        _assert_fits(app, world.diplomacy_btn, f"world[{key}]")

    app.go("council")
    council = app.screens["council"]
    council.update(0)
    _assert_fits(app, council.send_btn, "council.send")
    for state_key in council.fsm.catalog.states:
        council.fsm.state_key = state_key
        council._refresh_options()
        for index, button in enumerate(council.quick_buttons):
            _assert_fits(app, button, f"council[{state_key}].quick[{index}]")

    app.go("magic")
    magic = app.screens["magic"]
    for key, button in magic.cast_buttons.items():
        for label in ("Применить", "Применено", "Действует"):
            button.label = label
            _assert_fits(app, button, f"magic[{key}][{label}]")

    story = app.screens["story"]
    story.start(intro_slides(state))
    for index in range(len(story.slides)):
        story.index = index
        story.update(0)
        for attr in ("prev_btn", "skip_btn", "next_btn"):
            _assert_fits(app, getattr(story, attr), f"story[{index}].{attr}")

def test_projects_screen_dynamic_labels_fit(app, start_game):
    start_game()
    state = app.state
    assert state is not None
    app.go("projects")
    screen = app.screens["projects"]
    screen.update(0)

    for _key, button in screen.tab_buttons:
        _assert_fits(app, button, f"projects.tab[{_key}]")
    for province in state.player_provinces:
        screen.selected_province_key = province.key
        for target in FOREIGN_NATION_KEYS:
            state.project_target = target
            screen.update(0)
            _assert_fits(app, screen.province_button, f"projects.province[{province.key}]")
            _assert_fits(app, screen.target_button, f"projects.target[{target}]")
        for button_key, button in screen.build_buttons.items():
            _assert_fits(
                app, button, f"projects.build[{province.key}.{button_key}]"
            )
        for unit_key, button in screen.recruit_buttons.items():
            _assert_fits(app, button, f"projects.recruit[{unit_key}]")

    province = state.player_provinces[0]
    for status, turns in (("building", 1), ("built", 0)):
        state.projects[province.key] = {
            key: {
                "turns_left": turns,
                "target": FOREIGN_NATION_KEYS[0] if building.is_enemy else "",
            }
            for key, building in PROJECTS.buildings.items()
        }
        screen.selected_province_key = province.key
        screen.update(0)
        for key, button in screen.build_buttons.items():
            _assert_fits(app, button, f"projects.build[{key}].{status}")

    screen.select_tab("recruitment")
    screen.update(0)
    for key, button in screen.recruit_buttons.items():
        _assert_fits(app, button, f"projects.recruit[{key}].tab")

    state.metrics.money = 0
    state.metrics.mana = 0
    screen.update(0)
    for key, button in screen.recruit_buttons.items():
        _assert_fits(app, button, f"projects.recruit[{key}].poor")


def test_laws_screen_dynamic_labels_fit(app, start_game):
    start_game()
    state = app.state
    assert state is not None
    app.go("laws")
    screen = app.screens["laws"]
    screen.update(0)

    for section in LAWS.section_order:
        for mode in (MODE_BILLS, MODE_ACTIVE):
            screen.select_section(section)
            screen.select_mode(mode)
            screen.update(0)
            _assert_screen_buttons(
                app, "laws", label=f"laws[{section}.{mode}]"
            )

    state.metrics.money = 0
    state.metrics.mana = 0
    screen.update(0)
    _assert_screen_buttons(app, "laws", label="laws[poor]")
    _assert_fits(app, app._sync_topbar_laws_button(), "topbar.laws")
    saved_money = state.metrics.money
    state.metrics.money = 10000
    state.propose_law("guild_charter")
    screen.select_section("economic")
    screen.select_mode(MODE_BILLS)
    screen.update(0)
    _assert_screen_buttons(app, "laws", label="laws[pending]")
    state.metrics.money = saved_money


def test_screens_without_active_game_keep_buttons_disabled_and_fitting(app):
    for name in ("army", "projects", "politics", "institutions", "laws"):
        screen = app.screens[name]
        screen.update(0)
        _assert_screen_buttons(app, name, label=f"{name}[no_game]")

    army = app.screens["army"]
    assert all(not button.enabled for button in army.buttons)
    politics = app.screens["politics"]
    assert all(not button.enabled for _key, button in politics.tab_buttons)
    projects = app.screens["projects"]
    assert not projects.province_button.enabled
    assert not projects.target_button.enabled
    assert not projects.quantity_field.enabled
    assert all(not button.enabled for button in projects._quantity_buttons())
    assert all(not button.enabled for button in projects.build_buttons.values())
    assert all(not button.enabled for button in projects.recruit_buttons.values())
    laws = app.screens["laws"]
    assert all(not button.enabled for _key, button in laws.section_buttons)
    assert all(not button.enabled for _mode, button in laws.mode_buttons)
    assert all(not button.enabled for button in laws.bill_buttons.values())
    assert all(not button.enabled for button in laws.repeal_buttons.values())


def test_politics_tabs_and_faction_cards_keep_labels_fitting(
    app, start_game
):
    start_game()
    state = app.state
    assert state is not None
    app.go("politics")
    screen = app.screens["politics"]
    for support in (0.0, 35.0, 55.0, 75.0, 100.0):
        state.support_people["officials"] = support
        state.ensure_faction_state()
        screen.update(0)
        _assert_screen_buttons(app, "politics", label=f"politics[{support}]")
        for key in ("support", "factions", "coup"):
            screen.select_tab(key)
            screen.update(0)
            _assert_screen_buttons(
                app, "politics", label=f"politics[{support}.{key}]"
            )
