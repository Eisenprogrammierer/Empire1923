# game/screens/politics/laws

*Community 2 | 22 files | cohesion 0.45*

## Definition

This community groups 22 file(s) rooted at `tests` with dominant language py (cohesion 0.45). Central symbols: `LawsScreen`, `LawsScreenBase`, `LawsScreenDraw`, `LawsScreenEvents`, `_AliasFinder`, `_AliasLoader`, `__init__`, `_action_width`. Core file: `tests/test_military.py` (28 symbols). Documented purpose: Пакет игры: состояние, интерфейс, экраны.  Реализация разложена по подпакетам (core, world, campaign, army, politics, agents, mapping, presentation, screens). С.

## Files

### `tests` (14 files)

| File | Language | Layer | Symbols | Doc |
|------|----------|-------|---------|-----|
| `tests/test_army_screen.py` | py | testing | 9 | yes |
| `tests/test_assets.py` | py | testing | 11 | yes |
| `tests/test_content.py` | py | testing | 19 | no |
| `tests/test_decisions.py` | py | testing | 12 | no |
| `tests/test_demography.py` | py | testing | 25 | yes |
| `tests/test_fsm.py` | py | testing | 9 | yes |
| `tests/test_inflation.py` | py | testing | 10 | yes |
| `tests/test_institutions.py` | py | testing | 15 | yes |
| `tests/test_military.py` | py | testing | 28 | yes |
| `tests/test_ministries.py` | py | testing | 16 | yes |
| `tests/test_projects.py` | py | testing | 11 | yes |
| `tests/test_state.py` | py | testing | 26 | no |

### `game/screens/politics/laws` (4 files)

| File | Language | Layer | Symbols | Doc |
|------|----------|-------|---------|-----|
| `game/screens/politics/laws/__init__.py` | py | presentation | 1 | yes |
| `game/screens/politics/laws/base.py` | py | presentation | 22 | yes |
| `game/screens/politics/laws/draw.py` | py | presentation | 8 | yes |
| `game/screens/politics/laws/events.py` | py | presentation | 8 | yes |

### `game/politics/laws` (2 files)

| File | Language | Layer | Symbols | Doc |
|------|----------|-------|---------|-----|
| `game/politics/laws/__init__.py` | py | utility | 0 | yes |
| `game/politics/laws/effects.py` | py | utility | 5 | yes |

### `game` (1 files)

| File | Language | Layer | Symbols | Doc |
|------|----------|-------|---------|-----|
| `game/__init__.py` | py | utility | 8 | yes |

### `game/screens` (1 files)

| File | Language | Layer | Symbols | Doc |
|------|----------|-------|---------|-----|
| `game/screens/__init__.py` | py | presentation | 0 | yes |

*... and 2 more files in this community.*


## Key Symbols

- `_AliasLoader` (class, `game/__init__.py:49`) `class _AliasLoader(Loader)` - Загружает канонический модуль вместо устаревшего имени.
- `__init__` (method, `game/__init__.py:52`) `def __init__(self, target)`
- `create_module` (method, `game/__init__.py:55`) `def create_module(self, spec)`
- `exec_module` (method, `game/__init__.py:58`) `def exec_module(self, module)` - Канонический модуль уже выполнен при импорте.
- `_AliasFinder` (class, `game/__init__.py:62`) `class _AliasFinder(MetaPathFinder)` - Находит устаревшие имена модулей по таблице псевдонимов.
- `__init__` (method, `game/__init__.py:65`) `def __init__(self, prefix, aliases)`
- `find_spec` (method, `game/__init__.py:69`) `def find_spec(self, fullname, path, target)`
- `register_aliases` (function, `game/__init__.py:82`) `def register_aliases(prefix, aliases)` - Устанавливает ленивые псевдонимы модулей для пакета ``prefix``.
- `_active_law_entries` (function, `game/politics/laws/effects.py:17`) `def _active_law_entries(active_laws)` - Пары «ключ закона — ходов действия» из записей состояния.
- `law_rule_totals` (function, `game/politics/laws/effects.py:41`) `def law_rule_totals(active_laws)` - Суммарные изменения правил с учётом силы действующих законов.
- `law_rule_effect` (function, `game/politics/laws/effects.py:55`) `def law_rule_effect(state, rule)` - Итоговое значение одного правила от действующих законов.
- `unit_modifier_value` (function, `game/politics/laws/effects.py:61`) `def unit_modifier_value(state, unit_key, stat)` - Суммарная доля модификатора закона с учётом силы его эффекта.
- `unit_stat_multiplier` (function, `game/politics/laws/effects.py:80`) `def unit_stat_multiplier(state, unit_key, stat)` - Множитель характеристики юнита с учётом действующих законов.
- `LawsScreen` (class, `game/screens/politics/laws/__init__.py:21`) `class LawsScreen(LawsScreenBase, LawsScreenEvents, LawsScreenDraw, Screen)` - Имперские законы: три раздела и два списка — проекты и действующие.
- `_format_number` (function, `game/screens/politics/laws/base.py:44`) `def _format_number(value)` - Число для подстановки в форматы JSON без лишних нулей.
- `_format_percent` (function, `game/screens/politics/laws/base.py:53`) `def _format_percent(value)` - Доля ``0..1`` в процентах для шаблонов риска.
- `LawsScreenBase` (class, `game/screens/politics/laws/base.py:59`) `class LawsScreenBase` - Базовая часть экрана законов: разметка, вкладки и карточки.
- `__init__` (method, `game/screens/politics/laws/base.py:62`) `def __init__(self, app)`
- `_build_section_tabs` (method, `game/screens/politics/laws/base.py:110`) `def _build_section_tabs(self)` - Раскладывает разделы законов в строку по ширине подписей JSON.
- `_build_mode_tabs` (method, `game/screens/politics/laws/base.py:155`) `def _build_mode_tabs(self)` - Создаёт переключатель «Законопроекты» / «Действующие законы».
- `_action_width` (method, `game/screens/politics/laws/base.py:181`) `def _action_width(self)` - Ширина кнопки действия, общая для всех карточек законов.
- `_sync_tabs` (method, `game/screens/politics/laws/base.py:201`) `def _sync_tabs(self)`
- `_disable_action_buttons` (method, `game/screens/politics/laws/base.py:210`) `def _disable_action_buttons(self)`
- `select_section` (method, `game/screens/politics/laws/base.py:216`) `def select_section(self, key)` - Переключает раздел законов и сбрасывает прокрутку.
- `select_mode` (method, `game/screens/politics/laws/base.py:227`) `def select_mode(self, mode)` - Переключает список законопроектов и действующих законов.
- `_cost_text` (method, `game/screens/politics/laws/base.py:240`) `def _cost_text(self, money, mana)` - Цена в формате JSON: золото, мана или оба ресурса.
- `_composition_text` (method, `game/screens/politics/laws/base.py:255`) `def _composition_text(self, active_law, bill, note)` - Дополняет заметку карточки сроком действия и решением Совета.
- `_card_data` (method, `game/screens/politics/laws/base.py:287`) `def _card_data(self, law, active_law, bill)` - Данные карточки закона для текущего раздела и режима.
- `_visible_entries` (method, `game/screens/politics/laws/base.py:350`) `def _visible_entries(self)` - Карточки законов активного раздела для текущего режима.
- `_card_button_rect` (method, `game/screens/politics/laws/base.py:383`) `def _card_button_rect(self, rect)`

## Internal vs External Edges

- Internal resolved imports (EXTRACTED): 28
- Cross-boundary resolved imports (EXTRACTED): 38

## Connections

- [EXTRACTED] depends_on community 0 <-> 2 (strength 0.9): Extracted import edge crosses communities: game/army/military/runtime.py imports game/politics/laws/__init__.py.
- [EXTRACTED] depends_on community 1 <-> 2 (strength 0.9): Extracted import edge crosses communities: game/config.py imports game/politics/laws/__init__.py.
- [EXTRACTED] depends_on community 2 <-> 3 (strength 0.9): Extracted import edge crosses communities: game/screens/politics/laws/base.py imports game/core/content.py.
- [EXTRACTED] depends_on community 5 <-> 2 (strength 0.9): Extracted import edge crosses communities: tests/test_app_flow.py imports game/__init__.py.
- [EXTRACTED] depends_on community 4 <-> 2 (strength 0.9): Extracted import edge crosses communities: tests/test_map_features.py imports game/__init__.py.

## Risks

- [cycle] `game/campaign/state/__init__.py` -> `game/campaign/state/actions.py` -> `game/army/military/__init__.py` -> `game/army/military/operations.py` -> `game/army/military/runtime.py` -> `game/politics/laws/__init__.py` -> `game/politics/laws/catalog.py` -> `game/politics/actions.py` -> `game/agents/fsm.py` -> `game/campaign/state/__init__.py`
- [cycle] `game/campaign/state/__init__.py` -> `game/campaign/state/actions.py` -> `game/army/military/__init__.py` -> `game/army/military/operations.py` -> `game/army/military/runtime.py` -> `game/politics/laws/__init__.py` -> `game/politics/laws/catalog.py` -> `game/politics/actions.py` -> `game/campaign/state/__init__.py`
- [layer strict] `tests/test_army_screen.py` (testing) -> `game/screens/realm/army.py` (presentation)
- [layer strict] `tests/test_laws.py` (testing) -> `game/screens/politics/laws/__init__.py` (presentation)
- [layer strict] `tests/test_projects.py` (testing) -> `game/presentation/__init__.py` (presentation)
- [layer strict] `tests/test_ui_buttons.py` (testing) -> `game/screens/politics/laws/__init__.py` (presentation)

## Open Questions

- Why do 4 file(s) lack file-level docs (e.g. `tests/test_content.py`)? What purpose do they serve?
- Can the cycle `game/campaign/state/__init__.py` -> `game/campaign/state/actions.py` -> `game/army/military/__init__.py` -> `game/army/military/operations.py` -> `game/army/military/runtime.py` -> `game/politics/laws/__init__.py` -> `game/politics/laws/catalog.py` -> `game/politics/actions.py` -> `game/agents/fsm.py` be broken with an interface?
- What would break if the most connected file in game/screens/politics/laws changed?
- Should game/screens/politics/laws be split, given cohesion 0.45?

## Sources

- `game/__init__.py`
- `game/politics/laws/__init__.py`
- `game/politics/laws/effects.py`
- `game/screens/__init__.py`
- `game/screens/politics/laws/__init__.py`
- `game/screens/politics/laws/base.py`
- `game/screens/politics/laws/draw.py`
- `game/screens/politics/laws/events.py`
- `tests/test_army_screen.py`
- `tests/test_assets.py`
- `tests/test_content.py`
- `tests/test_decisions.py`
- `tests/test_demography.py`
- `tests/test_fsm.py`
- `tests/test_inflation.py`
- `tests/test_institutions.py`
- `tests/test_military.py`
- `tests/test_ministries.py`
- `tests/test_projects.py`
- `tests/test_state.py`
- *... and 2 more*
