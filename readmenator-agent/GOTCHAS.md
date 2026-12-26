# Gotchas

## God Nodes (high connectivity)

These files have the most connections. Changes here have high blast radius.

- `game/core/content.py` (score: 108.20, imported by 53 files)
- `game/campaign/state/__init__.py` (score: 84.10, imported by 34 files)
- `game/presentation/__init__.py` (score: 70.00, imported by 35 files)
- `game/config.py` (score: 64.00, imported by 30 files)
- `game/world/nations.py` (score: 59.30, imported by 27 files)
- `game/core/validation.py` (score: 54.90, imported by 27 files)
- `game/presentation/app.py` (score: 53.80)
- `game/politics/actions.py` (score: 51.00, imported by 19 files)
- `game/__init__.py` (score: 44.80, imported by 22 files)
- `game/army/units.py` (score: 42.30, imported by 19 files)

## Blast Radius (change impact)

Editing these files can break the listed number of dependents. Run their tests after any change.

- `game/politics/laws/consequences.py` -- 1 direct, 70 total dependents
- `game/politics/laws/catalog.py` -- 3 direct, 69 total dependents
- `game/politics/laws/effects.py` -- 1 direct, 67 total dependents
- `game/politics/laws/state.py` -- 1 direct, 67 total dependents
- `game/politics/laws/__init__.py` -- 10 direct, 66 total dependents
- `game/agents/fsm.py` -- 5 direct, 63 total dependents
- `game/world/nations.py` -- 27 direct, 60 total dependents
- `game/agents/diplomacy.py` -- 4 direct, 58 total dependents
- `game/society/demography_catalog.py` -- 3 direct, 57 total dependents
- `game/agents/ai.py` -- 3 direct, 56 total dependents

## Hotspots (complexity + centrality)

- `game/presentation/app.py` -- complexity: 0.5, centrality: 0.9, combined: 0.7
- `game/core/content.py` -- complexity: 0.3, centrality: 1.0, combined: 0.7
- `game/campaign/state/base.py` -- complexity: 1.0, centrality: 0.5, combined: 0.7
- `game/campaign/state/__init__.py` -- complexity: 0.0, centrality: 0.9, combined: 0.5
- `game/army/military/runtime.py` -- complexity: 0.6, centrality: 0.4, combined: 0.5
- `game/politics/actions.py` -- complexity: 0.4, centrality: 0.6, combined: 0.5
- `game/campaign/state/models.py` -- complexity: 0.7, centrality: 0.4, combined: 0.5
- `game/politics/laws/catalog.py` -- complexity: 0.6, centrality: 0.3, combined: 0.4
- `game/__init__.py` -- complexity: 0.1, centrality: 0.6, combined: 0.4
- `game/world/nations.py` -- complexity: 0.2, centrality: 0.6, combined: 0.4

## Dependency Cycles

Circular dependencies. Refactor to break the cycle.

- `game/campaign/state/__init__.py` -> `game/campaign/state/actions.py` -> `game/army/military/__init__.py` -> `game/army/military/operations.py` -> `game/army/military/runtime.py` -> `game/politics/laws/__init__.py` -> `game/politics/laws/catalog.py` -> `game/politics/actions.py` -> `game/agents/fsm.py` -> `game/campaign/state/__init__.py`
- `game/campaign/state/__init__.py` -> `game/campaign/state/actions.py` -> `game/army/military/__init__.py` -> `game/army/military/operations.py` -> `game/army/military/runtime.py` -> `game/politics/laws/__init__.py` -> `game/politics/laws/catalog.py` -> `game/politics/actions.py` -> `game/campaign/state/__init__.py`
- `game/campaign/state/__init__.py` -> `game/campaign/state/actions.py` -> `game/army/military/__init__.py` -> `game/army/military/operations.py` -> `game/army/military/runtime.py` -> `game/politics/projects/__init__.py` -> `game/politics/projects/inflation.py` -> `game/politics/projects/operations.py` -> `game/campaign/state/__init__.py`
- `game/campaign/state/__init__.py` -> `game/campaign/state/actions.py` -> `game/army/military/__init__.py` -> `game/army/military/operations.py` -> `game/army/military/runtime.py` -> `game/politics/projects/__init__.py` -> `game/politics/projects/inflation.py` -> `game/campaign/state/__init__.py`
- `game/campaign/state/__init__.py` -> `game/campaign/state/actions.py` -> `game/army/military/__init__.py` -> `game/army/military/operations.py` -> `game/army/military/runtime.py` -> `game/campaign/state/__init__.py`
- `game/campaign/state/__init__.py` -> `game/campaign/state/actions.py` -> `game/army/military/__init__.py` -> `game/army/military/catalog.py` -> `game/campaign/state/__init__.py`
- `game/campaign/state/__init__.py` -> `game/campaign/state/actions.py` -> `game/army/military/__init__.py` -> `game/army/military/operations.py` -> `game/campaign/state/__init__.py`
- `game/campaign/state/__init__.py` -> `game/campaign/state/actions.py` -> `game/society/demography.py` -> `game/society/demography_core.py` -> `game/campaign/state/__init__.py`
- `game/campaign/state/__init__.py` -> `game/campaign/state/actions.py` -> `game/society/demography.py` -> `game/society/demography_profile.py` -> `game/campaign/state/__init__.py`
- `game/campaign/state/__init__.py` -> `game/campaign/state/actions.py` -> `game/agents/diplomacy.py` -> `game/campaign/state/__init__.py`

## Layer Violations

- `game/screens/core/saves.py` (presentation) -> `game/core/storage.py` (data_access): presentation must not import data_access
- `tests/test_army_screen.py` (testing) -> `game/screens/realm/army.py` (presentation): testing must not import presentation
- `tests/test_laws.py` (testing) -> `game/politics/actions.py` (presentation): testing must not import presentation
- `tests/test_laws.py` (testing) -> `game/screens/politics/laws/__init__.py` (presentation): testing must not import presentation
- `tests/test_politics.py` (testing) -> `game/politics/actions.py` (presentation): testing must not import presentation
- `tests/test_politics_coup.py` (testing) -> `game/politics/actions.py` (presentation): testing must not import presentation
- `tests/test_politics_court.py` (testing) -> `game/politics/actions.py` (presentation): testing must not import presentation
- `tests/test_politics_discontent.py` (testing) -> `game/politics/actions.py` (presentation): testing must not import presentation
- `tests/test_politics_enactment.py` (testing) -> `game/politics/actions.py` (presentation): testing must not import presentation
- `tests/test_politics_factions.py` (testing) -> `game/politics/actions.py` (presentation): testing must not import presentation
