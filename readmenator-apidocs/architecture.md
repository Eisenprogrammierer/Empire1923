# new_strategy Architecture and Execution Flows

[Back to index](index.md)

## Architecture Overview

9 components stacked in 5 dependency tiers (weighted Eades-Lin-Smyth ordering: arrows point from dependent to dependency, top to bottom). Labels are import counts, thick arrows the top quartile; 6 transitively implied edges are omitted. Dashed red arrows are upward dependencies: the smallest set of imports that closes every cycle and breaks the layering. Cyan components hold entry points. Interactive version: `readmenator-apidocs/index.html#/flows`.

Upward dependencies to fix first: `game/screens/politics` -> `game/campaign/state` (18 imports); `game/screens/realm/projects` -> `game/campaign/state` (8 imports); `game/screens/realm/projects` -> `game/screens/politics` (8 imports); `game/screens/command/military` -> `game/campaign/state` (6 imports); `game/screens/politics` -> `game/screens/core/map_screen` (3 imports); `game/screens/politics` -> `game/screens/command/military` (3 imports); `game/screens/politics/laws` -> `game/campaign/state` (3 imports); `game/screens/politics` -> `game/screens/politics/laws` (2 imports); `game/core` -> `game/screens/politics` (1 imports); `game/core` -> `game/screens/core/map_screen` (1 imports)

```mermaid
flowchart TB
    classDef cycle fill:#1f1530,stroke:#f472b6,color:#fce7f3,stroke-width:2px;
    classDef default fill:#111827,stroke:#38bdf8,color:#e5e7eb;
    classDef entry fill:#0e7490,stroke:#22d3ee,color:#ecfeff,stroke-width:2px;
    subgraph lane_0["Tier 1 - entry / orchestration"]
        direction LR
        n_c4["game/screens/core/map_screen<br/>13 files, 136 symbols<br/>Core / utility"]:::cycle
        n_d_game["game<br/>8 files, 0 symbols<br/>Presentation / entry"]:::default
        n_c7["game/presentation<br/>2 files, 42 symbols<br/>Presentation / entry"]:::default
    end
    subgraph lane_1["Tier 2"]
        direction LR
        n_c0["game/campaign/state<br/>30 files, 652 symbols<br/>Core / utility"]:::cycle
    end
    subgraph lane_2["Tier 3"]
        direction LR
        n_c6["game/screens/command/military<br/>8 files, 79 symbols<br/>Presentation / entry"]:::cycle
        n_c2["game/screens/politics/laws<br/>8 files, 52 symbols<br/>Presentation / entry"]:::cycle
    end
    subgraph lane_3["Tier 4"]
        direction LR
        n_c1["game/screens/politics<br/>27 files, 484 symbols<br/>Presentation / entry"]:::entry
    end
    subgraph lane_4["Tier 5 - foundation"]
        direction LR
        n_c5["game/core<br/>5 files, 17 symbols<br/>Core / utility"]:::entry
        n_c3["game/screens/realm/projects<br/>13 files, 170 symbols<br/>Presentation / entry"]:::cycle
    end
    n_c0 -->|"4"| n_c2
    n_c0 ==>|"9"| n_c6
    n_c1 ==>|"12"| n_c3
    n_c1 -->|"3"| n_c5
    n_c2 -->|"5"| n_c1
    n_c4 ==>|"10"| n_c0
    n_c6 -->|"5"| n_c1
    n_c0 <-.-|"18 upward"| n_c1
    n_c2 <-.-|"2 upward"| n_c1
    n_c4 <-.-|"3 upward"| n_c1
    n_c6 <-.-|"3 upward"| n_c1
    n_c0 <-.-|"3 upward"| n_c2
    n_c0 <-.-|"8 upward"| n_c3
    n_c1 <-.-|"8 upward"| n_c3
    n_c1 <-.-|"1 upward"| n_c5
    n_c4 <-.-|"1 upward"| n_c5
    n_c0 <-.-|"6 upward"| n_c6
    linkStyle 7,8,9,10,11,12,13,14,15,16 stroke:#f87171,stroke-width:2px;
    n_c4 ~~~ n_c0
    n_c0 ~~~ n_c6
    n_c6 ~~~ n_c1
    n_c1 ~~~ n_c5
```

---

## Execution Flows

Entry points are scored from `__main__` guards, `main` functions, entry-style names and files, and call-graph sources. Each flow walks resolved calls in call-site order (depth <= 4, <= 40 steps); numbers give the call order, dashed arrows revisit an already expanded callee, red arrows are recursion. Interactive version with zoom and per-node docs: `readmenator-apidocs/index.html#/flows`.

### `audit.main`

`game/mapping/audit.py:212`, score 11: entry-style name `main`; called from the `__main__` guard; called from the `__main__` guard.

Control flow:

```mermaid
flowchart TB
    classDef decision fill:#1e1b4b,stroke:#a78bfa,color:#ede9fe;
    classDef default fill:#111827,stroke:#38bdf8,color:#e5e7eb;
    classDef entry fill:#0e7490,stroke:#22d3ee,color:#ecfeff,stroke-width:2px;
    n_s1(["start audit.main"]):::entry
    n_s2["run(), MapAudit()<br/>Возвращает список ошибок и предупреждений."]:::default
    n_s3{{"for issue in issues"}}:::decision
    n_s4(["return"]):::entry
    n_s1 --> n_s2
    n_s2 --> n_s3
    n_s3 -.->|"each"| n_s3
    n_s3 -->|"done"| n_s4
    linkStyle 2 stroke:#f87171,stroke-width:2px;
```

Call tree:

```mermaid
flowchart LR
    classDef default fill:#111827,stroke:#38bdf8,color:#e5e7eb;
    classDef entry fill:#0e7490,stroke:#22d3ee,color:#ecfeff,stroke-width:2px;
    classDef external fill:#1a1530,stroke:#a78bfa,color:#ede9fe;
    n_game_mapping_audit_py__main["audit.main<br/>Печатает отчёт и возвращает код выхода.<br/>audit.py:212"]:::entry
    n_game_mapping_audit_py__MapAudit["audit.MapAudit<br/>Проверяет канон карты и подсказывает, что име...<br/>audit.py:49"]:::default
    n_game_mapping_audit_py__run["audit.MapAudit.run<br/>Возвращает список ошибок и предупреждений.<br/>audit.py:62"]:::default
    n_game_mapping_audit_py___check_config_sync["audit.MapAudit._check_config_sync<br/>audit.py:73"]:::default
    n_game_mapping_audit_py__MapIssue["audit.MapIssue<br/>Одна находка диагностики карты.<br/>audit.py:36"]:::default
    n_game_core_content_py__load_packaged["content.load_packaged<br/>Читает упакованный снимок #96;#96;game/defaults/#lt;na...<br/>content.py:52"]:::external
    n_game_core_content_py__defaults_dir["content.defaults_dir<br/>Упакованные копии конфигов для безопасного фо...<br/>content.py:36"]:::external
    n_game_core_content_py__read_json_object["content.read_json_object<br/>Читает JSON-объект#59; при любой ошибке возвраща...<br/>content.py:42"]:::external
    n_game_mapping_audit_py___check_regions["audit.MapAudit._check_regions<br/>audit.py:93"]:::default
    n_game_mapping_audit_py___check_capitals["audit.MapAudit._check_capitals<br/>audit.py:115"]:::default
    n_game_mapping_audit_py___check_point["audit.MapAudit._check_point<br/>audit.py:182"]:::default
    n_game_mapping_audit_py___check_provinces["audit.MapAudit._check_provinces<br/>audit.py:134"]:::default
    n_game_campaign_state___init___py__GameState["__init__.GameState<br/>Полное изменяемое состояние партии и основные...<br/>__init__.py:82"]:::external
    n_game_mapping_audit_py___check_settlements["audit.MapAudit._check_settlements<br/>audit.py:154"]:::default
    n_game_world_settlements_py__build_settlements["settlements.build_settlements<br/>Собирает центры провинций и дополнительные по...<br/>settlements.py:116"]:::external
    n_game_world_settlements_py__Settlement["settlements.Settlement<br/>Населённый пункт на карте: центр провинции ил...<br/>settlements.py:20"]:::external
    n_game_mapping_audit_py__main -->|"1"| n_game_mapping_audit_py__MapAudit
    n_game_mapping_audit_py__main -->|"2"| n_game_mapping_audit_py__run
    n_game_mapping_audit_py__run -->|"1"| n_game_mapping_audit_py___check_config_sync
    n_game_mapping_audit_py___check_config_sync -->|"1"| n_game_mapping_audit_py__MapIssue
    n_game_mapping_audit_py___check_config_sync -->|"2"| n_game_core_content_py__load_packaged
    n_game_core_content_py__load_packaged -->|"1"| n_game_core_content_py__defaults_dir
    n_game_core_content_py__load_packaged -->|"2"| n_game_core_content_py__read_json_object
    n_game_mapping_audit_py__run -->|"2"| n_game_mapping_audit_py___check_regions
    n_game_mapping_audit_py___check_regions -.-> n_game_mapping_audit_py__MapIssue
    n_game_mapping_audit_py__run -->|"3"| n_game_mapping_audit_py___check_capitals
    n_game_mapping_audit_py___check_capitals -.-> n_game_mapping_audit_py__MapIssue
    n_game_mapping_audit_py___check_capitals -->|"1"| n_game_mapping_audit_py___check_point
    n_game_mapping_audit_py___check_point -.-> n_game_mapping_audit_py__MapIssue
    n_game_mapping_audit_py__run -->|"4"| n_game_mapping_audit_py___check_provinces
    n_game_mapping_audit_py___check_provinces -->|"1"| n_game_campaign_state___init___py__GameState
    n_game_mapping_audit_py___check_provinces -.-> n_game_mapping_audit_py___check_point
    n_game_mapping_audit_py__run -->|"5"| n_game_mapping_audit_py___check_settlements
    n_game_mapping_audit_py___check_settlements -.-> n_game_campaign_state___init___py__GameState
    n_game_mapping_audit_py___check_settlements -->|"1"| n_game_world_settlements_py__build_settlements
    n_game_world_settlements_py__build_settlements -->|"1"| n_game_world_settlements_py__Settlement
    n_game_mapping_audit_py___check_settlements -.-> n_game_mapping_audit_py___check_point
    n_game_mapping_audit_py___check_settlements -.-> n_game_mapping_audit_py__MapIssue
```

Cross-file sequence:

```mermaid
sequenceDiagram
    autonumber
    participant p_game_mapping_audit_py as audit.py
    participant p_game_core_content_py as content.py
    participant p_game_campaign_state___init___py as __init__.py
    participant p_game_world_settlements_py as settlements.py
    p_game_mapping_audit_py->>p_game_core_content_py: load_packaged()
    p_game_mapping_audit_py->>p_game_campaign_state___init___py: GameState()
    p_game_mapping_audit_py->>p_game_world_settlements_py: build_settlements()
```

### `main.main`

`main.py:10`, score 9: entry-style name `main`; defined in entry file `main.py`; called from the `__main__` guard.

Control flow:

```mermaid
flowchart TB
    classDef decision fill:#1e1b4b,stroke:#a78bfa,color:#ede9fe;
    classDef default fill:#111827,stroke:#38bdf8,color:#e5e7eb;
    classDef entry fill:#0e7490,stroke:#22d3ee,color:#ecfeff,stroke-width:2px;
    n_s1(["start main.main"]):::entry
    n_s2{"not getattr(pygame, 'IS_CE', False)?"}:::decision
    n_s3["App()<br/>Корень приложения: окно, игровой цикл и перех..."]:::default
    n_s4[/"try"/]:::default
    n_s5["run()<br/>Главный цикл#59; ресурсы освобождаются даже при..."]:::default
    n_s6(["end"]):::entry
    n_s1 --> n_s2
    n_s2 -->|"yes"| n_s3
    n_s2 -->|"no"| n_s3
    n_s3 --> n_s4
    n_s4 --> n_s5
    n_s5 --> n_s6
    n_s4 -->|"except KeyboardInterrupt"| n_s6
```

Call tree:

```mermaid
flowchart LR
    classDef entry fill:#0e7490,stroke:#22d3ee,color:#ecfeff,stroke-width:2px;
    classDef external fill:#1a1530,stroke:#a78bfa,color:#ede9fe;
    n_main_py__main["main.main<br/>Запускает приложение и корректно обрабатывает...<br/>main.py:10"]:::entry
    n_game_presentation_app_py__App["app.App<br/>Корень приложения: окно, игровой цикл и перех...<br/>app.py:45"]:::external
    n_game_presentation_app_py__run["app.App.run<br/>Главный цикл#59; ресурсы освобождаются даже при...<br/>app.py:716"]:::external
    n_game_presentation_app_py___handle_events["app.App._handle_events<br/>app.py:328"]:::external
    n_game_presentation_app_py__toggle_fullscreen["app.App.toggle_fullscreen<br/>Переключает полноэкранный режим и возвращает...<br/>app.py:146"]:::external
    n_game_presentation_app_py__set_fullscreen["app.App.set_fullscreen<br/>Переключает режим и запоминает его.<br/>app.py:132"]:::external
    n_game_presentation_app_py__go["app.App.go<br/>Переключает экран, соблюдая блокировку до ста...<br/>app.py:186"]:::external
    n_game_presentation_app_py___handle_global_click["app.App._handle_global_click<br/>app.py:428"]:::external
    n_game_presentation_app_py___sync_topbar_laws_button["app.App._sync_topbar_laws_button<br/>Синхронизирует плитку законов с состоянием и...<br/>app.py:419"]:::external
    n_game_presentation_app_py___open_laws["app.App._open_laws<br/>Открывает экран имперских законов при наличии...<br/>app.py:388"]:::external
    n_game_presentation_app_py___metric_chips["app.App._metric_chips<br/>app.py:465"]:::external
    n_game_presentation_app_py___nav_item_rects["app.App._nav_item_rects<br/>app.py:492"]:::external
    n_game_presentation_app_py___nav_key["app.App._nav_key<br/>app.py:383"]:::external
    n_game_presentation_app_py___update["app.App._update<br/>app.py:460"]:::external
    n_game_presentation_app_py___draw["app.App._draw<br/>app.py:695"]:::external
    n_game_presentation_assets_py__draw_cover["assets.draw_cover<br/>Рисует фон с заполнением прямоугольника.<br/>assets.py:606"]:::external
    n_game_presentation_assets_py__cover["assets.cover<br/>Масштабирует изображение с заполнением кадра...<br/>assets.py:559"]:::external
    n_game_presentation_assets_py__overlay["assets.overlay<br/>Полупрозрачная заливка прямоугольника (для то...<br/>assets.py:665"]:::external
    n_game_presentation_assets_py___rounded_mask["assets._rounded_mask<br/>assets.py:591"]:::external
    n_game_presentation_app_py___draw_topbar["app.App._draw_topbar<br/>app.py:510"]:::external
    n_game_presentation_ui_drawing_py__get["drawing.Fonts.get<br/>Возвращает шрифт, создавая и кэшируя его при...<br/>drawing.py:37"]:::external
    n_game_presentation_assets_py__draw_icon["assets.draw_icon<br/>Рисует значок (при необходимости перекрашенны...<br/>assets.py:295"]:::external
    n_game_presentation_app_py___draw_nav["app.App._draw_nav<br/>app.py:572"]:::external
    n_game_presentation_assets_py__draw_button["assets.draw_button<br/>Рисует кнопку из набора RPG GUI#59; #96;#96;False#96;#96;, е...<br/>assets.py:803"]:::external
    n_game_presentation_assets_py__exists["assets.exists<br/>Есть ли файл ассета на диске.<br/>assets.py:119"]:::external
    n_game_presentation_app_py___draw_pause["app.App._draw_pause<br/>app.py:656"]:::external
    n_main_py__main -->|"1"| n_game_presentation_app_py__App
    n_main_py__main -->|"2"| n_game_presentation_app_py__run
    n_game_presentation_app_py__run -->|"1"| n_game_presentation_app_py___handle_events
    n_game_presentation_app_py___handle_events -->|"1"| n_game_presentation_app_py__toggle_fullscreen
    n_game_presentation_app_py__toggle_fullscreen -->|"1"| n_game_presentation_app_py__set_fullscreen
    n_game_presentation_app_py___handle_events -->|"2"| n_game_presentation_app_py__go
    n_game_presentation_app_py___handle_events -->|"3"| n_game_presentation_app_py___handle_global_click
    n_game_presentation_app_py___handle_global_click -->|"1"| n_game_presentation_app_py___sync_topbar_laws_button
    n_game_presentation_app_py___handle_global_click -->|"2"| n_game_presentation_app_py___open_laws
    n_game_presentation_app_py___handle_global_click -->|"3"| n_game_presentation_app_py___metric_chips
    n_game_presentation_app_py___handle_global_click -.-> n_game_presentation_app_py__go
    n_game_presentation_app_py___handle_global_click -->|"4"| n_game_presentation_app_py___nav_item_rects
    n_game_presentation_app_py___handle_events -->|"4"| n_game_presentation_app_py___nav_key
    n_game_presentation_app_py__run -->|"2"| n_game_presentation_app_py___update
    n_game_presentation_app_py__run -->|"3"| n_game_presentation_app_py___draw
    n_game_presentation_app_py___draw -->|"1"| n_game_presentation_assets_py__draw_cover
    n_game_presentation_assets_py__draw_cover -->|"1"| n_game_presentation_assets_py__cover
    n_game_presentation_app_py___draw -->|"2"| n_game_presentation_assets_py__overlay
    n_game_presentation_assets_py__overlay -->|"1"| n_game_presentation_assets_py___rounded_mask
    n_game_presentation_app_py___draw -->|"3"| n_game_presentation_app_py___draw_topbar
    n_game_presentation_app_py___draw_topbar -.-> n_game_presentation_assets_py__draw_cover
    n_game_presentation_app_py___draw_topbar -.-> n_game_presentation_assets_py__overlay
    n_game_presentation_app_py___draw_topbar -->|"1"| n_game_presentation_ui_drawing_py__get
    n_game_presentation_app_py___draw_topbar -->|"2"| n_game_presentation_assets_py__draw_icon
    n_game_presentation_app_py___draw_topbar -->|"3"| n_game_presentation_app_py___metric_chips
    n_game_presentation_app_py___draw_topbar -->|"4"| n_game_presentation_app_py___sync_topbar_laws_button
    n_game_presentation_app_py___draw -->|"4"| n_game_presentation_app_py___draw_nav
    n_game_presentation_app_py___draw_nav -.-> n_game_presentation_assets_py__draw_cover
    n_game_presentation_app_py___draw_nav -.-> n_game_presentation_assets_py__overlay
    n_game_presentation_app_py___draw_nav -->|"1"| n_game_presentation_app_py___nav_item_rects
    n_game_presentation_app_py___draw_nav -->|"2"| n_game_presentation_assets_py__draw_button
    n_game_presentation_app_py___draw_nav -->|"3"| n_game_presentation_assets_py__exists
    n_game_presentation_app_py___draw_nav -->|"4"| n_game_presentation_assets_py__draw_icon
    n_game_presentation_app_py___draw_nav -->|"5"| n_game_presentation_ui_drawing_py__get
    n_game_presentation_app_py___draw -->|"5"| n_game_presentation_app_py___draw_pause
    n_game_presentation_app_py___draw_pause -->|"1"| n_game_presentation_ui_drawing_py__get
```

Cross-file sequence:

```mermaid
sequenceDiagram
    autonumber
    participant p_main_py as main.py
    participant p_game_presentation_app_py as app.py
    participant p_game_presentation_assets_py as assets.py
    participant p_game_presentation_ui_drawing_py as drawing.py
    p_main_py->>p_game_presentation_app_py: App()
    p_main_py->>p_game_presentation_app_py: App.run()
    p_game_presentation_app_py->>p_game_presentation_assets_py: draw_cover()
    p_game_presentation_app_py->>p_game_presentation_assets_py: overlay()
    p_game_presentation_app_py->>p_game_presentation_ui_drawing_py: Fonts.get()
    p_game_presentation_app_py->>p_game_presentation_assets_py: draw_icon()
    p_game_presentation_app_py->>p_game_presentation_assets_py: draw_button()
    p_game_presentation_app_py->>p_game_presentation_assets_py: exists()
    p_game_presentation_app_py->>p_game_presentation_assets_py: draw_icon()
    p_game_presentation_app_py->>p_game_presentation_ui_drawing_py: Fonts.get()
    p_game_presentation_app_py->>p_game_presentation_ui_drawing_py: Fonts.get()
```

### `story.StoryScreen.start`

`game/screens/narrative/story.py:69`, score 3: entry-style name `start`.

Call tree:

```mermaid
flowchart LR
    classDef default fill:#111827,stroke:#38bdf8,color:#e5e7eb;
    classDef entry fill:#0e7490,stroke:#22d3ee,color:#ecfeff,stroke-width:2px;
    n_game_screens_narrative_story_py__start["story.StoryScreen.start<br/>Запускает показ слайдов с нуля и задаёт колбэ...<br/>story.py:69"]:::entry
    n_game_screens_narrative_story_py___sync_buttons["story.StoryScreen._sync_buttons<br/>story.py:85"]:::default
    n_game_screens_narrative_story_py__start -->|"1"| n_game_screens_narrative_story_py___sync_buttons
```

---
