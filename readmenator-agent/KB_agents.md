# Subsystem: agents

## game/agents/__init__.py
- Doc: Советники и дипломатия: ИИ, FSM и внешние сношения.
- Layer: utility
- Language: py

## game/agents/ai.py
- Doc: Примитивный UtilityAI для соседних держав.  Каждая неигровая держава в конце хода оценивает...
- Layer: utility
- Language: py
- Symbols:
  - `_parse_ai` (function, line 68) `def _parse_ai(data)`
  - `AiAction` (class, line 197) `class AiAction`
  - `_best_develop_target` (function, line 208) `def _best_develop_target(provinces)`
  - `_develop_cost` (function, line 221) `def _develop_cost(province)`
  - `_raid_target` (function, line 225) `def _raid_target(state)`
  - `evaluate_actions` (function, line 229) `def evaluate_actions(state, nation_key)`
  - `choose_action` (function, line 401) `def choose_action(state, nation_key)`
  - `apply_action` (function, line 410) `def apply_action(state, nation_key, action)`
  - `run_ai_turns` (function, line 517) `def run_ai_turns(state)`
- Depends on: `game/campaign/state/__init__.py`, `game/core/content.py`, `game/core/validation.py`, `game/world/__init__.py`, `game/world/nations.py`
- Imported by: `game/campaign/state/actions.py`, `tests/test_ai.py`, `tests/test_strategy.py`

## game/agents/diplomacy.py
- Doc: Дипломатия: подарки, торговые пакты, перемирия и требование дани.  Действия влияют на отношение...
- Layer: utility
- Language: py
- Symbols:
  - `_parse_diplomacy` (function, line 75) `def _parse_diplomacy(data)`
  - `action_icon` (function, line 132) `def action_icon(action_key)`
  - `DiplomacyAction` (class, line 150) `class DiplomacyAction`
  - `_action` (function, line 161) `def _action(key)`
  - `_tribute_amount` (function, line 165) `def _tribute_amount(nation)`
  - `_not_enough_gold` (function, line 169) `def _not_enough_gold(cost)`
  - `actions_for` (function, line 173) `def actions_for(state, nation_key)`
  - `find_action` (function, line 277) `def find_action(state, nation_key, action_key)`
  - `perform_action` (function, line 288) `def perform_action(state, nation_key, action_key)`
  - `tick_diplomacy` (function, line 362) `def tick_diplomacy(state)`
  - `pact_summary` (function, line 401) `def pact_summary(nation)`
- Depends on: `game/campaign/state/__init__.py`, `game/core/content.py`, `game/core/validation.py`, `game/world/nations.py`
- Imported by: `game/campaign/state/actions.py`, `game/screens/command/strategy.py`, `game/screens/politics/diplomacy.py`, `game/screens/politics/nations.py`

## game/agents/fsm.py
- Doc: Конечный автомат (FSM) для офлайн-советника: сценарии из JSON.  Модуль заменяет обращение к...
- Layer: utility
- Language: py
- Symbols:
  - `_normalize` (function, line 68) `def _normalize(value)`
  - `_as_number` (function, line 74) `def _as_number(value)`
  - `FsmCondition` (class, line 93) `class FsmCondition`
  - `FsmLine` (class, line 122) `class FsmLine`
  - `FsmTransition` (class, line 137) `class FsmTransition`
  - `FsmScenario` (class, line 156) `class FsmScenario`
  - `FsmState` (class, line 177) `class FsmState`
  - `FsmCatalog` (class, line 201) `class FsmCatalog`
  - `_parse_screen` (function, line 226) `def _parse_screen(raw)`
  - `_parse_transition` (function, line 235) `def _parse_transition(raw, where)`
  - `_parse_condition` (function, line 249) `def _parse_condition(raw, where)`
  - `_parse_line` (function, line 273) `def _parse_line(raw, where)`
  - `_parse_state` (function, line 288) `def _parse_state(key, raw)`
  - `_parse_scenario` (function, line 322) `def _parse_scenario(raw, where)`
  - `_parse_catalog` (function, line 341) `def _parse_catalog(data)`
  - `FiniteStateMachine` (class, line 420) `class FiniteStateMachine`
  - `_format_number` (function, line 498) `def _format_number(value)`
  - `_format_people` (function, line 507) `def _format_people(value)`
  - `build_context` (function, line 513) `def build_context(state)`
  - `matches` (method, line 100) `def matches(self, context)`
  - `render` (method, line 128) `def render(self, context)`
  - `matches` (method, line 144) `def matches(self, text)`
  - `transition` (method, line 165) `def transition(self)`
  - `matches` (method, line 170) `def matches(self, text)`
  - `reply` (method, line 185) `def reply(self, context)`
  - `match` (method, line 191) `def match(self, user_text)`
  - `state` (method, line 212) `def state(self, key)`
  - `scenario_for` (method, line 217) `def scenario_for(self, entry)`
  - `__init__` (method, line 423) `def __init__(self, catalog)`
  - `state` (method, line 430) `def state(self)`
  - `is_initial` (method, line 436) `def is_initial(self)`
  - `reset` (method, line 441) `def reset(self)`
  - `options` (method, line 447) `def options(self)`
  - `choose` (method, line 471) `def choose(self, transition, context)`
  - `handle` (method, line 477) `def handle(self, user_text, context)`
- Depends on: `game/army/units.py`, `game/campaign/spells.py`, `game/campaign/state/__init__.py`, `game/core/content.py`, `game/core/validation.py`, `game/world/nations.py`
- Imported by: `game/politics/actions.py`, `game/politics/institutions.py`, `game/politics/laws/catalog.py`, `game/politics/projects/operations.py`, `game/screens/politics/council.py`
