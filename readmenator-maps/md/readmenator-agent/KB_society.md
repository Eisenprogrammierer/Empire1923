# Subsystem: society

## game/society/__init__.py
- Layer: utility
- Language: py
- Imported by: `game/army/military/models.py`, `game/army/military/runtime.py`, `game/politics/factions/state.py`, `game/politics/institutions.py`, `game/screens/command/military/base.py`, `game/screens/command/military/draw.py`, `game/screens/command/military/events.py`, `game/screens/narrative/demography.py`, `tests/test_politics_enactment.py`

## game/society/demography.py
- Doc: Примитивная демография Империи: пол, возраст, ум, сила, учёба и спорт.  Публичный фасад пакета...
- Layer: utility
- Language: py
- Symbols:
  - `affects_demography` (function, line 75) `def affects_demography(rules)`
- Depends on: `game/society/demography_catalog.py`, `game/society/demography_core.py`, `game/society/demography_profile.py`
- Imported by: `game/campaign/state/actions.py`, `game/campaign/state/base.py`, `game/campaign/state/serialization.py`

## game/society/demography_catalog.py
- Doc: Примитивная демография Империи: пол, возраст, ум, сила, учёба и спорт.  Все пороги, доли...
- Layer: utility
- Language: py
- Symbols:
  - `AgeGroupRules` (class, line 68) `class AgeGroupRules`
  - `SexRules` (class, line 82) `class SexRules`
  - `GaussianRules` (class, line 92) `class GaussianRules`
  - `QualityRules` (class, line 101) `class QualityRules`
  - `DemographicRules` (class, line 112) `class DemographicRules`
  - `EducationRules` (class, line 130) `class EducationRules`
  - `LiteracyRules` (class, line 153) `class LiteracyRules`
  - `ServiceRules` (class, line 164) `class ServiceRules`
  - `CompositionRules` (class, line 175) `class CompositionRules`
  - `DemographyCatalog` (class, line 188) `class DemographyCatalog`
  - `_parse_distribution` (function, line 205) `def _parse_distribution(values, order, where)`
  - `_parse_quality` (function, line 223) `def _parse_quality(raw, where)`
  - `_parse_literacy` (function, line 273) `def _parse_literacy(raw, where)`
  - `_parse_config` (function, line 329) `def _parse_config(data)`
  - `_presets` (function, line 607) `def _presets(raw, order, where)`
- Depends on: `game/core/content.py`, `game/core/validation.py`
- Imported by: `game/society/demography.py`, `game/society/demography_core.py`, `game/society/demography_profile.py`

## game/society/demography_core.py
- Doc: Состояние демографии и демографические расчёты Империи.  Выделено из...
- Layer: utility
- Language: py
- Symbols:
  - `DemographyState` (class, line 27) `class DemographyState`
  - `_allocate` (function, line 279) `def _allocate(total, keys, weights)`
  - `_normal_cdf` (function, line 304) `def _normal_cdf(value, mean, sigma)`
  - `gaussian_probabilities` (function, line 310) `def gaussian_probabilities(rules)`
  - `_quality_counts` (function, line 329) `def _quality_counts(rules, total)`
  - `_funding_level` (function, line 335) `def _funding_level(state, key)`
  - `_political_rule` (function, line 344) `def _political_rule(state, key)`
  - `_strength_weights` (function, line 351) `def _strength_weights(state)`
  - `_strength_counts` (function, line 372) `def _strength_counts(state, total)`
  - `_eligible_for_service_age` (function, line 378) `def _eligible_for_service_age(demo, age)`
  - `_refresh_service_stats` (function, line 402) `def _refresh_service_stats(state, demo)`
  - `average_development` (function, line 436) `def average_development(state)`
  - `_development_excess` (function, line 453) `def _development_excess(state)`
  - `literacy_value` (function, line 460) `def literacy_value(state)`
  - `literacy_progress` (function, line 477) `def literacy_progress(state)`
  - `literacy_weights` (function, line 487) `def literacy_weights(state)`
  - `literacy_counts` (function, line 498) `def literacy_counts(state, total)`
  - `rates_for` (function, line 506) `def rates_for(state)`
  - `_manpower_growth_multiplier` (function, line 536) `def _manpower_growth_multiplier(state)`
  - `_education_metrics` (function, line 543) `def _education_metrics(state, sex_age)`
  - `_apply_education` (function, line 587) `def _apply_education(state, demo)`
  - `initial_state` (function, line 613) `def initial_state(state)`
  - `_projected_movement` (function, line 643) `def _projected_movement(total, birth_rate, death_rate, growth_multiplier)`
  - `_sync_movement` (function, line 664) `def _sync_movement(demo, total, birth_rate, death_rate, growth_multiplier)`
  - `_sync_population` (function, line 683) `def _sync_population(demo, total)`
  - `ensure` (function, line 728) `def ensure(state)`
  - `_safe_non_negative` (function, line 787) `def _safe_non_negative(value)`
  - `refresh_population` (function, line 793) `def refresh_population(state)`
  - `_apply_manpower_delta` (function, line 809) `def _apply_manpower_delta(state, delta)`
  - `tick` (function, line 839) `def tick(state)`
  - `age_totals_after` (function, line 933) `def age_totals_after(demo, age)`
  - `_remove_age` (function, line 941) `def _remove_age(amount, age, demo)`
  - `format_value` (function, line 965) `def format_value(value, template)`
  - `format_percent` (function, line 972) `def format_percent(ratio, template)`
  - `format_per_1000` (function, line 980) `def format_per_1000(rate, template)`
  - `format_signed` (function, line 988) `def format_signed(value, formats)`
  - `total` (method, line 53) `def total(self)`
  - `to_dict` (method, line 60) `def to_dict(self)`
  - `from_dict` (method, line 106) `def from_dict(cls, raw, total)`
- Depends on: `game/army/military/catalog.py`, `game/campaign/state/__init__.py`, `game/core/content.py`, `game/core/validation.py`, `game/politics/projects/__init__.py`, `game/society/demography_catalog.py`
- Imported by: `game/society/demography.py`, `game/society/demography_profile.py`

## game/society/demography_profile.py
- Doc: Контекст, сводка и половозрастной профиль демографии Империи.  Выделено из...
- Layer: utility
- Language: py
- Symbols:
  - `build_context` (function, line 36) `def build_context(state)`
  - `summary` (function, line 136) `def summary(state)`
  - `default_shares` (function, line 179) `def default_shares(kind)`
  - `shares_order` (function, line 189) `def shares_order(kind)`
  - `normalize_shares` (function, line 196) `def normalize_shares(raw, kind)`
  - `cycle_preset` (function, line 223) `def cycle_preset(current, kind)`
  - `quota_counts` (function, line 243) `def quota_counts(total, shares, kind)`
  - `sample_profile` (function, line 250) `def sample_profile(state)`
  - `_weighted_pick` (function, line 327) `def _weighted_pick(keys, weights, index)`
  - `quality_multiplier` (function, line 357) `def quality_multiplier(kind, key)`
  - `validate_state_data` (function, line 364) `def validate_state_data(raw, total)`
  - `initial_state_from_total` (function, line 370) `def initial_state_from_total(total)`
  - `_Metrics` (class, line 373) `class _Metrics`
  - `_Holder` (class, line 381) `class _Holder`
  - `__init__` (method, line 374) `def __init__(self, value)`
  - `total_manpower` (method, line 378) `def total_manpower(self)`
  - `__init__` (method, line 382) `def __init__(self, value)`
- Depends on: `game/army/__init__.py`, `game/campaign/state/__init__.py`, `game/core/content.py`, `game/society/demography_catalog.py`, `game/society/demography_core.py`
- Imported by: `game/society/demography.py`
