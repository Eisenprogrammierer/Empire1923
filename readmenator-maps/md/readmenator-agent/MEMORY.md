# Project Memory

> Cross-session context for agents. Sections 1-6 are regenerated from the source tree with zero LLM tokens: declared rules are quoted verbatim with `file:line`, measured baselines come from the scan. Section 7 is written by agents and humans and is preserved across rebuilds.

Generated from 156 files. Read this first, then `readmenator-wiki/index.md`, then `readmenator . ask "<question>"` for anything specific.

## 1. Purpose and domain

- What it is: Прототип пошаговой гранд-стратегии на **Python + pygame-ce**: экраны с (`README.md:3`)
- Domain vocabulary (term, files): `game` (124), `json` (73), `screen` (56), `screens` (45), `state` (43), `politics` (42), `draw` (34), `pygame` (34), `new` (32), `text` (27), `configs` (27), `handle` (26), `parse` (24), `army` (24), `map` (23)
- Subsystem `game/campaign/state`: 40 files, core `game/campaign/state/base.py`: Базовая часть состояния партии: поля, видимость, экономика и армия.  Выделено из...
- Subsystem `game/screens/politics`: 28 files, core `game/screens/realm/institutions.py`: handle_escape: Снимает фокус с поля шага; иначе ESC открывает паузу.
- Subsystem `game/screens/politics/laws`: 22 files, core `game/screens/politics/laws/base.py`: База экрана законов: разметка, данные карточек, вкладки и кнопки.  Экран не хранит копий текстов...
- Subsystem `game/screens/realm/projects`: 20 files, core `game/screens/realm/projects/base.py`: recruit_quantity: Текущее количество найма в пределах правил JSON.
- Subsystem `game/screens/core/map_screen`: 15 files, core `game/screens/core/map_screen/base.py`: visible_settlements: Населённые пункты, попадающие в текущий уровень LOD.
- Subsystem `game/core`: 9 files, core `game/core/settings.py`: SettingsStore: ``path=None`` означает стандартный ``settings_path()`` на момент вызова;
- Subsystem `game/screens/command/military`: 8 files, core `game/screens/command/military/base.py`: handle_escape: Снимает фокус с поля шага; иначе ESC открывает паузу.
- Subsystem `game/presentation`: 2 files, core `game/presentation/assets.py`: Графические ассеты игры: загрузка, кэш, спрайты и отрисовка.  Ассеты лежат в ``assets/`` в корне...
- Business rules that the code cannot show live in section 7: record them there.

## 2. Workflow

Detected commands:
- `python -m pytest -q` (pyproject.toml)

Session protocol:
1. Start: read this file, then `readmenator . fresh` (exit 1 means run `readmenator . --rebuild`).
2. Orient: `readmenator-wiki/index.md`; for a question use `readmenator . ask "<question>"` (local = entities + sources, `--global` = community reports).
3. Before editing a file: `grep -n '<file>' readmenator-agent/GOTCHAS.md readmenator-agent/SECURITY.md`.
4. After the change: run the tests above, then `readmenator . --rebuild` so the maps, wiki, and this file stay true.
5. End: record decisions, business rules, and gotchas with `readmenator . remember "<note>" --kind decision`.

## 3. Rules and constraints

Declared:
- none declared in instruction files (add them to AGENTS.md or record them in section 7)

Measured baseline:
- Security findings at medium or above: 0 (see `readmenator-agent/SECURITY.md`); do not add new ones.
- Dependency cycles: 17; layer violations: 21 (see `readmenator-agent/GOTCHAS.md`).

## 4. Style norms

Declared:
- none declared in instruction files (add them to AGENTS.md or record them in section 7)

Measured baseline:
- py: 156 files, 2244 symbols; docstrings on 49% of symbols; functions snake_case (100%); types PascalCase (100%); median file 284 lines, max 1808.
- Tests: 42 files under tests; follow the existing naming (e.g. `conftest.py`).

## 5. Minimum deliverables

Declared:
- none declared in instruction files (add them to AGENTS.md or record them in section 7)

Measured baseline:
- Tests pass: `python -m pytest -q`.
- Docstring coverage stays at or above 49%.
- No new security findings at medium or above (current: 0).
- No new dependency cycles (current: 17).
- Files stay under 300 lines where possible (`readmenator . lint`).
- Docs refreshed: `readmenator . --rebuild`, and decisions recorded in section 7.

## 6. Risks to respect

- God nodes (changes ripple widely): `game/core/content.py`, `game/campaign/state/__init__.py`, `game/presentation/__init__.py`, `game/config.py`, `game/world/nations.py`
- Hotspots (complex and central): `game/presentation/app.py`, `game/core/content.py`, `game/campaign/state/base.py`, `game/campaign/state/__init__.py`, `game/army/military/runtime.py`
- Cycle: `game/campaign/state/__init__.py` -> `game/campaign/state/actions.py` -> `game/army/military/__init__.py` -> `game/army/military/operations.py` -> `game/army/military/runtime.py` -> `game/politics/laws/__init__.py` -> `game/politics/laws/catalog.py` -> `game/politics/actions.py` -> `game/agents/fsm.py` -> `game/campaign/state/__init__.py`
- Cycle: `game/campaign/state/__init__.py` -> `game/campaign/state/actions.py` -> `game/army/military/__init__.py` -> `game/army/military/operations.py` -> `game/army/military/runtime.py` -> `game/politics/laws/__init__.py` -> `game/politics/laws/catalog.py` -> `game/politics/actions.py` -> `game/campaign/state/__init__.py`
- Cycle: `game/campaign/state/__init__.py` -> `game/campaign/state/actions.py` -> `game/army/military/__init__.py` -> `game/army/military/operations.py` -> `game/army/military/runtime.py` -> `game/politics/projects/__init__.py` -> `game/politics/projects/inflation.py` -> `game/politics/projects/operations.py` -> `game/campaign/state/__init__.py`
- Cycle: `game/campaign/state/__init__.py` -> `game/campaign/state/actions.py` -> `game/army/military/__init__.py` -> `game/army/military/operations.py` -> `game/army/military/runtime.py` -> `game/politics/projects/__init__.py` -> `game/politics/projects/inflation.py` -> `game/campaign/state/__init__.py`
- Cycle: `game/campaign/state/__init__.py` -> `game/campaign/state/actions.py` -> `game/army/military/__init__.py` -> `game/army/military/operations.py` -> `game/army/military/runtime.py` -> `game/campaign/state/__init__.py`
- Full blast radius: `readmenator-agent/GOTCHAS.md`; findings: `readmenator-agent/SECURITY.md`.

## 7. Session log (preserved across rebuilds)

Append with `readmenator . remember "<note>" --kind <kind> --sem "synonym, synonym"` (kinds: business, decision, rule, workflow, style, deliverable, gotcha, todo, note) or the MCP tool `readmenator.remember`. Record business rules, decisions and their reasons, workflow changes, and anything the next session must not rediscover. `--sem` seeds 3-5 synonyms at write time so `readmenator . recall` finds the note without embeddings.

<!-- readmenator:memory:notes:begin -->
<!-- readmenator:memory:notes:end -->
