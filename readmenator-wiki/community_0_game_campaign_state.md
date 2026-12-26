# game/campaign/state

*Community 0 | 40 files | cohesion 0.52*

## Definition

This community groups 40 file(s) rooted at `tests` with dominant language py (cohesion 0.52). Central symbols: `AcademyDef`, `ActiveEffect`, `ActiveLaw`, `AgeGroupRules`, `AiAction`, `BattleRules`, `CompositionRules`, `CoupAttempt`. Core file: `game/campaign/state/base.py` (75 symbols). Documented purpose: Примитивный UtilityAI для соседних держав.  Каждая неигровая держава в конце хода оценивает несколько действий: развить провинцию, нанять войска, собрать пошлин.

## Files

### `tests` (10 files)

| File | Language | Layer | Symbols | Doc |
|------|----------|-------|---------|-----|
| `tests/test_ai.py` | py | testing | 11 | no |
| `tests/test_magic.py` | py | testing | 11 | yes |

### `game/campaign/state` (5 files)

| File | Language | Layer | Symbols | Doc |
|------|----------|-------|---------|-----|
| `game/campaign/state/__init__.py` | py | utility | 1 | yes |
| `game/campaign/state/actions.py` | py | presentation | 21 | yes |

### `game/army/military` (4 files)

| File | Language | Layer | Symbols | Doc |
|------|----------|-------|---------|-----|
| `game/army/military/catalog.py` | py | utility | 20 | yes |
| `game/army/military/models.py` | py | business_logic | 18 | yes |

### `game/politics` (4 files)

| File | Language | Layer | Symbols | Doc |
|------|----------|-------|---------|-----|
| `game/politics/actions.py` | py | presentation | 30 | yes |
| `game/politics/decisions.py` | py | utility | 20 | yes |

### `game/politics/factions` (4 files)

| File | Language | Layer | Symbols | Doc |
|------|----------|-------|---------|-----|
| `game/politics/factions/__init__.py` | py | utility | 0 | yes |
| `game/politics/factions/catalog.py` | py | utility | 18 | yes |

### `game/society` (4 files)

| File | Language | Layer | Symbols | Doc |
|------|----------|-------|---------|-----|
| `game/society/demography.py` | py | utility | 1 | yes |
| `game/society/demography_catalog.py` | py | utility | 15 | yes |

### `game/politics/laws` (3 files)

| File | Language | Layer | Symbols | Doc |
|------|----------|-------|---------|-----|
| `game/politics/laws/catalog.py` | py | utility | 45 | yes |
| `game/politics/laws/consequences.py` | py | utility | 12 | yes |

### `game/agents` (2 files)

| File | Language | Layer | Symbols | Doc |
|------|----------|-------|---------|-----|
| `game/agents/ai.py` | py | utility | 9 | yes |
| `game/agents/fsm.py` | py | utility | 35 | yes |

### `game/army` (1 files)

| File | Language | Layer | Symbols | Doc |
|------|----------|-------|---------|-----|
| `game/army/units.py` | py | utility | 3 | yes |

### `game/campaign` (1 files)

| File | Language | Layer | Symbols | Doc |
|------|----------|-------|---------|-----|
| `game/campaign/spells.py` | py | utility | 23 | yes |

### `game/core` (1 files)

| File | Language | Layer | Symbols | Doc |
|------|----------|-------|---------|-----|
| `game/core/validation.py` | py | utility | 9 | yes |

### `game/world` (1 files)

| File | Language | Layer | Symbols | Doc |
|------|----------|-------|---------|-----|
| `game/world/__init__.py` | py | utility | 0 | yes |

*... and 20 more files in this community.*


## Key Symbols

- `_parse_ai` (function, `game/agents/ai.py:68`) `def _parse_ai(data)`
- `AiAction` (class, `game/agents/ai.py:197`) `class AiAction` - Оценённое действие соседа.
- `_best_develop_target` (function, `game/agents/ai.py:208`) `def _best_develop_target(provinces)` - Самая дешёвая и доходная провинция для вложения.
- `_develop_cost` (function, `game/agents/ai.py:221`) `def _develop_cost(province)`
- `_raid_target` (function, `game/agents/ai.py:225`) `def _raid_target(state)`
- `evaluate_actions` (function, `game/agents/ai.py:229`) `def evaluate_actions(state, nation_key)` - Возвращает все действия соседа, отсортированные по полезности.
- `choose_action` (function, `game/agents/ai.py:401`) `def choose_action(state, nation_key)` - Выбирает лучшее доступное действие или ``None``.
- `apply_action` (function, `game/agents/ai.py:410`) `def apply_action(state, nation_key, action)` - Выполняет действие и возвращает строку для доклада.
- `run_ai_turns` (function, `game/agents/ai.py:517`) `def run_ai_turns(state)` - Даёт ход каждой неигровой державе. Возвращает события для доклада.
- `_normalize` (function, `game/agents/fsm.py:68`) `def _normalize(value)` - Нижний регистр без «ё» и лишних пробелов для сопоставления фраз.
- `_as_number` (function, `game/agents/fsm.py:74`) `def _as_number(value)` - Превращает значение контекста или JSON в число для условий.
- `FsmCondition` (class, `game/agents/fsm.py:93`) `class FsmCondition` - Условие показа строки ответа по показателю из контекста.
- `matches` (method, `game/agents/fsm.py:100`) `def matches(self, context)` - Выполняется ли условие при текущем контексте.
- `FsmLine` (class, `game/agents/fsm.py:122`) `class FsmLine` - Строка ответа состояния: безусловная или с условием ``when``.
- `render` (method, `game/agents/fsm.py:128`) `def render(self, context)` - Текст строки или ``None``, если условие не выполнено.
- `FsmTransition` (class, `game/agents/fsm.py:137`) `class FsmTransition` - Переход автомата по ключевым словам в другое состояние.
- `matches` (method, `game/agents/fsm.py:144`) `def matches(self, text)` - Подходит ли введённая фраза под ключевые слова перехода.
- `FsmScenario` (class, `game/agents/fsm.py:156`) `class FsmScenario` - Входная точка заранее предусмотренного сценария советника.
- `transition` (method, `game/agents/fsm.py:165`) `def transition(self)` - Переход из начального состояния к первому шагу сценария.
- `matches` (method, `game/agents/fsm.py:170`) `def matches(self, text)` - Запускает ли фраза этот сценарий из любого состояния.
- `FsmState` (class, `game/agents/fsm.py:177`) `class FsmState` - Состояние автомата: подпись, строки ответа и переходы.
- `reply` (method, `game/agents/fsm.py:185`) `def reply(self, context)` - Собирает ответ состояния с учётом условий и показателей.
- `match` (method, `game/agents/fsm.py:191`) `def match(self, user_text)` - Первый подходящий переход из этого состояния.
- `FsmCatalog` (class, `game/agents/fsm.py:201`) `class FsmCatalog` - Проверенный справочник состояний, сценариев и текстов советника.
- `state` (method, `game/agents/fsm.py:212`) `def state(self, key)` - Состояние по ключу.
- `scenario_for` (method, `game/agents/fsm.py:217`) `def scenario_for(self, entry)` - Сценарий, начинающийся с указанного состояния, если он есть.
- `_parse_screen` (function, `game/agents/fsm.py:226`) `def _parse_screen(raw)`
- `_parse_transition` (function, `game/agents/fsm.py:235`) `def _parse_transition(raw, where)`
- `_parse_condition` (function, `game/agents/fsm.py:249`) `def _parse_condition(raw, where)`
- `_parse_line` (function, `game/agents/fsm.py:273`) `def _parse_line(raw, where)`

## Internal vs External Edges

- Internal resolved imports (EXTRACTED): 130
- Cross-boundary resolved imports (EXTRACTED): 119

## Connections

- [EXTRACTED] depends_on community 0 <-> 3 (strength 0.9): Extracted import edge crosses communities: game/agents/ai.py imports game/core/content.py.
- [EXTRACTED] depends_on community 0 <-> 1 (strength 0.9): Extracted import edge crosses communities: game/agents/ai.py imports game/world/nations.py.
- [EXTRACTED] depends_on community 6 <-> 0 (strength 0.9): Extracted import edge crosses communities: game/army/military/__init__.py imports game/army/military/catalog.py.
- [EXTRACTED] depends_on community 0 <-> 2 (strength 0.9): Extracted import edge crosses communities: game/army/military/runtime.py imports game/politics/laws/__init__.py.
- [EXTRACTED] depends_on community 4 <-> 0 (strength 0.9): Extracted import edge crosses communities: game/mapping/audit.py imports game/campaign/state/__init__.py.
- [INFERRED] shares_context community 0 <-> 7 (strength 0.5): Inferred shared context (language py) with no import path between community 0 (game/campaign/state) and community 7 (game/presentation).
- [INFERRED] shares_context community 0 <-> 8 (strength 0.5): Inferred shared context (language py) with no import path between community 0 (game/campaign/state) and community 8 (orphans).

## Risks

- [taint high] `tests/test_package_layout.py` -> `game/campaign/state/__init__.py` via `subprocess` (3 hops)
- [taint high] `tests/test_package_layout.py` -> `game/core/validation.py` via `subprocess` (4 hops)
- [taint high] `tests/test_package_layout.py` -> `game/politics/factions/state.py` via `subprocess` (4 hops)
- [taint high] `tests/test_package_layout.py` -> `game/campaign/state/serialization.py` via `subprocess` (4 hops)
- [taint high] `tests/test_package_layout.py` -> `game/campaign/state/models.py` via `subprocess` (4 hops)
- [taint high] `tests/test_package_layout.py` -> `game/campaign/state/base.py` via `subprocess` (4 hops)
- [taint high] `tests/test_package_layout.py` -> `game/campaign/spells.py` via `subprocess` (4 hops)
- [taint high] `tests/test_package_layout.py` -> `game/army/units.py` via `subprocess` (4 hops)
- [cycle] `game/campaign/state/__init__.py` -> `game/campaign/state/actions.py` -> `game/army/military/__init__.py` -> `game/army/military/operations.py` -> `game/army/military/runtime.py` -> `game/politics/laws/__init__.py` -> `game/politics/laws/catalog.py` -> `game/politics/actions.py` -> `game/agents/fsm.py` -> `game/campaign/state/__init__.py`
- [cycle] `game/campaign/state/__init__.py` -> `game/campaign/state/actions.py` -> `game/army/military/__init__.py` -> `game/army/military/operations.py` -> `game/army/military/runtime.py` -> `game/politics/laws/__init__.py` -> `game/politics/laws/catalog.py` -> `game/politics/actions.py` -> `game/campaign/state/__init__.py`
- [cycle] `game/campaign/state/__init__.py` -> `game/campaign/state/actions.py` -> `game/army/military/__init__.py` -> `game/army/military/operations.py` -> `game/army/military/runtime.py` -> `game/politics/projects/__init__.py` -> `game/politics/projects/inflation.py` -> `game/politics/projects/operations.py` -> `game/campaign/state/__init__.py`
- [cycle] `game/campaign/state/__init__.py` -> `game/campaign/state/actions.py` -> `game/army/military/__init__.py` -> `game/army/military/operations.py` -> `game/army/military/runtime.py` -> `game/politics/projects/__init__.py` -> `game/politics/projects/inflation.py` -> `game/campaign/state/__init__.py`
- [cycle] `game/campaign/state/__init__.py` -> `game/campaign/state/actions.py` -> `game/army/military/__init__.py` -> `game/army/military/operations.py` -> `game/army/military/runtime.py` -> `game/campaign/state/__init__.py`
- [cycle] `game/campaign/state/__init__.py` -> `game/campaign/state/actions.py` -> `game/army/military/__init__.py` -> `game/army/military/catalog.py` -> `game/campaign/state/__init__.py`
- [cycle] `game/campaign/state/__init__.py` -> `game/campaign/state/actions.py` -> `game/army/military/__init__.py` -> `game/army/military/operations.py` -> `game/campaign/state/__init__.py`

## Open Questions

- Why do 3 file(s) lack file-level docs (e.g. `tests/test_ai.py`)? What purpose do they serve?
- Can the cycle `game/campaign/state/__init__.py` -> `game/campaign/state/actions.py` -> `game/army/military/__init__.py` -> `game/army/military/operations.py` -> `game/army/military/runtime.py` -> `game/politics/laws/__init__.py` -> `game/politics/laws/catalog.py` -> `game/politics/actions.py` -> `game/agents/fsm.py` be broken with an interface?
- What would break if the most connected file in game/campaign/state changed?
- Should game/campaign/state be split, given cohesion 0.52?

## Sources

- `game/agents/ai.py`
- `game/agents/fsm.py`
- `game/army/military/catalog.py`
- `game/army/military/models.py`
- `game/army/military/operations.py`
- `game/army/military/runtime.py`
- `game/army/units.py`
- `game/campaign/spells.py`
- `game/campaign/state/__init__.py`
- `game/campaign/state/actions.py`
- `game/campaign/state/base.py`
- `game/campaign/state/models.py`
- `game/campaign/state/serialization.py`
- `game/core/validation.py`
- `game/politics/actions.py`
- `game/politics/decisions.py`
- `game/politics/factions/__init__.py`
- `game/politics/factions/catalog.py`
- `game/politics/factions/coup.py`
- `game/politics/factions/state.py`
- *... and 20 more*
