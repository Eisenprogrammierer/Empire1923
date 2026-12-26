# Second Brain

*Last synthesized: 2026-12-25 | 156 files | 9 concept pages | offline, zero tokens*

> Raw sources -> readmenator wiki -> links (Karpathy LLM Wiki Pattern, deterministic).
> Start here, then open one community page. Prefer grep over full reads.

## Vault Overview

The codebase centres on `content.py`, `__init__.py`, `game/presentation/__init__.py`. Architecturally it is 6 layers, dominant utility (56 files) across 9 import-based communities. Recorded risk surface: 0 security findings and 17 dependency cycles.

Surprising tissue lives between game/campaign/state, game/screens/politics, game/screens/politics/laws: 16 extracted cross-community imports and 4 inferred bridges. Follow `connections.json` sorted by strength before refactoring.

Open work clusters around documentation (92% file coverage), 0 security findings, 20 taint paths, and 5 suggested exploration questions in `queries.md`.

## Stats

| Metric | Value |
|--------|-------|
| Files | 156 |
| Symbols | 2244 |
| Resolved imports | 568 |
| Languages | py |
| Communities | 9 |
| Doc coverage | 92% (143/156 files) |
| Security findings | 0 |
| Estimated read cost | ~38996 tokens (chars/4, offline so $0) |

## Reading Order

1. Skim Stats and God Nodes below for blast radius.
2. Open the largest community page first, then follow Connections.
3. Use `queries.md` for the next question; log the answer there.

```
grep -rn '<keyword>' index.md community_*.md
readmenator query "<question>" --target new_strategy
```

## Concept Wiki

- [game/campaign/state (40 files, cohesion 0.52)](./community_0_game_campaign_state.md)
- [game/screens/politics (28 files, cohesion 0.50)](./community_1_game_screens_politics.md)
- [game/screens/politics/laws (22 files, cohesion 0.45)](./community_2_game_screens_politics_laws.md)
- [game/screens/realm/projects (20 files, cohesion 0.32)](./community_3_game_screens_realm_projects.md)
- [game/screens/core/map_screen (15 files, cohesion 0.50)](./community_4_game_screens_core_map_screen.md)
- [game/core (9 files, cohesion 0.60)](./community_5_game_core.md)
- [game/screens/command/military (8 files, cohesion 0.39)](./community_6_game_screens_command_military.md)
- [game/presentation (2 files, cohesion 1.00)](./community_7_game_presentation.md)
- [orphans (12 files, cohesion 0.00)](./community_8_orphans.md)

## God Nodes

| File | Score |
|------|-------|
| `game/core/content.py` | 108.2 |
| `game/campaign/state/__init__.py` | 84.1 |
| `game/presentation/__init__.py` | 70.0 |
| `game/config.py` | 64.0 |
| `game/world/nations.py` | 59.3 |

## Strongest Connections

- 0 -> 3: depends_on (strength 0.9, EXTRACTED)
- 0 -> 1: depends_on (strength 0.9, EXTRACTED)
- 1 -> 3: depends_on (strength 0.9, EXTRACTED)
- 5 -> 1: depends_on (strength 0.9, EXTRACTED)
- 6 -> 0: depends_on (strength 0.9, EXTRACTED)
- 0 -> 2: depends_on (strength 0.9, EXTRACTED)
- 1 -> 2: depends_on (strength 0.9, EXTRACTED)
- 5 -> 4: depends_on (strength 0.9, EXTRACTED)
- 4 -> 0: depends_on (strength 0.9, EXTRACTED)
- 4 -> 3: depends_on (strength 0.9, EXTRACTED)

## Navigation Tips

- Obsidian Graph View works: every community page links back here.
- `connections.json` is machine-readable for GraphRAG pipelines.
- `REPORT.md` states what was extracted vs inferred and current limits.
- Regenerate offline: `readmenator . --rebuild` (no network, no tokens).
