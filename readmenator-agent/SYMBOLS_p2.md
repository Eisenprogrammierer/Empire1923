# Symbols (page 2 of 5)
Previous: [SYMBOLS.md](SYMBOLS.md)

| Symbol | Kind | File:Line | Signature |
|--------|------|-----------|-----------|
| `world_to_screen` | method | `game/mapping/mapview/core.py:139` | `def world_to_screen(self, base_chart, nx, ny)` |
| `zoom_at` | method | `game/mapping/mapview/core.py:157` | `def zoom_at(self, factor, anchor, base_chart)` |
| `zoom_at` | method | `game/mapping/mapview/core.py:228` | `def zoom_at(self, factor, anchor, base_chart)` |
| `zoom_by` | method | `game/mapping/mapview/core.py:179` | `def zoom_by(self, factor, base_chart)` |
| `_jagged_points` | function | `game/mapping/mapview/geometry.py:146` | `def _jagged_points(points, seed, spacing, amplitude)` |
| `_noise` | function | `game/mapping/mapview/geometry.py:127` | `def _noise(seed, index)` |
| `_seed_for_key` | function | `game/mapping/mapview/geometry.py:135` | `def _seed_for_key(key, points)` |
| `dashed_line` | function | `game/mapping/mapview/geometry.py:235` | `def dashed_line(surface, color, start, end)` |
| `fit_chart` | function | `game/mapping/mapview/geometry.py:52` | `def fit_chart(rect)` |
| `jagged_polygon` | function | `game/mapping/mapview/geometry.py:222` | `def jagged_polygon(chart, points, key)` |
| `jagged_shape` | function | `game/mapping/mapview/geometry.py:204` | `def jagged_shape(points, key)` |
| `point` | function | `game/mapping/mapview/geometry.py:66` | `def point(chart, nx, ny)` |
| `point_in_polygon` | function | `game/mapping/mapview/geometry.py:87` | `def point_in_polygon(pos, shape)` |
| `point_on_land` | function | `game/mapping/mapview/geometry.py:105` | `def point_on_land(chart, pos, land_shapes, land_holes)` |
| `polygon` | function | `game/mapping/mapview/geometry.py:75` | `def polygon(chart, points)` |
| `shade` | function | `game/mapping/mapview/geometry.py:18` | `def shade(color, factor)` |
| `smooth` | function | `game/mapping/mapview/geometry.py:24` | `def smooth(points, iterations)` |
| `_backdrop_world` | function | `game/mapping/mapview/scene.py:401` | `def _backdrop_world()` |
| `_build_land_mask` | function | `game/mapping/mapview/scene.py:213` | `def _build_land_mask(chart, land_shapes, land_holes)` |
| `_draw_land_borders` | function | `game/mapping/mapview/scene.py:365` | `def _draw_land_borders(surface, chart, dest, mask_piece, region_shapes, selected, order)` |
| `_draw_relief_sprite` | function | `game/mapping/mapview/scene.py:634` | `def _draw_relief_sprite(surface, chart, fonts, sprite, x, y, width)` |
| `_fallback_sprite_rect` | function | `game/mapping/mapview/scene.py:620` | `def _fallback_sprite_rect(chart, x, y, width)` |
| `_local_points` | function | `game/mapping/mapview/scene.py:174` | `def _local_points(chart, shape)` |
| `_mix_color` | function | `game/mapping/mapview/scene.py:256` | `def _mix_color(first, second, ratio)` |
| `_region_tint_layer` | function | `game/mapping/mapview/scene.py:277` | `def _region_tint_layer(region_shapes, tints, selected, order, mask)` |
| `_scaled_world_slice` | function | `game/mapping/mapview/scene.py:354` | `def _scaled_world_slice(world_surface, src, dest)` |
| `_solid_land_texture` | function | `game/mapping/mapview/scene.py:267` | `def _solid_land_texture(mask)` |
| `_sprite_rect` | function | `game/mapping/mapview/scene.py:43` | `def _sprite_rect(chart, sprite, x, y, width)` |
| `_store_cache` | function | `game/mapping/mapview/scene.py:207` | `def _store_cache(cache, key, value)` |
| `_tinted_copy` | function | `game/mapping/mapview/scene.py:248` | `def _tinted_copy(source, color)` |
| `_world_mask` | function | `game/mapping/mapview/scene.py:244` | `def _world_mask(land_shapes, land_holes)` |
| `_world_slice_rect` | function | `game/mapping/mapview/scene.py:323` | `def _world_slice_rect(chart, clip)` |
| `clear_map_cache` | function | `game/mapping/mapview/scene.py:198` | `def clear_map_cache()` |
| `draw_backdrop` | function | `game/mapping/mapview/scene.py:427` | `def draw_backdrop(surface, chart)` |
| `draw_fog` | function | `game/mapping/mapview/scene.py:543` | `def draw_fog(surface, chart, region_shapes, visibility)` |
| `draw_land` | function | `game/mapping/mapview/scene.py:483` | `def draw_land(surface, chart)` |
| `draw_neatline` | function | `game/mapping/mapview/scene.py:165` | `def draw_neatline(surface, chart)` |
| `draw_relief` | function | `game/mapping/mapview/scene.py:662` | `def draw_relief(surface, chart, fonts)` |
| `draw_roads` | function | `game/mapping/mapview/scene.py:680` | `def draw_roads(surface, centers, roads)` |
| `draw_sea` | function | `game/mapping/mapview/scene.py:63` | `def draw_sea(surface, chart, fonts, sea_labels)` |
| `draw_sea_labels` | function | `game/mapping/mapview/scene.py:149` | `def draw_sea_labels(surface, chart, fonts, sea_labels)` |
| `has_backdrop` | function | `game/mapping/mapview/scene.py:421` | `def has_backdrop()` |
| `CourtRules` | class | `game/politics/actions.py:200` | `class CourtRules` |
| `PoliticalAction` | class | `game/politics/actions.py:251` | `class PoliticalAction` |
| `PoliticsCatalog` | class | `game/politics/actions.py:271` | `class PoliticsCatalog` |
| `RecalculationRules` | class | `game/politics/actions.py:171` | `class RecalculationRules` |
| `SupportCategory` | class | `game/politics/actions.py:149` | `class SupportCategory` |
| `SupportInstitution` | class | `game/politics/actions.py:159` | `class SupportInstitution` |
| `SupportRules` | class | `game/politics/actions.py:185` | `class SupportRules` |
| `_collect_icons` | function | `game/politics/actions.py:830` | `def _collect_icons(value, counter)` |
| `_parse_action` | function | `game/politics/actions.py:703` | `def _parse_action(raw, where, support, court)` |
| `_parse_action_effects` | function | `game/politics/actions.py:677` | `def _parse_action_effects(raw, where, support)` |
| `_parse_actions` | function | `game/politics/actions.py:790` | `def _parse_actions(raw, support, court)` |
| `_parse_catalog` | function | `game/politics/actions.py:862` | `def _parse_catalog(data)` |
| `_parse_court` | function | `game/politics/actions.py:610` | `def _parse_court(raw, support)` |
| `_parse_recalculation` | function | `game/politics/actions.py:438` | `def _parse_recalculation(raw, where, institution_order, elected, minimum, maximum)` |
| `_parse_screen` | function | `game/politics/actions.py:324` | `def _parse_screen(raw)` |
| `_parse_support` | function | `game/politics/actions.py:516` | `def _parse_support(raw)` |
| `_parse_support_changes` | function | `game/politics/actions.py:576` | `def _parse_support_changes(raw, where, support)` |
| `_parse_support_institutions` | function | `game/politics/actions.py:382` | `def _parse_support_institutions(raw, where, order, people_order, minimum, maximum)` |
| `_parse_support_people` | function | `game/politics/actions.py:347` | `def _parse_support_people(raw, where, order, minimum, maximum)` |
| `_parse_text_section` | function | `game/politics/actions.py:306` | `def _parse_text_section(raw, keys, where)` |
| `_reject_unknown` | function | `game/politics/actions.py:298` | `def _reject_unknown(data, allowed, where)` |
| `_validate_icon_limits` | function | `game/politics/actions.py:846` | `def _validate_icon_limits(data)` |
| `action` | method | `game/politics/actions.py:292` | `def action(self, key)` |
| `action_keys` | method | `game/politics/actions.py:287` | `def action_keys(self)` |
| `actions_for_mode` | function | `game/politics/actions.py:912` | `def actions_for_mode(mode)` |
| `build_context` | function | `game/politics/actions.py:950` | `def build_context(state)` |
| `initial_support_institutions` | function | `game/politics/actions.py:940` | `def initial_support_institutions()` |
| `initial_support_people` | function | `game/politics/actions.py:930` | `def initial_support_people()` |
| `roll` | method | `game/politics/actions.py:216` | `def roll(self, action_key, enacted_turn, review_turn)` |
| `should_overturn` | method | `game/politics/actions.py:233` | `def should_overturn(self, action_key, risk, enacted_turn, review_turn)` |
| `Decision` | class | `game/politics/decisions.py:300` | `class Decision` |
| `_affordability_reason` | function | `game/politics/decisions.py:330` | `def _affordability_reason(state, money_cost, mana_cost)` |
| `_army_decisions` | function | `game/politics/decisions.py:442` | `def _army_decisions(state)` |
| `_execute_funding` | function | `game/politics/decisions.py:684` | `def _execute_funding(state, decision)` |
| `_execute_purchase` | function | `game/politics/decisions.py:646` | `def _execute_purchase(state, item)` |
| `_format_cost` | function | `game/politics/decisions.py:316` | `def _format_cost(money, mana)` |
| `_funding_decisions` | function | `game/politics/decisions.py:501` | `def _funding_decisions(state, step)` |
| `_parse_decisions` | function | `game/politics/decisions.py:136` | `def _parse_decisions(data)` |
| `_parse_effect` | function | `game/politics/decisions.py:45` | `def _parse_effect(key, raw)` |
| `_parse_purchase_items` | function | `game/politics/decisions.py:90` | `def _parse_purchase_items(data)` |
| `_province_decisions` | function | `game/politics/decisions.py:406` | `def _province_decisions(state)` |
| `_purchase_decisions` | function | `game/politics/decisions.py:590` | `def _purchase_decisions(state)` |
| `_spell_decisions` | function | `game/politics/decisions.py:475` | `def _spell_decisions(state)` |
| `_spend` | function | `game/politics/decisions.py:342` | `def _spend(state, money_cost, mana_cost)` |
| `_tax_decisions` | function | `game/politics/decisions.py:355` | `def _tax_decisions(state)` |
| `_tax_income_at` | function | `game/politics/decisions.py:351` | `def _tax_income_at(state, rate)` |
| `available_decisions` | function | `game/politics/decisions.py:615` | `def available_decisions(state)` |
| `category_icon` | function | `game/politics/decisions.py:281` | `def category_icon(category)` |
| `enabled_decisions` | function | `game/politics/decisions.py:640` | `def enabled_decisions(state)` |
| `execute_decision` | function | `game/politics/decisions.py:721` | `def execute_decision(state, decision)` |
| `CoupOutcome` | class | `game/politics/factions/catalog.py:162` | `class CoupOutcome` |
| `CoupProbabilityRules` | class | `game/politics/factions/catalog.py:147` | `class CoupProbabilityRules` |
| `CoupRules` | class | `game/politics/factions/catalog.py:172` | `class CoupRules` |
| `FactionDebuff` | class | `game/politics/factions/catalog.py:97` | `class FactionDebuff` |
| `FactionDefinition` | class | `game/politics/factions/catalog.py:108` | `class FactionDefinition` |
| `FactionRules` | class | `game/politics/factions/catalog.py:134` | `class FactionRules` |
| `FactionTexts` | class | `game/politics/factions/catalog.py:119` | `class FactionTexts` |
| `FactionThresholds` | class | `game/politics/factions/catalog.py:88` | `class FactionThresholds` |
| `_parse_coup_probability` | function | `game/politics/factions/catalog.py:448` | `def _parse_coup_probability(raw, where)` |
| `_parse_faction_effects` | function | `game/politics/factions/catalog.py:218` | `def _parse_faction_effects(raw, where)` |
| `_parse_other_support_weights` | function | `game/politics/factions/catalog.py:516` | `def _parse_other_support_weights(raw, where, support)` |
| `_parse_outcome` | function | `game/politics/factions/catalog.py:415` | `def _parse_outcome(raw, where, support, messages)` |
| `_parse_outcome_rules` | function | `game/politics/factions/catalog.py:404` | `def _parse_outcome_rules(raw, where)` |
| `_parse_outcome_support` | function | `game/politics/factions/catalog.py:370` | `def _parse_outcome_support(raw, where, support)` |
| `_parse_thresholds` | function | `game/politics/factions/catalog.py:191` | `def _parse_thresholds(raw, where, minimum, maximum)` |
| `_reject_unknown` | function | `game/politics/factions/catalog.py:183` | `def _reject_unknown(data, allowed, where)` |
| `parse_coup` | function | `game/politics/factions/catalog.py:541` | `def parse_coup(raw, where, support, factions, messages)` |
| `parse_factions` | function | `game/politics/factions/catalog.py:235` | `def parse_factions(raw, where, support)` |
| `CoupAttempt` | class | `game/politics/factions/coup.py:41` | `class CoupAttempt` |
| `_fraction` | function | `game/politics/factions/coup.py:57` | `def _fraction(value, minimum, maximum)` |
| `_parse_attempt` | function | `game/politics/factions/coup.py:155` | `def _parse_attempt(raw, where, rules, factions, current_turn)` |
| `clamp_probability` | function | `game/politics/factions/coup.py:66` | `def clamp_probability(value, rules)` |
| `coup_probability` | function | `game/politics/factions/coup.py:74` | `def coup_probability(rules, factions, support_rules)` |
| `coup_roll` | function | `game/politics/factions/coup.py:117` | `def coup_roll(faction, turn)` |
| `coup_threshold` | function | `game/politics/factions/coup.py:51` | `def coup_threshold(rules)` |
| `serialize_coup_state` | function | `game/politics/factions/coup.py:127` | `def serialize_coup_state(attempted_factions, last_attempt, rule_effects)` |
| `validate_coup_state` | function | `game/politics/factions/coup.py:210` | `def validate_coup_state(raw, rules, factions, current_turn)` |
| `GameStateFactionsMixin` | class | `game/politics/factions/state.py:94` | `class GameStateFactionsMixin` |
| `_coup_rules` | method | `game/politics/factions/state.py:192` | `def _coup_rules(self)` |
| `_faction_rules` | method | `game/politics/factions/state.py:97` | `def _faction_rules(self)` |
| `_format_report_number` | function | `game/politics/factions/state.py:31` | `def _format_report_number(value)` |
| `_format_report_percent` | function | `game/politics/factions/state.py:40` | `def _format_report_percent(value)` |
| `_highest_discontent_faction` | method | `game/politics/factions/state.py:222` | `def _highest_discontent_faction(self, candidates)` |
| `_sync_coup_attempts` | method | `game/politics/factions/state.py:210` | `def _sync_coup_attempts(self)` |
| `active_debuff_for` | function | `game/politics/factions/state.py:63` | `def active_debuff_for(faction, discontent)` |
| `clamp_discontent` | function | `game/politics/factions/state.py:46` | `def clamp_discontent(value, rules)` |
| `coup_attempt_report_line` | method | `game/politics/factions/state.py:417` | `def coup_attempt_report_line(self)` |
| `coup_probability_for` | method | `game/politics/factions/state.py:254` | `def coup_probability_for(self, faction_key)` |
| `coup_risk_faction` | method | `game/politics/factions/state.py:236` | `def coup_risk_faction(self)` |
| `coup_threshold` | method | `game/politics/factions/state.py:195` | `def coup_threshold(self)` |
| `coup_trigger_faction` | method | `game/politics/factions/state.py:243` | `def coup_trigger_faction(self)` |
| `current_coup_risk` | method | `game/politics/factions/state.py:272` | `def current_coup_risk(self)` |
| `discontent_faction_count` | method | `game/politics/factions/state.py:166` | `def discontent_faction_count(self)` |
| `discontent_for_support` | function | `game/politics/factions/state.py:55` | `def discontent_for_support(rules, faction, support)` |
| `ensure_faction_state` | method | `game/politics/factions/state.py:180` | `def ensure_faction_state(self)` |
| `expected_faction_state` | function | `game/politics/factions/state.py:75` | `def expected_faction_state(rules, support_people)` |
| `extreme_discontent_factions` | method | `game/politics/factions/state.py:200` | `def extreme_discontent_factions(self)` |
| `faction_coup_risk_report_line` | method | `game/politics/factions/state.py:398` | `def faction_coup_risk_report_line(self)` |
| `faction_debuff_entries` | method | `game/politics/factions/state.py:134` | `def faction_debuff_entries(self)` |
| `faction_debuff_for` | method | `game/politics/factions/state.py:126` | `def faction_debuff_for(self, key)` |
| `faction_debuff_report_line` | method | `game/politics/factions/state.py:363` | `def faction_debuff_report_line(self)` |
| `faction_debuffs` | method | `game/politics/factions/state.py:147` | `def faction_debuffs(self)` |
| `faction_definition` | method | `game/politics/factions/state.py:100` | `def faction_definition(self, key)` |
| `faction_discontent_report_line` | method | `game/politics/factions/state.py:380` | `def faction_discontent_report_line(self)` |
| `faction_discontent_value` | method | `game/politics/factions/state.py:109` | `def faction_discontent_value(self, key)` |
| `faction_discontents` | method | `game/politics/factions/state.py:118` | `def faction_discontents(self)` |
| `faction_effect_bonus` | method | `game/politics/factions/state.py:345` | `def faction_effect_bonus(self, effect)` |
| `faction_effect_multiplier` | method | `game/politics/factions/state.py:335` | `def faction_effect_multiplier(self, effect)` |
| `faction_level` | method | `game/politics/factions/state.py:152` | `def faction_level(self, key)` |
| `faction_state_report_lines` | method | `game/politics/factions/state.py:441` | `def faction_state_report_lines(self)` |
| `political_stability_per_turn` | method | `game/politics/factions/state.py:353` | `def political_stability_per_turn(self)` |
| `resolve_coup_if_due` | method | `game/politics/factions/state.py:280` | `def resolve_coup_if_due(self)` |
| `FundingRules` | class | `game/politics/institutions.py:96` | `class FundingRules` |
| `InstitutionCard` | class | `game/politics/institutions.py:156` | `class InstitutionCard` |
| `InstitutionCatalog` | class | `game/politics/institutions.py:219` | `class InstitutionCatalog` |
| `InstitutionFact` | class | `game/politics/institutions.py:140` | `class InstitutionFact` |
| `InstitutionFunding` | class | `game/politics/institutions.py:127` | `class InstitutionFunding` |
| `InstitutionGroup` | class | `game/politics/institutions.py:197` | `class InstitutionGroup` |
| `InstitutionTab` | class | `game/politics/institutions.py:207` | `class InstitutionTab` |
| `_format_effect_number` | function | `game/politics/institutions.py:638` | `def _format_effect_number(value)` |
| `_format_people` | function | `game/politics/institutions.py:632` | `def _format_people(value)` |
| `_parse_card` | function | `game/politics/institutions.py:444` | `def _parse_card(raw, where)` |
| `_parse_catalog` | function | `game/politics/institutions.py:581` | `def _parse_catalog(data)` |
| `_parse_fact` | function | `game/politics/institutions.py:277` | `def _parse_fact(raw, where)` |
| `_parse_funding` | function | `game/politics/institutions.py:414` | `def _parse_funding(raw, where)` |
| `_parse_funding_rules` | function | `game/politics/institutions.py:289` | `def _parse_funding_rules(raw)` |
| `_parse_group` | function | `game/politics/institutions.py:506` | `def _parse_group(raw, where)` |
| `_parse_screen` | function | `game/politics/institutions.py:263` | `def _parse_screen(raw)` |
| `_parse_tab` | function | `game/politics/institutions.py:542` | `def _parse_tab(raw, where)` |
| `build_context` | function | `game/politics/institutions.py:799` | `def build_context(state)` |
| `card` | method | `game/politics/institutions.py:252` | `def card(self, key)` |
| `clamp_funding_level` | function | `game/politics/institutions.py:654` | `def clamp_funding_level(level)` |
| `default_funding_levels` | function | `game/politics/institutions.py:647` | `def default_funding_levels()` |
| `funded_cards` | method | `game/politics/institutions.py:241` | `def funded_cards(self)` |
| `funding_card_facts` | function | `game/politics/institutions.py:785` | `def funding_card_facts(card, level)` |
| `funding_effect_text` | function | `game/politics/institutions.py:714` | `def funding_effect_text(card, level)` |
| `funding_effects` | function | `game/politics/institutions.py:675` | `def funding_effects(levels)` |
| `funding_expense_reduction` | function | `game/politics/institutions.py:706` | `def funding_expense_reduction(levels)` |
| `funding_level_text` | function | `game/politics/institutions.py:743` | `def funding_level_text(card, level)` |
| `funding_mana_bonus` | function | `game/politics/institutions.py:694` | `def funding_mana_bonus(levels)` |
| `funding_status_text` | function | `game/politics/institutions.py:754` | `def funding_status_text(card, level)` |
| `funding_upkeep` | function | `game/politics/institutions.py:661` | `def funding_upkeep(levels)` |
| `funding_upkeep_text` | function | `game/politics/institutions.py:772` | `def funding_upkeep_text(card, level)` |
| `render` | method | `game/politics/institutions.py:146` | `def render(self, context)` |
| `rendered` | method | `game/politics/institutions.py:170` | `def rendered(self, context, funding_level)` |
| `tab` | method | `game/politics/institutions.py:227` | `def tab(self, key)` |
| `tab_keys` | method | `game/politics/institutions.py:236` | `def tab_keys(self)` |
| `upkeep_for` | method | `game/politics/institutions.py:133` | `def upkeep_for(self, level)` |
| `ActiveLaw` | class | `game/politics/laws/catalog.py:257` | `class ActiveLaw` |
| `LawBill` | class | `game/politics/laws/catalog.py:177` | `class LawBill` |
| `LawDefinition` | class | `game/politics/laws/catalog.py:341` | `class LawDefinition` |
| `LawSection` | class | `game/politics/laws/catalog.py:330` | `class LawSection` |
| `LawsCatalog` | class | `game/politics/laws/catalog.py:400` | `class LawsCatalog` |
| `__post_init__` | method | `game/politics/laws/catalog.py:190` | `def __post_init__(self)` |
| `__post_init__` | method | `game/politics/laws/catalog.py:264` | `def __post_init__(self)` |
| `_check_requires_cycles` | function | `game/politics/laws/catalog.py:520` | `def _check_requires_cycles(laws)` |
| `_collect_icons` | function | `game/politics/laws/catalog.py:834` | `def _collect_icons(data, sections, laws)` |
| `_parse_catalog` | function | `game/politics/laws/catalog.py:864` | `def _parse_catalog(data)` |
| `_parse_effects` | function | `game/politics/laws/catalog.py:626` | `def _parse_effects(raw, where)` |
| `_parse_initial_active` | function | `game/politics/laws/catalog.py:818` | `def _parse_initial_active(raw, law_order)` |
| `_parse_law` | function | `game/politics/laws/catalog.py:694` | `def _parse_law(raw, where, section_order)` |
| `_parse_laws` | function | `game/politics/laws/catalog.py:783` | `def _parse_laws(raw, section_order)` |
| `_parse_relation_list` | function | `game/politics/laws/catalog.py:470` | `def _parse_relation_list(raw, where, law_key)` |
| `_parse_relations` | function | `game/politics/laws/catalog.py:466` | `def _parse_relations(raw)` |
| `_parse_review_period` | function | `game/politics/laws/catalog.py:604` | `def _parse_review_period(risk, review_turns, where)` |
| `_parse_screen` | function | `game/politics/laws/catalog.py:462` | `def _parse_screen(raw)` |
| `_parse_sections` | function | `game/politics/laws/catalog.py:569` | `def _parse_sections(raw)` |
| `_parse_text_section` | function | `game/politics/laws/catalog.py:452` | `def _parse_text_section(raw, keys, where)` |
| `_reject_unknown` | function | `game/politics/laws/catalog.py:444` | `def _reject_unknown(data, allowed, where)` |
| `_validate_initial_relations` | function | `game/politics/laws/catalog.py:547` | `def _validate_initial_relations(initial, laws)` |
| `_validate_relations` | function | `game/politics/laws/catalog.py:485` | `def _validate_relations(laws)` |
| `action` | method | `game/politics/laws/catalog.py:211` | `def action(self)` |
| `action` | method | `game/politics/laws/catalog.py:280` | `def action(self)` |
| `build_context` | function | `game/politics/laws/catalog.py:917` | `def build_context(state)` |
| `conflicts_with` | method | `game/politics/laws/catalog.py:383` | `def conflicts_with(self, other)` |
| `effect_scale` | method | `game/politics/laws/catalog.py:285` | `def effect_scale(self)` |
| `effect_scale` | method | `game/politics/laws/catalog.py:378` | `def effect_scale(self, turns_active)` |
| `from_dict` | method | `game/politics/laws/catalog.py:233` | `def from_dict(cls, data)` |
| `from_dict` | method | `game/politics/laws/catalog.py:303` | `def from_dict(cls, data)` |
| `has_effects` | method | `game/politics/laws/catalog.py:368` | `def has_effects(self)` |
| `initial_active_keys` | method | `game/politics/laws/catalog.py:438` | `def initial_active_keys(self)` |
| `initial_active_law_keys` | function | `game/politics/laws/catalog.py:904` | `def initial_active_law_keys()` |
| `initial_active_laws` | function | `game/politics/laws/catalog.py:910` | `def initial_active_laws(turn)` |
| `is_repeal` | method | `game/politics/laws/catalog.py:217` | `def is_repeal(self)` |
| `law` | method | `game/politics/laws/catalog.py:419` | `def law(self, key)` |
| `law_keys` | method | `game/politics/laws/catalog.py:414` | `def law_keys(self)` |
| `laws_in_section` | method | `game/politics/laws/catalog.py:429` | `def laws_in_section(self, section_key)` |
| `needs` | method | `game/politics/laws/catalog.py:388` | `def needs(self, other)` |
| `section` | method | `game/politics/laws/catalog.py:424` | `def section(self, key)` |
| `synergizes_with` | method | `game/politics/laws/catalog.py:393` | `def synergizes_with(self, other)` |
| `to_dict` | method | `game/politics/laws/catalog.py:222` | `def to_dict(self)` |
| `to_dict` | method | `game/politics/laws/catalog.py:293` | `def to_dict(self)` |
| `visit` | function | `game/politics/laws/catalog.py:526` | `def visit(key)` |
| `EffectStrength` | class | `game/politics/laws/consequences.py:94` | `class EffectStrength` |
| `OneTimeEffects` | class | `game/politics/laws/consequences.py:46` | `class OneTimeEffects` |
| `_parse_manpower_map` | function | `game/politics/laws/consequences.py:166` | `def _parse_manpower_map(raw, where)` |
| `_parse_number_map` | function | `game/politics/laws/consequences.py:142` | `def _parse_number_map(raw, where, allowed)` |
| `_reject_unknown` | function | `game/politics/laws/consequences.py:134` | `def _reject_unknown(data, allowed, where)` |
| `is_constant` | method | `game/politics/laws/consequences.py:103` | `def is_constant(self)` |
| `is_empty` | method | `game/politics/laws/consequences.py:57` | `def is_empty(self)` |
| `multiplier` | method | `game/politics/laws/consequences.py:108` | `def multiplier(self, turns_active)` |
| `parse_effect_strength` | function | `game/politics/laws/consequences.py:255` | `def parse_effect_strength(raw, where)` |
| `parse_one_time_effects` | function | `game/politics/laws/consequences.py:184` | `def parse_one_time_effects(raw, where)` |
| `to_dict` | method | `game/politics/laws/consequences.py:70` | `def to_dict(self)` |
| `to_dict` | method | `game/politics/laws/consequences.py:122` | `def to_dict(self)` |
| `_active_law_entries` | function | `game/politics/laws/effects.py:17` | `def _active_law_entries(active_laws)` |
| `law_rule_effect` | function | `game/politics/laws/effects.py:55` | `def law_rule_effect(state, rule)` |
| `law_rule_totals` | function | `game/politics/laws/effects.py:41` | `def law_rule_totals(active_laws)` |
| `unit_modifier_value` | function | `game/politics/laws/effects.py:61` | `def unit_modifier_value(state, unit_key, stat)` |
| `unit_stat_multiplier` | function | `game/politics/laws/effects.py:80` | `def unit_stat_multiplier(state, unit_key, stat)` |
| `_expected_review_turns` | function | `game/politics/laws/state.py:268` | `def _expected_review_turns(bill)` |
| `_law_key` | function | `game/politics/laws/state.py:45` | `def _law_key(item)` |
| `_record_to_active` | function | `game/politics/laws/state.py:23` | `def _record_to_active(item)` |
| `_record_to_bill` | function | `game/politics/laws/state.py:34` | `def _record_to_bill(item)` |
| `active_complement_law` | function | `game/politics/laws/state.py:130` | `def active_complement_law(law_key, active_laws)` |
| `active_conflict_law` | function | `game/politics/laws/state.py:55` | `def active_conflict_law(law_key, active_laws)` |
| `active_dependent_law` | function | `game/politics/laws/state.py:115` | `def active_dependent_law(law_key, active_laws)` |
| `advance_active_laws` | function | `game/politics/laws/state.py:350` | `def advance_active_laws(active_laws)` |
| `initial_laws_state` | function | `game/politics/laws/state.py:358` | `def initial_laws_state(turn)` |
| `missing_required_law` | function | `game/politics/laws/state.py:100` | `def missing_required_law(law_key, active_laws)` |
| `normalize_active_laws` | function | `game/politics/laws/state.py:148` | `def normalize_active_laws(raw)` |
| `normalize_law_bills` | function | `game/politics/laws/state.py:181` | `def normalize_law_bills(raw, active_laws)` |
| `normalize_laws_state` | function | `game/politics/laws/state.py:340` | `def normalize_laws_state(active_laws, law_bills)` |
| `parse_active_laws` | function | `game/politics/laws/state.py:224` | `def parse_active_laws(raw, turn)` |
| `parse_law_bills` | function | `game/politics/laws/state.py:279` | `def parse_law_bills(raw, active_laws, turn)` |
| `pending_conflict_law` | function | `game/politics/laws/state.py:77` | `def pending_conflict_law(law_key, law_bills)` |
| `InflationRules` | class | `game/politics/projects/catalog.py:264` | `class InflationRules` |
| `ProjectBuilding` | class | `game/politics/projects/catalog.py:278` | `class ProjectBuilding` |
| `ProjectCatalog` | class | `game/politics/projects/catalog.py:331` | `class ProjectCatalog` |
| `ProjectGroup` | class | `game/politics/projects/catalog.py:307` | `class ProjectGroup` |
| `ProjectRules` | class | `game/politics/projects/catalog.py:210` | `class ProjectRules` |
| `ProjectTab` | class | `game/politics/projects/catalog.py:318` | `class ProjectTab` |
| `_parse_building` | function | `game/politics/projects/catalog.py:619` | `def _parse_building(raw, where, rules)` |
| `_parse_catalog` | function | `game/politics/projects/catalog.py:662` | `def _parse_catalog(data)` |
| `_parse_effects` | function | `game/politics/projects/catalog.py:573` | `def _parse_effects(raw, where)` |
| `_parse_inflation` | function | `game/politics/projects/catalog.py:525` | `def _parse_inflation(raw)` |
| `_parse_rules` | function | `game/politics/projects/catalog.py:381` | `def _parse_rules(raw)` |
| `_parse_screen` | function | `game/politics/projects/catalog.py:372` | `def _parse_screen(raw)` |
| `_parse_text_section` | function | `game/politics/projects/catalog.py:564` | `def _parse_text_section(raw, keys, where)` |
| `_validate_effect_caps` | function | `game/politics/projects/catalog.py:607` | `def _validate_effect_caps(effects, rules, where)` |
| `groups_for` | method | `game/politics/projects/catalog.py:366` | `def groups_for(self, tab_key)` |
| `is_action` | method | `game/politics/projects/catalog.py:300` | `def is_action(self)` |
| `is_enemy` | method | `game/politics/projects/catalog.py:294` | `def is_enemy(self)` |
| `tab` | method | `game/politics/projects/catalog.py:344` | `def tab(self, key)` |
| `tab_keys` | method | `game/politics/projects/catalog.py:353` | `def tab_keys(self)` |
| `tab_of_kind` | method | `game/politics/projects/catalog.py:358` | `def tab_of_kind(self, kind)` |
| `completed_project_count` | function | `game/politics/projects/inflation.py:28` | `def completed_project_count(state)` |
| `inflated_money` | function | `game/politics/projects/inflation.py:72` | `def inflated_money(state, base_cost)` |
| `inflated_price` | function | `game/politics/projects/inflation.py:80` | `def inflated_price(state, money, mana)` |
| `inflation_multiplier` | function | `game/politics/projects/inflation.py:66` | `def inflation_multiplier(state)` |
| `inflation_parts` | function | `game/politics/projects/inflation.py:36` | `def inflation_parts(state)` |
| `inflation_rate` | function | `game/politics/projects/inflation.py:60` | `def inflation_rate(state)` |
| `_format_number` | function | `game/politics/projects/operations.py:29` | `def _format_number(value)` |
| `_manpower_effect_text` | function | `game/politics/projects/operations.py:73` | `def _manpower_effect_text(amounts)` |
| `_province_map` | function | `game/politics/projects/operations.py:119` | `def _province_map(state)` |
| `active_records` | function | `game/politics/projects/operations.py:123` | `def active_records(state)` |
| `build_context` | function | `game/politics/projects/operations.py:498` | `def build_context(state)` |
| `build_project` | function | `game/politics/projects/operations.py:356` | `def build_project(state, building_key, province_key, target)` |
| `building_record` | function | `game/politics/projects/operations.py:206` | `def building_record(state, province_key, building_key)` |
| `completed_count` | function | `game/politics/projects/operations.py:200` | `def completed_count(state)` |
| `completed_keys` | function | `game/politics/projects/operations.py:194` | `def completed_keys(state)` |
| `cost_text` | function | `game/politics/projects/operations.py:55` | `def cost_text(building, state)` |
| `effect_text` | function | `game/politics/projects/operations.py:82` | `def effect_text(building)` |
| `enemy_effect` | function | `game/politics/projects/operations.py:163` | `def enemy_effect(state, target, name)` |
| `manpower_gain` | function | `game/politics/projects/operations.py:179` | `def manpower_gain(state)` |
| `normalize_projects` | function | `game/politics/projects/operations.py:228` | `def normalize_projects(raw, province_keys)` |
| `player_effect` | function | `game/politics/projects/operations.py:145` | `def player_effect(state, name)` |
| `price_text` | function | `game/politics/projects/operations.py:36` | `def price_text(money, mana)` |
| `project_block_reason` | function | `game/politics/projects/operations.py:312` | `def project_block_reason(state, building_key, province_key, target)` |
| `project_growth_events` | function | `game/politics/projects/operations.py:480` | `def project_growth_events(state)` |
| `project_price` | function | `game/politics/projects/operations.py:49` | `def project_price(state, building)` |
| `project_status` | function | `game/politics/projects/operations.py:219` | `def project_status(state, province_key, building_key)` |
| `tick_projects` | function | `game/politics/projects/operations.py:404` | `def tick_projects(state)` |
| `turns_text` | function | `game/politics/projects/operations.py:67` | `def turns_text(building)` |
| `validate_projects` | function | `game/politics/projects/operations.py:260` | `def validate_projects(raw, province_keys)` |
| `_apply_effects` | function | `game/politics/strategy.py:162` | `def _apply_effects(state, key, effects)` |
| `_effect_context` | function | `game/politics/strategy.py:43` | `def _effect_context(effects)` |
| `allocate` | function | `game/politics/strategy.py:96` | `def allocate(state, key, delta)` |
| `apply_strategy_orders` | function | `game/politics/strategy.py:235` | `def apply_strategy_orders(state)` |
| `cost_text` | function | `game/politics/strategy.py:78` | `def cost_text(key)` |
| `detail_for` | function | `game/politics/strategy.py:259` | `def detail_for(key)` |
| `effect_text` | function | `game/politics/strategy.py:153` | `def effect_text(state, key)` |
| `icon_for` | function | `game/politics/strategy.py:37` | `def icon_for(key)` |
| `label_for` | function | `game/politics/strategy.py:265` | `def label_for(key)` |
| `reset_strategy_orders` | function | `game/politics/strategy.py:147` | `def reset_strategy_orders(state)` |
| `set_target` | function | `game/politics/strategy.py:138` | `def set_target(state, key)` |
| `target_label` | function | `game/politics/strategy.py:252` | `def target_label(state)` |
| `App` | class | `game/presentation/app.py:45` | `class App` |
| `__init__` | method | `game/presentation/app.py:48` | `def __init__(self)` |
| `_after_intro` | method | `game/presentation/app.py:224` | `def _after_intro(self)` |
| `_after_reports` | method | `game/presentation/app.py:238` | `def _after_reports(self)` |
| `_build_pause_buttons` | method | `game/presentation/app.py:151` | `def _build_pause_buttons(self)` |
| `_create_display` | method | `game/presentation/app.py:120` | `def _create_display(self)` |
| `_draw` | method | `game/presentation/app.py:695` | `def _draw(self)` |
| `_draw_nav` | method | `game/presentation/app.py:572` | `def _draw_nav(self, surface)` |
| `_draw_pause` | method | `game/presentation/app.py:656` | `def _draw_pause(self, surface)` |
| `_draw_topbar` | method | `game/presentation/app.py:510` | `def _draw_topbar(self, surface)` |
| `_handle_events` | method | `game/presentation/app.py:328` | `def _handle_events(self)` |
| `_handle_global_click` | method | `game/presentation/app.py:428` | `def _handle_global_click(self, pos)` |
| `_metric_chips` | method | `game/presentation/app.py:465` | `def _metric_chips(self)` |
| `_nav_item_rects` | method | `game/presentation/app.py:492` | `def _nav_item_rects(self)` |
| `_nav_key` | method | `game/presentation/app.py:383` | `def _nav_key(key)` |
| `_open_laws` | method | `game/presentation/app.py:388` | `def _open_laws(self)` |
| `_quit` | method | `game/presentation/app.py:322` | `def _quit(self)` |
| `_resume` | method | `game/presentation/app.py:310` | `def _resume(self)` |
| `_save_phase` | method | `game/presentation/app.py:253` | `def _save_phase(self)` |
| `_sync_topbar_laws_button` | method | `game/presentation/app.py:419` | `def _sync_topbar_laws_button(self)` |
| `_to_menu` | method | `game/presentation/app.py:317` | `def _to_menu(self)` |
| `_to_saves` | method | `game/presentation/app.py:313` | `def _to_saves(self)` |
| `_topbar_laws_rect` | method | `game/presentation/app.py:394` | `def _topbar_laws_rect(self)` |
| `_try_autosave` | method | `game/presentation/app.py:256` | `def _try_autosave(self)` |
| `_update` | method | `game/presentation/app.py:460` | `def _update(self, dt)` |
| `content_rect` | method | `game/presentation/app.py:109` | `def content_rect(self)` |
| `continue_game` | method | `game/presentation/app.py:292` | `def continue_game(self)` |
| `end_turn` | method | `game/presentation/app.py:242` | `def end_turn(self)` |
| `go` | method | `game/presentation/app.py:186` | `def go(self, name)` |
| `has_saves` | method | `game/presentation/app.py:303` | `def has_saves(self)` |
| `load_slot` | method | `game/presentation/app.py:277` | `def load_slot(self, slot)` |
| `new_game` | method | `game/presentation/app.py:197` | `def new_game(self)` |
| `run` | method | `game/presentation/app.py:716` | `def run(self)` |
| `save_slot` | method | `game/presentation/app.py:264` | `def save_slot(self, slot)` |
| `set_fullscreen` | method | `game/presentation/app.py:132` | `def set_fullscreen(self, value)` |
| `show_story` | method | `game/presentation/app.py:212` | `def show_story(self, slides, on_complete)` |
| `show_turn_reports` | method | `game/presentation/app.py:227` | `def show_turn_reports(self)` |
| `toggle_fullscreen` | method | `game/presentation/app.py:146` | `def toggle_fullscreen(self)` |
| `_crop` | function | `game/presentation/assets.py:201` | `def _crop(name, rect)` |
| `_fit_size` | function | `game/presentation/assets.py:324` | `def _fit_size(source, max_w, max_h)` |
| `_grain` | function | `game/presentation/assets.py:690` | `def _grain(size, radius, alpha)` |
| `_icon_candidates` | function | `game/presentation/assets.py:234` | `def _icon_candidates(name)` |
| `_rounded_mask` | function | `game/presentation/assets.py:591` | `def _rounded_mask(size, radius)` |
| `_scaled_coat` | function | `game/presentation/assets.py:359` | `def _scaled_coat(name, max_w, max_h, filename)` |
| `_scaled_icon` | function | `game/presentation/assets.py:266` | `def _scaled_icon(name, max_w, max_h, color)` |
| `_scaled_sprite` | function | `game/presentation/assets.py:342` | `def _scaled_sprite(kind, name, max_w, max_h)` |
| `_source_sprite` | function | `game/presentation/assets.py:332` | `def _source_sprite(kind, name)` |
| `asset_path` | function | `game/presentation/assets.py:65` | `def asset_path(name)` |
| `button_margins` | function | `game/presentation/assets.py:795` | `def button_margins(width)` |
| `clear_cache` | function | `game/presentation/assets.py:71` | `def clear_cache()` |
| `coat` | function | `game/presentation/assets.py:145` | `def coat(name, filename)` |
| `coat_file` | function | `game/presentation/assets.py:125` | `def coat_file(name, filename)` |
| `cover` | function | `game/presentation/assets.py:559` | `def cover(name, size)` |
| `decision_icon` | function | `game/presentation/assets.py:195` | `def decision_icon(category, icon)` |
| `diplomacy_icon` | function | `game/presentation/assets.py:189` | `def diplomacy_icon(key, icon)` |
| `draw_button` | function | `game/presentation/assets.py:803` | `def draw_button(surface, rect)` |
| `draw_card` | function | `game/presentation/assets.py:626` | `def draw_card(surface, name, rect)` |
| `draw_coat` | function | `game/presentation/assets.py:441` | `def draw_coat(surface, name, rect)` |
| `draw_coat_card` | function | `game/presentation/assets.py:492` | `def draw_coat_card(surface, name, rect)` |
| `draw_cover` | function | `game/presentation/assets.py:606` | `def draw_cover(surface, name, rect)` |
| `draw_grain` | function | `game/presentation/assets.py:715` | `def draw_grain(surface, rect)` |
| `draw_gui` | function | `game/presentation/assets.py:428` | `def draw_gui(surface, name, rect)` |
| `draw_icon` | function | `game/presentation/assets.py:295` | `def draw_icon(surface, name, rect)` |
| `draw_scroll` | function | `game/presentation/assets.py:834` | `def draw_scroll(surface, name, rect)` |
| `draw_sprite` | function | `game/presentation/assets.py:390` | `def draw_sprite(surface, kind, name, rect)` |
| `draw_tile` | function | `game/presentation/assets.py:415` | `def draw_tile(surface, name, rect)` |
| `exists` | function | `game/presentation/assets.py:119` | `def exists(name)` |
| `fit_sprite` | function | `game/presentation/assets.py:384` | `def fit_sprite(kind, name, width, height)` |
| `gui` | function | `game/presentation/assets.py:225` | `def gui(name)` |
| `icon` | function | `game/presentation/assets.py:251` | `def icon(name)` |
| `nation_icon` | function | `game/presentation/assets.py:159` | `def nation_icon(name, icon)` |
| `nation_sprite` | function | `game/presentation/assets.py:165` | `def nation_sprite(name, sprite)` |
| `nine_slice` | function | `game/presentation/assets.py:734` | `def nine_slice(name, src_rect, size, margins)` |
| `overlay` | function | `game/presentation/assets.py:665` | `def overlay(surface, rect, color)` |
| `raw` | function | `game/presentation/assets.py:89` | `def raw(name)` |
| `scaled` | function | `game/presentation/assets.py:541` | `def scaled(name, size)` |
| `spell_icon` | function | `game/presentation/assets.py:177` | `def spell_icon(key, icon)` |
| `strategy_icon` | function | `game/presentation/assets.py:183` | `def strategy_icon(key, icon)` |
| `tile` | function | `game/presentation/assets.py:216` | `def tile(name)` |
| `unit_icon` | function | `game/presentation/assets.py:171` | `def unit_icon(key, icon)` |
| `Fonts` | class | `game/presentation/ui/drawing.py:28` | `class Fonts` |
| `__init__` | method | `game/presentation/ui/drawing.py:31` | `def __init__(self)` |
| `draw_bar` | function | `game/presentation/ui/drawing.py:238` | `def draw_bar(surface, rect, ratio, fill_color, background)` |
| `draw_gui_or_placeholder` | function | `game/presentation/ui/drawing.py:120` | `def draw_gui_or_placeholder(surface, fonts, name, rect)` |
| `draw_hatch` | function | `game/presentation/ui/drawing.py:72` | `def draw_hatch(surface, rect, color, step)` |
| `draw_icon_or_placeholder` | function | `game/presentation/ui/drawing.py:202` | `def draw_icon_or_placeholder(surface, fonts, name, rect)` |
| `draw_panel` | function | `game/presentation/ui/drawing.py:55` | `def draw_panel(surface, rect, fill, border, radius, width)` |
| `draw_placeholder` | function | `game/presentation/ui/drawing.py:89` | `def draw_placeholder(surface, fonts, rect, label, color, font_size)` |
| `draw_scroll_or_placeholder` | function | `game/presentation/ui/drawing.py:174` | `def draw_scroll_or_placeholder(surface, fonts, name, rect)` |
| `draw_tile_or_placeholder` | function | `game/presentation/ui/drawing.py:147` | `def draw_tile_or_placeholder(surface, fonts, name, rect)` |
| `find_cyrillic_font` | function | `game/presentation/ui/drawing.py:16` | `def find_cyrillic_font()` |
| `format_number` | function | `game/presentation/ui/drawing.py:49` | `def format_number(value)` |
| `get` | method | `game/presentation/ui/drawing.py:37` | `def get(self, size, bold)` |
| `sprite_label` | function | `game/presentation/ui/drawing.py:114` | `def sprite_label(name)` |
| `FittedText` | class | `game/presentation/ui/text.py:79` | `class FittedText` |
| `__init__` | method | `game/presentation/ui/text.py:82` | `def __init__(self, font, font_size, lines, line_gap)` |
| `draw` | method | `game/presentation/ui/text.py:124` | `def draw(self, surface, color, rect)` |
| `draw_fitted_text` | function | `game/presentation/ui/text.py:185` | `def draw_fitted_text(surface, text, fonts, color, rect)` |
| `draw_text` | function | `game/presentation/ui/text.py:17` | `def draw_text(surface, text, font, color, pos, anchor)` |
| `draw_wrapped` | function | `game/presentation/ui/text.py:234` | `def draw_wrapped(surface, text, font, color, rect, line_gap)` |
| `ellipsize` | function | `game/presentation/ui/text.py:33` | `def ellipsize(text, font, max_width)` |
| `fit_text_line` | function | `game/presentation/ui/text.py:213` | `def fit_text_line(text, fonts, max_width)` |
| `fit_wrapped_text` | function | `game/presentation/ui/text.py:144` | `def fit_wrapped_text(text, fonts, max_width, max_height)` |
| `height` | method | `game/presentation/ui/text.py:107` | `def height(self)` |
| `is_truncated` | method | `game/presentation/ui/text.py:113` | `def is_truncated(self)` |
| `line_height` | method | `game/presentation/ui/text.py:95` | `def line_height(self)` |
| `text` | method | `game/presentation/ui/text.py:119` | `def text(self)` |
| `width` | method | `game/presentation/ui/text.py:101` | `def width(self)` |
| `wrap_text` | function | `game/presentation/ui/text.py:45` | `def wrap_text(text, font, max_width)` |
| `Button` | class | `game/presentation/ui/widgets.py:22` | `class Button` |
| `InputField` | class | `game/presentation/ui/widgets.py:192` | `class InputField` |
| `SectionTitle` | class | `game/presentation/ui/widgets.py:312` | `class SectionTitle` |
| `__init__` | method | `game/presentation/ui/widgets.py:25` | `def __init__(self, rect, label, on_click)` |
| `__init__` | method | `game/presentation/ui/widgets.py:200` | `def __init__(self, rect, text)` |
| `available_label_width` | method | `game/presentation/ui/widgets.py:75` | `def available_label_width(self)` |
| `contains` | method | `game/presentation/ui/widgets.py:225` | `def contains(self, pos)` |
| `draw` | method | `game/presentation/ui/widgets.py:111` | `def draw(self, surface, fonts, mouse_pos)` |
| `draw` | method | `game/presentation/ui/widgets.py:265` | `def draw(self, surface, fonts)` |
| `draw` | method | `game/presentation/ui/widgets.py:316` | `def draw(surface, fonts, pos, text, width, color, font_size, icon)` |
| `handle_event` | method | `game/presentation/ui/widgets.py:47` | `def handle_event(self, event)` |
| `handle_key` | method | `game/presentation/ui/widgets.py:235` | `def handle_key(self, event)` |
| `has_icon` | method | `game/presentation/ui/widgets.py:65` | `def has_icon(self)` |
| `icon_size` | method | `game/presentation/ui/widgets.py:70` | `def icon_size(self)` |
| `required_width` | method | `game/presentation/ui/widgets.py:85` | `def required_width(cls, label, fonts)` |
| `set_text` | method | `game/presentation/ui/widgets.py:230` | `def set_text(self, text)` |
| `MagicScreen` | class | `game/screens/command/magic.py:33` | `class MagicScreen(Screen)` |
| `__init__` | method | `game/screens/command/magic.py:38` | `def __init__(self, app)` |
| `_build_items` | method | `game/screens/command/magic.py:81` | `def _build_items(self)` |
| `_card_rect_at` | method | `game/screens/command/magic.py:108` | `def _card_rect_at(self, y, height)` |
| `_cast` | method | `game/screens/command/magic.py:153` | `def _cast(self, key)` |
| `_content_height` | method | `game/screens/command/magic.py:118` | `def _content_height(self)` |
| `_draw_card` | method | `game/screens/command/magic.py:455` | `def _draw_card(self, surface, key, card)` |
| `_draw_category_header` | method | `game/screens/command/magic.py:416` | `def _draw_category_header(self, surface, category, rect)` |
| `_draw_left` | method | `game/screens/command/magic.py:217` | `def _draw_left(self, surface)` |
| `_draw_right` | method | `game/screens/command/magic.py:618` | `def _draw_right(self, surface)` |
| `_layout_cards` | method | `game/screens/command/magic.py:127` | `def _layout_cards(self)` |
| `_max_scroll` | method | `game/screens/command/magic.py:124` | `def _max_scroll(self)` |
| `_select_target` | method | `game/screens/command/magic.py:159` | `def _select_target(self, key)` |
| `_target_rects` | method | `game/screens/command/magic.py:97` | `def _target_rects(self)` |
| `_visible_buttons` | method | `game/screens/command/magic.py:148` | `def _visible_buttons(self)` |
| `_visible_keys` | method | `game/screens/command/magic.py:141` | `def _visible_keys(self)` |
| `draw` | method | `game/screens/command/magic.py:667` | `def draw(self, surface)` |
| `handle_event` | method | `game/screens/command/magic.py:165` | `def handle_event(self, event)` |
| `on_enter` | method | `game/screens/command/magic.py:186` | `def on_enter(self)` |
| `on_new_game` | method | `game/screens/command/magic.py:190` | `def on_new_game(self)` |
| `update` | method | `game/screens/command/magic.py:195` | `def update(self, dt)` |
| `MilitaryScreen` | class | `game/screens/command/military/__init__.py:64` | `class MilitaryScreen(MilitaryScreenBase, MilitaryScreenLayout, MilitaryScreenEvents, MilitaryScreenDraw, Screen)` |
| `MilitaryScreenBase` | class | `game/screens/command/military/base.py:59` | `class MilitaryScreenBase` |
| `__init__` | method | `game/screens/command/military/base.py:62` | `def __init__(self, app)` |
| `_adjust_shares` | method | `game/screens/command/military/base.py:682` | `def _adjust_shares(self, kind, key, delta)` |
| `_build_tabs` | method | `game/screens/command/military/base.py:294` | `def _build_tabs(self, content)` |
| `_child_formations` | method | `game/screens/command/military/base.py:424` | `def _child_formations(self)` |
| `_context` | method | `game/screens/command/military/base.py:348` | `def _context(self)` |
| `_district_keys` | method | `game/screens/command/military/base.py:359` | `def _district_keys(self)` |
| `_formations_in_district` | method | `game/screens/command/military/base.py:447` | `def _formations_in_district(self)` |
| `_free_units` | method | `game/screens/command/military/base.py:398` | `def _free_units(self)` |
| `_layout_composition` | method | `game/screens/command/military/base.py:533` | `def _layout_composition(self)` |
| `_on_shares_step_submit` | method | `game/screens/command/military/base.py:621` | `def _on_shares_step_submit(self)` |
| `_player_formations` | method | `game/screens/command/military/base.py:463` | `def _player_formations(self)` |
| `_selected_assignment_formation` | method | `game/screens/command/military/base.py:477` | `def _selected_assignment_formation(self)` |
| `_selected_district` | method | `game/screens/command/military/base.py:366` | `def _selected_district(self)` |
| `_selected_target` | method | `game/screens/command/military/base.py:380` | `def _selected_target(self)` |
| `_set_button_label` | method | `game/screens/command/military/base.py:339` | `def _set_button_label(self, button, label)` |
| `_shares_text` | method | `game/screens/command/military/base.py:492` | `def _shares_text(self, kind, shares)` |

Next: [SYMBOLS_p3.md](SYMBOLS_p3.md)
