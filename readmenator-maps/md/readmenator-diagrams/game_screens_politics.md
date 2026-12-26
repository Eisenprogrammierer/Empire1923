# game/screens/politics

game/screens/politics groups 28 files (py) around Ruler, display, AiProfile, Nation, is_player. Дипломатия: подарки, торговые пакты, перемирия и требование дани.  Действия влияют на...

```mermaid
graph LR
    game["game"]
    tests["tests"]
    tests -- "calls into" --> game
```

## game (2.1)

game groups 27 files (py) around Ruler, display, AiProfile, Nation, is_player. Дипломатия: подарки, торговые пакты, перемирия и требование дани.  Действия влияют на...

## tests (2.2)

tests groups 1 files (py) around _prepare_state, _court_screen, _rulings, test_court_tab_lists_statuses_and_judicial_decisions, test_court_tab_draws_statuses_decisions_and_scrolls.

**Files**:

- game/agents/diplomacy.py
- game/campaign/saves.py
- game/campaign/story.py
- game/config.py
- game/presentation/__init__.py
- game/presentation/app.py
- game/presentation/ui/__init__.py
- game/presentation/ui/drawing.py
- game/presentation/ui/text.py
- game/presentation/ui/widgets.py
- game/screens/command/magic.py
- game/screens/command/strategy.py
- game/screens/command/world.py
- game/screens/core/base.py
- game/screens/core/main_menu.py
- game/screens/core/saves.py
- game/screens/narrative/demography.py
- game/screens/narrative/story.py
- game/screens/politics/council.py
- game/screens/politics/decisions.py
- game/screens/politics/diplomacy.py
- game/screens/politics/nations.py
- game/screens/realm/army.py
- game/screens/realm/court.py
- game/screens/realm/economy.py
- game/screens/realm/institutions.py
- game/world/nations.py
- tests/test_politics_ui.py
