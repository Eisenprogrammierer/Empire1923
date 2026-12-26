# game/presentation

*Community 7 | 2 files | cohesion 1.00*

## Definition

This community groups 2 file(s) rooted at `game/presentation` with dominant language py (cohesion 1.00). Central symbols: `_crop`, `_fit_size`, `_grain`, `_icon_candidates`, `_rounded_mask`, `_scaled_coat`, `_scaled_icon`, `_scaled_sprite`. Core file: `game/presentation/assets.py` (42 symbols). Documented purpose: Таблицы ассетов: координаты спрайтов, пути гербов и значки.  Выделено из ``game.presentation.assets`` как чистые данные без pygame: листы рельефа и интерфейса, .

## Files

| File | Language | Layer | Symbols | Doc |
|------|----------|-------|---------|-----|
| `game/presentation/asset_tables.py` | py | presentation | 0 | yes |
| `game/presentation/assets.py` | py | presentation | 42 | yes |

## Key Symbols

- `asset_path` (function, `game/presentation/assets.py:65`) `def asset_path(name)` - Полный путь к ассету относительно ``assets/``.
- `clear_cache` (function, `game/presentation/assets.py:71`) `def clear_cache()` - Сбрасывает кэши загрузки (нужно тестам и смене каталога ассетов).
- `raw` (function, `game/presentation/assets.py:89`) `def raw(name)` - Загружает и кэширует исходное изображение (или ``None``).
- `exists` (function, `game/presentation/assets.py:119`) `def exists(name)` - Есть ли файл ассета на диске.
- `coat_file` (function, `game/presentation/assets.py:125`) `def coat_file(name, filename)` - Имя файла герба: из конфига, встроенной карты или по ключу державы.
- `coat` (function, `game/presentation/assets.py:145`) `def coat(name, filename)` - Загружает герб державы из ``assets/coats_of_arms`` (или ``None``).
- `nation_icon` (function, `game/presentation/assets.py:159`) `def nation_icon(name, icon)` - Значок державы: явное поле ``icon``, карта ассетов или ключ-файл.
- `nation_sprite` (function, `game/presentation/assets.py:165`) `def nation_sprite(name, sprite)` - GUI-щит державы из конфига или встроенной карты (может быть пустым).
- `unit_icon` (function, `game/presentation/assets.py:171`) `def unit_icon(key, icon)` - Значок рода войск: поле ``icon`` из ``units.json`` или встроенная карта.
- `spell_icon` (function, `game/presentation/assets.py:177`) `def spell_icon(key, icon)` - Значок заклинания: поле ``icon`` из ``spells.json`` или встроенная карта.
- `strategy_icon` (function, `game/presentation/assets.py:183`) `def strategy_icon(key, icon)` - Значок направления штаба из ``strategy.json`` или встроенной карты.
- `diplomacy_icon` (function, `game/presentation/assets.py:189`) `def diplomacy_icon(key, icon)` - Значок дипломатического действия из ``diplomacy.json`` или карты.
- `decision_icon` (function, `game/presentation/assets.py:195`) `def decision_icon(category, icon)` - Значок категории решений из ``decisions.json`` или встроенной карты.
- `_crop` (function, `game/presentation/assets.py:201`) `def _crop(name, rect)`
- `tile` (function, `game/presentation/assets.py:216`) `def tile(name)` - Спрайт рельефа из ``map_tiles.png`` по имени.
- `gui` (function, `game/presentation/assets.py:225`) `def gui(name)` - Спрайт интерфейса из ``RPG_GUI_v1.png`` по имени.
- `_icon_candidates` (function, `game/presentation/assets.py:234`) `def _icon_candidates(name)` - Пути-кандидаты для значка: алиас, ``автор/имя`` или путь от ``assets/``.
- `icon` (function, `game/presentation/assets.py:251`) `def icon(name)` - Загружает и кэширует значок из ``assets/icons*`` (или ``None``).
- `_scaled_icon` (function, `game/presentation/assets.py:266`) `def _scaled_icon(name, max_w, max_h, color)`
- `draw_icon` (function, `game/presentation/assets.py:295`) `def draw_icon(surface, name, rect)` - Рисует значок (при необходимости перекрашенный) и возвращает его рамку.
- `_fit_size` (function, `game/presentation/assets.py:324`) `def _fit_size(source, max_w, max_h)`
- `_source_sprite` (function, `game/presentation/assets.py:332`) `def _source_sprite(kind, name)`
- `_scaled_sprite` (function, `game/presentation/assets.py:342`) `def _scaled_sprite(kind, name, max_w, max_h)`
- `_scaled_coat` (function, `game/presentation/assets.py:359`) `def _scaled_coat(name, max_w, max_h, filename)` - Масштабированный герб с учётом необязательного имени файла из JSON.
- `fit_sprite` (function, `game/presentation/assets.py:384`) `def fit_sprite(kind, name, width, height)` - Возвращает спрайт, вписанный в рамку с сохранением пропорций.
- `draw_sprite` (function, `game/presentation/assets.py:390`) `def draw_sprite(surface, kind, name, rect)` - Рисует спрайт внутри ``rect`` и возвращает его прямоугольник.
- `draw_tile` (function, `game/presentation/assets.py:415`) `def draw_tile(surface, name, rect)` - Рисует спрайт рельефа из листа ``map_tiles.png``; ``None`` — нет ассета.
- `draw_gui` (function, `game/presentation/assets.py:428`) `def draw_gui(surface, name, rect)` - Рисует элемент интерфейса из листа ``RPG_GUI_v1.png``; ``None`` — нет ассета.
- `draw_coat` (function, `game/presentation/assets.py:441`) `def draw_coat(surface, name, rect)` - Рисует герб державы, вписанный в ``rect`` с сохранением пропорций.
- `draw_coat_card` (function, `game/presentation/assets.py:492`) `def draw_coat_card(surface, name, rect)` - Рисует герб в аккуратной прямоугольной рамке с паспарту и тенью.

## Internal vs External Edges

- Internal resolved imports (EXTRACTED): 1
- Cross-boundary resolved imports (EXTRACTED): 0

## Connections

- [INFERRED] shares_context community 0 <-> 7 (strength 0.5): Inferred shared context (language py) with no import path between community 0 (game/campaign/state) and community 7 (game/presentation).
- [INFERRED] shares_context community 1 <-> 7 (strength 0.5): Inferred shared context (language py and layer presentation) with no import path between community 1 (game/screens/politics) and community 7 (game/presentation).

## Risks

- No scoped security, taint, cycle, or layer risks.

## Open Questions

- What would break if the most connected file in game/presentation changed?
- Should game/presentation be split, given cohesion 1.00?

## Sources

- `game/presentation/asset_tables.py`
- `game/presentation/assets.py`
