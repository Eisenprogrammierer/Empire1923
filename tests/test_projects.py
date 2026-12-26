"""Имперские проекты: каталог, стройка, эффекты, наём, экран и сохранения."""

from __future__ import annotations

import copy

import pygame
import pytest
from game.nations import FOREIGN_NATION_KEYS
from game.projects import CATALOG, DEFAULT_PROJECTS_DATA
from game.state import GameState
from game.units import UNITS

from game import assets, projects


def _complete(state: GameState, key: str, province_key: str, target: str | None = None) -> None:
    """Строит проект и прокручивает его срок до завершения."""

    ok, message = projects.build_project(state, key, province_key, target)
    assert ok, message
    building = CATALOG.buildings[key]
    for _ in range(building.build_turns):
        projects.tick_projects(state)
    assert projects.project_status(state, province_key, key) == "built"


def test_catalog_has_tabs_groups_paid_buildings_and_unique_icons():
    assert CATALOG.tab_keys == ("buildings", "actions", "recruitment")
    assert CATALOG.initial_tab == "buildings"
    assert CATALOG.tab("buildings").kind == "buildings"
    assert CATALOG.tab("buildings").title == "Строения"
    assert CATALOG.tab("actions").kind == "actions"
    assert CATALOG.tab("actions").title == "Действия"
    assert CATALOG.tab("recruitment").kind == "recruitment"
    assert len(CATALOG.groups) == 5
    for tab in CATALOG.tabs:
        assert tab.title and tab.summary and tab.hint
        assert not tab.icon or assets.icon(tab.icon) is not None, tab.key
    assert CATALOG.tab("buildings").hint != CATALOG.tab("recruitment").hint
    assert len(CATALOG.buildings) >= 146

    assigned = [
        key
        for group in CATALOG.groups
        for key in group.buildings
    ]
    assert len(assigned) == len(set(assigned)) == len(CATALOG.buildings)
    assert set(assigned) == set(CATALOG.buildings)

    tab_project_kinds = {"buildings": "building", "actions": "action"}
    for group in CATALOG.groups:
        assert group.tab in tab_project_kinds
        assert group in CATALOG.groups_for(group.tab)
        expected = tab_project_kinds[group.tab]
        assert all(
            CATALOG.buildings[key].kind == expected for key in group.buildings
        ), group.title
    assert CATALOG.groups_for("recruitment") == ()
    assert CATALOG.groups_for("buildings")
    assert CATALOG.groups_for("actions")
    action_keys = {
        key for group in CATALOG.groups_for("actions") for key in group.buildings
    }
    building_keys = {
        key for group in CATALOG.groups_for("buildings") for key in group.buildings
    }
    assert action_keys == {
        key
        for key, building in CATALOG.buildings.items()
        if building.kind == "action"
    }
    assert building_keys == {
        key
        for key, building in CATALOG.buildings.items()
        if building.kind == "building"
    }

    rules = CATALOG.rules
    icons: list[str] = [tab.icon for tab in CATALOG.tabs if tab.icon]
    for key, building in CATALOG.buildings.items():
        assert building.key == key
        assert building.name and building.description
        assert building.target in {"self", "enemy"}
        assert building.kind in {"building", "action"}, key
        assert building.is_action == (building.kind == "action"), key
        assert building.money_cost > 0 or building.mana_cost > 0, key
        assert 1 <= building.build_turns <= rules.build_turns_max, key
        assert building.effects, key
        assert projects.cost_text(building), key
        assert projects.turns_text(building), key
        assert projects.effect_text(building), key
        assert assets.icon(building.icon) is not None, (key, building.icon)
        if building.is_enemy:
            assert any(
                name in projects._ENEMY_EFFECTS for name in building.effects
            ), key
        else:
            assert set(building.effects) <= projects._PLAYER_EFFECTS, key
        icons.append(building.icon)

    # В каталоге представлены оба окна: «Строения» и «Действия».
    assert {building.kind for building in CATALOG.buildings.values()} == {
        "building",
        "action",
    }
    assert CATALOG.buildings["windmills"].kind == "building"
    assert not CATALOG.buildings["windmills"].is_action
    assert CATALOG.buildings["public_works"].kind == "action"
    assert CATALOG.buildings["annexation_plans"].kind == "action"

    # Проекты и полки используют только свободные уникальные иконки.
    unit_icons = [unit.icon for unit in UNITS.values()]
    assert len(unit_icons) == len(set(unit_icons))
    assert len(icons) == len(set(icons))
    assert not (set(icons) & set(unit_icons))


def test_price_text_formats_money_mana_and_both():
    assert projects.price_text(120, 0) == "120 золота"
    assert projects.price_text(0, 5) == "5 маны"
    assert projects.price_text(120, 5) == "120 золота + 5 маны"
    assert projects.price_text(0, 0) == ""
    assert projects.price_text(120, 0) == projects.cost_text(
        CATALOG.buildings["windmills"]
    )


def test_project_parser_rejects_free_invalid_and_unassigned_content():
    free = copy.deepcopy(DEFAULT_PROJECTS_DATA)
    free["buildings"]["windmills"]["money_cost"] = 0
    free["buildings"]["windmills"]["mana_cost"] = 0
    with pytest.raises(ValueError, match="покупаться"):
        projects._parse_catalog(free)

    unknown_effect = copy.deepcopy(DEFAULT_PROJECTS_DATA)
    unknown_effect["buildings"]["windmills"]["effects"] = {"luck": 0.1}
    with pytest.raises(ValueError, match="неизвестный эффект"):
        projects._parse_catalog(unknown_effect)

    enemy_self = copy.deepcopy(DEFAULT_PROJECTS_DATA)
    enemy_self["buildings"]["windmills"]["effects"] = {
        "enemy_income_reduction": 0.1
    }
    with pytest.raises(ValueError):
        projects._parse_catalog(enemy_self)

    self_enemy = copy.deepcopy(DEFAULT_PROJECTS_DATA)
    self_enemy["buildings"]["annexation_plans"]["effects"] = {
        "income_percent": 0.01
    }
    with pytest.raises(ValueError):
        projects._parse_catalog(self_enemy)

    too_long = copy.deepcopy(DEFAULT_PROJECTS_DATA)
    too_long["buildings"]["windmills"]["build_turns"] = 99
    with pytest.raises(ValueError):
        projects._parse_catalog(too_long)

    over_cap = copy.deepcopy(DEFAULT_PROJECTS_DATA)
    over_cap["buildings"]["windmills"]["effects"] = {"income_percent": 2.0}
    with pytest.raises(ValueError, match="превышает"):
        projects._parse_catalog(over_cap)

    unassigned = copy.deepcopy(DEFAULT_PROJECTS_DATA)
    unassigned["groups"][0]["buildings"].remove("windmills")
    with pytest.raises(ValueError, match="не распределены"):
        projects._parse_catalog(unassigned)

    duplicate = copy.deepcopy(DEFAULT_PROJECTS_DATA)
    duplicate["groups"][1]["buildings"].append("windmills")
    with pytest.raises(ValueError, match="повторно"):
        projects._parse_catalog(duplicate)

    bad_tab = copy.deepcopy(DEFAULT_PROJECTS_DATA)
    bad_tab["tabs"].append(copy.deepcopy(bad_tab["tabs"][0]))
    with pytest.raises(ValueError, match="повторяется"):
        projects._parse_catalog(bad_tab)

    bad_initial = copy.deepcopy(DEFAULT_PROJECTS_DATA)
    bad_initial["initial_tab"] = "missing"
    with pytest.raises(ValueError, match="initial_tab"):
        projects._parse_catalog(bad_initial)

    bad_kind = copy.deepcopy(DEFAULT_PROJECTS_DATA)
    bad_kind["buildings"]["windmills"]["kind"] = "wonder"
    with pytest.raises(ValueError, match="kind"):
        projects._parse_catalog(bad_kind)

    missing_kind = copy.deepcopy(DEFAULT_PROJECTS_DATA)
    del missing_kind["buildings"]["windmills"]["kind"]
    with pytest.raises(ValueError):
        projects._parse_catalog(missing_kind)

    bad_group_tab = copy.deepcopy(DEFAULT_PROJECTS_DATA)
    bad_group_tab["groups"][0]["tab"] = "nowhere"
    with pytest.raises(ValueError, match="tab"):
        projects._parse_catalog(bad_group_tab)

    wrong_window = copy.deepcopy(DEFAULT_PROJECTS_DATA)
    wrong_window["groups"][0]["tab"] = "actions"
    with pytest.raises(ValueError, match="не подходит"):
        projects._parse_catalog(wrong_window)

    recruit_group = copy.deepcopy(DEFAULT_PROJECTS_DATA)
    recruit_group["groups"][0]["tab"] = "recruitment"
    with pytest.raises(ValueError, match="найма"):
        projects._parse_catalog(recruit_group)

    bad_action_tab = copy.deepcopy(DEFAULT_PROJECTS_DATA)
    bad_action_tab["tabs"][1]["kind"] = "sabotage"
    with pytest.raises(ValueError, match="kind"):
        projects._parse_catalog(bad_action_tab)


def test_build_project_charges_gold_and_mana_and_blocks_invalid():
    state = GameState()
    province = state.player_provinces[0]
    foreign = next(
        item for item in state.provinces if not item.is_player
    )

    money = state.metrics.money
    ok, message = projects.build_project(state, "windmills", province.key)
    assert ok and "Ветряные мельницы" in message
    assert state.metrics.money == money - 120
    assert projects.project_status(state, province.key, "windmills") == "building"
    record = projects.building_record(state, province.key, "windmills")
    assert record == {"turns_left": 2, "target": ""}

    money = state.metrics.money
    ok, message = projects.build_project(state, "windmills", province.key)
    assert not ok and message == CATALOG.reasons["already_building"].format(
        name="Ветряные мельницы", province=province.name
    )
    assert state.metrics.money == money

    ok, message = projects.build_project(state, "gold_mines", foreign.key)
    assert not ok and message == CATALOG.reasons["not_yours"]

    ok, message = projects.build_project(state, "gold_mines", "nowhere")
    assert not ok and message == CATALOG.reasons["province_not_found"]

    state.metrics.money = 0
    ok, message = projects.build_project(state, "gold_mines", province.key)
    assert not ok and "220" in message
    assert projects.project_status(state, province.key, "gold_mines") == "none"

    mana_state = GameState()
    mana_province = mana_state.player_provinces[0]
    mana_state.metrics.money = 1000
    mana_state.metrics.mana = 20
    money = mana_state.metrics.money
    mana = mana_state.metrics.mana
    ok, message = projects.build_project(
        mana_state, "imperial_monuments", mana_province.key
    )
    assert ok, message
    assert mana_state.metrics.money == money - 130
    assert mana_state.metrics.mana == mana - 5

    mana_state.metrics.mana = 0
    ok, message = projects.build_project(
        mana_state, "research_institute", mana_province.key
    )
    assert not ok and "10" in message

    enemy_state = GameState()
    enemy_province = enemy_state.player_provinces[0]
    enemy_state.project_target = "gallen"
    money = enemy_state.metrics.money
    ok, message = projects.build_project(
        enemy_state, "annexation_plans", enemy_province.key
    )
    assert ok, message
    assert enemy_state.metrics.money == money - 160
    assert enemy_state.nations["gallen"].name in message
    assert (
        projects.building_record(enemy_state, enemy_province.key, "annexation_plans")
        == {"turns_left": 2, "target": "gallen"}
    )

    ok, message = projects.build_project(
        enemy_state, "subversive_leaflets", enemy_province.key, "unknown"
    )
    assert not ok and message == CATALOG.reasons["invalid_target"]
    enemy_state.project_target = ""
    ok, message = projects.build_project(
        enemy_state, "subversive_leaflets", enemy_province.key
    )
    assert not ok and message == CATALOG.reasons["no_target"]

    ok, message = projects.build_project(enemy_state, "missing", enemy_province.key)
    assert not ok and message == CATALOG.reasons["unknown_building"]


def test_completed_projects_apply_player_buffs_and_manpower():
    state = GameState()
    province = state.player_provinces[0]
    state.metrics.money = 10000
    state.metrics.mana = 1000
    for key in state.support_people:
        state.support_people[key] = 100.0

    tax_before = state.tax_income_preview()
    _complete(state, "windmills", province.key)
    base_tax = sum(
        item.tax_income(state.tax_rate) for item in state.player_provinces
    )
    assert state.tax_income_preview() == round(base_tax * 1.05)
    assert state.tax_income_preview() > tax_before
    assert round(projects.player_effect(state, "income_percent"), 4) == 0.05

    peasants_before = state.metrics.manpower["peasants"]
    events = projects.project_growth_events(state)
    assert events and "60" in events[0]
    assert state.metrics.manpower["peasants"] == peasants_before + 60

    power_before = state.army_power()
    _complete(state, "rifle_ranges", province.key)
    assert state.army_power() > power_before
    assert round(projects.player_effect(state, "army_power_percent"), 4) == 0.04

    mana_before = state.mana_regen()
    _complete(state, "research_institute", province.key)
    assert state.mana_regen() == mana_before + 7

    raid_before = state.raid_damage_reduction
    _complete(state, "sandbags", province.key)
    assert state.raid_damage_reduction > raid_before

    saving_before = state.expense_reduction_fraction()
    expenses_before = state.total_expenses()
    _complete(state, "brick_factories", province.key)
    assert state.expense_reduction_fraction() == pytest.approx(saving_before + 0.04)
    assert state.total_expenses() < expenses_before

    # Потолки из rules: сумма всех дружественных проектов не превышает лимит.
    for key, building in CATALOG.buildings.items():
        if building.target == "self":
            state.projects[province.key][key] = {"turns_left": 0, "target": ""}
    rules = CATALOG.rules
    assert projects.player_effect(state, "income_percent") == rules.max_income_percent
    assert (
        projects.player_effect(state, "army_power_percent")
        == rules.max_army_power_percent
    )
    assert projects.player_effect(state, "expense_reduction") == pytest.approx(0.31)
    assert projects.player_effect(state, "raid_reduction") == rules.max_raid_reduction


def test_enemy_projects_debuff_target_and_tick_stability():
    state = GameState()
    province = state.player_provinces[0]
    state.metrics.money = 10000
    target = "gallen"
    nation = state.nations[target]
    nation.army = 1000
    income_before = state.nation_income(target)
    army_before = state.effective_nation_army(target)

    _complete(state, "sabotage_charges", province.key, target)
    assert round(projects.enemy_effect(state, target, "enemy_income_reduction"), 4) == 0.05
    assert round(projects.enemy_effect(state, target, "enemy_army_reduction"), 4) == 0.02
    assert state.nation_income(target) < income_before
    assert state.effective_nation_army(target) < army_before
    assert projects.enemy_effect(state, "russy", "enemy_income_reduction") == 0.0

    stability = nation.stability
    ok, message = projects.build_project(
        state, "subversive_leaflets", province.key, target
    )
    assert ok, message
    first = projects.tick_projects(state)
    assert nation.stability == stability
    second = projects.tick_projects(state)
    assert any("подрывает стабильность" in event for event in second)
    assert nation.stability == stability - 2
    projects.tick_projects(state)
    assert nation.stability == stability - 4
    assert first is not None

    # Суммарный тик стабильности ограничен правилом max_enemy_stability_per_turn.
    state.projects = {}
    for item in state.player_provinces:
        state.projects[item.key] = {
            "subversive_leaflets": {"turns_left": 0, "target": target}
        }
    cap = CATALOG.rules.max_enemy_stability_per_turn
    stability = nation.stability = 80.0
    projects.tick_projects(state)
    assert nation.stability == max(0.0, stability - cap)

    # Потолки враждебных эффектов по всем проектам против цели.
    state.projects = {}
    for key, building in CATALOG.buildings.items():
        if building.target == "enemy":
            state.projects.setdefault(province.key, {})[key] = {
                "turns_left": 0,
                "target": target,
            }
    rules = CATALOG.rules
    assert (
        projects.enemy_effect(state, target, "enemy_income_reduction")
        == rules.max_enemy_income_reduction
    )
    assert projects.enemy_effect(
        state, target, "enemy_army_reduction"
    ) == pytest.approx(0.55)
    assert (
        projects.enemy_effect(state, target, "enemy_stability_per_turn")
        == rules.max_enemy_stability_per_turn
    )
    assert state.nation_income(target) < income_before
    assert state.effective_nation_army(target) < army_before


def test_projects_roundtrip_old_save_migration_and_validation():
    state = GameState()
    province = state.player_provinces[0]
    state.metrics.money = 1000
    ok, message = projects.build_project(state, "windmills", province.key)
    assert ok, message
    state.project_target = "russy"
    ok, message = projects.build_project(
        state, "annexation_plans", province.key
    )
    assert ok, message

    data = state.to_dict()
    loaded = GameState.from_dict(data)
    assert loaded.to_dict() == data
    assert loaded.project_target == "russy"
    assert loaded.projects[province.key]["windmills"] == {
        "turns_left": 2,
        "target": "",
    }
    assert loaded.projects[province.key]["annexation_plans"] == {
        "turns_left": 2,
        "target": "russy",
    }

    old = GameState().to_dict()
    old.pop("projects")
    old.pop("project_target")
    migrated = GameState.from_dict(old)
    assert migrated.projects == {}
    assert migrated.project_target == FOREIGN_NATION_KEYS[0]

    # Старые и повреждённые записи чистятся мягко через ensure_projects.
    state.projects = {
        "unknown": {"windmills": {"turns_left": 1, "target": ""}},
        province.key: {
            "bogus": {"turns_left": 0, "target": ""},
            "windmills": {"turns_left": 99, "target": "x"},
            "annexation_plans": {"turns_left": -5, "target": "bad"},
        },
    }
    state.project_target = "bad"
    state.ensure_projects()
    assert set(state.projects) == {province.key}
    assert set(state.projects[province.key]) == {"windmills", "annexation_plans"}
    assert state.projects[province.key]["windmills"] == {
        "turns_left": CATALOG.rules.build_turns_max,
        "target": "",
    }
    assert state.projects[province.key]["annexation_plans"] == {
        "turns_left": 0,
        "target": FOREIGN_NATION_KEYS[0],
    }
    assert state.project_target == FOREIGN_NATION_KEYS[0]

    bad = GameState().to_dict()
    bad["projects"] = {"nowhere": {"windmills": {"turns_left": 0, "target": ""}}}
    with pytest.raises(ValueError):
        GameState.from_dict(bad)

    bad = GameState().to_dict()
    bad["projects"] = {province.key: {"windmills": {"turns_left": 0, "target": "russy"}}}
    with pytest.raises(ValueError):
        GameState.from_dict(bad)

    bad = GameState().to_dict()
    bad["projects"] = {province.key: {"windmills": {"turns_left": 99, "target": ""}}}
    with pytest.raises(ValueError):
        GameState.from_dict(bad)

    bad = GameState().to_dict()
    bad["project_target"] = "nowhere"
    with pytest.raises(ValueError):
        GameState.from_dict(bad)


def test_projects_screen_tabs_scroll_build_and_recruit(app, start_game):
    start_game()
    state = app.state
    assert state is not None
    app.go("projects")
    screen = app.screens["projects"]
    screen.update(0)
    app._draw()

    assert screen.active_key == "buildings"
    assert len(screen.tab_buttons) == len(CATALOG.tabs)
    assert screen._show_selectors()
    assert screen._show_province_selector()
    assert not screen._show_target_selector()
    assert screen.province_button.enabled
    assert not screen.target_button.enabled
    # В окне «Строения» нет выбора цели: клик по его области ничего не меняет.
    target_before = state.project_target
    pygame.event.post(
        pygame.event.Event(
            pygame.MOUSEBUTTONDOWN,
            {"pos": screen.target_button.rect.center, "button": 1},
        )
    )
    app._handle_events()
    assert state.project_target == target_before
    buildings_summary_top = screen.summary_rect.top
    buildings_view_top = screen.view_rect.top
    buildings_view_height = screen.view_rect.height
    items, total = screen._layout()
    assert total > screen.view_rect.height
    assert any(item["kind"] == "group" for item in items)
    assert any(item["kind"] == "building" for item in items)
    assert any(
        item["kind"] == "building" and item["key"] == "windmills"
        for item in items
    )
    building_cards = {
        item["key"] for item in items if item["kind"] == "building"
    }
    assert building_cards == {
        key for key, building in CATALOG.buildings.items() if building.kind == "building"
    }

    # Прокрутка колесом и ограничение диапазона.
    pygame.mouse.set_pos(screen.content_rect().center)
    pygame.event.post(pygame.event.Event(pygame.MOUSEWHEEL, {"x": 0, "y": -3}))
    app._handle_events()
    assert screen.scroll > 0
    screen.scroll = screen._max_scroll() + 500
    screen.update(0)
    assert screen.scroll == pytest.approx(screen._max_scroll())
    screen.scroll = -10
    screen.update(0)
    assert screen.scroll == 0.0

    # Стройка по клику на кнопку карточки.
    screen.select_tab("buildings")
    screen.update(0)
    windmills_item = next(
        item
        for item in screen._layout()[0]
        if item["kind"] == "building" and item["key"] == "windmills"
    )
    button = screen._card_button_rect(windmills_item["rect"])
    assert screen.view_rect.collidepoint(button.center)
    money = state.metrics.money
    province_key = screen.selected_province_key
    pygame.event.post(
        pygame.event.Event(
            pygame.MOUSEBUTTONDOWN, {"pos": button.center, "button": 1}
        )
    )
    app._handle_events()
    assert state.metrics.money == money - 120
    assert (
        projects.project_status(state, province_key, "windmills")
        == "building"
    )
    assert screen.build_buttons["windmills"].label == CATALOG.rules.building_label
    assert not screen.build_buttons["windmills"].enabled
    app._draw()

    # После завершения проекта кнопка показывает «Построено».
    projects.tick_projects(state)
    projects.tick_projects(state)
    screen.update(0)
    assert screen.build_buttons["windmills"].label == CATALOG.rules.built_label
    app._draw()

    # Окно «Действия»: только не-зданические проекты, доступны провинция и цель.
    screen.select_tab("actions")
    screen.update(0)
    assert screen.scroll == 0.0
    assert screen._show_selectors()
    assert screen._show_province_selector()
    assert screen._show_target_selector()
    assert screen.province_button.enabled
    assert screen.target_button.enabled
    assert screen.province_button.label.startswith("Провинция:")
    assert screen.target_button.label.startswith("Цель:")
    action_items, action_total = screen._layout()
    assert action_total > 0
    assert any(item["kind"] == "group" for item in action_items)
    action_cards = {
        item["key"] for item in action_items if item["kind"] == "building"
    }
    assert action_cards == {
        key for key, building in CATALOG.buildings.items() if building.kind == "action"
    }
    assert "public_works" in action_cards
    assert "annexation_plans" in action_cards
    assert "windmills" not in action_cards
    app._draw()

    # Действие-начинание и враждебная операция через окно «Действия».
    public_item = next(
        item
        for item in action_items
        if item["kind"] == "building" and item["key"] == "public_works"
    )
    public_button = screen._card_button_rect(public_item["rect"])
    assert screen.view_rect.collidepoint(public_button.center)
    money = state.metrics.money
    public_cost = projects.inflated_money(
        state, CATALOG.buildings["public_works"].money_cost
    )
    pygame.event.post(
        pygame.event.Event(
            pygame.MOUSEBUTTONDOWN, {"pos": public_button.center, "button": 1}
        )
    )
    app._handle_events()
    assert state.metrics.money == money - public_cost
    assert (
        projects.project_status(state, screen.selected_province_key, "public_works")
        == "building"
    )

    target_before = state.project_target
    screen._cycle_target()
    assert state.project_target != target_before
    province_before = screen.selected_province_key
    screen._cycle_province()
    assert screen.selected_province_key != province_before
    screen.update(0)
    screen._build("annexation_plans")
    assert (
        state.projects[screen.selected_province_key]["annexation_plans"]["target"]
        == state.project_target
    )

    # Вкладка «Наём»: карточки всех полков, прокрутка и платный найм.
    screen.select_tab("recruitment")
    screen.update(0)
    assert screen.scroll == 0.0
    assert not screen._show_selectors()
    assert screen.summary_rect.top < buildings_summary_top
    assert screen.view_rect.top < buildings_view_top
    assert screen.view_rect.height > buildings_view_height
    province_before = screen.selected_province_key
    pygame.event.post(
        pygame.event.Event(
            pygame.MOUSEBUTTONDOWN,
            {"pos": screen.province_button.rect.center, "button": 1},
        )
    )
    app._handle_events()
    assert screen.selected_province_key == province_before
    items, total = screen._layout()
    assert total > screen.view_rect.height
    assert len(items) == len(UNITS)
    assert all(item["kind"] == "unit" for item in items)
    app._draw()

    infantry_item = next(item for item in items if item["key"] == "infantry")
    recruit_rect = screen._card_button_rect(infantry_item["rect"])
    assert screen.view_rect.collidepoint(recruit_rect.center)
    count = state.army["infantry"]
    money = state.metrics.money
    infantry_cost = projects.inflated_money(
        state, UNITS["infantry"].money_cost
    )
    pygame.event.post(
        pygame.event.Event(
            pygame.MOUSEBUTTONDOWN, {"pos": recruit_rect.center, "button": 1}
        )
    )
    app._handle_events()
    assert state.army["infantry"] == count + 1
    assert state.metrics.money == money - infantry_cost
    assert screen.recruit_buttons["infantry"].label == CATALOG.rules.recruit_label
    app._draw()

    state.metrics.money = 0
    state.metrics.mana = 0
    screen.update(0)
    assert all(
        not button.enabled for button in screen.recruit_buttons.values()
    )
    count = state.army["infantry"]
    screen._recruit("infantry")
    assert state.army["infantry"] == count
    assert screen.notice is not None

    screen.select_tab("buildings")
    screen.update(0)
    assert screen._show_selectors()
    assert screen.view_rect.top == buildings_view_top


def test_projects_screen_without_game_and_army_camp_grid(app):
    app.go("projects")
    screen = app.screens["projects"]
    screen.update(0)
    app._draw()
    assert not screen.province_button.enabled
    assert not screen.target_button.enabled
    assert all(not button.enabled for button in screen.build_buttons.values())
    assert all(not button.enabled for button in screen.recruit_buttons.values())
    screen.select_tab("recruitment")
    screen.update(0)
    app._draw()

    app.new_game()
    state = app.state
    assert state is not None
    for key in UNITS:
        state.army[key] = 1
    app.go("army")
    army = app.screens["army"]
    army.update(0)
    app._draw()
    camp = army.camp_rect
    side_w = min(170, max(80, camp.width // 4))
    strip = pygame.Rect(
        camp.left + 12 + side_w + 6,
        camp.top + 6,
        max(0, camp.right - side_w - 12 - (camp.left + 12 + side_w) - 12),
        38,
    )
    placed, overflow = army._camp_layout(strip)
    assert placed and overflow > 0
    assert len(placed) >= 1
    assert len(placed) + (overflow if overflow else 0) == len(UNITS)
    for _key, box in placed:
        assert strip.contains(box) or (box.left >= strip.left and box.right <= strip.right)
        assert box.width >= 20 and box.height >= 20


def test_projects_no_game_tabs_buttons_and_quantity_field_fit(app):
    from game.presentation import ui

    screen = app.screens["projects"]
    screen.update(0)
    for key, button in screen.tab_buttons:
        font = app.fonts.get(button.font_size, bold=button.accent)
        assert (
            ui.ellipsize(button.label, font, button.available_label_width())
            == button.label
        ), key
        screen.select_tab(key)
        screen.update(0)
        assert screen.active_key == key
        assert screen.scroll == 0.0
        assert not screen.captures_text
        assert screen.recruit_quantity() == screen.quantity_rules.default
        app._draw()
    assert all(not button.enabled for button in screen._quantity_buttons())
    assert all(not button.enabled for button in screen.build_buttons.values())
    assert all(not button.enabled for button in screen.recruit_buttons.values())

    screen.select_tab("recruitment")
    screen.set_recruit_quantity(3)
    assert screen.recruit_quantity() == 3
    screen.update(0)
    app._draw()
    screen._reset_quantity()
    assert screen.recruit_quantity() == screen.quantity_rules.default
