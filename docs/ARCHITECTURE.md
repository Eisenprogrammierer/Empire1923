# Архитектура и публичный API

Документ описывает слои проекта, ООП-соглашения и ключевые сигнатуры.
Подробные правила игры и конфиги — в `README.md`. Онбординг, карта файлов
по потребностям, процесс внесения изменений и FAQ — в
[`CONTRIBUTING.md`](CONTRIBUTING.md).

## Слои

```
main.py                     точка входа
game/__init__.py            ленивые псевдонимы старых путей импорта (game.state, game.units, ...)
game/app.py                 тонкий фасад App; канон — game/presentation/app.py
game/config.py              размеры, палитра, навигация (интерфейс)
game/map_audit.py           тонкий фасад для `python -m game.map_audit`
game/core/                  content (JSON, merge, фоллбек), validation, storage, settings
game/world/                 rules, nations, mapdata, settlements
game/campaign/
  state/                    пакет: models, base (GameStateBase), actions, serialization + фасад GameState
  spells.py, story.py, saves.py
game/army/
  units.py                  82 боевые единицы
  military/                 пакет: models, catalog, runtime, operations + фасад (округа, конструктор, академии, бои)
game/society/               demography.py (фасад) + demography_catalog.py, demography_core.py, demography_profile.py
game/politics/
  institutions.py, decisions.py, strategy.py
  actions.py                каталог указов/законов, шкалы поддержки, суд и 4-летний пересчёт
  factions/                 пакет: catalog, coup, state + фасад (фракции, дебаффы, переворот)
  projects/                 пакет: catalog, inflation, operations + фасад (Строения/Действия/Наём)
  laws/                     пакет: catalog, effects, state + фасад (законы, законопроекты, эффекты)
game/agents/                ai, diplomacy, fsm (FSM-советник)
game/mapping/               map_labels.py, audit.py (диагностика геометрии)
  mapview/                  пакет: core (камера, LOD), geometry (проекция, сглаживание), scene (подложка, слои) + фасад
game/presentation/          app.py (окно, цикл, переходы), assets.py (спрайты и гербы), asset_tables.py (таблицы имён)
  ui/                       пакет: data, text (перенос/вписывание), drawing (шрифты, панели), widgets (Button, InputField) + фасад
game/screens/core/          base, main_menu, saves, map_screen/ (base, map_view, side + фасад)
game/screens/realm/         economy, army, institutions, court, projects/ (base, events, draw + фасад)
game/screens/politics/      council, decisions, diplomacy, nations, support/ (экран политики), laws/ (экран законов)
game/screens/command/       magic, strategy, world, military/ (base, layout, events, draw + фасад)
game/screens/narrative/     story, demography (экран демографической статистики)
game/defaults/              упакованные снимки всех 19 configs/*.json для фоллбека
```

В каждом пакете `game/` не больше пяти `.py`-файлов (включая `__init__.py`),
и ни один модуль не длиннее 1000 строк — это проверяет
`tests/test_package_layout.py`. Крупные модули разбиты на пакеты с
`__init__.py`-фасадом, который реэкспортирует прежние публичные имена:
`campaign/state/`, `army/military/`, `politics/projects/`,
`mapping/mapview/`, `presentation/ui/`, `screens/command/military/`,
`screens/core/map_screen/`, `screens/realm/projects/`,
`politics/laws/`, `screens/politics/laws/`; демография разделена
на `demography_catalog.py`/`demography_core.py`/`demography_profile.py` с
фасадом `demography.py`, а таблицы ассетов вынесены в `asset_tables.py`.
Реализация разложена по
подпакетам, а старые пути (`game.state`, `game.units`, `game.ui`,
`game.screens.map_screen` и т. п.) работают как ленивые псевдонимы: при
первом импорте `game` регистрирует `MetaPathFinder` в `sys.meta_path`
(`game/__init__.py`, `game/screens/__init__.py`), который подгружает
канонический модуль и возвращает тот же объект модуля. Благодаря этому
`import game` не импортирует pygame и экраны, а весь старый код и тесты
продолжают работать без правок.

Зависимости направлены сверху вниз. Доменные модули не импортируют pygame;
экраны не загружают JSON напрямую.

## ООП-соглашения

* Состояние и поведение живут в одном классе: `GameState`, `Metrics`,
  `Province`, `ForeignNation`, `SaveInfo`, `LoadedGame`, `MilitaryCatalog`,
  `UnitInstance`, `Formation`, `AcademyDef`, `DemographyCatalog`,
  `DemographyState`.
* Экраны наследуют `Screen` и переопределяют только нужные методы
  жизненного цикла; большие экраны (`map_screen`, `projects`, `military`)
  собраны из миксинов (`base`, `events`, `draw`, `map_view`, `side`,
  `layout`), а `Screen` стоит последним в списке баз, чтобы его пустые
  методы не перекрывали миксины.
* Файловый ввод-вывод инкапсулирован: `ConfigLoader`, `SaveRepository`,
  `SettingsStore`, `write_json_atomic`.
* Чистые функции допустимы там, где нет состояния: `validation.py`,
  `ui/`, доменные операции `ai.py`, `strategy.py`, `decisions.py`,
  `projects/`.
* Публичные методы и классы имеют короткий docstring; тривиальные
  переопределения наследуют документацию `Screen`.

## Приложение и экраны

```python
class App:
    def __init__(self) -> None
    def content_rect(self) -> pygame.Rect
    def set_fullscreen(self, value: bool) -> bool
    def toggle_fullscreen(self) -> bool
    def go(self, name: str) -> None
    def new_game(self) -> None
    def show_story(
        self,
        slides: Sequence[Slide],
        on_complete: Callable[[], None] | None = None,
        *,
        heading: str = "",
    ) -> None
    def show_turn_reports(self) -> None
    def end_turn(self) -> None
    def save_slot(self, slot: str) -> tuple[bool, str]
    def load_slot(self, slot: str) -> tuple[bool, str]
    def continue_game(self) -> tuple[bool, str]
    def has_saves(self) -> bool
    def run(self) -> None
```

`App` владеет `SaveRepository`, `SettingsStore` и словарём экранов.
`run()` освобождает pygame в `finally`. Советник работает синхронно через
`game.agents.fsm.FiniteStateMachine` и не держит фоновых задач или сетевых
соединений.

```python
class Screen:
    show_chrome: bool
    captures_text: bool
    title: str

    def __init__(self, app) -> None
    @property
    def state(self) -> GameState | None
    def content_rect(self) -> pygame.Rect
    def on_enter(self) -> None
    def on_new_game(self) -> None
    def handle_event(self, event: pygame.event.Event) -> None
    def update(self, dt: float) -> None
    def draw(self, surface: pygame.Surface) -> None
    def notify(self, message: str, *, error: bool = False) -> None
    def current_notice(self) -> tuple[str, tuple[int, int, int]] | None
    def handle_buttons(self, event: pygame.event.Event, buttons) -> bool
    def draw_buttons(self, surface: pygame.Surface, buttons) -> None
```

## Доменное состояние

```python
@dataclass
class Province:
    key: str
    name: str
    terrain: str
    owner: str
    population: int
    income: int
    x: int
    y: int
    w: int
    h: int
    development: int = 1
    build_turns_left: int = 0

    @property
    def is_building(self) -> bool
    @property
    def target_development(self) -> int
    def tax_income(self, tax_rate: float) -> int
    def to_dict(self) -> dict[str, object]
    @classmethod
    def from_dict(cls, data: dict[str, object]) -> Province
```

```python
@dataclass
class Metrics:
    money: float
    manpower: dict[str, int]
    mana: float

    @property
    def total_manpower(self) -> int
    def spend_money(self, amount: float) -> bool
    def spend_mana(self, amount: float) -> bool
    def has_manpower(self, cost: dict[str, int]) -> bool
    def take_manpower(self, cost: dict[str, int]) -> bool
    def add_manpower(self, gain: dict[str, int]) -> None
```

```python
@dataclass
class ActiveEffect:
    spell: str
    target: str = ""
    turns_left: int = 0
    residual_turns: int = 0
    residual_left: int = 0
    upkeep: int = 0
    modifiers: dict[str, int | float] = field(default_factory=dict)

    @property
    def in_residual(self) -> bool
    def to_dict(self) -> dict[str, object]
    @classmethod
    def from_dict(cls, data: dict[str, object]) -> ActiveEffect
```

`ActiveEffect.target` пуст для чар на собственную державу (молитвы и
ритуалы) и содержит ключ неигровой державы для проклятий и ворожбы.
Молитвы кладут модификаторы на `duration` ходов; ритуалы и ворожба каждый
ход основной фазы списывают `upkeep` маны (при нехватке эффект прерывается),
после чего действуют ещё `residual_turns` ходов без поддержания.
`income_multiplier`, `mana_regen_bonus`, `army_power_multiplier`,
`raid_damage_reduction`, `sorcery_resistance` влияют на державу игрока,
`income_multiplier`, `army_multiplier` и `stability_per_turn` — на выбранного
соседа (`effective_nation_army`, `nation_income` и тик стабильности в
`end_turn`). `sorcery_resistance` (доля 0..1) ослабляет негативные эффекты
враждебной ворожбы: множители дохода/армии приближаются к 1, а ежеходная
потеря стабильности уменьшается пропорционально.

`institution_funding` хранит уровни финансирования ведомств (0–3 по
умолчанию из `institutions.json → funding`). `ensure_funding()` заполняет
пропущенные ключи, отбрасывает неизвестные и ограничивает значения
диапазоном; `from_dict()` принимает старые сохранения без этого поля и
добавляет уровни по умолчанию. `army_power()` учитывает `army_power_bonus`
ведомств, `mana_regen()` — бонус от `wellbeing` и `prestige`, а
`end_turn()` каждый ход списывает `total_expenses() = (army_upkeep +
funding_upkeep) - expense_saving` и пишет об этом в доклады. Экономия
ограничена `max_expense_reduction` из JSON. `to_dict()`/`from_dict()`
сериализуют уровни и проверяют их диапазон и тип.

`demography` хранит `DemographyState` отдельно от `Metrics` (поля `Metrics`
остаются ровно `money`/`manpower`/`mana`): половозрастные группы
`sex_age`, распределения `intelligence` и `strength`, грамотность,
учащихся, спортсменов, коэффициенты `study`/`sport`, рождения, смерти,
естественное движение и ставки. `ensure_demography()` синхронизирует
демографию с `metrics.total_manpower`, `demography_summary()` отдаёт
числовые показатели, а `demography_context()` — строковые ключи для
шаблонов ведомств. `end_turn()` вызывает `demography.tick()` вместо
ручного прироста людей, а `recruit()`/`disband()` —
`refresh_population()`. Старые сейвы без раздела `demography` мигрируют
через `initial_state_from_total(metrics.total_manpower)`, новые —
сериализуются и строго проверяются.

`projects` хранит записи строек по провинциям
(`province_key → building_key → {turns_left, target}`), а `project_target` —
выбранную державу для враждебных проектов. `ensure_projects()` чистит старые
сейвы (неизвестные провинции и ключи, сроки вне диапазона) и достраивает
цель по умолчанию, а `from_dict()` строго проверяет поле через
`projects.validate_projects()`. Завершённые проекты игрока влияют на
`tax_income_preview()`/`nation_income()` (`income_percent`),
`mana_regen()` (`mana_regen`), `army_power()` (`army_power_percent`),
`expense_reduction_fraction()` (`expense_reduction`),
`raid_damage_reduction()` (`raid_reduction`), прирост людей в `end_turn()`
(`manpower_per_turn`) и враждебные эффекты `enemy_income_reduction`,
`enemy_army_reduction` (`nation_income()`, `effective_nation_army()`) и
`enemy_stability_per_turn` (`tick_projects()`). Потолки суммирования заданы
в `configs/projects.json → rules`.

Инфляция золотых цен описана блоком `configs/projects.json → inflation` и
вычисляется в `game/politics/projects/inflation.py` из текущего состояния:
`gold_pressure = max(0, money - free_gold) / gold_step * gold_step_rate`,
`project_pressure = завершённые проекты * project_rate`,
`manpower_pressure = max(0, total_manpower - free_manpower) / manpower_step * manpower_step_rate`,
итог ограничен `max_inflation`, множитель равен `1 + итог` (на старте 1.0).
`inflated_money()`/`inflated_price()` применяют инфляцию только к золотой
части цены (мана не меняется); `GameState` предоставляет те же расчёты
методами `inflation_parts()`, `inflation_rate()`, `inflation_multiplier()`,
`inflated_money()` и `inflated_price()`. Инфляция учитывается при проверке
средств, списании, подписях и сообщениях для проектов (`project_price`,
`cost_text(building, state)`, `project_block_reason`, `build_project`),
найма боевых единиц (`recruit_block_reason`, `recruit`), формирований
(`formation_block_reason`, `create_formation`, `formation_cost(def, state)`),
академий (`academy_block_reason`, `open_academy`) и развития провинций
(`develop_cost`, `build_block_reason`, `develop_province`).

```python
@dataclass
class GameState:
    nation_name: str
    turn: int
    tax_rate: float
    metrics: Metrics
    army: dict[str, int]
    provinces: list[Province]
    log: list[str]
    reports: list[str]
    used_spells: set[str]
    active_effects: list[ActiveEffect]
    spell_target: str
    nations: dict[str, ForeignNation]
    strategy: dict[str, int]
    strategy_target: str
    institution_funding: dict[str, int]
    projects: dict[str, dict[str, dict[str, object]]]
    project_target: str
    military_seeded: bool
    unit_instances: list[UnitInstance]
    formations: list[Formation]
    officer_pool: dict[str, int]
    academies: dict[str, dict[str, object]]
    battles: list[dict[str, object]]
    demography: DemographyState
    active_laws: list[LawAct]
    law_bills: list[LawBill]
    enacted_laws: list[PoliticalAct]
    review_decrees: list[PoliticalAct]
    active_decrees: list[PoliticalAct]
    overturned_decrees: list[PoliticalAct]
    support_people: dict[str, float]
    support_institutions: dict[str, float]
    faction_discontent: dict[str, float]
    active_faction_debuffs: list[str]
    coup_attempted_factions: list[str]
    last_coup_attempt: CoupAttempt | None
    coup_rule_effects: dict[str, float]

    def ensure_magic(self) -> None
    def ensure_strategy(self) -> None
    def ensure_funding(self) -> None
    def ensure_projects(self) -> None
    def ensure_military(self) -> None
    def ensure_demography(self) -> None
    def ensure_support(self) -> None
    def ensure_politics(self) -> None
    def ensure_faction_state(self) -> None
    def support_value(self, key: str) -> float
    def adjust_support(self, key: str, delta: float) -> float
    def support_recalculation_due(self) -> bool
    def recalculate_support(self) -> list[str]
    def political_action_block_reason(self, action_key: str, mode: str) -> str
    def enact_political_action(
        self, action_key: str, mode: str = "decree"
    ) -> tuple[bool, str]
    def review_political_decrees(self) -> list[str]
    def political_action_section(self, action_key: str) -> str
    def political_rule_effects(self) -> dict[str, float]
    def political_rule_effect(self, rule: str) -> float
    def law_bill_block_reason(self, law_key: str, kind: str = "enact") -> str
    def propose_law(self, law_key: str) -> tuple[bool, str]
    def repeal_law(self, law_key: str) -> tuple[bool, str]
    def review_law_bills(self) -> list[str]
    def faction_discontent_value(self, key: str) -> float
    def faction_discontents(self) -> dict[str, float]
    def faction_debuff_for(self, key: str) -> FactionDebuff | None
    def faction_debuffs(self) -> tuple[FactionDebuff, ...]
    def faction_level(self, key: str) -> str
    def faction_effect_multiplier(self, effect: str) -> float
    def faction_effect_bonus(self, effect: str) -> float
    def political_stability_per_turn(self) -> float
    def current_coup_risk(self) -> tuple[str, float] | None
    def coup_probability_for(self, faction_key: str) -> float
    def resolve_coup_if_due(self) -> list[str]
    def faction_state_report_lines(self) -> list[str]
    def demography_summary(self) -> dict[str, Any]
    def demography_context(self) -> dict[str, str]
    def strategy_spent(self) -> int
    def date_label(self) -> str
    def player_provinces(self) -> list[Province]
    def foreign_nations(self) -> list[ForeignNation]
    def nation_state(self, key: str) -> ForeignNation | None
    def nation_provinces(self, key: str) -> list[Province]
    def nation_population(self, key: str) -> int
    def nation_income(self, key: str) -> int
    def effective_nation_army(self, key: str) -> int
    def strongest_foreign(self) -> ForeignNation | None
    def get_province(self, key: str) -> Province | None
    def tax_income_preview(self) -> int
    def army_upkeep(self) -> int
    def funding_upkeep(self) -> int
    def academy_upkeep(self) -> int
    def ministry_effects(self) -> dict[str, float]
    def ministry_army_bonus(self) -> float
    def ministry_mana_bonus(self) -> int
    def expense_reduction_fraction(self) -> float
    def gross_expenses(self) -> int
    def expense_saving(self) -> int
    def total_expenses(self) -> int
    def net_income(self) -> int
    def army_power(self) -> int
    def mana_regen(self) -> int
    def develop_cost(self, province: Province) -> int
    def build_block_reason(self, province: Province) -> str
    def develop_province(self, key: str) -> tuple[bool, str]
    def construction_sites(self) -> list[Province]
    def tick_construction(self) -> list[str]
    def set_tax_rate(self, value: float) -> None
    def recruit_block_reason(self, unit_key: str, count: int = 1) -> str
    def recruit(self, unit_key: str, count: int = 1) -> tuple[bool, str]
    def disband(self, unit_key: str) -> tuple[bool, str]
    def active_effects_for(self, target: str | None = None) -> list[ActiveEffect]
    def effect_active(self, spell_key: str, target: str | None = None) -> bool
    def spell_block_reason(self, spell_key: str, target: str | None = None) -> str
    def cast_spell(self, spell_key: str, target: str | None = None) -> tuple[bool, str]
    def end_turn(self) -> list[str]
    def to_dict(self) -> dict[str, object]
    @classmethod
    def from_dict(cls, data: dict[str, object]) -> GameState
```

Доменные функции принимают `GameState` явно и не хранят глобального
состояния:

```python
# game/agents/ai.py
def evaluate_actions(state: GameState, nation_key: str) -> list[AiAction]
def choose_action(state: GameState, nation_key: str) -> AiAction | None
def apply_action(state: GameState, nation_key: str, action: AiAction) -> str
def run_ai_turns(state: GameState) -> list[str]

# game/agents/diplomacy.py
def actions_for(state: GameState, nation_key: str) -> list[DiplomacyAction]
def find_action(state: GameState, nation_key: str, action_key: str) -> DiplomacyAction | None
def perform_action(state: GameState, nation_key: str, action_key: str) -> tuple[bool, str]
def tick_diplomacy(state: GameState) -> list[str]

# game/politics/strategy.py
def allocate(state: GameState, key: str, delta: int) -> tuple[bool, str]
def cost_text(key: str) -> str
def set_target(state: GameState, key: str) -> tuple[bool, str]
def apply_strategy_orders(state: GameState) -> list[str]

# game/politics/decisions.py
def available_decisions(state: GameState) -> list[Decision]
def enabled_decisions(state: GameState) -> list[Decision]
def execute_decision(state: GameState, decision: Decision) -> tuple[bool, str]

# game/campaign/story.py
def intro_slides(state: GameState) -> list[Slide]
def report_slides(state: GameState) -> list[Slide]
def turn_slides(state: GameState) -> list[Slide]

# game/politics/projects/ (фасад; catalog.py, inflation.py, operations.py)
DEFAULT_PROJECTS_DATA: dict[str, Any]
CATALOG: ProjectCatalog

def price_text(money: int, mana: int) -> str
def project_price(state: GameState, building: ProjectBuilding) -> tuple[int, int]
def cost_text(
    building: ProjectBuilding, state: GameState | None = None
) -> str
def completed_project_count(state: GameState) -> int
def inflation_parts(state: GameState) -> dict[str, float]
def inflation_rate(state: GameState) -> float
def inflation_multiplier(state: GameState) -> float
def inflated_money(state: GameState, base_cost: int) -> int
def inflated_price(
    state: GameState, money: int, mana: int
) -> tuple[int, int]
def turns_text(building: ProjectBuilding) -> str
def effect_text(building: ProjectBuilding) -> str
def active_records(state: GameState) -> Iterator[tuple[ProjectBuilding, dict[str, Any]]]
def player_effect(state: GameState, name: str) -> float
def enemy_effect(state: GameState, target: str, name: str) -> float
def manpower_gain(state: GameState) -> dict[str, int]
def completed_keys(state: GameState) -> set[str]
def completed_count(state: GameState) -> int
def building_record(
    state: GameState, province_key: str, building_key: str
) -> dict[str, Any] | None
def project_status(state: GameState, province_key: str, building_key: str) -> str
def normalize_projects(
    raw: Any, province_keys: set[str]
) -> dict[str, dict[str, dict[str, Any]]]
def validate_projects(
    raw: Any, province_keys: set[str]
) -> dict[str, dict[str, dict[str, Any]]]
def project_block_reason(
    state: GameState,
    building_key: str,
    province_key: str,
    target: str | None = None,
) -> str
def build_project(
    state: GameState,
    building_key: str,
    province_key: str,
    target: str | None = None,
) -> tuple[bool, str]
def tick_projects(state: GameState) -> list[str]
def project_growth_events(state: GameState) -> list[str]
def build_context(state: GameState) -> dict[str, str]
```

## Конфиги и валидация

```python
class ConfigLoader:
    def __init__(self, directory: str | Path | None = None) -> None
    @property
    def directory(self) -> Path
    def warnings(self) -> tuple[str, ...]
    def reset_warnings(self) -> None
    def warn(self, message: str) -> None
    def load(
        self,
        name: str,
        default: Mapping[str, Any],
        *,
        directory: str | Path | None = None,
    ) -> dict[str, Any]
    def load_validated(
        self,
        name: str,
        default: Mapping[str, Any],
        parser: Callable[[dict[str, Any]], T],
        *,
        fallback_note: str = "Используются встроенные данные.",
        directory: str | Path | None = None,
    ) -> T
```

`load_validated` — единственная точка отката: ошибка парсера превращается в
предупреждение, после чего разбирается встроенный `default`. Модульные
`load_config`/`load_validated`/`warnings` — фасад загрузчика по умолчанию.

Упакованные снимки читает отдельная функция; `load_shipped` дополнительно
накладывает `configs/<name>.json` поверх снимка и проверяет результат:

```python
# game/core/content.py
def load_packaged(name: str) -> dict[str, Any]
def load_shipped(
    name: str,
    parser: Callable[[dict[str, Any]], Any] | None = None,
) -> dict[str, Any]
def deep_merge(base: Any, override: Any) -> Any
def config_dir() -> Path
def defaults_dir() -> Path
def read_json_object(path: str | Path) -> dict[str, Any]
```

Все модули контента берут `DEFAULT_*` через `load_packaged(name)` из
`game/defaults/<name>.json`, а действующие данные — через `load_validated`.
`game/world/mapdata.py`, `game/campaign/state/` (`_DEFAULT_PROVINCES_DATA`) и
`game/world/settlements.py` (`DEFAULT_SETTLEMENTS_DATA`) дополнительно используют
`load_shipped`: их `DEFAULT_*` совпадает с валидным `configs/*.json` и
одновременно служит безопасным фоллбеком. Снимки `game/defaults/` и
`configs/` для встроенного набора синхронны (`tests/test_content.py`).

```python
# game/world/mapdata.py
DEFAULT_MAP: dict[str, Any]
MAP: dict[str, Any]
CANVAS_W: int
CANVAS_H: int
REGION_SHAPES: dict[str, list[tuple[float, float]]]
CAPITAL_ANCHORS: dict[str, tuple[float, float]]
ROADS: tuple[tuple[str, str], ...]
LAND_SHAPES: tuple[list[tuple[float, float]], ...]
LAND_HOLES: tuple[list[tuple[float, float]], ...]
RIVERS: tuple[tuple[tuple[float, float], ...], ...]
SEA_LABELS: tuple[tuple[str, float, float], ...]
```

Парсер `_parse_map` проверяет типы, диапазоны и наличие всех держав.
Пропуски региона или столицы у новой державы не блокируют импорт:
`region_shapes` и `capital_anchors` могут быть неполными, а пропуски
выявляет `python -m game.map_audit`.

### Расширяемость контента

| Сущность | Данные | Необязательные ассеты | Кодовый контракт |
|---|---|---|---|
| Держава | `nations.json` + `map.json` + `provinces.json` | `Nation.coat/icon/sprite` | владелец должен существовать в `NationOrder` |
| Провинция | `provinces.json` | — | `terrain` из `rules.terrain`, `tier` из `rules.settlements.tiers` |
| Поселение | `settlements.json` | — | ссылки на провинцию/державу и `tier` |
| Боевая единица | `units.json` | `UnitType.icon` | отдельный юнит, а не подразделение; `manpower_cost` — ненулевой набор сумм по одному или нескольким сословиям из `rules.manpower.order` (найм `count` единиц списывает `amount * count` по каждому сословию); обязательна цена `money_cost`/`mana_cost` (не оба нулевые); боевые/RPS-поля `domain` (`land`/`sea`/`air`), `placement`, `unit_class` из `military.json → rps_classes`, `attack`, `defense`, `advantage`, `weakness`, `specificity` |
| Подразделение | `military.json → formations` | `FormationType.icon` | ключ в `formations_order`; `domain` `land`/`sea`/`air`; `base` (базовое) или `child_type` (составное со ссылкой на существующий тип); `optimal_min`/`optimal_max`, `max_soldiers_per_nco`; обязательна цена `money_cost`/`mana_cost` (не оба нулевые) |
| Военный округ | `military.json → districts` | — | ровно один округ на провинцию; `province` существует в `provinces.json`; стартовые формирования и гарнизоны — в `starting_formations` / `garrisons`; `adjacency` симметрична |
| Академия | `military.json → academies` | `AcademyDef.icon` | ключ в `academies_order`; `province` существует; `money_cost`/`mana_cost` (не оба нулевые), `upkeep >= 1`, `cycle_turns >= 1`, `officers_per_cycle`/`generals_per_cycle >= 0` |
| Военная система | `military.json` | `screen.tabs[].icon`, `formations[].icon`, `academies[].icon` | `screen`, `rules` (`squad_staff_size`, `redeploy_money_cost`/`redeploy_mana_cost`, имена), `modifiers` (пороги возраста/боёв, множители `recruit`/`soldier`/`nco`/`officer`/`general`), `readiness` (7 категорий `noncombatant`/`civilian`/`militia`/`recruit`/`cadre`/`soldier`/`warrior`: `order`, `labels`, `descriptions`, `weights` с суммой 1.0, `army_weight`, `graduate_weight`, `battle_weight`, `warrior_battles_more_than`), `statuses` (`insufficient`/`optimal`/`excess`), `rps` (`classes`, `advantage_multiplier`/`weakness_multiplier`/`neutral_multiplier`), `placement` (`land`/`small_ship`/`capital_ship`/`aircraft_land`/`aircraft_water`/`aircraft_carriers`), `battle` (потери, защита рельефа, сообщения) |
| Заклинание | `spells.json` | `Spell.icon`, `SpellCategory.icon` | категория из `category_order` (`prayer`, `ritual`, `curse`, `sorcery`); `cost > 0`; `effect` содержит `modifiers` (бафф игрока или дебафф соседа) и/или `instant` (только проклятия/ворожба); молитва — `duration >= 1` без `upkeep`/`residual_turns`; ритуал и ворожба — `duration >= 1`, `upkeep >= 1`, `residual_turns >= 1`; проклятие — обязательный `instant` |
| Штаб | `strategy.json` | `icons` → `STRATEGY_ICON_FILES` | направление — ключ в `keys` + обязательные секции; `costs` (`money_cost`/`mana_cost`, не оба нулевые) и `cost_text`; эффекты `money_per_order`, `mana_per_order`, `relation_per_order`, `manpower_per_order`, `raid_reduction` |
| Решения | `decisions.json` | `category_icons` → `CATEGORY_ICONS`, `purchase.items[].icon` | секции `tax/develop/recruit/spell/funding/purchase`; налоги платные (`tax.money_cost`/`mana_cost`), изменение финансирования — `funding.money_cost`/`mana_cost` (не оба нулевые), указы — `purchase.items` с ценой > 0 и эффектом `money`/`mana`/`manpower`/`population_loss`; названия категорий и порядок произвольны |
| Проекты | `projects.json` | `tabs[].icon`, `buildings[].icon` | `screen` (`title`, `subtitle`, подсказки и форматы), вкладки с `kind` (`buildings` «Строения»/`actions` «Действия»/`recruitment` «Наём») и `hint`; 146 проектов в `buildings` + `groups[].buildings`, у групп обязательна привязка `tab`; `target` `self`/`enemy`; `kind` `building`/`action` (совпадает с видом окна); `money_cost`/`mana_cost` (не оба нулевые); `build_turns` 1..`rules.build_turns_max`; эффекты `income_percent`, `mana_regen`, `birth_rate_bonus`, `death_rate_reduction`, `literacy_bonus`, `army_power_percent`, `expense_reduction`, `raid_reduction`, `manpower_per_turn` (для `self`) и `enemy_income_reduction`, `enemy_army_reduction`, `enemy_stability_per_turn` (для `enemy`); потолки — `rules.max_*` (`max_birth_rate_bonus`, `max_death_rate_reduction`, `max_literacy_bonus`); инфляция — `inflation` (`free_gold`, `free_manpower`, `gold_step > 0`, `gold_step_rate`, `project_rate`, `manpower_step >= 1`, `manpower_step_rate`, `max_inflation`); вкладка «Наём» использует `units.json` |
| Дипломатия | `diplomacy.json` | `icons` → `ACTION_ICONS` | действия `gift/trade/truce/tribute` |
| UtilityAI | `ai.json` | — | действия `develop/recruit/tax/fortify/raid` |
| История | `story.json` | `council_coats` | секции `reports`, 5 тревог и 5 советов; слайды `intro.slides` произвольны, необязательное `image` — путь к картинке в `assets/` (например, `story/prologue_01.png`) |
| Правила | `rules.json` | — | фиксированные ключи шаблонов, которые читает код; `army.starting` — стартовые полки, `army.recruit_quantity` — `label`, `placeholder`, `min`/`max`/`step`/`default`, `decrease_label`/`increase_label`, `scale_hint_format` для поля количества найма; `army.screen` — `title`, `units{title,icon}`, `manpower{title,icon}`, `scroll_hint`, `camp_title`, `manpower_unit`, `manpower_note`, `recruit_label`, `disband_label`, `summary{...}`, `poster{...}`, `cost{...}` для экрана «Армия»; `reasons.invalid_quantity` — причина отказа при некорректном количестве; `turn_events` включает `ministry_upkeep`, `expense_saving`, `ministry_mana` |
| Советник (FSM) | `council.json` | — | `screen`, `greeting`, `initial_state`, `fallback`, `scenarios`, `states`, `global_transitions`; цели переходов и `entry` должны существовать в `states`; условия `when` — `key/op/value`; тексты — шаблоны `game.core.content.render` |
| Ведомства | `institutions.json` | `tabs[].icon`, `groups[].cards[].icon` | `screen` (`title` и 7 текстов), `funding` (`min_level`/`max_level`/`initial_level`, `max_expense_reduction`, `mana_per_wellbeing`, `mana_per_prestige`, `effect_order`, подписи и форматы, `decrease_label`/`increase_label`/`step_cost_format`), `initial_tab`, `tabs` с `key/title/groups`; группы `title/description/columns` (1–3)/`cards`; карточки `key/name/description`, необязательные `subtitle/icon/facts`, `stats` (список `{label, value}` с демографическими шаблонами) и `funding: {upkeep > 0, effects}` с эффектами из `army_power_bonus/wellbeing/prestige/expense_reduction`; ключи вкладок и карточек уникальны; шаблоны — `game.core.content.render` с контекстом FSM плюс `capital`, `clergy` и демография |
| Политика | `politics.json` | `support.people[].icon`, `support.institutions[].icon`, `actions.items[].icon` | `screen` (все тексты экрана политики), `support` (`min`/`max`, форматы, `people_order`/`institution_order`, `people`/`institutions` с иконками, стартовыми значениями и весами в сумме 1.0, `recalculation`: `period_turns`, `period_years`, `equal_votes`, `support_threshold`, `max_shift`, `shift_divisor`, `institutions` — только `elected`, `action_only_institutions` — остальные), `factions` (`discontent_min`/`max`/`discontent_source`, `order`, `thresholds`, `items` с `support_key`, порогами `unrest`/`discontent`/`extreme` и лестницей `debuffs` с эффектами `income_multiplier`/`army_power_multiplier`/`mana_regen_bonus`/`stability_per_turn`, `texts`), `actions` (`order`, `items`: `key`, `name`, `description`, `icon`, `money_cost`/`mana_cost` не оба нулевые, `modes` `decree`/`law`, `decree_allowed` и `law_required` согласованы с `modes`, `unconstitutional_risk` 0..1, `review_turns` 0 без риска или в диапазоне суда, `effects.support`/`effects.rules`), `court` (`review_turns_default/min/max`, `decision_salt`, `decision_precision`, `risk_min`/`max`, `overturn_money_penalty`, `overturn_support`, `status_labels`, `decision_texts`), `coup` (`extreme_discontent`, `trigger_margin`, `probability` с `base`/`discontent_weight`/`funding_key`/`funding_min`/`funding_max`/`funding_weight`/`other_support_weight`/`min`/`max`, `other_support_weights` в сумме 1.0, `success`/`failure` с `message_key`, поддержкой и правилами `income_percent`/`expense_reduction`/`army_power_percent`/`mana_regen`/`stability_per_turn`/`birth_rate_bonus`), `reasons`, `messages`; ключи и иконки действий уникальны, лимит повторов иконок — `≤2` в разделе (глобального лимита нет); `tests/test_politics*.py` |
| Законы | `laws.json` | `sections.items[].icon`, `laws.items[].icon` | `screen` (все тексты экрана законов), `sections` (`order` из `economic`/`military`/`social`, `items` с подписями, описаниями и иконками), `laws` (`order`, `items`: `key`, `section`, `name`, `summary`, `description`, `icon`, `money_cost`/`mana_cost` и `repeal_money_cost`/`repeal_mana_cost` не оба нулевые, `introduction_risk`/`repeal_risk` 0..1, `review_turns`/`repeal_review_turns` 0 без риска либо в диапазоне `politics.json → court`, `effect_text`, `effects.rules` из `income_percent`/`expense_reduction`/`mana_regen`/`manpower_growth_percent` и `effects.unit_modifiers` из `attack_percent`/`defense_percent`/`power_percent` для существующих родов войск), `initial_active` без повторов и неизвестных ключей, `reasons`, `messages`; ключи уникальны, лимит повторов иконок — `≤2` в разделе (глобального лимита нет); `tests/test_laws.py` |
| Демография | `demography.json` | — | `age_groups` (`order/labels/short_labels/min_age/shares/military_allowed/transition_per_turn/mortality_weights`), `sexes` (`order/labels/shares/birth_shares`), `intelligence`/`strength` (`order/labels/descriptions/gaussian` с `mean/sigma/thresholds`, `multipliers`), `demography` (базовые ставки и поправки от `social_welfare`/`healthcare`/`education`, `birth_rate_per_development`, `death_rate_reduction_per_development`, `development_base`), `education` (детерминированная грамотность от `education`/развития/`literacy_bonus` — `base_literacy`, `max_literacy`, `literacy_per_education_level`, `literacy_per_development`; учащиеся, спортсмены, коэффициенты), `literacy` (`order` из 7 категорий, `labels`, `descriptions`, `weights` с суммой 1.0, `progress_gain` с неотрицательным итогом `weights + progress_gain`), `composition` (`age_order`, `sex_order`, `step`, `presets.sex/age` с суммой 100), `formats`, `messages`; доли возрастов/полов в сумме 1.0, пороги возрастают, дети не входят в `military_allowed` и `composition.age_order` |

Соответствия ассетов в конфигах имеют приоритет над встроенными картами
`game/presentation/assets.py`; при отсутствии значения экран использует встроенную карту
или плейсхолдер.

## Ошибки и контракты

Все проверки бросают `ValueError` с русским контекстом. `NaN`, `Infinity`
и `bool` вместо числа отклоняются.

## Хранение

```python
class SaveRepository:
    def __init__(self, directory: str | Path | None = None) -> None
    @property
    def directory(self) -> Path
    def path(self, slot: str) -> Path
    def list(self) -> list[SaveInfo]
    def get(self, slot: str) -> SaveInfo | None
    def latest(self) -> SaveInfo | None
    def save(self, state: GameState, slot: str, *, phase: str = "map",
             intro_seen: bool = True) -> SaveInfo
    def load(self, slot: str) -> LoadedGame
    def delete(self, slot: str) -> bool
    def autosave(self, state: GameState, *, phase: str = "map") -> SaveInfo

class SettingsStore:
    def __init__(self, path: str | Path | None = None) -> None
    def load(self) -> Settings
    def save(self, settings: Settings) -> bool
```

`SaveRepository` и `SettingsStore` разрешают стандартный путь лениво, поэтому
`PEPEL_DATA_DIR` можно менять между вызовами. Модульные функции в
`game/campaign/saves.py` и `game/core/settings.py` — фасады над экземплярами по умолчанию.

```python
# game/core/storage.py
def data_dir() -> Path
def saves_dir() -> Path
def settings_path() -> Path
def write_json_atomic(path: Path, payload: Any) -> None
```

`write_json_atomic` пишет временный файл и заменяет цель через `os.replace`;
при ошибке временный файл удаляется. Раздел сохранения `state` включает
политические акты, шкалы поддержки, расчётные поля фракций и `coup`
(`attempted_factions`, `last_attempt`, `rule_effects`), а также законы
(`active_laws`, `law_bills`); `from_dict()` принимает старые сейвы без них
и валидирует поля через `game/politics/actions.py`,
`game/politics/factions/coup.py` и `game/politics/laws/state.py`.

## FSM-советник

```python
@dataclass(frozen=True)
class FsmCondition:
    key: str
    op: str
    value: float | str
    def matches(self, context: Mapping[str, Any]) -> bool

@dataclass(frozen=True)
class FsmLine:
    text: str
    when: FsmCondition | None = None
    def render(self, context: Mapping[str, Any]) -> str | None

@dataclass(frozen=True)
class FsmTransition:
    target: str
    keywords: tuple[str, ...]
    label: str = ""
    def matches(self, text: str) -> bool

@dataclass(frozen=True)
class FsmScenario:
    key: str
    label: str
    entry: str
    keywords: tuple[str, ...]
    description: str = ""
    def transition(self) -> FsmTransition
    def matches(self, text: str) -> bool

@dataclass(frozen=True)
class FsmState:
    key: str
    label: str
    lines: tuple[FsmLine, ...]
    transitions: tuple[FsmTransition, ...]
    def reply(self, context: Mapping[str, Any]) -> str
    def match(self, user_text: str) -> FsmTransition | None

@dataclass(frozen=True)
class FsmCatalog:
    screen: dict[str, str]
    greeting: str
    initial_state: str
    scenarios: tuple[FsmScenario, ...]
    states: dict[str, FsmState]
    global_transitions: tuple[FsmTransition, ...]
    fallback: str
    def state(self, key: str) -> FsmState
    def scenario_for(self, entry: str) -> FsmScenario | None

class FiniteStateMachine:
    def __init__(self, catalog: FsmCatalog = CATALOG) -> None
    @property
    def state(self) -> FsmState
    @property
    def is_initial(self) -> bool
    def reset(self) -> str
    def options(self) -> list[tuple[str, FsmTransition]]
    def choose(self, transition: FsmTransition,
               context: Mapping[str, Any]) -> str
    def handle(self, user_text: str,
               context: Mapping[str, Any]) -> str

def build_context(state: GameState) -> dict[str, str]
```

`CATALOG` загружается через `load_validated("council", DEFAULT_COUNCIL_DATA,
_parse_catalog)`: `configs/council.json` накладывается на упакованный снимок,
проверяется на обязательные поля, известные ключи, уникальность сценариев и
существование целей всех переходов; при ошибке пишется предупреждение и
используется снимок. Поиск фразы: сначала переходы текущего состояния, затем
входные сценарии, затем `global_transitions`; при отсутствии совпадения
возвращается `fallback` без смены состояния. Тексты строк и `fallback`
подставляют показатели из `build_context` через `game.core.content.render`;
условия `when` сравнивают числовые показатели (или другой показатель, если
`value` — строка). Модуль не зависит от pygame, а экран `council.py` лишь
строит кнопки из `options()`, отправляет ввод в `handle()` и рисует журнал
сообщений и текущий шаг.

## Ключевые ведомства

```python
@dataclass(frozen=True)
class FundingRules:
    min_level: int
    max_level: int
    initial_level: int
    max_expense_reduction: float
    mana_per_wellbeing: float
    mana_per_prestige: float
    effect_order: tuple[str, ...]
    effect_labels: dict[str, str]
    effect_formats: dict[str, str]
    effects_separator: str
    funding_label: str
    effect_label: str
    level_format: str
    upkeep_format: str
    funded_format: str
    free_label: str
    no_effect_label: str
    decrease_label: str
    increase_label: str
    step_cost_format: str

@dataclass(frozen=True)
class InstitutionFunding:
    upkeep: int
    effects: dict[str, float]
    def upkeep_for(self, level: int) -> int

@dataclass(frozen=True)
class InstitutionFact:
    label: str
    value: str
    def render(self, context: Mapping[str, Any]) -> tuple[str, str]

@dataclass(frozen=True)
class InstitutionCard:
    key: str
    name: str
    subtitle: str
    icon: str
    description: str
    facts: tuple[InstitutionFact, ...]
    stats: tuple[InstitutionFact, ...] = ()
    funding: InstitutionFunding | None = None
    def rendered(
        self,
        context: Mapping[str, Any],
        funding_level: int | None = None,
    ) -> dict[str, Any]

@dataclass(frozen=True)
class InstitutionGroup:
    title: str
    description: str
    columns: int
    cards: tuple[InstitutionCard, ...]

@dataclass(frozen=True)
class InstitutionTab:
    key: str
    title: str
    subtitle: str
    icon: str
    summary: str
    groups: tuple[InstitutionGroup, ...]

@dataclass(frozen=True)
class InstitutionCatalog:
    screen: dict[str, str]
    funding: FundingRules
    initial_tab: str
    tabs: tuple[InstitutionTab, ...]
    def tab(self, key: str) -> InstitutionTab
    @property
    def tab_keys(self) -> tuple[str, ...]
    def funded_cards(self) -> tuple[InstitutionCard, ...]
    def card(self, key: str) -> InstitutionCard | None

def default_funding_levels() -> dict[str, int]
def clamp_funding_level(level: int) -> int
def funding_upkeep(levels: Mapping[str, int]) -> int
def funding_effects(levels: Mapping[str, int]) -> dict[str, float]
def funding_mana_bonus(levels: Mapping[str, int]) -> int
def funding_expense_reduction(levels: Mapping[str, int]) -> float
def funding_effect_text(card: InstitutionCard, level: int | None = None) -> str
def funding_card_facts(card: InstitutionCard, level: int) -> list[tuple[str, str]]
def build_context(state: GameState) -> dict[str, str]
```

`CATALOG` загружается через `load_validated("institutions",
DEFAULT_INSTITUTIONS_DATA, _parse_catalog)`: `configs/institutions.json`
накладывается на снимок `game/defaults/institutions.json`, проверяется на
обязательные и неизвестные поля, уникальность вкладок и карточек и
существование `initial_tab`; при ошибке пишется предупреждение и
используется снимок. `build_context` расширяет контекст
`game.agents.fsm.build_context` ключами `capital` (название столицы игрока или `—`),
`clergy` (численность духовенства с пробелами между разрядами) и
показателями `demography.build_context(state)`. Необязательный блок
`stats` карточки рисуется после фактов; `_card_height()` и `_card_rows()`
учитывают его строки, чтобы кнопки финансирования оставались внизу
карточки.
Экран `InstitutionsScreen` строит кнопки вкладок сверху, показывает сводку
и прокручиваемые карточки; `_layout()` возвращает группы и прямоугольники
карточек динамической высоты, `_scroll_track`/`_scroll_to_pos` обслуживают
скроллбар. Для карточек с `funding` экран передаёт в `rendered()` текущий
уровень из `state.institution_funding`, поэтому к фактам добавляются строки
«Финансирование» и «Эффект»; блок `stats` рисуется отдельными золотистыми
строками. `_build_tabs()` считает ширину вкладок по безопасным полям рамки,
значку и жирному шрифту, при необходимости уменьшая кегль.

На каждой карточке с `funding` экран рисует кнопки `− Уменьшить` и
`+ Увеличить` (`funding_buttons`, подписи из `funding.decrease_label` и
`funding.increase_label`) и цену шага (`funding.step_cost_format`).
`_refresh_funding()` собирает платные решения `funding:*` из
`available_decisions()`, а `_hit_funding_button()`/`_change_funding()`
выполняют нажатое решение через `execute_decision()` и показывают
уведомление; недоступные при нехватке денег или на границе уровня кнопки
блокируются. Те же решения раздела `funding` (`funding:<key>:up` и
`funding:<key>:down`) остаются в списке «Решения → Ведомства»: разово
списывается `decisions.json → funding.money_cost/mana_cost`, уровень
ограничивается `min_level`/`max_level`, а само содержание удерживается
каждый ход в `GameState.end_turn()`. Новое ведомство с блоком `funding`
автоматически получает уровень по умолчанию, кнопки на карточке, решения и
эффекты без правки Python. Подзаголовок экрана (`screen.state_hint`)
показывает общее содержание ведомств и экономию из контекста FSM.

## Имперские проекты

```python
@dataclass(frozen=True)
class ProjectBuilding:
    key: str
    name: str
    subtitle: str
    icon: str
    description: str
    target: str
    money_cost: int
    mana_cost: int
    build_turns: int
    effects: dict[str, Any]
    @property
    def is_enemy(self) -> bool

@dataclass(frozen=True)
class ProjectGroup:
    title: str
    description: str
    columns: int
    buildings: tuple[str, ...]

@dataclass(frozen=True)
class ProjectTab:
    key: str
    title: str
    subtitle: str
    icon: str
    summary: str
    hint: str
    kind: str

@dataclass(frozen=True)
class ProjectCatalog:
    screen: dict[str, str]
    rules: ProjectRules
    messages: dict[str, str]
    reasons: dict[str, str]
    initial_tab: str
    tabs: tuple[ProjectTab, ...]
    groups: tuple[ProjectGroup, ...]
    buildings: dict[str, ProjectBuilding]
    def tab(self, key: str) -> ProjectTab
    @property
    def tab_keys(self) -> tuple[str, ...]
    def tab_of_kind(self, kind: str) -> ProjectTab | None
    def groups_for(self, tab_key: str) -> tuple[ProjectGroup, ...]
```

`CATALOG` загружается через `load_validated("projects",
DEFAULT_PROJECTS_DATA, _parse_catalog)`: `configs/projects.json`
накладывается на снимок `game/defaults/projects.json`, проверяются
обязательные и неизвестные поля, уникальность ключей проектов и вкладок,
привязка каждой группы к окну `tab`, совпадение вида проекта `kind`
(`building`/`action`) с видом окна, принадлежность каждого проекта ровно
одной группе, цены, сроки, тип цели и потолки эффектов; при ошибке пишется
предупреждение и используется снимок.
`price_text(money, mana)` форматирует цену по `rules.cost_*_format`,
`cost_text(building, state)` (с состоянием — по инфлированной цене),
`turns_text` и `effect_text` строят подписи карточек, а
`build_project`/`project_block_reason`/`tick_projects` обслуживают стройку и
завершение. `inflation.py` считает разбивку инфляции (`inflation_parts`),
долю (`inflation_rate`), множитель (`inflation_multiplier`) и цены
(`inflated_money`, `inflated_price`); параметры строго проверяет
`_parse_inflation` из секции `inflation` (обязательные поля, `gold_step > 0`,
`manpower_step >= 1`, неотрицательные ставки и `max_inflation`). `ProjectsScreen` показывает вкладки из `CATALOG.tabs`: на
вкладке `kind == "buildings"` видны селекторы провинции и цели, а на
`kind == "recruitment"` они скрыты, сводка и список сдвигаются вверх
(`_sync_layout()`, `_show_selectors()`). На вкладке «Наём» над карточками
рисуется строка количества из `rules.json → army.recruit_quantity`
(`InputField` с цифровым вводом, кнопки «−»/«+», `captures_text`,
`handle_escape` и сброс при смене вкладки/входе/новой игре): выбранное число
передаётся в `state.recruit(key, count)` и `state.recruit_block_reason(key,
count)`, а карточки показывают масштабированные цену (с инфляцией), людей,
силу, содержание и причину. Та же строка используется на экране «Армия»
(`ArmyScreen`); клики по строке не попадают на карточки и кнопки найма.
Подсказка прокрутки берётся из `tab.hint` (если поле отсутствует в JSON — из
`screen.scroll_hint`), карточки строек имеют высоту 286 px, списки
прокручиваются колесом и скроллбаром, а кнопки «Построить»/«Нанять»,
кнопки шага и их динамические подписи проверяются `tests/test_ui_buttons.py`. `projects.build_context()` расширяет контекст
FSM полями `built_projects` и `total_projects`.

## Политика: акты, суд, поддержка, фракции и переворот

Модуль `game/politics/actions.py` загружает `configs/politics.json` через
`load_validated("politics", DEFAULT_POLITICS_DATA, _parse_catalog)` и
экспортирует `CATALOG: PoliticsCatalog`, `actions_for_mode(mode)`,
`initial_support_people()`, `initial_support_institutions()` и
`build_context(state)`. Парсер проверяет верхние ключи
(`screen/support/factions/actions/court/coup/reasons/messages`), полный
набор текстов экрана, платные цены действий, режимы, риск и сроки суда,
уникальность ключей и иконок действий, лимиты повторов иконок, порядок и
веса шкал поддержки, а также секции фракций и переворота. Секции
`factions` и `coup` разбираются пакетом `game/politics/factions/`
(`catalog.py`), поэтому проверка не зависит от pygame и не создаёт
циклических импортов. Ошибка любого уровня даёт предупреждение загрузчика
и откат на `game/defaults/politics.json`.

```python
@dataclass(frozen=True)
class SupportCategory:
    key: str
    label: str
    icon: str
    initial: float

@dataclass(frozen=True)
class SupportInstitution:
    key: str
    label: str
    icon: str
    initial: float
    elected: bool
    weights: dict[str, float]

@dataclass(frozen=True)
class RecalculationRules:
    period_turns: int
    period_years: int
    equal_votes: bool
    support_threshold: float
    max_shift: float
    shift_divisor: float
    institutions: tuple[str, ...]
    action_only_institutions: tuple[str, ...]

@dataclass(frozen=True)
class SupportRules:
    min: float
    max: float
    value_format: str
    delta_format: str
    people_order: tuple[str, ...]
    people: dict[str, SupportCategory]
    institution_order: tuple[str, ...]
    institutions: dict[str, SupportInstitution]
    recalculation: RecalculationRules

@dataclass(frozen=True)
class CourtRules:
    review_turns_default: int
    review_turns_min: int
    review_turns_max: int
    decision_salt: str
    decision_precision: int
    risk_min: float
    risk_max: float
    overturn_money_penalty: int
    overturn_support_people: dict[str, int]
    overturn_support_institutions: dict[str, int]
    status_labels: dict[str, str]
    decision_texts: dict[str, str]
    def roll(self, action_key: str, enacted_turn: int, review_turn: int) -> int
    def should_overturn(
        self, action_key: str, risk: float, enacted_turn: int, review_turn: int
    ) -> bool

@dataclass(frozen=True)
class PoliticalAction:
    key: str
    name: str
    description: str
    icon: str
    money_cost: int
    mana_cost: int
    modes: tuple[str, ...]
    decree_allowed: bool
    law_required: bool
    unconstitutional_risk: float
    review_turns: int
    people_support: dict[str, int]
    institution_support: dict[str, int]
    rule_effects: dict[str, float]

@dataclass(frozen=True)
class PoliticsCatalog:
    screen: dict[str, str]
    support: SupportRules
    factions: FactionRules
    actions: dict[str, PoliticalAction]
    action_order: tuple[str, ...]
    court: CourtRules
    coup: CoupRules
    reasons: dict[str, str]
    messages: dict[str, str]
    def action(self, key: str) -> PoliticalAction | None
    @property
    def action_keys(self) -> tuple[str, ...]

@dataclass(frozen=True)
class PoliticalAct:
    action: str
    mode: str
    enacted_turn: int
    review_turn: int = 0
    @property
    def definition(self) -> PoliticalAction | None
    def to_dict(self) -> dict[str, object]
    @classmethod
    def from_dict(cls, data: dict[str, object]) -> PoliticalAct
```

`actions_for_mode(mode)` возвращает кортеж действий, доступных в режиме
`decree`/`law`; `build_context(state)` добавляет в контекст шаблонов число
действующих актов, недовольных фракций и остальные значения для
`screen.state_hint`. В `game/politics/factions/catalog.py` определены
`FactionThresholds`, `FactionDebuff`, `FactionDefinition`, `FactionTexts`,
`FactionRules`, `CoupProbabilityRules`, `CoupOutcome` и `CoupRules`;
`parse_factions()`/`parse_coup()` проверяют ссылки на шкалы поддержки,
пороги, диапазоны эффектов, формулу вероятности, сумму весов слоёв и
наборы ключей исходов.

```python
# game/politics/factions/state.py
def clamp_discontent(value: float, rules: FactionRules) -> float
def discontent_for_support(
    rules: FactionRules, faction: FactionDefinition, support: float
) -> float
def active_debuff_for(
    faction: FactionDefinition, discontent: float
) -> FactionDebuff | None
def expected_faction_state(
    rules: FactionRules, support_people: Mapping[str, float]
) -> tuple[dict[str, float], list[str]]
class GameStateFactionsMixin:
    def ensure_faction_state(self) -> None
    def faction_discontents(self) -> dict[str, float]
    def faction_debuff_for(self, key: str) -> FactionDebuff | None
    def faction_level(self, key: str) -> str
    def current_coup_risk(self) -> tuple[str, float] | None
    def coup_probability_for(self, faction_key: str) -> float
    def resolve_coup_if_due(self) -> list[str]
    def faction_state_report_lines(self) -> list[str]

# game/politics/factions/coup.py
def coup_threshold(rules: CoupRules) -> float
def clamp_probability(value: float, rules: CoupProbabilityRules) -> float
def coup_probability(
    rules: CoupRules,
    factions: FactionRules,
    support_rules: Any,
    *,
    discontent: float,
    funding_level: object,
    support_people: Mapping[str, float],
) -> float
def coup_roll(faction: str, turn: int) -> float
def serialize_coup_state(...) -> dict[str, object]
def validate_coup_state(...) -> tuple[list[str], CoupAttempt | None, dict[str, float]]
```

Порядок хода политики в `GameState.end_turn()`: после увеличения `turn`
вызываются `review_political_decrees()` (судебные решения по указам с
наступившим `review_turn`), при `support_recalculation_due()` —
`recalculate_support()` (каждые 48 ходов, только выборные институты), затем
`resolve_coup_if_due()` (переворот при крайнем недовольстве, если фракция
ещё не пыталась в текущем кризисе) и `faction_state_report_lines()` +
`faction_debuff_report_line()` для докладов. Все события дописываются в
`log` и `reports`.

`PoliticalAct` хранится в `enacted_laws`, `review_decrees`,
`active_decrees` и `overturned_decrees`; `ensure_politics()` очищает
неизвестные и дублирующие записи старых сейвов. `PoliticalAct.to_dict()`
сохраняет `action`, `mode`, `enacted_turn`, `review_turn`; `from_dict()`
строго проверяет поля и сроки. Шкалы поддержки сериализуются как
`support.people`/`support.institutions`, а `factions.discontent`/`debuffs`
и раздел `coup` (`attempted_factions`, `last_attempt`, `rule_effects`)
проверяются при загрузке; расчётные значения фракций пересчитываются из
поддержки, поэтому старые сейвы без этих секций мигрируют безопасно.
Сохранение и загрузка не меняют детерминированные броски суда
(`CourtRules.roll()` — sha256 от соли, действия, ходов принятия и проверки)
и переворота (`coup_roll()` — sha256 от `coup:<faction>:<turn>`).

Экран `PoliticsScreen` (`game/screens/politics/support/screen.py`) — три
вкладки `TAB_KEYS = ("support", "factions", "coup")`; экран читает
`CATALOG` и живое состояние, ничего не кешируя о значениях. Без партии
вкладки заблокированы, `select_tab()` вызывает `no_game`; пустые данные
показывают `empty`; ассеты без файлов заменяются плейсхолдерами. Вкладка
Верховного Суда в ведомствах использует `CourtPanelMixin`
(`game/screens/realm/court.py`), который строит досье из
`review_decrees`/`overturned_decrees`/`active_decrees`/`enacted_laws`,
рисует статусы и решения из `court` и показывает уведомление о последнем
решении. Тесты: `tests/test_politics*.py` (каталог, фракции, поддержка,
суд, принятие, недовольство, переворот и UI), `tests/test_ui_buttons.py`,
`tests/test_data_driven.py`.

## Законы: разделы, законопроекты и Верховный Совет

Конфиг `configs/laws.json` (снимок `game/defaults/laws.json`) разбирается
пакетом `game/politics/laws/` (`catalog.py`, `effects.py`, `state.py` +
фасад `__init__.py`). `_parse_catalog` проверяет `screen`, `sections`
(`order` и `items`), `laws` (`order` и 51 закон), `initial_active`,
`reasons` и `messages`: непустые тексты, разделы и ссылки на них, платные
цены внесения и отмены (не оба нулевые), риски `0..1`, сроки
(`0` при нулевом риске или `politics.json → court.review_turns_min..max`),
эффекты `rules` (`income_percent`, `expense_reduction`, `birth_rate_bonus`,
`death_rate_reduction`, `literacy_bonus`, `development_bonus`,
`disabled_share_delta`, `conscription_age_delta`, `fit_share_bonus`,
`mana_regen`, `army_power_percent`, `manpower_growth_percent`),
`unit_modifiers` (`attack_percent`, `defense_percent`, `power_percent` для
существующего рода войск), разовые `on_enact`/`on_repeal` и `strength`,
симметричные связи `excludes`/`requires`/`complements`, хотя бы
один эффект, уникальность ключей и иконок, лимиты повторов иконок (`≤2` в
разделе, глобального лимита между разделами нет) и отсутствие повторов
`initial_active`. Ошибка
парсера даёт предупреждение и откат на снимок.

```python
# game/politics/laws/ (фасад)
DEFAULT_LAWS_DATA: dict[str, Any]
CATALOG: LawsCatalog

@dataclass(frozen=True)
class LawSection:
    key: str
    tab: str
    title: str
    description: str
    icon: str

@dataclass(frozen=True)
class LawDefinition:
    key: str
    section: str
    name: str
    summary: str
    description: str
    icon: str
    money_cost: int
    mana_cost: int
    introduction_risk: float
    review_turns: int
    repeal_money_cost: int
    repeal_mana_cost: int
    repeal_risk: float
    repeal_review_turns: int
    effect_text: str
    rule_effects: dict[str, float]
    unit_modifiers: dict[str, dict[str, float]]
    def has_effects(self) -> bool

@dataclass(frozen=True)
class LawsCatalog:
    screen: dict[str, str]
    section_order: tuple[str, ...]
    sections: dict[str, LawSection]
    laws: dict[str, LawDefinition]
    law_keys: tuple[str, ...]
    initial_active: tuple[str, ...]
    reasons: dict[str, str]
    messages: dict[str, str]
    def section(self, key: str) -> LawSection | None
    def law(self, key: str) -> LawDefinition | None
    def laws_in_section(self, section_key: str) -> tuple[LawDefinition, ...]
    def initial_active_keys(self) -> tuple[str, ...]

@dataclass(frozen=True)
class ActiveLaw:
    law: str
    enacted_turn: int

@dataclass(frozen=True)
class LawBill:
    law: str
    kind: str  # "enact" | "repeal"
    proposed_turn: int
    decision_turn: int

# game/politics/laws/effects.py
def law_rule_totals(active_laws: Iterable[object] | None) -> dict[str, float]
def law_rule_effect(state: Any, rule: str) -> float
def unit_modifier_value(state: Any, unit_key: str, stat: str) -> float
def unit_stat_multiplier(state: Any, unit_key: str, stat: str) -> float

# game/politics/laws/state.py
def normalize_active_laws(raw: Any) -> list[ActiveLaw]
def normalize_law_bills(raw: Any) -> list[LawBill]
def normalize_laws_state(
    active_laws: Any, law_bills: Any
) -> tuple[list[ActiveLaw], list[LawBill]]
def parse_active_laws(raw: Any, turn: int) -> list[ActiveLaw]
def parse_law_bills(
    raw: Any, active_laws: list[ActiveLaw], turn: int
) -> list[LawBill]
def initial_laws_state() -> tuple[list[ActiveLaw], list[LawBill]]
```

Стартовый набор `initial_active` (`free_trade`, `war_requisitions`,
`artillery_doctrine`, `synod_concordat`, `secular_curriculum`) вступает в
силу на 1-м ходу; его вклады взаимно гасятся по доходу и мане и не
затрагивают стартовую армию, поэтому `GameState.political_rule_effects()`
на старте возвращает `{}`. Нулевые суммы отбрасываются, а правила законов
складываются с правилами политических актов и переворота.

`GameState.propose_law(law_key)`/`repeal_law(law_key)` проверяют причину
через `law_bill_block_reason(law_key, kind)` (`unknown_law`,
`already_active`, `not_active`, `already_pending`, `not_enough_gold`,
`not_enough_mana`, `invalid_action`), атомарно списывают цену и добавляют
`LawBill` со сроком `turn + review_turns`/`repeal_review_turns`. В
`end_turn()` после `review_political_decrees()` вызывается
`review_law_bills()`: для каждого наступившего срока
`CourtRules.should_overturn(law_key, risk, proposed_turn, decision_turn)`
решает исход (та же детерминированная соль суда), принятие добавляет
`ActiveLaw(law, turn)`, отмена удаляет закон, а события и сообщения
`bill_adopted`/`bill_rejected`/`repeal_adopted`/`repeal_rejected` попадают
в `log`, `reports` и возвращаемый список.

Эффекты действующих законов входят в `tax_income_preview()`,
`expense_reduction_fraction()`, `total_expenses()`, `mana_regen()` и
естественный прирост людей; модификаторы юнитов учитываются в
`runtime.py::_formation_stat()` (`formation_attack()`/`formation_defense()`)
и `army_power()`. `to_dict()`/`from_dict()` сериализуют `active_laws` и
`law_bills`; старые сейвы без этих полей получают `initial_laws_state()`,
а повреждённые записи отклоняются `parse_active_laws()`/
`parse_law_bills()` (неизвестный закон, повтор, срок в будущем,
рассогласование с `active_laws`).

Экран `LawsScreen` (`game/screens/politics/laws/`: `base.py`, `events.py`,
`draw.py`) читает `CATALOG`, показывает вкладки трёх разделов и
переключатель «Законопроекты»/«Действующие законы», карточки с иконками,
эффектами, ценой, риском и сроком, кнопки внесения/отмены, прокрутку
колесом и скроллбаром, уведомления через `notify()` и пустые состояния;
без активной партии кнопки заблокированы и рисуется `no_game`. Тесты —
`tests/test_laws.py`, `tests/test_ui_buttons.py`,
`tests/test_data_driven.py`.

## Военная система

Военный конфиг `configs/military.json` (снимок
`game/defaults/military.json`) разбирается в пакете `game/army/military/` (`models.py`, `catalog.py`, `runtime.py`, `operations.py`):

```python
@dataclass(frozen=True)
class FormationType:
    key: str
    name: str
    description: str
    icon: str
    domain: str
    base: bool
    child_type: str
    optimal_min: int
    optimal_max: int
    max_soldiers_per_nco: int
    money_cost: int
    mana_cost: int

@dataclass(frozen=True)
class AcademyDef:
    key: str
    name: str
    description: str
    icon: str
    province: str
    domain: str
    money_cost: int
    mana_cost: int
    upkeep: int
    cycle_turns: int
    officers_per_cycle: int
    generals_per_cycle: int

@dataclass
class UnitInstance:
    id: int
    unit_key: str
    owner: str
    district: str
    age: int = 0
    battles: int = 0
    academy: int = 0
    formation_id: str = ""
    sex: str = "male"
    age_group: str = "young"
    intelligence: str = "average"
    strength: str = "average"
    readiness: str = ""

@dataclass(frozen=True)
class ReadinessRules:
    order: tuple[str, ...]
    labels: dict[str, str]
    descriptions: dict[str, str]
    weights: dict[str, float]
    army_weight: float
    graduate_weight: float
    battle_weight: float
    warrior_battles_more_than: int

@dataclass
class Formation:
    id: str
    type: str
    name: str
    owner: str
    district: str
    unit_ids: list[int]
    child_ids: list[str]
    parent_id: str = ""
    sex_shares: dict[str, int]
    age_shares: dict[str, int]

@dataclass(frozen=True)
class MilitaryCatalog:
    screen: dict[str, str]
    tabs: tuple[MilitaryTab, ...]
    rules: MilitaryRules
    modifiers: ModifierRules
    readiness: ReadinessRules
    statuses: dict[str, StatusDef]
    rps_classes: dict[str, str]
    advantage_multiplier: float
    weakness_multiplier: float
    neutral_multiplier: float
    placement: dict[str, list[str]]
    districts: dict[str, DistrictDef]
    formations: dict[str, FormationType]
    academies: dict[str, AcademyDef]
    starting_formations: tuple[dict[str, Any], ...]
    garrisons: tuple[dict[str, Any], ...]
    adjacency: dict[str, tuple[str, ...]]
    battle: BattleRules
    messages: dict[str, str]
```

`CATALOG = load_validated("military", DEFAULT_MILITARY_DATA,
_parse_catalog)` накладывает `configs/military.json` на снимок, проверяет
обязательные и неизвестные поля, платность каждого типа подразделения и
академии (`money_cost > 0 or mana_cost > 0`), ссылки `child_type` на
существующие типы, провинции округов/академий и стартовых формирований,
симметричность `adjacency`, RPS-классы и тексты.

Ключевые функции модуля (все принимают `GameState`, кроме чистых правил):

```python
def modifier_for(instance: UnitInstance) -> str
def readiness_for(instance: UnitInstance) -> str
def readiness_counts(state: GameState) -> dict[str, int]
def refresh_readiness_levels(state: GameState) -> dict[str, int]
def normalize_readiness(state: GameState) -> dict[str, int]
def finish_battle_readiness(state: GameState, participant_ids: set[int]) -> None
def formation_status(state: GameState, formation: Formation) -> str
def formation_personnel(state: GameState, formation: Formation) -> int
def formation_power(state: GameState, formation: Formation) -> int
def unit_placement_allowed(state: GameState, unit_key: str, district_key: str) -> bool
def recruit_placement_reason(state: GameState, unit_key: str, district_key: str | None = None) -> str
def add_recruited_unit(state: GameState, unit_key: str, district_key: str | None = None) -> UnitInstance | None
def composition_shares(sex_shares=None, age_shares=None)
    -> tuple[dict[str, int], dict[str, int]]
def formation_composition(state: GameState, formation: Formation) -> dict[str, object]
def formation_block_reason(state: GameState, type_key: str, district_key: str,
                           unit_ids=(), child_ids=(), *, sex_shares=None,
                           age_shares=None) -> str
def create_formation(state: GameState, type_key: str, district_key: str, *,
                     unit_ids=(), child_ids=(), name="", sex_shares=None,
                     age_shares=None) -> tuple[bool, str]
def disband_formation(state: GameState, formation_id: str) -> tuple[bool, str]
def move_formation(state: GameState, formation_id: str, to_district: str) -> tuple[bool, str]
def next_redeploy_target(state: GameState, formation: Formation) -> Province | None
def open_academy(state: GameState, key: str) -> tuple[bool, str]
def assign_graduate(state: GameState, formation_id: str, rank: str) -> tuple[bool, str]
def academy_upkeep(state: GameState) -> int
def tick_turn(state: GameState) -> list[str]
def rps_multiplier(attacker: UnitType, defender: UnitType) -> float
def attack_targets(state: GameState, from_district: str) -> list[Province]
def attack_district(state: GameState, from_district: str, to_district: str,
                    attacker_formation_ids=None) -> tuple[bool, str]
def ensure_state(state: GameState) -> None
def validate_state_data(payload: Any) -> dict[str, Any]
def state_to_dict(state: GameState) -> dict[str, Any]
def build_context(state: GameState) -> dict[str, str]
```

Интеграция с партией:

* `GameState` хранит `military_seeded`, `unit_instances`, `formations`,
  `officer_pool`, `academies`, `battles`; `ensure_military()` вызывается в
  `__post_init__` после `ensure_demography()` и создаёт стартовую формацию
  игрока (из `state.army`), вражеские гарнизоны и неактивные академии, не
  меняя базовую экономику.
* `GameState.recruit(unit_key, count=1)` и
  `recruit_block_reason(unit_key, count=1)` масштабируют инфлированную цену
  золота, ману и людские ресурсы на `count`, атомарно проверяют все ресурсы
  до списания и при успехе создают все `count` экземпляров `UnitInstance`
  возраста 0 в подходящем округе, сэмплируя каждому пол/возрастную группу/
  ум/силу через `demography.sample_profile(state)`; некорректное количество
  (0, отрицательное, дробное, строка, bool) отклоняется причиной
  `rules.json → reasons.invalid_quantity`. `disband()` отвязывает и удаляет
  экземпляр. Оба действия синхронизируют демографию через
  `refresh_population()`. `academy_upkeep()` входит в
  `gross_expenses()`, а `end_turn()` добавляет событие содержания и вызывает
  `military.tick_turn` (циклы академий, выпуск пополнения).
* `UnitInstance.to_dict()`/`from_dict()` хранят пол, возрастную группу, ум
  и силу; старые сейвы без этих полей получают значения по умолчанию
  (`male`/`young`/`average`). `Formation` хранит `sex_shares` и
  `age_shares`, нормализованные `demography.normalize_shares()`. При явной
  передаче пропорций `create_formation()` сверяет фактический состав с
  `quota_counts()` и возвращает `composition_mismatch` при расхождении;
  без явных пропорций состав не ограничивается.
* `to_dict()`/`from_dict()` сериализуют раздел `military`; старые сейвы без
  него получают стартовые формирования и пустые бои через
  `ensure_state()`. Повреждённые дубликаты id, неизвестные типы,
  небулевы флаги и неверные пол/возраст/ум/сила отклоняются `ValueError`.
* Статусы (`insufficient`/`optimal`/`excess`) и модификаторы званий
  (`recruit` → `soldier` → `nco` → `officer` → `general`) определяются по
  возрасту, числу боёв и обучению в академии; `formation_power()` суммирует
  `attack + defense` бойцов с множителями звания, статуса, RPS против
  среднего состава противника, а также ума и силы из демографии
  (`quality_multiplier`). В бою победитель теряет
  `winner_loss_ratio` (10%) бойцов, но сохраняет хотя бы одного,
  проигравший — `loser_loss_ratio` (25%); победа занимает округ и переносит
  дерево формирований, поражение оставляет атакующих на месте.
* `MapScreen._military_formations_by_district()` и
  `_draw_military_overlay()` рисуют поверх подложки бейджи округов и
  подписи корневых формирований внутри границ карты под плашками поселений.

Экран `game/screens/command/military/` (`MilitaryScreen`, вкладки
«Конструктор» и «Академии») открывается из карточки `defense` ведомств
(`action="military"` в `configs/institutions.json`) и зарегистрирован в
`App.screens["military"]`; фаза `"military"` добавлена в `SAVE_PHASES`.
В конструкторе есть кнопки «Пол: …» и «Возраст: …» (`sex_button`,
`age_button`), которые переключают пресеты `demography.json → composition`;
методы `set_composition`, `cycle_sex_shares`/`cycle_age_shares`,
`adjust_sex_share`/`adjust_age_share` меняют доли, а строки свободных
юнитов показывают профиль (`profile_format`).

## Демография и общество

Пакет демографии `game/society/demography.py` (фасад; каталог и правила —
`demography_catalog.py`, состояние и расчёты — `demography_core.py`,
контекст/сводка/профили — `demography_profile.py`) не зависит от pygame и
полностью управляется `configs/demography.json` (снимок в `game/defaults/`):

```python
@dataclass(frozen=True)
class AgeGroupRules:
    order: tuple[str, ...]
    labels: dict[str, str]
    short_labels: dict[str, str]
    min_age: dict[str, int]
    shares: dict[str, float]
    military_allowed: tuple[str, ...]
    transition_per_turn: dict[str, float]
    mortality_weights: dict[str, float]

@dataclass(frozen=True)
class SexRules:
    order: tuple[str, ...]
    labels: dict[str, str]
    shares: dict[str, float]
    birth_shares: dict[str, float]

@dataclass(frozen=True)
class GaussianRules:
    mean: float
    sigma: float
    thresholds: tuple[float, ...]

@dataclass(frozen=True)
class QualityRules:
    order: tuple[str, ...]
    labels: dict[str, str]
    descriptions: dict[str, str]
    gaussian: GaussianRules
    multipliers: dict[str, float]

@dataclass(frozen=True)
class CompositionRules:
    age_order: tuple[str, ...]
    sex_order: tuple[str, ...]
    step: int
    sex_presets: tuple[dict[str, int], ...]
    age_presets: tuple[dict[str, int], ...]
```

`DemographyCatalog` объединяет правила возрастов, полов, ума, силы,
рождаемости/смертности, образования/спорта, пропорций, форматов и
сообщений. Возрасты: `children` (0–17, доля 0.24), `young` (18–35, 0.28),
`middle` (35–55, 0.30), `old` (55+, 0.18); в армию допускаются только
`young`/`middle`/`old`. Ум (`mentally_retarded`…`genius`) и сила
(`disabled`…`champions`) разбиваются по гауссовым порогам из `gaussian` и
получают множители `multipliers`.

Ключевые функции:

```python
def initial_state(state: GameState) -> DemographyState
def initial_state_from_total(total: int) -> DemographyState
def ensure(state: GameState) -> None
def refresh_population(state: GameState) -> None
def tick(state: GameState) -> list[str]
def rates_for(state: GameState) -> tuple[float, float]
def gaussian_probabilities(rules: QualityRules) -> dict[str, float]
def summary(state: GameState) -> dict[str, object]
def build_context(state: GameState) -> dict[str, str]
def default_shares(kind: str) -> dict[str, int]
def shares_order(kind: str) -> tuple[str, ...]
def normalize_shares(raw, kind: str) -> dict[str, int]
def cycle_preset(current, kind: str) -> dict[str, int]
def quota_counts(total: int, shares, kind: str) -> dict[str, int]
def sample_profile(state: GameState) -> dict[str, str]
def quality_multiplier(kind: str, key: str) -> float
def validate_state_data(raw: Any, total: int | None = None) -> DemographyState
```

`tick()` начисляет рождения и смерти по ставкам `rates_for()`, которые
зависят от финансирования `social_welfare`/`healthcare`/`education`,
среднего уровня развития провинций игрока (`average_development()`) и
завершённых проектов с `birth_rate_bonus`/`death_rate_reduction`;
распределяет смерти по возрастам с весами, переводит доли групп, добавляет
новорождённых и синхронизирует `metrics.manpower`. Грамотность
(`literacy_value()`) детерминированно считается из финансирования
`education`, развития провинций и проектов с `literacy_bonus` (не выше
`max_literacy`), а `refresh_population()` пересчитывает прогнозные
`births`/`deaths`/`natural_growth`, учащихся, спортсменов и коэффициенты
`study`/`sport` без хода при изменении условий. Семь категорий грамотности
(`literacy_counts()`) считаются детерминированно: базовые `weights` из JSON
сдвигаются на `progress_gain × literacy_progress()` и распределяются по
населению методом наибольших остатков (сумма равна численности), хранятся в
`DemographyState.literacy_levels`, пишутся в сейв и пересчитываются при
миграции старых сохранений без этого поля. `build_context()` добавляет в
контекст шаблонов ключи `population`, `birth_rate`, `death_rate`,
`natural_growth`, `literacy`, `literacy_<категория>`,
`share_literacy_<категория>`, `students`, `athletes`, `study_progress`,
`sport_progress`, `development`, `sex_*`, `age_*`, `intelligence_*`,
`strength_*`, `smart_and_genius`, `strong_and_champions`; их используют
карточки ведомств через блок `stats`.

Семь категорий боеготовности (`military.json → readiness`) считаются
детерминированно: небоеспособные — доля `disabled` и `mentally_retarded` в
населении, остальные категории — веса JSON плюс поправки от бойцов игрока
(`army_weight`), резерва выпускников академий (`graduate_weight`) и числа
боёв (`battle_weight`), с целочисленным распределением методом наибольших
остатков (`readiness_counts()`, `refresh_readiness_levels()`). У каждого
бойца категория хранится в `UnitInstance.readiness`; `readiness_for()`
учитывает способности, бои, академию и возраст, а `finish_battle_readiness()`
после боя переводит рекрута/ополченца/кадровика в солдата и солдата после
более чем `warrior_battles_more_than` боёв — в воина. Распределение
сохраняется в `DemographyState.readiness_levels` (с миграцией старых сейвов),
показывается панелью «Боеготовность населения» на экране статистики и
отдаётся в контекст шаблонов ключами `readiness_<категория>` и
`share_readiness_<категория>`.

## Карта и геометрия

Геометрия хранится нормализованной в `configs/map.json` (регионы, суша,
столицы, реки, декор) и `configs/provinces.json` (прямоугольники провинций).
`game/world/mapdata.py` валидирует JSON и отдаёт кортежи/словари координат, не
импортируя pygame. Поле `map.json → backdrop` задаёт файл подложки в
`assets/` (сейчас `map_reference.webp`, 960×723 — размеры совпадают с
`canvas`). `game/mapping/mapview/` (`scene.py`: `has_backdrop`, `draw_backdrop`) рисует
подложку через общую мировую текстуру с кэшем и при зуме масштабирует лишь
видимый фрагмент; поверх неё идут подсветка выбранной державы, туман,
дороги и плашки. `MapScreen._draw_military_overlay()` поверх подложки
показывает военные округа (по одному на провинцию) и корневые
подразделения в них: бейдж с числом формирований и до двух подписей
(лишние сворачиваются в `+N`); слой обрезается прямоугольником карты и
рисуется под плашками поселений. Если подложка отсутствует, те же экраны используют
векторные `draw_sea`/`draw_land`/`draw_relief` из `land_shapes`,
`region_shapes` и декора. `game/world/settlements.py` читает
`configs/settlements.json` (`satellites`) и строит `Settlement` для 164
населённых пунктов: 18 центров провинций и 146 спутников.

```python
class MapCamera:
    zoom: float
    center_x: float
    center_y: float
    max_zoom: float
    def reset(self) -> None
    def zoom_by(self, factor: float, base_chart: pygame.Rect) -> None
    def zoom_at(self, factor: float, anchor: tuple[int, int] | None,
                base_chart: pygame.Rect) -> None
    def pan_by(self, dx: float, dy: float, base_chart: pygame.Rect) -> None
    def chart_rect(self, base_chart: pygame.Rect) -> pygame.Rect
    def screen_to_world(self, base_chart: pygame.Rect,
                        position: tuple[int, int]) -> tuple[int, int]

class MapViewport:
    camera: MapCamera
    def __init__(self, camera: MapCamera | None = None, *,
                 wheel_factor: float = 1.18,
                 key_zoom_factor: float = 1.25,
                 key_pan_step: int = 48) -> None
    def reset(self) -> None
    def handle_event(self, event: pygame.event.Event, *,
                     map_rect: pygame.Rect,
                     base_chart: pygame.Rect,
                     on_click: Callable[[tuple[int, int]], None] | None = None
                     ) -> bool

class SettlementPlateLayout:
    def __init__(self, fonts, *, sea_labels, compass: tuple[float, float],
                 map_rect: pygame.Rect) -> None
    def layout(self, settlements, *, chart: pygame.Rect,
               bounds: pygame.Rect, selected_key: str | None,
               style_for: Callable[[str], PlateStyle]
               ) -> dict[str, pygame.Rect]
```

`MapViewport` объединяет обработку колеса, перетаскивания, стрелок, `+`/`−`
и `R`/`Home` для обоих экранов карты. `SettlementPlateLayout` ищет свободные
места плашек в пределах `bounds` с ближним фоллбеком для выбранной провинции;
экран только задаёт стили (`PlateStyle`) и рисует результат. LOD пороги и
видимость поселений — в `game/mapping/mapview/` (`core.py`: `LOD_LEVELS`, `LOD_THRESHOLDS`,
`visible_provinces`, `visible_settlements`, `lod_level_for_zoom`).

`game/mapping/audit.py` — диагностика для ручной правки: сверяет конфиги со
снимками, проверяет столицы, провинции и поселения на суше и внутри своего
региона, предупреждает о слишком тесных парах поселений.

```bash
python -m game.map_audit
```

## Ошибки и контракты

* Конфиг: ошибка → предупреждение → встроенный фоллбек, игра продолжает работу.
* Сохранение: любая порча → `SaveError` с понятным текстом.
* Настройки: ошибка чтения/записи → значения по умолчанию, без исключения.
* Доменные операции возвращают `(ok, message)` и не показывают UI напрямую.
* Экраны не меняют `GameState` в обход его методов.

## Интерфейс и ассеты

```python
class Button:
    rect: pygame.Rect
    label: str
    font_size: int
    icon: str | None
    def available_label_width(self) -> int
    def draw(self, surface, fonts, mouse_pos=None) -> None

def coat_file(name: str, filename: str = "") -> str | None
def coat(name: str, filename: str = "") -> pygame.Surface | None
def nation_icon(name: str, icon: str = "") -> str
def nation_sprite(name: str, sprite: str = "") -> str
def unit_icon(key: str, icon: str = "") -> str
def spell_icon(key: str, icon: str = "") -> str
def strategy_icon(key: str, icon: str = "") -> str
def diplomacy_icon(key: str, icon: str = "") -> str
def decision_icon(category: str, icon: str = "") -> str
def draw_coat(surface, name: str, rect, *, radius: int = 0,
              border: tuple[int, int, int] | None = None,
              border_width: int = 2, filename: str = "") -> pygame.Rect | None
def draw_coat_card(surface, name: str, rect, *, radius: int = 12,
                   frame=(86, 60, 36), mat=(236, 218, 188),
                   accent=(214, 178, 96), filename: str = "") -> pygame.Rect | None
```

`coat_file` выбирает файл герба в таком порядке: явное поле `coat` из
`nations.json`, встроенная карта `NATION_COATS`, поиск
`assets/coats_of_arms/<key>.png|jpg|jpeg|webp`. `draw_coat` и
`draw_coat_card` возвращают `None` для неизвестного ключа или отсутствующего
файла, а экран показывает значок из конфига/`NATION_ICONS` или GUI-щит.
Хелперы `nation_icon`, `unit_icon`, `spell_icon`, `strategy_icon`,
`diplomacy_icon`, `decision_icon` объединяют поля JSON, встроенные карты и
безопасный фоллбек (ключ/название). Главное меню оставляет только имперский
герб (`nations.json → nations.player.coat`); пролог и доклады используют гербы соседей
(список `story.json → council_coats`, для всех соседей — два ряда
медальонов). Девять панелей пролога лежат в `assets/story/prologue_*.png`;
`Slide.image` задаёт путь относительно `assets/`, `StoryScreen` рисует
картинку через `assets.fit_sprite("image", …)` в левой панели с сохранением
пропорций, а при отсутствии файла использует обычную иллюстрацию-фоллбек.
`Button.available_label_width()` повторяет геометрию `Button.draw`: учитывает
безопасные поля девятисегментной рамки (`assets.button_margins`, 18/26 px по
бокам), размер значка и его отступ; значок рисуется внутри левого поля.
Значки (`icon`, `draw_icon`) ищутся в каталогах `ICON_ROOTS` (`icons`,
`icons_machines`, `icons_building`, `icons_police`, `icons_vehicles`,
`icons_boats`, `icons_crosses`, `icons_guns`, `icons_sea`) по пути
`<корень>/000000/transparent/1x1/<автор>/<имя>.png`; перед отрисовкой
8-битные PNG приводятся к 32-битной поверхности с альфой.
`Button.required_width()` помогает раскладывать вкладки, а `draw()`
подбирает кегль через `fit_text_line`, если подпись не помещается. По этой
геометрии `tests/test_ui_buttons.py` проверяет, что ни одна подпись не
обрезается многоточием.

```python
class FittedText:
    font: pygame.font.Font
    font_size: int
    lines: tuple[str, ...]
    line_gap: int
    @property
    def width(self) -> int
    @property
    def height(self) -> int
    @property
    def is_truncated(self) -> bool
    def draw(self, surface, color, rect) -> pygame.Rect

def fit_wrapped_text(
    text: str, fonts: Fonts, max_width: int, max_height: int, *,
    preferred_size: int = 12, min_size: int = 8,
    bold: bool = False, line_gap: int = 2) -> FittedText
def draw_fitted_text(
    surface, text, fonts, color, rect: pygame.Rect, *,
    preferred_size: int = 12, min_size: int = 8,
    bold: bool = False, line_gap: int = 2) -> FittedText
def fit_text_line(
    text: str, fonts: Fonts, max_width: int, *,
    preferred_size: int = 12, min_size: int = 8,
    bold: bool = False) -> tuple[pygame.font.Font, str]
```

`fit_wrapped_text` подбирает кегль от `preferred_size` до `min_size` и
переносит текст по словам так, чтобы блок целиком помещался в
`max_width × max_height`; многоточие ставится только если не помещается даже
минимальный кегль. `draw_fitted_text` делает то же самое и рисует результат с
обрезкой по `rect`. `fit_text_line` аналогично подбирает кегль для одной
строки (заголовки, имена). Ими пользуются описания и цели держав на экранах
«Державы», «Дипломатия» и «Карта мира», описания и стоимость юнитов на экране
«Армия», детали решений и заклинаний. Списки, которых стало больше экрана,
прокручиваются колесом мыши (и скроллбаром в ведомствах и проектах) с
обрезкой по viewport: полки (`ArmyScreen`), карточки заклинаний
(`MagicScreen`), направления штаба (`StrategyScreen`), решения
(`DecisionsScreen`), карточки ведомств (`InstitutionsScreen`), окна
«Строения»/«Действия»/«Наём» (`ProjectsScreen`) и законов (`LawsScreen`).
Значки проектов, вкладок и законов берутся из полей `icon` в
`configs/projects.json` и `configs/laws.json` через `assets.icon`;
подписи кнопок и карточек проверяет `tests/test_ui_buttons.py`.
`tests/test_text_fit.py` проверяет, что все
текущие тексты помещаются без потери слов и многоточий; старый `draw_wrapped`
оставлен для простых случаев с фиксированным шрифтом.

Заголовки и подписи изменённых экранов читаются из JSON, а не зашиты в
коде: `rules.json → army.screen` (`ArmyScreen`), `projects.json → screen`
(`ProjectsScreen.title`/подзаголовки), `laws.json → screen` (`LawsScreen`),
`institutions.json → screen.title`
(`InstitutionsScreen.title`), `politics.json → screen` (`PoliticsScreen` и
тексты вкладок), `court` (`CourtPanelMixin`). `tests/test_data_driven.py`
через AST проверяет отсутствие кириллических строковых литералов в
`army.py`, `institutions.py`, `court.py`, `projects/{__init__,base,draw,events}.py`,
`politics/support/screen.py` и `politics/laws/{__init__,base,events,draw}.py`.
