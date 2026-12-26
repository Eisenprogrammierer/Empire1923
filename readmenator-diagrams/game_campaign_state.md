# game/campaign/state

game/campaign/state groups 40 files (py) around number, integer, boolean, text, mapping. Примитивный UtilityAI для соседних держав.  Каждая неигровая держава в конце хода...

```mermaid
graph LR
    game["game"]
    tests["tests"]
    tests -- "calls into" --> game
```

## game (1.1)

game groups 30 files (py) around number, integer, boolean, text, mapping. Примитивный UtilityAI для соседних держав.  Каждая неигровая держава в конце хода...

## tests (1.2)

tests groups 10 files (py) around _action, test_all_actions_are_evaluated_and_sorted_by_score, test_initial_neighbours_choose_expected_first_actions, test_choice_is_deterministic, test_recruit_spends_money_and_adds_troops.

**Files**:

- game/agents/ai.py
- game/agents/fsm.py
- game/army/military/catalog.py
- game/army/military/models.py
- game/army/military/operations.py
- game/army/military/runtime.py
- game/army/units.py
- game/campaign/spells.py
- game/campaign/state/__init__.py
- game/campaign/state/actions.py
- game/campaign/state/base.py
- game/campaign/state/models.py
- game/campaign/state/serialization.py
- game/core/validation.py
- game/politics/actions.py
- game/politics/decisions.py
- game/politics/factions/__init__.py
- game/politics/factions/catalog.py
- game/politics/factions/coup.py
- game/politics/factions/state.py
- game/politics/institutions.py
- game/politics/laws/catalog.py
- game/politics/laws/consequences.py
- game/politics/laws/state.py
- game/politics/strategy.py
- game/society/demography.py
- game/society/demography_catalog.py
- game/society/demography_core.py
- game/society/demography_profile.py
- game/world/__init__.py
- tests/test_ai.py
- tests/test_magic.py
- tests/test_paid_content.py
- tests/test_politics_coup.py
- tests/test_politics_discontent.py
- tests/test_politics_enactment.py
- tests/test_politics_factions.py
- tests/test_strategy.py
- tests/test_text_fit.py
- tests/test_validation.py
