# game/screens/realm/projects

*Community 3 | 20 files | cohesion 0.32*

## Definition

This community groups 20 file(s) rooted at `tests` with dominant language py (cohesion 0.32). Central symbols: `ArmyScreenRules`, `ConfigLoader`, `InflationRules`, `PoliticsScreen`, `ProjectBuilding`, `ProjectCatalog`, `ProjectGroup`, `ProjectRules`. Core file: `game/screens/realm/projects/base.py` (43 symbols). Documented purpose: Загрузка игровых данных из JSON с фоллбеком на встроенные значения.  Все игровые сущности (державы, провинции, войска, заклинания, правила, слайды, тексты) живу.

## Files

| File | Language | Layer | Symbols | Doc |
|------|----------|-------|---------|-----|
| `game/core/content.py` | py | utility | 22 | yes |
| `game/politics/__init__.py` | py | utility | 0 | yes |
| `game/politics/projects/__init__.py` | py | utility | 0 | yes |
| `game/politics/projects/catalog.py` | py | utility | 20 | yes |
| `game/politics/projects/inflation.py` | py | utility | 6 | yes |
| `game/politics/projects/operations.py` | py | utility | 23 | yes |
| `game/screens/politics/support/__init__.py` | py | presentation | 0 | yes |
| `game/screens/politics/support/screen.py` | py | presentation | 29 | yes |
| `game/screens/realm/projects/__init__.py` | py | presentation | 1 | yes |
| `game/screens/realm/projects/base.py` | py | presentation | 43 | yes |
| `game/screens/realm/projects/draw.py` | py | presentation | 16 | yes |
| `game/screens/realm/projects/events.py` | py | presentation | 3 | yes |
| `game/world/rules.py` | py | business_logic | 7 | yes |
| `tests/test_laws.py` | py | testing | 21 | yes |
| `tests/test_politics.py` | py | testing | 33 | yes |
| `tests/test_politics_court.py` | py | testing | 14 | yes |
| `tests/test_politics_overview_ui.py` | py | testing | 18 | yes |
| `tests/test_politics_support.py` | py | testing | 17 | yes |
| `tests/test_politics_support_ui.py` | py | testing | 12 | yes |
| `tests/test_projects_recruit_quantity.py` | py | testing | 10 | yes |

## Key Symbols

- `config_dir` (function, `game/core/content.py:29`) `def config_dir()` - Каталог конфигов: ``PEPEL_CONFIG_DIR`` или ``configs/`` в корне.
- `defaults_dir` (function, `game/core/content.py:36`) `def defaults_dir()` - Упакованные копии конфигов для безопасного фоллбека.
- `read_json_object` (function, `game/core/content.py:42`) `def read_json_object(path)` - Читает JSON-объект; при любой ошибке возвращает пустой словарь.
- `load_packaged` (function, `game/core/content.py:52`) `def load_packaged(name)` - Читает упакованный снимок ``game/defaults/<name>.json``.
- `load_shipped` (function, `game/core/content.py:67`) `def load_shipped(name, parser)` - Возвращает валидный ``configs/<name>.json`` или упакованный снимок.
- `deep_merge` (function, `game/core/content.py:101`) `def deep_merge(base, override)` - Рекурсивно накладывает ``override`` на ``base``, не меняя аргументы.
- `ConfigLoader` (class, `game/core/content.py:115`) `class ConfigLoader` - Загрузчик JSON-конфигов с фоллбеком и журналом предупреждений.
- `__init__` (method, `game/core/content.py:123`) `def __init__(self, directory)` - Создаёт загрузчик; ``None`` выбирает ``config_dir()`` при каждом вызове.
- `directory` (method, `game/core/content.py:130`) `def directory(self)` - Каталог конфигов: явный путь или ``config_dir()``.
- `warnings` (method, `game/core/content.py:135`) `def warnings(self)` - Накопленные предупреждения в порядке поступления.
- `reset_warnings` (method, `game/core/content.py:140`) `def reset_warnings(self)` - Очищает журнал предупреждений.
- `warn` (method, `game/core/content.py:145`) `def warn(self, message)` - Запоминает предупреждение и дублирует его в лог.
- `load` (method, `game/core/content.py:151`) `def load(self, name, default)` - Читает ``<name>.json`` и рекурсивно накладывает на ``default``.
- `load_validated` (method, `game/core/content.py:196`) `def load_validated(self, name, default, parser)` - Загружает конфиг, проверяет парсером и откатывается на ``default``.
- `warnings` (function, `game/core/content.py:223`) `def warnings()` - Предупреждения загрузчика по умолчанию (для диагностики и тестов).
- `reset_warnings` (function, `game/core/content.py:229`) `def reset_warnings()` - Очищает журнал загрузчика по умолчанию.
- `warn` (function, `game/core/content.py:235`) `def warn(message)` - Запоминает предупреждение в журнале загрузчика по умолчанию.
- `load_config` (function, `game/core/content.py:241`) `def load_config(name, default)` - Совместимый фасад: ``ConfigLoader.load`` загрузчика по умолчанию.
- `load_validated` (function, `game/core/content.py:252`) `def load_validated(name, default, parser)` - Совместимый фасад: ``ConfigLoader.load_validated`` по умолчанию.
- `_SafeValues` (class, `game/core/content.py:271`) `class _SafeValues(dict)`
- `__missing__` (method, `game/core/content.py:272`) `def __missing__(self, key)`
- `render` (function, `game/core/content.py:276`) `def render()` - Подставляет значения в шаблон, не падая на незнакомых ключах.
- `ProjectRules` (class, `game/politics/projects/catalog.py:210`) `class ProjectRules` - Правила, ограничения и шаблоны подписей проектов из JSON.
- `InflationRules` (class, `game/politics/projects/catalog.py:264`) `class InflationRules` - Параметры инфляции золотых цен из ``projects.json → inflation``.
- `ProjectBuilding` (class, `game/politics/projects/catalog.py:278`) `class ProjectBuilding` - Здание или враждебный проект, который строится в провинции.
- `is_enemy` (method, `game/politics/projects/catalog.py:294`) `def is_enemy(self)` - Направлен ли проект против выбранной державы-цели.
- `is_action` (method, `game/politics/projects/catalog.py:300`) `def is_action(self)` - Относится ли проект к окну «Действия», а не «Строения».
- `ProjectGroup` (class, `game/politics/projects/catalog.py:307`) `class ProjectGroup` - Группа проектов одного окна (``tab``).
- `ProjectTab` (class, `game/politics/projects/catalog.py:318`) `class ProjectTab` - Вкладка экрана проектов: стройки или наём боевых единиц.
- `ProjectCatalog` (class, `game/politics/projects/catalog.py:331`) `class ProjectCatalog` - Проверенный каталог проектов, правил и шаблонов.

## Internal vs External Edges

- Internal resolved imports (EXTRACTED): 44
- Cross-boundary resolved imports (EXTRACTED): 93

## Connections

- [EXTRACTED] depends_on community 0 <-> 3 (strength 0.9): Extracted import edge crosses communities: game/agents/ai.py imports game/core/content.py.
- [EXTRACTED] depends_on community 1 <-> 3 (strength 0.9): Extracted import edge crosses communities: game/agents/diplomacy.py imports game/core/content.py.
- [EXTRACTED] depends_on community 4 <-> 3 (strength 0.9): Extracted import edge crosses communities: game/mapping/audit.py imports game/core/content.py.
- [EXTRACTED] depends_on community 6 <-> 3 (strength 0.9): Extracted import edge crosses communities: game/screens/command/military/base.py imports game/core/content.py.
- [EXTRACTED] depends_on community 2 <-> 3 (strength 0.9): Extracted import edge crosses communities: game/screens/politics/laws/base.py imports game/core/content.py.

## Risks

- [taint high] `tests/test_package_layout.py` -> `game/core/content.py` via `subprocess` (3 hops)
- [cycle] `game/campaign/state/__init__.py` -> `game/campaign/state/actions.py` -> `game/army/military/__init__.py` -> `game/army/military/operations.py` -> `game/army/military/runtime.py` -> `game/politics/projects/__init__.py` -> `game/politics/projects/inflation.py` -> `game/politics/projects/operations.py` -> `game/campaign/state/__init__.py`
- [cycle] `game/campaign/state/__init__.py` -> `game/campaign/state/actions.py` -> `game/army/military/__init__.py` -> `game/army/military/operations.py` -> `game/army/military/runtime.py` -> `game/politics/projects/__init__.py` -> `game/politics/projects/inflation.py` -> `game/campaign/state/__init__.py`
- [cycle] `game/politics/projects/inflation.py` -> `game/politics/projects/operations.py` -> `game/politics/projects/inflation.py`
- [layer strict] `tests/test_laws.py` (testing) -> `game/politics/actions.py` (presentation)
- [layer strict] `tests/test_laws.py` (testing) -> `game/screens/politics/laws/__init__.py` (presentation)
- [layer strict] `tests/test_politics.py` (testing) -> `game/politics/actions.py` (presentation)
- [layer strict] `tests/test_politics_court.py` (testing) -> `game/politics/actions.py` (presentation)
- [layer strict] `tests/test_politics_overview_ui.py` (testing) -> `game/politics/actions.py` (presentation)
- [layer strict] `tests/test_politics_overview_ui.py` (testing) -> `game/presentation/__init__.py` (presentation)
- [layer strict] `tests/test_politics_overview_ui.py` (testing) -> `game/screens/politics/support/screen.py` (presentation)
- [layer strict] `tests/test_politics_support.py` (testing) -> `game/politics/actions.py` (presentation)
- [layer strict] `tests/test_politics_support_ui.py` (testing) -> `game/politics/actions.py` (presentation)
- [layer strict] `tests/test_politics_support_ui.py` (testing) -> `game/presentation/__init__.py` (presentation)
- [layer strict] `tests/test_politics_support_ui.py` (testing) -> `game/screens/politics/support/screen.py` (presentation)

## Open Questions

- Can the cycle `game/campaign/state/__init__.py` -> `game/campaign/state/actions.py` -> `game/army/military/__init__.py` -> `game/army/military/operations.py` -> `game/army/military/runtime.py` -> `game/politics/projects/__init__.py` -> `game/politics/projects/inflation.py` -> `game/politics/projects/operations.py` be broken with an interface?
- What would break if the most connected file in game/screens/realm/projects changed?
- Should game/screens/realm/projects be split, given cohesion 0.32?

## Sources

- `game/core/content.py`
- `game/politics/__init__.py`
- `game/politics/projects/__init__.py`
- `game/politics/projects/catalog.py`
- `game/politics/projects/inflation.py`
- `game/politics/projects/operations.py`
- `game/screens/politics/support/__init__.py`
- `game/screens/politics/support/screen.py`
- `game/screens/realm/projects/__init__.py`
- `game/screens/realm/projects/base.py`
- `game/screens/realm/projects/draw.py`
- `game/screens/realm/projects/events.py`
- `game/world/rules.py`
- `tests/test_laws.py`
- `tests/test_politics.py`
- `tests/test_politics_court.py`
- `tests/test_politics_overview_ui.py`
- `tests/test_politics_support.py`
- `tests/test_politics_support_ui.py`
- `tests/test_projects_recruit_quantity.py`
