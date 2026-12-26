# Subsystem: tests (page 1 of 2)
Pages: [KB_tests.md](KB_tests.md), [KB_tests_p2.md](KB_tests_p2.md)

## tests/conftest.py
- Doc: Общие фикстуры тестов: изолированные данные, headless pygame, помощники.
- Layer: testing
- Language: py
- Symbols:
  - `data_dir` (function, line 17) `def data_dir(tmp_path, monkeypatch)`
  - `app` (function, line 24) `def app(data_dir)`
  - `click` (function, line 31) `def click()`
  - `press` (function, line 45) `def press()`
  - `finish_story` (function, line 59) `def finish_story(click)`
  - `start_game` (function, line 74) `def start_game(app, finish_story)`
  - `_click` (function, line 32) `def _click(application, pos)`
  - `_press` (function, line 46) `def _press(application, key, unicode)`
  - `_finish` (function, line 62) `def _finish(application, max_clicks)`
  - `_start` (function, line 77) `def _start()`
- Depends on: `game/app.py`

## tests/test_ai.py
- Layer: testing
- Language: py
- Symbols:
  - `_action` (function, line 7) `def _action(state, key, action_key)`
  - `test_all_actions_are_evaluated_and_sorted_by_score` (function, line 11) `def test_all_actions_are_evaluated_and_sorted_by_score()`
  - `test_initial_neighbours_choose_expected_first_actions` (function, line 23) `def test_initial_neighbours_choose_expected_first_actions()`
  - `test_choice_is_deterministic` (function, line 33) `def test_choice_is_deterministic()`
  - `test_recruit_spends_money_and_adds_troops` (function, line 41) `def test_recruit_spends_money_and_adds_troops()`
  - `test_develop_raises_development_and_population` (function, line 54) `def test_develop_raises_development_and_population()`
  - `test_tax_and_fortify_change_stability` (function, line 70) `def test_tax_and_fortify_change_stability()`
  - `test_raid_is_locked_until_neighbour_has_enough_troops` (function, line 87) `def test_raid_is_locked_until_neighbour_has_enough_troops()`
  - `test_raid_can_be_chosen_and_hurts_the_player` (function, line 94) `def test_raid_can_be_chosen_and_hurts_the_player()`
  - `test_run_ai_turns_updates_every_neighbour_and_reports_events` (function, line 116) `def test_run_ai_turns_updates_every_neighbour_and_reports_events()`
  - `test_end_turn_includes_ai_events_in_reports_and_log` (function, line 127) `def test_end_turn_includes_ai_events_in_reports_and_log()`
- Depends on: `game/agents/ai.py`

## tests/test_app_flow.py
- Layer: testing
- Language: py
- Symbols:
  - `test_new_game_starts_with_intro_slides` (function, line 15) `def test_new_game_starts_with_intro_slides(app, finish_story)`
  - `test_escape_skips_intro_then_reports` (function, line 31) `def test_escape_skips_intro_then_reports(app, press)`
  - `test_story_ignores_hidden_navigation` (function, line 43) `def test_story_ignores_hidden_navigation(app, press)`
  - `test_full_turn_flow_map_council_decisions` (function, line 51) `def test_full_turn_flow_map_council_decisions(app, start_game, click, finish_story)`
  - `test_decisions_screen_button_applies_action` (function, line 76) `def test_decisions_screen_button_applies_action(app, start_game, click)`
  - `test_saves_screen_saves_and_loads_slot` (function, line 92) `def test_saves_screen_saves_and_loads_slot(app, data_dir, start_game, click)`
  - `test_menu_continue_loads_latest_save` (function, line 118) `def test_menu_continue_loads_latest_save(app, start_game, click)`
  - `test_pause_resume_and_menu` (function, line 134) `def test_pause_resume_and_menu(app, start_game, press, click)`
  - `test_fullscreen_toggle_is_persisted` (function, line 150) `def test_fullscreen_toggle_is_persisted(app)`
  - `test_hotkeys_and_metric_click_navigation` (function, line 163) `def test_hotkeys_and_metric_click_navigation(app, start_game, press, click)`
  - `test_laws_entry_is_in_topbar_next_to_resource_chips` (function, line 197) `def test_laws_entry_is_in_topbar_next_to_resource_chips(app, start_game, click)`
  - `test_diplomacy_screen_gift_action` (function, line 216) `def test_diplomacy_screen_gift_action(app, start_game, click)`
  - `test_strategy_screen_toggles_orders_and_target` (function, line 234) `def test_strategy_screen_toggles_orders_and_target(app, start_game, click)`
  - `test_magic_screen_selects_target_and_casts` (function, line 250) `def test_magic_screen_selects_target_and_casts(app, start_game, click)`
  - `test_magic_screen_scroll_reaches_last_spell` (function, line 268) `def test_magic_screen_scroll_reaches_last_spell(app, start_game)`
  - `test_world_map_selects_nation_and_opens_diplomacy` (function, line 285) `def test_world_map_selects_nation_and_opens_diplomacy(app, start_game, click)`
  - `test_nations_screen_renders_cards` (function, line 301) `def test_nations_screen_renders_cards(app, start_game)`
  - `test_all_screens_render_headless` (function, line 321) `def test_all_screens_render_headless(app, start_game)`
  - `test_council_fsm_answers_instantly_and_resets` (function, line 350) `def test_council_fsm_answers_instantly_and_resets(app, start_game)`
  - `test_council_chat_scroll_shows_full_last_message_and_reaches_first` (function, line 370) `def test_council_chat_scroll_shows_full_last_message_and_reaches_first(app, start_game, monkeypatch)`
  - `test_council_scrollbar_drag_scrolls_chat` (function, line 420) `def test_council_scrollbar_drag_scrolls_chat(app, start_game)`
  - `test_council_fsm_quick_buttons_change_scenario` (function, line 442) `def test_council_fsm_quick_buttons_change_scenario(app, start_game, click)`
  - `test_broken_save_is_reported_in_ui` (function, line 459) `def test_broken_save_is_reported_in_ui(app, data_dir, start_game, click)`
  - `test_load_slot_restores_a_fresh_state` (function, line 475) `def test_load_slot_restores_a_fresh_state(app, data_dir, start_game)`
  - `test_project_runs_on_pygame_ce` (function, line 492) `def test_project_runs_on_pygame_ce(app)`
  - `test_map_develop_button_respects_development_limit` (function, line 496) `def test_map_develop_button_respects_development_limit(app, start_game)`
  - `test_economy_screen_scrolls_overflowing_province_list` (function, line 512) `def test_economy_screen_scrolls_overflowing_province_list(app, start_game)`
  - `test_startup_applies_saved_fullscreen_setting` (function, line 550) `def test_startup_applies_saved_fullscreen_setting(data_dir)`
  - `test_all_screens_render_without_any_assets` (function, line 562) `def test_all_screens_render_without_any_assets(app, start_game, tmp_path, monkeypatch)`
  - `test_main_menu_keeps_only_the_imperial_coat` (function, line 598) `def test_main_menu_keeps_only_the_imperial_coat(app, monkeypatch)`
  - `test_scaled_display_uses_smooth_scaling` (function, line 615) `def test_scaled_display_uses_smooth_scaling(app)`
  - `spy` (function, line 604) `def spy(surface, name, rect)`
- Depends on: `game/__init__.py`, `game/app.py`, `game/core/settings.py`

## tests/test_army_screen.py
- Layer: testing
- Language: py
- Symbols:
  - `_assert_fits` (function, line 17) `def _assert_fits(app, button, where)`
  - `test_army_quantity_controls_initial_state_and_disabled_without_game` (function, line 24) `def test_army_quantity_controls_initial_state_and_disabled_without_game(app)`
  - `test_army_quantity_field_steps_clamps_blur_and_escape` (function, line 44) `def test_army_quantity_field_steps_clamps_blur_and_escape(app, start_game, click, press)`
  - `test_army_multiple_recruit_from_ui_scales_price_reason_and_units` (function, line 103) `def test_army_multiple_recruit_from_ui_scales_price_reason_and_units(app, start_game, click)`
  - `test_army_quantity_resets_on_enter_and_new_game` (function, line 161) `def test_army_quantity_resets_on_enter_and_new_game(app, start_game, click)`
  - `test_army_cost_text_still_matches_single_unit_by_default` (function, line 185) `def test_army_cost_text_still_matches_single_unit_by_default(app)`
  - `test_army_quantity_headless_render_with_focus_and_selected_count` (function, line 194) `def test_army_quantity_headless_render_with_focus_and_selected_count(app, start_game, click)`
  - `test_army_screen_texts_are_loaded_from_rules_json` (function, line 211) `def test_army_screen_texts_are_loaded_from_rules_json()`
  - `test_invalid_army_screen_config_falls_back_to_snapshot` (function, line 250) `def test_invalid_army_screen_config_falls_back_to_snapshot(tmp_path)`
- Depends on: `game/__init__.py`, `game/army/units.py`, `game/screens/realm/army.py`

## tests/test_assets.py
- Doc: Новые значки из ``assets/icons``: загрузка, кэш и фоллбек.
- Layer: testing
- Language: py
- Symbols:
  - `_all_icon_mappings` (function, line 11) `def _all_icon_mappings()`
  - `test_all_mapped_icons_exist_and_load` (function, line 28) `def test_all_mapped_icons_exist_and_load()`
  - `test_new_icon_roots_are_searched_and_prefixed_paths_work` (function, line 41) `def test_new_icon_roots_are_searched_and_prefixed_paths_work()`
  - `test_indexed_png_icons_are_scaled_safely` (function, line 65) `def test_indexed_png_icons_are_scaled_safely()`
  - `test_icon_cache_and_tinted_draw` (function, line 85) `def test_icon_cache_and_tinted_draw()`
  - `test_icon_fallback_without_assets` (function, line 111) `def test_icon_fallback_without_assets(tmp_path, monkeypatch)`
  - `test_every_nation_has_a_coat_and_unknown_keys_fall_back` (function, line 124) `def test_every_nation_has_a_coat_and_unknown_keys_fall_back()`
  - `test_empire_coat_card_keeps_proportions_and_frame` (function, line 159) `def test_empire_coat_card_keeps_proportions_and_frame()`
  - `test_coat_fallback_without_assets` (function, line 177) `def test_coat_fallback_without_assets(tmp_path, monkeypatch)`
  - `test_coat_from_config_and_key_discovery` (function, line 190) `def test_coat_from_config_and_key_discovery(tmp_path, monkeypatch)`
  - `test_asset_helpers_fall_back_for_new_content_keys` (function, line 224) `def test_asset_helpers_fall_back_for_new_content_keys()`
- Depends on: `game/__init__.py`

## tests/test_config_integration.py
- Layer: testing
- Language: py
- Symbols:
  - `_run` (function, line 33) `def _run(config_dir)`
  - `_snapshot` (function, line 47) `def _snapshot(config_dir)`
  - `test_missing_config_dir_uses_builtin_defaults` (function, line 53) `def test_missing_config_dir_uses_builtin_defaults(tmp_path)`
  - `test_json_overrides_are_applied_and_state_still_serializes` (function, line 64) `def test_json_overrides_are_applied_and_state_still_serializes(tmp_path)`
  - `test_invalid_json_falls_back_to_builtin_defaults` (function, line 93) `def test_invalid_json_falls_back_to_builtin_defaults(tmp_path)`
  - `test_semantically_invalid_config_falls_back_to_builtin_defaults` (function, line 102) `def test_semantically_invalid_config_falls_back_to_builtin_defaults(tmp_path)`
  - `test_non_finite_config_number_falls_back_to_builtin_defaults` (function, line 113) `def test_non_finite_config_number_falls_back_to_builtin_defaults(tmp_path)`
  - `test_shipped_configs_load_and_match_builtin_behavior` (function, line 126) `def test_shipped_configs_load_and_match_builtin_behavior()`
  - `test_broken_optional_configs_do_not_crash_import` (function, line 145) `def test_broken_optional_configs_do_not_crash_import(tmp_path)`

## tests/test_content.py
- Layer: testing
- Language: py
- Symbols:
  - `test_missing_file_returns_default_without_warnings` (function, line 11) `def test_missing_file_returns_default_without_warnings(tmp_path)`
  - `test_partial_json_is_merged_with_default` (function, line 18) `def test_partial_json_is_merged_with_default(tmp_path)`
  - `test_invalid_json_falls_back_and_records_warning` (function, line 28) `def test_invalid_json_falls_back_and_records_warning(tmp_path)`
  - `test_non_object_json_falls_back` (function, line 37) `def test_non_object_json_falls_back(tmp_path)`
  - `test_config_dir_can_be_overridden` (function, line 45) `def test_config_dir_can_be_overridden(monkeypatch, tmp_path)`
  - `test_load_validated_warns_and_returns_parsed_fallback` (function, line 50) `def test_load_validated_warns_and_returns_parsed_fallback(tmp_path)`
  - `test_config_loader_keeps_warnings_separate` (function, line 68) `def test_config_loader_keeps_warnings_separate(tmp_path)`
  - `test_config_loader_directory_override_is_per_call` (function, line 81) `def test_config_loader_directory_override_is_per_call(tmp_path)`
  - `test_render_keeps_unknown_placeholders` (function, line 91) `def test_render_keeps_unknown_placeholders()`
  - `test_shipped_configs_are_valid_json` (function, line 97) `def test_shipped_configs_are_valid_json()`
  - `test_default_snapshots_are_valid_and_synced_with_configs` (function, line 127) `def test_default_snapshots_are_valid_and_synced_with_configs()`
  - `test_load_packaged_returns_snapshot` (function, line 148) `def test_load_packaged_returns_snapshot()`
  - `test_load_shipped_merges_partial_config_over_snapshot` (function, line 153) `def test_load_shipped_merges_partial_config_over_snapshot(monkeypatch, tmp_path)`
  - `test_load_shipped_invalid_config_falls_back_to_snapshot` (function, line 173) `def test_load_shipped_invalid_config_falls_back_to_snapshot(monkeypatch, tmp_path)`
  - `test_load_shipped_without_config_uses_snapshot` (function, line 191) `def test_load_shipped_without_config_uses_snapshot(monkeypatch, tmp_path)`
  - `test_shipped_configs_are_objects` (function, line 197) `def test_shipped_configs_are_objects(name)`
  - `parser` (function, line 56) `def parser(data)`
  - `parser` (function, line 162) `def parser(data)`
  - `parser` (function, line 181) `def parser(data)`
- Depends on: `game/__init__.py`

## tests/test_data_driven.py
- Doc: Сквозные проверки: новый контент добавляется только правкой JSON.
- Layer: testing
- Language: py
- Symbols:
  - `_load` (function, line 183) `def _load(path)`
  - `_save` (function, line 187) `def _save(path, data)`
  - `_prepare_content_dir` (function, line 191) `def _prepare_content_dir(tmp_path)`
  - `test_new_content_from_json_works_without_python_changes` (function, line 439) `def test_new_content_from_json_works_without_python_changes(tmp_path)`
  - `test_new_and_changed_screens_keep_texts_in_json` (function, line 481) `def test_new_and_changed_screens_keep_texts_in_json()`

## tests/test_decisions.py
- Layer: testing
- Language: py
- Symbols:
  - `_by_key` (function, line 16) `def _by_key(state, key)`
  - `test_decisions_cover_all_categories_and_have_unique_keys` (function, line 20) `def test_decisions_cover_all_categories_and_have_unique_keys()`
  - `test_execute_tax_decision_changes_rate_and_logs` (function, line 33) `def test_execute_tax_decision_changes_rate_and_logs()`
  - `test_execute_develop_spends_money` (function, line 45) `def test_execute_develop_spends_money()`
  - `test_develop_decision_is_disabled_while_building_and_ready_after` (function, line 62) `def test_develop_decision_is_disabled_while_building_and_ready_after()`
  - `test_empty_treasury_disables_expensive_decisions` (function, line 79) `def test_empty_treasury_disables_expensive_decisions()`
  - `test_execute_spell_marks_it_used` (function, line 90) `def test_execute_spell_marks_it_used()`
  - `test_tax_decisions_respect_bounds` (function, line 103) `def test_tax_decisions_respect_bounds()`
  - `test_unknown_action_is_rejected` (function, line 116) `def test_unknown_action_is_rejected()`
  - `test_expanded_decrees_have_unique_icons_and_prices` (function, line 124) `def test_expanded_decrees_have_unique_icons_and_prices()`
  - `test_new_decrees_apply_manpower_money_mana_and_sabotage` (function, line 133) `def test_new_decrees_apply_manpower_money_mana_and_sabotage()`
  - `test_all_decrees_execute_and_render_messages` (function, line 167) `def test_all_decrees_execute_and_render_messages()`
- Depends on: `game/__init__.py`

## tests/test_demography.py
- Layer: testing
- Language: py
- Symbols:
  - `test_demography_config_covers_age_sex_quality_and_education` (function, line 24) `def test_demography_config_covers_age_sex_quality_and_education()`
  - `test_initial_demography_matches_population_and_age_sex_groups` (function, line 57) `def test_initial_demography_matches_population_and_age_sex_groups()`
  - `test_initial_natural_growth_matches_rates_and_is_positive` (function, line 80) `def test_initial_natural_growth_matches_rates_and_is_positive()`
  - `test_natural_growth_recomputes_without_turn_when_funding_changes` (function, line 97) `def test_natural_growth_recomputes_without_turn_when_funding_changes()`
  - `test_zero_population_has_zero_natural_growth` (function, line 134) `def test_zero_population_has_zero_natural_growth()`
  - `test_demography_tick_reports_births_deaths_and_updates_manpower` (function, line 144) `def test_demography_tick_reports_births_deaths_and_updates_manpower()`
  - `test_funding_changes_demography_and_education_metrics` (function, line 159) `def test_funding_changes_demography_and_education_metrics()`
  - `test_demography_save_roundtrip_and_legacy_migration` (function, line 184) `def test_demography_save_roundtrip_and_legacy_migration()`
  - `test_composition_shares_validate_cycle_and_quota` (function, line 205) `def test_composition_shares_validate_cycle_and_quota()`
  - `test_recruits_and_formations_carry_sex_age_and_qualities` (function, line 228) `def test_recruits_and_formations_carry_sex_age_and_qualities()`
  - `test_institution_stats_show_demography_education_and_sport` (function, line 287) `def test_institution_stats_show_demography_education_and_sport()`
  - `test_military_screen_composition_controls_change_proportions` (function, line 323) `def test_military_screen_composition_controls_change_proportions(app, start_game)`
  - `test_military_composition_step_field_changes_shares` (function, line 344) `def test_military_composition_step_field_changes_shares(app, start_game, click, press)`
  - `test_military_composition_controls_disabled_for_composite_types` (function, line 376) `def test_military_composition_controls_disabled_for_composite_types(app, start_game)`
  - `test_demography_screen_opens_from_manpower_chip_and_closes` (function, line 393) `def test_demography_screen_opens_from_manpower_chip_and_closes(app, start_game, click, press)`
  - `test_education_funding_and_development_drive_demography_without_turn` (function, line 423) `def test_education_funding_and_development_drive_demography_without_turn()`
  - `test_completed_projects_boost_births_reduce_deaths_and_raise_literacy` (function, line 456) `def test_completed_projects_boost_births_reduce_deaths_and_raise_literacy()`
  - `test_demography_effect_text_and_bounds_for_new_project_effects` (function, line 488) `def test_demography_effect_text_and_bounds_for_new_project_effects()`
  - `test_literacy_categories_are_deterministic_and_follow_conditions` (function, line 521) `def test_literacy_categories_are_deterministic_and_follow_conditions()`
  - `test_literacy_levels_are_saved_and_migrate_legacy_demography` (function, line 577) `def test_literacy_levels_are_saved_and_migrate_legacy_demography()`
  - `test_education_institution_shows_literacy_categories` (function, line 605) `def test_education_institution_shows_literacy_categories()`
  - `test_demography_service_config_and_initial_stats` (function, line 623) `def test_demography_service_config_and_initial_stats()`
  - `test_eugenic_and_risky_laws_change_disabled_unfit_and_service` (function, line 672) `def test_eugenic_and_risky_laws_change_disabled_unfit_and_service()`
  - `test_law_effects_on_rates_literacy_development_and_life_quality` (function, line 716) `def test_law_effects_on_rates_literacy_development_and_life_quality()`
  - `test_service_stats_are_saved_validated_and_migrate_legacy_saves` (function, line 769) `def test_service_stats_are_saved_validated_and_migrate_legacy_saves()`
- Depends on: `game/__init__.py`, `game/politics/laws/__init__.py`

## tests/test_diplomacy.py
- Layer: testing
- Language: py
- Symbols:
  - `_action` (function, line 15) `def _action(state, key, action_key)`
  - `test_diplomacy_actions_are_available_for_each_neighbour` (function, line 19) `def test_diplomacy_actions_are_available_for_each_neighbour()`
  - `test_gift_spends_money_and_improves_relation` (function, line 33) `def test_gift_spends_money_and_improves_relation()`
  - `test_trade_pact_is_one_time_and_pays_each_turn` (function, line 48) `def test_trade_pact_is_one_time_and_pays_each_turn()`
  - `test_truce_blocks_raids_and_expires` (function, line 70) `def test_truce_blocks_raids_and_expires()`
  - `test_tribute_requires_army_and_costs_relation` (function, line 88) `def test_tribute_requires_army_and_costs_relation()`
  - `test_unaffordable_actions_are_blocked` (function, line 107) `def test_unaffordable_actions_are_blocked()`
  - `test_broken_diplomacy_requests_are_rejected` (function, line 116) `def test_broken_diplomacy_requests_are_rejected()`

## tests/test_fsm.py
- Doc: FSM-советник: сценарии из JSON, переходы, условия и контекст державы.
- Layer: testing
- Language: py
- Symbols:
  - `test_catalog_starts_at_root_and_has_scenarios` (function, line 12) `def test_catalog_starts_at_root_and_has_scenarios()`
  - `test_every_state_and_transition_resolves` (function, line 27) `def test_every_state_and_transition_resolves()`
  - `test_keyword_starts_scenario_and_condition_changes_reply` (function, line 43) `def test_keyword_starts_scenario_and_condition_changes_reply()`
  - `test_unknown_question_returns_fallback_and_keeps_state` (function, line 67) `def test_unknown_question_returns_fallback_and_keeps_state()`
  - `test_options_offer_scenarios_and_global_return` (function, line 79) `def test_options_offer_scenarios_and_global_return()`
  - `test_choose_applies_transition_and_reset_restores_greeting` (function, line 91) `def test_choose_applies_transition_and_reset_restores_greeting()`
  - `test_context_reflects_current_state` (function, line 109) `def test_context_reflects_current_state()`
  - `test_custom_scenario_from_json_works_without_code_changes` (function, line 129) `def test_custom_scenario_from_json_works_without_code_changes(tmp_path)`
  - `test_invalid_council_json_falls_back_to_snapshot` (function, line 163) `def test_invalid_council_json_falls_back_to_snapshot(tmp_path)`
- Depends on: `game/__init__.py`

## tests/test_inflation.py
- Doc: _completed_state: Партия с ``count`` завершёнными дружественными проектами (0.01 каждый).
- Layer: testing
- Language: py
- Symbols:
  - `_completed_state` (function, line 18) `def _completed_state(count)`
  - `test_inflation_is_zero_on_start_and_multiplier_is_one` (function, line 35) `def test_inflation_is_zero_on_start_and_multiplier_is_one()`
  - `test_gold_excess_drives_inflation_proportionally_to_step` (function, line 56) `def test_gold_excess_drives_inflation_proportionally_to_step()`
  - `test_manpower_excess_drives_inflation_and_formula_is_additive` (function, line 74) `def test_manpower_excess_drives_inflation_and_formula_is_additive()`
  - `test_inflation_is_capped_and_negative_pressure_is_ignored` (function, line 92) `def test_inflation_is_capped_and_negative_pressure_is_ignored()`
  - `test_completed_projects_raise_price_block_and_charge_exact_amount` (function, line 107) `def test_completed_projects_raise_price_block_and_charge_exact_amount()`
  - `test_recruit_uses_inflated_price_for_block_and_charge` (function, line 133) `def test_recruit_uses_inflated_price_for_block_and_charge()`
  - `test_development_uses_inflated_price_for_block_and_charge` (function, line 156) `def test_development_uses_inflated_price_for_block_and_charge()`
  - `test_academy_and_formation_use_inflated_price_for_block_and_charge` (function, line 178) `def test_academy_and_formation_use_inflated_price_for_block_and_charge()`
  - `test_project_parser_validates_inflation_section` (function, line 221) `def test_project_parser_validates_inflation_section()`
- Depends on: `game/__init__.py`, `game/army/units.py`

## tests/test_institutions.py
- Doc: Ключевые ведомства Империи: JSON-справочник, вкладки и прокрутка.
- Layer: testing
- Language: py
- Symbols:
  - `_all_rendered_strings` (function, line 19) `def _all_rendered_strings(state)`
  - `test_catalog_has_required_tabs_groups_and_cards` (function, line 51) `def test_catalog_has_required_tabs_groups_and_cards()`
  - `test_all_institution_icons_exist_and_load` (function, line 113) `def test_all_institution_icons_exist_and_load()`
  - `test_templates_render_with_state_and_leave_no_placeholders` (function, line 132) `def test_templates_render_with_state_and_leave_no_placeholders()`
  - `test_custom_tab_and_card_from_json_load_without_code_changes` (function, line 162) `def test_custom_tab_and_card_from_json_load_without_code_changes()`
  - `test_invalid_institutions_json_falls_back_to_snapshot` (function, line 207) `def test_invalid_institutions_json_falls_back_to_snapshot(tmp_path)`
  - `test_duplicate_tabs_and_cards_are_rejected` (function, line 225) `def test_duplicate_tabs_and_cards_are_rejected()`
  - `test_screen_switches_tabs_by_click_and_renders` (function, line 246) `def test_screen_switches_tabs_by_click_and_renders(app, start_game, click)`
  - `test_screen_scrolls_government_cards_to_the_last_row` (function, line 273) `def test_screen_scrolls_government_cards_to_the_last_row(app, start_game)`
  - `test_screen_mouse_wheel_scrolls_government_tab` (function, line 293) `def test_screen_mouse_wheel_scrolls_government_tab(app, start_game, monkeypatch)`
  - `test_screen_drag_scrollbar_reaches_bottom` (function, line 318) `def test_screen_drag_scrollbar_reaches_bottom(app, start_game)`
  - `test_screen_renders_without_state` (function, line 336) `def test_screen_renders_without_state(app)`
  - `test_institution_descriptions_and_summaries_fit_without_truncation` (function, line 343) `def test_institution_descriptions_and_summaries_fit_without_truncation(app, start_game, monkeypatch)`
  - `test_tab_button_labels_fit_without_ellipsis` (function, line 385) `def test_tab_button_labels_fit_without_ellipsis(app, start_game)`
  - `wrapper` (function, line 352) `def wrapper(surface, text, fonts, color, rect)`
- Depends on: `game/__init__.py`, `game/core/content.py`

## tests/test_laws.py
- Layer: testing
- Language: py
- Symbols:
  - `_parse` (function, line 32) `def _parse(data)`
  - `test_catalog_sections_laws_initial_and_icons` (function, line 36) `def test_catalog_sections_laws_initial_and_icons()`
  - `test_laws_json_is_pretty_printed_and_synced_with_snapshot` (function, line 202) `def test_laws_json_is_pretty_printed_and_synced_with_snapshot()`
  - `test_parser_rejects_unknown_invalid_and_unpaid_content` (function, line 214) `def test_parser_rejects_unknown_invalid_and_unpaid_content()`
  - `test_effect_model_fields_ranges_modes_and_one_time_only_law` (function, line 443) `def test_effect_model_fields_ranges_modes_and_one_time_only_law()`
  - `test_initial_state_serialization_and_old_saves` (function, line 612) `def test_initial_state_serialization_and_old_saves()`
  - `test_strict_state_parsers_and_save_validation` (function, line 687) `def test_strict_state_parsers_and_save_validation()`
  - `test_propose_and_repeal_validation_costs_and_messages` (function, line 815) `def test_propose_and_repeal_validation_costs_and_messages()`
  - `test_review_law_bills_enacts_rejects_and_repeals` (function, line 918) `def test_review_law_bills_enacts_rejects_and_repeals()`
  - `test_end_turn_reviews_due_law_bills` (function, line 991) `def test_end_turn_reviews_due_law_bills()`
  - `test_law_effects_on_economy_mana_demography_and_army` (function, line 1007) `def test_law_effects_on_economy_mana_demography_and_army()`
  - `_button` (function, line 1098) `def _button(app, screen, key)`
  - `test_laws_screen_sections_modes_scroll_and_actions` (function, line 1103) `def test_laws_screen_sections_modes_scroll_and_actions(app, start_game)`
  - `test_laws_screen_without_game_disables_buttons_and_draws` (function, line 1364) `def test_laws_screen_without_game_disables_buttons_and_draws(app)`
  - `test_demographic_rule_effects_are_validated_summed_and_applied` (function, line 1384) `def test_demographic_rule_effects_are_validated_summed_and_applied()`
  - `_accepted_law_bill` (function, line 1436) `def _accepted_law_bill(law_key, kind)`
  - `test_law_one_time_effects_on_enact_and_repeal` (function, line 1453) `def test_law_one_time_effects_on_enact_and_repeal()`
  - `test_law_strength_progress_in_end_turn_and_saves` (function, line 1551) `def test_law_strength_progress_in_end_turn_and_saves()`
  - `test_law_bill_relations_block_reject_and_complement` (function, line 1625) `def test_law_bill_relations_block_reject_and_complement()`
  - `test_law_compatibility_checked_on_load_and_migration` (function, line 1746) `def test_law_compatibility_checked_on_load_and_migration()`
  - `test_law_effects_on_ministries_treasury_and_inflation` (function, line 1782) `def test_law_effects_on_ministries_treasury_and_inflation()`
- Depends on: `game/__init__.py`, `game/army/__init__.py`, `game/core/content.py`, `game/politics/__init__.py`, `game/politics/actions.py`, `game/politics/laws/__init__.py`, `game/screens/politics/laws/__init__.py`

## tests/test_magic.py
- Layer: testing
- Language: py
- Symbols:
  - `test_all_four_categories_are_present_and_ordered` (function, line 24) `def test_all_four_categories_are_present_and_ordered()`
  - `test_spell_texts_are_built_from_config` (function, line 33) `def test_spell_texts_are_built_from_config()`
  - `test_new_spell_is_added_through_json_only` (function, line 53) `def test_new_spell_is_added_through_json_only()`
  - `_broken` (function, line 75) `def _broken(mutator)`
  - `test_parser_rejects_broken_spell_definitions` (function, line 128) `def test_parser_rejects_broken_spell_definitions(mutator, message)`
  - `test_living_mana_ritual_resists_sorcery_instead_of_adding_mana` (function, line 133) `def test_living_mana_ritual_resists_sorcery_instead_of_adding_mana()`
  - `test_spell_target_changes_only_to_known_foreign_nation` (function, line 142) `def test_spell_target_changes_only_to_known_foreign_nation()`
  - `test_expanded_spells_fill_all_four_categories` (function, line 154) `def test_expanded_spells_fill_all_four_categories()`
  - `test_new_prayers_and_rituals_apply_combined_modifiers` (function, line 163) `def test_new_prayers_and_rituals_apply_combined_modifiers()`
  - `test_new_curses_and_sorceries_apply_effects` (function, line 197) `def test_new_curses_and_sorceries_apply_effects()`
  - `test_every_spell_casts_and_renders_its_message` (function, line 224) `def test_every_spell_casts_and_renders_its_message()`
- Depends on: `game/campaign/spells.py`

## tests/test_map_audit.py
- Layer: testing
- Language: py
- Symbols:
  - `test_map_issue_string_format` (function, line 12) `def test_map_issue_string_format()`
  - `test_clean_map_audit_has_no_errors_or_warnings` (function, line 17) `def test_clean_map_audit_has_no_errors_or_warnings()`
  - `test_audit_reports_missing_extra_regions_and_capitals` (function, line 23) `def test_audit_reports_missing_extra_regions_and_capitals(monkeypatch)`
  - `test_audit_reports_config_and_point_problems` (function, line 48) `def test_audit_reports_config_and_point_problems(tmp_path, monkeypatch)`
  - `test_audit_reports_settlement_spacing` (function, line 75) `def test_audit_reports_settlement_spacing(monkeypatch)`
  - `test_map_audit_main_prints_report_and_returns_exit_code` (function, line 93) `def test_map_audit_main_prints_report_and_returns_exit_code(monkeypatch, capsys)`
- Depends on: `game/mapping/__init__.py`, `game/mapping/audit.py`

## tests/test_map_features.py
- Layer: testing
- Language: py
- Symbols:
  - `test_camera_zoom_at_keeps_anchor_stable_and_clamps` (function, line 14) `def test_camera_zoom_at_keeps_anchor_stable_and_clamps()`
  - `test_lod_has_four_tiers_and_zoom_thresholds` (function, line 40) `def test_lod_has_four_tiers_and_zoom_thresholds()`
  - `test_camera_reaches_deep_zoom_and_shows_many_settlements` (function, line 64) `def test_camera_reaches_deep_zoom_and_shows_many_settlements()`
  - `test_province_tier_config_is_synced_and_legacy_save_gets_default` (function, line 86) `def test_province_tier_config_is_synced_and_legacy_save_gets_default()`
  - `test_jagged_border_is_deterministic_polyline` (function, line 106) `def test_jagged_border_is_deterministic_polyline()`
  - `test_map_screen_zoom_pan_reset_and_lod_plates` (function, line 118) `def test_map_screen_zoom_pan_reset_and_lod_plates(app, start_game)`
  - `test_map_screen_hidden_province_still_selectable_at_low_zoom` (function, line 150) `def test_map_screen_hidden_province_still_selectable_at_low_zoom(app, start_game, click)`
  - `test_map_screen_mousewheel_and_drag_camera` (function, line 173) `def test_map_screen_mousewheel_and_drag_camera(app, start_game)`
  - `test_world_screen_zoom_pan_does_not_break_selection` (function, line 216) `def test_world_screen_zoom_pan_does_not_break_selection(app, start_game, click)`
  - `test_map_screen_deep_zoom_layout_has_no_overlaps` (function, line 233) `def test_map_screen_deep_zoom_layout_has_no_overlaps(app, start_game)`
  - `test_fog_of_war_model_is_partial_and_serialized` (function, line 255) `def test_fog_of_war_model_is_partial_and_serialized()`
  - `test_draw_fog_does_not_hide_settlements_or_crash` (function, line 278) `def test_draw_fog_does_not_hide_settlements_or_crash(app, start_game)`
  - `test_canon_ildoa_and_rome_lie_in_italy` (function, line 304) `def test_canon_ildoa_and_rome_lie_in_italy()`
  - `test_canon_border_separates_player_and_raven` (function, line 344) `def test_canon_border_separates_player_and_raven()`
  - `test_canon_neighbor_regions_share_border_vertices` (function, line 389) `def test_canon_neighbor_regions_share_border_vertices()`
  - `test_backdrop_is_reference_map_and_matches_canvas` (function, line 426) `def test_backdrop_is_reference_map_and_matches_canvas()`
  - `test_removed_powers_are_absent_from_map_and_settlements` (function, line 448) `def test_removed_powers_are_absent_from_map_and_settlements()`
- Depends on: `game/__init__.py`, `game/world/mapdata.py`, `game/world/settlements.py`

## tests/test_military.py
- Doc: Военная система: округа, конструктор 13 типов, академии, RPS и бои.
- Layer: testing
- Language: py
- Symbols:
  - `_next_id` (function, line 17) `def _next_id(state)`
  - `_unit` (function, line 21) `def _unit(state, unit_key, district)`
  - `_formation` (function, line 46) `def _formation(state, formation_type, district)`
  - `_empty_state` (function, line 77) `def _empty_state()`
  - `_squad_state` (function, line 85) `def _squad_state()`
  - `test_military_catalog_has_thirteen_paid_types_and_three_academies` (function, line 104) `def test_military_catalog_has_thirteen_paid_types_and_three_academies()`
  - `test_unit_rps_fields_are_complete_and_valid` (function, line 139) `def test_unit_rps_fields_are_complete_and_valid()`
  - `test_rps_multipliers_use_advantage_weakness_and_neutral` (function, line 157) `def test_rps_multipliers_use_advantage_weakness_and_neutral()`
  - `test_parser_rejects_free_formations_and_academies` (function, line 181) `def test_parser_rejects_free_formations_and_academies()`
  - `test_new_military_content_parses_from_json_only` (function, line 195) `def test_new_military_content_parses_from_json_only()`
  - `test_initial_state_seeds_districts_formations_and_keeps_economy` (function, line 235) `def test_initial_state_seeds_districts_formations_and_keeps_economy()`
  - `test_placement_invariants_and_recruitment` (function, line 275) `def test_placement_invariants_and_recruitment()`
  - `test_modifiers_by_age_battles_and_academy` (function, line 334) `def test_modifiers_by_age_battles_and_academy()`
  - `test_squad_status_nco_ratio_and_composite_statuses` (function, line 371) `def test_squad_status_nco_ratio_and_composite_statuses()`
  - `test_constructor_creates_all_thirteen_types_and_charges_prices` (function, line 444) `def test_constructor_creates_all_thirteen_types_and_charges_prices()`
  - `test_constructor_strict_validation_and_disband` (function, line 531) `def test_constructor_strict_validation_and_disband()`
  - `test_redeployment_moves_root_formation_for_a_fee` (function, line 599) `def test_redeployment_moves_root_formation_for_a_fee()`
  - `test_academies_open_pay_maintain_graduate_and_assign` (function, line 645) `def test_academies_open_pay_maintain_graduate_and_assign()`
  - `test_battle_invariants_and_capture` (function, line 726) `def test_battle_invariants_and_capture()`
  - `test_single_unit_winner_keeps_one_soldier_and_occupies_district` (function, line 823) `def test_single_unit_winner_keeps_one_soldier_and_occupies_district()`
  - `test_defeat_keeps_district_and_inflicts_casualties` (function, line 865) `def test_defeat_keeps_district_and_inflicts_casualties()`
  - `test_save_roundtrip_legacy_migration_and_validation` (function, line 912) `def test_save_roundtrip_legacy_migration_and_validation()`
  - `test_military_screen_constructor_academies_and_attack` (function, line 956) `def test_military_screen_constructor_academies_and_attack(app, start_game, click)`
  - `test_map_screen_shows_military_districts_and_formations` (function, line 1067) `def test_map_screen_shows_military_districts_and_formations(app, start_game)`
  - `test_military_screen_handles_missing_game_state` (function, line 1093) `def test_military_screen_handles_missing_game_state(app)`
  - `test_readiness_config_and_unit_transitions` (function, line 1106) `def test_readiness_config_and_unit_transitions()`
  - `test_readiness_distribution_is_deterministic_saved_and_migrated` (function, line 1152) `def test_readiness_distribution_is_deterministic_saved_and_migrated()`
  - `instance` (function, line 335) `def instance(age, battles, academy)`
- Depends on: `game/__init__.py`, `game/army/units.py`

## tests/test_ministries.py
- Layer: testing
- Language: py
- Symbols:
  - `_funding_levels` (function, line 17) `def _funding_levels(state, level)`
  - `_decision` (function, line 23) `def _decision(state, key)`
  - `test_every_institution_is_fundable_and_has_paid_content` (function, line 29) `def test_every_institution_is_fundable_and_has_paid_content()`
  - `test_funding_rules_and_card_parser_reject_free_or_empty_data` (function, line 52) `def test_funding_rules_and_card_parser_reject_free_or_empty_data()`
  - `test_card_rendered_adds_funding_and_effect_facts` (function, line 73) `def test_card_rendered_adds_funding_and_effect_facts()`
  - `test_funding_decisions_increase_and_decrease_level_for_a_fee` (function, line 93) `def test_funding_decisions_increase_and_decrease_level_for_a_fee()`
  - `test_funding_decisions_stop_at_bounds_and_recheck_affordability` (function, line 118) `def test_funding_decisions_stop_at_bounds_and_recheck_affordability()`
  - `test_funding_decisions_require_money_and_are_disabled_when_poor` (function, line 149) `def test_funding_decisions_require_money_and_are_disabled_when_poor()`
  - `test_end_turn_charges_ministry_upkeep_every_turn_and_reports_it` (function, line 162) `def test_end_turn_charges_ministry_upkeep_every_turn_and_reports_it()`
  - `test_ministries_affect_army_mana_and_expenses_from_json_rules` (function, line 183) `def test_ministries_affect_army_mana_and_expenses_from_json_rules()`
  - `test_expense_reduction_is_capped_by_json_rule` (function, line 222) `def test_expense_reduction_is_capped_by_json_rule(monkeypatch)`
  - `test_funding_roundtrip_legacy_defaults_and_validation` (function, line 237) `def test_funding_roundtrip_legacy_defaults_and_validation()`
  - `test_ensure_funding_clamps_values_and_drops_unknown_keys` (function, line 264) `def test_ensure_funding_clamps_values_and_drops_unknown_keys()`
  - `test_institutions_screen_has_direct_funding_buttons` (function, line 278) `def test_institutions_screen_has_direct_funding_buttons(app, start_game, click)`
  - `test_institutions_funding_buttons_respect_bounds_and_empty_treasury` (function, line 327) `def test_institutions_funding_buttons_respect_bounds_and_empty_treasury(app, start_game, click)`
  - `test_funding_screen_step_field_allows_multi_level_change` (function, line 364) `def test_funding_screen_step_field_allows_multi_level_change(app, start_game, click, press)`
- Depends on: `game/__init__.py`

## tests/test_nations.py
- Layer: testing
- Language: py
- Symbols:
  - `test_registry_has_player_and_seven_foreign_powers` (function, line 15) `def test_registry_has_player_and_seven_foreign_powers()`
  - `test_every_nation_has_placeholder_identity` (function, line 40) `def test_every_nation_has_placeholder_identity()`
  - `test_every_province_belongs_to_a_known_nation` (function, line 53) `def test_every_province_belongs_to_a_known_nation()`
  - `test_all_foreign_nations_own_at_least_one_province` (function, line 59) `def test_all_foreign_nations_own_at_least_one_province()`
  - `test_legacy_owner_names_are_normalized` (function, line 65) `def test_legacy_owner_names_are_normalized()`
  - `test_relation_labels_cover_the_scale` (function, line 74) `def test_relation_labels_cover_the_scale()`
  - `test_nation_helpers_aggregate_provinces` (function, line 82) `def test_nation_helpers_aggregate_provinces()`
  - `test_nation_populations_match_1923_europe_with_lore_adjustments` (function, line 92) `def test_nation_populations_match_1923_europe_with_lore_adjustments()`
  - `test_foreign_nations_are_serialized_with_state` (function, line 120) `def test_foreign_nations_are_serialized_with_state()`
  - `test_legacy_foreign_nation_gets_diplomacy_defaults` (function, line 142) `def test_legacy_foreign_nation_gets_diplomacy_defaults()`
  - `test_legacy_payload_gets_new_nations_and_provinces` (function, line 157) `def test_legacy_payload_gets_new_nations_and_provinces()`
  - `test_broken_nation_payload_is_rejected` (function, line 183) `def test_broken_nation_payload_is_rejected()`
  - `test_removed_powers_and_provinces_are_absent` (function, line 210) `def test_removed_powers_and_provinces_are_absent()`

## tests/test_package_layout.py
- Doc: Структура пакетов ``game`` и совместимость старых путей импорта.
- Layer: testing
- Language: py
- Symbols:
  - `test_every_game_package_has_at_most_five_python_modules` (function, line 62) `def test_every_game_package_has_at_most_five_python_modules()`
  - `test_every_game_module_is_at_most_one_thousand_lines` (function, line 82) `def test_every_game_module_is_at_most_one_thousand_lines()`
  - `test_legacy_import_paths_are_lazy_aliases_of_canonical_modules` (function, line 93) `def test_legacy_import_paths_are_lazy_aliases_of_canonical_modules()`
  - `test_plain_import_game_does_not_eagerly_import_pygame` (function, line 113) `def test_plain_import_game_does_not_eagerly_import_pygame()`
- Depends on: `game/app.py`, `game/map_audit.py`

## tests/test_paid_content.py
- Layer: testing
- Language: py
- Symbols:
  - `test_every_unit_spell_and_order_is_paid_and_has_an_icon` (function, line 25) `def test_every_unit_spell_and_order_is_paid_and_has_an_icon()`
  - `test_every_config_icon_reference_loads` (function, line 50) `def test_every_config_icon_reference_loads()`
  - `test_parsers_reject_free_content` (function, line 85) `def test_parsers_reject_free_content()`
  - `test_strategy_order_charges_refunds_and_checks_funds` (function, line 120) `def test_strategy_order_charges_refunds_and_checks_funds()`
  - `test_every_decision_shows_a_price_and_tax_spends_money` (function, line 148) `def test_every_decision_shows_a_price_and_tax_spends_money()`
  - `test_purchase_decree_spends_money_and_applies_effect` (function, line 161) `def test_purchase_decree_spends_money_and_applies_effect()`
  - `test_empty_resources_disable_all_paid_decisions` (function, line 190) `def test_empty_resources_disable_all_paid_decisions()`
  - `test_every_project_is_paid_and_uses_unique_free_icons` (function, line 199) `def test_every_project_is_paid_and_uses_unique_free_icons()`
  - `test_config_icon_repetition_limits` (function, line 219) `def test_config_icon_repetition_limits()`
  - `test_expanded_content_uses_unique_icons_within_each_section` (function, line 259) `def test_expanded_content_uses_unique_icons_within_each_section()`
  - `walk` (function, line 57) `def walk(value)`
  - `walk` (function, line 224) `def walk(value, counter)`
- Depends on: `game/__init__.py`, `game/army/units.py`, `game/campaign/spells.py`

## tests/test_politics.py
- Doc: Политические действия и каталог политики: JSON, режимы, суд и контекст.
- Layer: testing
- Language: py
- Symbols:
  - `_data` (function, line 22) `def _data()`
  - `_action` (function, line 26) `def _action(data, key)`
  - `test_catalog_parses_actions_support_court_and_texts` (function, line 30) `def test_catalog_parses_actions_support_court_and_texts()`
  - `test_every_action_is_paid_and_catalog_icons_load` (function, line 74) `def test_every_action_is_paid_and_catalog_icons_load()`
  - `test_actions_for_mode_returns_law_only_decree_only_and_mixed` (function, line 95) `def test_actions_for_mode_returns_law_only_decree_only_and_mixed()`
  - `test_build_context_supplies_all_state_hint_values` (function, line 122) `def test_build_context_supplies_all_state_hint_values()`
  - `test_duplicate_actions_and_order_mismatch_are_rejected` (function, line 138) `def test_duplicate_actions_and_order_mismatch_are_rejected()`
  - `test_invalid_action_modes_are_rejected` (function, line 164) `def test_invalid_action_modes_are_rejected(modes)`
  - `test_action_mode_flags_must_match_modes` (function, line 171) `def test_action_mode_flags_must_match_modes()`
  - `test_action_costs_must_be_paid_integers` (function, line 197) `def test_action_costs_must_be_paid_integers(money_cost, mana_cost)`
  - `test_unconstitutional_risk_and_court_delays_are_validated` (function, line 206) `def test_unconstitutional_risk_and_court_delays_are_validated()`
  - `test_action_icons_must_be_unique_and_non_empty` (function, line 240) `def test_action_icons_must_be_unique_and_non_empty()`
  - `test_action_effects_and_fields_are_validated` (function, line 259) `def test_action_effects_and_fields_are_validated()`
  - `test_support_scales_describe_categories_institutions_and_formats` (function, line 295) `def test_support_scales_describe_categories_institutions_and_formats()`
  - `test_support_scales_validation_rejects_broken_weights_and_bounds` (function, line 361) `def test_support_scales_validation_rejects_broken_weights_and_bounds()`
  - `test_recalculation_lists_must_match_elected_institutions` (function, line 393) `def test_recalculation_lists_must_match_elected_institutions()`
  - `test_support_and_court_sections_are_validated` (function, line 418) `def test_support_and_court_sections_are_validated()`
  - `test_missing_and_unknown_top_level_sections_are_rejected` (function, line 455) `def test_missing_and_unknown_top_level_sections_are_rejected()`
  - `test_icon_repetition_limits_are_enforced_by_parser` (function, line 467) `def test_icon_repetition_limits_are_enforced_by_parser()`
  - `test_missing_politics_config_uses_packaged_snapshot` (function, line 485) `def test_missing_politics_config_uses_packaged_snapshot(tmp_path)`
  - `test_partial_politics_config_merges_with_snapshot` (function, line 495) `def test_partial_politics_config_merges_with_snapshot(tmp_path)`
  - `test_invalid_or_corrupt_politics_config_falls_back_with_warning` (function, line 513) `def test_invalid_or_corrupt_politics_config_falls_back_with_warning(tmp_path)`
  - `_political_state` (function, line 539) `def _political_state()`
  - `test_political_acts_default_empty_and_keep_dates` (function, line 550) `def test_political_acts_default_empty_and_keep_dates()`
  - `test_political_acts_roundtrip_through_save_payload` (function, line 573) `def test_political_acts_roundtrip_through_save_payload()`
  - `test_old_save_without_political_fields_loads_empty_lists` (function, line 608) `def test_old_save_without_political_fields_loads_empty_lists()`
  - `test_political_accessors_sum_active_rules_and_report_sections` (function, line 630) `def test_political_accessors_sum_active_rules_and_report_sections()`
  - `test_political_act_upheld_decree_can_keep_review_date` (function, line 663) `def test_political_act_upheld_decree_can_keep_review_date()`
  - `test_build_context_counts_active_political_acts` (function, line 673) `def test_build_context_counts_active_political_acts()`
  - `test_political_act_sections_must_be_lists` (function, line 682) `def test_political_act_sections_must_be_lists()`
  - `test_political_act_records_must_be_objects_with_required_fields` (function, line 695) `def test_political_act_records_must_be_objects_with_required_fields()`
  - `test_broken_political_act_records_are_rejected` (function, line 797) `def test_broken_political_act_records_are_rejected(mutator, match)`
  - `test_duplicate_political_actions_are_rejected` (function, line 804) `def test_duplicate_political_actions_are_rejected()`
- Depends on: `game/__init__.py`, `game/campaign/state/__init__.py`, `game/core/content.py`, `game/politics/__init__.py`, `game/politics/actions.py`


Next: [KB_tests_p2.md](KB_tests_p2.md)
