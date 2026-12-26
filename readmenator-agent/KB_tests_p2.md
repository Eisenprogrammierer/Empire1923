# Subsystem: tests (page 2 of 2)
Previous: [KB_tests.md](KB_tests.md)

## tests/test_politics_coup.py
- Layer: testing
- Language: py
- Symbols:
  - `_extreme_state` (function, line 23) `def _extreme_state(turn, faction, support)`
  - `_expected_probability` (function, line 31) `def _expected_probability(state, faction_key)`
  - `_tax_with_rule` (function, line 66) `def _tax_with_rule(state, income_percent)`
  - `_expense_fraction_with_rule` (function, line 80) `def _expense_fraction_with_rule(state, rule_value)`
  - `_success_payload` (function, line 89) `def _success_payload()`
  - `test_coup_probability_formula_uses_funding_and_support_layers` (function, line 95) `def test_coup_probability_formula_uses_funding_and_support_layers()`
  - `test_coup_probability_depends_on_internal_affairs_and_other_layers` (function, line 121) `def test_coup_probability_depends_on_internal_affairs_and_other_layers()`
  - `test_coup_probability_is_clamped_to_bounds_from_json` (function, line 161) `def test_coup_probability_is_clamped_to_bounds_from_json()`
  - `test_extreme_threshold_boundary_triggers_coup_only_at_threshold` (function, line 206) `def test_extreme_threshold_boundary_triggers_coup_only_at_threshold()`
  - `test_successful_coup_applies_success_outcome_from_json` (function, line 230) `def test_successful_coup_applies_success_outcome_from_json()`
  - `test_failed_coup_applies_failure_outcome_from_json` (function, line 282) `def test_failed_coup_applies_failure_outcome_from_json()`
  - `test_coup_rule_effects_change_tax_and_expense_calculations` (function, line 332) `def test_coup_rule_effects_change_tax_and_expense_calculations()`
  - `test_repeated_turns_do_not_reroll_and_recovery_resets_attempt` (function, line 357) `def test_repeated_turns_do_not_reroll_and_recovery_resets_attempt()`
  - `test_coup_state_roundtrips_and_restored_save_does_not_reroll` (function, line 392) `def test_coup_state_roundtrips_and_restored_save_does_not_reroll()`
  - `test_old_saves_without_coup_or_factions_get_defaults_and_recompute` (function, line 433) `def test_old_saves_without_coup_or_factions_get_defaults_and_recompute()`
  - `test_broken_coup_sections_are_rejected_on_load` (function, line 567) `def test_broken_coup_sections_are_rejected_on_load(mutator, match)`
  - `test_end_turn_resolves_coup_once_logs_and_reports` (function, line 593) `def test_end_turn_resolves_coup_once_logs_and_reports(start_turn, faction, support, expected_success, expected_rules)`
  - `fraction` (function, line 37) `def fraction(value, low, high)`
- Depends on: `game/campaign/state/__init__.py`, `game/core/content.py`, `game/politics/actions.py`, `game/politics/factions/__init__.py`, `game/politics/institutions.py`, `game/politics/projects/__init__.py`

## tests/test_politics_court.py
- Doc: Верховный Суд: правила из JSON, детерминизм, сроки и отмена указов.
- Layer: testing
- Language: py
- Symbols:
  - `_data` (function, line 15) `def _data()`
  - `_state` (function, line 19) `def _state(money, mana)`
  - `test_court_rules_are_parsed_from_json_with_texts_and_consequences` (function, line 26) `def test_court_rules_are_parsed_from_json_with_texts_and_consequences()`
  - `test_court_rules_validation_rejects_broken_fields` (function, line 53) `def test_court_rules_validation_rejects_broken_fields()`
  - `test_deterministic_roll_depends_only_on_saved_fields_and_risk` (function, line 90) `def test_deterministic_roll_depends_only_on_saved_fields_and_risk()`
  - `test_review_keeps_pending_until_due_and_upheld_moves_to_active` (function, line 121) `def test_review_keeps_pending_until_due_and_upheld_moves_to_active()`
  - `test_overturned_decree_moves_to_status_removes_effect_and_pays_penalty` (function, line 148) `def test_overturned_decree_moves_to_status_removes_effect_and_pays_penalty()`
  - `test_law_with_risk_is_never_reviewed_or_overturned` (function, line 217) `def test_law_with_risk_is_never_reviewed_or_overturned()`
  - `test_overturn_penalty_is_capped_by_treasury_and_never_repeats` (function, line 232) `def test_overturn_penalty_is_capped_by_treasury_and_never_repeats()`
  - `test_overturn_keeps_other_active_acts_and_laws_intact` (function, line 272) `def test_overturn_keeps_other_active_acts_and_laws_intact()`
  - `test_court_decision_is_reproducible_after_save_and_load` (function, line 304) `def test_court_decision_is_reproducible_after_save_and_load()`
  - `test_end_turn_logs_and_reports_due_court_decision` (function, line 328) `def test_end_turn_logs_and_reports_due_court_decision()`
  - `_overturned_state` (function, line 364) `def _overturned_state()`
  - `test_overturned_list_serialization_migration_and_validation` (function, line 373) `def test_overturned_list_serialization_migration_and_validation()`
- Depends on: `game/campaign/state/__init__.py`, `game/core/content.py`, `game/politics/__init__.py`, `game/politics/actions.py`

## tests/test_politics_discontent.py
- Layer: testing
- Language: py
- Symbols:
  - `_calm_state` (function, line 15) `def _calm_state()`
  - `_base_tax` (function, line 25) `def _base_tax(state)`
  - `_base_army` (function, line 29) `def _base_army(state)`
  - `test_factions_texts_are_loaded_from_json` (function, line 37) `def test_factions_texts_are_loaded_from_json()`
  - `test_discontent_is_derived_from_support_and_clamped` (function, line 47) `def test_discontent_is_derived_from_support_and_clamped()`
  - `test_faction_levels_and_debuff_thresholds_follow_json` (function, line 83) `def test_faction_levels_and_debuff_thresholds_follow_json()`
  - `test_active_debuff_is_highest_tier_only` (function, line 117) `def test_active_debuff_is_highest_tier_only()`
  - `test_start_debuffs_reduce_income_army_and_mana` (function, line 133) `def test_start_debuffs_reduce_income_army_and_mana()`
  - `test_income_debuff_changes_tax_and_player_nation_income` (function, line 172) `def test_income_debuff_changes_tax_and_player_nation_income()`
  - `test_stronger_income_debuffs_multiply_and_stack_across_factions` (function, line 191) `def test_stronger_income_debuffs_multiply_and_stack_across_factions()`
  - `test_army_power_multiplier_debuff_applies_and_scales_by_tier` (function, line 208) `def test_army_power_multiplier_debuff_applies_and_scales_by_tier()`
  - `test_stability_debuff_combines_with_political_rule_effect` (function, line 233) `def test_stability_debuff_combines_with_political_rule_effect()`
  - `test_mana_regen_bonus_debuff_changes_mana_and_second_tier_income` (function, line 247) `def test_mana_regen_bonus_debuff_changes_mana_and_second_tier_income()`
  - `test_debuffs_are_removed_when_support_recovers` (function, line 275) `def test_debuffs_are_removed_when_support_recovers()`
  - `test_adjusted_support_revives_debuff_when_crossing_threshold` (function, line 304) `def test_adjusted_support_revives_debuff_when_crossing_threshold()`
  - `test_discontent_count_and_context_use_threshold_from_json` (function, line 317) `def test_discontent_count_and_context_use_threshold_from_json()`
  - `test_faction_section_roundtrips_through_save_payload` (function, line 341) `def test_faction_section_roundtrips_through_save_payload()`
  - `test_to_dict_recomputes_stored_faction_state_from_support` (function, line 374) `def test_to_dict_recomputes_stored_faction_state_from_support()`
  - `test_old_save_without_factions_section_recomputes_debuffs` (function, line 388) `def test_old_save_without_factions_section_recomputes_debuffs()`
  - `test_old_save_with_custom_support_and_without_factions_gets_debuffs` (function, line 405) `def test_old_save_with_custom_support_and_without_factions_gets_debuffs()`
  - `test_broken_faction_sections_are_rejected_on_load` (function, line 502) `def test_broken_faction_sections_are_rejected_on_load(mutator, match)`
  - `test_initial_and_turn_reports_show_active_faction_debuffs` (function, line 509) `def test_initial_and_turn_reports_show_active_faction_debuffs()`
- Depends on: `game/army/units.py`, `game/campaign/state/__init__.py`, `game/politics/actions.py`, `game/politics/factions/state.py`

## tests/test_politics_enactment.py
- Layer: testing
- Language: py
- Symbols:
  - `_state` (function, line 21) `def _state(money, mana)`
  - `_enact` (function, line 28) `def _enact(state, key, mode)`
  - `_format_number` (function, line 32) `def _format_number(value)`
  - `_support_line` (function, line 39) `def _support_line(label, before, after)`
  - `test_law_mode_enacts_law_spends_once_and_applies_rule_immediately` (function, line 64) `def test_law_mode_enacts_law_spends_once_and_applies_rule_immediately()`
  - `test_decree_without_risk_enacts_immediately_and_boosts_army` (function, line 131) `def test_decree_without_risk_enacts_immediately_and_boosts_army()`
  - `test_risky_decree_is_scheduled_for_court_but_effect_is_active_now` (function, line 179) `def test_risky_decree_is_scheduled_for_court_but_effect_is_active_now()`
  - `test_risky_action_passed_as_law_avoids_review_and_changes_economy` (function, line 252) `def test_risky_action_passed_as_law_avoids_review_and_changes_economy()`
  - `test_church_policy_risky_decree_raises_mana_regen_immediately` (function, line 285) `def test_church_policy_risky_decree_raises_mana_regen_immediately()`
  - `test_action_modes_are_enforced_from_catalog` (function, line 306) `def test_action_modes_are_enforced_from_catalog()`
  - `test_decree_not_allowed_reason_for_non_law_action` (function, line 345) `def test_decree_not_allowed_reason_for_non_law_action(monkeypatch)`
  - `test_insufficient_funds_are_atomic_and_report_gold_or_mana` (function, line 360) `def test_insufficient_funds_are_atomic_and_report_gold_or_mana()`
  - `test_repeated_adoption_is_rejected_without_spending_or_logging` (function, line 398) `def test_repeated_adoption_is_rejected_without_spending_or_logging()`
  - `test_enactment_sequence_is_deterministic_and_roundtrips` (function, line 445) `def test_enactment_sequence_is_deterministic_and_roundtrips()`
  - `test_political_effects_do_not_change_spell_catalog_or_active_spells` (function, line 485) `def test_political_effects_do_not_change_spell_catalog_or_active_spells()`
  - `test_support_effects_clamp_to_bounds_and_log_actual_delta` (function, line 513) `def test_support_effects_clamp_to_bounds_and_log_actual_delta()`
  - `test_support_effects_sum_deterministically_across_actions_and_roundtrip` (function, line 572) `def test_support_effects_sum_deterministically_across_actions_and_roundtrip()`
- Depends on: `game/campaign/spells.py`, `game/campaign/state/__init__.py`, `game/core/content.py`, `game/politics/actions.py`, `game/society/__init__.py`

## tests/test_politics_factions.py
- Doc: Фракции, недовольство и переворот: JSON-схема и проверка каталога.
- Layer: testing
- Language: py
- Symbols:
  - `_data` (function, line 24) `def _data()`
  - `_faction` (function, line 28) `def _faction(data, key)`
  - `_debuff` (function, line 32) `def _debuff(data, faction, index)`
  - `test_factions_catalog_parses_scales_thresholds_and_debuff_levels` (function, line 36) `def test_factions_catalog_parses_scales_thresholds_and_debuff_levels()`
  - `test_coup_catalog_parses_probability_formula_and_outcomes` (function, line 119) `def test_coup_catalog_parses_probability_formula_and_outcomes()`
  - `test_factions_validation_rejects_broken_schema` (function, line 296) `def test_factions_validation_rejects_broken_schema(mutator, match)`
  - `test_coup_validation_rejects_broken_schema` (function, line 394) `def test_coup_validation_rejects_broken_schema(mutator, match)`
- Depends on: `game/politics/__init__.py`, `game/politics/actions.py`, `game/politics/factions/__init__.py`, `game/politics/factions/catalog.py`

## tests/test_politics_overview_ui.py
- Layer: testing
- Language: py
- Symbols:
  - `_open_politics` (function, line 23) `def _open_politics(app)`
  - `_tab_button` (function, line 30) `def _tab_button(screen, key)`
  - `_click_button` (function, line 34) `def _click_button(screen, button)`
  - `_capture_draw` (function, line 43) `def _capture_draw(monkeypatch, screen, app)`
  - `test_faction_entries_update_from_support_and_level_thresholds` (function, line 79) `def test_faction_entries_update_from_support_and_level_thresholds(app, start_game)`
  - `test_factions_tab_draws_cards_debuffs_and_icons` (function, line 131) `def test_factions_tab_draws_cards_debuffs_and_icons(app, start_game, monkeypatch)`
  - `test_factions_tab_empty_list_and_no_state_are_safe` (function, line 168) `def test_factions_tab_empty_list_and_no_state_are_safe(app, start_game, monkeypatch)`
  - `test_coup_tab_shows_risk_funding_and_last_attempt` (function, line 199) `def test_coup_tab_shows_risk_funding_and_last_attempt(app, start_game, monkeypatch)`
  - `test_coup_notification_and_reports_after_successful_end_turn` (function, line 259) `def test_coup_notification_and_reports_after_successful_end_turn(app, start_game, monkeypatch)`
  - `test_failed_coup_reports_and_notification_use_ok_color` (function, line 301) `def test_failed_coup_reports_and_notification_use_ok_color(app, start_game, monkeypatch)`
  - `test_faction_reports_defaults_extreme_and_save_roundtrip` (function, line 333) `def test_faction_reports_defaults_extreme_and_save_roundtrip()`
  - `test_tab_buttons_switch_accessibility_and_labels_fit` (function, line 388) `def test_tab_buttons_switch_accessibility_and_labels_fit(app, start_game)`
  - `test_all_politics_tabs_render_without_state_assets_and_placeholders` (function, line 425) `def test_all_politics_tabs_render_without_state_assets_and_placeholders(app, start_game, monkeypatch, tmp_path)`
  - `test_new_screen_and_report_texts_are_parsed_and_validated` (function, line 449) `def test_new_screen_and_report_texts_are_parsed_and_validated()`
  - `spy_text` (function, line 52) `def spy_text(surface, text)`
  - `spy_bar` (function, line 56) `def spy_bar(surface, rect, ratio, fill_color)`
  - `spy_icon` (function, line 60) `def spy_icon(surface, name)`
  - `spy_section` (function, line 64) `def spy_section(surface, fonts, pos, text, width)`
- Depends on: `game/campaign/state/__init__.py`, `game/campaign/story.py`, `game/config.py`, `game/core/content.py`, `game/politics/__init__.py`, `game/politics/actions.py`, `game/presentation/__init__.py`, `game/screens/politics/support/screen.py`

## tests/test_politics_support.py
- Doc: Шкалы поддержки политики: старт из JSON, границы, сохранение и миграция.
- Layer: testing
- Language: py
- Symbols:
  - `_expected_support` (function, line 20) `def _expected_support()`
  - `test_new_game_gets_initial_support_values_from_json` (function, line 24) `def test_new_game_gets_initial_support_values_from_json()`
  - `test_support_values_are_clamped_and_normalized_to_json_keys` (function, line 55) `def test_support_values_are_clamped_and_normalized_to_json_keys()`
  - `test_adjust_support_respects_bounds_and_rejects_bad_input` (function, line 93) `def test_adjust_support_respects_bounds_and_rejects_bad_input()`
  - `test_support_scales_roundtrip_through_save_payload` (function, line 118) `def test_support_scales_roundtrip_through_save_payload()`
  - `test_old_save_without_support_section_migrates_to_initial_values` (function, line 142) `def test_old_save_without_support_section_migrates_to_initial_values()`
  - `test_broken_support_sections_are_rejected_on_load` (function, line 226) `def test_broken_support_sections_are_rejected_on_load(mutator, match)`
  - `test_support_helpers_match_catalog_defaults` (function, line 233) `def test_support_helpers_match_catalog_defaults()`
  - `_set_all_people` (function, line 247) `def _set_all_people(state, value)`
  - `test_four_year_recalculation_runs_exactly_every_48_turns` (function, line 252) `def test_four_year_recalculation_runs_exactly_every_48_turns()`
  - `test_four_year_recalculation_grows_shrinks_and_keeps_action_only_scales` (function, line 290) `def test_four_year_recalculation_grows_shrinks_and_keeps_action_only_scales()`
  - `test_four_year_recalculation_uses_equal_votes_with_weights_from_json` (function, line 335) `def test_four_year_recalculation_uses_equal_votes_with_weights_from_json()`
  - `test_four_year_recalculation_clamps_at_bounds_and_logs_actual_result` (function, line 368) `def test_four_year_recalculation_clamps_at_bounds_and_logs_actual_result()`
  - `test_four_year_recalculation_is_deterministic_and_survives_save_load` (function, line 414) `def test_four_year_recalculation_is_deterministic_and_survives_save_load()`
  - `test_regular_turns_do_not_recalculate_army_or_synod_support` (function, line 441) `def test_regular_turns_do_not_recalculate_army_or_synod_support()`
  - `test_four_year_recalculation_never_changes_army_or_synod` (function, line 466) `def test_four_year_recalculation_never_changes_army_or_synod()`
  - `test_player_actions_change_army_and_synod_support_and_it_persists` (function, line 493) `def test_player_actions_change_army_and_synod_support_and_it_persists()`
- Depends on: `game/campaign/state/__init__.py`, `game/core/content.py`, `game/politics/__init__.py`, `game/politics/actions.py`

## tests/test_politics_support_ui.py
- Doc: Экран политики: шкалы поддержки народа и институтов из JSON.
- Layer: testing
- Language: py
- Symbols:
  - `_open_screen` (function, line 14) `def _open_screen(app)`
  - `_capture_draw` (function, line 21) `def _capture_draw(monkeypatch, screen, app)`
  - `test_politics_screen_entries_follow_support_json` (function, line 57) `def test_politics_screen_entries_follow_support_json(app, start_game)`
  - `test_politics_screen_draws_all_labels_values_and_icons` (function, line 119) `def test_politics_screen_draws_all_labels_values_and_icons(app, start_game, monkeypatch)`
  - `test_politics_screen_updates_after_actions_and_four_year_recalculation` (function, line 146) `def test_politics_screen_updates_after_actions_and_four_year_recalculation(app, start_game, monkeypatch)`
  - `test_politics_screen_without_state_shows_no_game_and_renders` (function, line 189) `def test_politics_screen_without_state_shows_no_game_and_renders(app, monkeypatch)`
  - `test_politics_screen_is_reachable_by_hotkey_and_renders_headless` (function, line 217) `def test_politics_screen_is_reachable_by_hotkey_and_renders_headless(app, start_game, press, tmp_path, monkeypatch)`
  - `spy_text` (function, line 30) `def spy_text(surface, text)`
  - `spy_bar` (function, line 34) `def spy_bar(surface, rect, ratio, fill_color)`
  - `spy_icon` (function, line 38) `def spy_icon(surface, name)`
  - `spy_section` (function, line 42) `def spy_section(surface, fonts, pos, text, width)`
  - `spy_text` (function, line 202) `def spy_text(surface, text)`
- Depends on: `game/config.py`, `game/core/content.py`, `game/politics/actions.py`, `game/presentation/__init__.py`, `game/screens/politics/support/screen.py`

## tests/test_politics_ui.py
- Layer: testing
- Language: py
- Symbols:
  - `_prepare_state` (function, line 11) `def _prepare_state(app)`
  - `_court_screen` (function, line 18) `def _court_screen(app)`
  - `_rulings` (function, line 26) `def _rulings(app)`
  - `test_court_tab_lists_statuses_and_judicial_decisions` (function, line 42) `def test_court_tab_lists_statuses_and_judicial_decisions(app, start_game)`
  - `test_court_tab_draws_statuses_decisions_and_scrolls` (function, line 100) `def test_court_tab_draws_statuses_decisions_and_scrolls(app, start_game, monkeypatch)`
  - `test_court_decision_notification_follows_latest_ruling` (function, line 138) `def test_court_decision_notification_follows_latest_ruling(app, start_game, monkeypatch)`
  - `test_court_tab_renders_without_state_and_with_empty_docket` (function, line 185) `def test_court_tab_renders_without_state_and_with_empty_docket(app, start_game, monkeypatch)`
  - `spy_text` (function, line 110) `def spy_text(surface, text)`
  - `spy_fitted` (function, line 114) `def spy_fitted(surface, text)`
  - `spy_text` (function, line 172) `def spy_text(surface, text)`
  - `spy_text` (function, line 201) `def spy_text(surface, text)`
- Depends on: `game/config.py`, `game/core/content.py`, `game/politics/actions.py`, `game/presentation/__init__.py`

## tests/test_projects.py
- Layer: testing
- Language: py
- Symbols:
  - `_complete` (function, line 17) `def _complete(state, key, province_key, target)`
  - `test_catalog_has_tabs_groups_paid_buildings_and_unique_icons` (function, line 28) `def test_catalog_has_tabs_groups_paid_buildings_and_unique_icons()`
  - `test_price_text_formats_money_mana_and_both` (function, line 119) `def test_price_text_formats_money_mana_and_both()`
  - `test_project_parser_rejects_free_invalid_and_unassigned_content` (function, line 129) `def test_project_parser_rejects_free_invalid_and_unassigned_content()`
  - `test_build_project_charges_gold_and_mana_and_blocks_invalid` (function, line 216) `def test_build_project_charges_gold_and_mana_and_blocks_invalid()`
  - `test_completed_projects_apply_player_buffs_and_manpower` (function, line 297) `def test_completed_projects_apply_player_buffs_and_manpower()`
  - `test_enemy_projects_debuff_target_and_tick_stability` (function, line 352) `def test_enemy_projects_debuff_target_and_tick_stability()`
  - `test_projects_roundtrip_old_save_migration_and_validation` (function, line 418) `def test_projects_roundtrip_old_save_migration_and_validation()`
  - `test_projects_screen_tabs_scroll_build_and_recruit` (function, line 494) `def test_projects_screen_tabs_scroll_build_and_recruit(app, start_game)`
  - `test_projects_screen_without_game_and_army_camp_grid` (function, line 705) `def test_projects_screen_without_game_and_army_camp_grid(app)`
  - `test_projects_no_game_tabs_buttons_and_quantity_field_fit` (function, line 744) `def test_projects_no_game_tabs_buttons_and_quantity_field_fit(app)`
- Depends on: `game/__init__.py`, `game/army/units.py`, `game/presentation/__init__.py`

## tests/test_projects_recruit_quantity.py
- Layer: testing
- Language: py
- Symbols:
  - `_open_recruitment` (function, line 13) `def _open_recruitment(app, start_game)`
  - `_unit_item` (function, line 22) `def _unit_item(screen, key)`
  - `_drawn_texts` (function, line 31) `def _drawn_texts(app, screen)`
  - `test_projects_quantity_disabled_without_game_and_on_other_tabs` (function, line 47) `def test_projects_quantity_disabled_without_game_and_on_other_tabs(app)`
  - `test_projects_quantity_controls_field_steps_and_escape` (function, line 67) `def test_projects_quantity_controls_field_steps_and_escape(app, start_game, click, press)`
  - `test_projects_recruit_multiple_from_ui_scales_cost_people_and_instances` (function, line 122) `def test_projects_recruit_multiple_from_ui_scales_cost_people_and_instances(app, start_game, click)`
  - `test_projects_recruit_cards_show_scaled_facts_and_reason` (function, line 168) `def test_projects_recruit_cards_show_scaled_facts_and_reason(app, start_game, click)`
  - `test_projects_quantity_click_on_bar_does_not_recruit_and_resets` (function, line 210) `def test_projects_quantity_click_on_bar_does_not_recruit_and_resets(app, start_game, click)`
  - `test_projects_quantity_headless_render_with_focus_and_scroll` (function, line 242) `def test_projects_quantity_headless_render_with_focus_and_scroll(app, start_game, click)`
  - `wrapper` (function, line 35) `def wrapper(surface, text)`
- Depends on: `game/__init__.py`, `game/army/units.py`, `game/politics/__init__.py`, `game/politics/projects/__init__.py`

## tests/test_saves.py
- Layer: testing
- Language: py
- Symbols:
  - `test_save_load_roundtrip_keeps_state_and_phase` (function, line 31) `def test_save_load_roundtrip_keeps_state_and_phase(data_dir)`
  - `test_new_interface_phases_roundtrip` (function, line 52) `def test_new_interface_phases_roundtrip(data_dir)`
  - `test_list_get_latest_and_delete` (function, line 68) `def test_list_get_latest_and_delete(data_dir)`
  - `test_autosave_uses_auto_slot` (function, line 84) `def test_autosave_uses_auto_slot(data_dir)`
  - `test_overwrite_replaces_state` (function, line 92) `def test_overwrite_replaces_state(data_dir)`
  - `test_missing_save_raises` (function, line 101) `def test_missing_save_raises(data_dir)`
  - `test_invalid_slot_name_is_rejected` (function, line 106) `def test_invalid_slot_name_is_rejected(data_dir)`
  - `test_corrupted_json_is_reported_and_skipped` (function, line 114) `def test_corrupted_json_is_reported_and_skipped(data_dir)`
  - `test_wrong_version_is_reported` (function, line 124) `def test_wrong_version_is_reported(data_dir)`
  - `test_broken_state_is_reported` (function, line 136) `def test_broken_state_is_reported(data_dir)`
  - `test_unknown_phase_falls_back_to_map` (function, line 147) `def test_unknown_phase_falls_back_to_map(data_dir)`
  - `test_no_temporary_files_remain` (function, line 161) `def test_no_temporary_files_remain(data_dir)`
  - `test_settings_roundtrip` (function, line 166) `def test_settings_roundtrip(data_dir)`
  - `test_save_repository_can_use_custom_directory` (function, line 173) `def test_save_repository_can_use_custom_directory(tmp_path)`
  - `test_settings_store_can_use_custom_path` (function, line 189) `def test_settings_store_can_use_custom_path(tmp_path)`
  - `test_broken_settings_fall_back_to_defaults` (function, line 197) `def test_broken_settings_fall_back_to_defaults(data_dir)`
  - `test_settings_ignore_non_boolean_fullscreen` (function, line 203) `def test_settings_ignore_non_boolean_fullscreen(data_dir)`
  - `test_non_finite_money_metadata_is_safe` (function, line 209) `def test_non_finite_money_metadata_is_safe(data_dir)`
  - `test_write_json_atomic_removes_temporary_file_on_error` (function, line 221) `def test_write_json_atomic_removes_temporary_file_on_error(tmp_path)`
  - `test_write_json_atomic_replaces_file` (function, line 231) `def test_write_json_atomic_replaces_file(tmp_path)`
- Depends on: `game/core/settings.py`, `game/core/storage.py`

## tests/test_state.py
- Layer: testing
- Language: py
- Symbols:
  - `test_initial_metrics_have_exactly_three_fields` (function, line 16) `def test_initial_metrics_have_exactly_three_fields()`
  - `test_every_unit_requires_people_of_known_estates` (function, line 25) `def test_every_unit_requires_people_of_known_estates()`
  - `test_initial_reports_are_computed_from_state` (function, line 41) `def test_initial_reports_are_computed_from_state()`
  - `test_end_turn_collects_taxes_pays_upkeep_and_sets_reports` (function, line 48) `def test_end_turn_collects_taxes_pays_upkeep_and_sets_reports()`
  - `test_develop_recruit_and_spell_change_state` (function, line 68) `def test_develop_recruit_and_spell_change_state()`
  - `test_construction_takes_turns_and_completes_development` (function, line 100) `def test_construction_takes_turns_and_completes_development()`
  - `test_construction_can_run_in_many_provinces_without_slot_limit` (function, line 126) `def test_construction_can_run_in_many_provinces_without_slot_limit()`
  - `test_second_construction_in_same_province_is_blocked` (function, line 147) `def test_second_construction_in_same_province_is_blocked()`
  - `test_tax_rate_is_clamped` (function, line 164) `def test_tax_rate_is_clamped()`
  - `test_state_serialization_roundtrip_keeps_everything` (function, line 172) `def test_state_serialization_roundtrip_keeps_everything()`
  - `test_legacy_province_without_construction_field_loads` (function, line 196) `def test_legacy_province_without_construction_field_loads()`
  - `test_legacy_save_without_magic_fields_loads` (function, line 206) `def test_legacy_save_without_magic_fields_loads()`
  - `test_serialization_rejects_broken_payloads` (function, line 232) `def test_serialization_rejects_broken_payloads(mutator)`
  - `test_date_label_cycles_years` (function, line 239) `def test_date_label_cycles_years()`
  - `_without_faction_debuffs` (function, line 245) `def _without_faction_debuffs(state)`
  - `test_living_mana_ritual_resists_hostile_sorcery` (function, line 253) `def test_living_mana_ritual_resists_hostile_sorcery()`
  - `test_prayer_blessing_changes_income_and_expires` (function, line 284) `def test_prayer_blessing_changes_income_and_expires()`
  - `test_prayer_blesses_army_and_mana_regen` (function, line 300) `def test_prayer_blesses_army_and_mana_regen()`
  - `test_ritual_charges_upkeep_and_keeps_residual_effect` (function, line 317) `def test_ritual_charges_upkeep_and_keeps_residual_effect()`
  - `test_ritual_is_interrupted_when_upkeep_cannot_be_paid` (function, line 361) `def test_ritual_is_interrupted_when_upkeep_cannot_be_paid()`
  - `test_curse_hits_chosen_nation_instantly` (function, line 379) `def test_curse_hits_chosen_nation_instantly()`
  - `test_curse_requires_a_foreign_target` (function, line 399) `def test_curse_requires_a_foreign_target()`
  - `test_sorcery_debuffs_enemy_income_and_army_until_expired` (function, line 407) `def test_sorcery_debuffs_enemy_income_and_army_until_expired()`
  - `test_multiple_recruit_scales_costs_and_adds_all_units` (function, line 443) `def test_multiple_recruit_scales_costs_and_adds_all_units()`
  - `test_multiple_recruit_is_all_or_nothing_and_reports_scaled_costs` (function, line 474) `def test_multiple_recruit_is_all_or_nothing_and_reports_scaled_costs()`
  - `test_multiple_recruit_rejects_non_positive_and_non_integer_counts` (function, line 516) `def test_multiple_recruit_rejects_non_positive_and_non_integer_counts()`
- Depends on: `game/__init__.py`

## tests/test_story.py
- Layer: testing
- Language: py
- Symbols:
  - `_keys` (function, line 11) `def _keys(slides)`
  - `test_intro_slides_use_nine_illustrated_prologue_panels` (function, line 15) `def test_intro_slides_use_nine_illustrated_prologue_panels()`
  - `test_prologue_panels_are_cut_from_the_source_grid` (function, line 48) `def test_prologue_panels_are_cut_from_the_source_grid()`
  - `test_report_slides_include_chronicle_and_metrics` (function, line 69) `def test_report_slides_include_chronicle_and_metrics()`
  - `test_low_treasury_adds_alarm_slide` (function, line 91) `def test_low_treasury_adds_alarm_slide()`
  - `test_high_taxes_and_low_mana_add_alarm_slides` (function, line 98) `def test_high_taxes_and_low_mana_add_alarm_slides()`
  - `test_low_manpower_adds_alarm_slide` (function, line 107) `def test_low_manpower_adds_alarm_slide()`
  - `test_healthy_state_has_no_alarm_slides` (function, line 114) `def test_healthy_state_has_no_alarm_slides()`
  - `test_turn_slides_is_the_single_entry_point` (function, line 120) `def test_turn_slides_is_the_single_entry_point()`
  - `test_rival_population_can_trigger_alarm` (function, line 127) `def test_rival_population_can_trigger_alarm()`
  - `test_neighbours_slide_shows_rulers_and_last_actions` (function, line 134) `def test_neighbours_slide_shows_rulers_and_last_actions()`
  - `test_strong_neighbour_adds_alarm_slide` (function, line 149) `def test_strong_neighbour_adds_alarm_slide()`
  - `test_hostile_neighbour_adds_alarm_slide` (function, line 155) `def test_hostile_neighbour_adds_alarm_slide()`
  - `test_story_illustrations_use_real_coats_for_foreign_powers` (function, line 162) `def test_story_illustrations_use_real_coats_for_foreign_powers(app)`
  - `test_story_screen_draws_configured_panel_image` (function, line 197) `def test_story_screen_draws_configured_panel_image(app, monkeypatch)`
  - `spy` (function, line 201) `def spy(kind, name, width, height)`
- Depends on: `game/__init__.py`

## tests/test_strategy.py
- Layer: testing
- Language: py
- Symbols:
  - `test_orders_toggle_without_budget_limit` (function, line 24) `def test_orders_toggle_without_budget_limit()`
  - `test_invalid_strategy_requests_are_rejected` (function, line 45) `def test_invalid_strategy_requests_are_rejected()`
  - `test_effects_are_described_for_each_direction` (function, line 55) `def test_effects_are_described_for_each_direction()`
  - `test_apply_orders_changes_metrics_and_relation` (function, line 66) `def test_apply_orders_changes_metrics_and_relation()`
  - `test_orders_are_reset_after_end_turn` (function, line 84) `def test_orders_are_reset_after_end_turn()`
  - `test_military_orders_reduce_raid_damage` (function, line 95) `def test_military_orders_reduce_raid_damage()`
  - `test_truce_disables_ai_raids` (function, line 114) `def test_truce_disables_ai_raids()`
  - `test_strategy_is_serialized_and_legacy_payload_gets_defaults` (function, line 126) `def test_strategy_is_serialized_and_legacy_payload_gets_defaults()`
  - `test_broken_strategy_payload_is_rejected` (function, line 168) `def test_broken_strategy_payload_is_rejected(mutator)`
  - `test_expanded_orders_have_unique_icons_and_paid_costs` (function, line 175) `def test_expanded_orders_have_unique_icons_and_paid_costs()`
  - `test_all_orders_apply_and_render_combined_effects` (function, line 185) `def test_all_orders_apply_and_render_combined_effects()`
- Depends on: `game/agents/ai.py`

## tests/test_text_fit.py
- Layer: testing
- Language: py
- Symbols:
  - `_words` (function, line 14) `def _words(text)`
  - `_assert_fitted` (function, line 18) `def _assert_fitted(text, rect, fitted)`
  - `_capture_draw` (function, line 25) `def _capture_draw(monkeypatch, app, callback)`
  - `test_fit_wrapped_text_shrinks_font_instead_of_truncating` (function, line 40) `def test_fit_wrapped_text_shrinks_font_instead_of_truncating()`
  - `test_fit_wrapped_text_truncates_only_when_no_space_left` (function, line 60) `def test_fit_wrapped_text_truncates_only_when_no_space_left()`
  - `test_fit_text_line_shrinks_long_title_without_ellipsis` (function, line 79) `def test_fit_text_line_shrinks_long_title_without_ellipsis()`
  - `test_army_unit_descriptions_and_costs_fit` (function, line 95) `def test_army_unit_descriptions_and_costs_fit(app, start_game, monkeypatch)`
  - `test_magic_descriptions_fit_while_scrolling` (function, line 125) `def test_magic_descriptions_fit_while_scrolling(app, start_game, monkeypatch)`
  - `test_project_descriptions_fit_on_all_tabs` (function, line 149) `def test_project_descriptions_fit_on_all_tabs(app, start_game, monkeypatch)`
  - `test_nation_descriptions_and_agendas_fit_everywhere` (function, line 189) `def test_nation_descriptions_and_agendas_fit_everywhere(app, start_game, monkeypatch)`
  - `wrapper` (function, line 29) `def wrapper(surface, text, fonts, color, rect)`
  - `draw_army` (function, line 99) `def draw_army()`
  - `draw_magic` (function, line 129) `def draw_magic()`
  - `draw_tab` (function, line 153) `def draw_tab(tab_key)`
  - `draw_nations` (function, line 199) `def draw_nations()`
  - `draw_diplomacy` (function, line 221) `def draw_diplomacy()`
  - `draw_world` (function, line 240) `def draw_world()`
- Depends on: `game/__init__.py`, `game/campaign/spells.py`

## tests/test_ui_buttons.py
- Layer: testing
- Language: py
- Symbols:
  - `_iter_buttons` (function, line 14) `def _iter_buttons(value)`
  - `_assert_fits` (function, line 25) `def _assert_fits(app, button, where)`
  - `_assert_screen_buttons` (function, line 35) `def _assert_screen_buttons(app, name, label)`
  - `test_all_screen_and_pause_button_labels_fit` (function, line 44) `def test_all_screen_and_pause_button_labels_fit(app, start_game)`
  - `test_economy_and_map_dynamic_labels_fit` (function, line 59) `def test_economy_and_map_dynamic_labels_fit(app, start_game)`
  - `test_dynamic_states_buttons_fit` (function, line 126) `def test_dynamic_states_buttons_fit(app, start_game)`
  - `test_projects_screen_dynamic_labels_fit` (function, line 163) `def test_projects_screen_dynamic_labels_fit(app, start_game)`
  - `test_laws_screen_dynamic_labels_fit` (function, line 213) `def test_laws_screen_dynamic_labels_fit(app, start_game)`
  - `test_screens_without_active_game_keep_buttons_disabled_and_fitting` (function, line 245) `def test_screens_without_active_game_keep_buttons_disabled_and_fitting(app)`
  - `test_politics_tabs_and_faction_cards_keep_labels_fitting` (function, line 269) `def test_politics_tabs_and_faction_cards_keep_labels_fitting(app, start_game)`
- Depends on: `game/__init__.py`, `game/politics/laws/__init__.py`, `game/screens/politics/laws/__init__.py`

## tests/test_validation.py
- Layer: testing
- Language: py
- Symbols:
  - `test_number_accepts_finite_values_and_bounds` (function, line 20) `def test_number_accepts_finite_values_and_bounds()`
  - `test_number_rejects_non_numbers` (function, line 30) `def test_number_rejects_non_numbers(value)`
  - `test_number_rejects_non_finite_values` (function, line 36) `def test_number_rejects_non_finite_values(value)`
  - `test_integer_rejects_bool_and_fraction` (function, line 41) `def test_integer_rejects_bool_and_fraction()`
  - `test_boolean_and_text_validation` (function, line 51) `def test_boolean_and_text_validation()`
  - `test_mapping_and_sequence_shape` (function, line 61) `def test_mapping_and_sequence_shape()`
  - `test_string_sequence_checks_every_item` (function, line 75) `def test_string_sequence_checks_every_item()`
  - `test_require_keys_reports_missing_fields` (function, line 84) `def test_require_keys_reports_missing_fields()`
  - `test_require_string_values_can_allow_empty` (function, line 90) `def test_require_string_values_can_allow_empty()`
- Depends on: `game/core/validation.py`

