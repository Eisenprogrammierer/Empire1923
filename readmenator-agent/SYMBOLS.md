# Symbols (page 1 of 5)
Pages: [SYMBOLS.md](SYMBOLS.md), [SYMBOLS_p2.md](SYMBOLS_p2.md), [SYMBOLS_p3.md](SYMBOLS_p3.md), [SYMBOLS_p4.md](SYMBOLS_p4.md), [SYMBOLS_p5.md](SYMBOLS_p5.md)

| Symbol | Kind | File:Line | Signature |
|--------|------|-----------|-----------|
| `_AliasFinder` | class | `game/__init__.py:62` | `class _AliasFinder(MetaPathFinder)` |
| `_AliasLoader` | class | `game/__init__.py:49` | `class _AliasLoader(Loader)` |
| `__init__` | method | `game/__init__.py:52` | `def __init__(self, target)` |
| `__init__` | method | `game/__init__.py:65` | `def __init__(self, prefix, aliases)` |
| `create_module` | method | `game/__init__.py:55` | `def create_module(self, spec)` |
| `exec_module` | method | `game/__init__.py:58` | `def exec_module(self, module)` |
| `find_spec` | method | `game/__init__.py:69` | `def find_spec(self, fullname, path, target)` |
| `register_aliases` | function | `game/__init__.py:82` | `def register_aliases(prefix, aliases)` |
| `AiAction` | class | `game/agents/ai.py:197` | `class AiAction` |
| `_best_develop_target` | function | `game/agents/ai.py:208` | `def _best_develop_target(provinces)` |
| `_develop_cost` | function | `game/agents/ai.py:221` | `def _develop_cost(province)` |
| `_parse_ai` | function | `game/agents/ai.py:68` | `def _parse_ai(data)` |
| `_raid_target` | function | `game/agents/ai.py:225` | `def _raid_target(state)` |
| `apply_action` | function | `game/agents/ai.py:410` | `def apply_action(state, nation_key, action)` |
| `choose_action` | function | `game/agents/ai.py:401` | `def choose_action(state, nation_key)` |
| `evaluate_actions` | function | `game/agents/ai.py:229` | `def evaluate_actions(state, nation_key)` |
| `run_ai_turns` | function | `game/agents/ai.py:517` | `def run_ai_turns(state)` |
| `DiplomacyAction` | class | `game/agents/diplomacy.py:150` | `class DiplomacyAction` |
| `_action` | function | `game/agents/diplomacy.py:161` | `def _action(key)` |
| `_not_enough_gold` | function | `game/agents/diplomacy.py:169` | `def _not_enough_gold(cost)` |
| `_parse_diplomacy` | function | `game/agents/diplomacy.py:75` | `def _parse_diplomacy(data)` |
| `_tribute_amount` | function | `game/agents/diplomacy.py:165` | `def _tribute_amount(nation)` |
| `action_icon` | function | `game/agents/diplomacy.py:132` | `def action_icon(action_key)` |
| `actions_for` | function | `game/agents/diplomacy.py:173` | `def actions_for(state, nation_key)` |
| `find_action` | function | `game/agents/diplomacy.py:277` | `def find_action(state, nation_key, action_key)` |
| `pact_summary` | function | `game/agents/diplomacy.py:401` | `def pact_summary(nation)` |
| `perform_action` | function | `game/agents/diplomacy.py:288` | `def perform_action(state, nation_key, action_key)` |
| `tick_diplomacy` | function | `game/agents/diplomacy.py:362` | `def tick_diplomacy(state)` |
| `FiniteStateMachine` | class | `game/agents/fsm.py:420` | `class FiniteStateMachine` |
| `FsmCatalog` | class | `game/agents/fsm.py:201` | `class FsmCatalog` |
| `FsmCondition` | class | `game/agents/fsm.py:93` | `class FsmCondition` |
| `FsmLine` | class | `game/agents/fsm.py:122` | `class FsmLine` |
| `FsmScenario` | class | `game/agents/fsm.py:156` | `class FsmScenario` |
| `FsmState` | class | `game/agents/fsm.py:177` | `class FsmState` |
| `FsmTransition` | class | `game/agents/fsm.py:137` | `class FsmTransition` |
| `__init__` | method | `game/agents/fsm.py:423` | `def __init__(self, catalog)` |
| `_as_number` | function | `game/agents/fsm.py:74` | `def _as_number(value)` |
| `_format_number` | function | `game/agents/fsm.py:498` | `def _format_number(value)` |
| `_format_people` | function | `game/agents/fsm.py:507` | `def _format_people(value)` |
| `_normalize` | function | `game/agents/fsm.py:68` | `def _normalize(value)` |
| `_parse_catalog` | function | `game/agents/fsm.py:341` | `def _parse_catalog(data)` |
| `_parse_condition` | function | `game/agents/fsm.py:249` | `def _parse_condition(raw, where)` |
| `_parse_line` | function | `game/agents/fsm.py:273` | `def _parse_line(raw, where)` |
| `_parse_scenario` | function | `game/agents/fsm.py:322` | `def _parse_scenario(raw, where)` |
| `_parse_screen` | function | `game/agents/fsm.py:226` | `def _parse_screen(raw)` |
| `_parse_state` | function | `game/agents/fsm.py:288` | `def _parse_state(key, raw)` |
| `_parse_transition` | function | `game/agents/fsm.py:235` | `def _parse_transition(raw, where)` |
| `build_context` | function | `game/agents/fsm.py:513` | `def build_context(state)` |
| `choose` | method | `game/agents/fsm.py:471` | `def choose(self, transition, context)` |
| `handle` | method | `game/agents/fsm.py:477` | `def handle(self, user_text, context)` |
| `is_initial` | method | `game/agents/fsm.py:436` | `def is_initial(self)` |
| `match` | method | `game/agents/fsm.py:191` | `def match(self, user_text)` |
| `matches` | method | `game/agents/fsm.py:100` | `def matches(self, context)` |
| `matches` | method | `game/agents/fsm.py:144` | `def matches(self, text)` |
| `matches` | method | `game/agents/fsm.py:170` | `def matches(self, text)` |
| `options` | method | `game/agents/fsm.py:447` | `def options(self)` |
| `render` | method | `game/agents/fsm.py:128` | `def render(self, context)` |
| `reply` | method | `game/agents/fsm.py:185` | `def reply(self, context)` |
| `reset` | method | `game/agents/fsm.py:441` | `def reset(self)` |
| `scenario_for` | method | `game/agents/fsm.py:217` | `def scenario_for(self, entry)` |
| `state` | method | `game/agents/fsm.py:212` | `def state(self, key)` |
| `state` | method | `game/agents/fsm.py:430` | `def state(self)` |
| `transition` | method | `game/agents/fsm.py:165` | `def transition(self)` |
| `__dir__` | function | `game/app.py:18` | `def __dir__()` |
| `__getattr__` | function | `game/app.py:12` | `def __getattr__(name)` |
| `_parse_academies` | function | `game/army/military/catalog.py:665` | `def _parse_academies(raw, raw_order)` |
| `_parse_adjacency` | function | `game/army/military/catalog.py:726` | `def _parse_adjacency(raw)` |
| `_parse_battle` | function | `game/army/military/catalog.py:738` | `def _parse_battle(raw)` |
| `_parse_catalog` | function | `game/army/military/catalog.py:800` | `def _parse_catalog(data)` |
| `_parse_districts` | function | `game/army/military/catalog.py:521` | `def _parse_districts(raw)` |
| `_parse_formation_specs` | function | `game/army/military/catalog.py:631` | `def _parse_formation_specs(raw, where, formations)` |
| `_parse_formations` | function | `game/army/military/catalog.py:542` | `def _parse_formations(raw, raw_order)` |
| `_parse_modifiers` | function | `game/army/military/catalog.py:347` | `def _parse_modifiers(raw)` |
| `_parse_placement` | function | `game/army/military/catalog.py:502` | `def _parse_placement(raw)` |
| `_parse_readiness` | function | `game/army/military/catalog.py:412` | `def _parse_readiness(raw)` |
| `_parse_rules` | function | `game/army/military/catalog.py:295` | `def _parse_rules(raw)` |
| `_parse_screen` | function | `game/army/military/catalog.py:257` | `def _parse_screen(raw)` |
| `_parse_statuses` | function | `game/army/military/catalog.py:477` | `def _parse_statuses(raw)` |
| `_text_map` | function | `game/army/military/catalog.py:247` | `def _text_map(raw, keys, where)` |
| `district_def` | function | `game/army/military/catalog.py:894` | `def district_def(state, key)` |
| `district_name` | function | `game/army/military/catalog.py:911` | `def district_name(state, key)` |
| `modifier_for` | function | `game/army/military/catalog.py:917` | `def modifier_for(instance)` |
| `modifier_label` | function | `game/army/military/catalog.py:939` | `def modifier_label(key)` |
| `modifier_multiplier` | function | `game/army/military/catalog.py:945` | `def modifier_multiplier(instance)` |
| `status_def` | function | `game/army/military/catalog.py:951` | `def status_def(key)` |
| `AcademyDef` | class | `game/army/military/models.py:104` | `class AcademyDef` |
| `BattleRules` | class | `game/army/military/models.py:122` | `class BattleRules` |
| `DistrictDef` | class | `game/army/military/models.py:77` | `class DistrictDef` |
| `Formation` | class | `game/army/military/models.py:323` | `class Formation` |
| `FormationType` | class | `game/army/military/models.py:86` | `class FormationType` |
| `MilitaryCatalog` | class | `game/army/military/models.py:146` | `class MilitaryCatalog` |
| `MilitaryRules` | class | `game/army/military/models.py:24` | `class MilitaryRules` |
| `MilitaryTab` | class | `game/army/military/models.py:137` | `class MilitaryTab` |
| `ModifierRules` | class | `game/army/military/models.py:40` | `class ModifierRules` |
| `ReadinessRules` | class | `game/army/military/models.py:54` | `class ReadinessRules` |
| `StatusDef` | class | `game/army/military/models.py:68` | `class StatusDef` |
| `UnitInstance` | class | `game/army/military/models.py:188` | `class UnitInstance` |
| `from_dict` | method | `game/army/military/models.py:225` | `def from_dict(cls, data)` |
| `from_dict` | method | `game/army/military/models.py:358` | `def from_dict(cls, data)` |
| `tab` | method | `game/army/military/models.py:178` | `def tab(self, key)` |
| `tab_keys` | method | `game/army/military/models.py:173` | `def tab_keys(self)` |
| `to_dict` | method | `game/army/military/models.py:205` | `def to_dict(self)` |
| `to_dict` | method | `game/army/military/models.py:341` | `def to_dict(self)` |
| `_Holder` | class | `game/army/military/operations.py:885` | `class _Holder` |
| `_apply_casualties` | function | `game/army/military/operations.py:348` | `def _apply_casualties(state, formation_ids, ratio)` |
| `_combat_components` | function | `game/army/military/operations.py:305` | `def _combat_components(state, formation)` |
| `_move_formation_tree` | function | `game/army/military/operations.py:386` | `def _move_formation_tree(state, formation_ids, district)` |
| `_next_formation_name` | function | `game/army/military/operations.py:53` | `def _next_formation_name(state, definition)` |
| `_normalize_academies` | function | `game/army/military/operations.py:574` | `def _normalize_academies(state)` |
| `_normalize_pool` | function | `game/army/military/operations.py:593` | `def _normalize_pool(pool)` |
| `_remove_formation_tree` | function | `game/army/military/operations.py:138` | `def _remove_formation_tree(state, formation_id)` |
| `_seed_state` | function | `game/army/military/operations.py:604` | `def _seed_state(state)` |
| `_side_power` | function | `game/army/military/operations.py:320` | `def _side_power(state, formations, enemy_formations, stat)` |
| `_unit_rps_against` | function | `game/army/military/operations.py:297` | `def _unit_rps_against(unit, enemy_units)` |
| `_validate_military_graph` | function | `game/army/military/operations.py:717` | `def _validate_military_graph(state, provinces)` |
| `adjacent_player_districts` | function | `game/army/military/operations.py:209` | `def adjacent_player_districts(state, from_district)` |
| `attack_district` | function | `game/army/military/operations.py:426` | `def attack_district(state, from_district, to_district, attacker_formation_ids)` |
| `attack_targets` | function | `game/army/military/operations.py:411` | `def attack_targets(state, from_district)` |
| `build_context` | function | `game/army/military/operations.py:973` | `def build_context(state)` |
| `collect` | function | `game/army/military/operations.py:148` | `def collect(formation)` |
| `create_formation` | function | `game/army/military/operations.py:67` | `def create_formation(state, formation_key, district_key)` |
| `disband_formation` | function | `game/army/military/operations.py:181` | `def disband_formation(state, formation_id)` |
| `ensure_state` | function | `game/army/military/operations.py:929` | `def ensure_state(state)` |
| `move_formation` | function | `game/army/military/operations.py:235` | `def move_formation(state, formation_id, to_district)` |
| `next_redeploy_target` | function | `game/army/military/operations.py:277` | `def next_redeploy_target(state, formation)` |
| `rps_multiplier` | function | `game/army/military/operations.py:287` | `def rps_multiplier(attacker, defender)` |
| `state_to_dict` | function | `game/army/military/operations.py:903` | `def state_to_dict(state)` |
| `validate_state_data` | function | `game/army/military/operations.py:830` | `def validate_state_data(raw, province_keys)` |
| `visit` | function | `game/army/military/operations.py:815` | `def visit(formation_id)` |
| `_allocate_readiness` | function | `game/army/military/runtime.py:263` | `def _allocate_readiness(total, keys, weights)` |
| `_choose_player_district` | function | `game/army/military/runtime.py:430` | `def _choose_player_district(state, unit_key)` |
| `_cleanup_formations` | function | `game/army/military/runtime.py:561` | `def _cleanup_formations(state)` |
| `_composition_matches` | function | `game/army/military/runtime.py:832` | `def _composition_matches(state, unit_ids, sex_shares, age_shares)` |
| `_district_has_carrier` | function | `game/army/military/runtime.py:375` | `def _district_has_carrier(state, district_key)` |
| `_formation_stat` | function | `game/army/military/runtime.py:147` | `def _formation_stat(state, formation, stat)` |
| `_formations_by_id` | function | `game/army/military/runtime.py:37` | `def _formations_by_id(state)` |
| `_instances_by_id` | function | `game/army/military/runtime.py:33` | `def _instances_by_id(state)` |
| `_leaf_formations` | function | `game/army/military/runtime.py:67` | `def _leaf_formations(state, formation)` |
| `_make_instance` | function | `game/army/military/runtime.py:480` | `def _make_instance(state, unit_key, owner, district)` |
| `_next_formation_id` | function | `game/army/military/runtime.py:472` | `def _next_formation_id(state)` |
| `_next_instance_id` | function | `game/army/military/runtime.py:468` | `def _next_instance_id(state)` |
| `_same_district_children` | function | `game/army/military/runtime.py:785` | `def _same_district_children(state, district, owner)` |
| `academy_block_reason` | function | `game/army/military/runtime.py:621` | `def academy_block_reason(state, key)` |
| `academy_is_active` | function | `game/army/military/runtime.py:604` | `def academy_is_active(state, key)` |
| `academy_state` | function | `game/army/military/runtime.py:592` | `def academy_state(state, key)` |
| `academy_upkeep` | function | `game/army/military/runtime.py:610` | `def academy_upkeep(state)` |
| `add_recruited_unit` | function | `game/army/military/runtime.py:515` | `def add_recruited_unit(state, unit_key, district_key)` |
| `assign_graduate` | function | `game/army/military/runtime.py:669` | `def assign_graduate(state, formation_id, rank)` |
| `collect` | function | `game/army/military/runtime.py:50` | `def collect(current)` |
| `collect` | function | `game/army/military/runtime.py:72` | `def collect(current)` |
| `composition_shares` | function | `game/army/military/runtime.py:797` | `def composition_shares(sex_shares, age_shares)` |
| `detach_instance` | function | `game/army/military/runtime.py:549` | `def detach_instance(state, instance)` |
| `finish_battle_readiness` | function | `game/army/military/runtime.py:360` | `def finish_battle_readiness(state, participant_ids)` |
| `formation_attack` | function | `game/army/military/runtime.py:135` | `def formation_attack(state, formation)` |
| `formation_block_reason` | function | `game/army/military/runtime.py:859` | `def formation_block_reason(state, formation_key, district_key, unit_ids, child_ids)` |
| `formation_composition` | function | `game/army/military/runtime.py:809` | `def formation_composition(state, formation)` |
| `formation_cost` | function | `game/army/military/runtime.py:770` | `def formation_cost(definition, state)` |
| `formation_defense` | function | `game/army/military/runtime.py:141` | `def formation_defense(state, formation)` |
| `formation_modifier_counts` | function | `game/army/military/runtime.py:191` | `def formation_modifier_counts(state, formation)` |
| `formation_modifiers_text` | function | `game/army/military/runtime.py:202` | `def formation_modifiers_text(state, formation)` |
| `formation_personnel` | function | `game/army/military/runtime.py:120` | `def formation_personnel(state, formation)` |
| `formation_power` | function | `game/army/military/runtime.py:182` | `def formation_power(state, formation)` |
| `formation_status` | function | `game/army/military/runtime.py:88` | `def formation_status(state, formation)` |
| `formation_units` | function | `game/army/military/runtime.py:41` | `def formation_units(state, formation)` |
| `normalize_readiness` | function | `game/army/military/runtime.py:352` | `def normalize_readiness(state)` |
| `open_academy` | function | `game/army/military/runtime.py:644` | `def open_academy(state, key)` |
| `placement_reason` | function | `game/army/military/runtime.py:410` | `def placement_reason(state, unit_key, district_key)` |
| `readiness_counts` | function | `game/army/military/runtime.py:288` | `def readiness_counts(state)` |
| `readiness_for` | function | `game/army/military/runtime.py:217` | `def readiness_for(instance)` |
| `readiness_label` | function | `game/army/military/runtime.py:257` | `def readiness_label(key)` |
| `recruit_placement_reason` | function | `game/army/military/runtime.py:445` | `def recruit_placement_reason(state, unit_key, district_key)` |
| `redeploy_cost_text` | function | `game/army/military/runtime.py:759` | `def redeploy_cost_text()` |
| `refresh_readiness_levels` | function | `game/army/military/runtime.py:342` | `def refresh_readiness_levels(state)` |
| `remove_promoted_unit` | function | `game/army/military/runtime.py:530` | `def remove_promoted_unit(state, unit_key)` |
| `shares_from_instances` | function | `game/army/military/runtime.py:958` | `def shares_from_instances(instances, kind)` |
| `tick_turn` | function | `game/army/military/runtime.py:719` | `def tick_turn(state)` |
| `unit_placement_allowed` | function | `game/army/military/runtime.py:384` | `def unit_placement_allowed(state, unit_key, district_key)` |
| `UnitType` | class | `game/army/units.py:20` | `class UnitType` |
| `_parse_units` | function | `game/army/units.py:69` | `def _parse_units(data)` |
| `_unit_to_data` | function | `game/army/units.py:46` | `def _unit_to_data(unit)` |
| `LoadedGame` | class | `game/campaign/saves.py:90` | `class LoadedGame` |
| `SaveError` | class | `game/campaign/saves.py:59` | `class SaveError(Exception)` |
| `SaveInfo` | class | `game/campaign/saves.py:64` | `class SaveInfo` |
| `SaveRepository` | class | `game/campaign/saves.py:105` | `class SaveRepository` |
| `__init__` | method | `game/campaign/saves.py:114` | `def __init__(self, directory)` |
| `_payload_to_info` | method | `game/campaign/saves.py:147` | `def _payload_to_info(slot, payload, path)` |
| `_read_payload` | method | `game/campaign/saves.py:133` | `def _read_payload(path)` |
| `_validate_slot` | function | `game/campaign/saves.py:99` | `def _validate_slot(slot)` |
| `autosave` | method | `game/campaign/saves.py:299` | `def autosave(self, state)` |
| `autosave` | function | `game/campaign/saves.py:358` | `def autosave(state)` |
| `delete` | method | `game/campaign/saves.py:287` | `def delete(self, slot)` |
| `delete_save` | function | `game/campaign/saves.py:352` | `def delete_save(slot)` |
| `directory` | method | `game/campaign/saves.py:120` | `def directory(self)` |
| `get` | method | `game/campaign/saves.py:208` | `def get(self, slot)` |
| `get_save` | function | `game/campaign/saves.py:320` | `def get_save(slot)` |
| `latest` | method | `game/campaign/saves.py:224` | `def latest(self)` |
| `latest_save` | function | `game/campaign/saves.py:326` | `def latest_save()` |
| `list` | method | `game/campaign/saves.py:188` | `def list(self)` |
| `list_saves` | function | `game/campaign/saves.py:314` | `def list_saves()` |
| `load` | method | `game/campaign/saves.py:256` | `def load(self, slot)` |
| `load_game` | function | `game/campaign/saves.py:346` | `def load_game(slot)` |
| `path` | method | `game/campaign/saves.py:127` | `def path(self, slot)` |
| `save` | method | `game/campaign/saves.py:230` | `def save(self, state, slot)` |
| `save_game` | function | `game/campaign/saves.py:332` | `def save_game(state, slot)` |
| `save_path` | function | `game/campaign/saves.py:308` | `def save_path(slot)` |
| `saved_at_label` | method | `game/campaign/saves.py:83` | `def saved_at_label(self)` |
| `slot_label` | method | `game/campaign/saves.py:77` | `def slot_label(self)` |
| `Spell` | class | `game/campaign/spells.py:91` | `class Spell` |
| `SpellCatalog` | class | `game/campaign/spells.py:120` | `class SpellCatalog` |
| `_parse_catalog` | function | `game/campaign/spells.py:324` | `def _parse_catalog(data)` |
| `_parse_categories` | function | `game/campaign/spells.py:130` | `def _parse_categories(order_raw, categories_raw)` |
| `_parse_effect` | function | `game/campaign/spells.py:212` | `def _parse_effect(key, category, raw)` |
| `_parse_instant` | function | `game/campaign/spells.py:194` | `def _parse_instant(key, raw)` |
| `_parse_modifiers` | function | `game/campaign/spells.py:172` | `def _parse_modifiers(category, key, raw)` |
| `_parse_spell` | function | `game/campaign/spells.py:288` | `def _parse_spell(key, raw)` |
| `_parse_spells` | function | `game/campaign/spells.py:349` | `def _parse_spells(data)` |
| `_parse_texts` | function | `game/campaign/spells.py:165` | `def _parse_texts(raw, where, keys)` |
| `_validate_category_effect` | function | `game/campaign/spells.py:231` | `def _validate_category_effect(key, category, effect, duration, upkeep, residual_turns)` |
| `active_spell_status` | function | `game/campaign/spells.py:425` | `def active_spell_status(effect)` |
| `category_icon` | function | `game/campaign/spells.py:376` | `def category_icon(category)` |
| `category_label` | function | `game/campaign/spells.py:370` | `def category_label(category)` |
| `hits_enemy` | method | `game/campaign/spells.py:107` | `def hits_enemy(self)` |
| `set_spell_target` | function | `game/campaign/spells.py:444` | `def set_spell_target(state, key)` |
| `spell_cost_text` | function | `game/campaign/spells.py:388` | `def spell_cost_text(spell)` |
| `spell_duration_text` | function | `game/campaign/spells.py:400` | `def spell_duration_text(spell)` |
| `spell_meta_text` | function | `game/campaign/spells.py:413` | `def spell_meta_text(spell, target_name)` |
| `spell_target_label` | function | `game/campaign/spells.py:438` | `def spell_target_label(state)` |
| `spell_upkeep_text` | function | `game/campaign/spells.py:394` | `def spell_upkeep_text(spell)` |
| `spells_by_category` | function | `game/campaign/spells.py:382` | `def spells_by_category(category)` |
| `sustained` | method | `game/campaign/spells.py:113` | `def sustained(self)` |
| `GameState` | class | `game/campaign/state/__init__.py:82` | `class GameState(GameStateBase, GameStateActions, GameStateSerialization, GameStateFactionsMixin)` |
| `GameStateActions` | class | `game/campaign/state/actions.py:26` | `class GameStateActions` |
| `_apply_court_penalty` | method | `game/campaign/state/actions.py:441` | `def _apply_court_penalty(self, events)` |
| `_apply_one_time_law_effects` | method | `game/campaign/state/actions.py:647` | `def _apply_one_time_law_effects(self, effects)` |
| `_apply_support_changes` | method | `game/campaign/state/actions.py:213` | `def _apply_support_changes(self, people, institutions)` |
| `_format_support_number` | method | `game/campaign/state/actions.py:205` | `def _format_support_number(value)` |
| `_institution_support_shift` | method | `game/campaign/state/actions.py:286` | `def _institution_support_shift(self, key)` |
| `_process_active_effects` | method | `game/campaign/state/actions.py:115` | `def _process_active_effects(self)` |
| `_submit_law_bill` | method | `game/campaign/state/actions.py:603` | `def _submit_law_bill(self, law_key, kind)` |
| `_tick_active_effects` | method | `game/campaign/state/actions.py:169` | `def _tick_active_effects(self)` |
| `cast_spell` | method | `game/campaign/state/actions.py:48` | `def cast_spell(self, spell_key, target)` |
| `enact_political_action` | method | `game/campaign/state/actions.py:378` | `def enact_political_action(self, action_key, mode)` |
| `end_turn` | method | `game/campaign/state/actions.py:822` | `def end_turn(self)` |
| `law_bill_block_reason` | method | `game/campaign/state/actions.py:527` | `def law_bill_block_reason(self, law_key, kind)` |
| `political_action_block_reason` | method | `game/campaign/state/actions.py:338` | `def political_action_block_reason(self, action_key, mode)` |
| `propose_law` | method | `game/campaign/state/actions.py:637` | `def propose_law(self, law_key)` |
| `recalculate_support` | method | `game/campaign/state/actions.py:306` | `def recalculate_support(self)` |
| `repeal_law` | method | `game/campaign/state/actions.py:642` | `def repeal_law(self, law_key)` |
| `review_law_bills` | method | `game/campaign/state/actions.py:690` | `def review_law_bills(self)` |
| `review_political_decrees` | method | `game/campaign/state/actions.py:457` | `def review_political_decrees(self)` |
| `spell_block_reason` | method | `game/campaign/state/actions.py:29` | `def spell_block_reason(self, spell_key, target)` |
| `support_recalculation_due` | method | `game/campaign/state/actions.py:276` | `def support_recalculation_due(self)` |
| `GameStateBase` | class | `game/campaign/state/base.py:42` | `class GameStateBase` |
| `__post_init__` | method | `game/campaign/state/base.py:101` | `def __post_init__(self)` |
| `_attenuate_hostile_sorcery` | method | `game/campaign/state/base.py:493` | `def _attenuate_hostile_sorcery(self, effect, value)` |
| `_effect_bonus` | method | `game/campaign/state/base.py:526` | `def _effect_bonus(self, target, modifier)` |
| `_effect_multiplier` | method | `game/campaign/state/base.py:503` | `def _effect_multiplier(self, target, modifier)` |
| `_initial_reports` | method | `game/campaign/state/base.py:548` | `def _initial_reports(self)` |
| `_is_hostile_sorcery` | method | `game/campaign/state/base.py:487` | `def _is_hostile_sorcery(self, effect)` |
| `_recruit_costs` | method | `game/campaign/state/base.py:910` | `def _recruit_costs(self, unit_key, count)` |
| `_sorcery_resistance` | method | `game/campaign/state/base.py:475` | `def _sorcery_resistance(self, target)` |
| `_valid_recruit_count` | method | `game/campaign/state/base.py:905` | `def _valid_recruit_count(count)` |
| `academy_upkeep` | method | `game/campaign/state/base.py:756` | `def academy_upkeep(self)` |
| `active_effects_for` | method | `game/campaign/state/base.py:459` | `def active_effects_for(self, target)` |
| `active_political_acts` | method | `game/campaign/state/base.py:314` | `def active_political_acts(self)` |
| `adjust_support` | method | `game/campaign/state/base.py:290` | `def adjust_support(self, key, delta)` |
| `army_power` | method | `game/campaign/state/base.py:781` | `def army_power(self)` |
| `army_upkeep` | method | `game/campaign/state/base.py:719` | `def army_upkeep(self)` |
| `build_block_reason` | method | `game/campaign/state/base.py:830` | `def build_block_reason(self, province)` |
| `construction_sites` | method | `game/campaign/state/base.py:872` | `def construction_sites(self)` |
| `date_label` | method | `game/campaign/state/base.py:571` | `def date_label(self)` |
| `demography_context` | method | `game/campaign/state/base.py:376` | `def demography_context(self)` |
| `demography_summary` | method | `game/campaign/state/base.py:371` | `def demography_summary(self)` |
| `develop_cost` | method | `game/campaign/state/base.py:824` | `def develop_cost(self, province)` |
| `develop_province` | method | `game/campaign/state/base.py:844` | `def develop_province(self, key)` |
| `disband` | method | `game/campaign/state/base.py:980` | `def disband(self, unit_key)` |
| `effect_active` | method | `game/campaign/state/base.py:466` | `def effect_active(self, spell_key, target)` |
| `effective_nation_army` | method | `game/campaign/state/base.py:643` | `def effective_nation_army(self, key)` |
| `ensure_demography` | method | `game/campaign/state/base.py:366` | `def ensure_demography(self)` |
| `ensure_funding` | method | `game/campaign/state/base.py:164` | `def ensure_funding(self)` |
| `ensure_magic` | method | `game/campaign/state/base.py:123` | `def ensure_magic(self)` |
| `ensure_military` | method | `game/campaign/state/base.py:361` | `def ensure_military(self)` |
| `ensure_nations` | method | `game/campaign/state/base.py:592` | `def ensure_nations(self)` |
| `ensure_observed` | method | `game/campaign/state/base.py:154` | `def ensure_observed(self)` |
| `ensure_politics` | method | `game/campaign/state/base.py:199` | `def ensure_politics(self)` |
| `ensure_projects` | method | `game/campaign/state/base.py:183` | `def ensure_projects(self)` |
| `ensure_strategy` | method | `game/campaign/state/base.py:136` | `def ensure_strategy(self)` |
| `ensure_support` | method | `game/campaign/state/base.py:242` | `def ensure_support(self)` |
| `expense_reduction_fraction` | method | `game/campaign/state/base.py:748` | `def expense_reduction_fraction(self)` |
| `expense_saving` | method | `game/campaign/state/base.py:766` | `def expense_saving(self)` |
| `fog_by_owner` | method | `game/campaign/state/base.py:424` | `def fog_by_owner(self)` |
| `foreign_nations` | method | `game/campaign/state/base.py:583` | `def foreign_nations(self)` |
| `funding_upkeep` | method | `game/campaign/state/base.py:728` | `def funding_upkeep(self)` |
| `get_province` | method | `game/campaign/state/base.py:669` | `def get_province(self, key)` |
| `gross_expenses` | method | `game/campaign/state/base.py:761` | `def gross_expenses(self)` |
| `inflated_money` | method | `game/campaign/state/base.py:694` | `def inflated_money(self, amount)` |
| `inflated_price` | method | `game/campaign/state/base.py:699` | `def inflated_price(self, money, mana)` |
| `inflation_multiplier` | method | `game/campaign/state/base.py:689` | `def inflation_multiplier(self)` |
| `inflation_parts` | method | `game/campaign/state/base.py:679` | `def inflation_parts(self)` |
| `inflation_rate` | method | `game/campaign/state/base.py:684` | `def inflation_rate(self)` |
| `is_observed` | method | `game/campaign/state/base.py:419` | `def is_observed(self, key, threshold)` |
| `mana_regen` | method | `game/campaign/state/base.py:806` | `def mana_regen(self)` |
| `ministry_army_bonus` | method | `game/campaign/state/base.py:738` | `def ministry_army_bonus(self)` |
| `ministry_effects` | method | `game/campaign/state/base.py:733` | `def ministry_effects(self)` |
| `ministry_mana_bonus` | method | `game/campaign/state/base.py:743` | `def ministry_mana_bonus(self)` |
| `nation_income` | method | `game/campaign/state/base.py:621` | `def nation_income(self, key)` |
| `nation_population` | method | `game/campaign/state/base.py:616` | `def nation_population(self, key)` |
| `nation_provinces` | method | `game/campaign/state/base.py:611` | `def nation_provinces(self, key)` |
| `nation_state` | method | `game/campaign/state/base.py:606` | `def nation_state(self, key)` |
| `net_income` | method | `game/campaign/state/base.py:776` | `def net_income(self)` |
| `observe_province` | method | `game/campaign/state/base.py:381` | `def observe_province(self, key)` |
| `player_provinces` | method | `game/campaign/state/base.py:577` | `def player_provinces(self)` |
| `political_action_section` | method | `game/campaign/state/base.py:326` | `def political_action_section(self, action_key)` |
| `political_rule_effect` | method | `game/campaign/state/base.py:356` | `def political_rule_effect(self, rule)` |
| `political_rule_effects` | method | `game/campaign/state/base.py:339` | `def political_rule_effects(self)` |
| `province_visibility` | method | `game/campaign/state/base.py:414` | `def province_visibility(self, key)` |
| `raid_damage_reduction` | method | `game/campaign/state/base.py:445` | `def raid_damage_reduction(self)` |
| `recruit` | method | `game/campaign/state/base.py:951` | `def recruit(self, unit_key, count)` |
| `recruit_block_reason` | method | `game/campaign/state/base.py:924` | `def recruit_block_reason(self, unit_key, count)` |
| `set_tax_rate` | method | `game/campaign/state/base.py:898` | `def set_tax_rate(self, value)` |
| `strategy_spent` | method | `game/campaign/state/base.py:439` | `def strategy_spent(self)` |
| `strongest_foreign` | method | `game/campaign/state/base.py:657` | `def strongest_foreign(self)` |
| `support_value` | method | `game/campaign/state/base.py:281` | `def support_value(self, key)` |
| `tax_income_preview` | method | `game/campaign/state/base.py:704` | `def tax_income_preview(self)` |
| `tick_construction` | method | `game/campaign/state/base.py:877` | `def tick_construction(self)` |
| `total_expenses` | method | `game/campaign/state/base.py:771` | `def total_expenses(self)` |
| `visibility_at` | method | `game/campaign/state/base.py:390` | `def visibility_at(self, key)` |
| `ActiveEffect` | class | `game/campaign/state/models.py:721` | `class ActiveEffect` |
| `ForeignNation` | class | `game/campaign/state/models.py:589` | `class ForeignNation` |
| `Metrics` | class | `game/campaign/state/models.py:504` | `class Metrics` |
| `PoliticalAct` | class | `game/campaign/state/models.py:807` | `class PoliticalAct` |
| `Province` | class | `game/campaign/state/models.py:236` | `class Province` |
| `__post_init__` | method | `game/campaign/state/models.py:253` | `def __post_init__(self)` |
| `__post_init__` | method | `game/campaign/state/models.py:607` | `def __post_init__(self)` |
| `__post_init__` | method | `game/campaign/state/models.py:738` | `def __post_init__(self)` |
| `__post_init__` | method | `game/campaign/state/models.py:822` | `def __post_init__(self)` |
| `_json_int` | function | `game/campaign/state/models.py:383` | `def _json_int(data, key)` |
| `_json_number` | function | `game/campaign/state/models.py:403` | `def _json_number(data, key)` |
| `_json_str` | function | `game/campaign/state/models.py:423` | `def _json_str(data, key)` |
| `_load_default_provinces` | function | `game/campaign/state/models.py:460` | `def _load_default_provinces()` |
| `_parse_provinces` | function | `game/campaign/state/models.py:440` | `def _parse_provinces(data)` |
| `_parse_strategy` | function | `game/campaign/state/models.py:77` | `def _parse_strategy(data)` |
| `_strategy_effect_amount` | function | `game/campaign/state/models.py:217` | `def _strategy_effect_amount(key, field, default)` |
| `add_manpower` | method | `game/campaign/state/models.py:547` | `def add_manpower(self, gain)` |
| `config` | method | `game/campaign/state/models.py:620` | `def config(self)` |
| `default_foreign_nations` | function | `game/campaign/state/models.py:705` | `def default_foreign_nations()` |
| `default_manpower` | function | `game/campaign/state/models.py:377` | `def default_manpower()` |
| `default_province_tier` | function | `game/campaign/state/models.py:55` | `def default_province_tier(key)` |
| `definition` | method | `game/campaign/state/models.py:831` | `def definition(self)` |
| `enacted_date` | method | `game/campaign/state/models.py:843` | `def enacted_date(self)` |
| `from_dict` | method | `game/campaign/state/models.py:321` | `def from_dict(cls, data)` |
| `from_dict` | method | `game/campaign/state/models.py:565` | `def from_dict(cls, data)` |
| `from_dict` | method | `game/campaign/state/models.py:654` | `def from_dict(cls, key, data)` |
| `from_dict` | method | `game/campaign/state/models.py:769` | `def from_dict(cls, data)` |
| `from_dict` | method | `game/campaign/state/models.py:867` | `def from_dict(cls, data)` |
| `has_manpower` | method | `game/campaign/state/models.py:533` | `def has_manpower(self, cost)` |
| `has_review` | method | `game/campaign/state/models.py:837` | `def has_review(self)` |
| `in_residual` | method | `game/campaign/state/models.py:750` | `def in_residual(self)` |
| `is_building` | method | `game/campaign/state/models.py:260` | `def is_building(self)` |
| `is_player` | method | `game/campaign/state/models.py:290` | `def is_player(self)` |
| `make_provinces` | function | `game/campaign/state/models.py:481` | `def make_provinces()` |
| `name` | method | `game/campaign/state/models.py:626` | `def name(self)` |
| `owner_label` | method | `game/campaign/state/models.py:278` | `def owner_label(self)` |
| `relation_label` | method | `game/campaign/state/models.py:633` | `def relation_label(self)` |
| `review_date` | method | `game/campaign/state/models.py:849` | `def review_date(self)` |
| `spend_mana` | method | `game/campaign/state/models.py:525` | `def spend_mana(self, amount)` |
| `spend_money` | method | `game/campaign/state/models.py:517` | `def spend_money(self, amount)` |
| `take_manpower` | method | `game/campaign/state/models.py:538` | `def take_manpower(self, cost)` |
| `target_development` | method | `game/campaign/state/models.py:266` | `def target_development(self)` |
| `tax_income` | method | `game/campaign/state/models.py:295` | `def tax_income(self, tax_rate)` |
| `terrain_label` | method | `game/campaign/state/models.py:284` | `def terrain_label(self)` |
| `tier_rank` | method | `game/campaign/state/models.py:272` | `def tier_rank(self)` |
| `to_dict` | method | `game/campaign/state/models.py:301` | `def to_dict(self)` |
| `to_dict` | method | `game/campaign/state/models.py:553` | `def to_dict(self)` |
| `to_dict` | method | `game/campaign/state/models.py:638` | `def to_dict(self)` |
| `to_dict` | method | `game/campaign/state/models.py:755` | `def to_dict(self)` |
| `to_dict` | method | `game/campaign/state/models.py:856` | `def to_dict(self)` |
| `total_manpower` | method | `game/campaign/state/models.py:512` | `def total_manpower(self)` |
| `GameStateSerialization` | class | `game/campaign/state/serialization.py:285` | `class GameStateSerialization` |
| `_parse_faction_state` | function | `game/campaign/state/serialization.py:196` | `def _parse_faction_state(raw, support_people)` |
| `_parse_political_acts` | function | `game/campaign/state/serialization.py:118` | `def _parse_political_acts(data, turn)` |
| `_parse_support_scale` | function | `game/campaign/state/serialization.py:167` | `def _parse_support_scale(raw, where, order, minimum, maximum)` |
| `_parse_support_state` | function | `game/campaign/state/serialization.py:258` | `def _parse_support_state(raw)` |
| `_validate_political_act` | function | `game/campaign/state/serialization.py:49` | `def _validate_political_act(item, where)` |
| `from_dict` | method | `game/campaign/state/serialization.py:369` | `def from_dict(cls, data)` |
| `to_dict` | method | `game/campaign/state/serialization.py:288` | `def to_dict(self)` |
| `Slide` | class | `game/campaign/story.py:183` | `class Slide` |
| `_advice_slide` | function | `game/campaign/story.py:463` | `def _advice_slide(state)` |
| `_alarm_slides` | function | `game/campaign/story.py:420` | `def _alarm_slides(state)` |
| `_army_line` | function | `game/campaign/story.py:257` | `def _army_line(state)` |
| `_army_slide` | function | `game/campaign/story.py:339` | `def _army_slide(state)` |
| `_capital` | function | `game/campaign/story.py:206` | `def _capital(state)` |
| `_chronicle_slide` | function | `game/campaign/story.py:305` | `def _chronicle_slide(state)` |
| `_court_slide` | function | `game/campaign/story.py:374` | `def _court_slide(state)` |
| `_fmt` | function | `game/campaign/story.py:202` | `def _fmt(value)` |
| `_magic_slide` | function | `game/campaign/story.py:349` | `def _magic_slide(state)` |
| `_manpower_line` | function | `game/campaign/story.py:248` | `def _manpower_line(state)` |
| `_neighbors_intro` | function | `game/campaign/story.py:228` | `def _neighbors_intro(state)` |
| `_neighbors_slide` | function | `game/campaign/story.py:392` | `def _neighbors_slide(state)` |
| `_parse_story` | function | `game/campaign/story.py:46` | `def _parse_story(data)` |
| `_rival` | function | `game/campaign/story.py:211` | `def _rival(state)` |
| `_slide_data` | function | `game/campaign/story.py:266` | `def _slide_data(data)` |
| `_treasury_slide` | function | `game/campaign/story.py:317` | `def _treasury_slide(state)` |
| `intro_slides` | function | `game/campaign/story.py:281` | `def intro_slides(state)` |
| `kind_label` | method | `game/campaign/story.py:196` | `def kind_label(self)` |
| `report_slides` | function | `game/campaign/story.py:500` | `def report_slides(state)` |
| `turn_slides` | function | `game/campaign/story.py:523` | `def turn_slides(state)` |
| `ConfigLoader` | class | `game/core/content.py:115` | `class ConfigLoader` |
| `_SafeValues` | class | `game/core/content.py:271` | `class _SafeValues(dict)` |
| `__init__` | method | `game/core/content.py:123` | `def __init__(self, directory)` |
| `__missing__` | method | `game/core/content.py:272` | `def __missing__(self, key)` |
| `config_dir` | function | `game/core/content.py:29` | `def config_dir()` |
| `deep_merge` | function | `game/core/content.py:101` | `def deep_merge(base, override)` |
| `defaults_dir` | function | `game/core/content.py:36` | `def defaults_dir()` |
| `directory` | method | `game/core/content.py:130` | `def directory(self)` |
| `load` | method | `game/core/content.py:151` | `def load(self, name, default)` |
| `load_config` | function | `game/core/content.py:241` | `def load_config(name, default)` |
| `load_packaged` | function | `game/core/content.py:52` | `def load_packaged(name)` |
| `load_shipped` | function | `game/core/content.py:67` | `def load_shipped(name, parser)` |
| `load_validated` | method | `game/core/content.py:196` | `def load_validated(self, name, default, parser)` |
| `load_validated` | function | `game/core/content.py:252` | `def load_validated(name, default, parser)` |
| `read_json_object` | function | `game/core/content.py:42` | `def read_json_object(path)` |
| `render` | function | `game/core/content.py:276` | `def render()` |
| `reset_warnings` | method | `game/core/content.py:140` | `def reset_warnings(self)` |
| `reset_warnings` | function | `game/core/content.py:229` | `def reset_warnings()` |
| `warn` | method | `game/core/content.py:145` | `def warn(self, message)` |
| `warn` | function | `game/core/content.py:235` | `def warn(message)` |
| `warnings` | method | `game/core/content.py:135` | `def warnings(self)` |
| `warnings` | function | `game/core/content.py:223` | `def warnings()` |
| `Settings` | class | `game/core/settings.py:17` | `class Settings` |
| `SettingsStore` | class | `game/core/settings.py:37` | `class SettingsStore` |
| `__init__` | method | `game/core/settings.py:44` | `def __init__(self, path)` |
| `from_dict` | method | `game/core/settings.py:28` | `def from_dict(cls, data)` |
| `load` | method | `game/core/settings.py:55` | `def load(self)` |
| `load_settings` | function | `game/core/settings.py:78` | `def load_settings()` |
| `path` | method | `game/core/settings.py:50` | `def path(self)` |
| `save` | method | `game/core/settings.py:64` | `def save(self, settings)` |
| `save_settings` | function | `game/core/settings.py:84` | `def save_settings(settings)` |
| `to_dict` | method | `game/core/settings.py:22` | `def to_dict(self)` |
| `data_dir` | function | `game/core/storage.py:18` | `def data_dir()` |
| `saves_dir` | function | `game/core/storage.py:27` | `def saves_dir()` |
| `settings_path` | function | `game/core/storage.py:35` | `def settings_path()` |
| `write_json_atomic` | function | `game/core/storage.py:41` | `def write_json_atomic(path, payload)` |
| `boolean` | function | `game/core/validation.py:59` | `def boolean(value, where)` |
| `integer` | function | `game/core/validation.py:41` | `def integer(value, where)` |
| `mapping` | function | `game/core/validation.py:77` | `def mapping(value, where)` |
| `number` | function | `game/core/validation.py:20` | `def number(value, where)` |
| `require_keys` | function | `game/core/validation.py:106` | `def require_keys(data, keys, where)` |
| `require_string_values` | function | `game/core/validation.py:118` | `def require_string_values(data, where)` |
| `sequence` | function | `game/core/validation.py:87` | `def sequence(value, where)` |
| `string_sequence` | function | `game/core/validation.py:97` | `def string_sequence(value, where)` |
| `text` | function | `game/core/validation.py:67` | `def text(value, where)` |
| `MapAudit` | class | `game/mapping/audit.py:49` | `class MapAudit` |
| `MapIssue` | class | `game/mapping/audit.py:36` | `class MapIssue` |
| `__init__` | method | `game/mapping/audit.py:52` | `def __init__(self)` |
| `__str__` | method | `game/mapping/audit.py:43` | `def __str__(self)` |
| `_check_capitals` | method | `game/mapping/audit.py:115` | `def _check_capitals(self)` |
| `_check_config_sync` | method | `game/mapping/audit.py:73` | `def _check_config_sync(self)` |
| `_check_point` | method | `game/mapping/audit.py:182` | `def _check_point(self, label, point, owner)` |
| `_check_provinces` | method | `game/mapping/audit.py:134` | `def _check_provinces(self)` |
| `_check_regions` | method | `game/mapping/audit.py:93` | `def _check_regions(self)` |
| `_check_settlements` | method | `game/mapping/audit.py:154` | `def _check_settlements(self)` |
| `main` | function | `game/mapping/audit.py:212` | `def main()` |
| `run` | method | `game/mapping/audit.py:62` | `def run(self)` |
| `PlateStyle` | class | `game/mapping/map_labels.py:22` | `class PlateStyle` |
| `SettlementPlateLayout` | class | `game/mapping/map_labels.py:31` | `class SettlementPlateLayout` |
| `__init__` | method | `game/mapping/map_labels.py:45` | `def __init__(self, fonts)` |
| `_find_plate` | method | `game/mapping/map_labels.py:196` | `def _find_plate(self, anchor, width, height, offsets, bounds, placed, reserved)` |
| `_fits` | method | `game/mapping/map_labels.py:229` | `def _fits(candidate, bounds, placed, reserved)` |
| `_offset_key` | method | `game/mapping/map_labels.py:133` | `def _offset_key(offset)` |
| `_reserved_rects` | method | `game/mapping/map_labels.py:155` | `def _reserved_rects(self, chart, bounds)` |
| `_scan_plate` | method | `game/mapping/map_labels.py:213` | `def _scan_plate(self, width, height, bounds, placed, reserved)` |
| `_sort_key` | method | `game/mapping/map_labels.py:138` | `def _sort_key(settlement, selected_key, style_for)` |
| `layout` | method | `game/mapping/map_labels.py:62` | `def layout(self, settlements)` |
| `MapCamera` | class | `game/mapping/mapview/core.py:92` | `class MapCamera` |
| `MapViewport` | class | `game/mapping/mapview/core.py:196` | `class MapViewport` |
| `__init__` | method | `game/mapping/mapview/core.py:95` | `def __init__(self, zoom, center_x, center_y)` |
| `__init__` | method | `game/mapping/mapview/core.py:204` | `def __init__(self, camera)` |
| `_event_position` | method | `game/mapping/mapview/core.py:244` | `def _event_position(event)` |
| `_handle_key` | method | `game/mapping/mapview/core.py:311` | `def _handle_key(self, key, base_chart)` |
| `chart_rect` | method | `game/mapping/mapview/core.py:128` | `def chart_rect(self, base_chart)` |
| `clamp` | method | `game/mapping/mapview/core.py:120` | `def clamp(self)` |
| `handle_event` | method | `game/mapping/mapview/core.py:250` | `def handle_event(self, event)` |
| `lod_level_for_zoom` | function | `game/mapping/mapview/core.py:36` | `def lod_level_for_zoom(zoom)` |
| `pan_by` | method | `game/mapping/mapview/core.py:184` | `def pan_by(self, dx, dy, base_chart)` |
| `pan_by` | method | `game/mapping/mapview/core.py:238` | `def pan_by(self, dx, dy, base_chart)` |
| `reset` | method | `game/mapping/mapview/core.py:113` | `def reset(self)` |
| `reset` | method | `game/mapping/mapview/core.py:221` | `def reset(self)` |
| `screen_to_world` | method | `game/mapping/mapview/core.py:146` | `def screen_to_world(self, base_chart, pos)` |
| `settlement_visible` | function | `game/mapping/mapview/core.py:52` | `def settlement_visible(province_or_tier, zoom)` |
| `visible_provinces` | function | `game/mapping/mapview/core.py:67` | `def visible_provinces(provinces, zoom)` |
| `visible_settlements` | function | `game/mapping/mapview/core.py:77` | `def visible_settlements(settlements, zoom)` |
| `visible_tiers` | function | `game/mapping/mapview/core.py:46` | `def visible_tiers(zoom)` |

Next: [SYMBOLS_p2.md](SYMBOLS_p2.md)
