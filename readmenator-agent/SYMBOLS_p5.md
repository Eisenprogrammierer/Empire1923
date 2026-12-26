# Symbols (page 5 of 5)
Previous: [SYMBOLS_p4.md](SYMBOLS_p4.md)

| Symbol | Kind | File:Line | Signature |
|--------|------|-----------|-----------|
| `test_political_acts_roundtrip_through_save_payload` | function | `tests/test_politics.py:573` | `def test_political_acts_roundtrip_through_save_payload()` |
| `test_recalculation_lists_must_match_elected_institutions` | function | `tests/test_politics.py:393` | `def test_recalculation_lists_must_match_elected_institutions()` |
| `test_support_and_court_sections_are_validated` | function | `tests/test_politics.py:418` | `def test_support_and_court_sections_are_validated()` |
| `test_support_scales_describe_categories_institutions_and_formats` | function | `tests/test_politics.py:295` | `def test_support_scales_describe_categories_institutions_and_formats()` |
| `test_support_scales_validation_rejects_broken_weights_and_bounds` | function | `tests/test_politics.py:361` | `def test_support_scales_validation_rejects_broken_weights_and_bounds()` |
| `test_unconstitutional_risk_and_court_delays_are_validated` | function | `tests/test_politics.py:206` | `def test_unconstitutional_risk_and_court_delays_are_validated()` |
| `_expected_probability` | function | `tests/test_politics_coup.py:31` | `def _expected_probability(state, faction_key)` |
| `_expense_fraction_with_rule` | function | `tests/test_politics_coup.py:80` | `def _expense_fraction_with_rule(state, rule_value)` |
| `_extreme_state` | function | `tests/test_politics_coup.py:23` | `def _extreme_state(turn, faction, support)` |
| `_success_payload` | function | `tests/test_politics_coup.py:89` | `def _success_payload()` |
| `_tax_with_rule` | function | `tests/test_politics_coup.py:66` | `def _tax_with_rule(state, income_percent)` |
| `fraction` | function | `tests/test_politics_coup.py:37` | `def fraction(value, low, high)` |
| `test_broken_coup_sections_are_rejected_on_load` | function | `tests/test_politics_coup.py:567` | `def test_broken_coup_sections_are_rejected_on_load(mutator, match)` |
| `test_coup_probability_depends_on_internal_affairs_and_other_layers` | function | `tests/test_politics_coup.py:121` | `def test_coup_probability_depends_on_internal_affairs_and_other_layers()` |
| `test_coup_probability_formula_uses_funding_and_support_layers` | function | `tests/test_politics_coup.py:95` | `def test_coup_probability_formula_uses_funding_and_support_layers()` |
| `test_coup_probability_is_clamped_to_bounds_from_json` | function | `tests/test_politics_coup.py:161` | `def test_coup_probability_is_clamped_to_bounds_from_json()` |
| `test_coup_rule_effects_change_tax_and_expense_calculations` | function | `tests/test_politics_coup.py:332` | `def test_coup_rule_effects_change_tax_and_expense_calculations()` |
| `test_coup_state_roundtrips_and_restored_save_does_not_reroll` | function | `tests/test_politics_coup.py:392` | `def test_coup_state_roundtrips_and_restored_save_does_not_reroll()` |
| `test_end_turn_resolves_coup_once_logs_and_reports` | function | `tests/test_politics_coup.py:593` | `def test_end_turn_resolves_coup_once_logs_and_reports(start_turn, faction, support, expected_success, expected_rules)` |
| `test_extreme_threshold_boundary_triggers_coup_only_at_threshold` | function | `tests/test_politics_coup.py:206` | `def test_extreme_threshold_boundary_triggers_coup_only_at_threshold()` |
| `test_failed_coup_applies_failure_outcome_from_json` | function | `tests/test_politics_coup.py:282` | `def test_failed_coup_applies_failure_outcome_from_json()` |
| `test_old_saves_without_coup_or_factions_get_defaults_and_recompute` | function | `tests/test_politics_coup.py:433` | `def test_old_saves_without_coup_or_factions_get_defaults_and_recompute()` |
| `test_repeated_turns_do_not_reroll_and_recovery_resets_attempt` | function | `tests/test_politics_coup.py:357` | `def test_repeated_turns_do_not_reroll_and_recovery_resets_attempt()` |
| `test_successful_coup_applies_success_outcome_from_json` | function | `tests/test_politics_coup.py:230` | `def test_successful_coup_applies_success_outcome_from_json()` |
| `_data` | function | `tests/test_politics_court.py:15` | `def _data()` |
| `_overturned_state` | function | `tests/test_politics_court.py:364` | `def _overturned_state()` |
| `_state` | function | `tests/test_politics_court.py:19` | `def _state(money, mana)` |
| `test_court_decision_is_reproducible_after_save_and_load` | function | `tests/test_politics_court.py:304` | `def test_court_decision_is_reproducible_after_save_and_load()` |
| `test_court_rules_are_parsed_from_json_with_texts_and_consequences` | function | `tests/test_politics_court.py:26` | `def test_court_rules_are_parsed_from_json_with_texts_and_consequences()` |
| `test_court_rules_validation_rejects_broken_fields` | function | `tests/test_politics_court.py:53` | `def test_court_rules_validation_rejects_broken_fields()` |
| `test_deterministic_roll_depends_only_on_saved_fields_and_risk` | function | `tests/test_politics_court.py:90` | `def test_deterministic_roll_depends_only_on_saved_fields_and_risk()` |
| `test_end_turn_logs_and_reports_due_court_decision` | function | `tests/test_politics_court.py:328` | `def test_end_turn_logs_and_reports_due_court_decision()` |
| `test_law_with_risk_is_never_reviewed_or_overturned` | function | `tests/test_politics_court.py:217` | `def test_law_with_risk_is_never_reviewed_or_overturned()` |
| `test_overturn_keeps_other_active_acts_and_laws_intact` | function | `tests/test_politics_court.py:272` | `def test_overturn_keeps_other_active_acts_and_laws_intact()` |
| `test_overturn_penalty_is_capped_by_treasury_and_never_repeats` | function | `tests/test_politics_court.py:232` | `def test_overturn_penalty_is_capped_by_treasury_and_never_repeats()` |
| `test_overturned_decree_moves_to_status_removes_effect_and_pays_penalty` | function | `tests/test_politics_court.py:148` | `def test_overturned_decree_moves_to_status_removes_effect_and_pays_penalty()` |
| `test_overturned_list_serialization_migration_and_validation` | function | `tests/test_politics_court.py:373` | `def test_overturned_list_serialization_migration_and_validation()` |
| `test_review_keeps_pending_until_due_and_upheld_moves_to_active` | function | `tests/test_politics_court.py:121` | `def test_review_keeps_pending_until_due_and_upheld_moves_to_active()` |
| `_base_army` | function | `tests/test_politics_discontent.py:29` | `def _base_army(state)` |
| `_base_tax` | function | `tests/test_politics_discontent.py:25` | `def _base_tax(state)` |
| `_calm_state` | function | `tests/test_politics_discontent.py:15` | `def _calm_state()` |
| `test_active_debuff_is_highest_tier_only` | function | `tests/test_politics_discontent.py:117` | `def test_active_debuff_is_highest_tier_only()` |
| `test_adjusted_support_revives_debuff_when_crossing_threshold` | function | `tests/test_politics_discontent.py:304` | `def test_adjusted_support_revives_debuff_when_crossing_threshold()` |
| `test_army_power_multiplier_debuff_applies_and_scales_by_tier` | function | `tests/test_politics_discontent.py:208` | `def test_army_power_multiplier_debuff_applies_and_scales_by_tier()` |
| `test_broken_faction_sections_are_rejected_on_load` | function | `tests/test_politics_discontent.py:502` | `def test_broken_faction_sections_are_rejected_on_load(mutator, match)` |
| `test_debuffs_are_removed_when_support_recovers` | function | `tests/test_politics_discontent.py:275` | `def test_debuffs_are_removed_when_support_recovers()` |
| `test_discontent_count_and_context_use_threshold_from_json` | function | `tests/test_politics_discontent.py:317` | `def test_discontent_count_and_context_use_threshold_from_json()` |
| `test_discontent_is_derived_from_support_and_clamped` | function | `tests/test_politics_discontent.py:47` | `def test_discontent_is_derived_from_support_and_clamped()` |
| `test_faction_levels_and_debuff_thresholds_follow_json` | function | `tests/test_politics_discontent.py:83` | `def test_faction_levels_and_debuff_thresholds_follow_json()` |
| `test_faction_section_roundtrips_through_save_payload` | function | `tests/test_politics_discontent.py:341` | `def test_faction_section_roundtrips_through_save_payload()` |
| `test_factions_texts_are_loaded_from_json` | function | `tests/test_politics_discontent.py:37` | `def test_factions_texts_are_loaded_from_json()` |
| `test_income_debuff_changes_tax_and_player_nation_income` | function | `tests/test_politics_discontent.py:172` | `def test_income_debuff_changes_tax_and_player_nation_income()` |
| `test_initial_and_turn_reports_show_active_faction_debuffs` | function | `tests/test_politics_discontent.py:509` | `def test_initial_and_turn_reports_show_active_faction_debuffs()` |
| `test_mana_regen_bonus_debuff_changes_mana_and_second_tier_income` | function | `tests/test_politics_discontent.py:247` | `def test_mana_regen_bonus_debuff_changes_mana_and_second_tier_income()` |
| `test_old_save_with_custom_support_and_without_factions_gets_debuffs` | function | `tests/test_politics_discontent.py:405` | `def test_old_save_with_custom_support_and_without_factions_gets_debuffs()` |
| `test_old_save_without_factions_section_recomputes_debuffs` | function | `tests/test_politics_discontent.py:388` | `def test_old_save_without_factions_section_recomputes_debuffs()` |
| `test_stability_debuff_combines_with_political_rule_effect` | function | `tests/test_politics_discontent.py:233` | `def test_stability_debuff_combines_with_political_rule_effect()` |
| `test_start_debuffs_reduce_income_army_and_mana` | function | `tests/test_politics_discontent.py:133` | `def test_start_debuffs_reduce_income_army_and_mana()` |
| `test_stronger_income_debuffs_multiply_and_stack_across_factions` | function | `tests/test_politics_discontent.py:191` | `def test_stronger_income_debuffs_multiply_and_stack_across_factions()` |
| `test_to_dict_recomputes_stored_faction_state_from_support` | function | `tests/test_politics_discontent.py:374` | `def test_to_dict_recomputes_stored_faction_state_from_support()` |
| `_enact` | function | `tests/test_politics_enactment.py:28` | `def _enact(state, key, mode)` |
| `_format_number` | function | `tests/test_politics_enactment.py:32` | `def _format_number(value)` |
| `_state` | function | `tests/test_politics_enactment.py:21` | `def _state(money, mana)` |
| `_support_line` | function | `tests/test_politics_enactment.py:39` | `def _support_line(label, before, after)` |
| `test_action_modes_are_enforced_from_catalog` | function | `tests/test_politics_enactment.py:306` | `def test_action_modes_are_enforced_from_catalog()` |
| `test_church_policy_risky_decree_raises_mana_regen_immediately` | function | `tests/test_politics_enactment.py:285` | `def test_church_policy_risky_decree_raises_mana_regen_immediately()` |
| `test_decree_not_allowed_reason_for_non_law_action` | function | `tests/test_politics_enactment.py:345` | `def test_decree_not_allowed_reason_for_non_law_action(monkeypatch)` |
| `test_decree_without_risk_enacts_immediately_and_boosts_army` | function | `tests/test_politics_enactment.py:131` | `def test_decree_without_risk_enacts_immediately_and_boosts_army()` |
| `test_enactment_sequence_is_deterministic_and_roundtrips` | function | `tests/test_politics_enactment.py:445` | `def test_enactment_sequence_is_deterministic_and_roundtrips()` |
| `test_insufficient_funds_are_atomic_and_report_gold_or_mana` | function | `tests/test_politics_enactment.py:360` | `def test_insufficient_funds_are_atomic_and_report_gold_or_mana()` |
| `test_law_mode_enacts_law_spends_once_and_applies_rule_immediately` | function | `tests/test_politics_enactment.py:64` | `def test_law_mode_enacts_law_spends_once_and_applies_rule_immediately()` |
| `test_political_effects_do_not_change_spell_catalog_or_active_spells` | function | `tests/test_politics_enactment.py:485` | `def test_political_effects_do_not_change_spell_catalog_or_active_spells()` |
| `test_repeated_adoption_is_rejected_without_spending_or_logging` | function | `tests/test_politics_enactment.py:398` | `def test_repeated_adoption_is_rejected_without_spending_or_logging()` |
| `test_risky_action_passed_as_law_avoids_review_and_changes_economy` | function | `tests/test_politics_enactment.py:252` | `def test_risky_action_passed_as_law_avoids_review_and_changes_economy()` |
| `test_risky_decree_is_scheduled_for_court_but_effect_is_active_now` | function | `tests/test_politics_enactment.py:179` | `def test_risky_decree_is_scheduled_for_court_but_effect_is_active_now()` |
| `test_support_effects_clamp_to_bounds_and_log_actual_delta` | function | `tests/test_politics_enactment.py:513` | `def test_support_effects_clamp_to_bounds_and_log_actual_delta()` |
| `test_support_effects_sum_deterministically_across_actions_and_roundtrip` | function | `tests/test_politics_enactment.py:572` | `def test_support_effects_sum_deterministically_across_actions_and_roundtrip()` |
| `_data` | function | `tests/test_politics_factions.py:24` | `def _data()` |
| `_debuff` | function | `tests/test_politics_factions.py:32` | `def _debuff(data, faction, index)` |
| `_faction` | function | `tests/test_politics_factions.py:28` | `def _faction(data, key)` |
| `test_coup_catalog_parses_probability_formula_and_outcomes` | function | `tests/test_politics_factions.py:119` | `def test_coup_catalog_parses_probability_formula_and_outcomes()` |
| `test_coup_validation_rejects_broken_schema` | function | `tests/test_politics_factions.py:394` | `def test_coup_validation_rejects_broken_schema(mutator, match)` |
| `test_factions_catalog_parses_scales_thresholds_and_debuff_levels` | function | `tests/test_politics_factions.py:36` | `def test_factions_catalog_parses_scales_thresholds_and_debuff_levels()` |
| `test_factions_validation_rejects_broken_schema` | function | `tests/test_politics_factions.py:296` | `def test_factions_validation_rejects_broken_schema(mutator, match)` |
| `_capture_draw` | function | `tests/test_politics_overview_ui.py:43` | `def _capture_draw(monkeypatch, screen, app)` |
| `_click_button` | function | `tests/test_politics_overview_ui.py:34` | `def _click_button(screen, button)` |
| `_open_politics` | function | `tests/test_politics_overview_ui.py:23` | `def _open_politics(app)` |
| `_tab_button` | function | `tests/test_politics_overview_ui.py:30` | `def _tab_button(screen, key)` |
| `spy_bar` | function | `tests/test_politics_overview_ui.py:56` | `def spy_bar(surface, rect, ratio, fill_color)` |
| `spy_icon` | function | `tests/test_politics_overview_ui.py:60` | `def spy_icon(surface, name)` |
| `spy_section` | function | `tests/test_politics_overview_ui.py:64` | `def spy_section(surface, fonts, pos, text, width)` |
| `spy_text` | function | `tests/test_politics_overview_ui.py:52` | `def spy_text(surface, text)` |
| `test_all_politics_tabs_render_without_state_assets_and_placeholders` | function | `tests/test_politics_overview_ui.py:425` | `def test_all_politics_tabs_render_without_state_assets_and_placeholders(app, start_game, monkeypatch, tmp_path)` |
| `test_coup_notification_and_reports_after_successful_end_turn` | function | `tests/test_politics_overview_ui.py:259` | `def test_coup_notification_and_reports_after_successful_end_turn(app, start_game, monkeypatch)` |
| `test_coup_tab_shows_risk_funding_and_last_attempt` | function | `tests/test_politics_overview_ui.py:199` | `def test_coup_tab_shows_risk_funding_and_last_attempt(app, start_game, monkeypatch)` |
| `test_faction_entries_update_from_support_and_level_thresholds` | function | `tests/test_politics_overview_ui.py:79` | `def test_faction_entries_update_from_support_and_level_thresholds(app, start_game)` |
| `test_faction_reports_defaults_extreme_and_save_roundtrip` | function | `tests/test_politics_overview_ui.py:333` | `def test_faction_reports_defaults_extreme_and_save_roundtrip()` |
| `test_factions_tab_draws_cards_debuffs_and_icons` | function | `tests/test_politics_overview_ui.py:131` | `def test_factions_tab_draws_cards_debuffs_and_icons(app, start_game, monkeypatch)` |
| `test_factions_tab_empty_list_and_no_state_are_safe` | function | `tests/test_politics_overview_ui.py:168` | `def test_factions_tab_empty_list_and_no_state_are_safe(app, start_game, monkeypatch)` |
| `test_failed_coup_reports_and_notification_use_ok_color` | function | `tests/test_politics_overview_ui.py:301` | `def test_failed_coup_reports_and_notification_use_ok_color(app, start_game, monkeypatch)` |
| `test_new_screen_and_report_texts_are_parsed_and_validated` | function | `tests/test_politics_overview_ui.py:449` | `def test_new_screen_and_report_texts_are_parsed_and_validated()` |
| `test_tab_buttons_switch_accessibility_and_labels_fit` | function | `tests/test_politics_overview_ui.py:388` | `def test_tab_buttons_switch_accessibility_and_labels_fit(app, start_game)` |
| `_expected_support` | function | `tests/test_politics_support.py:20` | `def _expected_support()` |
| `_set_all_people` | function | `tests/test_politics_support.py:247` | `def _set_all_people(state, value)` |
| `test_adjust_support_respects_bounds_and_rejects_bad_input` | function | `tests/test_politics_support.py:93` | `def test_adjust_support_respects_bounds_and_rejects_bad_input()` |
| `test_broken_support_sections_are_rejected_on_load` | function | `tests/test_politics_support.py:226` | `def test_broken_support_sections_are_rejected_on_load(mutator, match)` |
| `test_four_year_recalculation_clamps_at_bounds_and_logs_actual_result` | function | `tests/test_politics_support.py:368` | `def test_four_year_recalculation_clamps_at_bounds_and_logs_actual_result()` |
| `test_four_year_recalculation_grows_shrinks_and_keeps_action_only_scales` | function | `tests/test_politics_support.py:290` | `def test_four_year_recalculation_grows_shrinks_and_keeps_action_only_scales()` |
| `test_four_year_recalculation_is_deterministic_and_survives_save_load` | function | `tests/test_politics_support.py:414` | `def test_four_year_recalculation_is_deterministic_and_survives_save_load()` |
| `test_four_year_recalculation_never_changes_army_or_synod` | function | `tests/test_politics_support.py:466` | `def test_four_year_recalculation_never_changes_army_or_synod()` |
| `test_four_year_recalculation_runs_exactly_every_48_turns` | function | `tests/test_politics_support.py:252` | `def test_four_year_recalculation_runs_exactly_every_48_turns()` |
| `test_four_year_recalculation_uses_equal_votes_with_weights_from_json` | function | `tests/test_politics_support.py:335` | `def test_four_year_recalculation_uses_equal_votes_with_weights_from_json()` |
| `test_new_game_gets_initial_support_values_from_json` | function | `tests/test_politics_support.py:24` | `def test_new_game_gets_initial_support_values_from_json()` |
| `test_old_save_without_support_section_migrates_to_initial_values` | function | `tests/test_politics_support.py:142` | `def test_old_save_without_support_section_migrates_to_initial_values()` |
| `test_player_actions_change_army_and_synod_support_and_it_persists` | function | `tests/test_politics_support.py:493` | `def test_player_actions_change_army_and_synod_support_and_it_persists()` |
| `test_regular_turns_do_not_recalculate_army_or_synod_support` | function | `tests/test_politics_support.py:441` | `def test_regular_turns_do_not_recalculate_army_or_synod_support()` |
| `test_support_helpers_match_catalog_defaults` | function | `tests/test_politics_support.py:233` | `def test_support_helpers_match_catalog_defaults()` |
| `test_support_scales_roundtrip_through_save_payload` | function | `tests/test_politics_support.py:118` | `def test_support_scales_roundtrip_through_save_payload()` |
| `test_support_values_are_clamped_and_normalized_to_json_keys` | function | `tests/test_politics_support.py:55` | `def test_support_values_are_clamped_and_normalized_to_json_keys()` |
| `_capture_draw` | function | `tests/test_politics_support_ui.py:21` | `def _capture_draw(monkeypatch, screen, app)` |
| `_open_screen` | function | `tests/test_politics_support_ui.py:14` | `def _open_screen(app)` |
| `spy_bar` | function | `tests/test_politics_support_ui.py:34` | `def spy_bar(surface, rect, ratio, fill_color)` |
| `spy_icon` | function | `tests/test_politics_support_ui.py:38` | `def spy_icon(surface, name)` |
| `spy_section` | function | `tests/test_politics_support_ui.py:42` | `def spy_section(surface, fonts, pos, text, width)` |
| `spy_text` | function | `tests/test_politics_support_ui.py:30` | `def spy_text(surface, text)` |
| `spy_text` | function | `tests/test_politics_support_ui.py:202` | `def spy_text(surface, text)` |
| `test_politics_screen_draws_all_labels_values_and_icons` | function | `tests/test_politics_support_ui.py:119` | `def test_politics_screen_draws_all_labels_values_and_icons(app, start_game, monkeypatch)` |
| `test_politics_screen_entries_follow_support_json` | function | `tests/test_politics_support_ui.py:57` | `def test_politics_screen_entries_follow_support_json(app, start_game)` |
| `test_politics_screen_is_reachable_by_hotkey_and_renders_headless` | function | `tests/test_politics_support_ui.py:217` | `def test_politics_screen_is_reachable_by_hotkey_and_renders_headless(app, start_game, press, tmp_path, monkeypatch)` |
| `test_politics_screen_updates_after_actions_and_four_year_recalculation` | function | `tests/test_politics_support_ui.py:146` | `def test_politics_screen_updates_after_actions_and_four_year_recalculation(app, start_game, monkeypatch)` |
| `test_politics_screen_without_state_shows_no_game_and_renders` | function | `tests/test_politics_support_ui.py:189` | `def test_politics_screen_without_state_shows_no_game_and_renders(app, monkeypatch)` |
| `_court_screen` | function | `tests/test_politics_ui.py:18` | `def _court_screen(app)` |
| `_prepare_state` | function | `tests/test_politics_ui.py:11` | `def _prepare_state(app)` |
| `_rulings` | function | `tests/test_politics_ui.py:26` | `def _rulings(app)` |
| `spy_fitted` | function | `tests/test_politics_ui.py:114` | `def spy_fitted(surface, text)` |
| `spy_text` | function | `tests/test_politics_ui.py:110` | `def spy_text(surface, text)` |
| `spy_text` | function | `tests/test_politics_ui.py:172` | `def spy_text(surface, text)` |
| `spy_text` | function | `tests/test_politics_ui.py:201` | `def spy_text(surface, text)` |
| `test_court_decision_notification_follows_latest_ruling` | function | `tests/test_politics_ui.py:138` | `def test_court_decision_notification_follows_latest_ruling(app, start_game, monkeypatch)` |
| `test_court_tab_draws_statuses_decisions_and_scrolls` | function | `tests/test_politics_ui.py:100` | `def test_court_tab_draws_statuses_decisions_and_scrolls(app, start_game, monkeypatch)` |
| `test_court_tab_lists_statuses_and_judicial_decisions` | function | `tests/test_politics_ui.py:42` | `def test_court_tab_lists_statuses_and_judicial_decisions(app, start_game)` |
| `test_court_tab_renders_without_state_and_with_empty_docket` | function | `tests/test_politics_ui.py:185` | `def test_court_tab_renders_without_state_and_with_empty_docket(app, start_game, monkeypatch)` |
| `_complete` | function | `tests/test_projects.py:17` | `def _complete(state, key, province_key, target)` |
| `test_build_project_charges_gold_and_mana_and_blocks_invalid` | function | `tests/test_projects.py:216` | `def test_build_project_charges_gold_and_mana_and_blocks_invalid()` |
| `test_catalog_has_tabs_groups_paid_buildings_and_unique_icons` | function | `tests/test_projects.py:28` | `def test_catalog_has_tabs_groups_paid_buildings_and_unique_icons()` |
| `test_completed_projects_apply_player_buffs_and_manpower` | function | `tests/test_projects.py:297` | `def test_completed_projects_apply_player_buffs_and_manpower()` |
| `test_enemy_projects_debuff_target_and_tick_stability` | function | `tests/test_projects.py:352` | `def test_enemy_projects_debuff_target_and_tick_stability()` |
| `test_price_text_formats_money_mana_and_both` | function | `tests/test_projects.py:119` | `def test_price_text_formats_money_mana_and_both()` |
| `test_project_parser_rejects_free_invalid_and_unassigned_content` | function | `tests/test_projects.py:129` | `def test_project_parser_rejects_free_invalid_and_unassigned_content()` |
| `test_projects_no_game_tabs_buttons_and_quantity_field_fit` | function | `tests/test_projects.py:744` | `def test_projects_no_game_tabs_buttons_and_quantity_field_fit(app)` |
| `test_projects_roundtrip_old_save_migration_and_validation` | function | `tests/test_projects.py:418` | `def test_projects_roundtrip_old_save_migration_and_validation()` |
| `test_projects_screen_tabs_scroll_build_and_recruit` | function | `tests/test_projects.py:494` | `def test_projects_screen_tabs_scroll_build_and_recruit(app, start_game)` |
| `test_projects_screen_without_game_and_army_camp_grid` | function | `tests/test_projects.py:705` | `def test_projects_screen_without_game_and_army_camp_grid(app)` |
| `_drawn_texts` | function | `tests/test_projects_recruit_quantity.py:31` | `def _drawn_texts(app, screen)` |
| `_open_recruitment` | function | `tests/test_projects_recruit_quantity.py:13` | `def _open_recruitment(app, start_game)` |
| `_unit_item` | function | `tests/test_projects_recruit_quantity.py:22` | `def _unit_item(screen, key)` |
| `test_projects_quantity_click_on_bar_does_not_recruit_and_resets` | function | `tests/test_projects_recruit_quantity.py:210` | `def test_projects_quantity_click_on_bar_does_not_recruit_and_resets(app, start_game, click)` |
| `test_projects_quantity_controls_field_steps_and_escape` | function | `tests/test_projects_recruit_quantity.py:67` | `def test_projects_quantity_controls_field_steps_and_escape(app, start_game, click, press)` |
| `test_projects_quantity_disabled_without_game_and_on_other_tabs` | function | `tests/test_projects_recruit_quantity.py:47` | `def test_projects_quantity_disabled_without_game_and_on_other_tabs(app)` |
| `test_projects_quantity_headless_render_with_focus_and_scroll` | function | `tests/test_projects_recruit_quantity.py:242` | `def test_projects_quantity_headless_render_with_focus_and_scroll(app, start_game, click)` |
| `test_projects_recruit_cards_show_scaled_facts_and_reason` | function | `tests/test_projects_recruit_quantity.py:168` | `def test_projects_recruit_cards_show_scaled_facts_and_reason(app, start_game, click)` |
| `test_projects_recruit_multiple_from_ui_scales_cost_people_and_instances` | function | `tests/test_projects_recruit_quantity.py:122` | `def test_projects_recruit_multiple_from_ui_scales_cost_people_and_instances(app, start_game, click)` |
| `wrapper` | function | `tests/test_projects_recruit_quantity.py:35` | `def wrapper(surface, text)` |
| `test_autosave_uses_auto_slot` | function | `tests/test_saves.py:84` | `def test_autosave_uses_auto_slot(data_dir)` |
| `test_broken_settings_fall_back_to_defaults` | function | `tests/test_saves.py:197` | `def test_broken_settings_fall_back_to_defaults(data_dir)` |
| `test_broken_state_is_reported` | function | `tests/test_saves.py:136` | `def test_broken_state_is_reported(data_dir)` |
| `test_corrupted_json_is_reported_and_skipped` | function | `tests/test_saves.py:114` | `def test_corrupted_json_is_reported_and_skipped(data_dir)` |
| `test_invalid_slot_name_is_rejected` | function | `tests/test_saves.py:106` | `def test_invalid_slot_name_is_rejected(data_dir)` |
| `test_list_get_latest_and_delete` | function | `tests/test_saves.py:68` | `def test_list_get_latest_and_delete(data_dir)` |
| `test_missing_save_raises` | function | `tests/test_saves.py:101` | `def test_missing_save_raises(data_dir)` |
| `test_new_interface_phases_roundtrip` | function | `tests/test_saves.py:52` | `def test_new_interface_phases_roundtrip(data_dir)` |
| `test_no_temporary_files_remain` | function | `tests/test_saves.py:161` | `def test_no_temporary_files_remain(data_dir)` |
| `test_non_finite_money_metadata_is_safe` | function | `tests/test_saves.py:209` | `def test_non_finite_money_metadata_is_safe(data_dir)` |
| `test_overwrite_replaces_state` | function | `tests/test_saves.py:92` | `def test_overwrite_replaces_state(data_dir)` |
| `test_save_load_roundtrip_keeps_state_and_phase` | function | `tests/test_saves.py:31` | `def test_save_load_roundtrip_keeps_state_and_phase(data_dir)` |
| `test_save_repository_can_use_custom_directory` | function | `tests/test_saves.py:173` | `def test_save_repository_can_use_custom_directory(tmp_path)` |
| `test_settings_ignore_non_boolean_fullscreen` | function | `tests/test_saves.py:203` | `def test_settings_ignore_non_boolean_fullscreen(data_dir)` |
| `test_settings_roundtrip` | function | `tests/test_saves.py:166` | `def test_settings_roundtrip(data_dir)` |
| `test_settings_store_can_use_custom_path` | function | `tests/test_saves.py:189` | `def test_settings_store_can_use_custom_path(tmp_path)` |
| `test_unknown_phase_falls_back_to_map` | function | `tests/test_saves.py:147` | `def test_unknown_phase_falls_back_to_map(data_dir)` |
| `test_write_json_atomic_removes_temporary_file_on_error` | function | `tests/test_saves.py:221` | `def test_write_json_atomic_removes_temporary_file_on_error(tmp_path)` |
| `test_write_json_atomic_replaces_file` | function | `tests/test_saves.py:231` | `def test_write_json_atomic_replaces_file(tmp_path)` |
| `test_wrong_version_is_reported` | function | `tests/test_saves.py:124` | `def test_wrong_version_is_reported(data_dir)` |
| `_without_faction_debuffs` | function | `tests/test_state.py:245` | `def _without_faction_debuffs(state)` |
| `test_construction_can_run_in_many_provinces_without_slot_limit` | function | `tests/test_state.py:126` | `def test_construction_can_run_in_many_provinces_without_slot_limit()` |
| `test_construction_takes_turns_and_completes_development` | function | `tests/test_state.py:100` | `def test_construction_takes_turns_and_completes_development()` |
| `test_curse_hits_chosen_nation_instantly` | function | `tests/test_state.py:379` | `def test_curse_hits_chosen_nation_instantly()` |
| `test_curse_requires_a_foreign_target` | function | `tests/test_state.py:399` | `def test_curse_requires_a_foreign_target()` |
| `test_date_label_cycles_years` | function | `tests/test_state.py:239` | `def test_date_label_cycles_years()` |
| `test_develop_recruit_and_spell_change_state` | function | `tests/test_state.py:68` | `def test_develop_recruit_and_spell_change_state()` |
| `test_end_turn_collects_taxes_pays_upkeep_and_sets_reports` | function | `tests/test_state.py:48` | `def test_end_turn_collects_taxes_pays_upkeep_and_sets_reports()` |
| `test_every_unit_requires_people_of_known_estates` | function | `tests/test_state.py:25` | `def test_every_unit_requires_people_of_known_estates()` |
| `test_initial_metrics_have_exactly_three_fields` | function | `tests/test_state.py:16` | `def test_initial_metrics_have_exactly_three_fields()` |
| `test_initial_reports_are_computed_from_state` | function | `tests/test_state.py:41` | `def test_initial_reports_are_computed_from_state()` |
| `test_legacy_province_without_construction_field_loads` | function | `tests/test_state.py:196` | `def test_legacy_province_without_construction_field_loads()` |
| `test_legacy_save_without_magic_fields_loads` | function | `tests/test_state.py:206` | `def test_legacy_save_without_magic_fields_loads()` |
| `test_living_mana_ritual_resists_hostile_sorcery` | function | `tests/test_state.py:253` | `def test_living_mana_ritual_resists_hostile_sorcery()` |
| `test_multiple_recruit_is_all_or_nothing_and_reports_scaled_costs` | function | `tests/test_state.py:474` | `def test_multiple_recruit_is_all_or_nothing_and_reports_scaled_costs()` |
| `test_multiple_recruit_rejects_non_positive_and_non_integer_counts` | function | `tests/test_state.py:516` | `def test_multiple_recruit_rejects_non_positive_and_non_integer_counts()` |
| `test_multiple_recruit_scales_costs_and_adds_all_units` | function | `tests/test_state.py:443` | `def test_multiple_recruit_scales_costs_and_adds_all_units()` |
| `test_prayer_blesses_army_and_mana_regen` | function | `tests/test_state.py:300` | `def test_prayer_blesses_army_and_mana_regen()` |
| `test_prayer_blessing_changes_income_and_expires` | function | `tests/test_state.py:284` | `def test_prayer_blessing_changes_income_and_expires()` |
| `test_ritual_charges_upkeep_and_keeps_residual_effect` | function | `tests/test_state.py:317` | `def test_ritual_charges_upkeep_and_keeps_residual_effect()` |
| `test_ritual_is_interrupted_when_upkeep_cannot_be_paid` | function | `tests/test_state.py:361` | `def test_ritual_is_interrupted_when_upkeep_cannot_be_paid()` |
| `test_second_construction_in_same_province_is_blocked` | function | `tests/test_state.py:147` | `def test_second_construction_in_same_province_is_blocked()` |
| `test_serialization_rejects_broken_payloads` | function | `tests/test_state.py:232` | `def test_serialization_rejects_broken_payloads(mutator)` |
| `test_sorcery_debuffs_enemy_income_and_army_until_expired` | function | `tests/test_state.py:407` | `def test_sorcery_debuffs_enemy_income_and_army_until_expired()` |
| `test_state_serialization_roundtrip_keeps_everything` | function | `tests/test_state.py:172` | `def test_state_serialization_roundtrip_keeps_everything()` |
| `test_tax_rate_is_clamped` | function | `tests/test_state.py:164` | `def test_tax_rate_is_clamped()` |
| `_keys` | function | `tests/test_story.py:11` | `def _keys(slides)` |
| `spy` | function | `tests/test_story.py:201` | `def spy(kind, name, width, height)` |
| `test_healthy_state_has_no_alarm_slides` | function | `tests/test_story.py:114` | `def test_healthy_state_has_no_alarm_slides()` |
| `test_high_taxes_and_low_mana_add_alarm_slides` | function | `tests/test_story.py:98` | `def test_high_taxes_and_low_mana_add_alarm_slides()` |
| `test_hostile_neighbour_adds_alarm_slide` | function | `tests/test_story.py:155` | `def test_hostile_neighbour_adds_alarm_slide()` |
| `test_intro_slides_use_nine_illustrated_prologue_panels` | function | `tests/test_story.py:15` | `def test_intro_slides_use_nine_illustrated_prologue_panels()` |
| `test_low_manpower_adds_alarm_slide` | function | `tests/test_story.py:107` | `def test_low_manpower_adds_alarm_slide()` |
| `test_low_treasury_adds_alarm_slide` | function | `tests/test_story.py:91` | `def test_low_treasury_adds_alarm_slide()` |
| `test_neighbours_slide_shows_rulers_and_last_actions` | function | `tests/test_story.py:134` | `def test_neighbours_slide_shows_rulers_and_last_actions()` |
| `test_prologue_panels_are_cut_from_the_source_grid` | function | `tests/test_story.py:48` | `def test_prologue_panels_are_cut_from_the_source_grid()` |
| `test_report_slides_include_chronicle_and_metrics` | function | `tests/test_story.py:69` | `def test_report_slides_include_chronicle_and_metrics()` |
| `test_rival_population_can_trigger_alarm` | function | `tests/test_story.py:127` | `def test_rival_population_can_trigger_alarm()` |
| `test_story_illustrations_use_real_coats_for_foreign_powers` | function | `tests/test_story.py:162` | `def test_story_illustrations_use_real_coats_for_foreign_powers(app)` |
| `test_story_screen_draws_configured_panel_image` | function | `tests/test_story.py:197` | `def test_story_screen_draws_configured_panel_image(app, monkeypatch)` |
| `test_strong_neighbour_adds_alarm_slide` | function | `tests/test_story.py:149` | `def test_strong_neighbour_adds_alarm_slide()` |
| `test_turn_slides_is_the_single_entry_point` | function | `tests/test_story.py:120` | `def test_turn_slides_is_the_single_entry_point()` |
| `test_all_orders_apply_and_render_combined_effects` | function | `tests/test_strategy.py:185` | `def test_all_orders_apply_and_render_combined_effects()` |
| `test_apply_orders_changes_metrics_and_relation` | function | `tests/test_strategy.py:66` | `def test_apply_orders_changes_metrics_and_relation()` |
| `test_broken_strategy_payload_is_rejected` | function | `tests/test_strategy.py:168` | `def test_broken_strategy_payload_is_rejected(mutator)` |
| `test_effects_are_described_for_each_direction` | function | `tests/test_strategy.py:55` | `def test_effects_are_described_for_each_direction()` |
| `test_expanded_orders_have_unique_icons_and_paid_costs` | function | `tests/test_strategy.py:175` | `def test_expanded_orders_have_unique_icons_and_paid_costs()` |
| `test_invalid_strategy_requests_are_rejected` | function | `tests/test_strategy.py:45` | `def test_invalid_strategy_requests_are_rejected()` |
| `test_military_orders_reduce_raid_damage` | function | `tests/test_strategy.py:95` | `def test_military_orders_reduce_raid_damage()` |
| `test_orders_are_reset_after_end_turn` | function | `tests/test_strategy.py:84` | `def test_orders_are_reset_after_end_turn()` |
| `test_orders_toggle_without_budget_limit` | function | `tests/test_strategy.py:24` | `def test_orders_toggle_without_budget_limit()` |
| `test_strategy_is_serialized_and_legacy_payload_gets_defaults` | function | `tests/test_strategy.py:126` | `def test_strategy_is_serialized_and_legacy_payload_gets_defaults()` |
| `test_truce_disables_ai_raids` | function | `tests/test_strategy.py:114` | `def test_truce_disables_ai_raids()` |
| `_assert_fitted` | function | `tests/test_text_fit.py:18` | `def _assert_fitted(text, rect, fitted)` |
| `_capture_draw` | function | `tests/test_text_fit.py:25` | `def _capture_draw(monkeypatch, app, callback)` |
| `_words` | function | `tests/test_text_fit.py:14` | `def _words(text)` |
| `draw_army` | function | `tests/test_text_fit.py:99` | `def draw_army()` |
| `draw_diplomacy` | function | `tests/test_text_fit.py:221` | `def draw_diplomacy()` |
| `draw_magic` | function | `tests/test_text_fit.py:129` | `def draw_magic()` |
| `draw_nations` | function | `tests/test_text_fit.py:199` | `def draw_nations()` |
| `draw_tab` | function | `tests/test_text_fit.py:153` | `def draw_tab(tab_key)` |
| `draw_world` | function | `tests/test_text_fit.py:240` | `def draw_world()` |
| `test_army_unit_descriptions_and_costs_fit` | function | `tests/test_text_fit.py:95` | `def test_army_unit_descriptions_and_costs_fit(app, start_game, monkeypatch)` |
| `test_fit_text_line_shrinks_long_title_without_ellipsis` | function | `tests/test_text_fit.py:79` | `def test_fit_text_line_shrinks_long_title_without_ellipsis()` |
| `test_fit_wrapped_text_shrinks_font_instead_of_truncating` | function | `tests/test_text_fit.py:40` | `def test_fit_wrapped_text_shrinks_font_instead_of_truncating()` |
| `test_fit_wrapped_text_truncates_only_when_no_space_left` | function | `tests/test_text_fit.py:60` | `def test_fit_wrapped_text_truncates_only_when_no_space_left()` |
| `test_magic_descriptions_fit_while_scrolling` | function | `tests/test_text_fit.py:125` | `def test_magic_descriptions_fit_while_scrolling(app, start_game, monkeypatch)` |
| `test_nation_descriptions_and_agendas_fit_everywhere` | function | `tests/test_text_fit.py:189` | `def test_nation_descriptions_and_agendas_fit_everywhere(app, start_game, monkeypatch)` |
| `test_project_descriptions_fit_on_all_tabs` | function | `tests/test_text_fit.py:149` | `def test_project_descriptions_fit_on_all_tabs(app, start_game, monkeypatch)` |
| `wrapper` | function | `tests/test_text_fit.py:29` | `def wrapper(surface, text, fonts, color, rect)` |
| `_assert_fits` | function | `tests/test_ui_buttons.py:25` | `def _assert_fits(app, button, where)` |
| `_assert_screen_buttons` | function | `tests/test_ui_buttons.py:35` | `def _assert_screen_buttons(app, name, label)` |
| `_iter_buttons` | function | `tests/test_ui_buttons.py:14` | `def _iter_buttons(value)` |
| `test_all_screen_and_pause_button_labels_fit` | function | `tests/test_ui_buttons.py:44` | `def test_all_screen_and_pause_button_labels_fit(app, start_game)` |
| `test_dynamic_states_buttons_fit` | function | `tests/test_ui_buttons.py:126` | `def test_dynamic_states_buttons_fit(app, start_game)` |
| `test_economy_and_map_dynamic_labels_fit` | function | `tests/test_ui_buttons.py:59` | `def test_economy_and_map_dynamic_labels_fit(app, start_game)` |
| `test_laws_screen_dynamic_labels_fit` | function | `tests/test_ui_buttons.py:213` | `def test_laws_screen_dynamic_labels_fit(app, start_game)` |
| `test_politics_tabs_and_faction_cards_keep_labels_fitting` | function | `tests/test_ui_buttons.py:269` | `def test_politics_tabs_and_faction_cards_keep_labels_fitting(app, start_game)` |
| `test_projects_screen_dynamic_labels_fit` | function | `tests/test_ui_buttons.py:163` | `def test_projects_screen_dynamic_labels_fit(app, start_game)` |
| `test_screens_without_active_game_keep_buttons_disabled_and_fitting` | function | `tests/test_ui_buttons.py:245` | `def test_screens_without_active_game_keep_buttons_disabled_and_fitting(app)` |
| `test_boolean_and_text_validation` | function | `tests/test_validation.py:51` | `def test_boolean_and_text_validation()` |
| `test_integer_rejects_bool_and_fraction` | function | `tests/test_validation.py:41` | `def test_integer_rejects_bool_and_fraction()` |
| `test_mapping_and_sequence_shape` | function | `tests/test_validation.py:61` | `def test_mapping_and_sequence_shape()` |
| `test_number_accepts_finite_values_and_bounds` | function | `tests/test_validation.py:20` | `def test_number_accepts_finite_values_and_bounds()` |
| `test_number_rejects_non_finite_values` | function | `tests/test_validation.py:36` | `def test_number_rejects_non_finite_values(value)` |
| `test_number_rejects_non_numbers` | function | `tests/test_validation.py:30` | `def test_number_rejects_non_numbers(value)` |
| `test_require_keys_reports_missing_fields` | function | `tests/test_validation.py:84` | `def test_require_keys_reports_missing_fields()` |
| `test_require_string_values_can_allow_empty` | function | `tests/test_validation.py:90` | `def test_require_string_values_can_allow_empty()` |
| `test_string_sequence_checks_every_item` | function | `tests/test_validation.py:75` | `def test_string_sequence_checks_every_item()` |

