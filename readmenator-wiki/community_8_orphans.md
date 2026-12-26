# orphans

*Community 8 | 12 files | cohesion 0.00*

## Definition

This community groups 12 file(s) rooted at `tests` with dominant language py (cohesion 0.00). Central symbols: `_action`, `_load`, `_prepare_content_dir`, `_run`, `_save`, `_snapshot`, `test_all_foreign_nations_own_at_least_one_province`, `test_broken_diplomacy_requests_are_rejected`. Core file: `tests/test_nations.py` (13 symbols). Documented purpose: Советники и дипломатия: ИИ, FSM и внешние сношения..

## Files

| File | Language | Layer | Symbols | Doc |
|------|----------|-------|---------|-----|
| `game/agents/__init__.py` | py | utility | 0 | yes |
| `game/campaign/__init__.py` | py | utility | 0 | yes |
| `game/core/__init__.py` | py | utility | 0 | yes |
| `game/screens/command/__init__.py` | py | presentation | 0 | yes |
| `game/screens/core/__init__.py` | py | presentation | 0 | yes |
| `game/screens/narrative/__init__.py` | py | presentation | 0 | yes |
| `game/screens/politics/__init__.py` | py | presentation | 0 | yes |
| `game/screens/realm/__init__.py` | py | presentation | 0 | yes |
| `tests/test_config_integration.py` | py | testing | 9 | no |
| `tests/test_data_driven.py` | py | testing | 5 | yes |
| `tests/test_diplomacy.py` | py | testing | 8 | no |
| `tests/test_nations.py` | py | testing | 13 | no |

## Key Symbols

- `_run` (function, `tests/test_config_integration.py:33`) `def _run(config_dir)`
- `_snapshot` (function, `tests/test_config_integration.py:47`) `def _snapshot(config_dir)`
- `test_missing_config_dir_uses_builtin_defaults` (function, `tests/test_config_integration.py:53`) `def test_missing_config_dir_uses_builtin_defaults(tmp_path)`
- `test_json_overrides_are_applied_and_state_still_serializes` (function, `tests/test_config_integration.py:64`) `def test_json_overrides_are_applied_and_state_still_serializes(tmp_path)`
- `test_invalid_json_falls_back_to_builtin_defaults` (function, `tests/test_config_integration.py:93`) `def test_invalid_json_falls_back_to_builtin_defaults(tmp_path)`
- `test_semantically_invalid_config_falls_back_to_builtin_defaults` (function, `tests/test_config_integration.py:102`) `def test_semantically_invalid_config_falls_back_to_builtin_defaults(tmp_path)`
- `test_non_finite_config_number_falls_back_to_builtin_defaults` (function, `tests/test_config_integration.py:113`) `def test_non_finite_config_number_falls_back_to_builtin_defaults(tmp_path)`
- `test_shipped_configs_load_and_match_builtin_behavior` (function, `tests/test_config_integration.py:126`) `def test_shipped_configs_load_and_match_builtin_behavior()`
- `test_broken_optional_configs_do_not_crash_import` (function, `tests/test_config_integration.py:145`) `def test_broken_optional_configs_do_not_crash_import(tmp_path)`
- `_load` (function, `tests/test_data_driven.py:183`) `def _load(path)`
- `_save` (function, `tests/test_data_driven.py:187`) `def _save(path, data)`
- `_prepare_content_dir` (function, `tests/test_data_driven.py:191`) `def _prepare_content_dir(tmp_path)`
- `test_new_content_from_json_works_without_python_changes` (function, `tests/test_data_driven.py:439`) `def test_new_content_from_json_works_without_python_changes(tmp_path)`
- `test_new_and_changed_screens_keep_texts_in_json` (function, `tests/test_data_driven.py:481`) `def test_new_and_changed_screens_keep_texts_in_json()`
- `_action` (function, `tests/test_diplomacy.py:15`) `def _action(state, key, action_key)`
- `test_diplomacy_actions_are_available_for_each_neighbour` (function, `tests/test_diplomacy.py:19`) `def test_diplomacy_actions_are_available_for_each_neighbour()`
- `test_gift_spends_money_and_improves_relation` (function, `tests/test_diplomacy.py:33`) `def test_gift_spends_money_and_improves_relation()`
- `test_trade_pact_is_one_time_and_pays_each_turn` (function, `tests/test_diplomacy.py:48`) `def test_trade_pact_is_one_time_and_pays_each_turn()`
- `test_truce_blocks_raids_and_expires` (function, `tests/test_diplomacy.py:70`) `def test_truce_blocks_raids_and_expires()`
- `test_tribute_requires_army_and_costs_relation` (function, `tests/test_diplomacy.py:88`) `def test_tribute_requires_army_and_costs_relation()`
- `test_unaffordable_actions_are_blocked` (function, `tests/test_diplomacy.py:107`) `def test_unaffordable_actions_are_blocked()`
- `test_broken_diplomacy_requests_are_rejected` (function, `tests/test_diplomacy.py:116`) `def test_broken_diplomacy_requests_are_rejected()`
- `test_registry_has_player_and_seven_foreign_powers` (function, `tests/test_nations.py:15`) `def test_registry_has_player_and_seven_foreign_powers()`
- `test_every_nation_has_placeholder_identity` (function, `tests/test_nations.py:40`) `def test_every_nation_has_placeholder_identity()`
- `test_every_province_belongs_to_a_known_nation` (function, `tests/test_nations.py:53`) `def test_every_province_belongs_to_a_known_nation()`
- `test_all_foreign_nations_own_at_least_one_province` (function, `tests/test_nations.py:59`) `def test_all_foreign_nations_own_at_least_one_province()`
- `test_legacy_owner_names_are_normalized` (function, `tests/test_nations.py:65`) `def test_legacy_owner_names_are_normalized()`
- `test_relation_labels_cover_the_scale` (function, `tests/test_nations.py:74`) `def test_relation_labels_cover_the_scale()`
- `test_nation_helpers_aggregate_provinces` (function, `tests/test_nations.py:82`) `def test_nation_helpers_aggregate_provinces()`
- `test_nation_populations_match_1923_europe_with_lore_adjustments` (function, `tests/test_nations.py:92`) `def test_nation_populations_match_1923_europe_with_lore_adjustments()`

## Internal vs External Edges

- Internal resolved imports (EXTRACTED): 0
- Cross-boundary resolved imports (EXTRACTED): 0

## Connections

- [INFERRED] shares_context community 0 <-> 8 (strength 0.5): Inferred shared context (language py) with no import path between community 0 (game/campaign/state) and community 8 (orphans).
- [INFERRED] shares_context community 1 <-> 8 (strength 0.5): Inferred shared context (language py and layer presentation) with no import path between community 1 (game/screens/politics) and community 8 (orphans).

## Risks

- [taint high] `tests/test_config_integration.py` -> `tests/test_config_integration.py` via `subprocess` (0 hops)
- [taint high] `tests/test_data_driven.py` -> `tests/test_data_driven.py` via `subprocess` (0 hops)

## Open Questions

- Why do 3 file(s) lack file-level docs (e.g. `tests/test_config_integration.py`)? What purpose do they serve?
- Is the dangerous import `subprocess` in `tests/test_config_integration.py` still required, or can it be isolated?
- What would break if the most connected file in orphans changed?
- Should orphans be split, given cohesion 0.00?

## Sources

- `game/agents/__init__.py`
- `game/campaign/__init__.py`
- `game/core/__init__.py`
- `game/screens/command/__init__.py`
- `game/screens/core/__init__.py`
- `game/screens/narrative/__init__.py`
- `game/screens/politics/__init__.py`
- `game/screens/realm/__init__.py`
- `tests/test_config_integration.py`
- `tests/test_data_driven.py`
- `tests/test_diplomacy.py`
- `tests/test_nations.py`
