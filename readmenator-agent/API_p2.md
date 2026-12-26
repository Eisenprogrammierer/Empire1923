# API (page 2 of 3)
Previous: [API.md](API.md)

## game/politics/institutions.py
Depends on: `game/agents/fsm.py`, `game/campaign/state/__init__.py`, `game/core/content.py`, `game/core/validation.py`, `game/society/__init__.py`, `game/world/nations.py`
Imported by: `game/campaign/state/base.py`, `game/campaign/state/serialization.py`, `game/politics/decisions.py`, `game/screens/realm/institutions.py`, `tests/test_politics_coup.py`
- `InstitutionFunding.upkeep_for` (method) `game/politics/institutions.py:133` `def upkeep_for(self, level)`
- `InstitutionFact.render` (method) `game/politics/institutions.py:146` `def render(self, context)`
- `InstitutionCard.rendered` (method) `game/politics/institutions.py:170` `def rendered(self, context, funding_level)`
- `InstitutionCatalog.tab` (method) `game/politics/institutions.py:227` `def tab(self, key)`
- `InstitutionCatalog.tab_keys` (method) `game/politics/institutions.py:236` `def tab_keys(self)` -- Ключи вкладок в порядке JSON.
- `InstitutionCatalog.funded_cards` (method) `game/politics/institutions.py:241` `def funded_cards(self)` -- Все ведомства, доступные для финансирования, в порядке JSON.
- `InstitutionCatalog.card` (method) `game/politics/institutions.py:252` `def card(self, key)` -- Карточка ведомства по ключу или ``None``.
- `default_funding_levels` (function) `game/politics/institutions.py:647` `def default_funding_levels()`
- `clamp_funding_level` (function) `game/politics/institutions.py:654` `def clamp_funding_level(level)`
- `funding_upkeep` (function) `game/politics/institutions.py:661` `def funding_upkeep(levels)`
- `funding_effects` (function) `game/politics/institutions.py:675` `def funding_effects(levels)`
- `funding_mana_bonus` (function) `game/politics/institutions.py:694` `def funding_mana_bonus(levels)`
- `funding_expense_reduction` (function) `game/politics/institutions.py:706` `def funding_expense_reduction(levels)`
- `funding_effect_text` (function) `game/politics/institutions.py:714` `def funding_effect_text(card, level)`
- `funding_level_text` (function) `game/politics/institutions.py:743` `def funding_level_text(card, level)`
- `funding_status_text` (function) `game/politics/institutions.py:754` `def funding_status_text(card, level)`
- `funding_upkeep_text` (function) `game/politics/institutions.py:772` `def funding_upkeep_text(card, level)` -- Строка содержания ведомства за ход при уровне ``level``.
- `funding_card_facts` (function) `game/politics/institutions.py:785` `def funding_card_facts(card, level)`
- `build_context` (function) `game/politics/institutions.py:799` `def build_context(state)`

## game/politics/laws/catalog.py
Depends on: `game/agents/fsm.py`, `game/army/units.py`, `game/core/content.py`, `game/core/validation.py`, `game/politics/actions.py`, `game/politics/laws/consequences.py`
Imported by: `game/politics/laws/__init__.py`, `game/politics/laws/effects.py`, `game/politics/laws/state.py`
- `LawBill.action` (method) `game/politics/laws/catalog.py:211` `def action(self)`
- `LawBill.is_repeal` (method) `game/politics/laws/catalog.py:217` `def is_repeal(self)`
- `LawBill.to_dict` (method) `game/politics/laws/catalog.py:222` `def to_dict(self)`
- `LawBill.from_dict` (method) `game/politics/laws/catalog.py:233` `def from_dict(cls, data)` -- Строго восстанавливает законопроект из JSON-словаря.
- `ActiveLaw.action` (method) `game/politics/laws/catalog.py:280` `def action(self)`
- `ActiveLaw.effect_scale` (method) `game/politics/laws/catalog.py:285` `def effect_scale(self)`
- `ActiveLaw.to_dict` (method) `game/politics/laws/catalog.py:293` `def to_dict(self)`
- `ActiveLaw.from_dict` (method) `game/politics/laws/catalog.py:303` `def from_dict(cls, data)` -- Строго восстанавливает действующий закон из JSON-словаря.
- `LawDefinition.has_effects` (method) `game/politics/laws/catalog.py:368` `def has_effects(self)`
- `LawDefinition.effect_scale` (method) `game/politics/laws/catalog.py:378` `def effect_scale(self, turns_active)`
- `LawDefinition.conflicts_with` (method) `game/politics/laws/catalog.py:383` `def conflicts_with(self, other)`
- `LawDefinition.needs` (method) `game/politics/laws/catalog.py:388` `def needs(self, other)`
- `LawDefinition.synergizes_with` (method) `game/politics/laws/catalog.py:393` `def synergizes_with(self, other)`
- `LawsCatalog.law_keys` (method) `game/politics/laws/catalog.py:414` `def law_keys(self)` -- Ключи законов в порядке JSON.
- `LawsCatalog.law` (method) `game/politics/laws/catalog.py:419` `def law(self, key)` -- Закон по ключу или ``None``.
- `LawsCatalog.section` (method) `game/politics/laws/catalog.py:424` `def section(self, key)` -- Раздел по ключу или ``None``.
- `LawsCatalog.laws_in_section` (method) `game/politics/laws/catalog.py:429` `def laws_in_section(self, section_key)` -- Законы указанного раздела в порядке JSON.
- `LawsCatalog.initial_active_keys` (method) `game/politics/laws/catalog.py:438` `def initial_active_keys(self)`
- `visit` (function) `game/politics/laws/catalog.py:526` `def visit(key)`
- `initial_active_law_keys` (function) `game/politics/laws/catalog.py:904` `def initial_active_law_keys()`
- `initial_active_laws` (function) `game/politics/laws/catalog.py:910` `def initial_active_laws(turn)`
- `build_context` (function) `game/politics/laws/catalog.py:917` `def build_context(state)`

## game/politics/laws/consequences.py
Depends on: `game/core/validation.py`, `game/politics/actions.py`, `game/world/__init__.py`
Imported by: `game/politics/laws/catalog.py`
- `OneTimeEffects.is_empty` (method) `game/politics/laws/consequences.py:57` `def is_empty(self)`
- `OneTimeEffects.to_dict` (method) `game/politics/laws/consequences.py:70` `def to_dict(self)` -- Представление разовых эффектов в форме JSON.
- `EffectStrength.is_constant` (method) `game/politics/laws/consequences.py:103` `def is_constant(self)`
- `EffectStrength.multiplier` (method) `game/politics/laws/consequences.py:108` `def multiplier(self, turns_active)` -- Множитель эффекта на ходе действия ``turns_active`` (с 1).
- `EffectStrength.to_dict` (method) `game/politics/laws/consequences.py:122` `def to_dict(self)` -- Представление режима силы в форме JSON.
- `parse_one_time_effects` (function) `game/politics/laws/consequences.py:184` `def parse_one_time_effects(raw, where)` -- Строго разбирает блок ``on_enact`` или ``on_repeal``.
- `parse_effect_strength` (function) `game/politics/laws/consequences.py:255` `def parse_effect_strength(raw, where)` -- Строго разбирает режим силы ``strength`` и его диапазоны.

## game/politics/laws/effects.py
Depends on: `game/politics/laws/catalog.py`
Imported by: `game/politics/laws/__init__.py`
- `law_rule_totals` (function) `game/politics/laws/effects.py:41` `def law_rule_totals(active_laws)`
- `law_rule_effect` (function) `game/politics/laws/effects.py:55` `def law_rule_effect(state, rule)`
- `unit_modifier_value` (function) `game/politics/laws/effects.py:61` `def unit_modifier_value(state, unit_key, stat)`
- `unit_stat_multiplier` (function) `game/politics/laws/effects.py:80` `def unit_stat_multiplier(state, unit_key, stat)`

## game/politics/laws/state.py
Depends on: `game/core/validation.py`, `game/politics/laws/catalog.py`
Imported by: `game/politics/laws/__init__.py`
- `active_conflict_law` (function) `game/politics/laws/state.py:55` `def active_conflict_law(law_key, active_laws)`
- `pending_conflict_law` (function) `game/politics/laws/state.py:77` `def pending_conflict_law(law_key, law_bills)`
- `missing_required_law` (function) `game/politics/laws/state.py:100` `def missing_required_law(law_key, active_laws)`
- `active_dependent_law` (function) `game/politics/laws/state.py:115` `def active_dependent_law(law_key, active_laws)`
- `active_complement_law` (function) `game/politics/laws/state.py:130` `def active_complement_law(law_key, active_laws)` -- Действующий закон, дополняющий указанный (в порядке JSON).
- `normalize_active_laws` (function) `game/politics/laws/state.py:148` `def normalize_active_laws(raw)`
- `normalize_law_bills` (function) `game/politics/laws/state.py:181` `def normalize_law_bills(raw, active_laws)`
- `parse_active_laws` (function) `game/politics/laws/state.py:224` `def parse_active_laws(raw, turn)` -- Строго разбирает ``active_laws`` из сохранения.
- `parse_law_bills` (function) `game/politics/laws/state.py:279` `def parse_law_bills(raw, active_laws, turn)` -- Строго разбирает ``law_bills`` из сохранения.
- `normalize_laws_state` (function) `game/politics/laws/state.py:340` `def normalize_laws_state(active_laws, law_bills)`
- `advance_active_laws` (function) `game/politics/laws/state.py:350` `def advance_active_laws(active_laws)`
- `initial_laws_state` (function) `game/politics/laws/state.py:358` `def initial_laws_state(turn)`

## game/politics/projects/catalog.py
Depends on: `game/core/content.py`, `game/core/validation.py`, `game/world/rules.py`
Imported by: `game/politics/projects/__init__.py`, `game/politics/projects/inflation.py`, `game/politics/projects/operations.py`
- `ProjectBuilding.is_enemy` (method) `game/politics/projects/catalog.py:294` `def is_enemy(self)`
- `ProjectBuilding.is_action` (method) `game/politics/projects/catalog.py:300` `def is_action(self)`
- `ProjectCatalog.tab` (method) `game/politics/projects/catalog.py:344` `def tab(self, key)`
- `ProjectCatalog.tab_keys` (method) `game/politics/projects/catalog.py:353` `def tab_keys(self)` -- Ключи вкладок в порядке JSON.
- `ProjectCatalog.tab_of_kind` (method) `game/politics/projects/catalog.py:358` `def tab_of_kind(self, kind)` -- Первая вкладка указанного вида (``buildings`` / ``actions`` / ``recruitment``).
- `ProjectCatalog.groups_for` (method) `game/politics/projects/catalog.py:366` `def groups_for(self, tab_key)` -- Группы проектов, привязанные к окну ``tab_key``.

## game/politics/projects/inflation.py
Depends on: `game/campaign/state/__init__.py`, `game/politics/projects/catalog.py`, `game/politics/projects/operations.py`
Imported by: `game/politics/projects/__init__.py`, `game/politics/projects/operations.py`
- `completed_project_count` (function) `game/politics/projects/inflation.py:28` `def completed_project_count(state)`
- `inflation_parts` (function) `game/politics/projects/inflation.py:36` `def inflation_parts(state)`
- `inflation_rate` (function) `game/politics/projects/inflation.py:60` `def inflation_rate(state)`
- `inflation_multiplier` (function) `game/politics/projects/inflation.py:66` `def inflation_multiplier(state)` -- Множитель золотых цен: ``1.0 + inflation_rate(state)``.
- `inflated_money` (function) `game/politics/projects/inflation.py:72` `def inflated_money(state, base_cost)`
- `inflated_price` (function) `game/politics/projects/inflation.py:80` `def inflated_price(state, money, mana)`

## game/politics/projects/operations.py
Depends on: `game/agents/fsm.py`, `game/campaign/state/__init__.py`, `game/core/content.py`, `game/politics/projects/catalog.py`, `game/politics/projects/inflation.py`, `game/world/nations.py`, `game/world/rules.py`
Imported by: `game/politics/projects/__init__.py`, `game/politics/projects/inflation.py`
- `price_text` (function) `game/politics/projects/operations.py:36` `def price_text(money, mana)` -- Цена в едином формате из ``projects.json`` (золото и/или мана).
- `project_price` (function) `game/politics/projects/operations.py:49` `def project_price(state, building)`
- `cost_text` (function) `game/politics/projects/operations.py:55` `def cost_text(building, state)` -- Цена проекта в едином формате из ``projects.json``.
- `turns_text` (function) `game/politics/projects/operations.py:67` `def turns_text(building)`
- `effect_text` (function) `game/politics/projects/operations.py:82` `def effect_text(building)`
- `active_records` (function) `game/politics/projects/operations.py:123` `def active_records(state)`
- `player_effect` (function) `game/politics/projects/operations.py:145` `def player_effect(state, name)`
- `enemy_effect` (function) `game/politics/projects/operations.py:163` `def enemy_effect(state, target, name)`
- `manpower_gain` (function) `game/politics/projects/operations.py:179` `def manpower_gain(state)`
- `completed_keys` (function) `game/politics/projects/operations.py:194` `def completed_keys(state)`
- `completed_count` (function) `game/politics/projects/operations.py:200` `def completed_count(state)`
- `building_record` (function) `game/politics/projects/operations.py:206` `def building_record(state, province_key, building_key)`
- `project_status` (function) `game/politics/projects/operations.py:219` `def project_status(state, province_key, building_key)` -- Состояние проекта в провинции: ``none``, ``building`` или ``built``.
- `normalize_projects` (function) `game/politics/projects/operations.py:228` `def normalize_projects(raw, province_keys)` -- Чистит записи проектов для ``ensure_projects`` старых сейвов.
- `validate_projects` (function) `game/politics/projects/operations.py:260` `def validate_projects(raw, province_keys)` -- Строгая проверка поля ``projects`` при загрузке сохранения.
- `project_block_reason` (function) `game/politics/projects/operations.py:312` `def project_block_reason(state, building_key, province_key, target)`
- `build_project` (function) `game/politics/projects/operations.py:356` `def build_project(state, building_key, province_key, target)`
- `tick_projects` (function) `game/politics/projects/operations.py:404` `def tick_projects(state)`
- `project_growth_events` (function) `game/politics/projects/operations.py:480` `def project_growth_events(state)`
- `build_context` (function) `game/politics/projects/operations.py:498` `def build_context(state)`

## game/politics/strategy.py
Depends on: `game/campaign/state/__init__.py`, `game/core/content.py`, `game/world/__init__.py`, `game/world/nations.py`
Imported by: `game/campaign/state/actions.py`, `game/screens/command/strategy.py`
- `icon_for` (function) `game/politics/strategy.py:37` `def icon_for(key)` -- Имя значка направления штаба из ``strategy.json`` (или пустая строка).
- `cost_text` (function) `game/politics/strategy.py:78` `def cost_text(key)` -- Цена приказа штаба в деньгах и/или мане из ``strategy.json``.
- `allocate` (function) `game/politics/strategy.py:96` `def allocate(state, key, delta)`
- `set_target` (function) `game/politics/strategy.py:138` `def set_target(state, key)`
- `reset_strategy_orders` (function) `game/politics/strategy.py:147` `def reset_strategy_orders(state)`
- `effect_text` (function) `game/politics/strategy.py:153` `def effect_text(state, key)`
- `apply_strategy_orders` (function) `game/politics/strategy.py:235` `def apply_strategy_orders(state)`
- `target_label` (function) `game/politics/strategy.py:252` `def target_label(state)`
- `detail_for` (function) `game/politics/strategy.py:259` `def detail_for(key)`
- `label_for` (function) `game/politics/strategy.py:265` `def label_for(key)`

## game/presentation/app.py
Depends on: `game/campaign/saves.py`, `game/campaign/state/__init__.py`, `game/campaign/story.py`, `game/config.py`, `game/core/settings.py`, `game/presentation/__init__.py`, `game/screens/command/magic.py`, `game/screens/command/military/__init__.py`, `game/screens/command/strategy.py`, `game/screens/command/world.py`, `game/screens/core/main_menu.py`, `game/screens/core/map_screen/__init__.py`, `game/screens/core/saves.py`, `game/screens/narrative/demography.py`, `game/screens/narrative/story.py`, `game/screens/politics/council.py`, `game/screens/politics/decisions.py`, `game/screens/politics/diplomacy.py`, `game/screens/politics/laws/__init__.py`, `game/screens/politics/nations.py`, `game/screens/politics/support/__init__.py`, `game/screens/realm/army.py`, `game/screens/realm/economy.py`, `game/screens/realm/institutions.py`, `game/screens/realm/projects/__init__.py`
- `App.__init__` (method) `game/presentation/app.py:48` `def __init__(self)` -- Инициализирует pygame, хранилища и экраны.
- `App.content_rect` (method) `game/presentation/app.py:109` `def content_rect(self)`
- `App.set_fullscreen` (method) `game/presentation/app.py:132` `def set_fullscreen(self, value)`
- `App.toggle_fullscreen` (method) `game/presentation/app.py:146` `def toggle_fullscreen(self)`
- `App.go` (method) `game/presentation/app.py:186` `def go(self, name)`
- `App.new_game` (method) `game/presentation/app.py:197` `def new_game(self)`
- `App.show_story` (method) `game/presentation/app.py:212` `def show_story(self, slides, on_complete)` -- Показывает слайды и вызывает ``on_complete`` после последнего.
- `App.show_turn_reports` (method) `game/presentation/app.py:227` `def show_turn_reports(self)`
- `App.end_turn` (method) `game/presentation/app.py:242` `def end_turn(self)`
- `App.save_slot` (method) `game/presentation/app.py:264` `def save_slot(self, slot)`
- `App.load_slot` (method) `game/presentation/app.py:277` `def load_slot(self, slot)`
- `App.continue_game` (method) `game/presentation/app.py:292` `def continue_game(self)`
- `App.has_saves` (method) `game/presentation/app.py:303` `def has_saves(self)`
- `App.run` (method) `game/presentation/app.py:716` `def run(self)`

## game/presentation/assets.py
Depends on: `game/presentation/asset_tables.py`
- `asset_path` (function) `game/presentation/assets.py:65` `def asset_path(name)` -- Полный путь к ассету относительно ``assets/``.
- `clear_cache` (function) `game/presentation/assets.py:71` `def clear_cache()`
- `raw` (function) `game/presentation/assets.py:89` `def raw(name)` -- Загружает и кэширует исходное изображение (или ``None``).
- `exists` (function) `game/presentation/assets.py:119` `def exists(name)`
- `coat_file` (function) `game/presentation/assets.py:125` `def coat_file(name, filename)` -- Явное поле ``coat`` из ``nations.json`` имеет приоритет. Для новых держав без записи в ``NATION_COATS`` файл ищется...
- `coat` (function) `game/presentation/assets.py:145` `def coat(name, filename)` -- Загружает герб державы из ``assets/coats_of_arms`` (или ``None``).
- `nation_icon` (function) `game/presentation/assets.py:159` `def nation_icon(name, icon)` -- Значок державы: явное поле ``icon``, карта ассетов или ключ-файл.
- `nation_sprite` (function) `game/presentation/assets.py:165` `def nation_sprite(name, sprite)` -- GUI-щит державы из конфига или встроенной карты (может быть пустым).
- `unit_icon` (function) `game/presentation/assets.py:171` `def unit_icon(key, icon)` -- Значок рода войск: поле ``icon`` из ``units.json`` или встроенная карта.
- `spell_icon` (function) `game/presentation/assets.py:177` `def spell_icon(key, icon)` -- Значок заклинания: поле ``icon`` из ``spells.json`` или встроенная карта.
- `strategy_icon` (function) `game/presentation/assets.py:183` `def strategy_icon(key, icon)` -- Значок направления штаба из ``strategy.json`` или встроенной карты.
- `diplomacy_icon` (function) `game/presentation/assets.py:189` `def diplomacy_icon(key, icon)` -- Значок дипломатического действия из ``diplomacy.json`` или карты.
- `decision_icon` (function) `game/presentation/assets.py:195` `def decision_icon(category, icon)` -- Значок категории решений из ``decisions.json`` или встроенной карты.
- `tile` (function) `game/presentation/assets.py:216` `def tile(name)` -- Спрайт рельефа из ``map_tiles.png`` по имени.
- `gui` (function) `game/presentation/assets.py:225` `def gui(name)` -- Спрайт интерфейса из ``RPG_GUI_v1.png`` по имени.
- `icon` (function) `game/presentation/assets.py:251` `def icon(name)` -- Загружает и кэширует значок из ``assets/icons*`` (или ``None``).
- `draw_icon` (function) `game/presentation/assets.py:295` `def draw_icon(surface, name, rect)`
- `fit_sprite` (function) `game/presentation/assets.py:384` `def fit_sprite(kind, name, width, height)`
- `draw_sprite` (function) `game/presentation/assets.py:390` `def draw_sprite(surface, kind, name, rect)` -- Рисует спрайт внутри ``rect`` и возвращает его прямоугольник.
- `draw_tile` (function) `game/presentation/assets.py:415` `def draw_tile(surface, name, rect)` -- Рисует спрайт рельефа из листа ``map_tiles.png``; ``None`` — нет ассета.
- `draw_gui` (function) `game/presentation/assets.py:428` `def draw_gui(surface, name, rect)` -- Рисует элемент интерфейса из листа ``RPG_GUI_v1.png``; ``None`` — нет ассета.
- `draw_coat` (function) `game/presentation/assets.py:441` `def draw_coat(surface, name, rect)` -- Рисует герб державы, вписанный в ``rect`` с сохранением пропорций.
- `draw_coat_card` (function) `game/presentation/assets.py:492` `def draw_coat_card(surface, name, rect)` -- Возвращает прямоугольник изображения или ``None``, если герба нет.
- `scaled` (function) `game/presentation/assets.py:541` `def scaled(name, size)`
- `cover` (function) `game/presentation/assets.py:559` `def cover(name, size)`
- `draw_cover` (function) `game/presentation/assets.py:606` `def draw_cover(surface, name, rect)`
- `draw_card` (function) `game/presentation/assets.py:626` `def draw_card(surface, name, rect)`
- `overlay` (function) `game/presentation/assets.py:665` `def overlay(surface, rect, color)`
- `draw_grain` (function) `game/presentation/assets.py:715` `def draw_grain(surface, rect)`
- `nine_slice` (function) `game/presentation/assets.py:734` `def nine_slice(name, src_rect, size, margins)`
- `button_margins` (function) `game/presentation/assets.py:795` `def button_margins(width)`
- `draw_button` (function) `game/presentation/assets.py:803` `def draw_button(surface, rect)` -- Рисует кнопку из набора RPG GUI; ``False``, если ассет недоступен.
- `draw_scroll` (function) `game/presentation/assets.py:834` `def draw_scroll(surface, name, rect)` -- Рисует свиток/конверт/карту из ``assets`` с сохранением пропорций.

## game/presentation/ui/drawing.py
Depends on: `game/config.py`, `game/presentation/__init__.py`
Imported by: `game/presentation/ui/__init__.py`, `game/presentation/ui/text.py`, `game/presentation/ui/widgets.py`
- `find_cyrillic_font` (function) `game/presentation/ui/drawing.py:16` `def find_cyrillic_font()` -- Ищет системный шрифт с кириллицей; None → встроенный pygame.
- `Fonts.__init__` (method) `game/presentation/ui/drawing.py:31` `def __init__(self)`
- `Fonts.get` (method) `game/presentation/ui/drawing.py:37` `def get(self, size, bold)`
- `format_number` (function) `game/presentation/ui/drawing.py:49` `def format_number(value)`
- `draw_panel` (function) `game/presentation/ui/drawing.py:55` `def draw_panel(surface, rect, fill, border, radius, width)`
- `draw_hatch` (function) `game/presentation/ui/drawing.py:72` `def draw_hatch(surface, rect, color, step)`
- `draw_placeholder` (function) `game/presentation/ui/drawing.py:89` `def draw_placeholder(surface, fonts, rect, label, color, font_size)`
- `sprite_label` (function) `game/presentation/ui/drawing.py:114` `def sprite_label(name)`
- `draw_gui_or_placeholder` (function) `game/presentation/ui/drawing.py:120` `def draw_gui_or_placeholder(surface, fonts, name, rect)`
- `draw_tile_or_placeholder` (function) `game/presentation/ui/drawing.py:147` `def draw_tile_or_placeholder(surface, fonts, name, rect)`
- `draw_scroll_or_placeholder` (function) `game/presentation/ui/drawing.py:174` `def draw_scroll_or_placeholder(surface, fonts, name, rect)`
- `draw_icon_or_placeholder` (function) `game/presentation/ui/drawing.py:202` `def draw_icon_or_placeholder(surface, fonts, name, rect)`
- `draw_bar` (function) `game/presentation/ui/drawing.py:238` `def draw_bar(surface, rect, ratio, fill_color, background)`

## game/presentation/ui/text.py
Depends on: `game/presentation/ui/drawing.py`
Imported by: `game/presentation/ui/__init__.py`, `game/presentation/ui/widgets.py`
- `draw_text` (function) `game/presentation/ui/text.py:17` `def draw_text(surface, text, font, color, pos, anchor)`
- `ellipsize` (function) `game/presentation/ui/text.py:33` `def ellipsize(text, font, max_width)` -- Обрезает текст многоточием до ширины ``max_width``.
- `wrap_text` (function) `game/presentation/ui/text.py:45` `def wrap_text(text, font, max_width)`
- `FittedText.__init__` (method) `game/presentation/ui/text.py:82` `def __init__(self, font, font_size, lines, line_gap)`
- `FittedText.line_height` (method) `game/presentation/ui/text.py:95` `def line_height(self)`
- `FittedText.width` (method) `game/presentation/ui/text.py:101` `def width(self)`
- `FittedText.height` (method) `game/presentation/ui/text.py:107` `def height(self)`
- `FittedText.is_truncated` (method) `game/presentation/ui/text.py:113` `def is_truncated(self)`
- `FittedText.text` (method) `game/presentation/ui/text.py:119` `def text(self)`
- `FittedText.draw` (method) `game/presentation/ui/text.py:124` `def draw(self, surface, color, rect)` -- Рисует блок в левом верхнем углу ``rect`` и возвращает его границы.
- `fit_wrapped_text` (function) `game/presentation/ui/text.py:144` `def fit_wrapped_text(text, fonts, max_width, max_height)` -- Сначала пробует ``preferred_size``, затем уменьшает кегль до ``min_size``.
- `draw_fitted_text` (function) `game/presentation/ui/text.py:185` `def draw_fitted_text(surface, text, fonts, color, rect)` -- Рисует адаптивный перенесённый текст в ``rect`` без выхода за края.
- `fit_text_line` (function) `game/presentation/ui/text.py:213` `def fit_text_line(text, fonts, max_width)`
- `draw_wrapped` (function) `game/presentation/ui/text.py:234` `def draw_wrapped(surface, text, font, color, rect, line_gap)`

## game/presentation/ui/widgets.py
Depends on: `game/config.py`, `game/presentation/__init__.py`, `game/presentation/ui/drawing.py`, `game/presentation/ui/text.py`
Imported by: `game/presentation/ui/__init__.py`
- `Button.__init__` (method) `game/presentation/ui/widgets.py:25` `def __init__(self, rect, label, on_click)`
- `Button.handle_event` (method) `game/presentation/ui/widgets.py:47` `def handle_event(self, event)` -- Вызывает колбэк по ЛКМ; ``True`` — если кнопка сработала.
- `Button.has_icon` (method) `game/presentation/ui/widgets.py:65` `def has_icon(self)`
- `Button.icon_size` (method) `game/presentation/ui/widgets.py:70` `def icon_size(self)`
- `Button.available_label_width` (method) `game/presentation/ui/widgets.py:75` `def available_label_width(self)`
- `Button.required_width` (method) `game/presentation/ui/widgets.py:85` `def required_width(cls, label, fonts)`
- `Button.draw` (method) `game/presentation/ui/widgets.py:111` `def draw(self, surface, fonts, mouse_pos)`
- `InputField.__init__` (method) `game/presentation/ui/widgets.py:200` `def __init__(self, rect, text)`
- `InputField.contains` (method) `game/presentation/ui/widgets.py:225` `def contains(self, pos)`
- `InputField.set_text` (method) `game/presentation/ui/widgets.py:230` `def set_text(self, text)`
- `InputField.handle_key` (method) `game/presentation/ui/widgets.py:235` `def handle_key(self, event)`
- `InputField.draw` (method) `game/presentation/ui/widgets.py:265` `def draw(self, surface, fonts)`
- `SectionTitle.draw` (method) `game/presentation/ui/widgets.py:316` `def draw(surface, fonts, pos, text, width, color, font_size, icon)`

## game/screens/command/magic.py
Depends on: `game/campaign/spells.py`, `game/config.py`, `game/core/content.py`, `game/presentation/__init__.py`, `game/screens/core/base.py`, `game/world/nations.py`
Imported by: `game/presentation/app.py`
- `MagicScreen.__init__` (method) `game/screens/command/magic.py:38` `def __init__(self, app)`
- `MagicScreen.handle_event` (method) `game/screens/command/magic.py:165` `def handle_event(self, event)`
- `MagicScreen.on_enter` (method) `game/screens/command/magic.py:186` `def on_enter(self)`
- `MagicScreen.on_new_game` (method) `game/screens/command/magic.py:190` `def on_new_game(self)`
- `MagicScreen.update` (method) `game/screens/command/magic.py:195` `def update(self, dt)`
- `MagicScreen.draw` (method) `game/screens/command/magic.py:667` `def draw(self, surface)`

## game/screens/command/military/base.py
Depends on: `game/army/__init__.py`, `game/army/military/__init__.py`, `game/army/units.py`, `game/core/content.py`, `game/presentation/__init__.py`, `game/society/__init__.py`
Imported by: `game/screens/command/military/__init__.py`, `game/screens/command/military/draw.py`, `game/screens/command/military/events.py`, `game/screens/command/military/layout.py`
- `MilitaryScreenBase.__init__` (method) `game/screens/command/military/base.py:62` `def __init__(self, app)`
- `MilitaryScreenBase.shares_step` (method) `game/screens/command/military/base.py:611` `def shares_step(self)`
- `MilitaryScreenBase.adjust_share_by_step` (method) `game/screens/command/military/base.py:626` `def adjust_share_by_step(self, kind, category, direction)`
- `MilitaryScreenBase.captures_text` (method) `game/screens/command/military/base.py:635` `def captures_text(self)`
- `MilitaryScreenBase.handle_escape` (method) `game/screens/command/military/base.py:640` `def handle_escape(self)` -- Снимает фокус с поля шага; иначе ESC открывает паузу.
- `MilitaryScreenBase.set_composition` (method) `game/screens/command/military/base.py:648` `def set_composition(self, sex_shares, age_shares)`
- `MilitaryScreenBase.cycle_sex_shares` (method) `game/screens/command/military/base.py:663` `def cycle_sex_shares(self)`
- `MilitaryScreenBase.cycle_age_shares` (method) `game/screens/command/military/base.py:671` `def cycle_age_shares(self)`
- `MilitaryScreenBase.adjust_sex_share` (method) `game/screens/command/military/base.py:719` `def adjust_sex_share(self, key, delta)`
- `MilitaryScreenBase.adjust_age_share` (method) `game/screens/command/military/base.py:724` `def adjust_age_share(self, key, delta)`
- `MilitaryScreenBase.select_tab` (method) `game/screens/command/military/base.py:729` `def select_tab(self, key)`
- `MilitaryScreenBase.select_type` (method) `game/screens/command/military/base.py:740` `def select_type(self, key)`
- `MilitaryScreenBase.cycle_district` (method) `game/screens/command/military/base.py:751` `def cycle_district(self)`
- `MilitaryScreenBase.cycle_target` (method) `game/screens/command/military/base.py:768` `def cycle_target(self)`
- `MilitaryScreenBase.toggle_unit` (method) `game/screens/command/military/base.py:782` `def toggle_unit(self, instance_id)`
- `MilitaryScreenBase.toggle_child` (method) `game/screens/command/military/base.py:790` `def toggle_child(self, formation_id)`
- `MilitaryScreenBase.create_selected_type` (method) `game/screens/command/military/base.py:801` `def create_selected_type(self)`
- `MilitaryScreenBase.attack_selected` (method) `game/screens/command/military/base.py:830` `def attack_selected(self)`
- `MilitaryScreenBase.cycle_formation` (method) `game/screens/command/military/base.py:851` `def cycle_formation(self)`
- `MilitaryScreenBase.assign_rank` (method) `game/screens/command/military/base.py:865` `def assign_rank(self, rank)`
- `MilitaryScreenBase.open_academy` (method) `game/screens/command/military/base.py:877` `def open_academy(self, key)`

## game/screens/command/military/draw.py
Depends on: `game/army/__init__.py`, `game/army/military/__init__.py`, `game/army/units.py`, `game/config.py`, `game/core/content.py`, `game/politics/projects/__init__.py`, `game/presentation/__init__.py`, `game/screens/command/military/base.py`, `game/society/__init__.py`
Imported by: `game/screens/command/military/__init__.py`
- `MilitaryScreenDraw.draw` (method) `game/screens/command/military/draw.py:782` `def draw(self, surface)`

## game/screens/command/military/events.py
Depends on: `game/army/__init__.py`, `game/army/military/__init__.py`, `game/core/content.py`, `game/screens/command/military/base.py`, `game/society/__init__.py`
Imported by: `game/screens/command/military/__init__.py`
- `MilitaryScreenEvents.on_enter` (method) `game/screens/command/military/events.py:20` `def on_enter(self)`
- `MilitaryScreenEvents.on_new_game` (method) `game/screens/command/military/events.py:29` `def on_new_game(self)`
- `MilitaryScreenEvents.update` (method) `game/screens/command/military/events.py:51` `def update(self, dt)`
- `MilitaryScreenEvents.handle_event` (method) `game/screens/command/military/events.py:252` `def handle_event(self, event)`

## game/screens/command/strategy.py
Depends on: `game/agents/diplomacy.py`, `game/campaign/state/__init__.py`, `game/config.py`, `game/politics/strategy.py`, `game/presentation/__init__.py`, `game/screens/core/base.py`, `game/world/nations.py`
Imported by: `game/presentation/app.py`
- `StrategyScreen.__init__` (method) `game/screens/command/strategy.py:33` `def __init__(self, app)`
- `StrategyScreen.on_enter` (method) `game/screens/command/strategy.py:115` `def on_enter(self)`
- `StrategyScreen.on_new_game` (method) `game/screens/command/strategy.py:118` `def on_new_game(self)`
- `StrategyScreen.handle_event` (method) `game/screens/command/strategy.py:122` `def handle_event(self, event)`
- `StrategyScreen.update` (method) `game/screens/command/strategy.py:175` `def update(self, dt)`
- `StrategyScreen.draw` (method) `game/screens/command/strategy.py:489` `def draw(self, surface)`

## game/screens/command/world.py
Depends on: `game/config.py`, `game/mapping/__init__.py`, `game/presentation/__init__.py`, `game/screens/core/base.py`, `game/world/mapdata.py`, `game/world/nations.py`
Imported by: `game/presentation/app.py`
- `WorldScreen.__init__` (method) `game/screens/command/world.py:34` `def __init__(self, app)`
- `WorldScreen.on_enter` (method) `game/screens/command/world.py:85` `def on_enter(self)`
- `WorldScreen.on_new_game` (method) `game/screens/command/world.py:90` `def on_new_game(self)`
- `WorldScreen.select` (method) `game/screens/command/world.py:96` `def select(self, key)`
- `WorldScreen.zoom_at` (method) `game/screens/command/world.py:129` `def zoom_at(self, factor, anchor)`
- `WorldScreen.pan_by` (method) `game/screens/command/world.py:140` `def pan_by(self, dx, dy)`
- `WorldScreen.reset_view` (method) `game/screens/command/world.py:146` `def reset_view(self)`
- `WorldScreen.handle_event` (method) `game/screens/command/world.py:197` `def handle_event(self, event)`
- `WorldScreen.update` (method) `game/screens/command/world.py:210` `def update(self, dt)`
- `WorldScreen.draw` (method) `game/screens/command/world.py:690` `def draw(self, surface)`

## game/screens/core/base.py
Depends on: `game/config.py`
Imported by: `game/screens/command/magic.py`, `game/screens/command/military/__init__.py`, `game/screens/command/strategy.py`, `game/screens/command/world.py`, `game/screens/core/main_menu.py`, `game/screens/core/map_screen/__init__.py`, `game/screens/core/saves.py`, `game/screens/narrative/demography.py`, `game/screens/narrative/story.py`, `game/screens/politics/council.py`, `game/screens/politics/decisions.py`, `game/screens/politics/diplomacy.py`, `game/screens/politics/laws/__init__.py`, `game/screens/politics/nations.py`, `game/screens/politics/support/screen.py`, `game/screens/realm/army.py`, `game/screens/realm/economy.py`, `game/screens/realm/institutions.py`, `game/screens/realm/projects/__init__.py`
- `Screen.__init__` (method) `game/screens/core/base.py:17` `def __init__(self, app)`
- `Screen.state` (method) `game/screens/core/base.py:24` `def state(self)` -- Текущее состояние партии или ``None`` до её старта.
- `Screen.content_rect` (method) `game/screens/core/base.py:29` `def content_rect(self)`
- `Screen.on_enter` (method) `game/screens/core/base.py:36` `def on_enter(self)`
- `Screen.on_new_game` (method) `game/screens/core/base.py:39` `def on_new_game(self)`
- `Screen.handle_event` (method) `game/screens/core/base.py:42` `def handle_event(self, event)`
- `Screen.update` (method) `game/screens/core/base.py:45` `def update(self, dt)`
- `Screen.draw` (method) `game/screens/core/base.py:48` `def draw(self, surface)`
- `Screen.notify` (method) `game/screens/core/base.py:53` `def notify(self, message)`
- `Screen.current_notice` (method) `game/screens/core/base.py:60` `def current_notice(self)` -- Активное сообщение и его цвет или ``None`` после таймаута.
- `Screen.handle_buttons` (method) `game/screens/core/base.py:69` `def handle_buttons(self, event, buttons)` -- Передаёт событие кнопкам; ``True`` — если одна из них сработала.
- `Screen.draw_buttons` (method) `game/screens/core/base.py:77` `def draw_buttons(self, surface, buttons)`

## game/screens/core/main_menu.py
Depends on: `game/config.py`, `game/presentation/__init__.py`, `game/screens/core/base.py`, `game/world/nations.py`
Imported by: `game/presentation/app.py`
- `MainMenuScreen.__init__` (method) `game/screens/core/main_menu.py:19` `def __init__(self, app)`
- `MainMenuScreen.on_enter` (method) `game/screens/core/main_menu.py:58` `def on_enter(self)`
- `MainMenuScreen.update` (method) `game/screens/core/main_menu.py:75` `def update(self, dt)`
- `MainMenuScreen.handle_event` (method) `game/screens/core/main_menu.py:78` `def handle_event(self, event)`
- `MainMenuScreen.draw` (method) `game/screens/core/main_menu.py:197` `def draw(self, surface)`

## game/screens/core/map_screen/base.py
Depends on: `game/campaign/state/__init__.py`, `game/config.py`, `game/mapping/__init__.py`, `game/mapping/map_labels.py`, `game/presentation/__init__.py`, `game/world/__init__.py`, `game/world/mapdata.py`, `game/world/nations.py`, `game/world/settlements.py`
Imported by: `game/screens/core/map_screen/__init__.py`, `game/screens/core/map_screen/map_view.py`, `game/screens/core/map_screen/side.py`
- `MapScreenBase.__init__` (method) `game/screens/core/map_screen/base.py:73` `def __init__(self, app)`
- `MapScreenBase.visible_settlements` (method) `game/screens/core/map_screen/base.py:168` `def visible_settlements(self)` -- Населённые пункты, попадающие в текущий уровень LOD.
- `MapScreenBase.visible_provinces` (method) `game/screens/core/map_screen/base.py:193` `def visible_provinces(self)`
- `MapScreenBase.zoom_at` (method) `game/screens/core/map_screen/base.py:198` `def zoom_at(self, factor, anchor)`
- `MapScreenBase.pan_by` (method) `game/screens/core/map_screen/base.py:209` `def pan_by(self, dx, dy)`
- `MapScreenBase.reset_view` (method) `game/screens/core/map_screen/base.py:215` `def reset_view(self)`
- `MapScreenBase.handle_event` (method) `game/screens/core/map_screen/base.py:278` `def handle_event(self, event)`
- `MapScreenBase.on_enter` (method) `game/screens/core/map_screen/base.py:296` `def on_enter(self)`
- `MapScreenBase.on_new_game` (method) `game/screens/core/map_screen/base.py:299` `def on_new_game(self)`
- `MapScreenBase.update` (method) `game/screens/core/map_screen/base.py:324` `def update(self, dt)`

## game/screens/core/map_screen/side.py
Depends on: `game/campaign/state/__init__.py`, `game/config.py`, `game/presentation/__init__.py`, `game/screens/core/map_screen/base.py`, `game/world/nations.py`
Imported by: `game/screens/core/map_screen/__init__.py`
- `MapScreenSideMixin.draw` (method) `game/screens/core/map_screen/side.py:277` `def draw(self, surface)`

## game/screens/core/saves.py
Depends on: `game/campaign/saves.py`, `game/config.py`, `game/core/storage.py`, `game/presentation/__init__.py`, `game/screens/core/base.py`
Imported by: `game/presentation/app.py`
- `SavesScreen.__init__` (method) `game/screens/core/saves.py:29` `def __init__(self, app)`
- `SavesScreen.show_chrome` (method) `game/screens/core/saves.py:43` `def show_chrome(self)`
- `SavesScreen.refresh` (method) `game/screens/core/saves.py:50` `def refresh(self)`
- `SavesScreen.on_enter` (method) `game/screens/core/saves.py:60` `def on_enter(self)`
- `SavesScreen.on_new_game` (method) `game/screens/core/saves.py:63` `def on_new_game(self)`
- `SavesScreen.handle_event` (method) `game/screens/core/saves.py:93` `def handle_event(self, event)`
- `SavesScreen.update` (method) `game/screens/core/saves.py:136` `def update(self, dt)`
- `SavesScreen.draw` (method) `game/screens/core/saves.py:245` `def draw(self, surface)`

## game/screens/narrative/demography.py
Depends on: `game/army/__init__.py`, `game/config.py`, `game/core/content.py`, `game/presentation/__init__.py`, `game/screens/core/base.py`, `game/society/__init__.py`
Imported by: `game/presentation/app.py`
- `DemographyScreen.__init__` (method) `game/screens/narrative/demography.py:36` `def __init__(self, app)`
- `DemographyScreen.on_enter` (method) `game/screens/narrative/demography.py:56` `def on_enter(self)`
- `DemographyScreen.on_new_game` (method) `game/screens/narrative/demography.py:61` `def on_new_game(self)`
- `DemographyScreen.update` (method) `game/screens/narrative/demography.py:67` `def update(self, dt)`
- `DemographyScreen.close` (method) `game/screens/narrative/demography.py:72` `def close(self)`
- `DemographyScreen.handle_escape` (method) `game/screens/narrative/demography.py:82` `def handle_escape(self)` -- ESC закрывает статистику и возвращает на предыдущий экран.
- `DemographyScreen.handle_event` (method) `game/screens/narrative/demography.py:88` `def handle_event(self, event)`
- `DemographyScreen.draw` (method) `game/screens/narrative/demography.py:167` `def draw(self, surface)`

## game/screens/narrative/story.py
Depends on: `game/campaign/story.py`, `game/config.py`, `game/presentation/__init__.py`, `game/screens/core/base.py`, `game/world/nations.py`
Imported by: `game/presentation/app.py`
- `StoryScreen.__init__` (method) `game/screens/narrative/story.py:36` `def __init__(self, app)`
- `StoryScreen.start` (method) `game/screens/narrative/story.py:69` `def start(self, slides, on_complete)`
- `StoryScreen.finish` (method) `game/screens/narrative/story.py:106` `def finish(self)` -- Завершает показ и однократно вызывает ``on_complete``.
- `StoryScreen.handle_escape` (method) `game/screens/narrative/story.py:118` `def handle_escape(self)` -- Escape на слайдах означает «пропустить», а не паузу.
- `StoryScreen.handle_event` (method) `game/screens/narrative/story.py:124` `def handle_event(self, event)`
- `StoryScreen.update` (method) `game/screens/narrative/story.py:134` `def update(self, dt)`
- `StoryScreen.draw` (method) `game/screens/narrative/story.py:436` `def draw(self, surface)`

## game/screens/politics/council.py
Depends on: `game/agents/fsm.py`, `game/config.py`, `game/core/content.py`, `game/presentation/__init__.py`, `game/screens/core/base.py`, `game/world/nations.py`
Imported by: `game/presentation/app.py`
- `CouncilScreen.__init__` (method) `game/screens/politics/council.py:28` `def __init__(self, app)`
- `CouncilScreen.on_new_game` (method) `game/screens/politics/council.py:100` `def on_new_game(self)`
- `CouncilScreen.handle_event` (method) `game/screens/politics/council.py:149` `def handle_event(self, event)`
- `CouncilScreen.update` (method) `game/screens/politics/council.py:197` `def update(self, dt)`
- `CouncilScreen.draw` (method) `game/screens/politics/council.py:711` `def draw(self, surface)`

## game/screens/politics/decisions.py
Depends on: `game/config.py`, `game/politics/decisions.py`, `game/presentation/__init__.py`, `game/screens/core/base.py`
Imported by: `game/presentation/app.py`
- `DecisionsScreen.__init__` (method) `game/screens/politics/decisions.py:28` `def __init__(self, app)`
- `DecisionsScreen.on_enter` (method) `game/screens/politics/decisions.py:61` `def on_enter(self)`
- `DecisionsScreen.on_new_game` (method) `game/screens/politics/decisions.py:65` `def on_new_game(self)`
- `DecisionsScreen.handle_event` (method) `game/screens/politics/decisions.py:112` `def handle_event(self, event)`
- `DecisionsScreen.update` (method) `game/screens/politics/decisions.py:147` `def update(self, dt)`
- `DecisionsScreen.draw` (method) `game/screens/politics/decisions.py:272` `def draw(self, surface)`

## game/screens/politics/diplomacy.py
Depends on: `game/agents/diplomacy.py`, `game/config.py`, `game/presentation/__init__.py`, `game/screens/core/base.py`, `game/world/nations.py`
Imported by: `game/presentation/app.py`
- `DiplomacyScreen.__init__` (method) `game/screens/politics/diplomacy.py:25` `def __init__(self, app)`
- `DiplomacyScreen.select` (method) `game/screens/politics/diplomacy.py:49` `def select(self, key)`
- `DiplomacyScreen.on_enter` (method) `game/screens/politics/diplomacy.py:57` `def on_enter(self)`
- `DiplomacyScreen.on_new_game` (method) `game/screens/politics/diplomacy.py:62` `def on_new_game(self)`
- `DiplomacyScreen.handle_event` (method) `game/screens/politics/diplomacy.py:156` `def handle_event(self, event)`
- `DiplomacyScreen.update` (method) `game/screens/politics/diplomacy.py:190` `def update(self, dt)`
- `DiplomacyScreen.draw` (method) `game/screens/politics/diplomacy.py:627` `def draw(self, surface)`

## game/screens/politics/laws/base.py
Depends on: `game/config.py`, `game/core/content.py`, `game/politics/laws/__init__.py`, `game/presentation/__init__.py`
Imported by: `game/screens/politics/laws/__init__.py`, `game/screens/politics/laws/draw.py`, `game/screens/politics/laws/events.py`
- `LawsScreenBase.__init__` (method) `game/screens/politics/laws/base.py:62` `def __init__(self, app)`
- `LawsScreenBase.select_section` (method) `game/screens/politics/laws/base.py:216` `def select_section(self, key)`
- `LawsScreenBase.select_mode` (method) `game/screens/politics/laws/base.py:227` `def select_mode(self, mode)`

## game/screens/politics/laws/draw.py
Depends on: `game/config.py`, `game/core/content.py`, `game/politics/laws/__init__.py`, `game/presentation/__init__.py`, `game/screens/politics/laws/base.py`
Imported by: `game/screens/politics/laws/__init__.py`
- `LawsScreenDraw.draw` (method) `game/screens/politics/laws/draw.py:330` `def draw(self, surface)`

## game/screens/politics/laws/events.py
Depends on: `game/screens/politics/laws/base.py`
Imported by: `game/screens/politics/laws/__init__.py`
- `LawsScreenEvents.handle_event` (method) `game/screens/politics/laws/events.py:34` `def handle_event(self, event)`
- `LawsScreenEvents.on_enter` (method) `game/screens/politics/laws/events.py:70` `def on_enter(self)`
- `LawsScreenEvents.on_new_game` (method) `game/screens/politics/laws/events.py:78` `def on_new_game(self)`
- `LawsScreenEvents.update` (method) `game/screens/politics/laws/events.py:88` `def update(self, dt)`

## game/screens/politics/nations.py
Depends on: `game/agents/diplomacy.py`, `game/config.py`, `game/presentation/__init__.py`, `game/screens/core/base.py`, `game/world/nations.py`
Imported by: `game/presentation/app.py`
- `NationsScreen.__init__` (method) `game/screens/politics/nations.py:21` `def __init__(self, app)`
- `NationsScreen.on_enter` (method) `game/screens/politics/nations.py:53` `def on_enter(self)`
- `NationsScreen.on_new_game` (method) `game/screens/politics/nations.py:56` `def on_new_game(self)`
- `NationsScreen.handle_event` (method) `game/screens/politics/nations.py:60` `def handle_event(self, event)`
- `NationsScreen.draw` (method) `game/screens/politics/nations.py:267` `def draw(self, surface)`

## game/screens/politics/support/screen.py
Depends on: `game/config.py`, `game/core/content.py`, `game/politics/__init__.py`, `game/presentation/__init__.py`, `game/screens/core/base.py`
Imported by: `game/screens/politics/support/__init__.py`, `tests/test_politics_overview_ui.py`, `tests/test_politics_support_ui.py`
- `PoliticsScreen.__init__` (method) `game/screens/politics/support/screen.py:85` `def __init__(self, app)`
- `PoliticsScreen.select_tab` (method) `game/screens/politics/support/screen.py:138` `def select_tab(self, key)`
- `PoliticsScreen.on_enter` (method) `game/screens/politics/support/screen.py:394` `def on_enter(self)`
- `PoliticsScreen.on_new_game` (method) `game/screens/politics/support/screen.py:398` `def on_new_game(self)`
- `PoliticsScreen.handle_event` (method) `game/screens/politics/support/screen.py:440` `def handle_event(self, event)`
- `PoliticsScreen.update` (method) `game/screens/politics/support/screen.py:444` `def update(self, dt)`
- `PoliticsScreen.draw` (method) `game/screens/politics/support/screen.py:865` `def draw(self, surface)`

## game/screens/realm/army.py
Depends on: `game/campaign/state/__init__.py`, `game/config.py`, `game/core/content.py`, `game/presentation/__init__.py`, `game/screens/core/base.py`, `game/world/__init__.py`, `game/world/nations.py`
Imported by: `game/presentation/app.py`, `tests/test_army_screen.py`
- `ArmyScreen.__init__` (method) `game/screens/realm/army.py:53` `def __init__(self, app)`
- `ArmyScreen.recruit_quantity` (method) `game/screens/realm/army.py:296` `def recruit_quantity(self)` -- Текущее количество найма в пределах правил JSON.
- `ArmyScreen.set_recruit_quantity` (method) `game/screens/realm/army.py:308` `def set_recruit_quantity(self, count)`
- `ArmyScreen.captures_text` (method) `game/screens/realm/army.py:366` `def captures_text(self)`
- `ArmyScreen.handle_escape` (method) `game/screens/realm/army.py:371` `def handle_escape(self)` -- Снимает фокус с поля количества; иначе ESC открывает паузу.
- `ArmyScreen.handle_event` (method) `game/screens/realm/army.py:395` `def handle_event(self, event)`
- `ArmyScreen.on_enter` (method) `game/screens/realm/army.py:426` `def on_enter(self)`
- `ArmyScreen.on_new_game` (method) `game/screens/realm/army.py:431` `def on_new_game(self)`
- `ArmyScreen.update` (method) `game/screens/realm/army.py:439` `def update(self, dt)`
- `ArmyScreen.draw` (method) `game/screens/realm/army.py:998` `def draw(self, surface)`

## game/screens/realm/economy.py
Depends on: `game/config.py`, `game/presentation/__init__.py`, `game/screens/core/base.py`, `game/world/__init__.py`
Imported by: `game/presentation/app.py`
- `EconomyScreen.__init__` (method) `game/screens/realm/economy.py:18` `def __init__(self, app)`
- `EconomyScreen.on_enter` (method) `game/screens/realm/economy.py:114` `def on_enter(self)`
- `EconomyScreen.on_new_game` (method) `game/screens/realm/economy.py:117` `def on_new_game(self)`
- `EconomyScreen.handle_event` (method) `game/screens/realm/economy.py:124` `def handle_event(self, event)`
- `EconomyScreen.update` (method) `game/screens/realm/economy.py:136` `def update(self, dt)`
- `EconomyScreen.draw` (method) `game/screens/realm/economy.py:509` `def draw(self, surface)`


Next: [API_p3.md](API_p3.md)
