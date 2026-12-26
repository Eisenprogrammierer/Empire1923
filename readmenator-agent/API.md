# API (page 1 of 3)
Pages: [API.md](API.md), [API_p2.md](API_p2.md), [API_p3.md](API_p3.md)

## game/__init__.py
Imported by: `game/screens/__init__.py`, `tests/test_app_flow.py`, `tests/test_army_screen.py`, `tests/test_assets.py`, `tests/test_content.py`, `tests/test_decisions.py`, `tests/test_demography.py`, `tests/test_fsm.py`, `tests/test_inflation.py`, `tests/test_institutions.py`, `tests/test_laws.py`, `tests/test_map_features.py`, `tests/test_military.py`, `tests/test_ministries.py`, `tests/test_paid_content.py`, `tests/test_politics.py`, `tests/test_projects.py`, `tests/test_projects_recruit_quantity.py`, `tests/test_state.py`, `tests/test_story.py`, `tests/test_text_fit.py`, `tests/test_ui_buttons.py`
- `_AliasLoader.__init__` (method) `game/__init__.py:52` `def __init__(self, target)`
- `_AliasLoader.create_module` (method) `game/__init__.py:55` `def create_module(self, spec)`
- `_AliasLoader.exec_module` (method) `game/__init__.py:58` `def exec_module(self, module)`
- `_AliasFinder.__init__` (method) `game/__init__.py:65` `def __init__(self, prefix, aliases)`
- `_AliasFinder.find_spec` (method) `game/__init__.py:69` `def find_spec(self, fullname, path, target)`
- `register_aliases` (function) `game/__init__.py:82` `def register_aliases(prefix, aliases)` -- Устанавливает ленивые псевдонимы модулей для пакета ``prefix``.

## game/agents/ai.py
Depends on: `game/campaign/state/__init__.py`, `game/core/content.py`, `game/core/validation.py`, `game/world/__init__.py`, `game/world/nations.py`
Imported by: `game/campaign/state/actions.py`, `tests/test_ai.py`, `tests/test_strategy.py`
- `evaluate_actions` (function) `game/agents/ai.py:229` `def evaluate_actions(state, nation_key)`
- `choose_action` (function) `game/agents/ai.py:401` `def choose_action(state, nation_key)` -- Выбирает лучшее доступное действие или ``None``.
- `apply_action` (function) `game/agents/ai.py:410` `def apply_action(state, nation_key, action)`
- `run_ai_turns` (function) `game/agents/ai.py:517` `def run_ai_turns(state)`

## game/agents/diplomacy.py
Depends on: `game/campaign/state/__init__.py`, `game/core/content.py`, `game/core/validation.py`, `game/world/nations.py`
Imported by: `game/campaign/state/actions.py`, `game/screens/command/strategy.py`, `game/screens/politics/diplomacy.py`, `game/screens/politics/nations.py`
- `action_icon` (function) `game/agents/diplomacy.py:132` `def action_icon(action_key)`
- `actions_for` (function) `game/agents/diplomacy.py:173` `def actions_for(state, nation_key)`
- `find_action` (function) `game/agents/diplomacy.py:277` `def find_action(state, nation_key, action_key)` -- Находит действие по ключу или ``None``.
- `perform_action` (function) `game/agents/diplomacy.py:288` `def perform_action(state, nation_key, action_key)`
- `tick_diplomacy` (function) `game/agents/diplomacy.py:362` `def tick_diplomacy(state)`
- `pact_summary` (function) `game/agents/diplomacy.py:401` `def pact_summary(nation)`

## game/agents/fsm.py
Depends on: `game/army/units.py`, `game/campaign/spells.py`, `game/campaign/state/__init__.py`, `game/core/content.py`, `game/core/validation.py`, `game/world/nations.py`
Imported by: `game/politics/actions.py`, `game/politics/institutions.py`, `game/politics/laws/catalog.py`, `game/politics/projects/operations.py`, `game/screens/politics/council.py`
- `FsmCondition.matches` (method) `game/agents/fsm.py:100` `def matches(self, context)`
- `FsmLine.render` (method) `game/agents/fsm.py:128` `def render(self, context)` -- Текст строки или ``None``, если условие не выполнено.
- `FsmTransition.matches` (method) `game/agents/fsm.py:144` `def matches(self, text)`
- `FsmScenario.transition` (method) `game/agents/fsm.py:165` `def transition(self)`
- `FsmScenario.matches` (method) `game/agents/fsm.py:170` `def matches(self, text)`
- `FsmState.reply` (method) `game/agents/fsm.py:185` `def reply(self, context)`
- `FsmState.match` (method) `game/agents/fsm.py:191` `def match(self, user_text)`
- `FsmCatalog.state` (method) `game/agents/fsm.py:212` `def state(self, key)`
- `FsmCatalog.scenario_for` (method) `game/agents/fsm.py:217` `def scenario_for(self, entry)`
- `FiniteStateMachine.__init__` (method) `game/agents/fsm.py:423` `def __init__(self, catalog)`
- `FiniteStateMachine.state` (method) `game/agents/fsm.py:430` `def state(self)`
- `FiniteStateMachine.is_initial` (method) `game/agents/fsm.py:436` `def is_initial(self)`
- `FiniteStateMachine.reset` (method) `game/agents/fsm.py:441` `def reset(self)`
- `FiniteStateMachine.options` (method) `game/agents/fsm.py:447` `def options(self)`
- `FiniteStateMachine.choose` (method) `game/agents/fsm.py:471` `def choose(self, transition, context)`
- `FiniteStateMachine.handle` (method) `game/agents/fsm.py:477` `def handle(self, user_text, context)`
- `build_context` (function) `game/agents/fsm.py:513` `def build_context(state)` -- Показатели партии для шаблонов и условий FSM-сценариев.

## game/army/military/catalog.py
Depends on: `game/army/military/models.py`, `game/army/units.py`, `game/campaign/state/__init__.py`, `game/core/content.py`, `game/core/validation.py`
Imported by: `game/army/military/__init__.py`, `game/army/military/models.py`, `game/army/military/operations.py`, `game/army/military/runtime.py`, `game/society/demography_core.py`
- `district_def` (function) `game/army/military/catalog.py:894` `def district_def(state, key)`
- `district_name` (function) `game/army/military/catalog.py:911` `def district_name(state, key)`
- `modifier_for` (function) `game/army/military/catalog.py:917` `def modifier_for(instance)`
- `modifier_label` (function) `game/army/military/catalog.py:939` `def modifier_label(key)`
- `modifier_multiplier` (function) `game/army/military/catalog.py:945` `def modifier_multiplier(instance)`
- `status_def` (function) `game/army/military/catalog.py:951` `def status_def(key)`

## game/army/military/models.py
Depends on: `game/army/military/catalog.py`, `game/army/units.py`, `game/core/validation.py`, `game/society/__init__.py`
Imported by: `game/army/military/__init__.py`, `game/army/military/catalog.py`, `game/army/military/operations.py`, `game/army/military/runtime.py`
- `MilitaryCatalog.tab_keys` (method) `game/army/military/models.py:173` `def tab_keys(self)`
- `MilitaryCatalog.tab` (method) `game/army/military/models.py:178` `def tab(self, key)`
- `UnitInstance.to_dict` (method) `game/army/military/models.py:205` `def to_dict(self)`
- `UnitInstance.from_dict` (method) `game/army/military/models.py:225` `def from_dict(cls, data)`
- `Formation.to_dict` (method) `game/army/military/models.py:341` `def to_dict(self)`
- `Formation.from_dict` (method) `game/army/military/models.py:358` `def from_dict(cls, data)`

## game/army/military/operations.py
Depends on: `game/army/military/catalog.py`, `game/army/military/models.py`, `game/army/military/runtime.py`, `game/army/units.py`, `game/campaign/state/__init__.py`, `game/core/content.py`, `game/core/validation.py`
Imported by: `game/army/military/__init__.py`
- `create_formation` (function) `game/army/military/operations.py:67` `def create_formation(state, formation_key, district_key)`
- `collect` (function) `game/army/military/operations.py:148` `def collect(formation)`
- `disband_formation` (function) `game/army/military/operations.py:181` `def disband_formation(state, formation_id)`
- `adjacent_player_districts` (function) `game/army/military/operations.py:209` `def adjacent_player_districts(state, from_district)`
- `move_formation` (function) `game/army/military/operations.py:235` `def move_formation(state, formation_id, to_district)`
- `next_redeploy_target` (function) `game/army/military/operations.py:277` `def next_redeploy_target(state, formation)`
- `rps_multiplier` (function) `game/army/military/operations.py:287` `def rps_multiplier(attacker, defender)`
- `attack_targets` (function) `game/army/military/operations.py:411` `def attack_targets(state, from_district)`
- `attack_district` (function) `game/army/military/operations.py:426` `def attack_district(state, from_district, to_district, attacker_formation_ids)`
- `visit` (function) `game/army/military/operations.py:815` `def visit(formation_id)`
- `validate_state_data` (function) `game/army/military/operations.py:830` `def validate_state_data(raw, province_keys)`
- `state_to_dict` (function) `game/army/military/operations.py:903` `def state_to_dict(state)` -- Военный раздел состояния для JSON-сохранения.
- `ensure_state` (function) `game/army/military/operations.py:929` `def ensure_state(state)`
- `build_context` (function) `game/army/military/operations.py:973` `def build_context(state)`

## game/army/military/runtime.py
Depends on: `game/army/military/catalog.py`, `game/army/military/models.py`, `game/army/units.py`, `game/campaign/state/__init__.py`, `game/core/content.py`, `game/politics/laws/__init__.py`, `game/politics/projects/__init__.py`, `game/society/__init__.py`
Imported by: `game/army/military/__init__.py`, `game/army/military/operations.py`
- `formation_units` (function) `game/army/military/runtime.py:41` `def formation_units(state, formation)`
- `collect` (function) `game/army/military/runtime.py:50` `def collect(current)`
- `collect` (function) `game/army/military/runtime.py:72` `def collect(current)`
- `formation_status` (function) `game/army/military/runtime.py:88` `def formation_status(state, formation)` -- Статус укомплектованности: insufficient / optimal / excess.
- `formation_personnel` (function) `game/army/military/runtime.py:120` `def formation_personnel(state, formation)`
- `formation_attack` (function) `game/army/military/runtime.py:135` `def formation_attack(state, formation)` -- Базовая атакующая сила подразделения без RPS и рельефа.
- `formation_defense` (function) `game/army/military/runtime.py:141` `def formation_defense(state, formation)` -- Базовая оборонительная сила подразделения без RPS и рельефа.
- `formation_power` (function) `game/army/military/runtime.py:182` `def formation_power(state, formation)`
- `formation_modifier_counts` (function) `game/army/military/runtime.py:191` `def formation_modifier_counts(state, formation)`
- `formation_modifiers_text` (function) `game/army/military/runtime.py:202` `def formation_modifiers_text(state, formation)`
- `readiness_for` (function) `game/army/military/runtime.py:217` `def readiness_for(instance)` -- ``warrior_battles_more_than`` боёв — в воины.
- `readiness_label` (function) `game/army/military/runtime.py:257` `def readiness_label(key)` -- Название категории боеготовности из JSON.
- `readiness_counts` (function) `game/army/military/runtime.py:288` `def readiness_counts(state)`
- `refresh_readiness_levels` (function) `game/army/military/runtime.py:342` `def refresh_readiness_levels(state)`
- `normalize_readiness` (function) `game/army/military/runtime.py:352` `def normalize_readiness(state)`
- `finish_battle_readiness` (function) `game/army/military/runtime.py:360` `def finish_battle_readiness(state, participant_ids)`
- `unit_placement_allowed` (function) `game/army/military/runtime.py:384` `def unit_placement_allowed(state, unit_key, district_key)`
- `placement_reason` (function) `game/army/military/runtime.py:410` `def placement_reason(state, unit_key, district_key)`
- `recruit_placement_reason` (function) `game/army/military/runtime.py:445` `def recruit_placement_reason(state, unit_key, district_key)`
- `add_recruited_unit` (function) `game/army/military/runtime.py:515` `def add_recruited_unit(state, unit_key, district_key)`
- `remove_promoted_unit` (function) `game/army/military/runtime.py:530` `def remove_promoted_unit(state, unit_key)`
- `detach_instance` (function) `game/army/military/runtime.py:549` `def detach_instance(state, instance)`
- `academy_state` (function) `game/army/military/runtime.py:592` `def academy_state(state, key)`
- `academy_is_active` (function) `game/army/military/runtime.py:604` `def academy_is_active(state, key)`
- `academy_upkeep` (function) `game/army/military/runtime.py:610` `def academy_upkeep(state)`
- `academy_block_reason` (function) `game/army/military/runtime.py:621` `def academy_block_reason(state, key)`
- `open_academy` (function) `game/army/military/runtime.py:644` `def open_academy(state, key)`
- `assign_graduate` (function) `game/army/military/runtime.py:669` `def assign_graduate(state, formation_id, rank)`
- `tick_turn` (function) `game/army/military/runtime.py:719` `def tick_turn(state)`
- `redeploy_cost_text` (function) `game/army/military/runtime.py:759` `def redeploy_cost_text()`
- `formation_cost` (function) `game/army/military/runtime.py:770` `def formation_cost(definition, state)`
- `composition_shares` (function) `game/army/military/runtime.py:797` `def composition_shares(sex_shares, age_shares)`
- `formation_composition` (function) `game/army/military/runtime.py:809` `def formation_composition(state, formation)`
- `formation_block_reason` (function) `game/army/military/runtime.py:859` `def formation_block_reason(state, formation_key, district_key, unit_ids, child_ids)`
- `shares_from_instances` (function) `game/army/military/runtime.py:958` `def shares_from_instances(instances, kind)`

## game/campaign/saves.py
Depends on: `game/campaign/state/__init__.py`, `game/core/storage.py`
Imported by: `game/presentation/app.py`, `game/screens/core/saves.py`
- `SaveInfo.slot_label` (method) `game/campaign/saves.py:77` `def slot_label(self)`
- `SaveInfo.saved_at_label` (method) `game/campaign/saves.py:83` `def saved_at_label(self)`
- `SaveRepository.__init__` (method) `game/campaign/saves.py:114` `def __init__(self, directory)` -- Создаёт хранилище; ``None`` разрешает каталог слотов лениво.
- `SaveRepository.directory` (method) `game/campaign/saves.py:120` `def directory(self)`
- `SaveRepository.path` (method) `game/campaign/saves.py:127` `def path(self, slot)` -- Путь к JSON-файлу слота с проверкой имени.
- `SaveRepository.list` (method) `game/campaign/saves.py:188` `def list(self)`
- `SaveRepository.get` (method) `game/campaign/saves.py:208` `def get(self, slot)` -- Описание слота или ``None``, если файла нет/он повреждён.
- `SaveRepository.latest` (method) `game/campaign/saves.py:224` `def latest(self)` -- Самый свежий корректный слот или ``None``.
- `SaveRepository.save` (method) `game/campaign/saves.py:230` `def save(self, state, slot)`
- `SaveRepository.load` (method) `game/campaign/saves.py:256` `def load(self, slot)`
- `SaveRepository.delete` (method) `game/campaign/saves.py:287` `def delete(self, slot)` -- Удаляет слот; ``False`` — если файла уже не было.
- `SaveRepository.autosave` (method) `game/campaign/saves.py:299` `def autosave(self, state)`
- `save_path` (function) `game/campaign/saves.py:308` `def save_path(slot)`
- `list_saves` (function) `game/campaign/saves.py:314` `def list_saves()`
- `get_save` (function) `game/campaign/saves.py:320` `def get_save(slot)` -- Описание слота по умолчанию или ``None``.
- `latest_save` (function) `game/campaign/saves.py:326` `def latest_save()` -- Самый свежий слот по умолчанию или ``None``.
- `save_game` (function) `game/campaign/saves.py:332` `def save_game(state, slot)`
- `load_game` (function) `game/campaign/saves.py:346` `def load_game(slot)`
- `delete_save` (function) `game/campaign/saves.py:352` `def delete_save(slot)`
- `autosave` (function) `game/campaign/saves.py:358` `def autosave(state)`

## game/campaign/spells.py
Depends on: `game/core/content.py`, `game/core/validation.py`, `game/world/nations.py`
Imported by: `game/agents/fsm.py`, `game/campaign/state/__init__.py`, `game/campaign/state/actions.py`, `game/campaign/state/base.py`, `game/campaign/state/models.py`, `game/campaign/state/serialization.py`, `game/screens/command/magic.py`, `tests/test_magic.py`, `tests/test_paid_content.py`, `tests/test_politics_enactment.py`, `tests/test_text_fit.py`
- `Spell.hits_enemy` (method) `game/campaign/spells.py:107` `def hits_enemy(self)`
- `Spell.sustained` (method) `game/campaign/spells.py:113` `def sustained(self)`
- `category_label` (function) `game/campaign/spells.py:370` `def category_label(category)`
- `category_icon` (function) `game/campaign/spells.py:376` `def category_icon(category)`
- `spells_by_category` (function) `game/campaign/spells.py:382` `def spells_by_category(category)` -- Заклинания одной категории в порядке объявления в JSON.
- `spell_cost_text` (function) `game/campaign/spells.py:388` `def spell_cost_text(spell)` -- Цена заклинания в мане по шаблону ``texts.cost``.
- `spell_upkeep_text` (function) `game/campaign/spells.py:394` `def spell_upkeep_text(spell)`
- `spell_duration_text` (function) `game/campaign/spells.py:400` `def spell_duration_text(spell)`
- `spell_meta_text` (function) `game/campaign/spells.py:413` `def spell_meta_text(spell, target_name)`
- `active_spell_status` (function) `game/campaign/spells.py:425` `def active_spell_status(effect)`
- `spell_target_label` (function) `game/campaign/spells.py:438` `def spell_target_label(state)`
- `set_spell_target` (function) `game/campaign/spells.py:444` `def set_spell_target(state, key)`

## game/campaign/state/actions.py
Depends on: `game/agents/ai.py`, `game/agents/diplomacy.py`, `game/army/military/__init__.py`, `game/campaign/spells.py`, `game/campaign/state/models.py`, `game/core/content.py`, `game/politics/actions.py`, `game/politics/laws/__init__.py`, `game/politics/projects/__init__.py`, `game/politics/strategy.py`, `game/society/demography.py`, `game/world/__init__.py`, `game/world/nations.py`
Imported by: `game/campaign/state/__init__.py`
- `GameStateActions.spell_block_reason` (method) `game/campaign/state/actions.py:29` `def spell_block_reason(self, spell_key, target)`
- `GameStateActions.cast_spell` (method) `game/campaign/state/actions.py:48` `def cast_spell(self, spell_key, target)` -- проклятия и ворожба — дебафф на державу ``target`` (по умолчанию выбранную в ``spell_target``). Ритуалы и ворожба...
- `GameStateActions.support_recalculation_due` (method) `game/campaign/state/actions.py:276` `def support_recalculation_due(self)`
- `GameStateActions.recalculate_support` (method) `game/campaign/state/actions.py:306` `def recalculate_support(self)` -- Меняются только институты из ``recalculation.institutions``; шкалы
- `GameStateActions.political_action_block_reason` (method) `game/campaign/state/actions.py:338` `def political_action_block_reason(self, action_key, mode)`
- `GameStateActions.enact_political_action` (method) `game/campaign/state/actions.py:378` `def enact_political_action(self, action_key, mode)` -- сразу: правило учитывается в расчётах через ``political_rule_effect``, детерминированно в ``log``. Указ с судебным...
- `GameStateActions.review_political_decrees` (method) `game/campaign/state/actions.py:457` `def review_political_decrees(self)` -- Вызывается из ``end_turn`` после перехода на новый ход. Срок хранится в поле ``review_turn``, поэтому каждый ход...
- `GameStateActions.law_bill_block_reason` (method) `game/campaign/state/actions.py:527` `def law_bill_block_reason(self, law_key, kind)` -- действующими законами и законопроектами, требования ``requires`` и действующие законы и цена. Причины и тексты...
- `GameStateActions.propose_law` (method) `game/campaign/state/actions.py:637` `def propose_law(self, law_key)`
- `GameStateActions.repeal_law` (method) `game/campaign/state/actions.py:642` `def repeal_law(self, law_key)`
- `GameStateActions.review_law_bills` (method) `game/campaign/state/actions.py:690` `def review_law_bills(self)` -- дополнительные активные законы (``complements``) и разовые эффекты, при отмене — разовые последствия ``on_repeal``....
- `GameStateActions.end_turn` (method) `game/campaign/state/actions.py:822` `def end_turn(self)`

## game/campaign/state/base.py
Depends on: `game/army/military/__init__.py`, `game/army/units.py`, `game/campaign/spells.py`, `game/campaign/state/models.py`, `game/core/content.py`, `game/politics/actions.py`, `game/politics/factions/coup.py`, `game/politics/institutions.py`, `game/politics/laws/__init__.py`, `game/politics/projects/__init__.py`, `game/society/demography.py`, `game/world/__init__.py`, `game/world/nations.py`
Imported by: `game/campaign/state/__init__.py`
- `GameStateBase.ensure_magic` (method) `game/campaign/state/base.py:123` `def ensure_magic(self)`
- `GameStateBase.ensure_strategy` (method) `game/campaign/state/base.py:136` `def ensure_strategy(self)`
- `GameStateBase.ensure_observed` (method) `game/campaign/state/base.py:154` `def ensure_observed(self)`
- `GameStateBase.ensure_funding` (method) `game/campaign/state/base.py:164` `def ensure_funding(self)` -- получают начальный уровень из ``institutions.json``, неизвестные
- `GameStateBase.ensure_projects` (method) `game/campaign/state/base.py:183` `def ensure_projects(self)`
- `GameStateBase.ensure_politics` (method) `game/campaign/state/base.py:199` `def ensure_politics(self)`
- `GameStateBase.ensure_support` (method) `game/campaign/state/base.py:242` `def ensure_support(self)` -- Приводит шкалы поддержки к ключам JSON и допустимому диапазону.
- `GameStateBase.support_value` (method) `game/campaign/state/base.py:281` `def support_value(self, key)`
- `GameStateBase.adjust_support` (method) `game/campaign/state/base.py:290` `def adjust_support(self, key, delta)` -- Сдвигает шкалу поддержки и ограничивает результат диапазоном JSON.
- `GameStateBase.active_political_acts` (method) `game/campaign/state/base.py:314` `def active_political_acts(self)`
- `GameStateBase.political_action_section` (method) `game/campaign/state/base.py:326` `def political_action_section(self, action_key)` -- Статус действия: ``active_decree``/``active_law``/``on_review``/``overturned`` или ``""``.
- `GameStateBase.political_rule_effects` (method) `game/campaign/state/base.py:339` `def political_rule_effects(self)`
- `GameStateBase.political_rule_effect` (method) `game/campaign/state/base.py:356` `def political_rule_effect(self, rule)`
- `GameStateBase.ensure_military` (method) `game/campaign/state/base.py:361` `def ensure_military(self)`
- `GameStateBase.ensure_demography` (method) `game/campaign/state/base.py:366` `def ensure_demography(self)`
- `GameStateBase.demography_summary` (method) `game/campaign/state/base.py:371` `def demography_summary(self)`
- `GameStateBase.demography_context` (method) `game/campaign/state/base.py:376` `def demography_context(self)`
- `GameStateBase.observe_province` (method) `game/campaign/state/base.py:381` `def observe_province(self, key)`
- `GameStateBase.visibility_at` (method) `game/campaign/state/base.py:390` `def visibility_at(self, key)`
- `GameStateBase.province_visibility` (method) `game/campaign/state/base.py:414` `def province_visibility(self, key)` -- Псевдоним :meth:`visibility_at`.
- `GameStateBase.is_observed` (method) `game/campaign/state/base.py:419` `def is_observed(self, key, threshold)`
- `GameStateBase.fog_by_owner` (method) `game/campaign/state/base.py:424` `def fog_by_owner(self)`
- `GameStateBase.strategy_spent` (method) `game/campaign/state/base.py:439` `def strategy_spent(self)`
- `GameStateBase.raid_damage_reduction` (method) `game/campaign/state/base.py:445` `def raid_damage_reduction(self)`
- `GameStateBase.active_effects_for` (method) `game/campaign/state/base.py:459` `def active_effects_for(self, target)`
- `GameStateBase.effect_active` (method) `game/campaign/state/base.py:466` `def effect_active(self, spell_key, target)`
- `GameStateBase.date_label` (method) `game/campaign/state/base.py:571` `def date_label(self)`
- `GameStateBase.player_provinces` (method) `game/campaign/state/base.py:577` `def player_provinces(self)`
- `GameStateBase.foreign_nations` (method) `game/campaign/state/base.py:583` `def foreign_nations(self)`
- `GameStateBase.ensure_nations` (method) `game/campaign/state/base.py:592` `def ensure_nations(self)`
- `GameStateBase.nation_state` (method) `game/campaign/state/base.py:606` `def nation_state(self, key)`
- `GameStateBase.nation_provinces` (method) `game/campaign/state/base.py:611` `def nation_provinces(self, key)`
- `GameStateBase.nation_population` (method) `game/campaign/state/base.py:616` `def nation_population(self, key)`
- `GameStateBase.nation_income` (method) `game/campaign/state/base.py:621` `def nation_income(self, key)`
- `GameStateBase.effective_nation_army` (method) `game/campaign/state/base.py:643` `def effective_nation_army(self, key)`
- `GameStateBase.strongest_foreign` (method) `game/campaign/state/base.py:657` `def strongest_foreign(self)`
- `GameStateBase.get_province` (method) `game/campaign/state/base.py:669` `def get_province(self, key)` -- Провинция по ключу или ``None``.
- `GameStateBase.inflation_parts` (method) `game/campaign/state/base.py:679` `def inflation_parts(self)`
- `GameStateBase.inflation_rate` (method) `game/campaign/state/base.py:684` `def inflation_rate(self)`
- `GameStateBase.inflation_multiplier` (method) `game/campaign/state/base.py:689` `def inflation_multiplier(self)` -- Множитель золотых цен: ``1.0 + inflation_rate()``.
- `GameStateBase.inflated_money` (method) `game/campaign/state/base.py:694` `def inflated_money(self, amount)`
- `GameStateBase.inflated_price` (method) `game/campaign/state/base.py:699` `def inflated_price(self, money, mana)`
- `GameStateBase.tax_income_preview` (method) `game/campaign/state/base.py:704` `def tax_income_preview(self)`
- `GameStateBase.army_upkeep` (method) `game/campaign/state/base.py:719` `def army_upkeep(self)`
- `GameStateBase.funding_upkeep` (method) `game/campaign/state/base.py:728` `def funding_upkeep(self)`
- `GameStateBase.ministry_effects` (method) `game/campaign/state/base.py:733` `def ministry_effects(self)`
- `GameStateBase.ministry_army_bonus` (method) `game/campaign/state/base.py:738` `def ministry_army_bonus(self)`
- `GameStateBase.ministry_mana_bonus` (method) `game/campaign/state/base.py:743` `def ministry_mana_bonus(self)`
- `GameStateBase.expense_reduction_fraction` (method) `game/campaign/state/base.py:748` `def expense_reduction_fraction(self)`
- `GameStateBase.academy_upkeep` (method) `game/campaign/state/base.py:756` `def academy_upkeep(self)`
- `GameStateBase.gross_expenses` (method) `game/campaign/state/base.py:761` `def gross_expenses(self)`
- `GameStateBase.expense_saving` (method) `game/campaign/state/base.py:766` `def expense_saving(self)`
- `GameStateBase.total_expenses` (method) `game/campaign/state/base.py:771` `def total_expenses(self)`
- `GameStateBase.net_income` (method) `game/campaign/state/base.py:776` `def net_income(self)`
- `GameStateBase.army_power` (method) `game/campaign/state/base.py:781` `def army_power(self)`
- `GameStateBase.mana_regen` (method) `game/campaign/state/base.py:806` `def mana_regen(self)`
- `GameStateBase.develop_cost` (method) `game/campaign/state/base.py:824` `def develop_cost(self, province)`
- `GameStateBase.build_block_reason` (method) `game/campaign/state/base.py:830` `def build_block_reason(self, province)`
- `GameStateBase.develop_province` (method) `game/campaign/state/base.py:844` `def develop_province(self, key)` -- после ``rules.DEVELOP_BUILD_TURNS`` завершений хода. Количество
- `GameStateBase.construction_sites` (method) `game/campaign/state/base.py:872` `def construction_sites(self)`
- `GameStateBase.tick_construction` (method) `game/campaign/state/base.py:877` `def tick_construction(self)`
- `GameStateBase.set_tax_rate` (method) `game/campaign/state/base.py:898` `def set_tax_rate(self, value)`
- `GameStateBase.recruit_block_reason` (method) `game/campaign/state/base.py:924` `def recruit_block_reason(self, unit_key, count)` -- Причина запрета найма ``count`` единиц или пустая строка.
- `GameStateBase.recruit` (method) `game/campaign/state/base.py:951` `def recruit(self, unit_key, count)` -- Нанимает ``count`` единиц одной цены и возвращает ``(успех, сообщение)``.
- `GameStateBase.disband` (method) `game/campaign/state/base.py:980` `def disband(self, unit_key)`

## game/campaign/state/models.py
Depends on: `game/army/units.py`, `game/campaign/spells.py`, `game/core/content.py`, `game/core/validation.py`, `game/politics/actions.py`, `game/world/__init__.py`, `game/world/nations.py`
Imported by: `game/campaign/state/__init__.py`, `game/campaign/state/actions.py`, `game/campaign/state/base.py`, `game/campaign/state/serialization.py`
- `default_province_tier` (function) `game/campaign/state/models.py:55` `def default_province_tier(key)`
- `Province.is_building` (method) `game/campaign/state/models.py:260` `def is_building(self)`
- `Province.target_development` (method) `game/campaign/state/models.py:266` `def target_development(self)`
- `Province.tier_rank` (method) `game/campaign/state/models.py:272` `def tier_rank(self)`
- `Province.owner_label` (method) `game/campaign/state/models.py:278` `def owner_label(self)`
- `Province.terrain_label` (method) `game/campaign/state/models.py:284` `def terrain_label(self)`
- `Province.is_player` (method) `game/campaign/state/models.py:290` `def is_player(self)`
- `Province.tax_income` (method) `game/campaign/state/models.py:295` `def tax_income(self, tax_rate)`
- `Province.to_dict` (method) `game/campaign/state/models.py:301` `def to_dict(self)`
- `Province.from_dict` (method) `game/campaign/state/models.py:321` `def from_dict(cls, data)` -- Восстанавливает провинцию из JSON с проверкой полей.
- `default_manpower` (function) `game/campaign/state/models.py:377` `def default_manpower()`
- `make_provinces` (function) `game/campaign/state/models.py:481` `def make_provinces()`
- `Metrics.total_manpower` (method) `game/campaign/state/models.py:512` `def total_manpower(self)`
- `Metrics.spend_money` (method) `game/campaign/state/models.py:517` `def spend_money(self, amount)`
- `Metrics.spend_mana` (method) `game/campaign/state/models.py:525` `def spend_mana(self, amount)`
- `Metrics.has_manpower` (method) `game/campaign/state/models.py:533` `def has_manpower(self, cost)`
- `Metrics.take_manpower` (method) `game/campaign/state/models.py:538` `def take_manpower(self, cost)` -- Списывает людей по сословиям; ``False`` — если не хватает.
- `Metrics.add_manpower` (method) `game/campaign/state/models.py:547` `def add_manpower(self, gain)`
- `Metrics.to_dict` (method) `game/campaign/state/models.py:553` `def to_dict(self)`
- `Metrics.from_dict` (method) `game/campaign/state/models.py:565` `def from_dict(cls, data)`
- `ForeignNation.config` (method) `game/campaign/state/models.py:620` `def config(self)` -- Статическое описание державы из справочника или ``None``.
- `ForeignNation.name` (method) `game/campaign/state/models.py:626` `def name(self)`
- `ForeignNation.relation_label` (method) `game/campaign/state/models.py:633` `def relation_label(self)`
- `ForeignNation.to_dict` (method) `game/campaign/state/models.py:638` `def to_dict(self)`
- `ForeignNation.from_dict` (method) `game/campaign/state/models.py:654` `def from_dict(cls, key, data)`
- `default_foreign_nations` (function) `game/campaign/state/models.py:705` `def default_foreign_nations()`
- `ActiveEffect.in_residual` (method) `game/campaign/state/models.py:750` `def in_residual(self)`
- `ActiveEffect.to_dict` (method) `game/campaign/state/models.py:755` `def to_dict(self)`
- `ActiveEffect.from_dict` (method) `game/campaign/state/models.py:769` `def from_dict(cls, data)`
- `PoliticalAct.definition` (method) `game/campaign/state/models.py:831` `def definition(self)` -- Политическое действие из каталога или ``None``.
- `PoliticalAct.has_review` (method) `game/campaign/state/models.py:837` `def has_review(self)`
- `PoliticalAct.enacted_date` (method) `game/campaign/state/models.py:843` `def enacted_date(self)`
- `PoliticalAct.review_date` (method) `game/campaign/state/models.py:849` `def review_date(self)`
- `PoliticalAct.to_dict` (method) `game/campaign/state/models.py:856` `def to_dict(self)`
- `PoliticalAct.from_dict` (method) `game/campaign/state/models.py:867` `def from_dict(cls, data)` -- Восстанавливает акт из JSON с проверкой полей и режима.

## game/campaign/state/serialization.py
Depends on: `game/army/military/__init__.py`, `game/army/units.py`, `game/campaign/spells.py`, `game/campaign/state/__init__.py`, `game/campaign/state/models.py`, `game/core/validation.py`, `game/politics/actions.py`, `game/politics/factions/coup.py`, `game/politics/factions/state.py`, `game/politics/institutions.py`, `game/politics/laws/__init__.py`, `game/politics/projects/__init__.py`, `game/society/demography.py`, `game/world/__init__.py`, `game/world/nations.py`
Imported by: `game/campaign/state/__init__.py`
- `GameStateSerialization.to_dict` (method) `game/campaign/state/serialization.py:288` `def to_dict(self)` -- Полное состояние партии для JSON-сохранения.
- `GameStateSerialization.from_dict` (method) `game/campaign/state/serialization.py:369` `def from_dict(cls, data)` -- Восстанавливает партию из JSON-словаря.

## game/campaign/story.py
Depends on: `game/campaign/state/__init__.py`, `game/core/content.py`, `game/core/validation.py`, `game/world/nations.py`
Imported by: `game/presentation/app.py`, `game/screens/narrative/story.py`, `tests/test_politics_overview_ui.py`
- `Slide.kind_label` (method) `game/campaign/story.py:196` `def kind_label(self)`
- `intro_slides` (function) `game/campaign/story.py:281` `def intro_slides(state)`
- `report_slides` (function) `game/campaign/story.py:500` `def report_slides(state)`
- `turn_slides` (function) `game/campaign/story.py:523` `def turn_slides(state)`

## game/core/content.py
Imported by: `game/agents/ai.py`, `game/agents/diplomacy.py`, `game/agents/fsm.py`, `game/army/military/catalog.py`, `game/army/military/operations.py`, `game/army/military/runtime.py`, `game/army/units.py`, `game/campaign/spells.py`, `game/campaign/state/actions.py`, `game/campaign/state/base.py`, `game/campaign/state/models.py`, `game/campaign/story.py`, `game/mapping/audit.py`, `game/politics/actions.py`, `game/politics/decisions.py`, `game/politics/factions/state.py`, `game/politics/institutions.py`, `game/politics/laws/catalog.py`, `game/politics/projects/catalog.py`, `game/politics/projects/operations.py`, `game/politics/strategy.py`, `game/screens/command/magic.py`, `game/screens/command/military/base.py`, `game/screens/command/military/draw.py`, `game/screens/command/military/events.py`, `game/screens/narrative/demography.py`, `game/screens/politics/council.py`, `game/screens/politics/laws/base.py`, `game/screens/politics/laws/draw.py`, `game/screens/politics/support/screen.py`, `game/screens/realm/army.py`, `game/screens/realm/court.py`, `game/screens/realm/institutions.py`, `game/screens/realm/projects/base.py`, `game/screens/realm/projects/draw.py`, `game/screens/realm/projects/events.py`, `game/society/demography_catalog.py`, `game/society/demography_core.py`, `game/society/demography_profile.py`, `game/world/mapdata.py`, `game/world/nations.py`, `game/world/rules.py`, `game/world/settlements.py`, `tests/test_institutions.py`, `tests/test_laws.py`, `tests/test_politics.py`, `tests/test_politics_coup.py`, `tests/test_politics_court.py`, `tests/test_politics_enactment.py`, `tests/test_politics_overview_ui.py`, `tests/test_politics_support.py`, `tests/test_politics_support_ui.py`, `tests/test_politics_ui.py`
- `config_dir` (function) `game/core/content.py:29` `def config_dir()` -- Каталог конфигов: ``PEPEL_CONFIG_DIR`` или ``configs/`` в корне.
- `defaults_dir` (function) `game/core/content.py:36` `def defaults_dir()`
- `read_json_object` (function) `game/core/content.py:42` `def read_json_object(path)` -- Читает JSON-объект; при любой ошибке возвращает пустой словарь.
- `load_packaged` (function) `game/core/content.py:52` `def load_packaged(name)` -- Читает упакованный снимок ``game/defaults/<name>.json``.
- `load_shipped` (function) `game/core/content.py:67` `def load_shipped(name, parser)` -- Возвращает валидный ``configs/<name>.json`` или упакованный снимок.
- `deep_merge` (function) `game/core/content.py:101` `def deep_merge(base, override)` -- Рекурсивно накладывает ``override`` на ``base``, не меняя аргументы.
- `ConfigLoader.__init__` (method) `game/core/content.py:123` `def __init__(self, directory)` -- Создаёт загрузчик; ``None`` выбирает ``config_dir()`` при каждом вызове.
- `ConfigLoader.directory` (method) `game/core/content.py:130` `def directory(self)` -- Каталог конфигов: явный путь или ``config_dir()``.
- `ConfigLoader.warnings` (method) `game/core/content.py:135` `def warnings(self)`
- `ConfigLoader.reset_warnings` (method) `game/core/content.py:140` `def reset_warnings(self)`
- `ConfigLoader.warn` (method) `game/core/content.py:145` `def warn(self, message)`
- `ConfigLoader.load` (method) `game/core/content.py:151` `def load(self, name, default)` -- Читает ``<name>.json`` и рекурсивно накладывает на ``default``.
- `ConfigLoader.load_validated` (method) `game/core/content.py:196` `def load_validated(self, name, default, parser)` -- Загружает конфиг, проверяет парсером и откатывается на ``default``.
- `warnings` (function) `game/core/content.py:223` `def warnings()`
- `reset_warnings` (function) `game/core/content.py:229` `def reset_warnings()`
- `warn` (function) `game/core/content.py:235` `def warn(message)`
- `load_config` (function) `game/core/content.py:241` `def load_config(name, default)` -- Совместимый фасад: ``ConfigLoader.load`` загрузчика по умолчанию.
- `load_validated` (function) `game/core/content.py:252` `def load_validated(name, default, parser)` -- Совместимый фасад: ``ConfigLoader.load_validated`` по умолчанию.
- `render` (function) `game/core/content.py:276` `def render()`

## game/core/settings.py
Depends on: `game/core/storage.py`
Imported by: `game/presentation/app.py`, `tests/test_app_flow.py`, `tests/test_saves.py`
- `Settings.to_dict` (method) `game/core/settings.py:22` `def to_dict(self)` -- Настройки в формате JSON.
- `Settings.from_dict` (method) `game/core/settings.py:28` `def from_dict(cls, data)` -- Безопасно читает настройки из произвольного JSON-значения.
- `SettingsStore.__init__` (method) `game/core/settings.py:44` `def __init__(self, path)` -- Создаёт хранилище; ``None`` разрешает путь настроек лениво.
- `SettingsStore.path` (method) `game/core/settings.py:50` `def path(self)` -- Путь к JSON-файлу настроек.
- `SettingsStore.load` (method) `game/core/settings.py:55` `def load(self)`
- `SettingsStore.save` (method) `game/core/settings.py:64` `def save(self, settings)`
- `load_settings` (function) `game/core/settings.py:78` `def load_settings()`
- `save_settings` (function) `game/core/settings.py:84` `def save_settings(settings)`

## game/core/storage.py
Imported by: `game/campaign/saves.py`, `game/core/settings.py`, `game/screens/core/saves.py`, `tests/test_saves.py`
- `data_dir` (function) `game/core/storage.py:18` `def data_dir()`
- `saves_dir` (function) `game/core/storage.py:27` `def saves_dir()`
- `settings_path` (function) `game/core/storage.py:35` `def settings_path()`
- `write_json_atomic` (function) `game/core/storage.py:41` `def write_json_atomic(path, payload)` -- Пишет JSON во временный файл и атомарно заменяет ``path``.

## game/core/validation.py
Imported by: `game/agents/ai.py`, `game/agents/diplomacy.py`, `game/agents/fsm.py`, `game/army/military/catalog.py`, `game/army/military/models.py`, `game/army/military/operations.py`, `game/army/units.py`, `game/campaign/spells.py`, `game/campaign/state/models.py`, `game/campaign/state/serialization.py`, `game/campaign/story.py`, `game/politics/actions.py`, `game/politics/decisions.py`, `game/politics/factions/catalog.py`, `game/politics/factions/coup.py`, `game/politics/institutions.py`, `game/politics/laws/catalog.py`, `game/politics/laws/consequences.py`, `game/politics/laws/state.py`, `game/politics/projects/catalog.py`, `game/society/demography_catalog.py`, `game/society/demography_core.py`, `game/world/mapdata.py`, `game/world/nations.py`, `game/world/rules.py`, `game/world/settlements.py`, `tests/test_validation.py`
- `number` (function) `game/core/validation.py:20` `def number(value, where)` -- Проверяет конечное число и возвращает ``float``.
- `integer` (function) `game/core/validation.py:41` `def integer(value, where)` -- Проверяет целое число (``bool`` целым не считается).
- `boolean` (function) `game/core/validation.py:59` `def boolean(value, where)`
- `text` (function) `game/core/validation.py:67` `def text(value, where)`
- `mapping` (function) `game/core/validation.py:77` `def mapping(value, where)` -- Проверяет JSON-объект и при необходимости его непустоту.
- `sequence` (function) `game/core/validation.py:87` `def sequence(value, where)` -- Проверяет JSON-массив и при необходимости его непустоту.
- `string_sequence` (function) `game/core/validation.py:97` `def string_sequence(value, where)`
- `require_keys` (function) `game/core/validation.py:106` `def require_keys(data, keys, where)`
- `require_string_values` (function) `game/core/validation.py:118` `def require_string_values(data, where)`

## game/mapping/audit.py
Depends on: `game/campaign/state/__init__.py`, `game/core/content.py`, `game/mapping/__init__.py`, `game/world/mapdata.py`, `game/world/nations.py`, `game/world/settlements.py`
Imported by: `game/map_audit.py`, `tests/test_map_audit.py`
- `MapAudit.__init__` (method) `game/mapping/audit.py:52` `def __init__(self)`
- `MapAudit.run` (method) `game/mapping/audit.py:62` `def run(self)`
- `main` (function) `game/mapping/audit.py:212` `def main()`

## game/mapping/map_labels.py
Depends on: `game/mapping/mapview/__init__.py`, `game/world/settlements.py`
Imported by: `game/screens/core/map_screen/base.py`, `game/screens/core/map_screen/map_view.py`
- `SettlementPlateLayout.__init__` (method) `game/mapping/map_labels.py:45` `def __init__(self, fonts)`
- `SettlementPlateLayout.layout` (method) `game/mapping/map_labels.py:62` `def layout(self, settlements)`

## game/mapping/mapview/core.py
Depends on: `game/mapping/mapview/geometry.py`, `game/world/__init__.py`
Imported by: `game/mapping/mapview/__init__.py`, `game/mapping/mapview/scene.py`
- `lod_level_for_zoom` (function) `game/mapping/mapview/core.py:36` `def lod_level_for_zoom(zoom)` -- Индекс максимального видимого уровня LOD (0 — только столицы).
- `visible_tiers` (function) `game/mapping/mapview/core.py:46` `def visible_tiers(zoom)`
- `settlement_visible` (function) `game/mapping/mapview/core.py:52` `def settlement_visible(province_or_tier, zoom)`
- `visible_provinces` (function) `game/mapping/mapview/core.py:67` `def visible_provinces(provinces, zoom)` -- Провинции, чьи населённые пункты видны при масштабе ``zoom``.
- `visible_settlements` (function) `game/mapping/mapview/core.py:77` `def visible_settlements(settlements, zoom)` -- Синоним :func:`visible_provinces` для списка поселений/провинций.
- `MapCamera.__init__` (method) `game/mapping/mapview/core.py:95` `def __init__(self, zoom, center_x, center_y)`
- `MapCamera.reset` (method) `game/mapping/mapview/core.py:113` `def reset(self)`
- `MapCamera.clamp` (method) `game/mapping/mapview/core.py:120` `def clamp(self)`
- `MapCamera.chart_rect` (method) `game/mapping/mapview/core.py:128` `def chart_rect(self, base_chart)`
- `MapCamera.world_to_screen` (method) `game/mapping/mapview/core.py:139` `def world_to_screen(self, base_chart, nx, ny)`
- `MapCamera.screen_to_world` (method) `game/mapping/mapview/core.py:146` `def screen_to_world(self, base_chart, pos)`
- `MapCamera.zoom_at` (method) `game/mapping/mapview/core.py:157` `def zoom_at(self, factor, anchor, base_chart)` -- Меняет масштаб в ``factor`` раз, сохраняя точку под курсором.
- `MapCamera.zoom_by` (method) `game/mapping/mapview/core.py:179` `def zoom_by(self, factor, base_chart)`
- `MapCamera.pan_by` (method) `game/mapping/mapview/core.py:184` `def pan_by(self, dx, dy, base_chart)`
- `MapViewport.__init__` (method) `game/mapping/mapview/core.py:204` `def __init__(self, camera)`
- `MapViewport.reset` (method) `game/mapping/mapview/core.py:221` `def reset(self)`
- `MapViewport.zoom_at` (method) `game/mapping/mapview/core.py:228` `def zoom_at(self, factor, anchor, base_chart)`
- `MapViewport.pan_by` (method) `game/mapping/mapview/core.py:238` `def pan_by(self, dx, dy, base_chart)`
- `MapViewport.handle_event` (method) `game/mapping/mapview/core.py:250` `def handle_event(self, event)` -- Обрабатывает навигацию; ``True`` — событие поглощено.

## game/mapping/mapview/geometry.py
Depends on: `game/world/mapdata.py`
Imported by: `game/mapping/mapview/__init__.py`, `game/mapping/mapview/core.py`, `game/mapping/mapview/scene.py`
- `shade` (function) `game/mapping/mapview/geometry.py:18` `def shade(color, factor)`
- `smooth` (function) `game/mapping/mapview/geometry.py:24` `def smooth(points, iterations)`
- `fit_chart` (function) `game/mapping/mapview/geometry.py:52` `def fit_chart(rect)`
- `point` (function) `game/mapping/mapview/geometry.py:66` `def point(chart, nx, ny)`
- `polygon` (function) `game/mapping/mapview/geometry.py:75` `def polygon(chart, points)` -- Строит экранный многоугольник; ``iterations=0`` сохраняет вершины.
- `point_in_polygon` (function) `game/mapping/mapview/geometry.py:87` `def point_in_polygon(pos, shape)`
- `point_on_land` (function) `game/mapping/mapview/geometry.py:105` `def point_on_land(chart, pos, land_shapes, land_holes)`
- `jagged_shape` (function) `game/mapping/mapview/geometry.py:204` `def jagged_shape(points, key)`
- `jagged_polygon` (function) `game/mapping/mapview/geometry.py:222` `def jagged_polygon(chart, points, key)`
- `dashed_line` (function) `game/mapping/mapview/geometry.py:235` `def dashed_line(surface, color, start, end)`

## game/mapping/mapview/scene.py
Depends on: `game/mapping/mapview/core.py`, `game/mapping/mapview/geometry.py`, `game/presentation/__init__.py`, `game/world/mapdata.py`
Imported by: `game/mapping/mapview/__init__.py`
- `draw_sea` (function) `game/mapping/mapview/scene.py:63` `def draw_sea(surface, chart, fonts, sea_labels)`
- `draw_sea_labels` (function) `game/mapping/mapview/scene.py:149` `def draw_sea_labels(surface, chart, fonts, sea_labels)`
- `draw_neatline` (function) `game/mapping/mapview/scene.py:165` `def draw_neatline(surface, chart)`
- `clear_map_cache` (function) `game/mapping/mapview/scene.py:198` `def clear_map_cache()`
- `has_backdrop` (function) `game/mapping/mapview/scene.py:421` `def has_backdrop()`
- `draw_backdrop` (function) `game/mapping/mapview/scene.py:427` `def draw_backdrop(surface, chart)` -- Рисует ``backdrop`` карты и мягко подсвечивает выбранную державу.
- `draw_land` (function) `game/mapping/mapview/scene.py:483` `def draw_land(surface, chart)`
- `draw_fog` (function) `game/mapping/mapview/scene.py:543` `def draw_fog(surface, chart, region_shapes, visibility)`
- `draw_relief` (function) `game/mapping/mapview/scene.py:662` `def draw_relief(surface, chart, fonts)` -- Озёра, реки, горы и леса из ``map_tiles.png``.
- `draw_roads` (function) `game/mapping/mapview/scene.py:680` `def draw_roads(surface, centers, roads)`

## game/politics/actions.py
Depends on: `game/agents/fsm.py`, `game/campaign/state/__init__.py`, `game/core/content.py`, `game/core/validation.py`, `game/politics/factions/__init__.py`
Imported by: `game/campaign/state/actions.py`, `game/campaign/state/base.py`, `game/campaign/state/models.py`, `game/campaign/state/serialization.py`, `game/config.py`, `game/politics/factions/state.py`, `game/politics/laws/catalog.py`, `game/politics/laws/consequences.py`, `tests/test_laws.py`, `tests/test_politics.py`, `tests/test_politics_coup.py`, `tests/test_politics_court.py`, `tests/test_politics_discontent.py`, `tests/test_politics_enactment.py`, `tests/test_politics_factions.py`, `tests/test_politics_overview_ui.py`, `tests/test_politics_support.py`, `tests/test_politics_support_ui.py`, `tests/test_politics_ui.py`
- `CourtRules.roll` (method) `game/politics/actions.py:216` `def roll(self, action_key, enacted_turn, review_turn)` -- Не использует ``random`` и не зависит от порядка вызовов: одно и то
- `CourtRules.should_overturn` (method) `game/politics/actions.py:233` `def should_overturn(self, action_key, risk, enacted_turn, review_turn)` -- Признаёт ли суд указ незаконным при риске из JSON.
- `PoliticsCatalog.action_keys` (method) `game/politics/actions.py:287` `def action_keys(self)` -- Ключи действий в порядке JSON.
- `PoliticsCatalog.action` (method) `game/politics/actions.py:292` `def action(self, key)` -- Действие по ключу или ``None``.
- `actions_for_mode` (function) `game/politics/actions.py:912` `def actions_for_mode(mode)`
- `initial_support_people` (function) `game/politics/actions.py:930` `def initial_support_people()` -- Стартовые значения шкал народных категорий из ``politics.json``.
- `initial_support_institutions` (function) `game/politics/actions.py:940` `def initial_support_institutions()` -- Стартовые значения шкал институтов из ``politics.json``.
- `build_context` (function) `game/politics/actions.py:950` `def build_context(state)`

## game/politics/decisions.py
Depends on: `game/campaign/state/__init__.py`, `game/core/content.py`, `game/core/validation.py`, `game/politics/institutions.py`, `game/world/__init__.py`
Imported by: `game/screens/politics/decisions.py`, `game/screens/realm/institutions.py`
- `category_icon` (function) `game/politics/decisions.py:281` `def category_icon(category)`
- `available_decisions` (function) `game/politics/decisions.py:615` `def available_decisions(state)` -- ``funding_step`` задаёт шаг изменения финансирования ведомств (по умолчанию один уровень, как в обычном списке...
- `enabled_decisions` (function) `game/politics/decisions.py:640` `def enabled_decisions(state)`
- `execute_decision` (function) `game/politics/decisions.py:721` `def execute_decision(state, decision)`

## game/politics/factions/catalog.py
Depends on: `game/core/validation.py`, `game/politics/__init__.py`
Imported by: `game/politics/factions/__init__.py`, `game/politics/factions/coup.py`, `game/politics/factions/state.py`, `tests/test_politics_factions.py`
- `parse_factions` (function) `game/politics/factions/catalog.py:235` `def parse_factions(raw, where, support)` -- Проверяет и разбирает раздел ``factions`` из JSON политики.
- `parse_coup` (function) `game/politics/factions/catalog.py:541` `def parse_coup(raw, where, support, factions, messages)` -- Проверяет и разбирает раздел ``coup`` из JSON политики.

## game/politics/factions/coup.py
Depends on: `game/core/validation.py`, `game/politics/factions/catalog.py`
Imported by: `game/campaign/state/base.py`, `game/campaign/state/serialization.py`, `game/politics/factions/__init__.py`, `game/politics/factions/state.py`
- `coup_threshold` (function) `game/politics/factions/coup.py:51` `def coup_threshold(rules)`
- `clamp_probability` (function) `game/politics/factions/coup.py:66` `def clamp_probability(value, rules)` -- Ограничивает вероятность диапазоном ``min..max`` из JSON.
- `coup_probability` (function) `game/politics/factions/coup.py:74` `def coup_probability(rules, factions, support_rules)` -- Вероятность успеха переворота по формуле из ``politics.json``.
- `coup_roll` (function) `game/politics/factions/coup.py:117` `def coup_roll(faction, turn)`
- `serialize_coup_state` (function) `game/politics/factions/coup.py:127` `def serialize_coup_state(attempted_factions, last_attempt, rule_effects)` -- Собирает раздел ``coup`` для JSON-сохранения.
- `validate_coup_state` (function) `game/politics/factions/coup.py:210` `def validate_coup_state(raw, rules, factions, current_turn)` -- Строго проверяет раздел ``coup`` из сохранения.

## game/politics/factions/state.py
Depends on: `game/core/content.py`, `game/politics/actions.py`, `game/politics/factions/catalog.py`, `game/politics/factions/coup.py`, `game/society/__init__.py`
Imported by: `game/campaign/state/__init__.py`, `game/campaign/state/serialization.py`, `tests/test_politics_discontent.py`
- `clamp_discontent` (function) `game/politics/factions/state.py:46` `def clamp_discontent(value, rules)` -- Ограничивает недовольство диапазоном из JSON.
- `discontent_for_support` (function) `game/politics/factions/state.py:55` `def discontent_for_support(rules, faction, support)`
- `active_debuff_for` (function) `game/politics/factions/state.py:63` `def active_debuff_for(faction, discontent)` -- Наивысшая достигнутая ступень дебаффа фракции или ``None``.
- `expected_faction_state` (function) `game/politics/factions/state.py:75` `def expected_faction_state(rules, support_people)`
- `GameStateFactionsMixin.faction_definition` (method) `game/politics/factions/state.py:100` `def faction_definition(self, key)` -- Определение фракции по ключу из JSON.
- `GameStateFactionsMixin.faction_discontent_value` (method) `game/politics/factions/state.py:109` `def faction_discontent_value(self, key)`
- `GameStateFactionsMixin.faction_discontents` (method) `game/politics/factions/state.py:118` `def faction_discontents(self)` -- Недовольство всех фракций в порядке JSON.
- `GameStateFactionsMixin.faction_debuff_for` (method) `game/politics/factions/state.py:126` `def faction_debuff_for(self, key)`
- `GameStateFactionsMixin.faction_debuff_entries` (method) `game/politics/factions/state.py:134` `def faction_debuff_entries(self)` -- Пары «фракция — действующий дебафф» в порядке JSON.
- `GameStateFactionsMixin.faction_debuffs` (method) `game/politics/factions/state.py:147` `def faction_debuffs(self)` -- Действующие дебаффы всех фракций в порядке JSON.
- `GameStateFactionsMixin.faction_level` (method) `game/politics/factions/state.py:152` `def faction_level(self, key)` -- Ступень недовольства фракции по её порогам из JSON.
- `GameStateFactionsMixin.discontent_faction_count` (method) `game/politics/factions/state.py:166` `def discontent_faction_count(self)` -- Число фракций, достигших порога недовольства ``discontent``.
- `GameStateFactionsMixin.ensure_faction_state` (method) `game/politics/factions/state.py:180` `def ensure_faction_state(self)`
- `GameStateFactionsMixin.coup_threshold` (method) `game/politics/factions/state.py:195` `def coup_threshold(self)`
- `GameStateFactionsMixin.extreme_discontent_factions` (method) `game/politics/factions/state.py:200` `def extreme_discontent_factions(self)`
- `GameStateFactionsMixin.coup_risk_faction` (method) `game/politics/factions/state.py:236` `def coup_risk_faction(self)`
- `GameStateFactionsMixin.coup_trigger_faction` (method) `game/politics/factions/state.py:243` `def coup_trigger_faction(self)`
- `GameStateFactionsMixin.coup_probability_for` (method) `game/politics/factions/state.py:254` `def coup_probability_for(self, faction_key)` -- Вероятность успеха переворота указанной фракции из JSON.
- `GameStateFactionsMixin.current_coup_risk` (method) `game/politics/factions/state.py:272` `def current_coup_risk(self)`
- `GameStateFactionsMixin.resolve_coup_if_due` (method) `game/politics/factions/state.py:280` `def resolve_coup_if_due(self)` -- и сохраняется в ``last_coup_attempt`` вместе с шансом и исходом.
- `GameStateFactionsMixin.faction_effect_multiplier` (method) `game/politics/factions/state.py:335` `def faction_effect_multiplier(self, effect)` -- Произведение множителей ``effect`` действующих дебаффов фракций.
- `GameStateFactionsMixin.faction_effect_bonus` (method) `game/politics/factions/state.py:345` `def faction_effect_bonus(self, effect)` -- Сумма прибавок ``effect`` действующих дебаффов фракций.
- `GameStateFactionsMixin.political_stability_per_turn` (method) `game/politics/factions/state.py:353` `def political_stability_per_turn(self)`
- `GameStateFactionsMixin.faction_debuff_report_line` (method) `game/politics/factions/state.py:363` `def faction_debuff_report_line(self)`
- `GameStateFactionsMixin.faction_discontent_report_line` (method) `game/politics/factions/state.py:380` `def faction_discontent_report_line(self)`
- `GameStateFactionsMixin.faction_coup_risk_report_line` (method) `game/politics/factions/state.py:398` `def faction_coup_risk_report_line(self)`
- `GameStateFactionsMixin.coup_attempt_report_line` (method) `game/politics/factions/state.py:417` `def coup_attempt_report_line(self)`
- `GameStateFactionsMixin.faction_state_report_lines` (method) `game/politics/factions/state.py:441` `def faction_state_report_lines(self)`


Next: [API_p2.md](API_p2.md)
