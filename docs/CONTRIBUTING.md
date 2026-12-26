# Онбординг и контрибьютинг

Этот документ — отправная точка для того, кто впервые открыл проект и
хочет быстро найти нужный файл, безопасно внести изменение и не сломать
сохранения, карту или тестовые контракты. Правила игры и описание экранов
лежат в [`README.md`](../README.md), публичные сигнатуры и слои — в
[`ARCHITECTURE.md`](ARCHITECTURE.md).

## Быстрый старт за 10 минут

Требования: Python 3.11+ (проверено на 3.14) и `pygame-ce` (импортируется
как `pygame`).

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements-dev.txt
python main.py
```

Проверки перед любым изменением и после него:

```bash
ruff check .
pytest
python -m game.map_audit
coverage run --source=game -m pytest && coverage report -m   # оценка покрытия
```

`map_audit` относится к карте; для обычных правок достаточно первых двух
команд. Тесты запускаются без окна: `tests/conftest.py` выставляет
`SDL_VIDEODRIVER=dummy`, `SDL_AUDIODRIVER=dummy` и изолированный
`PEPEL_DATA_DIR`. Ручной headless-прогон отрисовки:

```bash
SDL_VIDEODRIVER=dummy SDL_AUDIODRIVER=dummy \
python - <<'EOF'
import pygame
from game.app import App

app = App()
app.new_game()
for name in ("map", "world", "economy", "army", "magic",
             "council", "decisions", "nations", "diplomacy", "strategy",
             "institutions", "projects", "military", "demography"):
    app.go(name)
    app._draw()
pygame.quit()
print("render ok")
EOF
```

## Как устроен проект

```
main.py
  └─ game.presentation.app.App     (тонкий фасад game.app.App)
       ├─ game.screens.*             экраны по подпакетам: core, realm, politics, command, narrative
       ├─ game.campaign.state.GameState  состояние партии и правила хода
       ├─ game.core.content          загрузка JSON-конфигов с фоллбеком
       ├─ game.campaign.saves / game.core.settings   файловое хранение
       ├─ game.agents.fsm.FiniteStateMachine  офлайн-советник по council.json
       ├─ game.politics.institutions.CATALOG  вкладки и карточки ведомств
       ├─ game.politics.actions.CATALOG       указы/законы, суд, поддержка, фракции, переворот
       ├─ game.politics.projects.CATALOG      окна «Строения»/«Действия»/«Наём» и проекты
       ├─ game.politics.laws.CATALOG          законы, разделы, законопроекты и эффекты
       ├─ game.army.military.CATALOG          13 типов подразделений, округа, академии, бои
       └─ game.society.demography.CATALOG     пол, возраст, ум, сила, учёба, спорт, пропорции
```

Код разложен по пакетам `game/core`, `world`, `campaign`, `army`, `society`,
`politics`, `agents`, `mapping`, `presentation`,
`screens/{core,realm,politics,command,narrative}`.
В каждом пакете не больше пяти `.py`-файлов, а модуль не длиннее 1000 строк
(`tests/test_package_layout.py`). Крупные модули стали пакетами с фасадом
`__init__.py` и реэкспортом прежних имён: `campaign/state/` (`models`, `base`,
`actions`, `serialization`), `army/military/` (`models`, `catalog`, `runtime`,
`operations`), `politics/factions/` (`catalog`, `coup`, `state`),
`politics/projects/` (`catalog`, `inflation`, `operations`),
`politics/laws/` (`catalog`, `effects`, `state`),
`mapping/mapview/` (`core`, `geometry`, `scene`), `presentation/ui/` (`data`,
`text`, `drawing`, `widgets`), `screens/command/military/` (`base`, `layout`,
`events`, `draw`), `screens/core/map_screen/` (`base`, `map_view`, `side`),
`screens/realm/projects/` (`base`, `events`, `draw`),
`screens/politics/laws/` (`base`, `events`, `draw`); таблицы ассетов вынесены в
`game/presentation/asset_tables.py`, демография — в `demography_catalog.py`,
`demography_core.py`, `demography_profile.py` с фасадом `demography.py`.
Старые пути импорта (`game.state`, `game.units`, `game.projects`,
`game.screens.map_screen` и т. д.) сохранены ленивыми псевдонимами в
`game/__init__.py` и `game/screens/__init__.py`: они возвращают тот же объект
модуля, что и канонический путь, поэтому `import game` не подгружает pygame.

Поток новой игры: `App.new_game()` создаёт `GameState` → экран `story`
показывает пролог и доклады → `map` (провинции) → остальные экраны по
навигации `1`–`9`, `0`, `-`, `=`, `P`, `L` → `decisions` → `GameState.end_turn()` →
доклады следующего хода. Вкладки и карточки ведомств описаны в
`game/politics/institutions.py` и `configs/institutions.json`, имперские проекты и
вкладка найма — в `game/politics/projects/` и `configs/projects.json`,
политические указы/законы, суд, поддержка, фракции и переворот — в
`game/politics/actions.py`, `game/politics/factions/` и
`configs/politics.json`, имперские законы трёх разделов — в
`game/politics/laws/` и `configs/laws.json`.

Важные принципы:

* **Доменные модули не знают про pygame.** `game/campaign/state/`, `game/agents/ai.py`,
  `game/agents/diplomacy.py`, `game/politics/strategy.py`, `game/politics/decisions.py`,
  `game/campaign/story.py`, `game/agents/fsm.py`, `game/politics/institutions.py`,
  `game/politics/actions.py`, `game/politics/factions/`, `game/politics/projects/`,
  `game/politics/laws/`, `game/army/units.py`, `game/army/military/`,
  `game/society/demography.py` (и его
  `demography_*.py`), `game/campaign/saves.py` можно тестировать и использовать
  без окна. Исключения — экраны, `game/mapping/mapview/`,
  `game/mapping/map_labels.py`, `game/mapping/audit.py`,
  `game/presentation/assets.py`, `game/presentation/ui/`.
* **Экраны не меняют состояние в обход методов `GameState`.** Действие
  возвращает `(ok, message)`; экран только показывает сообщение и
  перерисовывается.
* **Контент живёт в JSON.** `configs/*.json` накладываются на упакованный
  снимок `game/defaults/*.json` рекурсивным `deep_merge`; отсутствие файла —
  штатный режим. Новые державы, провинции, поселения, войска, заклинания,
  направления штаба, указы, имперские проекты, слайды, категории решений,
  ведомства с их финансированием, статистикой и эффектами, а также параметры
  демографии, способностей и пресеты пропорций добавляются правкой JSON.
* **Ошибки конфигов не роняют игру.** `load_validated`/`load_shipped` пишут
  предупреждение и откатываются на проверенный снимок `game/defaults/`.
  Ошибка загрузки сохранения, наоборот, даёт `SaveError` с понятным текстом.
* **Отсутствующие ассеты — штатный режим.** Загрузчик молча возвращает
  `None`, экран рисует плейсхолдер. Необязательные поля ассетов (`coat`,
  `icon`, `sprite`, `icons`, `category_icons`) имеют приоритет над встроенными
  картами `game/presentation/assets.py`.

## Карта файлов по потребностям

Ищите по колонке «Что нужно сделать», затем проверьте «Не забыть».

| Что нужно сделать | Где смотреть в первую очередь | Не забыть |
|---|---|---|
| Изменить стартовые деньги, налоги, прирост людей, сроки, тексты правил | `configs/rules.json`, `game/world/rules.py`, `game/campaign/state/` (`Metrics`, `develop_province`, `tick_construction`, `end_turn`) | Снимок `game/defaults/rules.json`; `turn_events` должен содержать `taxes`, `upkeep`, `ministry_upkeep`, `expense_saving`, `mana`, `ministry_mana`, `growth`, `new_turn`; `tests/test_state.py`, `tests/test_content.py` |
| Изменить финансирование ведомств, их содержание или эффекты | `configs/institutions.json` (`funding` и `tabs[].groups[].cards[].funding`), `configs/decisions.json` (`funding.money_cost`/`mana_cost` и шаблоны), `game/politics/institutions.py`, `game/campaign/state/` (`ensure_funding`, `end_turn`, `army_power`, `mana_regen`, `total_expenses`), `game/screens/realm/institutions.py`, `game/screens/realm/economy.py`, `game/screens/politics/decisions.py` | Эффекты только из `army_power_bonus`/`wellbeing`/`prestige`/`expense_reduction`; `upkeep > 0`, `min_level`/`max_level`/`initial_level` согласованы, `step_min`/`step_max`/`step_default` допустимы, `max_expense_reduction` в 0..1; подписи поля шага — `step_label`/`step_placeholder`; синхронизировать оба JSON с `game/defaults/`; `tests/test_ministries.py`, `tests/test_decisions.py`, `tests/test_paid_content.py` |
| Добавить/изменить боевую единицу (юнит) | `configs/units.json`, `game/army/units.py`, `GameState.recruit` | Запись — отдельный юнит, а не подразделение; `manpower_cost` — ненулевые суммы по одному или нескольким сословиям из `rules.manpower.order` (у части юнитов несколько сословий); поля `icon`, `effect`; обязательны `money_cost`/`mana_cost` (не оба нулевые) и боевые/RPS-поля `domain`, `placement`, `unit_class`, `attack`, `defense`, `advantage`, `weakness`, `specificity`; классы и множители — `configs/military.json → rps`; снимки в `game/defaults/`, `tests/test_state.py`, `tests/test_paid_content.py`, `tests/test_military.py`, экран `game/screens/realm/army.py` и вкладка «Наём» на экране «Проекты» (`game/screens/realm/projects/`) |
| Добавить/изменить тип подразделения | `configs/military.json` (`formations`, `formations_order`), `game/army/military/` (`FormationType`, `create_formation`, `formation_status`, `composition_shares`, `formation_composition`), `game/screens/command/military/` | Обязательны `name`, `description`, `icon`, `domain` (`land`/`sea`/`air`), `base`/`child_type`, `optimal_min`/`optimal_max`, `max_soldiers_per_nco`, цена `money_cost`/`mana_cost` (не оба нулевые); составное подразделение ссылается на существующий тип; пропорции пола/возраста проверяются `normalize_shares`/`quota_counts` при явной передаче, без них состав свободный; синхронизировать `game/defaults/military.json`; `tests/test_military.py`, `tests/test_demography.py`, `tests/test_paid_content.py` |
| Добавить/изменить военный округ или стартовые войска | `configs/military.json` (`districts`, `starting_formations`, `garrisons`, `adjacency`, `rules.redeploy_money_cost`/`redeploy_mana_cost`), `game/army/military/` (`ensure_state`, `move_formation`, `attack_district`), `game/campaign/state/` (`ensure_military`) | Ровно один округ на провинцию; провинции существуют; `adjacency` симметрична; стартовые формирования/гарнизоны ссылаются на типы и юниты; снимок в `game/defaults/military.json`; `tests/test_military.py`, `tests/test_data_driven.py`, `tests/test_map_features.py` |
| Добавить/изменить академию | `configs/military.json` (`academies`, `academies_order`), `game/army/military/` (`open_academy`, `assign_graduate`, `academy_upkeep`, `tick_turn`), `GameState.academy_upkeep`/`end_turn`, `game/screens/command/military/` | Провинция существует; `money_cost`/`mana_cost` не оба нулевые; `upkeep >= 1`; `cycle_turns >= 1`; содержание платят только действующие академии; снимок в `game/defaults/`; `tests/test_military.py`, `tests/test_paid_content.py` |
| Изменить демографию, способности, учёбу/спорт, пресеты пропорций или экран статистики | `configs/demography.json` (`age_groups`, `sexes`, `intelligence`, `strength`, `demography`, `education`, `literacy`, `composition`, `formats`, `messages`, `screen`), `game/society/demography.py` (`CATALOG`, `DemographyState`, `initial_state`, `tick`, `rates_for`, `literacy_value`, `literacy_counts`, `literacy_weights`, `literacy_progress`, `average_development`, `gaussian_probabilities`, `normalize_shares`, `quota_counts`, `sample_profile`, `quality_multiplier`, `build_context`), `game/screens/narrative/demography.py` (экран по клику на каску), `game/campaign/state/` (`ensure_demography`, `demography_summary`, `demography_context`, `end_turn`), `game/politics/institutions.py` (`build_context`, `stats`), `game/screens/command/military/` (`sex_shares`/`age_shares`, поле шага пропорций) | Доли возрастов и полов в сумме 1.0; пороги `gaussian.thresholds` возрастают и их на 1 меньше числа категорий; дети не входят в `military_allowed` и `composition.age_order`; пресеты `composition.presets` в сумме 100; `composition.step_min`/`step_max`/`step` допустимы; `formats`/`messages`/`screen` содержат обязательные ключи; новые параметры `demography` (`birth_rate_per_education_level`, `death_rate_reduction_per_education_level`, `birth_rate_per_development`, `death_rate_reduction_per_development`, `development_base`) и `education` (`literacy_per_education_level`, `literacy_per_development`) влияют на прогноз без хода; эффекты проектов `birth_rate_bonus`/`death_rate_reduction`/`literacy_bonus` имеют потолки в `projects.json → rules`; `literacy.order` — 7 уникальных категорий, `weights` в сумме 1.0, `weights + progress_gain >= 0` для каждой категории, `literacy_levels` пишется в сейв и мигрирует из старых сохранений; `Metrics` не расширять полями; синхронизировать `game/defaults/demography.json`; `tests/test_demography.py`, `tests/test_content.py`, `tests/test_ministries.py`, `tests/test_military.py`, `tests/test_ui_buttons.py` |
| Изменить боеготовность, звания или пороги боёв | `configs/military.json` (`readiness`, `modifiers`), `game/army/military/` (`readiness_for`, `readiness_counts`, `readiness_label`, `refresh_readiness_levels`, `normalize_readiness`, `finish_battle_readiness`), `game/society/demography_profile.py` (`summary`, `build_context`), `game/screens/narrative/demography.py` | В `readiness.order` ровно 7 уникальных категорий `noncombatant`/`civilian`/`militia`/`recruit`/`cadre`/`soldier`/`warrior`; `weights` без `noncombatant` в сумме 1.0; `labels`/`descriptions` покрывают весь `order`; `warrior_battles_more_than >= 1`; распределение детерминированное из способностей, армии, выпускников и боёв; первый бой переводит рекрута/ополченца/кадровика в солдаты, >10 боёв солдата — в воины; `readiness_levels` и `UnitInstance.readiness` сериализуются и мигрируют; синхронизировать `game/defaults/military.json` и `game/defaults/demography.json`; `tests/test_military.py`, `tests/test_demography.py`, `tests/test_content.py` |
| Изменить бой, потери, RPS или размещение | `configs/military.json` (`rps`, `placement`, `battle`, `modifiers`, `statuses`), `game/army/military/` (`rps_multiplier`, `unit_placement_allowed`, `attack_district`, `formation_power`) | Победитель сохраняет минимум одного бойца; победивший отряд занимает округ; `placement` задаёт допустимые рельефы для суши, малых/больших кораблей, авиации и авианосцев; статусы `insufficient`/`optimal`/`excess` и звания `recruit`/`soldier`/`nco`/`officer`/`general`; `tests/test_military.py` |
| Изменить военный слой карты | `game/screens/core/map_screen/` (`_military_formations_by_district`, `_draw_military_overlay`), `game/army/military/` (`district_name`, `district_def`), `configs/military.json → districts` | Слой рисуется под плашками поселений и обрезается прямоугольником карты; адаптивные подписи и до двух формирований на округ; `tests/test_military.py::test_map_screen_shows_military_districts_and_formations`, `tests/test_map_features.py` |
| Добавить/изменить заклинание | `configs/spells.json`, `game/campaign/spells.py`, `game/campaign/state/` (`ActiveEffect`, `cast_spell`, `_process_active_effects`, `_tick_active_effects`), `game/screens/command/magic.py` | Категория из `category_order` (`prayer`/`ritual`/`curse`/`sorcery`), `cost > 0`, `duration`, `upkeep`, `residual_turns`, `effect.modifiers`/`effect.instant`, `effect_text`, `icon`; молитвы без поддержания, ритуалы/ворожба с поддержанием и остатком, проклятия с `instant`; снимок в `game/defaults/`, `tests/test_magic.py`, `tests/test_state.py`, `tests/test_paid_content.py`, прокрутка `magic.py` |
| Добавить или изменить державу | `configs/nations.json` (`order`, `nations`, поля `coat/icon/sprite`), `configs/map.json` (`region_shapes`, `capital_anchors`), `configs/provinces.json`, `configs/settlements.json` | Снимки в `game/defaults/`, `tests/test_nations.py`, `tests/test_map_features.py`, `tests/test_data_driven.py`, `python -m game.map_audit` |
| Добавить/перенести провинцию | `configs/provinces.json`, `configs/settlements.json`, `game/campaign/state/` | Снимки в `game/defaults/`, владелец из `NATION_ORDER`, прямоугольник внутри региона, поселения, `tests/test_map_features.py`, `map_audit` |
| Изменить подложку или геометрию суши, регионов, рек, дорог, декора | `configs/map.json` (`backdrop`, `canvas`, `land_shapes`, `region_shapes`), `assets/map_reference.webp`, `game/world/mapdata.py`, `game/mapping/mapview/` (`draw_backdrop`) | Снимок `game/defaults/map.json`, валидаторы `_parse_map`, `tests/test_map_features.py::test_canon_*` и `test_backdrop_*`, `python -m game.map_audit` |
| Изменить координаты или состав населённых пунктов | `configs/settlements.json` (`satellites`), `game/world/settlements.py` (`build_settlements`), `game/mapping/map_labels.py` | Снимок `game/defaults/settlements.json`, тиры из `rules.json → settlements.tiers`, `tests/test_map_features.py`, `map_audit` |
| Поправить подписи и плашки на карте | `game/mapping/map_labels.py` (`SettlementPlateLayout`, `PlateStyle`), `game/screens/core/map_screen/` (`_plate_layout`, `_plate_style`) | Тест `test_map_screen_deep_zoom_layout_has_no_overlaps` и `test_map_screen_zoom_pan_reset_and_lod_plates` |
| Изменить описание юнита, державы или другой длинный текст | `configs/units.json`, `configs/nations.json`, `game/presentation/ui/` (`fit_wrapped_text`, `draw_fitted_text`, `fit_text_line`), экраны `army.py`, `nations.py`, `diplomacy.py`, `world.py` | Не заменять адаптивный вызов на `ellipsize`/`draw_wrapped`; прогнать `tests/test_text_fit.py` и визуально проверить экран |
| Изменить камеру, зум, панорамирование, LOD, туман войны | `game/mapping/mapview/` (`MapCamera`, `MapViewport`, `lod_level_for_zoom`, `draw_fog`), `game/screens/command/world.py`, `map_screen.py` | Пороги `LOD_THRESHOLDS`, `MapCamera.max_zoom`, `tests/test_map_features.py` |
| Добавить экран или кнопку | `game/screens/<подпакет>/`, `game/screens/core/base.py`, `game/presentation/app.py` (словарь `screens`, `go`, горячие клавиши), `game/config.py`, `game/presentation/ui/` (`Button`) | `handle_event`, `update`, `draw`, `on_enter`, `on_new_game`; подпись должна влезать в `Button.available_label_width()`; тесты в `tests/test_app_flow.py` и `tests/test_ui_buttons.py` |
| Добавить значок, спрайт или герб | `game/presentation/assets.py` (`ICON_FILES`, `NATION_COATS`, `TILE_RECTS`, `GUI_RECTS`, `draw_icon`, `draw_coat`, `draw_coat_card`, хелперы `*_icon`), необязательные поля JSON (`coat`, `icon`, `sprite`, `icons`, `category_icons`) | У каждой державы из `NATION_ORDER` есть герб; для новых держав работает поле `coat` или поиск `assets/coats_of_arms/<key>.png|jpg|jpeg|webp`; `tests/test_assets.py` |
| Изменить сохранение или миграцию старых сейвов | `game/campaign/state/` (`to_dict`, `from_dict`, `ensure_military`, `ensure_demography`), `game/campaign/saves.py` (`SAVE_VERSION`, `SAVE_PHASES`, `SaveRepository`) | Фазы `SAVE_PHASES` включают `military`; старые сейвы без военного раздела мигрируют через `ensure_military()`, без `demography` — через `initial_state_from_total(metrics.total_manpower)`; профили юнитов и доли формирований имеют обратную совместимость; `tests/test_saves.py`, `tests/test_nations.py`, `tests/test_military.py`, `tests/test_demography.py`, round-trip `to_dict()` |
| Изменить поведение соседей (UtilityAI) | `configs/ai.json`, `game/agents/ai.py` | Порядок и параметры — JSON; набор из 5 действий закреплён в коде, детерминированность, `tests/test_ai.py` |
| Изменить политику: указы/законы, суд, шкалы поддержки, фракции или переворот | `configs/politics.json` (`screen`, `support`, `factions`, `actions`, `court`, `coup`, `reasons`, `messages`), `game/politics/actions.py` (`CATALOG`, `PoliticsCatalog`, `PoliticalAction`, `SupportRules`, `CourtRules`, `actions_for_mode`, `build_context`), `game/politics/factions/` (`catalog.py`, `coup.py`, `state.py`), `game/campaign/state/` (`base.py`, `actions.py`, `serialization.py`), `game/config.py` (`NAV_ITEMS`), `game/screens/politics/support/screen.py`, `game/screens/realm/court.py`, `game/screens/realm/institutions.py` | Цены `actions.items` `money_cost`/`mana_cost` не оба нулевые; `modes` (`decree`/`law`), `decree_allowed`/`law_required` согласованы с `modes`; `unconstitutional_risk` 0..1, `review_turns` 0 без риска либо в `court.review_turns_min..max`; иконки действий уникальны, лимит повторов `≤2` в разделе (глобального лимита нет); `support` — `min`/`max`, порядок и веса институтов в сумме 1.0, `recalculation.institutions` только `elected`, остальные в `action_only_institutions`; `factions` — ссылки на шкалы поддержки, возрастающие пороги `unrest`/`discontent`/`extreme`, лестница `debuffs`; `coup` — веса `other_support_weights` в сумме 1.0, `funding_key` существует в `institutions.json`, исходы `success`/`failure` с `message_key` и правилами; тексты, статусы, решения суда и форматы — только из JSON; синхронизировать `game/defaults/politics.json`; `tests/test_politics*.py`, `tests/test_content.py`, `tests/test_paid_content.py`, `tests/test_data_driven.py`, `tests/test_ui_buttons.py` |
| Изменить законы, разделы, законопроекты или эффекты | `configs/laws.json` (`screen`, `sections`, `laws`, `initial_active`, `reasons`, `messages`), `game/politics/laws/` (`CATALOG`, `LawsCatalog`, `LawSection`, `LawDefinition`, `ActiveLaw`, `LawBill`, `_parse_catalog`, `law_rule_totals`, `law_rule_effect`, `unit_modifier_value`, `unit_stat_multiplier`, `normalize_laws_state`, `parse_active_laws`, `parse_law_bills`, `build_context`), `game/campaign/state/` (`base.py`, `actions.py`, `serialization.py`), `game/army/military/runtime.py`, `game/society/demography_core.py`, `game/config.py` (`NAV_ITEMS`), `game/screens/politics/laws/` | Разделы `sections.order` — `economic`/`military`/`social`, по 5 законов; цены внесения `money_cost`/`mana_cost` и отмены `repeal_money_cost`/`repeal_mana_cost` не оба нулевые; риски `introduction_risk`/`repeal_risk` 0..1; сроки 0 без риска либо в `politics.json → court.review_turns_min..max`; эффекты `rules` (`income_percent`, `expense_reduction`, `mana_regen`, `manpower_growth_percent`) и `unit_modifiers` (`attack_percent`, `defense_percent`, `power_percent` для существующих родов войск), хотя бы один эффект; ключи уникальны, лимит повторов иконок `≤2` в разделе (глобального лимита нет); `initial_active` без повторов и неизвестных ключей; тексты и сообщения — только из JSON; синхронизировать `game/defaults/laws.json`; `tests/test_laws.py`, `tests/test_content.py`, `tests/test_paid_content.py`, `tests/test_data_driven.py`, `tests/test_ui_buttons.py` |
| Изменить дипломатию | `configs/diplomacy.json`, `game/agents/diplomacy.py`, `game/screens/politics/diplomacy.py` | Набор из 4 действий закреплён в коде, иконки — `icons`, `tests/test_diplomacy.py`, отображение на карте мира и в ответах FSM-советника |
| Изменить штаб | `configs/strategy.json`, `game/politics/strategy.py`, `game/screens/command/strategy.py` | Новое направление — запись в `keys`, `labels`, `details`, `effects`, `costs` (`money_cost`/`mana_cost`, не оба нулевые), `effect_text`, `messages`, `icons`; эффекты `money_per_order`, `mana_per_order`, `relation_per_order`, `manpower_per_order`, `raid_reduction`; `tests/test_strategy.py`, `tests/test_paid_content.py` |
| Изменить решения хода | `configs/decisions.json`, `game/politics/decisions.py`, `game/screens/politics/decisions.py` | Секции `tax/develop/recruit/spell/funding/purchase` закреплены в коде; названия, порядок и `category_icons` — JSON; налоги платные (`tax.money_cost`/`mana_cost`), изменение финансирования — `funding.money_cost`/`mana_cost` (не оба нулевые), указы — `purchase.items` с ценой > 0, эффектом (`money`/`mana`/`manpower`/`population_loss`) и `icon`; `tests/test_decisions.py`, `tests/test_ministries.py`, `tests/test_paid_content.py` |
| Добавить/изменить имперский проект, окно проектов или инфляцию | `configs/projects.json` (`tabs`, `rules`, `inflation`, `groups`, `buildings`), `game/politics/projects/` (`CATALOG`, `inflation.py`, `build_project`, `tick_projects`, `player_effect`, `enemy_effect`), `game/campaign/state/` (`projects`, `project_target`, `ensure_projects`, `inflation_*`, `inflated_*`, `end_turn`), `game/screens/realm/projects/` | Окна с `kind`: `buildings` «Строения»/`actions` «Действия»/`recruitment` «Наём», поле `hint`; группа привязывается к окну полем `tab` и содержит только проекты соответствующего `kind` (`building`/`action`); проект — ключ в `groups[].buildings` и в `buildings`: `name`, `subtitle`, `description`, `target` (`self`/`enemy`), `kind`, `money_cost`/`mana_cost` (не оба нулевые), `build_turns` 1..`rules.build_turns_max`, `effects`, `icon`; для `self` — `income_percent`, `mana_regen`, `army_power_percent`, `expense_reduction`, `raid_reduction`, `manpower_per_turn`, для `enemy` — `enemy_income_reduction`, `enemy_army_reduction`, `enemy_stability_per_turn`; потолки — `rules.max_*`; параметры инфляции — `inflation` (`free_gold`, `free_manpower`, `gold_step > 0`, `gold_step_rate`, `project_rate`, `manpower_step >= 1`, `manpower_step_rate`, `max_inflation`), формула и охват цен описаны в `game/politics/projects/inflation.py`; вкладка «Наём» берёт полки из `units.json`; синхронизировать `game/defaults/projects.json`; `tests/test_projects.py`, `tests/test_inflation.py`, `tests/test_paid_content.py`, `tests/test_ui_buttons.py` |
| Изменить пролог, доклады и тревоги | `configs/story.json`, `game/campaign/story.py`, `game/screens/narrative/story.py`, при необходимости `assets/story/` | `intro.slides` произвольны, поле `image` — путь относительно `assets/` (картинка вписывается в панель, при отсутствии файла используется плейсхолдер); состав гербов — `council_coats`; секции докладов/тревог/советов соответствуют коду; `tests/test_story.py`, `tests/test_app_flow.py` |
| Добавить сценарий или ветку советника | `configs/council.json` (`scenarios`, `states`, `transitions`, `global_transitions`, `screen`), `game/agents/fsm.py`, `game/screens/politics/council.py` | `entry` сценария и `target` переходов должны существовать в `states`; ключевые слова — без «ё»/регистра; шаблоны используют ключи `build_context`; синхронизировать `game/defaults/council.json`; `tests/test_fsm.py`, `tests/test_ui_buttons.py` |
| Добавить вкладку или ведомство | `configs/institutions.json` (`screen`, `funding`, `initial_tab`, `tabs` с `groups` и `cards`), `game/politics/institutions.py`, `game/screens/realm/institutions.py` | Ключи вкладок и карточек уникальны; `columns` — 1–3; `initial_tab` должен существовать; шаблоны используют контекст FSM плюс `capital`, `clergy` и демографию; необязательный `stats` карточки — список `{label, value}` с демографическими шаблонами (высота карточки подстраивается); иконки — существующие пути `автор/имя`; для платного ведомства — `funding: {upkeep > 0, effects}` с эффектами из `funding.effect_order`; синхронизировать `game/defaults/institutions.json`; `tests/test_institutions.py`, `tests/test_ministries.py`, `tests/test_demography.py`, `tests/test_ui_buttons.py` |
| Поправить меню, паузу, полноэкранный режим | `game/presentation/app.py`, `game/core/settings.py`, `game/screens/core/main_menu.py` | `tests/test_app_flow.py`, `tests/test_saves.py` |
| Добавить тест | `tests/test_*.py`, фикстуры в `tests/conftest.py` | Запускать `pytest`; не полагаться на реальный диск и сеть; для кнопок — `tests/test_ui_buttons.py`, для длинных текстов — `tests/test_text_fit.py` |
| Обновить правила/архитектуру | `README.md`, `docs/ARCHITECTURE.md`, этот файл | Сверить команды и пути с фактическим кодом |

### Карта экранов

| Экран | Клавиша | Файл | Назначение |
|---|---|---|---|
| Главное меню | — | `game/screens/core/main_menu.py` | Новая игра, продолжить, сохранения, выход |
| Пролог и доклады | — | `game/screens/narrative/story.py` | Полноэкранные слайды |
| Провинции | `1` | `game/screens/core/map_screen/` (base, map_view, side) | Карта провинций, выбор, развитие, хроника |
| Экономика | `2` | `game/screens/realm/economy.py` | Казна, налог, активные стройки |
| Армия | `3` | `game/screens/realm/army.py` | Найм, роспуск, людские ресурсы |
| Магия | `4` | `game/screens/command/magic.py` | Мана, цель, активные чары и заклинания четырёх типов |
| Совет | `5` | `game/screens/politics/council.py` | FSM-советник: сценарии, быстрые вопросы, переходы |
| Решения | `6` | `game/screens/politics/decisions.py` | Действия хода и завершение хода |
| Державы | `7` | `game/screens/politics/nations.py` | Карточки держав |
| Карта мира | `8` | `game/screens/command/world.py` | Обзор Европы и выбор державы |
| Дипломатия | `9` | `game/screens/politics/diplomacy.py` | Подарки, пакты, перемирия, дань |
| Штаб | `0` | `game/screens/command/strategy.py` | Приказы по направлениям |
| Ведомства | `-` | `game/screens/realm/institutions.py` | Вкладки: Верховный Совет, правительство, суд, прокуратура, Синод |
| Проекты | `=` | `game/screens/realm/projects/` (base, events, draw) | Окна «Строения» (здания), «Действия» (начинания и операции) и «Наём» (полки) |
| Политика | `P` | `game/screens/politics/support/screen.py` | Три вкладки: «Поддержка» (шкалы сословий и институтов), «Фракции и недовольство» (уровень, недовольство, дебафф), «Угроза переворота» (риск, шанс, финансирование МВД, последняя попытка) |
| Законы | `L` | `game/screens/politics/laws/` (base, events, draw) | Три раздела (экономические, военные, социальные), переключатель «Законопроекты»/«Действующие законы», внесение и отмена через Верховный Совет |
| Оборона | — (из ведомств) | `game/screens/command/military/` (base, layout, events, draw) | Министерство обороны: «Конструктор» (округа, 13 типов, свободные юниты с профилем, пропорции пола/возраста с гибким шагом, перевод, атака) и «Академии» |
| Демография | клик по каске в топбаре | `game/screens/narrative/demography.py` | Половозрастная таблица, распределения по уму и силе, сводка; закрытие кнопкой или `ESC` |
| Сохранения | — | `game/screens/core/saves.py` | Автослот и три ручных слота |

## Типовые сценарии

### 1. Изменить баланс или добавить контент через JSON

1. Найдите нужное значение или сущность в `configs/<тема>.json`.
2. Если меняете встроенный контент, обновите тот же JSON в
   `game/defaults/<тема>.json` — тесты `tests/test_content.py` проверяют
   синхронность снимков. Для отдельного набора контента достаточно
   `PEPEL_CONFIG_DIR` (снимки не трогаем).
3. Для новых сущностей используйте поля JSON: держава — `coat/icon/sprite`,
   войско/заклинание/проект — `icon` (у проектов ещё `tabs[].icon`), штаб —
   `icons`, дипломатия — `icons`, решения — `category_icons`, указы —
   `purchase.items[].icon`, политические действия и шкалы поддержки —
   `actions.items[].icon`/`support.people[].icon`/`support.institutions[].icon`;
   укажите регион/столицу в `map.json`, провинцию в
   `provinces.json` и поселения в `settlements.json`. Иконки берите только из
   девяти корней `assets/icons*`; путь — `<автор>/<имя>` или с явным корнем.
   Для новых проектов/юнитов/указов/приказов/заклинаний используйте свободные
   уникальные иконки: одну иконку можно повторить не более одного раза в
   разделе/файле не более двух раз; глобального лимита между файлами нет (`tests/test_paid_content.py`:
   `test_every_config_icon_reference_loads`,
   `test_config_icon_repetition_limits`).
4. Все войска, заклинания, приказы штаба, проекты и решения платные: укажите
   `money_cost`/`mana_cost` (хотя бы одну > 0) или `cost > 0`; парсер
   отклонит бесплатную запись и откатится на снимок. Для ведомства добавьте
   в карточку `funding: {upkeep, effects}` (содержание за уровень и эффекты
   за уровень) и при необходимости поправьте общие правила в
   `institutions.json → funding`; решения повышения/понижения появятся
   автоматически.
   Для заклинания также обязательны `category`, `duration`, `effect_text` и
   `effect` (`modifiers` для баффов/дебаффов, `instant` для проклятий);
   ритуалы и ворожба требуют `upkeep >= 1` и `residual_turns >= 1`.
   Для проекта укажите `target` (`self`/`enemy`), `build_turns` до
   `rules.build_turns_max` и `effects` из разрешённого набора; потолки
   суммирования — в `projects.json → rules`. Вкладка «Наём» отдельного
   списка полков не хранит и показывает все рода войск из `units.json`.
   Для военного контента правьте `configs/military.json`: новый тип
   подразделения — запись в `formations` и ключ в `formations_order`
   (с ценой, `domain`, `base`/`child_type`, `optimal_min`/`optimal_max`,
   иконкой), новая академия — запись в `academies` и ключ в
   `academies_order` (с ценой, `upkeep`, `cycle_turns`, провинцией),
   новый округ — запись в `districts` (строго одна на провинцию).
   У боевых единиц в `units.json` обязательны боевые поля `domain`,
   `placement`, `unit_class`, `attack`, `defense`, `advantage`, `weakness`,
   `specificity`; каждая запись — отдельный юнит, из которых в конструкторе
   собираются подразделения. Демографические доли, пороги ума/силы,
   коэффициенты рождаемости/образования/спорта и пресеты пропорций
   меняются в `configs/demography.json` (блок `composition`); статистика
   ведомств — необязательный список `stats` в карточке
   `configs/institutions.json`. Для политики правьте `configs/politics.json`:
   новое действие — запись в `actions.items` и ключ в `actions.order` (цены,
   `modes`, флаги, `unconstitutional_risk`, `review_turns`, эффекты
   `effects.support`/`effects.rules`, уникальная иконка); статусы, тексты
   экрана и форматы — в `screen`/`court.status_labels`/`court.decision_texts`/
   `messages`/`reasons`; шкалы поддержки, пороги и дебаффы фракций, формула и
   исходы переворота — в `support`/`factions`/`coup`. Для всех этих файлов
   синхронизируйте снимки в `game/defaults/`.
5. Новый тип поведения (новое действие ИИ/дипломатии, эффект заклинания,
   штаба или указа, секция доклада) требует правки Python; перечисление
   кодовых контрактов — в `README.md` и `docs/ARCHITECTURE.md`.
6. Запустите `pytest` (включая `tests/test_data_driven.py` и
   `tests/test_paid_content.py`) и `python -m game.map_audit`, если меняли
   карту.

### 2. Добавить или передвинуть провинцию

1. Опишите провинцию в `configs/provinces.json`: `key`, `name`, `terrain`,
   `owner`, `population`, `income`, `x`, `y`, `w`, `h`, `tier`.
2. Скопируйте обновлённый файл в `game/defaults/provinces.json` — иначе
   тест синхронности и `python -m game.map_audit` сообщат о расхождении.
3. Проверьте, что `key` уникален и используется в тестах/сейвах; для
   старого сейва без новой провинции `GameState.from_dict` должен
   восстановиться (см. `tests/test_nations.py`).
4. Дополнительные поселения добавьте в `configs/settlements.json`
   (`satellites`, снимок — `game/defaults/settlements.json`); центр
   провинции виден как населённый пункт и без спутников.
5. Запустите `pytest tests/test_map_features.py` и `python -m game.map_audit`.

### 3. Поправить географию карты

1. Меняйте координаты в `configs/map.json`. Все точки нормализованы по
   холсту `canvas` (сейчас 960×723): `x = пиксель_x / 960`,
   `y = пиксель_y / 723`. Подложка задаётся полем `backdrop` — это имя файла
   в `assets/`; её размеры должны совпадать с `canvas`, иначе подложка
   растянется.
2. Для границ соседей используйте общие вершины — тест
   `test_canon_neighbor_regions_share_border_vertices` проверяет стыковку
   `waldstatte` с `player`/`raven`/`ildoa` и `russy` с `dacia`.
3. Обновите снимок `game/defaults/map.json` (и `provinces.json` /
   `settlements.json`, если менялись их координаты).
4. Проверьте канон: `ildoa` — Апеннины, `player` восточнее `raven`;
   тесты `test_canon_ildoa_and_rome_lie_in_italy`,
   `test_canon_border_separates_player_and_raven` и
   `test_backdrop_is_reference_map_and_matches_canvas`.
5. Запустите `python -m game.map_audit`. Ошибки `error` нужно исправить;
   предупреждения `spacing` — подсказка о слишком близких поселениях.
6. Визуально проверьте карту headless-отрисовкой или запуском игры.

### 3а. Добавить державу

1. В `configs/nations.json` добавьте ключ в `order` и описание в `nations`
   (правитель, цвет, профиль ИИ, столица, необязательные `coat/icon/sprite`).
2. В `configs/map.json` добавьте `region_shapes[<key>]` и
   `capital_anchors[<key>]`, в `configs/provinces.json` — провинции нового
   владельца, в `configs/settlements.json` — его поселения.
3. При необходимости положите герб в `assets/coats_of_arms/` (имя из `coat`
   или `<key>.png|jpg|jpeg|webp`).
4. Обновите снимки затронутых файлов в `game/defaults/` и прогоните
   `pytest`, `python -m game.map_audit`. Пример сквозной проверки —
   `tests/test_data_driven.py`.

### 4. Добавить экран

1. Создайте класс-наследник `Screen` в подходящем подпакете `game/screens/<core|realm|politics|command|narrative>/`.
2. Реализуйте `handle_event`, `update`, `draw`; при необходимости
   `on_enter` и `on_new_game`.
3. Зарегистрируйте экран в `App.screens` и добавьте переход через
   `App.go("имя")`; при необходимости добавьте пункт в `C.NAV_ITEMS` в
   `game/config.py`.
4. Добавьте тест потока в `tests/test_app_flow.py`: переход, отрисовка,
   `pytest` в headless-режиме.

### 5. Изменить формат сохранения

1. Поля состояния меняются в `GameState.to_dict` / `from_dict` и
   `Province.to_dict` / `from_dict`.
2. Старые сохранения должны продолжать загружаться: недостающие поля
   получают значения по умолчанию, а неверные типы дают `ValueError`.
3. Если формат несовместим принципиально, увеличьте `SAVE_VERSION` в
   `game/campaign/saves.py` и опишите миграцию.
4. Проверьте `tests/test_saves.py`, `tests/test_state.py` и
   `tests/test_config_integration.py`.

## Соглашения кода

* Python 3.11+, в каждом модуле `from __future__ import annotations`.
* Публичные функции и классы — с краткими docstring по-русски; методы
  экранов наследуют контракт `Screen`.
* Состояние и поведение — в классах (`GameState`, `Metrics`, `Province`,
  `ForeignNation`, `MapCamera`, `MapViewport`,
  `SettlementPlateLayout`, `ConfigLoader`, `SaveRepository`).
* Чистые функции — только там, где нет состояния: `validation.py`,
  `ui.py`, геометрия `mapview.py`, доменные операции `ai.py`,
  `diplomacy.py`, `strategy.py`, `decisions.py`, `projects.py`.
* Типы аннотируются везде, где это возможно; используется `X | None`,
  `list[...]`, `dict[...]`.
* Длина строки — до 100 символов (`pyproject.toml`). Проверка:
  `ruff check .`. Конфигурация ruff намеренно строгая к импортам и
  неиспользуемым подавлениям.
* Не переименовывайте публичные методы, ключи провинций и держав,
  значения `SAVE_PHASES`, имена слотов и ключи JSON без обновления тестов
  и документации.
* Комментарии объясняют «почему», а не пересказывают код. Магические
  числа выносите в именованные константы.

## Конфиги, фоллбеки и синхронность

* `game/core/content.py` — `ConfigLoader` и функции `load_packaged(name)`,
  `load_shipped(name, parser)`, `load_validated(name, default, parser)`.
  Пользовательский `configs/<name>.json` рекурсивно накладывается на
  упакованный снимок `game/defaults/<name>.json`; ошибка парсера
  превращается в предупреждение `Конфиг ... отклонён: ...` и откат на снимок.
  `load_shipped` используется для карты, провинций и поселений.
* `PEPEL_CONFIG_DIR` переопределяет каталог конфигов; `PEPEL_DATA_DIR` —
  каталог сохранений и настроек. Оба читаются лениво.
* `game/defaults/` содержит синхронные снимки всех 19 конфигов (включая
  `map.json`, `provinces.json`, `settlements.json`, `council.json`,
  `institutions.json`, `projects.json`, `military.json`, `demography.json`,
  `politics.json` и `laws.json`). Тесты
  `tests/test_content.py` требуют совпадения `configs/<name>.json` и
  `game/defaults/<name>.json`; `map_audit` дополнительно сверяет карту и
  провинции. После правки встроенного `configs/*.json` обновляйте снимок;
  отдельный контент в `PEPEL_CONFIG_DIR` можно вести без снимков.
* Пропавшие ассеты не пишут в консоль: `assets.raw()`, `assets.icon()`,
  `assets.coat()` и хелперы кэшируют `None`/фоллбек, а экраны рисуют
  плейсхолдеры.
* Иллюстрации девяти слайдов пролога лежат в `assets/story/`
  (`prologue_01.png` … `prologue_09.png`, по 548×306). Слайд ссылается на них
  полем `image` в `configs/story.json → intro.slides` (путь относительно
  `assets/`); `StoryScreen` вписывает картинку в левую панель с сохранением
  пропорций, а без файла откатывается на собираемую иллюстрацию.
* Гербы держав лежат в `assets/coats_of_arms/`; поле `coat` в
  `nations.json` имеет приоритет над `NATION_COATS`, а для новой державы
  без записи в карте файл ищется по ключу (`<key>.png|jpg|jpeg|webp`). Если
  файла нет, используются `icon` из конфига, `NATION_ICONS` и `GUI_RECTS`.
  В главном меню показывается только имперский герб.

## Тесты и проверки

```bash
pytest                          # весь набор
pytest tests/test_map_features.py
pytest -k "map or world"        # выборочно
ruff check .
python -m game.map_audit
```

Основные файлы тестов:

* `test_state.py` — метрики, ходы, экономика, армия, магия и активные
  эффекты, сериализация;
* `test_magic.py` — четыре категории заклинаний, валидация JSON, тексты и
  выбор цели;
* `test_nations.py` — державы и миграция старых сейвов;
* `test_ai.py`, `test_diplomacy.py`, `test_strategy.py`,
  `test_decisions.py`, `test_paid_content.py`, `test_story.py` — доменные
  подсистемы и обязательная оплата контента;
* `test_saves.py` — сохранения, автослот, миграции и настройки;
* `test_content.py`, `test_validation.py`,
  `test_config_integration.py` — загрузчик, снимки `game/defaults/`,
  валидаторы, фоллбек в subprocess;
* `test_data_driven.py` — сквозное добавление державы, провинции, поселения,
  войска, заклинания, направления штаба, слайда, вкладки ведомства и
  категорий решений только через JSON, включая отрисовку экранов;
* `test_map_features.py` — камера, LOD, плашки, туман, канон карты;
* `test_assets.py` — загрузка значков, кэш, тинт и фоллбек;
* `test_fsm.py` — FSM-советник: сценарии, переходы, условия, контекст,
  сброс, новый сценарий и фоллбек из JSON;
* `test_institutions.py` — ведомства: вкладки, карточки, иконки, шаблоны,
  фоллбек, переключение вкладок, прокрутка колесом и скроллбаром,
  адаптивные описания и новая вкладка из JSON;
* `test_ministries.py` — финансирование ведомств: уровни 0–3, кнопки
  «уменьшить/увеличить» на карточках и платные решения, ежеходное списание
  содержания, влияние на армию, ману и расходы, предел экономии,
  сериализация и миграция старых сохранений, отказ парсеров от бесплатных
  правил;
* `test_demography.py` — демография: возрастные и половые группы, гауссовы
  распределения ума и силы, рождаемость/смертность/естественное движение,
  влияние финансирования образования/здравоохранения/соцобеспечения,
  грамотность/учащиеся/спортсмены, семь категорий грамотности и семь
  категорий боеготовности и их сохранение/миграция, пропорции и квоты в
  конструкторе, блок `stats` ведомств;
* `test_politics.py`, `test_politics_factions.py`, `test_politics_support.py`,
  `test_politics_court.py`, `test_politics_enactment.py`,
  `test_politics_discontent.py`, `test_politics_coup.py` — политика: разбор и
  валидация `politics.json`, платные указы/законы и режимы, немедленные
  эффекты поддержки и правил, детерминированный суд, сроки, отмена с
  обращением эффекта и штрафом, шкалы поддержки и 4-летний пересмотр
  выборных институтов, недовольство и активные дебаффы фракций, формула
  вероятности переворота с МВД и поддержкой слоёв, обе ветки, повторы,
  сохранение и миграция;
* `test_politics_ui.py`, `test_politics_support_ui.py`,
  `test_politics_overview_ui.py` — интерфейс политики: досье и уведомления
  Верховного Суда, три вкладки экрана «Политика», иконки, пустые данные,
  без партии, прокрутка, подписи кнопок и headless-рендер;
* `test_laws.py` — имперские законы: строгая валидация `laws.json` и лимиты
  иконок, стартовые законы, внесение/отмена с ценами, запретами и сроками,
  детерминированные решения Верховного Совета, эффекты на экономику/ману/
  демографию/армию/формирования, сериализация и миграция старых сейвов,
  экран «Законы» (разделы, режимы, прокрутка, клики, уведомления, пустые
  состояния, без партии);
* `test_projects.py` — имперские проекты: вкладки и 146 зданий, уникальные
  иконки, стройка и оплата, эффекты игрока и соседей, потолки, миграция и
  сериализация, экран «Проекты» (селекторы только на «Постройках», вкладка
  «Наём», подсказки вкладок, прокрутка и найм);
* `test_inflation.py` — инфляция золотых цен: нулевой множитель на старте,
  вклад золота, завершённых проектов и людских ресурсов, потолок, строгая
  валидация `inflation`, проверка средств и списание по инфлированной цене
  проектов, найма, формирований, академий и развития провинций, подписи цен;
* `test_military.py` — военная система: 13 платных типов подразделений,
  3 академии, боевые/RPS-поля всех 82 единиц, размещение по рельефу и
  авианосцам, звания и пороги, статусы укомплектованности, конструктор,
  перевод и стоимость переброски, половозрастные профили юнитов и пропорции
  конструктора, открытие академий и содержание только активных, циклы
  выпуска и назначение офицеров/генералов, инварианты боёв, захват округа
  и потери, сериализация и миграция, экран и слой карты;
* `test_package_layout.py` — не больше пяти `.py` в каждом пакете `game/`,
  старые пути импорта как ленивые псевдонимы канонических модулей и
  отсутствие pygame при `import game`;
* `test_ui_buttons.py` — влезание подписей всех кнопок без многоточий,
  включая динамические подписи экрана «Проекты», экрана «Законы», вкладки
  политики и состояния без партии;
* `test_army_screen.py`, `test_data_driven.py` — тексты экрана «Армия» из
  `rules.json → army.screen` и проверка отсутствия жёстко зашитых русских
  строк в data-driven экранах (`army.py`, `institutions.py`, `court.py`,
  `projects/*`, `politics/support/screen.py`, `politics/laws/*`);
* `test_text_fit.py` — адаптивный перенос описаний юнитов, держав,
  заклинаний и категорий магии, подбор кегля и отсутствие обрезки;
* `test_app_flow.py` — полный поток интерфейса, горячие клавиши, пауза,
  сохранение/загрузка, прокрутка чата совета, отрисовка всех экранов.

Правила для новых тестов: без сети и внешних сервисов (FSM-советник
полностью локальный), без записи в пользовательский `data/` (фикстура
`data_dir`), без `pygame.surfarray`/numpy в окружении проекта. Для карты используйте `pygame.Rect` и `mapview.point` вместо
пиксельных констант, где возможно.

## Работа с ассетами

Ассеты лежат в `assets/` и необязательны. Значки ищутся во всех каталогах
из `assets.ICON_ROOTS`: `icons/`, `icons_machines/`, `icons_building/`,
`icons_police/`, `icons_vehicles/`, `icons_boats/`, `icons_crosses/`,
`icons_guns/`, `icons_sea/` по пути
`<автор>/<имя>` → `<корень>/000000/transparent/1x1/<автор>/<имя>.png`.
Можно указать и явный корень (`icons_guns/skoll/lee-enfield`). При
совпадении имён берётся первый подходящий каталог в порядке `ICON_ROOTS`.
Новый значок: добавьте алиас в `ICON_FILES` (или соответствующий словарь)
в `game/presentation/assets.py` и положите файл; если файла нет, вернётся `None` и
экран покажет фоллбек. Для нового контента имя значка можно задать прямо в
JSON (`icon` у войск, заклинаний, проектов, указов, вкладок и карточек
ведомств, `icons` у штаба и дипломатии, `category_icons` у решений,
`icon`/`sprite` у держав); экраны читают его через `assets.unit_icon`,
`spell_icon`, `strategy_icon`, `diplomacy_icon`, `decision_icon`,
`nation_icon`, `nation_sprite`, а значки проектов и указов — напрямую
`assets.icon` по полям JSON. Для нового контента выбирайте свободные
уникальные иконки: одну иконку можно повторить не более одного раза в
разделе/файле не более двух раз; глобального лимита между файлами нет; `tests/test_paid_content.py`
проверяет загрузку всех ссылок и лимиты повторов. Кэши сбрасываются
`assets.clear_cache()` в тестах.

Гербы держав лежат в `assets/coats_of_arms/`. Для встроенных держав файлы
заданы в `NATION_COATS` (`game/presentation/assets.py`): Империя — `empire.jpg`,
остальные — `republic.jpg`, `commonwealth.jpg`, `antanta.jpg`,
`federation.jpg`, `ildoa.jpg`, `principality.jpg` и `waldstatte.png`.
Поле `coat` в `nations.json` важнее карты; новая держава без файла в карте
находит `<key>.png|jpg|jpeg|webp` автоматически. Если файла нет, держава
откатывается на `icon` из конфига/`NATION_ICONS` или старый GUI-щит. В
главном меню показывается только имперский герб; в прологе и докладах
слайды о державах выводят гербы соседей (список `council_coats` в
`story.json`; для всех соседей — двумя рядами медальонов). Рисование
выполняют `draw_coat` и `draw_coat_card` (принимают `filename` — вписывание
с сохранением пропорций, скругление, рамка/паспарту). Если файла нет, обе
функции возвращают `None` без предупреждений, а экран рисует плейсхолдер.

## Процесс внесения изменений

1. Сделайте небольшое связное изменение и сразу покройте его тестом или
   проверкой рендера.
2. Обновите документацию, если изменились команды, пути, конфиги или
   поведение для пользователя.
3. Прогоните `ruff check .`, `pytest`; для карты — `python -m game.map_audit`.
4. Не коммитьте `venv/`, `data/`, `__pycache__/`, `.pytest_cache/`,
   `.ruff_cache/` — они в `.gitignore`.
5. Не ломайте совместимость сохранений и публичные ключи без явной
   причины; если изменение неизбежно, опишите миграцию в тесте и в
   `docs/ARCHITECTURE.md`.

## FAQ

**Почему в консоли нет предупреждений о `map.png` или `parchment2.png`?**
Так задумано: ассеты необязательны. `game/presentation/assets.py` молча возвращает
`None`, а экран рисует плейсхолдер. Если ассет должен быть, проверьте
путь и `assets.asset_path`.

**Почему в логе появилось «Конфиг ... отклонён»?**
`load_validated`/`load_shipped` нашли синтаксическую или семантическую
ошибку в JSON и перешли на упакованный снимок из `game/defaults/`.
Проверьте JSON и сообщение парсера; после исправления перезапустите игру.
Для карты быстрее всего помогает `python -m game.map_audit`.

**Почему тест синхронности падает после правки `configs/map.json` или другого конфига?**
`tests/test_content.py` сравнивает каждый `configs/*.json` с упакованным
снимком `game/defaults/*.json`; `map_audit` дополнительно сверяет `map.json`
и `provinces.json`. Скопируйте обновлённый JSON в
`game/defaults/<имя>.json`. Если вы ведёте отдельный набор контента через
`PEPEL_CONFIG_DIR`, снимки менять не нужно.

**`map_audit` пишет `точка в море` или `точка вне региона` для поселения.**
Поселение должно лежать на суше и внутри `region_shapes[owner]` (с учётом
`land_holes`). Поправьте `nx/ny` в `configs/settlements.json` или геометрию
региона. Проверьте, что провинция принадлежит тому же владельцу.

**`map_audit` пишет `spacing`: что это?**
Предупреждение, что два населённых пункта ближе 6 px на эталонной
карте 960×723. Это не ошибка загрузки, но подсказка для ручной доводки:
разнесите точки или уменьшите плотность спутников.

**Почему на карте не видно некоторых поселений?**
Работает LOD: на масштабе 1.0 видны только столицы, дальше добавляются
`regional` → `city` → `village` (пороги `LOD_THRESHOLDS` в
`game/mapping/mapview/`). Приблизьте карту колесом или `+`.

**Плашка выбранной провинции не влезает.**
`SettlementPlateLayout` сначала пробует ближние смещения, затем для
выбранного поселения — расширенный поиск и скан свободного места в
`bounds`. Если подписей слишком много, увеличьте `bounds` в
`map_screen.py` или уменьшите шрифт/паддинг в `_plate_style`.

**Не видно всех полков, заклинаний, приказов штаба, карточек ведомств, проектов или подразделений.**
Список больше высоты панели, поэтому он прокручивается колесом мыши
(подсказка «колесо мыши — прокрутка» на экране) или перетаскиванием
скроллбара. Кнопки прокрученных строк не активны за пределами viewport;
прокрутите список или используйте экран «Решения», где все действия собраны
в одном прокручиваемом перечне. В чате совета нижняя строка всегда
выравнивается по нижнему краю области сообщений: при `scroll = 0` последний
пузырь целиком виден с отступом, а максимальная прокрутка докручивает до
самого первого сообщения.

**Как добавить вкладку или министерство в «Ведомства»?**
Допишите объект в `configs/institutions.json → tabs` (или карточку в
`groups[].cards`), укажите уникальные `key`, тексты, `facts` с шаблонами
`{money}`, `{turn}`, `{capital}` и т. д., существующий `icon`
(`автор/имя` из `assets/icons*`). Чтобы ведомство можно было финансировать,
добавьте ему `funding: {"upkeep": 5, "effects": {"wellbeing": 1}}` (эффекты
— из `institutions.json → funding.effect_order`, `upkeep > 0`). Затем
синхронизируйте `game/defaults/institutions.json` и прогоните
`pytest tests/test_institutions.py tests/test_ministries.py tests/test_ui_buttons.py`.
Карточки рисуются адаптивно, поэтому длинные описания уменьшают кегль, а не
обрезаются.

**Как устроено финансирование ведомств и как его изменить?**
Уровни хранения — `GameState.institution_funding` (0–3, старт 1), правила и
подписи — `configs/institutions.json → funding`, содержание и эффекты —
`funding` у каждой карточки. На экране **«Ведомства»** прямо на карточках
каждого финансируемого ведомства есть кнопки **«− Уменьшить»** и
**«+ Увеличить»** с ценой шага; они вызывают те же платные решения, что и
раздел «Решения → Ведомства». Справа в сводке поле **«Шаг финансирования»**
задаёт произвольный шаг 1–3: цена умножается на шаг, а у границы диапазона
шаг уменьшается до оставшегося числа уровней. Подписи кнопок, поле шага и
формат цены задаются в `institutions.json → funding` (`decrease_label`,
`increase_label`, `step_min`/`step_max`/`step_default`, `step_label`,
`step_placeholder`, `step_cost_format`), а разовая административная цена — в
`configs/decisions.json → funding.money_cost`/`mana_cost`. Содержание
списывается каждый ход в `GameState.end_turn()`, а эффекты меняют силу
армии (`army_power_bonus`), восстановление маны (через `wellbeing` и
`prestige`) и общие расходы (`expense_reduction`, не выше
`max_expense_reduction`). Общее содержание и экономия видны в
подзаголовке экрана ведомств, в экономике, на карте и в докладе
интендантства. Старые сохранения без поля финансирования получают уровни
по умолчанию; при изменении диапазона уровней `ensure_funding()`
ограничивает значения.

**Заклинание не применяется или действует не так, как ожидалось.**
Молитвы и ритуалы накладывают бафф на игрока, проклятия и ворожба — на
выбранную на экране «Магия» державу-цель. Ритуалы и ворожба каждый ход
основной фазы списывают ману поддержания; если её не хватает, эффект
прерывается. После основной фазы ритуал/ворожба действуют ещё
`residual_turns` ходов без поддержания. Повторно наложить уже активное
заклинание нельзя (причина «Это заклинание уже действует»), а одно и то же
заклинание применяется один раз за ход. Проверьте категорию, `duration`,
`upkeep`, `residual_turns` и `effect.modifiers`/`instant` в
`configs/spells.json`; для нового типа модификатора нужен код в
`game/campaign/state/`. Модификатор `sorcery_resistance` (0..1) ослабляет
негативные эффекты враждебной ворожбы на указанную долю, пока действует
заклинание (например, «Обряд живой маны» даёт 50%).

**Где строить имперские проекты и нанимать полки?**
Экран **«Проекты»** открывается клавишей `=`. В окне **«Строения»**
выберите провинцию и нажмите «Построить» на карточке здания; в окне
**«Действия»** выберите провинцию и (для враждебных операций) державу-цель.
Золото/мана спишутся сразу, а эффект заработает после завершения
выполнения (`build_turns` ходов). На вкладке **«Наём»** селекторы намеренно
скрыты — она показывает все 82 рода войск из `units.json` и нанимает полки
кнопкой «Нанять». Селекторы провинции и цели показываются по назначению:
провинция нужна «Строениям» и «Действиям», цель — только окну с враждебными
проектами. Подсказку прокрутки окна можно изменить полем `hint` в
`configs/projects.json → tabs` (без него берётся `screen.scroll_hint`).

**Почему цены в золоте растут?**
Инфляция задаётся в `configs/projects.json → inflation` и пересчитывается из
текущей казны, числа завершённых проектов и людских ресурсов по прозрачной
формуле (`game/politics/projects/inflation.py`). На старте множитель равен
1.0; инфляция влияет на золотые цены проектов, найма, формирований,
академий/лагерей и развития провинций, но не на ману.

**Почему решение или приказ недоступны?**
Каждый юнит, приказ штаба, налог, изменение финансирования ведомства, указ
и имперский проект имеют цену в золоте и/или мане. При нехватке средств
решение или кнопка показывается неактивной с причиной («Не хватает золота…»
/ «Не хватает маны…»). Цена
приказа штаба списывается при включении и возвращается при отмене до конца
хода; после завершения хода приказы сбрасываются без возврата, так как уже
исполнены. Решение о финансировании списывает только разовую
административную цену, а новое содержание ведомства удерживается каждый ход.

**Где слоты строительства на экране «Экономика»?**
Слотов больше нет: экран показывает список активных строек с остатком
ходов. Строить можно одновременно в любой провинции, если хватает золота;
в одной провинции новая стройка начинается после завершения предыдущей.
Срок задаёт `development.build_turns` в `configs/rules.json`, а завершение
обрабатывает `GameState.tick_construction()` в конце хода.

**Почему после «Развить» уровень провинции не вырос сразу?**
Развитие теперь идёт через стройку: золото списывается при запуске, а
уровень и население — после `development.build_turns` завершений хода.
Прогресс виден на экранах «Экономика» и «Провинции» (кнопка «Стройка · N х.»),
а событие о завершении попадает в доклады и хронику.

**Тесты падают с ошибкой дисплея / `no fast renderer available`.**
Убедитесь, что запускаете через `pytest` (фикстуры сами ставят dummy
драйверы). Для ручного headless-запуска задайте
`SDL_VIDEODRIVER=dummy SDL_AUDIODRIVER=dummy`. Предупреждение
`no fast renderer available` в dummy-режиме безвредно.

**Вместо кириллицы квадраты.**
Установите системный шрифт с кириллицей (`fonts-dejavu` в Debian/Ubuntu
или Liberation/Noto). `game/presentation/ui/` ищет его через `pygame.font.match_font`.

**Советник отвечает «Не понял запрос» или не переходит в нужную ветку.**
FSM ищет подстроки ключевых слов без учёта регистра и «ё»: сначала в
`states.<текущий>.transitions`, затем во входных `scenarios`, затем в
`global_transitions`. Добавьте ключевое слово или новое состояние в
`configs/council.json`, проверьте, что `target`/`entry` есть в `states`,
синхронизируйте `game/defaults/council.json` и прогоните
`pytest tests/test_fsm.py tests/test_ui_buttons.py`. Сеть и языковая модель
не используются.

**Я добавил кнопку/экран, но клик ничего не делает.**
Проверьте три места: экран зарегистрирован в `App.screens`; кнопка
добавлена в список, который передаётся в `handle_buttons` и
`draw_buttons`; экран получает `handle_event` из `App._handle_events`.
Также проверьте, что `on_enter()` обновляет данные при переходе.

**Как добавить картинку к слайду пролога?**
Положите файл в `assets/` (например, `assets/story/my_slide.png`) и
добавьте слайду поле `"image": "story/my_slide.png"` в
`configs/story.json → intro.slides`, затем синхронизируйте
`game/defaults/story.json`. Картинка рисуется слева с сохранением
пропорций; без файла остаётся иллюстрация-плейсхолдер. Девять штатных
панелей взяты из исходной сетки 3×3 и лежат в `assets/story/`.

**Почему тест кнопок ругается на многоточие `…`?**
`Button.draw` обрезает подпись по доступной ширине с учётом значка
(`Button.available_label_width()`). Увеличьте `rect.width`, уменьшите
`font_size` или сократите динамическую подпись; после правки прогоните
`pytest tests/test_ui_buttons.py` — тест проверяет как статические кнопки
всех экранов и паузы, так и динамические состояния провинций, магии,
совета и слайдов.

**Описание юнита или державы обрезается / не влезает в карточку.**
Длинные тексты рисуются через `ui.draw_fitted_text(...)` (или
`ui.fit_wrapped_text` + `FittedText`, если нужен расчёт до отрисовки):
помощник переносит слова и уменьшает кегль от `preferred_size` до `min_size`,
пока блок не поместится в `rect`, а многоточие оставляет только в крайнем
случае. Для однострочных заголовков и имён используйте `ui.fit_text_line`.
Проверьте, что вызов идёт в правильный `rect` (методы `_description_rect`,
`_agenda_rect`, `_cost_rect` на экранах), и прогоните
`pytest tests/test_text_fit.py`: тест отрисовывает все экраны и проверяет,
что ни одно слово не потеряно и высота с шириной не превышены.

**Сохранение старого формата не загружается.**
`GameState.from_dict` должен достраивать недостающие державы, провинции
и поля разведки. Добавьте кейс в `tests/test_nations.py` или
`tests/test_saves.py`; не повышайте `SAVE_VERSION` без необходимости.

**Почему `pytest` показывает предупреждения, но все тесты зелёные?**
Это предупреждения pygame о dummy-видеодрайвере. Они не относятся к
логике игры; ошибкой считается только падение теста или `ruff check`.

**Где менять тексты интерфейса?**
Тексты экранов и правил — в `configs/*.json` (например, `story.json`,
`decisions.json`, `council.json`, `politics.json → screen/court/messages`,
`laws.json → screen/messages`, `rules.json → army.screen`,
`projects.json → screen`, а также `institutions.json → screen`). Экраны
читают подписи, иконки, статусы и форматы из JSON (`game.core.content.render`
для шаблонов); зашивать русские строки в `army.py`, `institutions.py`,
`court.py`, `projects/*`, `politics/support/screen.py` и
`politics/laws/*` нельзя — это проверяет `tests/test_data_driven.py`.

**Как добавить военный контент без правки Python?**
Типы подразделений, округа, академии, стартовые формирования, бои и RPS
описаны в `configs/military.json`, боевые единицы — в `configs/units.json`,
а доли/пороги/коэффициенты демографии и пресеты пропорций — в
`configs/demography.json`. Добавьте запись, ключ в соответствующий
`*_order`, укажите платную цену и реально существующую иконку, скопируйте
JSON в `game/defaults/` и прогоните `pytest tests/test_military.py
tests/test_demography.py tests/test_content.py`. Военный слой карты и
конструктор подхватят новые записи автоматически.

**Откуда берутся пол, возраст, ум и сила юнитов и как задать пропорции подразделения?**
При найме `GameState.recruit()` создаёт `UnitInstance` и сэмплирует профиль
через `demography.sample_profile()`: пол и возрастную группу по долям
`sexes`/`age_groups`, ум и силу — по гауссовым порогам из
`configs/demography.json`. Дети в армию не попадают (`military_allowed`).
В конструкторе обороны кнопки «Пол: …» и «Возраст: …» переключают пресеты
`composition.presets` (доли в сумме 100); поле шага и кнопки «−»/«+» у
каждой группы меняют долю на введённый шаг (`composition.step_min`..
`composition.step_max`, по умолчанию `composition.step`). Методы
`cycle_sex_shares`, `cycle_age_shares`, `adjust_share_by_step`,
`adjust_sex_share`, `adjust_age_share`, `set_composition` доступны и из
тестов; для составных типов элементы пропорций отключены. При явной
передаче пропорций `create_formation()` проверяет фактический состав
выбранных юнитов по `quota_counts()` и возвращает причину
`composition_mismatch` при расхождении; без явных пропорций состав
свободный. Профиль и доли сохраняются в сейве, старые сейвы получают
значения по умолчанию.

**Где смотреть статистику демографии, образования и спорта?**
Клик по плашке людских ресурсов (каска) в топбаре открывает экран
`demography` (`game/screens/narrative/demography.py`): половозрастную
таблицу, распределения по уму и силе и сводку; тексты задаются в
`configs/demography.json → screen`. Кроме того, в карточках ведомств
образования, здравоохранения и социального обеспечения
(`configs/institutions.json → tabs → groups → cards → stats`) есть
компактный блок `stats`.
Контекст шаблонов строит `game.society.demography.build_context()` и
подмешивает `game.politics.institutions.build_context()`. Рождаемость и
смертность зависят от финансирования `social_welfare`, `healthcare` и
`education`, среднего развития провинций игрока и завершённых проектов
(`birth_rate_bonus` / `death_rate_reduction`); грамотность — от `education`,
развития провинций и проектов (`literacy_bonus`), а семь категорий
грамотности сдвигаются с её прогрессом без хода; семь категорий
боеготовности считаются детерминированно из способностей населения,
состояния армии, выпускников академий и боёв, хранятся в
`DemographyState.readiness_levels` и показываются на экране статистики;
учащиеся, спортсмены и коэффициенты `study`/`sport` — от `education` и
`healthcare`. Прогнозные
показатели пересчитываются без хода при изменении условий, а каждый ход
`GameState.end_turn()` вызывает `demography.tick()` и синхронизирует
`metrics.manpower`. `Metrics` при этом не расширяется: состояние хранится в
`GameState.demography` (`DemographyState`).

**Как принять указ или закон, что делает суд и как работает поддержка?**
Действия — `configs/politics.json → actions` (10 платных действий,
`modes` `decree`/`law`). Принятие — `GameState.enact_political_action(key,
mode)`: цена списывается атомарно, эффекты поддержки применяются сразу в
границах `support.min..max`, правила (`income_percent`,
`expense_reduction`, `army_power_percent`, `mana_regen`,
`stability_per_turn`, `birth_rate_bonus`) действуют через
`political_rule_effect()`. Закон (`mode="law"`) никогда не отменяется
судом; указ с `unconstitutional_risk > 0` попадает в `review_decrees` со
сроком `review_turn = turn + review_turns` и проверяется в `end_turn()`
детерминированно (`CourtRules.roll()` — sha256 от
`decision_salt|action_key|enacted_turn|review_turn`). Отмена переносит указ
в `overturned_decrees`, снимает его правила, обращает эффект поддержки и
списывает `overturn_money_penalty`; досье видно на вкладке «Верховный Суд»
экрана «Ведомства» (`game/screens/realm/court.py`). Каждые
`recalculation.period_turns` (48) ходов выборные институты из
`recalculation.institutions` получают сдвиг по формуле `(approval −
support_threshold) / shift_divisor`, ограниченный `±max_shift`;
`action_only_institutions` (армия, Синод) меняются только действиями.

**Откуда недовольство фракций, дебаффы и переворот?**
`configs/politics.json → factions`: недовольство равно
`clamp(discontent_source − поддержка, discontent_min, discontent_max)`, а
при достижении порогов `unrest`/`discontent`/`extreme` (35/55/75) активна
только наивысшая достигнутая ступень дебаффа (`income_multiplier`,
`army_power_multiplier`, `mana_regen_bonus`, `stability_per_turn`) —
`GameState.faction_debuffs()`/`faction_state_report_lines()`. При крайнем
недовольстве (75) `resolve_coup_if_due()` в конце хода выбирает самую
недовольную фракцию, ещё не пытавшуюся в этом кризисе; вероятность из
`coup.probability` учитывает недовольство, финансирование
`funding_key` (МВД, `internal_affairs`) и взвешенную поддержку слоёв
`other_support_weights`, ограничена `min..max`. Жребий детерминирован:
`coup_roll(faction, turn)` — sha256 от `coup:<faction>:<turn>`, 8 байт по
модулю `1_000_000`; исходы `success`/`failure` меняют поддержку и правила
(`coup_rule_effects`), попытка сохраняется в `last_coup_attempt`, а
отметка об участии сбрасывается при снижении недовольства ниже порога.
Экран **«Политика»** (`P`, `game/screens/politics/support/screen.py`)
показывает шкалы, фракции и риск переворота; без партии вкладки
заблокированы.

**Почему старый импорт `game.state` или `game.screens.map_screen` всё ещё работает?**
Реализация перенесена в пакеты (`game/campaign/state/`,
`game/screens/core/map_screen/` и т. д.), а старые пути зарегистрированы
как ленивые псевдонимы в `game/__init__.py` и `game/screens/__init__.py`.
При импорте старого пути подгружается канонический модуль и возвращается
тот же объект модуля; проверка — в `tests/test_package_layout.py`.
