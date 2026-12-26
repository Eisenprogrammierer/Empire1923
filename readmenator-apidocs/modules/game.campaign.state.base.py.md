# `game.campaign.state.base`

> Source: [game/campaign/state/base.py:1](../../game/campaign/state/base.py#L1) | language `py` | coverage 100.0% | [API index](../index.md)

Базовая часть состояния партии: поля, видимость, экономика и армия.

Выделено из `[`game.campaign.state`](game.campaign.state.__init__.py.md)` в миксин `[`GameStateBase`](#gamestatebase)`. Модели
(провинции, метрики, державы, эффекты) живут в ``models.py``; магия, ход и
сериализация — в соседних миксинах.

## Contents

- **Classes:** [`GameStateBase`](#gamestatebase)

## Call Graph

Solid arrows stay in this module, dashed arrows leave it.

```mermaid
flowchart LR
    n_game_campaign_state_base_py__GameStateBase___post_init__(["GameStateBase.__post_init__"])
    n_game_campaign_state_base_py__GameStateBase_ensure_demography(["GameStateBase.ensure_demography"])
    n_game_campaign_state_base_py__GameStateBase_ensure_funding(["GameStateBase.ensure_funding"])
    n_game_campaign_state_base_py__GameStateBase_ensure_magic(["GameStateBase.ensure_magic"])
    n_game_campaign_state_base_py__GameStateBase_ensure_military(["GameStateBase.ensure_military"])
    n_game_campaign_state_base_py__GameStateBase_ensure_nations(["GameStateBase.ensure_nations"])
    n_game_campaign_state_base_py__GameStateBase_ensure_observed(["GameStateBase.ensure_observed"])
    n_game_campaign_state_base_py__GameStateBase_ensure_politics(["GameStateBase.ensure_politics"])
    n_game_campaign_state_base_py__GameStateBase_ensure_projects(["GameStateBase.ensure_projects"])
    n_game_campaign_state_base_py__GameStateBase_ensure_strategy(["GameStateBase.ensure_strategy"])
    n_game_campaign_state_base_py__GameStateBase_ensure_support(["GameStateBase.ensure_support"])
    n_game_campaign_state_base_py__GameStateBase_political_rule_effects(["GameStateBase.political_rule_effects"])
    n_game_campaign_state_base_py__GameStateBase_active_political_acts(["GameStateBase.active_political_acts"])
    n_game_campaign_state_base_py__GameStateBase_political_rule_effect(["GameStateBase.political_rule_effect"])
    n_game_campaign_state_base_py__GameStateBase_observe_province(["GameStateBase.observe_province"])
    n_game_campaign_state_base_py__GameStateBase_get_province(["GameStateBase.get_province"])
    n_game_campaign_state_base_py__GameStateBase_visibility_at(["GameStateBase.visibility_at"])
    n_game_campaign_state_base_py__GameStateBase_province_visibility(["GameStateBase.province_visibility"])
    n_game_campaign_state_base_py__GameStateBase_is_observed(["GameStateBase.is_observed"])
    n_game_campaign_state_base_py__GameStateBase_fog_by_owner(["GameStateBase.fog_by_owner"])
    n_game_campaign_state_base_py__GameStateBase_nation_provinces(["GameStateBase.nation_provinces"])
    n_game_campaign_state_base_py__GameStateBase_nation_population(["GameStateBase.nation_population"])
    n_game_campaign_state_base_py__GameStateBase_nation_income(["GameStateBase.nation_income"])
    n_game_campaign_state_base_py__GameStateBase_effective_nation_army(["GameStateBase.effective_nation_army"])
    n_game_campaign_state_base_py__GameStateBase_army_power(["GameStateBase.army_power"])
    n_game_campaign_state_base_py__GameStateBase_strongest_foreign(["GameStateBase.strongest_foreign"])
    n_game_campaign_state_base_py__GameStateBase_tax_income_preview(["GameStateBase.tax_income_preview"])
    n_game_campaign_state_base_py__GameStateBase___post_init__ --> n_game_campaign_state_base_py__GameStateBase_ensure_demography
    n_game_campaign_state_base_py__GameStateBase___post_init__ --> n_game_campaign_state_base_py__GameStateBase_ensure_funding
    n_game_campaign_state_base_py__GameStateBase___post_init__ --> n_game_campaign_state_base_py__GameStateBase_ensure_magic
    n_game_campaign_state_base_py__GameStateBase___post_init__ --> n_game_campaign_state_base_py__GameStateBase_ensure_military
    n_game_campaign_state_base_py__GameStateBase___post_init__ --> n_game_campaign_state_base_py__GameStateBase_ensure_nations
    n_game_campaign_state_base_py__GameStateBase___post_init__ --> n_game_campaign_state_base_py__GameStateBase_ensure_observed
    n_game_campaign_state_base_py__GameStateBase___post_init__ --> n_game_campaign_state_base_py__GameStateBase_ensure_politics
    n_game_campaign_state_base_py__GameStateBase___post_init__ --> n_game_campaign_state_base_py__GameStateBase_ensure_projects
    n_game_campaign_state_base_py__GameStateBase___post_init__ --> n_game_campaign_state_base_py__GameStateBase_ensure_strategy
    n_game_campaign_state_base_py__GameStateBase___post_init__ --> n_game_campaign_state_base_py__GameStateBase_ensure_support
    n_game_campaign_state_base_py__GameStateBase_political_rule_effects --> n_game_campaign_state_base_py__GameStateBase_active_political_acts
    n_game_campaign_state_base_py__GameStateBase_political_rule_effect --> n_game_campaign_state_base_py__GameStateBase_political_rule_effects
    n_game_campaign_state_base_py__GameStateBase_observe_province --> n_game_campaign_state_base_py__GameStateBase_get_province
    n_game_campaign_state_base_py__GameStateBase_visibility_at --> n_game_campaign_state_base_py__GameStateBase_get_province
    n_game_campaign_state_base_py__GameStateBase_province_visibility --> n_game_campaign_state_base_py__GameStateBase_visibility_at
    n_game_campaign_state_base_py__GameStateBase_is_observed --> n_game_campaign_state_base_py__GameStateBase_visibility_at
    n_game_campaign_state_base_py__GameStateBase_fog_by_owner --> n_game_campaign_state_base_py__GameStateBase_nation_provinces
    n_game_campaign_state_base_py__GameStateBase_fog_by_owner --> n_game_campaign_state_base_py__GameStateBase_visibility_at
    n_game_campaign_state_base_py__GameStateBase_nation_population --> n_game_campaign_state_base_py__GameStateBase_nation_provinces
    n_game_campaign_state_base_py__GameStateBase_nation_income --> n_game_campaign_state_base_py__GameStateBase_nation_provinces
    n_game_campaign_state_base_py__GameStateBase_effective_nation_army --> n_game_campaign_state_base_py__GameStateBase_army_power
    n_game_campaign_state_base_py__GameStateBase_strongest_foreign --> n_game_campaign_state_base_py__GameStateBase_effective_nation_army
    n_game_campaign_state_base_py__GameStateBase_strongest_foreign --> n_game_campaign_state_base_py__GameStateBase_nation_population
    n_game_campaign_state_base_py__GameStateBase_tax_income_preview --> n_game_campaign_state_base_py__GameStateBase_political_rule_effect
```

## Classes

<a id="gamestatebase"></a>

### `GameStateBase`

`class` `dataclass` | [game/campaign/state/base.py:42](../../game/campaign/state/base.py#L42)

Decorators: `@dataclass`

```python
class GameStateBase
```

Subclasses: [`GameState`](game.campaign.state.__init__.py.md#gamestate)

Полное изменяемое состояние партии и основные игровые операции.

**Attributes**

| Name | Type | Default | Description |
|---|---|---|---|
| [`nation_name`](#gamestatebase-nation_name) | `str` | `NATIONS['player'].name` |  |
| [`turn`](#gamestatebase-turn) | `int` | `1` |  |
| [`tax_rate`](#gamestatebase-tax_rate) | `float` | `rules.STARTING_TAX_RATE` |  |
| [`stability`](#gamestatebase-stability) | `float` | `60.0` |  |
| [`metrics`](#gamestatebase-metrics) | `Metrics` | `field(default_factory=Metrics)` |  |
| [`army`](#gamestatebase-army) | `dict[str, int]` | `field(default_factory=lambda: {key: rules.STARTING_ARMY.get(key, 0) for key in UNITS})` |  |
| [`provinces`](#gamestatebase-provinces) | `list[Province]` | `field(default_factory=make_provinces)` |  |
| [`log`](#gamestatebase-log) | `list[str]` | `field(default_factory=list)` |  |
| [`reports`](#gamestatebase-reports) | `list[str]` | `field(default_factory=list)` |  |
| [`used_spells`](#gamestatebase-used_spells) | `set[str]` | `field(default_factory=set)` |  |
| [`active_effects`](#gamestatebase-active_effects) | `list[ActiveEffect]` | `field(default_factory=list)` |  |
| [`spell_target`](#gamestatebase-spell_target) | `str` | `FOREIGN_NATION_KEYS[0]` |  |
| [`nations`](#gamestatebase-nations) | `dict[str, ForeignNation]` | `field(default_factory=default_foreign_nations)` |  |
| [`strategy`](#gamestatebase-strategy) | `dict[str, int]` | `field(default_factory=lambda: {key: 0 for key in STRATEGY_KEYS})` |  |
| [`strategy_target`](#gamestatebase-strategy_target) | `str` | `FOREIGN_NATION_KEYS[0]` |  |
| [`observed_provinces`](#gamestatebase-observed_provinces) | `set[str]` | `field(default_factory=set)` |  |
| [`institution_funding`](#gamestatebase-institution_funding) | `dict[str, int]` | `field(default_factory=institutions_cfg.default_funding_levels)` |  |
| [`projects`](#gamestatebase-projects) | `dict[str, dict[str, dict[str, object]]]` | `field(default_factory=dict)` |  |
| [`project_target`](#gamestatebase-project_target) | `str` | `FOREIGN_NATION_KEYS[0]` |  |
| [`active_laws`](#gamestatebase-active_laws) | `list[laws_cfg.ActiveLaw]` | `field(default_factory=laws_cfg.initial_active_laws)` |  |
| [`law_bills`](#gamestatebase-law_bills) | `list[laws_cfg.LawBill]` | `field(default_factory=list)` |  |
| [`active_decrees`](#gamestatebase-active_decrees) | `list[PoliticalAct]` | `field(default_factory=list)` |  |
| [`enacted_laws`](#gamestatebase-enacted_laws) | `list[PoliticalAct]` | `field(default_factory=list)` |  |
| [`review_decrees`](#gamestatebase-review_decrees) | `list[PoliticalAct]` | `field(default_factory=list)` |  |
| [`overturned_decrees`](#gamestatebase-overturned_decrees) | `list[PoliticalAct]` | `field(default_factory=list)` |  |
| [`support_people`](#gamestatebase-support_people) | `dict[str, float]` | `field(default_factory=politics_cfg.initial_support_people)` |  |
| [`support_institutions`](#gamestatebase-support_institutions) | `dict[str, float]` | `field(default_factory=politics_cfg.initial_support_institutions)` |  |
| [`faction_discontent`](#gamestatebase-faction_discontent) | `dict[str, float]` | `field(default_factory=dict)` |  |
| [`active_faction_debuffs`](#gamestatebase-active_faction_debuffs) | `list[str]` | `field(default_factory=list)` |  |
| [`coup_attempted_factions`](#gamestatebase-coup_attempted_factions) | `list[str]` | `field(default_factory=list)` |  |
| [`last_coup_attempt`](#gamestatebase-last_coup_attempt) | `CoupAttempt \| None` | `None` |  |
| [`coup_rule_effects`](#gamestatebase-coup_rule_effects) | `dict[str, float]` | `field(default_factory=dict)` |  |
| [`military_seeded`](#gamestatebase-military_seeded) | `bool` | `False` |  |
| [`unit_instances`](#gamestatebase-unit_instances) | `list[military_cfg.UnitInstance]` | `field(default_factory=list)` |  |
| [`formations`](#gamestatebase-formations) | `list[military_cfg.Formation]` | `field(default_factory=list)` |  |
| [`officer_pool`](#gamestatebase-officer_pool) | `dict[str, int]` | `field(default_factory=lambda: {'officer': 0, 'general': 0})` |  |
| [`academies`](#gamestatebase-academies) | `dict[str, dict[str, object]]` | `field(default_factory=dict)` |  |
| [`battles`](#gamestatebase-battles) | `list[dict[str, object]]` | `field(default_factory=list)` |  |
| [`demography`](#gamestatebase-demography) | `demography_cfg.DemographyState` | `field(default_factory=demography_cfg.DemographyState)` |  |

**Members**

| Member | Kind | Summary |
|---|---|---|
| [`__post_init__`](#gamestatebase-__post_init__) | method | Достраивает державы, штаб, магию, ведомства, проекты и армию. |
| [`ensure_magic`](#gamestatebase-ensure_magic) | method | Приводит активные чары и цель магии к текущему конфигу. |
| [`ensure_strategy`](#gamestatebase-ensure_strategy) | method | Приводит список приказов штаба к набору включённых направлений. |
| [`ensure_observed`](#gamestatebase-ensure_observed) | method | Очищает список разведанных провинций от устаревших ключей. |
| [`ensure_funding`](#gamestatebase-ensure_funding) | method | Приводит уровни финансирования ведомств к текущему конфигу. |
| [`ensure_projects`](#gamestatebase-ensure_projects) | method | Приводит записи проектов и цель враждебных строек к конфигу. |
| [`ensure_politics`](#gamestatebase-ensure_politics) | method | Приводит списки указов и законов к безопасным значениям. |
| [`ensure_support`](#gamestatebase-ensure_support) | method | Приводит шкалы поддержки к ключам JSON и допустимому диапазону. |
| [`support_value`](#gamestatebase-support_value) | method | Текущее значение шкалы поддержки категории или института. |
| [`adjust_support`](#gamestatebase-adjust_support) | method | Сдвигает шкалу поддержки и ограничивает результат диапазоном JSON. |
| [`active_political_acts`](#gamestatebase-active_political_acts) | method | Все действующие акты: указы, законы и указы на проверке суда. |
| [`political_action_section`](#gamestatebase-political_action_section) | method | Статус действия: ``active_decree``/``active_law``/``on_review``/``overturned`` или ``""``. |
| [`political_rule_effects`](#gamestatebase-political_rule_effects) | method | Суммарные изменения правил от актов и исходов переворотов. |
| [`political_rule_effect`](#gamestatebase-political_rule_effect) | method | Итоговое значение одного правила от актов и переворотов. |
| [`ensure_military`](#gamestatebase-ensure_military) | method | Приводит военные округа, подразделения и академии к конфигу. |
| [`ensure_demography`](#gamestatebase-ensure_demography) | method | Приводит демографию, учёбу и спорт к конфигу и населению. |
| [`demography_summary`](#gamestatebase-demography_summary) | method | Числовые показатели демографии для экранов и проверок. |
| [`demography_context`](#gamestatebase-demography_context) | method | Строковые показатели демографии для шаблонов интерфейса. |
| [`observe_province`](#gamestatebase-observe_province) | method | Отмечает провинцию как дополнительно разведанную. |
| [`visibility_at`](#gamestatebase-visibility_at) | method | Частичная наблюдаемость провинции: 0.0 (тьма) … 1.0 (полная). |
| [`province_visibility`](#gamestatebase-province_visibility) | method | Псевдоним [`visibility_at`](#gamestatebase-visibility_at). |
| [`is_observed`](#gamestatebase-is_observed) | method | Достаточно ли провинция наблюдаема для подробных сведений. |
| [`fog_by_owner`](#gamestatebase-fog_by_owner) | method | Средняя наблюдаемость владений каждой державы для отрисовки тумана. |
| [`strategy_spent`](#gamestatebase-strategy_spent) | property | Сколько приказов штаба отдано в этом ходу. |
| [`raid_damage_reduction`](#gamestatebase-raid_damage_reduction) | property | Доля снижения урона от рейдов: приказы штаба и чары игрока. |
| [`active_effects_for`](#gamestatebase-active_effects_for) | method | Активные чары: все или только на выбранную державу/игрока. |
| [`effect_active`](#gamestatebase-effect_active) | method | Действует ли уже заклинание (при необходимости — на цели). |
| [`date_label`](#gamestatebase-date_label) | property | Дата текущего хода в формате календаря. |
| [`player_provinces`](#gamestatebase-player_provinces) | property | Все провинции игрока. |
| [`foreign_nations`](#gamestatebase-foreign_nations) | property | Соседние державы в порядке, заданном справочником. |
| [`ensure_nations`](#gamestatebase-ensure_nations) | method | Достраивает недостающие державы (например, из старых сохранений). |
| [`nation_state`](#gamestatebase-nation_state) | method | Динамическое состояние державы по ключу. |
| [`nation_provinces`](#gamestatebase-nation_provinces) | method | Провинции указанной державы. |
| [`nation_population`](#gamestatebase-nation_population) | method | Суммарное население державы. |
| [`nation_income`](#gamestatebase-nation_income) | method | Доход державы с учётом развития провинций и чар на неё. |
| [`effective_nation_army`](#gamestatebase-effective_nation_army) | method | Сила армии державы с учётом дебаффов ворожбы. |
| [`strongest_foreign`](#gamestatebase-strongest_foreign) | method | Самый опасный сосед: сначала армия, затем население. |
| [`get_province`](#gamestatebase-get_province) | method | Провинция по ключу или ``None``. |
| [`inflation_parts`](#gamestatebase-inflation_parts) | method | Слагаемые инфляции золотых цен и итоговая доля. |
| [`inflation_rate`](#gamestatebase-inflation_rate) | method | Текущая инфляция как доля (0.0 — цены без наценки). |
| [`inflation_multiplier`](#gamestatebase-inflation_multiplier) | method | Множитель золотых цен: ``1.0 + inflation_rate()``. |
| [`inflated_money`](#gamestatebase-inflated_money) | method | Золотая цена с учётом текущей инфляции. |
| [`inflated_price`](#gamestatebase-inflated_price) | method | Пара ``(золото, мана)`` с инфляцией только по золоту. |
| [`tax_income_preview`](#gamestatebase-tax_income_preview) | method | Ожидаемый налоговый сбор при текущей ставке и чарах игрока. |
| [`army_upkeep`](#gamestatebase-army_upkeep) | method | Суммарное содержание армии за ход. |
| [`funding_upkeep`](#gamestatebase-funding_upkeep) | method | Содержание профинансированных ведомств за ход (до экономии). |
| [`ministry_effects`](#gamestatebase-ministry_effects) | method | Суммарные эффекты ведомств при текущих уровнях финансирования. |
| [`ministry_army_bonus`](#gamestatebase-ministry_army_bonus) | method | Прибавка к силе армии от военных и промышленных ведомств. |
| [`ministry_mana_bonus`](#gamestatebase-ministry_mana_bonus) | method | Прибавка маны от благополучия народа и престижа державы. |
| [`expense_reduction_fraction`](#gamestatebase-expense_reduction_fraction) | method | Доля экономии общих расходов от эффективной работы ведомств. |
| [`academy_upkeep`](#gamestatebase-academy_upkeep) | method | Содержание действующих военных академий за ход. |
| [`gross_expenses`](#gamestatebase-gross_expenses) | method | Армия, ведомства и академии до применения экономии. |
| [`expense_saving`](#gamestatebase-expense_saving) | method | Экономия общих расходов благодаря ведомствам. |
| [`total_expenses`](#gamestatebase-total_expenses) | method | Итоговые расходы за ход: армия, ведомства и экономия. |
| [`net_income`](#gamestatebase-net_income) | method | Чистый остаток казны за ход после всех расходов. |
| [`army_power`](#gamestatebase-army_power) | method | Суммарная боевая сила армии с учётом ведомств и благословений. |
| [`mana_regen`](#gamestatebase-mana_regen) | method | Прирост маны за ход от духовенства, чар и ведомств. |
| [`develop_cost`](#gamestatebase-develop_cost) | method | Стоимость следующего уровня развития провинции с инфляцией. |
| [`build_block_reason`](#gamestatebase-build_block_reason) | method | Причина запрета развития или пустая строка. |
| [`develop_province`](#gamestatebase-develop_province) | method | Начинает стройку следующего уровня и возвращает ``(успех, текст)``. |
| [`construction_sites`](#gamestatebase-construction_sites) | method | Провинции, в которых сейчас идёт строительство. |
| [`tick_construction`](#gamestatebase-tick_construction) | method | Уменьшает сроки строек на ход и завершает готовые объекты. |
| [`set_tax_rate`](#gamestatebase-set_tax_rate) | method | Устанавливает ставку налога в допустимых границах. |
| [`recruit_block_reason`](#gamestatebase-recruit_block_reason) | method | Причина запрета найма ``count`` единиц или пустая строка. |
| [`recruit`](#gamestatebase-recruit) | method | Нанимает ``count`` единиц одной цены и возвращает ``(успех, сообщение)``. |
| [`disband`](#gamestatebase-disband) | method | Распускает отряд и возвращает половину людей. |

<a id="gamestatebase-__post_init__"></a>

#### `GameStateBase.__post_init__`

`method` | [game/campaign/state/base.py:101](../../game/campaign/state/base.py#L101)

```python
def __post_init__(self) -> None
```

Достраивает державы, штаб, магию, ведомства, проекты и армию.

*Calls:* [`GameStateBase.ensure_demography`](#gamestatebase-ensure_demography), [`GameStateBase.ensure_funding`](#gamestatebase-ensure_funding), [`GameStateBase.ensure_magic`](#gamestatebase-ensure_magic), [`GameStateBase.ensure_military`](#gamestatebase-ensure_military), [`GameStateBase.ensure_nations`](#gamestatebase-ensure_nations), [`GameStateBase.ensure_observed`](#gamestatebase-ensure_observed), [`GameStateBase.ensure_politics`](#gamestatebase-ensure_politics), [`GameStateBase.ensure_projects`](#gamestatebase-ensure_projects), [`GameStateBase.ensure_strategy`](#gamestatebase-ensure_strategy), [`GameStateBase.ensure_support`](#gamestatebase-ensure_support)

<a id="gamestatebase-ensure_magic"></a>

#### `GameStateBase.ensure_magic`

`method` | [game/campaign/state/base.py:123](../../game/campaign/state/base.py#L123)

```python
def ensure_magic(self) -> None
```

Приводит активные чары и цель магии к текущему конфигу.

*Called by:* [`GameStateBase.__post_init__`](#gamestatebase-__post_init__)

<a id="gamestatebase-ensure_strategy"></a>

#### `GameStateBase.ensure_strategy`

`method` | [game/campaign/state/base.py:136](../../game/campaign/state/base.py#L136)

```python
def ensure_strategy(self) -> None
```

Приводит список приказов штаба к набору включённых направлений.

Старые сохранения с числом пунктов (1–3) мигрируют в активный приказ.

*Called by:* [`GameStateBase.__post_init__`](#gamestatebase-__post_init__)

<a id="gamestatebase-ensure_observed"></a>

#### `GameStateBase.ensure_observed`

`method` | [game/campaign/state/base.py:154](../../game/campaign/state/base.py#L154)

```python
def ensure_observed(self) -> None
```

Очищает список разведанных провинций от устаревших ключей.

*Called by:* [`GameStateBase.__post_init__`](#gamestatebase-__post_init__)

<a id="gamestatebase-ensure_funding"></a>

#### `GameStateBase.ensure_funding`

`method` | [game/campaign/state/base.py:164](../../game/campaign/state/base.py#L164)

```python
def ensure_funding(self) -> None
```

Приводит уровни финансирования ведомств к текущему конфигу.

Старые сохранения не знали о финансировании: недостающие ведомства
получают начальный уровень из ``institutions.json``, неизвестные
ключи отбрасываются, значения ограничиваются допустимым диапазоном.

*Called by:* [`GameStateBase.__post_init__`](#gamestatebase-__post_init__)

<a id="gamestatebase-ensure_projects"></a>

#### `GameStateBase.ensure_projects`

`method` | [game/campaign/state/base.py:183](../../game/campaign/state/base.py#L183)

```python
def ensure_projects(self) -> None
```

Приводит записи проектов и цель враждебных строек к конфигу.

Старые сохранения не знали о проектах: они получают пустую карту
строек, неизвестные ключи отбрасываются, а сроки ограничиваются
допустимым максимумом.

*Called by:* [`GameStateBase.__post_init__`](#gamestatebase-__post_init__)

<a id="gamestatebase-ensure_politics"></a>

#### `GameStateBase.ensure_politics`

`method` | [game/campaign/state/base.py:199](../../game/campaign/state/base.py#L199)

```python
def ensure_politics(self) -> None
```

Приводит списки указов и законов к безопасным значениям.

Старые сохранения не знали о политических актах и получают пустые
списки по умолчанию. Неизвестные действия, дубликаты и некорректные
записи отбрасываются; порядок принятых актов сохраняется.

*Calls:* [`PoliticalAct.from_dict`](game.campaign.state.models.py.md#politicalact-from_dict)

*Called by:* [`GameStateBase.__post_init__`](#gamestatebase-__post_init__)

<a id="gamestatebase-ensure_support"></a>

#### `GameStateBase.ensure_support`

`method` | [game/campaign/state/base.py:242](../../game/campaign/state/base.py#L242)

```python
def ensure_support(self) -> None
```

Приводит шкалы поддержки к ключам JSON и допустимому диапазону.

Старые сохранения не знали о шкалах и получают стартовые значения.
Неизвестные категории отбрасываются, отсутствующие и некорректные
значения заменяются стартовыми, выход за границы ограничивается.

*Called by:* [`GameStateBase.__post_init__`](#gamestatebase-__post_init__)

<a id="gamestatebase-support_value"></a>

#### `GameStateBase.support_value`

`method` | [game/campaign/state/base.py:281](../../game/campaign/state/base.py#L281)

```python
def support_value(self, key: str) -> float
```

Текущее значение шкалы поддержки категории или института.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `key` | `str` |  |  |

**Returns:** `float`

**Raises**

- `ValueError`: (raised in the body, not documented)

<a id="gamestatebase-adjust_support"></a>

#### `GameStateBase.adjust_support`

`method` | [game/campaign/state/base.py:290](../../game/campaign/state/base.py#L290)

```python
def adjust_support(self, key: str, delta: float) -> float
```

Сдвигает шкалу поддержки и ограничивает результат диапазоном JSON.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `key` | `str` |  |  |
| `delta` | `float` |  |  |

**Returns:** `float`

**Raises**

- `ValueError`: (raised in the body, not documented)

<a id="gamestatebase-active_political_acts"></a>

#### `GameStateBase.active_political_acts`

`method` | [game/campaign/state/base.py:314](../../game/campaign/state/base.py#L314)

```python
def active_political_acts(self) -> list[PoliticalAct]
```

Все действующие акты: указы, законы и указы на проверке суда.

Отменённые судом указы не действуют и сюда не входят.

**Returns:** `list[PoliticalAct]`

*Called by:* [`GameStateBase.political_rule_effects`](#gamestatebase-political_rule_effects), [`build_context`](game.politics.actions.py.md#build_context)

<a id="gamestatebase-political_action_section"></a>

#### `GameStateBase.political_action_section`

`method` | [game/campaign/state/base.py:326](../../game/campaign/state/base.py#L326)

```python
def political_action_section(self, action_key: str) -> str
```

Статус действия: ``active_decree``/``active_law``/``on_review``/``overturned`` или ``""``.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `action_key` | `str` |  |  |

**Returns:** `str`

<a id="gamestatebase-political_rule_effects"></a>

#### `GameStateBase.political_rule_effects`

`method` | [game/campaign/state/base.py:339](../../game/campaign/state/base.py#L339)

```python
def political_rule_effects(self) -> dict[str, float]
```

Суммарные изменения правил от актов и исходов переворотов.

**Returns:** `dict[str, float]`

*Calls:* [`GameStateBase.active_political_acts`](#gamestatebase-active_political_acts)

*Called by:* [`GameStateBase.political_rule_effect`](#gamestatebase-political_rule_effect)

<a id="gamestatebase-political_rule_effect"></a>

#### `GameStateBase.political_rule_effect`

`method` | [game/campaign/state/base.py:356](../../game/campaign/state/base.py#L356)

```python
def political_rule_effect(self, rule: str) -> float
```

Итоговое значение одного правила от актов и переворотов.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `rule` | `str` |  |  |

**Returns:** `float`

*Calls:* [`GameStateBase.political_rule_effects`](#gamestatebase-political_rule_effects)

*Called by:* [`GameStateBase.army_power`](#gamestatebase-army_power), [`GameStateBase.expense_reduction_fraction`](#gamestatebase-expense_reduction_fraction), [`GameStateBase.mana_regen`](#gamestatebase-mana_regen), [`GameStateBase.tax_income_preview`](#gamestatebase-tax_income_preview)

<a id="gamestatebase-ensure_military"></a>

#### `GameStateBase.ensure_military`

`method` | [game/campaign/state/base.py:361](../../game/campaign/state/base.py#L361)

```python
def ensure_military(self) -> None
```

Приводит военные округа, подразделения и академии к конфигу.

*Called by:* [`GameStateBase.__post_init__`](#gamestatebase-__post_init__)

<a id="gamestatebase-ensure_demography"></a>

#### `GameStateBase.ensure_demography`

`method` | [game/campaign/state/base.py:366](../../game/campaign/state/base.py#L366)

```python
def ensure_demography(self) -> None
```

Приводит демографию, учёбу и спорт к конфигу и населению.

*Called by:* [`GameStateBase.__post_init__`](#gamestatebase-__post_init__)

<a id="gamestatebase-demography_summary"></a>

#### `GameStateBase.demography_summary`

`method` | [game/campaign/state/base.py:371](../../game/campaign/state/base.py#L371)

```python
def demography_summary(self) -> dict[str, Any]
```

Числовые показатели демографии для экранов и проверок.

**Returns:** `dict[str, Any]`

<a id="gamestatebase-demography_context"></a>

#### `GameStateBase.demography_context`

`method` | [game/campaign/state/base.py:376](../../game/campaign/state/base.py#L376)

```python
def demography_context(self) -> dict[str, str]
```

Строковые показатели демографии для шаблонов интерфейса.

**Returns:** `dict[str, str]`

<a id="gamestatebase-observe_province"></a>

#### `GameStateBase.observe_province`

`method` | [game/campaign/state/base.py:381](../../game/campaign/state/base.py#L381)

```python
def observe_province(self, key: str) -> bool
```

Отмечает провинцию как дополнительно разведанную.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `key` | `str` |  |  |

**Returns:** `bool`

*Calls:* [`GameStateBase.get_province`](#gamestatebase-get_province)

<a id="gamestatebase-visibility_at"></a>

#### `GameStateBase.visibility_at`

`method` | [game/campaign/state/base.py:390](../../game/campaign/state/base.py#L390)

```python
def visibility_at(self, key: str) -> float
```

Частичная наблюдаемость провинции: 0.0 (тьма) … 1.0 (полная).

Свои земли видны полностью, разведанные и дружественные — лучше,
остальные остаются в лёгком тумане. Населённые пункты при этом не
скрываются: туман лишь затемняет детали региона.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `key` | `str` |  |  |

**Returns:** `float`

*Calls:* [`GameStateBase.get_province`](#gamestatebase-get_province)

*Called by:* [`GameStateBase.fog_by_owner`](#gamestatebase-fog_by_owner), [`GameStateBase.is_observed`](#gamestatebase-is_observed), [`GameStateBase.province_visibility`](#gamestatebase-province_visibility)

<a id="gamestatebase-province_visibility"></a>

#### `GameStateBase.province_visibility`

`method` | [game/campaign/state/base.py:414](../../game/campaign/state/base.py#L414)

```python
def province_visibility(self, key: str) -> float
```

Псевдоним [`visibility_at`](#gamestatebase-visibility_at).

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `key` | `str` |  |  |

**Returns:** `float`

*Calls:* [`GameStateBase.visibility_at`](#gamestatebase-visibility_at)

<a id="gamestatebase-is_observed"></a>

#### `GameStateBase.is_observed`

`method` | [game/campaign/state/base.py:419](../../game/campaign/state/base.py#L419)

```python
def is_observed(self, key: str, threshold: float = 0.5) -> bool
```

Достаточно ли провинция наблюдаема для подробных сведений.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `key` | `str` |  |  |
| `threshold` | `float` | `0.5` |  |

**Returns:** `bool`

*Calls:* [`GameStateBase.visibility_at`](#gamestatebase-visibility_at)

<a id="gamestatebase-fog_by_owner"></a>

#### `GameStateBase.fog_by_owner`

`method` | [game/campaign/state/base.py:424](../../game/campaign/state/base.py#L424)

```python
def fog_by_owner(self) -> dict[str, float]
```

Средняя наблюдаемость владений каждой державы для отрисовки тумана.

**Returns:** `dict[str, float]`

*Calls:* [`GameStateBase.nation_provinces`](#gamestatebase-nation_provinces), [`GameStateBase.visibility_at`](#gamestatebase-visibility_at)

<a id="gamestatebase-strategy_spent"></a>

#### `GameStateBase.strategy_spent`

`property` | [game/campaign/state/base.py:439](../../game/campaign/state/base.py#L439)

Decorators: `@property`

```python
def strategy_spent(self) -> int
```

Сколько приказов штаба отдано в этом ходу.

**Returns:** `int`

<a id="gamestatebase-raid_damage_reduction"></a>

#### `GameStateBase.raid_damage_reduction`

`property` | [game/campaign/state/base.py:445](../../game/campaign/state/base.py#L445)

Decorators: `@property`

```python
def raid_damage_reduction(self) -> float
```

Доля снижения урона от рейдов: приказы штаба и чары игрока.

**Returns:** `float`

<a id="gamestatebase-active_effects_for"></a>

#### `GameStateBase.active_effects_for`

`method` | [game/campaign/state/base.py:459](../../game/campaign/state/base.py#L459)

```python
def active_effects_for(self, target: str | None = None) -> list[ActiveEffect]
```

Активные чары: все или только на выбранную державу/игрока.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `target` | `str \| None` | `None` |  |

**Returns:** `list[ActiveEffect]`

<a id="gamestatebase-effect_active"></a>

#### `GameStateBase.effect_active`

`method` | [game/campaign/state/base.py:466](../../game/campaign/state/base.py#L466)

```python
def effect_active(self, spell_key: str, target: str | None = None) -> bool
```

Действует ли уже заклинание (при необходимости — на цели).

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `spell_key` | `str` |  |  |
| `target` | `str \| None` | `None` |  |

**Returns:** `bool`

<a id="gamestatebase-date_label"></a>

#### `GameStateBase.date_label`

`property` | [game/campaign/state/base.py:571](../../game/campaign/state/base.py#L571)

Decorators: `@property`

```python
def date_label(self) -> str
```

Дата текущего хода в формате календаря.

**Returns:** `str`

*Calls:* [`date_label_for_turn`](game.world.rules.py.md#date_label_for_turn)

<a id="gamestatebase-player_provinces"></a>

#### `GameStateBase.player_provinces`

`property` | [game/campaign/state/base.py:577](../../game/campaign/state/base.py#L577)

Decorators: `@property`

```python
def player_provinces(self) -> list[Province]
```

Все провинции игрока.

**Returns:** `list[Province]`

<a id="gamestatebase-foreign_nations"></a>

#### `GameStateBase.foreign_nations`

`property` | [game/campaign/state/base.py:583](../../game/campaign/state/base.py#L583)

Decorators: `@property`

```python
def foreign_nations(self) -> list[ForeignNation]
```

Соседние державы в порядке, заданном справочником.

**Returns:** `list[ForeignNation]`

<a id="gamestatebase-ensure_nations"></a>

#### `GameStateBase.ensure_nations`

`method` | [game/campaign/state/base.py:592](../../game/campaign/state/base.py#L592)

```python
def ensure_nations(self) -> None
```

Достраивает недостающие державы (например, из старых сохранений).

*Calls:* [`default_foreign_nations`](game.campaign.state.models.py.md#default_foreign_nations)

*Called by:* [`GameStateBase.__post_init__`](#gamestatebase-__post_init__)

<a id="gamestatebase-nation_state"></a>

#### `GameStateBase.nation_state`

`method` | [game/campaign/state/base.py:606](../../game/campaign/state/base.py#L606)

```python
def nation_state(self, key: str) -> ForeignNation | None
```

Динамическое состояние державы по ключу.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `key` | `str` |  |  |

**Returns:** `ForeignNation | None`

<a id="gamestatebase-nation_provinces"></a>

#### `GameStateBase.nation_provinces`

`method` | [game/campaign/state/base.py:611](../../game/campaign/state/base.py#L611)

```python
def nation_provinces(self, key: str) -> list[Province]
```

Провинции указанной державы.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `key` | `str` |  |  |

**Returns:** `list[Province]`

*Called by:* [`evaluate_actions`](game.agents.ai.py.md#evaluate_actions), [`GameStateBase.fog_by_owner`](#gamestatebase-fog_by_owner), [`GameStateBase.nation_income`](#gamestatebase-nation_income), [`GameStateBase.nation_population`](#gamestatebase-nation_population)

<a id="gamestatebase-nation_population"></a>

#### `GameStateBase.nation_population`

`method` | [game/campaign/state/base.py:616](../../game/campaign/state/base.py#L616)

```python
def nation_population(self, key: str) -> int
```

Суммарное население державы.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `key` | `str` |  |  |

**Returns:** `int`

*Calls:* [`GameStateBase.nation_provinces`](#gamestatebase-nation_provinces)

*Called by:* [`GameStateBase.strongest_foreign`](#gamestatebase-strongest_foreign)

<a id="gamestatebase-nation_income"></a>

#### `GameStateBase.nation_income`

`method` | [game/campaign/state/base.py:621](../../game/campaign/state/base.py#L621)

```python
def nation_income(self, key: str) -> int
```

Доход державы с учётом развития провинций и чар на неё.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `key` | `str` |  |  |

**Returns:** `int`

*Calls:* [`GameStateBase.nation_provinces`](#gamestatebase-nation_provinces)

*Called by:* [`apply_action`](game.agents.ai.py.md#apply_action), [`evaluate_actions`](game.agents.ai.py.md#evaluate_actions)

<a id="gamestatebase-effective_nation_army"></a>

#### `GameStateBase.effective_nation_army`

`method` | [game/campaign/state/base.py:643](../../game/campaign/state/base.py#L643)

```python
def effective_nation_army(self, key: str) -> int
```

Сила армии державы с учётом дебаффов ворожбы.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `key` | `str` |  |  |

**Returns:** `int`

*Calls:* [`GameStateBase.army_power`](#gamestatebase-army_power)

*Called by:* [`apply_action`](game.agents.ai.py.md#apply_action), [`evaluate_actions`](game.agents.ai.py.md#evaluate_actions), [`actions_for`](game.agents.diplomacy.py.md#actions_for), [`build_context`](game.agents.fsm.py.md#build_context), [`GameStateBase.strongest_foreign`](#gamestatebase-strongest_foreign)

<a id="gamestatebase-strongest_foreign"></a>

#### `GameStateBase.strongest_foreign`

`method` | [game/campaign/state/base.py:657](../../game/campaign/state/base.py#L657)

```python
def strongest_foreign(self) -> ForeignNation | None
```

Самый опасный сосед: сначала армия, затем население.

**Returns:** `ForeignNation | None`

*Calls:* [`GameStateBase.effective_nation_army`](#gamestatebase-effective_nation_army), [`GameStateBase.nation_population`](#gamestatebase-nation_population)

*Called by:* [`build_context`](game.agents.fsm.py.md#build_context)

<a id="gamestatebase-get_province"></a>

#### `GameStateBase.get_province`

`method` | [game/campaign/state/base.py:669](../../game/campaign/state/base.py#L669)

```python
def get_province(self, key: str) -> Province | None
```

Провинция по ключу или ``None``.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `key` | `str` |  |  |

**Returns:** `Province | None`

*Called by:* [`apply_action`](game.agents.ai.py.md#apply_action), [`district_def`](game.army.military.catalog.py.md#district_def), [`adjacent_player_districts`](game.army.military.operations.py.md#adjacent_player_districts), [`attack_district`](game.army.military.operations.py.md#attack_district), [`attack_targets`](game.army.military.operations.py.md#attack_targets), [`move_formation`](game.army.military.operations.py.md#move_formation), [`academy_block_reason`](game.army.military.runtime.py.md#academy_block_reason), [`formation_block_reason`](game.army.military.runtime.py.md#formation_block_reason), [`open_academy`](game.army.military.runtime.py.md#open_academy), [`placement_reason`](game.army.military.runtime.py.md#placement_reason), [`recruit_placement_reason`](game.army.military.runtime.py.md#recruit_placement_reason), [`unit_placement_allowed`](game.army.military.runtime.py.md#unit_placement_allowed) and 6 more

<a id="gamestatebase-inflation_parts"></a>

#### `GameStateBase.inflation_parts`

`method` | [game/campaign/state/base.py:679](../../game/campaign/state/base.py#L679)

```python
def inflation_parts(self) -> dict[str, float]
```

Слагаемые инфляции золотых цен и итоговая доля.

**Returns:** `dict[str, float]`

<a id="gamestatebase-inflation_rate"></a>

#### `GameStateBase.inflation_rate`

`method` | [game/campaign/state/base.py:684](../../game/campaign/state/base.py#L684)

```python
def inflation_rate(self) -> float
```

Текущая инфляция как доля (0.0 — цены без наценки).

**Returns:** `float`

<a id="gamestatebase-inflation_multiplier"></a>

#### `GameStateBase.inflation_multiplier`

`method` | [game/campaign/state/base.py:689](../../game/campaign/state/base.py#L689)

```python
def inflation_multiplier(self) -> float
```

Множитель золотых цен: ``1.0 + inflation_rate()``.

**Returns:** `float`

<a id="gamestatebase-inflated_money"></a>

#### `GameStateBase.inflated_money`

`method` | [game/campaign/state/base.py:694](../../game/campaign/state/base.py#L694)

```python
def inflated_money(self, amount: int) -> int
```

Золотая цена с учётом текущей инфляции.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `amount` | `int` |  |  |

**Returns:** `int`

*Called by:* [`create_formation`](game.army.military.operations.py.md#create_formation), [`academy_block_reason`](game.army.military.runtime.py.md#academy_block_reason), [`formation_block_reason`](game.army.military.runtime.py.md#formation_block_reason), [`formation_cost`](game.army.military.runtime.py.md#formation_cost), [`open_academy`](game.army.military.runtime.py.md#open_academy), [`GameStateBase.develop_cost`](#gamestatebase-develop_cost)

<a id="gamestatebase-inflated_price"></a>

#### `GameStateBase.inflated_price`

`method` | [game/campaign/state/base.py:699](../../game/campaign/state/base.py#L699)

```python
def inflated_price(self, money: int, mana: int) -> tuple[int, int]
```

Пара ``(золото, мана)`` с инфляцией только по золоту.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `money` | `int` |  |  |
| `mana` | `int` |  |  |

**Returns:** `tuple[int, int]`

<a id="gamestatebase-tax_income_preview"></a>

#### `GameStateBase.tax_income_preview`

`method` | [game/campaign/state/base.py:704](../../game/campaign/state/base.py#L704)

```python
def tax_income_preview(self) -> int
```

Ожидаемый налоговый сбор при текущей ставке и чарах игрока.

**Returns:** `int`

*Calls:* [`GameStateBase.political_rule_effect`](#gamestatebase-political_rule_effect)

*Called by:* [`build_context`](game.agents.fsm.py.md#build_context), [`GameStateBase.net_income`](#gamestatebase-net_income)

<a id="gamestatebase-army_upkeep"></a>

#### `GameStateBase.army_upkeep`

`method` | [game/campaign/state/base.py:719](../../game/campaign/state/base.py#L719)

```python
def army_upkeep(self) -> int
```

Суммарное содержание армии за ход.

**Returns:** `int`

*Called by:* [`build_context`](game.agents.fsm.py.md#build_context), [`GameStateBase.gross_expenses`](#gamestatebase-gross_expenses)

<a id="gamestatebase-funding_upkeep"></a>

#### `GameStateBase.funding_upkeep`

`method` | [game/campaign/state/base.py:728](../../game/campaign/state/base.py#L728)

```python
def funding_upkeep(self) -> int
```

Содержание профинансированных ведомств за ход (до экономии).

**Returns:** `int`

*Called by:* [`build_context`](game.agents.fsm.py.md#build_context), [`GameStateBase.gross_expenses`](#gamestatebase-gross_expenses)

<a id="gamestatebase-ministry_effects"></a>

#### `GameStateBase.ministry_effects`

`method` | [game/campaign/state/base.py:733](../../game/campaign/state/base.py#L733)

```python
def ministry_effects(self) -> dict[str, float]
```

Суммарные эффекты ведомств при текущих уровнях финансирования.

**Returns:** `dict[str, float]`

*Called by:* [`GameStateBase.ministry_army_bonus`](#gamestatebase-ministry_army_bonus)

<a id="gamestatebase-ministry_army_bonus"></a>

#### `GameStateBase.ministry_army_bonus`

`method` | [game/campaign/state/base.py:738](../../game/campaign/state/base.py#L738)

```python
def ministry_army_bonus(self) -> float
```

Прибавка к силе армии от военных и промышленных ведомств.

**Returns:** `float`

*Calls:* [`GameStateBase.ministry_effects`](#gamestatebase-ministry_effects)

*Called by:* [`GameStateBase.army_power`](#gamestatebase-army_power)

<a id="gamestatebase-ministry_mana_bonus"></a>

#### `GameStateBase.ministry_mana_bonus`

`method` | [game/campaign/state/base.py:743](../../game/campaign/state/base.py#L743)

```python
def ministry_mana_bonus(self) -> int
```

Прибавка маны от благополучия народа и престижа державы.

**Returns:** `int`

*Called by:* [`GameStateBase.mana_regen`](#gamestatebase-mana_regen)

<a id="gamestatebase-expense_reduction_fraction"></a>

#### `GameStateBase.expense_reduction_fraction`

`method` | [game/campaign/state/base.py:748](../../game/campaign/state/base.py#L748)

```python
def expense_reduction_fraction(self) -> float
```

Доля экономии общих расходов от эффективной работы ведомств.

**Returns:** `float`

*Calls:* [`GameStateBase.political_rule_effect`](#gamestatebase-political_rule_effect)

*Called by:* [`GameStateBase.expense_saving`](#gamestatebase-expense_saving)

<a id="gamestatebase-academy_upkeep"></a>

#### `GameStateBase.academy_upkeep`

`method` | [game/campaign/state/base.py:756](../../game/campaign/state/base.py#L756)

```python
def academy_upkeep(self) -> int
```

Содержание действующих военных академий за ход.

**Returns:** `int`

*Called by:* [`GameStateBase.gross_expenses`](#gamestatebase-gross_expenses)

<a id="gamestatebase-gross_expenses"></a>

#### `GameStateBase.gross_expenses`

`method` | [game/campaign/state/base.py:761](../../game/campaign/state/base.py#L761)

```python
def gross_expenses(self) -> int
```

Армия, ведомства и академии до применения экономии.

**Returns:** `int`

*Calls:* [`GameStateBase.academy_upkeep`](#gamestatebase-academy_upkeep), [`GameStateBase.army_upkeep`](#gamestatebase-army_upkeep), [`GameStateBase.funding_upkeep`](#gamestatebase-funding_upkeep)

*Called by:* [`GameStateBase.expense_saving`](#gamestatebase-expense_saving), [`GameStateBase.total_expenses`](#gamestatebase-total_expenses)

<a id="gamestatebase-expense_saving"></a>

#### `GameStateBase.expense_saving`

`method` | [game/campaign/state/base.py:766](../../game/campaign/state/base.py#L766)

```python
def expense_saving(self) -> int
```

Экономия общих расходов благодаря ведомствам.

**Returns:** `int`

*Calls:* [`GameStateBase.expense_reduction_fraction`](#gamestatebase-expense_reduction_fraction), [`GameStateBase.gross_expenses`](#gamestatebase-gross_expenses)

*Called by:* [`build_context`](game.agents.fsm.py.md#build_context), [`GameStateBase.total_expenses`](#gamestatebase-total_expenses)

<a id="gamestatebase-total_expenses"></a>

#### `GameStateBase.total_expenses`

`method` | [game/campaign/state/base.py:771](../../game/campaign/state/base.py#L771)

```python
def total_expenses(self) -> int
```

Итоговые расходы за ход: армия, ведомства и экономия.

**Returns:** `int`

*Calls:* [`GameStateBase.expense_saving`](#gamestatebase-expense_saving), [`GameStateBase.gross_expenses`](#gamestatebase-gross_expenses)

*Called by:* [`build_context`](game.agents.fsm.py.md#build_context), [`GameStateBase.net_income`](#gamestatebase-net_income)

<a id="gamestatebase-net_income"></a>

#### `GameStateBase.net_income`

`method` | [game/campaign/state/base.py:776](../../game/campaign/state/base.py#L776)

```python
def net_income(self) -> int
```

Чистый остаток казны за ход после всех расходов.

**Returns:** `int`

*Calls:* [`GameStateBase.tax_income_preview`](#gamestatebase-tax_income_preview), [`GameStateBase.total_expenses`](#gamestatebase-total_expenses)

<a id="gamestatebase-army_power"></a>

#### `GameStateBase.army_power`

`method` | [game/campaign/state/base.py:781](../../game/campaign/state/base.py#L781)

```python
def army_power(self) -> int
```

Суммарная боевая сила армии с учётом ведомств и благословений.

**Returns:** `int`

*Calls:* [`GameStateBase.ministry_army_bonus`](#gamestatebase-ministry_army_bonus), [`GameStateBase.political_rule_effect`](#gamestatebase-political_rule_effect)

*Called by:* [`evaluate_actions`](game.agents.ai.py.md#evaluate_actions), [`actions_for`](game.agents.diplomacy.py.md#actions_for), [`build_context`](game.agents.fsm.py.md#build_context), [`GameStateBase.effective_nation_army`](#gamestatebase-effective_nation_army)

<a id="gamestatebase-mana_regen"></a>

#### `GameStateBase.mana_regen`

`method` | [game/campaign/state/base.py:806](../../game/campaign/state/base.py#L806)

```python
def mana_regen(self) -> int
```

Прирост маны за ход от духовенства, чар и ведомств.

**Returns:** `int`

*Calls:* [`GameStateBase.ministry_mana_bonus`](#gamestatebase-ministry_mana_bonus), [`GameStateBase.political_rule_effect`](#gamestatebase-political_rule_effect)

*Called by:* [`build_context`](game.agents.fsm.py.md#build_context)

<a id="gamestatebase-develop_cost"></a>

#### `GameStateBase.develop_cost`

`method` | [game/campaign/state/base.py:824](../../game/campaign/state/base.py#L824)

```python
def develop_cost(self, province: Province) -> int
```

Стоимость следующего уровня развития провинции с инфляцией.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `province` | `Province` |  |  |

**Returns:** `int`

*Calls:* [`GameStateBase.inflated_money`](#gamestatebase-inflated_money)

*Called by:* [`GameStateBase.build_block_reason`](#gamestatebase-build_block_reason), [`GameStateBase.develop_province`](#gamestatebase-develop_province)

<a id="gamestatebase-build_block_reason"></a>

#### `GameStateBase.build_block_reason`

`method` | [game/campaign/state/base.py:830](../../game/campaign/state/base.py#L830)

```python
def build_block_reason(self, province: Province) -> str
```

Причина запрета развития или пустая строка.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `province` | `Province` |  |  |

**Returns:** `str`

*Calls:* [`GameStateBase.develop_cost`](#gamestatebase-develop_cost), [`render`](game.core.content.py.md#render)

*Called by:* [`GameStateBase.develop_province`](#gamestatebase-develop_province)

<a id="gamestatebase-develop_province"></a>

#### `GameStateBase.develop_province`

`method` | [game/campaign/state/base.py:844](../../game/campaign/state/base.py#L844)

```python
def develop_province(self, key: str) -> tuple[bool, str]
```

Начинает стройку следующего уровня и возвращает ``(успех, текст)``.

Золото списывается сразу, а развитие и прирост населения применяются
после ``rules.DEVELOP_BUILD_TURNS`` завершений хода. Количество
одновременных строек не ограничено слотами: строить можно во всех
провинциях, где хватает казны.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `key` | `str` |  |  |

**Returns:** `tuple[bool, str]`

*Calls:* [`GameStateBase.build_block_reason`](#gamestatebase-build_block_reason), [`GameStateBase.develop_cost`](#gamestatebase-develop_cost), [`GameStateBase.get_province`](#gamestatebase-get_province), [`Metrics.spend_money`](game.campaign.state.models.py.md#metrics-spend_money), [`render`](game.core.content.py.md#render)

*Called by:* [`execute_decision`](game.politics.decisions.py.md#execute_decision)

<a id="gamestatebase-construction_sites"></a>

#### `GameStateBase.construction_sites`

`method` | [game/campaign/state/base.py:872](../../game/campaign/state/base.py#L872)

```python
def construction_sites(self) -> list[Province]
```

Провинции, в которых сейчас идёт строительство.

**Returns:** `list[Province]`

<a id="gamestatebase-tick_construction"></a>

#### `GameStateBase.tick_construction`

`method` | [game/campaign/state/base.py:877](../../game/campaign/state/base.py#L877)

```python
def tick_construction(self) -> list[str]
```

Уменьшает сроки строек на ход и завершает готовые объекты.

**Returns:** `list[str]`

*Calls:* [`render`](game.core.content.py.md#render)

<a id="gamestatebase-set_tax_rate"></a>

#### `GameStateBase.set_tax_rate`

`method` | [game/campaign/state/base.py:898](../../game/campaign/state/base.py#L898)

```python
def set_tax_rate(self, value: float) -> None
```

Устанавливает ставку налога в допустимых границах.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `value` | `float` |  |  |

*Called by:* [`execute_decision`](game.politics.decisions.py.md#execute_decision)

<a id="gamestatebase-recruit_block_reason"></a>

#### `GameStateBase.recruit_block_reason`

`method` | [game/campaign/state/base.py:924](../../game/campaign/state/base.py#L924)

```python
def recruit_block_reason(self, unit_key: str, count: int = 1) -> str
```

Причина запрета найма ``count`` единиц или пустая строка.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `unit_key` | `str` |  |  |
| `count` | `int` | `1` |  |

**Returns:** `str`

*Calls:* [`Metrics.has_manpower`](game.campaign.state.models.py.md#metrics-has_manpower), [`render`](game.core.content.py.md#render)

*Called by:* [`GameStateBase.recruit`](#gamestatebase-recruit)

<a id="gamestatebase-recruit"></a>

#### `GameStateBase.recruit`

`method` | [game/campaign/state/base.py:951](../../game/campaign/state/base.py#L951)

```python
def recruit(self, unit_key: str, count: int = 1) -> tuple[bool, str]
```

Нанимает ``count`` единиц одной цены и возвращает ``(успех, сообщение)``.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `unit_key` | `str` |  |  |
| `count` | `int` | `1` |  |

**Returns:** `tuple[bool, str]`

*Calls:* [`GameStateBase.recruit_block_reason`](#gamestatebase-recruit_block_reason), [`Metrics.spend_mana`](game.campaign.state.models.py.md#metrics-spend_mana), [`Metrics.spend_money`](game.campaign.state.models.py.md#metrics-spend_money), [`Metrics.take_manpower`](game.campaign.state.models.py.md#metrics-take_manpower), [`render`](game.core.content.py.md#render)

*Called by:* [`execute_decision`](game.politics.decisions.py.md#execute_decision)

<a id="gamestatebase-disband"></a>

#### `GameStateBase.disband`

`method` | [game/campaign/state/base.py:980](../../game/campaign/state/base.py#L980)

```python
def disband(self, unit_key: str) -> tuple[bool, str]
```

Распускает отряд и возвращает половину людей.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `unit_key` | `str` |  |  |

**Returns:** `tuple[bool, str]`

*Calls:* [`Metrics.add_manpower`](game.campaign.state.models.py.md#metrics-add_manpower), [`render`](game.core.content.py.md#render)

---
