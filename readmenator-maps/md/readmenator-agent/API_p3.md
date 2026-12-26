# API (page 3 of 3)
Previous: [API_p2.md](API_p2.md)

## game/screens/realm/institutions.py
Depends on: `game/config.py`, `game/core/content.py`, `game/politics/decisions.py`, `game/politics/institutions.py`, `game/presentation/__init__.py`, `game/screens/core/base.py`, `game/screens/realm/court.py`
Imported by: `game/presentation/app.py`
- `InstitutionsScreen.__init__` (method) `game/screens/realm/institutions.py:42` `def __init__(self, app)`
- `InstitutionsScreen.captures_text` (method) `game/screens/realm/institutions.py:178` `def captures_text(self)`
- `InstitutionsScreen.handle_escape` (method) `game/screens/realm/institutions.py:183` `def handle_escape(self)` -- Снимает фокус с поля шага; иначе ESC открывает паузу.
- `InstitutionsScreen.select_tab` (method) `game/screens/realm/institutions.py:193` `def select_tab(self, key)`
- `InstitutionsScreen.funding_step` (method) `game/screens/realm/institutions.py:204` `def funding_step(self)` -- Шаг финансирования из поля ввода в пределах правил JSON.
- `InstitutionsScreen.set_funding_step` (method) `game/screens/realm/institutions.py:214` `def set_funding_step(self, step)`
- `InstitutionsScreen.on_enter` (method) `game/screens/realm/institutions.py:400` `def on_enter(self)`
- `InstitutionsScreen.on_new_game` (method) `game/screens/realm/institutions.py:409` `def on_new_game(self)`
- `InstitutionsScreen.handle_event` (method) `game/screens/realm/institutions.py:514` `def handle_event(self, event)`
- `InstitutionsScreen.update` (method) `game/screens/realm/institutions.py:562` `def update(self, dt)`
- `InstitutionsScreen.draw` (method) `game/screens/realm/institutions.py:943` `def draw(self, surface)`

## game/screens/realm/projects/base.py
Depends on: `game/campaign/state/__init__.py`, `game/core/content.py`, `game/politics/__init__.py`, `game/politics/projects/__init__.py`, `game/presentation/__init__.py`, `game/world/__init__.py`
Imported by: `game/screens/realm/projects/__init__.py`, `game/screens/realm/projects/draw.py`, `game/screens/realm/projects/events.py`
- `ProjectsScreenBase.__init__` (method) `game/screens/realm/projects/base.py:51` `def __init__(self, app)`
- `ProjectsScreenBase.recruit_quantity` (method) `game/screens/realm/projects/base.py:172` `def recruit_quantity(self)` -- Текущее количество найма в пределах правил JSON.
- `ProjectsScreenBase.set_recruit_quantity` (method) `game/screens/realm/projects/base.py:184` `def set_recruit_quantity(self, count)`
- `ProjectsScreenBase.captures_text` (method) `game/screens/realm/projects/base.py:241` `def captures_text(self)`
- `ProjectsScreenBase.handle_escape` (method) `game/screens/realm/projects/base.py:246` `def handle_escape(self)` -- Снимает фокус с поля количества; иначе ESC открывает паузу.
- `ProjectsScreenBase.select_tab` (method) `game/screens/realm/projects/base.py:361` `def select_tab(self, key)`
- `ProjectsScreenBase.on_enter` (method) `game/screens/realm/projects/base.py:428` `def on_enter(self)`
- `ProjectsScreenBase.on_new_game` (method) `game/screens/realm/projects/base.py:438` `def on_new_game(self)`

## game/screens/realm/projects/draw.py
Depends on: `game/campaign/state/__init__.py`, `game/config.py`, `game/core/content.py`, `game/politics/__init__.py`, `game/politics/projects/__init__.py`, `game/presentation/__init__.py`, `game/screens/realm/projects/base.py`
Imported by: `game/screens/realm/projects/__init__.py`
- `ProjectsScreenDraw.draw` (method) `game/screens/realm/projects/draw.py:594` `def draw(self, surface)`

## game/screens/realm/projects/events.py
Depends on: `game/core/content.py`, `game/politics/__init__.py`, `game/politics/projects/__init__.py`, `game/screens/realm/projects/base.py`
Imported by: `game/screens/realm/projects/__init__.py`
- `ProjectsScreenEvents.handle_event` (method) `game/screens/realm/projects/events.py:21` `def handle_event(self, event)`
- `ProjectsScreenEvents.update` (method) `game/screens/realm/projects/events.py:81` `def update(self, dt)`

## game/society/demography.py
Depends on: `game/society/demography_catalog.py`, `game/society/demography_core.py`, `game/society/demography_profile.py`
Imported by: `game/campaign/state/actions.py`, `game/campaign/state/base.py`, `game/campaign/state/serialization.py`
- `affects_demography` (function) `game/society/demography.py:75` `def affects_demography(rules)`

## game/society/demography_core.py
Depends on: `game/army/military/catalog.py`, `game/campaign/state/__init__.py`, `game/core/content.py`, `game/core/validation.py`, `game/politics/projects/__init__.py`, `game/society/demography_catalog.py`
Imported by: `game/society/demography.py`, `game/society/demography_profile.py`
- `DemographyState.total` (method) `game/society/demography_core.py:53` `def total(self)`
- `DemographyState.to_dict` (method) `game/society/demography_core.py:60` `def to_dict(self)`
- `DemographyState.from_dict` (method) `game/society/demography_core.py:106` `def from_dict(cls, raw, total)`
- `gaussian_probabilities` (function) `game/society/demography_core.py:310` `def gaussian_probabilities(rules)`
- `average_development` (function) `game/society/demography_core.py:436` `def average_development(state)`
- `literacy_value` (function) `game/society/demography_core.py:460` `def literacy_value(state)`
- `literacy_progress` (function) `game/society/demography_core.py:477` `def literacy_progress(state)` -- Прогресс грамотности 0..1 относительно базы и максимума из JSON.
- `literacy_weights` (function) `game/society/demography_core.py:487` `def literacy_weights(state)`
- `literacy_counts` (function) `game/society/demography_core.py:498` `def literacy_counts(state, total)`
- `rates_for` (function) `game/society/demography_core.py:506` `def rates_for(state)`
- `initial_state` (function) `game/society/demography_core.py:613` `def initial_state(state)`
- `ensure` (function) `game/society/demography_core.py:728` `def ensure(state)`
- `refresh_population` (function) `game/society/demography_core.py:793` `def refresh_population(state)`
- `tick` (function) `game/society/demography_core.py:839` `def tick(state)`
- `age_totals_after` (function) `game/society/demography_core.py:933` `def age_totals_after(demo, age)`
- `format_value` (function) `game/society/demography_core.py:965` `def format_value(value, template)`
- `format_percent` (function) `game/society/demography_core.py:972` `def format_percent(ratio, template)`
- `format_per_1000` (function) `game/society/demography_core.py:980` `def format_per_1000(rate, template)`
- `format_signed` (function) `game/society/demography_core.py:988` `def format_signed(value, formats)`

## game/society/demography_profile.py
Depends on: `game/army/__init__.py`, `game/campaign/state/__init__.py`, `game/core/content.py`, `game/society/demography_catalog.py`, `game/society/demography_core.py`
Imported by: `game/society/demography.py`
- `build_context` (function) `game/society/demography_profile.py:36` `def build_context(state)`
- `summary` (function) `game/society/demography_profile.py:136` `def summary(state)`
- `default_shares` (function) `game/society/demography_profile.py:179` `def default_shares(kind)` -- Начальные доли пола или возраста из первого пресета JSON.
- `shares_order` (function) `game/society/demography_profile.py:189` `def shares_order(kind)`
- `normalize_shares` (function) `game/society/demography_profile.py:196` `def normalize_shares(raw, kind)`
- `cycle_preset` (function) `game/society/demography_profile.py:223` `def cycle_preset(current, kind)`
- `quota_counts` (function) `game/society/demography_profile.py:243` `def quota_counts(total, shares, kind)`
- `sample_profile` (function) `game/society/demography_profile.py:250` `def sample_profile(state)`
- `quality_multiplier` (function) `game/society/demography_profile.py:357` `def quality_multiplier(kind, key)`
- `validate_state_data` (function) `game/society/demography_profile.py:364` `def validate_state_data(raw, total)`
- `initial_state_from_total` (function) `game/society/demography_profile.py:370` `def initial_state_from_total(total)`
- `_Metrics.__init__` (method) `game/society/demography_profile.py:374` `def __init__(self, value)`
- `_Metrics.total_manpower` (method) `game/society/demography_profile.py:378` `def total_manpower(self)`
- `_Holder.__init__` (method) `game/society/demography_profile.py:382` `def __init__(self, value)`

## game/world/nations.py
Depends on: `game/core/content.py`, `game/core/validation.py`
Imported by: `game/agents/ai.py`, `game/agents/diplomacy.py`, `game/agents/fsm.py`, `game/campaign/spells.py`, `game/campaign/state/__init__.py`, `game/campaign/state/actions.py`, `game/campaign/state/base.py`, `game/campaign/state/models.py`, `game/campaign/state/serialization.py`, `game/campaign/story.py`, `game/mapping/audit.py`, `game/politics/institutions.py`, `game/politics/projects/operations.py`, `game/politics/strategy.py`, `game/screens/command/magic.py`, `game/screens/command/strategy.py`, `game/screens/command/world.py`, `game/screens/core/main_menu.py`, `game/screens/core/map_screen/base.py`, `game/screens/core/map_screen/map_view.py`, `game/screens/core/map_screen/side.py`, `game/screens/narrative/story.py`, `game/screens/politics/council.py`, `game/screens/politics/diplomacy.py`, `game/screens/politics/nations.py`, `game/screens/realm/army.py`, `game/world/settlements.py`
- `Ruler.display` (method) `game/world/nations.py:33` `def display(self)`
- `Nation.is_player` (method) `game/world/nations.py:70` `def is_player(self)`
- `normalize_owner` (function) `game/world/nations.py:247` `def normalize_owner(owner)`
- `nation_for` (function) `game/world/nations.py:253` `def nation_for(key)` -- Держава по ключу или ``None``.
- `nation_name` (function) `game/world/nations.py:259` `def nation_name(key)`
- `nation_color` (function) `game/world/nations.py:266` `def nation_color(key)`
- `relation_label` (function) `game/world/nations.py:273` `def relation_label(value)`

## game/world/rules.py
Depends on: `game/core/content.py`, `game/core/validation.py`
Imported by: `game/politics/projects/catalog.py`, `game/politics/projects/operations.py`, `game/world/settlements.py`
- `value` (function) `game/world/rules.py:129` `def value(section, key, path)`
- `date_label_for_turn` (function) `game/world/rules.py:420` `def date_label_for_turn(turn)`

## game/world/settlements.py
Depends on: `game/campaign/state/__init__.py`, `game/core/content.py`, `game/core/validation.py`, `game/world/mapdata.py`, `game/world/nations.py`, `game/world/rules.py`
Imported by: `game/mapping/audit.py`, `game/mapping/map_labels.py`, `game/screens/core/map_screen/base.py`, `game/screens/core/map_screen/map_view.py`, `tests/test_map_features.py`
- `Settlement.tier_rank` (method) `game/world/settlements.py:32` `def tier_rank(self)`
- `build_settlements` (function) `game/world/settlements.py:116` `def build_settlements(provinces)` -- Собирает центры провинций и дополнительные поселения для LOD-карты.

## main.py
Depends on: `game/app.py`
- `main` (function) `main.py:10` `def main()` -- Запускает приложение и корректно обрабатывает Ctrl+C.

