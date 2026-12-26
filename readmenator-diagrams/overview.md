```mermaid
graph LR
    game_campaign_state["game/campaign/state"]
    game_screens_politics["game/screens/politics"]
    game_screens_politics_laws["game/screens/politics/laws"]
    game_screens_realm_projects["game/screens/realm/projects"]
    game_screens_core_map_screen["game/screens/core/map_screen"]
    game_core["game/core"]
    game_screens_command_military["game/screens/command/military"]
    game_presentation["game/presentation"]
    game_campaign_state -- "calls into" --> game_screens_politics
    game_campaign_state -- "depends on" --> game_screens_politics_laws
    game_campaign_state -- "calls into" --> game_screens_realm_projects
    game_campaign_state -- "calls into" --> game_core
    game_campaign_state -- "depends on" --> game_screens_command_military
    game_campaign_state -- "calls into" --> game_presentation
    game_screens_politics -- "calls into" --> game_campaign_state
    game_screens_politics -- "depends on" --> game_screens_politics_laws
    game_screens_politics -- "calls into" --> game_screens_realm_projects
    game_screens_politics -- "calls into" --> game_screens_core_map_screen
    game_screens_politics -- "calls into" --> game_core
    game_screens_politics -- "depends on" --> game_screens_command_military
    game_screens_politics -- "calls into" --> game_presentation
    game_screens_politics_laws -- "calls into" --> game_campaign_state
    game_screens_politics_laws -- "calls into" --> game_screens_politics
    game_screens_politics_laws -- "calls into" --> game_screens_realm_projects
    game_screens_politics_laws -- "calls into" --> game_screens_core_map_screen
    game_screens_politics_laws -- "calls into" --> game_core
    game_screens_politics_laws -- "calls into" --> game_screens_command_military
    game_screens_politics_laws -- "calls into" --> game_presentation
    game_screens_realm_projects -- "calls into" --> game_campaign_state
    game_screens_realm_projects -- "calls into" --> game_screens_politics
    game_screens_realm_projects -- "calls into" --> game_screens_politics_laws
    game_screens_realm_projects -- "calls into" --> game_core
    game_screens_realm_projects -- "depends on" --> game_screens_command_military
    game_screens_realm_projects -- "calls into" --> game_presentation
    game_screens_core_map_screen -- "calls into" --> game_campaign_state
    game_screens_core_map_screen -- "calls into" --> game_screens_politics
    game_screens_core_map_screen -- "depends on" --> game_screens_politics_laws
    game_screens_core_map_screen -- "calls into" --> game_screens_realm_projects
    game_screens_core_map_screen -- "calls into" --> game_core
    game_screens_core_map_screen -- "calls into" --> game_presentation
    game_core -- "calls into" --> game_campaign_state
    game_core -- "calls into" --> game_screens_politics
    game_core -- "depends on" --> game_screens_politics_laws
    game_core -- "calls into" --> game_screens_core_map_screen
    game_core -- "calls into" --> game_presentation
    game_screens_command_military -- "calls into" --> game_campaign_state
    game_screens_command_military -- "calls into" --> game_screens_politics
    game_screens_command_military -- "calls into" --> game_screens_realm_projects
    click game_campaign_state href "./game_campaign_state.md" "Details"
    click game_screens_politics href "./game_screens_politics.md" "Details"
    click game_screens_politics_laws href "./game_screens_politics_laws.md" "Details"
    click game_screens_realm_projects href "./game_screens_realm_projects.md" "Details"
    click game_screens_core_map_screen href "./game_screens_core_map_screen.md" "Details"
    click game_core href "./game_core.md" "Details"
```

## Details

Static architecture map of 156 files (py) in 8 components: game/campaign/state, game/screens/politics, game/screens/politics/laws, game/screens/realm/projects, game/screens/core/map_screen, game/core, game/screens/command/military, game/presentation. Structure is extracted statically without LLM calls; component prose may be enriched locally.

### game/campaign/state (1)

game/campaign/state groups 40 files (py) around number, integer, boolean, text, mapping. Примитивный UtilityAI для соседних держав.  Каждая неигровая держава в конце хода...

**Related Classes/Methods**:

- <a href="../game/core/validation.py#L20-L40">game/core/validation.py::number</a>
- <a href="../game/core/validation.py#L41-L58">game/core/validation.py::integer</a>
- <a href="../game/core/validation.py#L59-L66">game/core/validation.py::boolean</a>
- <a href="../game/core/validation.py#L67-L76">game/core/validation.py::text</a>
- <a href="../game/core/validation.py#L77-L86">game/core/validation.py::mapping</a>
- <a href="../game/core/validation.py#L87-L96">game/core/validation.py::sequence</a>
- <a href="../game/core/validation.py#L97-L105">game/core/validation.py::string_sequence</a>
- <a href="../game/core/validation.py#L106-L117">game/core/validation.py::require_keys</a>

### game/screens/politics (2)

game/screens/politics groups 28 files (py) around Ruler, display, AiProfile, Nation, is_player. Дипломатия: подарки, торговые пакты, перемирия и требование дани.  Действия влияют на...

**Related Classes/Methods**:

- <a href="../game/world/nations.py#L25-L32">game/world/nations.py::Ruler</a>
- <a href="../game/world/nations.py#L33-L39">game/world/nations.py::display</a>
- <a href="../game/world/nations.py#L40-L52">game/world/nations.py::AiProfile</a>
- <a href="../game/world/nations.py#L53-L69">game/world/nations.py::Nation</a>
- <a href="../game/world/nations.py#L70-L75">game/world/nations.py::is_player</a>
- <a href="../game/world/nations.py#L76-L119">game/world/nations.py::_optional_asset</a>
- <a href="../game/world/nations.py#L120-L147">game/world/nations.py::_nation_to_data</a>
- <a href="../game/world/nations.py#L148-L246">game/world/nations.py::_parse_nations</a>

### game/screens/politics/laws (3)

game/screens/politics/laws groups 22 files (py) around _AliasLoader, __init__, create_module, exec_module, _AliasFinder. Пакет игры: состояние, интерфейс, экраны.  Реализация разложена по подпакетам (core...

**Related Classes/Methods**:

- <a href="../game/__init__.py#L49-L51">game/__init__.py::_AliasLoader</a>
- <a href="../game/__init__.py#L52-L54">game/__init__.py::__init__</a>
- <a href="../game/__init__.py#L55-L57">game/__init__.py::create_module</a>
- <a href="../game/__init__.py#L58-L61">game/__init__.py::exec_module</a>
- <a href="../game/__init__.py#L62-L64">game/__init__.py::_AliasFinder</a>
- <a href="../game/__init__.py#L65-L68">game/__init__.py::__init__</a>
- <a href="../game/__init__.py#L69-L81">game/__init__.py::find_spec</a>
- <a href="../game/__init__.py#L82-L91">game/__init__.py::register_aliases</a>

### game/screens/realm/projects (4)

game/screens/realm/projects groups 20 files (py) around config_dir, defaults_dir, read_json_object, load_packaged, load_shipped. Загрузка игровых данных из JSON с фоллбеком на встроенные значения.  Все игровые...

**Related Classes/Methods**:

- <a href="../game/core/content.py#L29-L35">game/core/content.py::config_dir</a>
- <a href="../game/core/content.py#L36-L41">game/core/content.py::defaults_dir</a>
- <a href="../game/core/content.py#L42-L51">game/core/content.py::read_json_object</a>
- <a href="../game/core/content.py#L52-L66">game/core/content.py::load_packaged</a>
- <a href="../game/core/content.py#L67-L100">game/core/content.py::load_shipped</a>
- <a href="../game/core/content.py#L101-L114">game/core/content.py::deep_merge</a>
- <a href="../game/core/content.py#L115-L122">game/core/content.py::ConfigLoader</a>
- <a href="../game/core/content.py#L123-L129">game/core/content.py::__init__</a>

### game/screens/core/map_screen (5)

game/screens/core/map_screen groups 15 files (py) around _point, _polygon, _sprites, _rivers, _parse_map. Диагностика геометрии карты для ручной правки конфигов.  Запуск из корня проекта...

**Related Classes/Methods**:

- <a href="../game/world/mapdata.py#L17-L28">game/world/mapdata.py::_point</a>
- <a href="../game/world/mapdata.py#L29-L40">game/world/mapdata.py::_polygon</a>
- <a href="../game/world/mapdata.py#L41-L57">game/world/mapdata.py::_sprites</a>
- <a href="../game/world/mapdata.py#L58-L69">game/world/mapdata.py::_rivers</a>
- <a href="../game/world/mapdata.py#L70-L134">game/world/mapdata.py::_parse_map</a>
- <a href="../game/world/mapdata.py#L135-L179">game/world/mapdata.py::_load_default_map</a>
- <a href="../game/world/mapdata.py#L180-L204">game/world/mapdata.py::_decor</a>
- <a href="../game/mapping/audit.py#L36-L42">game/mapping/audit.py::MapIssue</a>

### game/core (6)

game/core groups 9 files (py) around data_dir, saves_dir, settings_path, write_json_atomic, __getattr__. SettingsStore: ``path=None`` означает стандартный ``settings_path()`` на момент вызова;

**Related Classes/Methods**:

- <a href="../game/core/storage.py#L18-L26">game/core/storage.py::data_dir</a>
- <a href="../game/core/storage.py#L27-L34">game/core/storage.py::saves_dir</a>
- <a href="../game/core/storage.py#L35-L40">game/core/storage.py::settings_path</a>
- <a href="../game/core/storage.py#L41-L61">game/core/storage.py::write_json_atomic</a>
- <a href="../game/app.py#L12-L17">game/app.py::__getattr__</a>
- <a href="../game/app.py#L18-L19">game/app.py::__dir__</a>
- <a href="../game/core/settings.py#L17-L21">game/core/settings.py::Settings</a>
- <a href="../game/core/settings.py#L22-L27">game/core/settings.py::to_dict</a>

### game/screens/command/military (7)

game/screens/command/military groups 8 files (py) around MilitaryScreenBase, __init__, _build_tabs, _set_button_label, _context. ruff: noqa: F401

**Related Classes/Methods**:

- <a href="../game/screens/command/military/base.py#L59-L61">game/screens/command/military/base.py::MilitaryScreenBase</a>
- <a href="../game/screens/command/military/base.py#L62-L293">game/screens/command/military/base.py::__init__</a>
- <a href="../game/screens/command/military/base.py#L294-L338">game/screens/command/military/base.py::_build_tabs</a>
- <a href="../game/screens/command/military/base.py#L339-L347">game/screens/command/military/base.py::_set_button_label</a>
- <a href="../game/screens/command/military/base.py#L348-L354">game/screens/command/military/base.py::_context</a>
- <a href="../game/screens/command/military/base.py#L355-L358">game/screens/command/military/base.py::_sync_tabs</a>
- <a href="../game/screens/command/military/base.py#L359-L365">game/screens/command/military/base.py::_district_keys</a>
- <a href="../game/screens/command/military/base.py#L366-L372">game/screens/command/military/base.py::_selected_district</a>

### game/presentation (8)

game/presentation groups 2 files (py) around asset_path, clear_cache, raw, exists, coat_file. Таблицы ассетов: координаты спрайтов, пути гербов и значки.  Выделено из...

**Related Classes/Methods**:

- <a href="../game/presentation/assets.py#L65-L70">game/presentation/assets.py::asset_path</a>
- <a href="../game/presentation/assets.py#L71-L88">game/presentation/assets.py::clear_cache</a>
- <a href="../game/presentation/assets.py#L89-L118">game/presentation/assets.py::raw</a>
- <a href="../game/presentation/assets.py#L119-L124">game/presentation/assets.py::exists</a>
- <a href="../game/presentation/assets.py#L125-L144">game/presentation/assets.py::coat_file</a>
- <a href="../game/presentation/assets.py#L145-L158">game/presentation/assets.py::coat</a>
- <a href="../game/presentation/assets.py#L159-L164">game/presentation/assets.py::nation_icon</a>
- <a href="../game/presentation/assets.py#L165-L170">game/presentation/assets.py::nation_sprite</a>
