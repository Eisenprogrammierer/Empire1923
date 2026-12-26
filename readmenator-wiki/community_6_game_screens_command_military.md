# game/screens/command/military

*Community 6 | 8 files | cohesion 0.39*

## Definition

This community groups 8 file(s) rooted at `game/screens/command/military` with dominant language py (cohesion 0.39). Central symbols: `MilitaryScreen`, `MilitaryScreenBase`, `MilitaryScreenDraw`, `MilitaryScreenEvents`, `MilitaryScreenLayout`, `__init__`, `_adjust_shares`, `_build_tabs`. Core file: `game/screens/command/military/base.py` (41 symbols). Documented purpose: ruff: noqa: F401.

## Files

| File | Language | Layer | Symbols | Doc |
|------|----------|-------|---------|-----|
| `game/army/__init__.py` | py | utility | 0 | yes |
| `game/army/military/__init__.py` | py | utility | 0 | yes |
| `game/screens/command/military/__init__.py` | py | presentation | 1 | yes |
| `game/screens/command/military/base.py` | py | presentation | 41 | yes |
| `game/screens/command/military/draw.py` | py | presentation | 17 | yes |
| `game/screens/command/military/events.py` | py | presentation | 7 | yes |
| `game/screens/command/military/layout.py` | py | presentation | 13 | yes |
| `game/society/__init__.py` | py | utility | 0 | yes |

## Key Symbols

- `MilitaryScreen` (class, `game/screens/command/military/__init__.py:64`) `class MilitaryScreen(MilitaryScreenBase, MilitaryScreenLayout, MilitaryScreenEve` - Министерство обороны: округа, конструктор и офицерские академии.
- `MilitaryScreenBase` (class, `game/screens/command/military/base.py:59`) `class MilitaryScreenBase` - Базовая часть экрана обороны: состояние, выбор и пропорции.
- `__init__` (method, `game/screens/command/military/base.py:62`) `def __init__(self, app)` - Создаёт экран, статические кнопки и области разметки.
- `_build_tabs` (method, `game/screens/command/military/base.py:294`) `def _build_tabs(self, content)` - Раскладывает вкладки в строку по ширине подписей.
- `_set_button_label` (method, `game/screens/command/military/base.py:339`) `def _set_button_label(self, button, label)` - Ставит подпись кнопки, гарантированно помещающуюся в её ширину.
- `_context` (method, `game/screens/command/military/base.py:348`) `def _context(self)` - Показатели партии для шаблонов экрана.
- `_sync_tabs` (method, `game/screens/command/military/base.py:355`) `def _sync_tabs(self)`
- `_district_keys` (method, `game/screens/command/military/base.py:359`) `def _district_keys(self)` - Ключи военных округов, доступных игроку.
- `_selected_district` (method, `game/screens/command/military/base.py:366`) `def _selected_district(self)` - Текущая выбранная провинция-округ или ``None``.
- `_targets` (method, `game/screens/command/military/base.py:373`) `def _targets(self)` - Соседние вражеские округа для выбранного округа.
- `_selected_target` (method, `game/screens/command/military/base.py:380`) `def _selected_target(self)` - Цель наступления или ``None``.
- `_type_definition` (method, `game/screens/command/military/base.py:393`) `def _type_definition(self)` - Выбранный тип подразделения.
- `_free_units` (method, `game/screens/command/military/base.py:398`) `def _free_units(self)` - Свободные бойцы в округе, подходящие выбранному типу.
- `_child_formations` (method, `game/screens/command/military/base.py:424`) `def _child_formations(self)` - Свободные дочерние формирования выбранного типа.
- `_formations_in_district` (method, `game/screens/command/military/base.py:447`) `def _formations_in_district(self)` - Корневые подразделения игрока в выбранном округе.
- `_player_formations` (method, `game/screens/command/military/base.py:463`) `def _player_formations(self)` - Все корневые подразделения игрока для назначения выпускников.
- `_selected_assignment_formation` (method, `game/screens/command/military/base.py:477`) `def _selected_assignment_formation(self)` - Подразделение, выбранное для назначения выпускника.
- `_shares_text` (method, `game/screens/command/military/base.py:492`) `def _shares_text(self, kind, shares)` - Человекочитаемая строка пропорций пола или возраста.
- `_sync_composition_labels` (method, `game/screens/command/military/base.py:515`) `def _sync_composition_labels(self)` - Обновляет подписи кнопок пропорций и раскладывает их.
- `_layout_composition` (method, `game/screens/command/military/base.py:533`) `def _layout_composition(self)` - Раскладывает поле шага, пресеты и кнопки категорий пропорций.
- `shares_step` (method, `game/screens/command/military/base.py:611`) `def shares_step(self)` - Шаг изменения пропорций из поля ввода в пределах правил.
- `_on_shares_step_submit` (method, `game/screens/command/military/base.py:621`) `def _on_shares_step_submit(self)` - Завершает ввод шага пропорций по Enter.
- `adjust_share_by_step` (method, `game/screens/command/military/base.py:626`) `def adjust_share_by_step(self, kind, category, direction)` - Меняет долю категории на введённый шаг в заданную сторону.
- `captures_text` (method, `game/screens/command/military/base.py:635`) `def captures_text(self)` - Перехватывает ли экран цифры для поля шага пропорций.
- `handle_escape` (method, `game/screens/command/military/base.py:640`) `def handle_escape(self)` - Снимает фокус с поля шага; иначе ESC открывает паузу.
- `set_composition` (method, `game/screens/command/military/base.py:648`) `def set_composition(self, sex_shares, age_shares)` - Задаёт пропорции пола и возраста для создаваемых подразделений.
- `cycle_sex_shares` (method, `game/screens/command/military/base.py:663`) `def cycle_sex_shares(self)` - Переключает пресет пропорций мужчин и женщин.
- `cycle_age_shares` (method, `game/screens/command/military/base.py:671`) `def cycle_age_shares(self)` - Переключает пресет пропорций возрастных групп.
- `_adjust_shares` (method, `game/screens/command/military/base.py:682`) `def _adjust_shares(self, kind, key, delta)` - Меняет одну долю на шаг, перераспределяя остаток между прочими.
- `adjust_sex_share` (method, `game/screens/command/military/base.py:719`) `def adjust_sex_share(self, key, delta)` - Меняет долю пола на указанный шаг.

## Internal vs External Edges

- Internal resolved imports (EXTRACTED): 18
- Cross-boundary resolved imports (EXTRACTED): 29

## Connections

- [EXTRACTED] depends_on community 6 <-> 0 (strength 0.9): Extracted import edge crosses communities: game/army/military/__init__.py imports game/army/military/catalog.py.
- [EXTRACTED] depends_on community 1 <-> 6 (strength 0.9): Extracted import edge crosses communities: game/presentation/app.py imports game/screens/command/military/__init__.py.
- [EXTRACTED] depends_on community 6 <-> 3 (strength 0.9): Extracted import edge crosses communities: game/screens/command/military/base.py imports game/core/content.py.

## Risks

- [cycle] `game/campaign/state/__init__.py` -> `game/campaign/state/actions.py` -> `game/army/military/__init__.py` -> `game/army/military/operations.py` -> `game/army/military/runtime.py` -> `game/politics/laws/__init__.py` -> `game/politics/laws/catalog.py` -> `game/politics/actions.py` -> `game/agents/fsm.py` -> `game/campaign/state/__init__.py`
- [cycle] `game/campaign/state/__init__.py` -> `game/campaign/state/actions.py` -> `game/army/military/__init__.py` -> `game/army/military/operations.py` -> `game/army/military/runtime.py` -> `game/politics/laws/__init__.py` -> `game/politics/laws/catalog.py` -> `game/politics/actions.py` -> `game/campaign/state/__init__.py`
- [cycle] `game/campaign/state/__init__.py` -> `game/campaign/state/actions.py` -> `game/army/military/__init__.py` -> `game/army/military/operations.py` -> `game/army/military/runtime.py` -> `game/politics/projects/__init__.py` -> `game/politics/projects/inflation.py` -> `game/politics/projects/operations.py` -> `game/campaign/state/__init__.py`
- [cycle] `game/campaign/state/__init__.py` -> `game/campaign/state/actions.py` -> `game/army/military/__init__.py` -> `game/army/military/operations.py` -> `game/army/military/runtime.py` -> `game/politics/projects/__init__.py` -> `game/politics/projects/inflation.py` -> `game/campaign/state/__init__.py`
- [cycle] `game/campaign/state/__init__.py` -> `game/campaign/state/actions.py` -> `game/army/military/__init__.py` -> `game/army/military/operations.py` -> `game/army/military/runtime.py` -> `game/campaign/state/__init__.py`
- [cycle] `game/campaign/state/__init__.py` -> `game/campaign/state/actions.py` -> `game/army/military/__init__.py` -> `game/army/military/catalog.py` -> `game/campaign/state/__init__.py`
- [cycle] `game/campaign/state/__init__.py` -> `game/campaign/state/actions.py` -> `game/army/military/__init__.py` -> `game/army/military/operations.py` -> `game/campaign/state/__init__.py`

## Open Questions

- Can the cycle `game/campaign/state/__init__.py` -> `game/campaign/state/actions.py` -> `game/army/military/__init__.py` -> `game/army/military/operations.py` -> `game/army/military/runtime.py` -> `game/politics/laws/__init__.py` -> `game/politics/laws/catalog.py` -> `game/politics/actions.py` -> `game/agents/fsm.py` be broken with an interface?
- What would break if the most connected file in game/screens/command/military changed?
- Should game/screens/command/military be split, given cohesion 0.39?

## Sources

- `game/army/__init__.py`
- `game/army/military/__init__.py`
- `game/screens/command/military/__init__.py`
- `game/screens/command/military/base.py`
- `game/screens/command/military/draw.py`
- `game/screens/command/military/events.py`
- `game/screens/command/military/layout.py`
- `game/society/__init__.py`
