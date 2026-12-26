# Recipe: Fix a Dependency Cycle

Target cycle: `game/campaign/state/__init__.py` -> `game/campaign/state/actions.py` -> `game/army/military/__init__.py` -> `game/army/military/operations.py` -> `game/army/military/runtime.py` -> `game/politics/laws/__init__.py` -> `game/politics/laws/catalog.py` -> `game/politics/actions.py` -> `game/agents/fsm.py` -> `game/campaign/state/__init__.py`

1. Read the imports between these files: `grep -n '^import\|^from\|#include' game/campaign/state/__init__.py`, `grep -n '^import\|^from\|#include' game/campaign/state/actions.py`, `grep -n '^import\|^from\|#include' game/army/military/__init__.py`, `grep -n '^import\|^from\|#include' game/army/military/operations.py`, `grep -n '^import\|^from\|#include' game/army/military/runtime.py`, `grep -n '^import\|^from\|#include' game/politics/laws/__init__.py`, `grep -n '^import\|^from\|#include' game/politics/laws/catalog.py`, `grep -n '^import\|^from\|#include' game/politics/actions.py`, `grep -n '^import\|^from\|#include' game/agents/fsm.py`
2. Move the shared symbols into a new leaf module both sides import
3. Verify: `readmenator . && grep -c 'Dependency Cycles' readmenator-agent/GOTCHAS.md`
