# `game.world.rules`

> Source: [game/world/rules.py:1](../../game/world/rules.py#L1) | language `py` | coverage 100.0% | [API index](../index.md)

Базовые правила мира: календарь, налоги, развитие, мана и доклады.

Значения загружаются из ``configs/rules.json``; упакованный снимок
``game/defaults/rules.json`` — фоллбек, если конфига нет. Ключи текстовых
секций (``initial_reports``, ``turn_events``, ``messages``, ``reasons``)
читаются кодом состояния и потому обязательны; их тексты задаются JSON.
Модуль не импортирует pygame.

## Contents

- **Classes:** [`RecruitQuantityRules`](#recruitquantityrules), [`ArmyScreenRules`](#armyscreenrules)
- **Functions:** [`date_label_for_turn`](#date_label_for_turn)
- **Constants:** [`DEFAULT_RULES`](#default_rules), [`RULES`](#rules), [`MONTHS`](#months), [`DATE_FORMAT`](#date_format), [`START_YEAR`](#start_year), [`STARTING_MONEY`](#starting_money), [`STARTING_MANA`](#starting_mana), [`STARTING_TAX_RATE`](#starting_tax_rate), [`MANPOWER_ORDER`](#manpower_order), [`MANPOWER_LABELS`](#manpower_labels), [`MANPOWER_START`](#manpower_start), [`MANPOWER_GROWTH`](#manpower_growth), [`TERRAIN_LABELS`](#terrain_labels), [`TERRAIN_FLAVOR`](#terrain_flavor), [`SETTLEMENT_TIERS`](#settlement_tiers), [`TAX_MIN`](#tax_min), [`TAX_MAX`](#tax_max), [`TAX_STEP`](#tax_step), [`DEVELOP_MAX`](#develop_max), [`DEVELOP_COST_BASE`](#develop_cost_base), [`DEVELOP_BUILD_TURNS`](#develop_build_turns), [`DEVELOP_INCOME_BONUS`](#develop_income_bonus), [`DEVELOP_POPULATION_GAIN`](#develop_population_gain), [`MANA_REGEN_BASE`](#mana_regen_base), [`MANA_CLERGY_PER`](#mana_clergy_per), [`MANA_CLERGY_REGEN`](#mana_clergy_regen), [`STARTING_ARMY`](#starting_army), [`RECRUIT_QUANTITY`](#recruit_quantity), [`ARMY_SCREEN`](#army_screen), [`TRADE_PACT_INCOME`](#trade_pact_income), [`INITIAL_LOG`](#initial_log), [`INITIAL_REPORTS`](#initial_reports), [`TURN_EVENTS`](#turn_events), [`MESSAGES`](#messages), [`REASONS`](#reasons)

## Type Diagram

```mermaid
classDiagram
    direction LR
    class RecruitQuantityRules
    RecruitQuantityRules : str label
    RecruitQuantityRules : str placeholder
    RecruitQuantityRules : int min
    RecruitQuantityRules : int max
    RecruitQuantityRules : int step
    RecruitQuantityRules : int default
    RecruitQuantityRules : str decrease_label
    RecruitQuantityRules : str increase_label
    RecruitQuantityRules : str scale_hint_format
    class ArmyScreenRules
    ArmyScreenRules : str title
    ArmyScreenRules : str units_title
    ArmyScreenRules : str units_icon
    ArmyScreenRules : str manpower_title
    ArmyScreenRules : str manpower_icon
    ArmyScreenRules : str scroll_hint
    ArmyScreenRules : str camp_title
    ArmyScreenRules : str manpower_unit
    ArmyScreenRules : str manpower_note
    ArmyScreenRules : str recruit_label
    ArmyScreenRules : str disband_label
    ArmyScreenRules : str summary_power
    ArmyScreenRules : str summary_upkeep
    ArmyScreenRules : str summary_regiments
    ArmyScreenRules : str summary_power_format
    ArmyScreenRules : str summary_upkeep_format
    ArmyScreenRules : str poster_title
    ArmyScreenRules : str poster_line_1
    ArmyScreenRules : str poster_line_2
    ArmyScreenRules : str poster_emblem_fallback
    ArmyScreenRules : str cost_gold_format
    ArmyScreenRules : str cost_mana_format
    ArmyScreenRules : str cost_manpower_format
    ArmyScreenRules : str cost_upkeep_format
```

## Call Graph

Solid arrows stay in this module, dashed arrows leave it.

```mermaid
flowchart LR
    n_game_world_rules_py__date_label_for_turn(["date_label_for_turn"])
    n_game_core_content_py__render["content.render"]
    n_game_world_rules_py__date_label_for_turn -.-> n_game_core_content_py__render
```

## Classes

<a id="recruitquantityrules"></a>

### `RecruitQuantityRules`

`class` `dataclass` | [game/world/rules.py:30](../../game/world/rules.py#L30)

Decorators: `@dataclass(frozen=True)`

```python
class RecruitQuantityRules
```

Параметры поля количества найма на экране армии.

**Attributes**

| Name | Type | Default | Description |
|---|---|---|---|
| [`label`](#recruitquantityrules-label) | `str` |  |  |
| [`placeholder`](#recruitquantityrules-placeholder) | `str` |  |  |
| [`min`](#recruitquantityrules-min) | `int` |  |  |
| [`max`](#recruitquantityrules-max) | `int` |  |  |
| [`step`](#recruitquantityrules-step) | `int` |  |  |
| [`default`](#recruitquantityrules-default) | `int` |  |  |
| [`decrease_label`](#recruitquantityrules-decrease_label) | `str` |  |  |
| [`increase_label`](#recruitquantityrules-increase_label) | `str` |  |  |
| [`scale_hint_format`](#recruitquantityrules-scale_hint_format) | `str` |  |  |

---

<a id="armyscreenrules"></a>

### `ArmyScreenRules`

`class` `dataclass` | [game/world/rules.py:45](../../game/world/rules.py#L45)

Decorators: `@dataclass(frozen=True)`

```python
class ArmyScreenRules
```

Подписи, форматы и иконки экрана армии из ``rules.json``.

**Attributes**

| Name | Type | Default | Description |
|---|---|---|---|
| [`title`](#armyscreenrules-title) | `str` |  |  |
| [`units_title`](#armyscreenrules-units_title) | `str` |  |  |
| [`units_icon`](#armyscreenrules-units_icon) | `str` |  |  |
| [`manpower_title`](#armyscreenrules-manpower_title) | `str` |  |  |
| [`manpower_icon`](#armyscreenrules-manpower_icon) | `str` |  |  |
| [`scroll_hint`](#armyscreenrules-scroll_hint) | `str` |  |  |
| [`camp_title`](#armyscreenrules-camp_title) | `str` |  |  |
| [`manpower_unit`](#armyscreenrules-manpower_unit) | `str` |  |  |
| [`manpower_note`](#armyscreenrules-manpower_note) | `str` |  |  |
| [`recruit_label`](#armyscreenrules-recruit_label) | `str` |  |  |
| [`disband_label`](#armyscreenrules-disband_label) | `str` |  |  |
| [`summary_power`](#armyscreenrules-summary_power) | `str` |  |  |
| [`summary_upkeep`](#armyscreenrules-summary_upkeep) | `str` |  |  |
| [`summary_regiments`](#armyscreenrules-summary_regiments) | `str` |  |  |
| [`summary_power_format`](#armyscreenrules-summary_power_format) | `str` |  |  |
| [`summary_upkeep_format`](#armyscreenrules-summary_upkeep_format) | `str` |  |  |
| [`poster_title`](#armyscreenrules-poster_title) | `str` |  |  |
| [`poster_line_1`](#armyscreenrules-poster_line_1) | `str` |  |  |
| [`poster_line_2`](#armyscreenrules-poster_line_2) | `str` |  |  |
| [`poster_emblem_fallback`](#armyscreenrules-poster_emblem_fallback) | `str` |  |  |
| [`cost_gold_format`](#armyscreenrules-cost_gold_format) | `str` |  |  |
| [`cost_mana_format`](#armyscreenrules-cost_mana_format) | `str` |  |  |
| [`cost_manpower_format`](#armyscreenrules-cost_manpower_format) | `str` |  |  |
| [`cost_upkeep_format`](#armyscreenrules-cost_upkeep_format) | `str` |  |  |
| [`cost_price_separator`](#armyscreenrules-cost_price_separator) | `str` |  |  |
| [`cost_parts_separator`](#armyscreenrules-cost_parts_separator) | `str` |  |  |

---

## Functions

<a id="date_label_for_turn"></a>

### `date_label_for_turn`

`function` | [game/world/rules.py:420](../../game/world/rules.py#L420)

```python
def date_label_for_turn(turn: int) -> str
```

Дата хода по календарю Империи, начиная с января 1923 года.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `turn` | `int` |  |  |

**Returns:** `str`

*Calls:* [`render`](game.core.content.py.md#render)

*Called by:* [`GameStateBase.date_label`](game.campaign.state.base.py.md#gamestatebase-date_label), [`PoliticalAct.enacted_date`](game.campaign.state.models.py.md#politicalact-enacted_date), [`PoliticalAct.review_date`](game.campaign.state.models.py.md#politicalact-review_date)

---

## Constants

<a id="default_rules"></a>

### `DEFAULT_RULES`

`constant` | [game/world/rules.py:26](../../game/world/rules.py#L26)

```python
DEFAULT_RULES: dict[str, Any] = load_packaged('rules')
```

---

<a id="rules"></a>

### `RULES`

`constant` | [game/world/rules.py:345](../../game/world/rules.py#L345)

```python
RULES = load_validated('rules', DEFAULT_RULES, _parse_rules)
```

---

<a id="months"></a>

### `MONTHS`

`constant` | [game/world/rules.py:347](../../game/world/rules.py#L347)

```python
MONTHS: tuple[str, ...] = tuple(RULES['calendar']['months'])
```

---

<a id="date_format"></a>

### `DATE_FORMAT`

`constant` | [game/world/rules.py:348](../../game/world/rules.py#L348)

```python
DATE_FORMAT: str = RULES['calendar']['date_format']
```

---

<a id="start_year"></a>

### `START_YEAR`

`constant` | [game/world/rules.py:349](../../game/world/rules.py#L349)

```python
START_YEAR: int = int(RULES['calendar'].get('start_year', 1923))
```

---

<a id="starting_money"></a>

### `STARTING_MONEY`

`constant` | [game/world/rules.py:350](../../game/world/rules.py#L350)

```python
STARTING_MONEY: float = float(RULES['metrics']['starting_money'])
```

---

<a id="starting_mana"></a>

### `STARTING_MANA`

`constant` | [game/world/rules.py:351](../../game/world/rules.py#L351)

```python
STARTING_MANA: float = float(RULES['metrics']['starting_mana'])
```

---

<a id="starting_tax_rate"></a>

### `STARTING_TAX_RATE`

`constant` | [game/world/rules.py:352](../../game/world/rules.py#L352)

```python
STARTING_TAX_RATE: float = float(RULES['metrics']['starting_tax_rate'])
```

---

<a id="manpower_order"></a>

### `MANPOWER_ORDER`

`constant` | [game/world/rules.py:354](../../game/world/rules.py#L354)

```python
MANPOWER_ORDER: tuple[str, ...] = tuple(RULES['manpower']['order'])
```

---

<a id="manpower_labels"></a>

### `MANPOWER_LABELS`

`constant` | [game/world/rules.py:355](../../game/world/rules.py#L355)

```python
MANPOWER_LABELS: dict[str, str] = {kind: str(RULES['manpower']['labels'][kind]) for kind in MANPOWER_ORDER}
```

---

<a id="manpower_start"></a>

### `MANPOWER_START`

`constant` | [game/world/rules.py:358](../../game/world/rules.py#L358)

```python
MANPOWER_START: dict[str, int] = {kind: int(RULES['manpower']['starting'][kind]) for kind in MANPOWER_ORDER}
```

---

<a id="manpower_growth"></a>

### `MANPOWER_GROWTH`

`constant` | [game/world/rules.py:361](../../game/world/rules.py#L361)

```python
MANPOWER_GROWTH: dict[str, float] = {kind: float(RULES['manpower']['growth'][kind]) for kind in MANPOWER_ORDER}
```

---

<a id="terrain_labels"></a>

### `TERRAIN_LABELS`

`constant` | [game/world/rules.py:365](../../game/world/rules.py#L365)

```python
TERRAIN_LABELS: dict[str, str] = {str(key): str(value) for key, value in RULES['terrain']['labels'].items()}
```

---

<a id="terrain_flavor"></a>

### `TERRAIN_FLAVOR`

`constant` | [game/world/rules.py:368](../../game/world/rules.py#L368)

```python
TERRAIN_FLAVOR: dict[str, str] = {str(key): str(value) for key, value in RULES['terrain']['flavor'].items()}
```

---

<a id="settlement_tiers"></a>

### `SETTLEMENT_TIERS`

`constant` | [game/world/rules.py:371](../../game/world/rules.py#L371)

```python
SETTLEMENT_TIERS: tuple[str, ...] = tuple(RULES['settlements']['tiers'])
```

---

<a id="tax_min"></a>

### `TAX_MIN`

`constant` | [game/world/rules.py:373](../../game/world/rules.py#L373)

```python
TAX_MIN: float = float(RULES['tax']['min'])
```

---

<a id="tax_max"></a>

### `TAX_MAX`

`constant` | [game/world/rules.py:374](../../game/world/rules.py#L374)

```python
TAX_MAX: float = float(RULES['tax']['max'])
```

---

<a id="tax_step"></a>

### `TAX_STEP`

`constant` | [game/world/rules.py:375](../../game/world/rules.py#L375)

```python
TAX_STEP: float = float(RULES['tax']['step'])
```

---

<a id="develop_max"></a>

### `DEVELOP_MAX`

`constant` | [game/world/rules.py:377](../../game/world/rules.py#L377)

```python
DEVELOP_MAX: int = int(RULES['development']['max'])
```

---

<a id="develop_cost_base"></a>

### `DEVELOP_COST_BASE`

`constant` | [game/world/rules.py:378](../../game/world/rules.py#L378)

```python
DEVELOP_COST_BASE: int = int(RULES['development']['cost_base'])
```

---

<a id="develop_build_turns"></a>

### `DEVELOP_BUILD_TURNS`

`constant` | [game/world/rules.py:379](../../game/world/rules.py#L379)

```python
DEVELOP_BUILD_TURNS: int = int(RULES['development']['build_turns'])
```

---

<a id="develop_income_bonus"></a>

### `DEVELOP_INCOME_BONUS`

`constant` | [game/world/rules.py:380](../../game/world/rules.py#L380)

```python
DEVELOP_INCOME_BONUS: float = float(RULES['development']['income_bonus'])
```

---

<a id="develop_population_gain"></a>

### `DEVELOP_POPULATION_GAIN`

`constant` | [game/world/rules.py:381](../../game/world/rules.py#L381)

```python
DEVELOP_POPULATION_GAIN: int = int(RULES['development']['population_gain'])
```

---

<a id="mana_regen_base"></a>

### `MANA_REGEN_BASE`

`constant` | [game/world/rules.py:383](../../game/world/rules.py#L383)

```python
MANA_REGEN_BASE: int = int(RULES['mana']['base_regen'])
```

---

<a id="mana_clergy_per"></a>

### `MANA_CLERGY_PER`

`constant` | [game/world/rules.py:384](../../game/world/rules.py#L384)

```python
MANA_CLERGY_PER: int = int(RULES['mana']['clergy_per'])
```

---

<a id="mana_clergy_regen"></a>

### `MANA_CLERGY_REGEN`

`constant` | [game/world/rules.py:385](../../game/world/rules.py#L385)

```python
MANA_CLERGY_REGEN: int = int(RULES['mana']['clergy_regen'])
```

---

<a id="starting_army"></a>

### `STARTING_ARMY`

`constant` | [game/world/rules.py:387](../../game/world/rules.py#L387)

```python
STARTING_ARMY: dict[str, int] = {str(key): int(value) for key, value in RULES['army']['starting'].items()}
```

---

<a id="recruit_quantity"></a>

### `RECRUIT_QUANTITY`

`constant` | [game/world/rules.py:391](../../game/world/rules.py#L391)

```python
RECRUIT_QUANTITY
```

---

<a id="army_screen"></a>

### `ARMY_SCREEN`

`constant` | [game/world/rules.py:402](../../game/world/rules.py#L402)

```python
ARMY_SCREEN = _parse_army_screen(RULES['army']['screen'])
```

---

<a id="trade_pact_income"></a>

### `TRADE_PACT_INCOME`

`constant` | [game/world/rules.py:403](../../game/world/rules.py#L403)

```python
TRADE_PACT_INCOME: int = int(RULES['economy']['trade_pact_income'])
```

---

<a id="initial_log"></a>

### `INITIAL_LOG`

`constant` | [game/world/rules.py:405](../../game/world/rules.py#L405)

```python
INITIAL_LOG: tuple[str, ...] = tuple(RULES['initial_log'])
```

---

<a id="initial_reports"></a>

### `INITIAL_REPORTS`

`constant` | [game/world/rules.py:406](../../game/world/rules.py#L406)

```python
INITIAL_REPORTS: dict[str, str] = {str(key): str(value) for key, value in RULES['initial_reports'].items()}
```

---

<a id="turn_events"></a>

### `TURN_EVENTS`

`constant` | [game/world/rules.py:409](../../game/world/rules.py#L409)

```python
TURN_EVENTS: dict[str, str] = {str(key): str(value) for key, value in RULES['turn_events'].items()}
```

---

<a id="messages"></a>

### `MESSAGES`

`constant` | [game/world/rules.py:412](../../game/world/rules.py#L412)

```python
MESSAGES: dict[str, str] = {str(key): str(value) for key, value in RULES['messages'].items()}
```

---

<a id="reasons"></a>

### `REASONS`

`constant` | [game/world/rules.py:415](../../game/world/rules.py#L415)

```python
REASONS: dict[str, str] = {str(key): str(value) for key, value in RULES['reasons'].items()}
```

---
