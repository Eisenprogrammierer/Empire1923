# GraphRAG Community Reports

Entities: 2489 | Relationships: 9560 | Communities: 9 | Themes: 4 | Text units: 2387

Query with `readmenator . ask "<question>"` (local: BM25 + Personalized PageRank; global: map-reduce over these reports) or the MCP tool `readmenator.graphrag`.

## Project overview (`root`, root, rating 7.0)

156 files in 9 communities and 4 themes. Highest-impact communities: game/campaign/state (7.0), game/screens/politics (3.3), game/screens/realm/projects (3.1). God nodes: game/core/content.py, game/campaign/state/__init__.py, game/presentation/__init__.py, game/config.py, game/world/nations.py.

- [game/campaign/state] rating 7.0: `game/core/validation.py` ranks 1 by PageRank, 27 importers, 9 symbols: Общие проверки значений из JSON-конфигов и сохранений.  Раньше каждый модуль держал собственный набор функций вида ``_number`` / ``_require_int``. Из-за этого часть полей вообще не проверялась, и некорректный конфиг мог пройти парсер, а...
- [game/screens/politics] rating 3.3: `game/presentation/__init__.py` ranks 1 by PageRank, 35 importers, 0 symbols.
- [game/screens/realm/projects] rating 3.1: `game/core/content.py` ranks 1 by PageRank, 53 importers, 22 symbols: Загрузка игровых данных из JSON с фоллбеком на встроенные значения.  Все игровые сущности (державы, провинции, войска, заклинания, правила, слайды, тексты) живут в каталоге ``configs/`` рядом с проектом. Упакованные снимки...
- [game/screens/politics/laws] rating 2.3: `game/__init__.py` ranks 1 by PageRank, 30 importers, 8 symbols: Пакет игры: состояние, интерфейс, экраны.  Реализация разложена по подпакетам (core, world, campaign, army, politics, agents, mapping, presentation, screens). Старые пути импорта вроде ``game.state``, ``game.units`` или ``game.assets``...
- [game/screens/core/map_screen] rating 1.4: `game/world/mapdata.py` ranks 1 by PageRank, 11 importers, 7 symbols: Геометрия карты Европы 1923 года в духе вселенной Youjo Senki.  Очертания держав, береговые линии, якоря столиц, дороги и размещение декораций (гор, лесов, озёр и рек) загружаются из ``configs/map.json``. Модуль не импортирует pygame...
- [game/core] rating 0.7: `game/core/storage.py` ranks 1 by PageRank, 4 importers, 4 symbols: Расположение пользовательских данных: сохранений и настроек.  По умолчанию всё лежит в каталоге ``data/`` рядом с проектом. Для тестов и нестандартных установок путь переопределяется переменной ``PEPEL_DATA_DIR``. Каталог создаётся...
- [game/screens/command/military] rating 0.7: `game/society/__init__.py` ranks 1 by PageRank, 9 importers, 0 symbols.
- [unassigned files] rating 0.6: `game/agents/__init__.py` ranks 1 by PageRank, 0 importers, 0 symbols: Советники и дипломатия: ИИ, FSM и внешние сношения.
- Key entities: sym:game/campaign/state/__init__.py::GameState@82, file:game/campaign/state/models.py, sym:game/presentation/app.py::go@186, sym:game/presentation/ui/text.py::draw_text@17, file:game/core/content.py, file:game/screens/realm/projects/base.py
- Children: t0, t1, t2, t3
- Root rating = highest community rating.

## game/campaign/state + game/screens/politics +2 (`t0`, theme, rating 7.0)

Theme of 4 communities and 96 files: game/campaign/state (40 files, rating 7.0); game/screens/politics (28 files, rating 3.3); game/screens/realm/projects (20 files, rating 3.1); game/screens/command/military (8 files, rating 0.7).

- [game/campaign/state] `game/core/validation.py` ranks 1 by PageRank, 27 importers, 9 symbols: Общие проверки значений из JSON-конфигов и сохранений.  Раньше каждый модуль держал собственный набор функций вида ``_number`` / ``_require_int``. Из-за этого часть полей вообще не проверялась, и некорректный конфиг мог пройти парсер, а...
- [game/campaign/state] `game/campaign/state/__init__.py` ranks 2 by PageRank, 35 importers, 1 symbols: ruff: noqa: F401
- [game/screens/politics] `game/presentation/__init__.py` ranks 1 by PageRank, 35 importers, 0 symbols.
- [game/screens/politics] `game/config.py` ranks 2 by PageRank, 30 importers, 0 symbols.
- [game/screens/realm/projects] `game/core/content.py` ranks 1 by PageRank, 53 importers, 22 symbols: Загрузка игровых данных из JSON с фоллбеком на встроенные значения.  Все игровые сущности (державы, провинции, войска, заклинания, правила, слайды, тексты) живут в каталоге ``configs/`` рядом с проектом. Упакованные снимки...
- [game/screens/realm/projects] `game/politics/__init__.py` ranks 2 by PageRank, 14 importers, 0 symbols.
- [game/screens/command/military] `game/society/__init__.py` ranks 1 by PageRank, 9 importers, 0 symbols.
- [game/screens/command/military] `game/army/__init__.py` ranks 2 by PageRank, 8 importers, 0 symbols.
- Key entities: sym:game/campaign/state/__init__.py::GameState@82, file:game/campaign/state/models.py, sym:game/presentation/app.py::go@186, sym:game/presentation/ui/text.py::draw_text@17, file:game/core/content.py, file:game/screens/realm/projects/base.py, file:game/screens/command/military/base.py, file:game/screens/command/military/draw.py
- Children: c0, c1, c3, c6
- Theme rating = highest child community rating.

## game/screens/politics/laws + game/screens/core/map_screen +1 (`t1`, theme, rating 2.3)

Theme of 3 communities and 46 files: game/screens/politics/laws (22 files, rating 2.3); game/screens/core/map_screen (15 files, rating 1.4); game/core (9 files, rating 0.7).

- [game/screens/politics/laws] `game/__init__.py` ranks 1 by PageRank, 30 importers, 8 symbols: Пакет игры: состояние, интерфейс, экраны.  Реализация разложена по подпакетам (core, world, campaign, army, politics, agents, mapping, presentation, screens). Старые пути импорта вроде ``game.state``, ``game.units`` или ``game.assets``...
- [game/screens/politics/laws] `game/politics/laws/__init__.py` ranks 2 by PageRank, 10 importers, 0 symbols: Имперские законы: каталог, законопроекты и действующие законы.  Публичный фасад пакета: модели и строгий разбор ``configs/laws.json`` живут в ``catalog.py``, эффекты действующих законов — в ``effects.py``, а строгая проверка состояния...
- [game/screens/core/map_screen] `game/world/mapdata.py` ranks 1 by PageRank, 11 importers, 7 symbols: Геометрия карты Европы 1923 года в духе вселенной Youjo Senki.  Очертания держав, береговые линии, якоря столиц, дороги и размещение декораций (гор, лесов, озёр и рек) загружаются из ``configs/map.json``. Модуль не импортирует pygame...
- [game/screens/core/map_screen] `game/mapping/audit.py` ranks 2 by PageRank, 2 importers, 12 symbols: Диагностика геометрии карты для ручной правки конфигов.  Запуск из корня проекта::  python -m game.map_audit  Проверяются синхронность JSON-конфигов и встроенных снимков, положение столиц, центров провинций и поселений относительно суши...
- [game/core] `game/core/storage.py` ranks 1 by PageRank, 4 importers, 4 symbols: Расположение пользовательских данных: сохранений и настроек.  По умолчанию всё лежит в каталоге ``data/`` рядом с проектом. Для тестов и нестандартных установок путь переопределяется переменной ``PEPEL_DATA_DIR``. Каталог создаётся...
- [game/core] `game/app.py` ranks 2 by PageRank, 4 importers, 2 symbols.
- Key entities: file:game/__init__.py, file:game/screens/politics/laws/base.py, file:game/screens/core/map_screen/base.py, file:game/mapping/mapview/core.py, sym:tests/conftest.py::start_game@74, file:tests/test_app_flow.py
- Children: c2, c4, c5
- Theme rating = highest child community rating.

## unassigned files (`t2`, theme, rating 0.6)

Theme of 1 communities and 12 files: unassigned files (12 files, rating 0.6).

- [unassigned files] `game/agents/__init__.py` ranks 1 by PageRank, 0 importers, 0 symbols: Советники и дипломатия: ИИ, FSM и внешние сношения.
- [unassigned files] `game/campaign/__init__.py` ranks 2 by PageRank, 0 importers, 0 symbols.
- Key entities: file:tests/test_config_integration.py, file:tests/test_nations.py
- Children: c8
- Theme rating = highest child community rating.

## game/presentation (`t3`, theme, rating 0.1)

Theme of 1 communities and 2 files: game/presentation (2 files, rating 0.1).

- [game/presentation] `game/presentation/asset_tables.py` ranks 1 by PageRank, 1 importers, 0 symbols: Таблицы ассетов: координаты спрайтов, пути гербов и значки.  Выделено из ``game.presentation.assets`` как чистые данные без pygame: листы рельефа и интерфейса, карты значков и гербов. Модуль можно проверять и использовать отдельно от...
- [game/presentation] `game/presentation/assets.py` ranks 2 by PageRank, 0 importers, 42 symbols: Графические ассеты игры: загрузка, кэш, спрайты и отрисовка.  Ассеты лежат в ``assets/`` в корне проекта: гербы держав — в ``assets/coats_of_arms``, значки — в ``assets/icons*``, листы интерфейса и рельефа — в корне и...
- Key entities: file:game/presentation/assets.py, sym:game/presentation/assets.py::draw_icon@295
- Children: c7
- Theme rating = highest child community rating.

## game/campaign/state (`c0`, community, rating 7.0)

40 files under tests (py 40), mostly utility. Core file game/core/validation.py (PageRank 0.0717, imported by 27 files): Общие проверки значений из JSON-конфигов и сохранений.  Раньше каждый модуль держал собственный набор функций вида ``_number`` / ``_require_int``. Из-за этого часть полей вообще не проверялась, и некорректный конфиг мог пройти парсер, а... Key abstractions: number, integer, boolean, text, mapping, sequence. Depends on game/screens/realm/projects (31), game/screens/politics (11), game/screens/command/military (10). Used by game/screens/politics (19), game/screens/realm/projects (19), game/screens/core/map_screen (10).

- `game/core/validation.py` ranks 1 by PageRank, 27 importers, 9 symbols: Общие проверки значений из JSON-конфигов и сохранений.  Раньше каждый модуль держал собственный набор функций вида ``_number`` / ``_require_int``. Из-за этого часть полей вообще не проверялась, и некорректный конфиг мог пройти парсер, а...
- `game/campaign/state/__init__.py` ranks 2 by PageRank, 35 importers, 1 symbols: ruff: noqa: F401
- `game/politics/actions.py` ranks 3 by PageRank, 19 importers, 30 symbols: Политические действия Империи: указы, законы, суд и шкалы поддержки.  Каталог читает ``configs/politics.json``; упакованный снимок ``game/defaults/politics.json`` служит безопасным фоллбеком. Модуль проверяет ключи и режимы принятия...
- Hotspot `game/campaign/state/base.py`: 75 symbols, 31 connections (score 0.70).
- Hotspot `game/campaign/state/__init__.py`: 1 symbols, 55 connections (score 0.55).
- Dependency cycle: __init__.py -> actions.py -> __init__.py -> operations.py -> runtime.py -> __init__.py -> catalog.py -> actions.py -> fsm.py -> __init__.py.
- 4 layer violations, e.g. test_politics_coup.py (testing) -> actions.py (presentation).
- Taint: 8 paths reach this group via subprocess.
- Key entities: sym:game/campaign/state/__init__.py::GameState@82, file:game/campaign/state/models.py, file:game/campaign/state/base.py, sym:game/core/validation.py::mapping@77, file:game/politics/laws/catalog.py, sym:game/core/validation.py::require_keys@106, file:game/politics/actions.py, file:game/army/military/runtime.py
- Rating 7.0/10 = 7 x PageRank share 1.00 + 3 x risk 0.00. Internal imports: 130.

## game/screens/politics (`c1`, community, rating 3.3)

28 files under game/screens/politics (py 28), mostly presentation. Core file game/presentation/__init__.py (PageRank 0.0301, imported by 35 files). Key abstractions: Ruler, AiProfile, Nation, display, is_player, normalize_owner. Depends on game/campaign/state (19), game/screens/realm/projects (13), game/screens/core/map_screen (3). Used by game/screens/realm/projects (13), game/screens/core/map_screen (13), game/campaign/state (11).

- `game/presentation/__init__.py` ranks 1 by PageRank, 35 importers, 0 symbols.
- `game/config.py` ranks 2 by PageRank, 30 importers, 0 symbols.
- `game/world/nations.py` ranks 3 by PageRank, 27 importers, 13 symbols: Справочник держав мира: правители, описания и черты ИИ.  Данные загружаются из ``configs/nations.json``; если файла нет или он повреждён, используются встроенные плейсхолдеры. Модуль не импортирует pygame и не зависит от состояния партии.
- Hotspot `game/presentation/app.py`: 38 symbols, 54 connections (score 0.73).
- Hotspot `game/world/nations.py`: 13 symbols, 34 connections (score 0.40).
- Dependency cycle: __init__.py -> actions.py -> diplomacy.py -> __init__.py.
- 3 layer violations, e.g. saves.py (presentation) -> storage.py (data_access).
- Taint: 2 paths reach this group via subprocess.
- Key entities: sym:game/presentation/app.py::go@186, sym:game/presentation/ui/text.py::draw_text@17, sym:game/campaign/saves.py::list@188, file:game/presentation/app.py, file:game/screens/realm/institutions.py, sym:game/presentation/ui/drawing.py::draw_panel@55, file:game/screens/realm/army.py, file:game/world/nations.py
- Rating 3.3/10 = 7 x PageRank share 0.48 + 3 x risk 0.00. Internal imports: 94.

## game/screens/realm/projects (`c3`, community, rating 3.1)

20 files under tests (py 20), mostly testing. Core file game/core/content.py (PageRank 0.0740, imported by 53 files): Загрузка игровых данных из JSON с фоллбеком на встроенные значения.  Все игровые сущности (державы, провинции, войска, заклинания, правила, слайды, тексты) живут в каталоге ``configs/`` рядом с проектом. Упакованные снимки... Key abstractions: ConfigLoader, config_dir, defaults_dir, read_json_object, load_packaged, load_shipped. Depends on game/campaign/state (19), game/screens/politics (13), game/screens/politics/laws (5). Used by game/campaign/state (31), game/screens/politics (13), game/screens/core/map_screen (4).

- `game/core/content.py` ranks 1 by PageRank, 53 importers, 22 symbols: Загрузка игровых данных из JSON с фоллбеком на встроенные значения.  Все игровые сущности (державы, провинции, войска, заклинания, правила, слайды, тексты) живут в каталоге ``configs/`` рядом с проектом. Упакованные снимки...
- `game/politics/__init__.py` ranks 2 by PageRank, 14 importers, 0 symbols.
- `game/politics/projects/__init__.py` ranks 3 by PageRank, 12 importers, 0 symbols: ruff: noqa: F401
- Hotspot `game/core/content.py`: 22 symbols, 61 connections (score 0.72).
- Hotspot `game/screens/realm/projects/base.py`: 43 symbols, 17 connections (score 0.40).
- Dependency cycle: __init__.py -> actions.py -> __init__.py -> operations.py -> runtime.py -> __init__.py -> inflation.py -> operations.py -> __init__.py.
- 11 layer violations, e.g. test_laws.py (testing) -> actions.py (presentation).
- Taint: 1 paths reach this group via subprocess.
- Key entities: file:game/core/content.py, file:game/screens/realm/projects/base.py, file:tests/test_politics.py, file:game/screens/politics/support/screen.py, file:game/politics/projects/operations.py, file:tests/test_laws.py, file:game/politics/projects/catalog.py, file:tests/test_politics_overview_ui.py
- Rating 3.1/10 = 7 x PageRank share 0.45 + 3 x risk 0.00. Internal imports: 44.

## game/screens/politics/laws (`c2`, community, rating 2.3)

22 files under tests (py 22), mostly testing. Core file game/__init__.py (PageRank 0.0327, imported by 30 files): Пакет игры: состояние, интерфейс, экраны.  Реализация разложена по подпакетам (core, world, campaign, army, politics, agents, mapping, presentation, screens). Старые пути импорта вроде ``game.state``, ``game.units`` или ``game.assets``... Key abstractions: create_module, exec_module, find_spec, register_aliases, law_rule_totals, law_rule_effect. Depends on game/campaign/state (7), game/screens/politics (7), game/screens/realm/projects (3). Used by game/campaign/state (6), game/screens/realm/projects (5), game/core (5).

- `game/__init__.py` ranks 1 by PageRank, 30 importers, 8 symbols: Пакет игры: состояние, интерфейс, экраны.  Реализация разложена по подпакетам (core, world, campaign, army, politics, agents, mapping, presentation, screens). Старые пути импорта вроде ``game.state``, ``game.units`` или ``game.assets``...
- `game/politics/laws/__init__.py` ranks 2 by PageRank, 10 importers, 0 symbols: Имперские законы: каталог, законопроекты и действующие законы.  Публичный фасад пакета: модели и строгий разбор ``configs/laws.json`` живут в ``catalog.py``, эффекты действующих законов — в ``effects.py``, а строгая проверка состояния...
- `game/politics/laws/effects.py` ranks 3 by PageRank, 1 importers, 5 symbols: Эффекты действующих законов: правила державы и модификаторы юнитов.  Законопроекты здесь не учитываются: действуют только записи из ``GameState.active_laws``. Эффекты суммируются по каталогу из ``configs/laws.json``; отменённый или ещё...
- Hotspot `game/__init__.py`: 8 symbols, 37 connections (score 0.41).
- Hotspot `tests/test_demography.py`: 25 symbols, 16 connections (score 0.29).
- Dependency cycle: __init__.py -> actions.py -> __init__.py -> operations.py -> runtime.py -> __init__.py -> catalog.py -> actions.py -> fsm.py -> __init__.py.
- 3 layer violations, e.g. test_army_screen.py (testing) -> army.py (presentation).
- Key entities: file:game/__init__.py, file:game/screens/politics/laws/base.py, file:tests/test_military.py, file:tests/test_demography.py, file:tests/test_content.py, file:tests/test_state.py, file:tests/test_institutions.py, file:tests/test_ministries.py
- Rating 2.3/10 = 7 x PageRank share 0.33 + 3 x risk 0.00. Internal imports: 28.

## game/screens/core/map_screen (`c4`, community, rating 1.4)

15 files under game/screens/core/map_screen (py 15), mostly utility. Core file game/world/mapdata.py (PageRank 0.0126, imported by 11 files): Геометрия карты Европы 1923 года в духе вселенной Youjo Senki.  Очертания держав, береговые линии, якоря столиц, дороги и размещение декораций (гор, лесов, озёр и рек) загружаются из ``configs/map.json``. Модуль не импортирует pygame... Key abstractions: MapIssue, MapAudit, run, main, shade, smooth. Depends on game/screens/politics (13), game/campaign/state (10), game/screens/realm/projects (4). Used by game/screens/politics (3), game/core (1).

- `game/world/mapdata.py` ranks 1 by PageRank, 11 importers, 7 symbols: Геометрия карты Европы 1923 года в духе вселенной Youjo Senki.  Очертания держав, береговые линии, якоря столиц, дороги и размещение декораций (гор, лесов, озёр и рек) загружаются из ``configs/map.json``. Модуль не импортирует pygame...
- `game/mapping/audit.py` ranks 2 by PageRank, 2 importers, 12 symbols: Диагностика геометрии карты для ручной правки конфигов.  Запуск из корня проекта::  python -m game.map_audit  Проверяются синхронность JSON-конфигов и встроенных снимков, положение столиц, центров провинций и поселений относительно суши...
- `game/mapping/mapview/geometry.py` ranks 3 by PageRank, 3 importers, 13 symbols: Геометрия карты: проекция, сглаживание, контуры и пунктир.  Выделено из ``game.mapping.mapview``: чистые функции перевода нормализованных координат в пиксели, проверки попадания, сглаживания и ломаных.
- Hotspot `game/screens/core/map_screen/base.py`: 28 symbols, 23 connections (score 0.38).
- Hotspot `tests/test_map_features.py`: 17 symbols, 27 connections (score 0.36).
- Taint: 4 paths reach this group via subprocess.
- Key entities: file:game/screens/core/map_screen/base.py, file:game/mapping/mapview/core.py, file:game/mapping/mapview/scene.py, file:tests/test_map_features.py, file:game/mapping/audit.py, file:game/mapping/mapview/geometry.py, file:game/screens/core/map_screen/map_view.py, file:game/mapping/map_labels.py
- Rating 1.4/10 = 7 x PageRank share 0.20 + 3 x risk 0.00. Internal imports: 36.

## game/core (`c5`, community, rating 0.7)

9 files under tests (py 9), mostly testing. Core file game/core/storage.py (PageRank 0.0090, imported by 4 files): Расположение пользовательских данных: сохранений и настроек.  По умолчанию всё лежит в каталоге ``data/`` рядом с проектом. Для тестов и нестандартных установок путь переопределяется переменной ``PEPEL_DATA_DIR``. Каталог создаётся... Key abstractions: data_dir, saves_dir, settings_path, write_json_atomic, Settings, SettingsStore. Depends on game/screens/politics/laws (5), game/screens/politics (1), game/screens/core/map_screen (1). Used by game/screens/politics (3).

- `game/core/storage.py` ranks 1 by PageRank, 4 importers, 4 symbols: Расположение пользовательских данных: сохранений и настроек.  По умолчанию всё лежит в каталоге ``data/`` рядом с проектом. Для тестов и нестандартных установок путь переопределяется переменной ``PEPEL_DATA_DIR``. Каталог создаётся...
- `game/app.py` ranks 2 by PageRank, 4 importers, 2 symbols.
- `game/core/settings.py` ranks 3 by PageRank, 3 importers, 10 symbols: SettingsStore: ``path=None`` означает стандартный ``settings_path()`` на момент вызова;
- Hotspot `tests/test_app_flow.py`: 32 symbols, 22 connections (score 0.39).
- Hotspot `tests/test_saves.py`: 20 symbols, 9 connections (score 0.20).
- Taint: 3 paths reach this group via subprocess.
- Surprising bridge: coup.py <-> main.py (6 hops across communities).
- Key entities: sym:tests/conftest.py::start_game@74, file:tests/test_app_flow.py, sym:tests/conftest.py::click@31, file:tests/test_saves.py, file:game/core/settings.py, file:tests/test_package_layout.py, file:tests/conftest.py, file:game/core/storage.py
- Rating 0.7/10 = 7 x PageRank share 0.11 + 3 x risk 0.00. Internal imports: 9.

## game/screens/command/military (`c6`, community, rating 0.7)

8 files under game/screens/command/military (py 8), mostly presentation. Core file game/society/__init__.py (PageRank 0.0080, imported by 9 files). Key abstractions: MilitaryScreenBase, shares_step, adjust_share_by_step, captures_text, handle_escape, set_composition. Depends on game/campaign/state (6), game/screens/politics (5), game/screens/realm/projects (4). Used by game/campaign/state (10), game/screens/politics (3), game/screens/realm/projects (1).

- `game/society/__init__.py` ranks 1 by PageRank, 9 importers, 0 symbols.
- `game/army/__init__.py` ranks 2 by PageRank, 8 importers, 0 symbols.
- `game/army/military/__init__.py` ranks 3 by PageRank, 7 importers, 0 symbols: ruff: noqa: F401
- Hotspot `game/screens/command/military/base.py`: 41 symbols, 18 connections (score 0.40).
- Hotspot `game/screens/command/military/draw.py`: 17 symbols, 21 connections (score 0.30).
- Dependency cycle: __init__.py -> actions.py -> __init__.py -> operations.py -> runtime.py -> __init__.py -> catalog.py -> actions.py -> fsm.py -> __init__.py.
- Key entities: file:game/screens/command/military/base.py, file:game/screens/command/military/draw.py, file:game/screens/command/military/layout.py, sym:game/screens/command/military/events.py::update@51, file:game/screens/command/military/events.py, sym:game/screens/command/military/base.py::__init__@62, sym:game/screens/command/military/layout.py::_sync_dynamic_buttons@43, file:game/army/military/__init__.py
- Rating 0.7/10 = 7 x PageRank share 0.10 + 3 x risk 0.00. Internal imports: 18.

## unassigned files (`c8`, community, rating 0.6)

12 files under tests (py 12), mostly presentation. Core file game/agents/__init__.py (PageRank 0.0026, imported by 0 files): Советники и дипломатия: ИИ, FSM и внешние сношения. Key abstractions: test_missing_config_dir_uses_builtin_defaults, test_json_overrides_are_applied_and_state_still_serializes, test_invalid_json_falls_back_to_builtin_defaults, test_semantically_invalid_config_falls_back_to_builtin_defaults, test_non_finite_config_number_falls_back_to_builtin_defaults, test_shipped_configs_load_and_match_builtin_behavior.

- `game/agents/__init__.py` ranks 1 by PageRank, 0 importers, 0 symbols: Советники и дипломатия: ИИ, FSM и внешние сношения.
- `game/campaign/__init__.py` ranks 2 by PageRank, 0 importers, 0 symbols.
- `game/core/__init__.py` ranks 3 by PageRank, 0 importers, 0 symbols.
- Hotspot `tests/test_nations.py`: 13 symbols, 4 connections (score 0.11).
- Hotspot `tests/test_config_integration.py`: 9 symbols, 6 connections (score 0.11).
- Taint: 2 paths reach this group via subprocess.
- Key entities: file:tests/test_config_integration.py, file:tests/test_nations.py, file:tests/test_data_driven.py, file:tests/test_diplomacy.py, sym:tests/test_config_integration.py::_snapshot@47, sym:tests/test_data_driven.py::_prepare_content_dir@191, sym:tests/test_nations.py::test_nation_helpers_aggregate_provinces@82, sym:tests/test_diplomacy.py::test_trade_pact_is_one_time_and_pays_each_turn@48
- Rating 0.6/10 = 7 x PageRank share 0.09 + 3 x risk 0.00. Internal imports: 0.

## game/presentation (`c7`, community, rating 0.1)

2 files under game/presentation (py 2), mostly presentation. Core file game/presentation/asset_tables.py (PageRank 0.0048, imported by 1 files): Таблицы ассетов: координаты спрайтов, пути гербов и значки.  Выделено из ``game.presentation.assets`` как чистые данные без pygame: листы рельефа и интерфейса, карты значков и гербов. Модуль можно проверять и использовать отдельно от... Key abstractions: asset_path, clear_cache, raw, exists, coat_file, coat.

- `game/presentation/asset_tables.py` ranks 1 by PageRank, 1 importers, 0 symbols: Таблицы ассетов: координаты спрайтов, пути гербов и значки.  Выделено из ``game.presentation.assets`` как чистые данные без pygame: листы рельефа и интерфейса, карты значков и гербов. Модуль можно проверять и использовать отдельно от...
- `game/presentation/assets.py` ranks 2 by PageRank, 0 importers, 42 symbols: Графические ассеты игры: загрузка, кэш, спрайты и отрисовка.  Ассеты лежат в ``assets/`` в корне проекта: гербы держав — в ``assets/coats_of_arms``, значки — в ``assets/icons*``, листы интерфейса и рельефа — в корне и...
- Hotspot `game/presentation/assets.py`: 42 symbols, 5 connections (score 0.27).
- Hotspot `game/presentation/asset_tables.py`: 0 symbols, 2 connections (score 0.02).
- Key entities: file:game/presentation/assets.py, sym:game/presentation/assets.py::draw_icon@295, sym:game/presentation/assets.py::icon@251, sym:game/presentation/assets.py::clear_cache@71, sym:game/presentation/assets.py::draw_coat@441, sym:game/presentation/assets.py::raw@89, sym:game/presentation/assets.py::exists@119, sym:game/presentation/assets.py::draw_gui@428
- Rating 0.1/10 = 7 x PageRank share 0.02 + 3 x risk 0.00. Internal imports: 1.
