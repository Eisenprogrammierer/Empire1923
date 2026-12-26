# game/screens/politics

*Community 1 | 28 files | cohesion 0.50*

## Definition

This community groups 28 file(s) rooted at `game/screens/politics` with dominant language py (cohesion 0.50). Central symbols: `AiProfile`, `App`, `ArmyScreen`, `Button`, `CouncilScreen`, `CourtPanelMixin`, `DecisionsScreen`, `DemographyScreen`. Core file: `game/screens/realm/institutions.py` (40 symbols). Documented purpose: Дипломатия: подарки, торговые пакты, перемирия и требование дани.  Действия влияют на отношение соседа и его дальнейшее поведение. Все стоимости, эффекты, текст.

## Files

### `game/presentation/ui` (4 files)

| File | Language | Layer | Symbols | Doc |
|------|----------|-------|---------|-----|
| `game/presentation/ui/__init__.py` | py | presentation | 0 | yes |
| `game/presentation/ui/drawing.py` | py | presentation | 14 | yes |

### `game/screens/politics` (4 files)

| File | Language | Layer | Symbols | Doc |
|------|----------|-------|---------|-----|
| `game/screens/politics/council.py` | py | presentation | 25 | yes |
| `game/screens/politics/decisions.py` | py | presentation | 16 | yes |

### `game/screens/realm` (4 files)

| File | Language | Layer | Symbols | Doc |
|------|----------|-------|---------|-----|
| `game/screens/realm/army.py` | py | presentation | 38 | yes |
| `game/screens/realm/court.py` | py | presentation | 7 | yes |

### `game/screens/command` (3 files)

| File | Language | Layer | Symbols | Doc |
|------|----------|-------|---------|-----|
| `game/screens/command/magic.py` | py | presentation | 21 | yes |
| `game/screens/command/strategy.py` | py | presentation | 19 | yes |

### `game/screens/core` (3 files)

| File | Language | Layer | Symbols | Doc |
|------|----------|-------|---------|-----|
| `game/screens/core/base.py` | py | presentation | 13 | yes |
| `game/screens/core/main_menu.py` | py | presentation | 12 | yes |

### `game/campaign` (2 files)

| File | Language | Layer | Symbols | Doc |
|------|----------|-------|---------|-----|
| `game/campaign/saves.py` | py | utility | 27 | yes |
| `game/campaign/story.py` | py | utility | 21 | yes |

### `game/presentation` (2 files)

| File | Language | Layer | Symbols | Doc |
|------|----------|-------|---------|-----|
| `game/presentation/__init__.py` | py | presentation | 0 | yes |
| `game/presentation/app.py` | py | presentation | 38 | yes |

### `game/screens/narrative` (2 files)

| File | Language | Layer | Symbols | Doc |
|------|----------|-------|---------|-----|
| `game/screens/narrative/demography.py` | py | presentation | 18 | yes |
| `game/screens/narrative/story.py` | py | presentation | 19 | yes |

### `game` (1 files)

| File | Language | Layer | Symbols | Doc |
|------|----------|-------|---------|-----|
| `game/config.py` | py | infrastructure | 0 | yes |

### `game/agents` (1 files)

| File | Language | Layer | Symbols | Doc |
|------|----------|-------|---------|-----|
| `game/agents/diplomacy.py` | py | utility | 11 | yes |

### `game/world` (1 files)

| File | Language | Layer | Symbols | Doc |
|------|----------|-------|---------|-----|
| `game/world/nations.py` | py | utility | 13 | yes |

### `tests` (1 files)

| File | Language | Layer | Symbols | Doc |
|------|----------|-------|---------|-----|
| `tests/test_politics_ui.py` | py | testing | 11 | yes |

*... and 8 more files in this community.*


## Key Symbols

- `_parse_diplomacy` (function, `game/agents/diplomacy.py:75`) `def _parse_diplomacy(data)`
- `action_icon` (function, `game/agents/diplomacy.py:132`) `def action_icon(action_key)` - Имя значка дипломатического действия из конфига (или пустая строка).
- `DiplomacyAction` (class, `game/agents/diplomacy.py:150`) `class DiplomacyAction` - Действие дипломатии с ценой, доступностью и причиной отказа.
- `_action` (function, `game/agents/diplomacy.py:161`) `def _action(key)`
- `_tribute_amount` (function, `game/agents/diplomacy.py:165`) `def _tribute_amount(nation)`
- `_not_enough_gold` (function, `game/agents/diplomacy.py:169`) `def _not_enough_gold(cost)`
- `actions_for` (function, `game/agents/diplomacy.py:173`) `def actions_for(state, nation_key)` - Все дипломатические действия для державы и причины блокировки.
- `find_action` (function, `game/agents/diplomacy.py:277`) `def find_action(state, nation_key, action_key)` - Находит действие по ключу или ``None``.
- `perform_action` (function, `game/agents/diplomacy.py:288`) `def perform_action(state, nation_key, action_key)` - Выполняет дипломатическое действие и пишет его в хронику.
- `tick_diplomacy` (function, `game/agents/diplomacy.py:362`) `def tick_diplomacy(state)` - Начисляет доход по пактам и уменьшает срок перемирий.
- `pact_summary` (function, `game/agents/diplomacy.py:401`) `def pact_summary(nation)` - Короткая строка о действующих договорах для интерфейса.
- `SaveError` (class, `game/campaign/saves.py:59`) `class SaveError(Exception)` - Понятная игроку ошибка сохранения/загрузки.
- `SaveInfo` (class, `game/campaign/saves.py:64`) `class SaveInfo` - Краткое описание слота для экрана сохранений.
- `slot_label` (method, `game/campaign/saves.py:77`) `def slot_label(self)` - Человекочитаемое имя слота.
- `saved_at_label` (method, `game/campaign/saves.py:83`) `def saved_at_label(self)` - Дата сохранения без секунд и часового пояса.
- `LoadedGame` (class, `game/campaign/saves.py:90`) `class LoadedGame` - Результат загрузки: состояние, фаза и описание слота.
- `_validate_slot` (function, `game/campaign/saves.py:99`) `def _validate_slot(slot)`
- `SaveRepository` (class, `game/campaign/saves.py:105`) `class SaveRepository` - Файловое хранилище слотов сохранений.
- `__init__` (method, `game/campaign/saves.py:114`) `def __init__(self, directory)` - Создаёт хранилище; ``None`` разрешает каталог слотов лениво.
- `directory` (method, `game/campaign/saves.py:120`) `def directory(self)` - Каталог слотов (создаётся при обращении).
- `path` (method, `game/campaign/saves.py:127`) `def path(self, slot)` - Путь к JSON-файлу слота с проверкой имени.
- `_read_payload` (method, `game/campaign/saves.py:133`) `def _read_payload(path)`
- `_payload_to_info` (method, `game/campaign/saves.py:147`) `def _payload_to_info(slot, payload, path)`
- `list` (method, `game/campaign/saves.py:188`) `def list(self)` - Все корректные сохранения, свежие сверху; битые пропускаются.
- `get` (method, `game/campaign/saves.py:208`) `def get(self, slot)` - Описание слота или ``None``, если файла нет/он повреждён.
- `latest` (method, `game/campaign/saves.py:224`) `def latest(self)` - Самый свежий корректный слот или ``None``.
- `save` (method, `game/campaign/saves.py:230`) `def save(self, state, slot)` - Атомарно сохраняет партию и возвращает описание слота.
- `load` (method, `game/campaign/saves.py:256`) `def load(self, slot)` - Загружает состояние, фазу и признак просмотра пролога.
- `delete` (method, `game/campaign/saves.py:287`) `def delete(self, slot)` - Удаляет слот; ``False`` — если файла уже не было.
- `autosave` (method, `game/campaign/saves.py:299`) `def autosave(self, state)` - Сохраняет партию в автослот.

## Internal vs External Edges

- Internal resolved imports (EXTRACTED): 94
- Cross-boundary resolved imports (EXTRACTED): 93

## Connections

- [EXTRACTED] depends_on community 0 <-> 1 (strength 0.9): Extracted import edge crosses communities: game/agents/ai.py imports game/world/nations.py.
- [EXTRACTED] depends_on community 1 <-> 3 (strength 0.9): Extracted import edge crosses communities: game/agents/diplomacy.py imports game/core/content.py.
- [EXTRACTED] depends_on community 5 <-> 1 (strength 0.9): Extracted import edge crosses communities: game/app.py imports game/presentation/__init__.py.
- [EXTRACTED] depends_on community 1 <-> 2 (strength 0.9): Extracted import edge crosses communities: game/config.py imports game/politics/laws/__init__.py.
- [EXTRACTED] depends_on community 4 <-> 1 (strength 0.9): Extracted import edge crosses communities: game/mapping/audit.py imports game/world/nations.py.
- [EXTRACTED] depends_on community 1 <-> 6 (strength 0.9): Extracted import edge crosses communities: game/presentation/app.py imports game/screens/command/military/__init__.py.
- [INFERRED] shares_context community 1 <-> 7 (strength 0.5): Inferred shared context (language py and layer presentation) with no import path between community 1 (game/screens/politics) and community 7 (game/presentation).
- [INFERRED] shares_context community 1 <-> 8 (strength 0.5): Inferred shared context (language py and layer presentation) with no import path between community 1 (game/screens/politics) and community 8 (orphans).

## Risks

- [taint high] `tests/test_package_layout.py` -> `game/presentation/__init__.py` via `subprocess` (2 hops)
- [taint high] `tests/test_package_layout.py` -> `game/world/nations.py` via `subprocess` (3 hops)
- [cycle] `game/campaign/state/__init__.py` -> `game/campaign/state/actions.py` -> `game/agents/diplomacy.py` -> `game/campaign/state/__init__.py`
- [layer strict] `game/screens/core/saves.py` (presentation) -> `game/core/storage.py` (data_access)
- [layer strict] `tests/test_army_screen.py` (testing) -> `game/screens/realm/army.py` (presentation)
- [layer strict] `tests/test_politics_overview_ui.py` (testing) -> `game/presentation/__init__.py` (presentation)
- [layer strict] `tests/test_politics_support_ui.py` (testing) -> `game/presentation/__init__.py` (presentation)
- [layer strict] `tests/test_politics_ui.py` (testing) -> `game/politics/actions.py` (presentation)
- [layer strict] `tests/test_politics_ui.py` (testing) -> `game/presentation/__init__.py` (presentation)
- [layer strict] `tests/test_projects.py` (testing) -> `game/presentation/__init__.py` (presentation)

## Open Questions

- Can the cycle `game/campaign/state/__init__.py` -> `game/campaign/state/actions.py` -> `game/agents/diplomacy.py` be broken with an interface?
- What would break if the most connected file in game/screens/politics changed?
- Should game/screens/politics be split, given cohesion 0.50?

## Sources

- `game/agents/diplomacy.py`
- `game/campaign/saves.py`
- `game/campaign/story.py`
- `game/config.py`
- `game/presentation/__init__.py`
- `game/presentation/app.py`
- `game/presentation/ui/__init__.py`
- `game/presentation/ui/drawing.py`
- `game/presentation/ui/text.py`
- `game/presentation/ui/widgets.py`
- `game/screens/command/magic.py`
- `game/screens/command/strategy.py`
- `game/screens/command/world.py`
- `game/screens/core/base.py`
- `game/screens/core/main_menu.py`
- `game/screens/core/saves.py`
- `game/screens/narrative/demography.py`
- `game/screens/narrative/story.py`
- `game/screens/politics/council.py`
- `game/screens/politics/decisions.py`
- *... and 8 more*
