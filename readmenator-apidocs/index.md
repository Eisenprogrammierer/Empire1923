# new_strategy API Reference

> Generated offline by readmenator: 114 modules, 2282 documented entities, documentation coverage 96.8% (1006/1039 public items). Deterministic, zero tokens: signatures from source, docs parsed from Google, NumPy, reST, Javadoc/JSDoc/Doxygen, C# XML, and Rustdoc comments.

Navigate: [Interactive architecture and flows](flows.html) | [Architecture and flows (Mermaid)](architecture.md) | [Class hierarchy](classes.md) | [General index](genindex.md) | [Coverage and warnings](COVERAGE.md) | [`api/index.json`](api/index.json) | [HTML browser](index.html)

Languages: py (114)

## Modules

### `.`

| Module | Summary | Types | Callables | Coverage |
|---|---|---|---|---|
| [`main`](modules/main.py.md) | Точка входа: запуск прототипа гранд-стратегии. | 0 | 1 | 100.0% |

### `game`

| Module | Summary | Types | Callables | Coverage |
|---|---|---|---|---|
| [`game`](modules/game.__init__.py.md) | Пакет игры: состояние, интерфейс, экраны. | 0 | 1 | 100.0% |
| [`game.app`](modules/game.app.py.md) | Точка входа приложения (совместимый фасад). | 0 | 1 | 100.0% |
| [`game.config`](modules/game.config.py.md) | Константы интерфейса: размеры, палитра, подписи. | 0 | 0 | 100.0% |
| [`game.map_audit`](modules/game.map_audit.py.md) | Диагностика геометрии карты (совместимый фасад для ``python -m``). | 0 | 0 | 100.0% |

### `game/agents`

| Module | Summary | Types | Callables | Coverage |
|---|---|---|---|---|
| [`game.agents`](modules/game.agents.__init__.py.md) | Советники и дипломатия: ИИ, FSM и внешние сношения. | 0 | 0 | 100.0% |
| [`game.agents.ai`](modules/game.agents.ai.py.md) | Примитивный UtilityAI для соседних держав. | 1 | 4 | 100.0% |
| [`game.agents.diplomacy`](modules/game.agents.diplomacy.py.md) | Дипломатия: подарки, торговые пакты, перемирия и требование дани. | 1 | 6 | 100.0% |
| [`game.agents.fsm`](modules/game.agents.fsm.py.md) | Конечный автомат (FSM) для офлайн-советника: сценарии из JSON. | 7 | 17 | 100.0% |

### `game/army`

| Module | Summary | Types | Callables | Coverage |
|---|---|---|---|---|
| [`game.army`](modules/game.army.__init__.py.md) | Вооружённые силы: боевые единицы и военные округа. | 0 | 0 | 100.0% |
| [`game.army.units`](modules/game.army.units.py.md) | Боевые единицы (юниты): стоимость найма, людские ресурсы и сила. | 1 | 0 | 100.0% |

### `game/army/military`

| Module | Summary | Types | Callables | Coverage |
|---|---|---|---|---|
| [`game.army.military`](modules/game.army.military.__init__.py.md) | Военная система Империи: округа, подразделения, академии, RPS и бои. | 0 | 0 | 100.0% |
| [`game.army.military.catalog`](modules/game.army.military.catalog.py.md) | Военная система Империи: округа, подразделения, академии, RPS и бои. | 0 | 6 | 100.0% |
| [`game.army.military.models`](modules/game.army.military.models.py.md) | Модели военной системы: правила, каталог, экземпляры и формирования. | 12 | 6 | 100.0% |
| [`game.army.military.operations`](modules/game.army.military.operations.py.md) | Конструктор подразделений, переводы, бои и сохранение военной системы. | 0 | 12 | 100.0% |
| [`game.army.military.runtime`](modules/game.army.military.runtime.py.md) | Боевые расчёты, размещение, экземпляры и академии военной системы. | 0 | 33 | 100.0% |

### `game/campaign`

| Module | Summary | Types | Callables | Coverage |
|---|---|---|---|---|
| [`game.campaign`](modules/game.campaign.__init__.py.md) | Партия: состояние, заклинания, сюжет и сохранения. | 0 | 0 | 100.0% |
| [`game.campaign.saves`](modules/game.campaign.saves.py.md) | JSON-сохранения партии в четыре слота: авто + три ручных. | 4 | 20 | 100.0% |
| [`game.campaign.spells`](modules/game.campaign.spells.py.md) | Заклинания: категории, цена маны, длительность и эффекты. | 2 | 12 | 100.0% |
| [`game.campaign.story`](modules/game.campaign.story.py.md) | Слайды пролога и докладов. Без pygame — список слайдов можно тестировать. | 1 | 4 | 100.0% |

### `game/campaign/state`

| Module | Summary | Types | Callables | Coverage |
|---|---|---|---|---|
| [`game.campaign.state`](modules/game.campaign.state.__init__.py.md) | Состояние гранд-стратегии: метрики, провинции, державы, армия, штаб, ходы. | 1 | 0 | 100.0% |
| [`game.campaign.state.actions`](modules/game.campaign.state.actions.py.md) | Магические действия и завершение хода партии. | 1 | 12 | 100.0% |
| [`game.campaign.state.base`](modules/game.campaign.state.base.py.md) | Базовая часть состояния партии: поля, видимость, экономика и армия. | 1 | 66 | 100.0% |
| [`game.campaign.state.models`](modules/game.campaign.state.models.py.md) | Состояние гранд-стратегии: метрики, провинции, державы, армия, штаб, ходы. | 5 | 39 | 100.0% |
| [`game.campaign.state.serialization`](modules/game.campaign.state.serialization.py.md) | Сериализация и загрузка состояния партии. | 1 | 2 | 100.0% |

### `game/core`

| Module | Summary | Types | Callables | Coverage |
|---|---|---|---|---|
| [`game.core`](modules/game.core.__init__.py.md) | Инфраструктура: конфиги, валидация, хранилище, настройки. | 0 | 0 | 100.0% |
| [`game.core.content`](modules/game.core.content.py.md) | Загрузка игровых данных из JSON с фоллбеком на встроенные значения. | 1 | 19 | 100.0% |
| [`game.core.settings`](modules/game.core.settings.py.md) | Пользовательские настройки (в первую очередь полноэкранный режим). | 2 | 8 | 100.0% |
| [`game.core.storage`](modules/game.core.storage.py.md) | Расположение пользовательских данных: сохранений и настроек. | 0 | 4 | 100.0% |
| [`game.core.validation`](modules/game.core.validation.py.md) | Общие проверки значений из JSON-конфигов и сохранений. | 0 | 9 | 100.0% |

### `game/mapping`

| Module | Summary | Types | Callables | Coverage |
|---|---|---|---|---|
| [`game.mapping`](modules/game.mapping.__init__.py.md) | Карта: отрисовка, подписи и аудит геометрии. | 0 | 0 | 100.0% |
| [`game.mapping.audit`](modules/game.mapping.audit.py.md) | Диагностика геометрии карты для ручной правки конфигов. | 2 | 4 | 100.0% |
| [`game.mapping.map_labels`](modules/game.mapping.map_labels.py.md) | Раскладка подписей населённых пунктов на карте провинций. | 2 | 2 | 100.0% |

### `game/mapping/mapview`

| Module | Summary | Types | Callables | Coverage |
|---|---|---|---|---|
| [`game.mapping.mapview`](modules/game.mapping.mapview.__init__.py.md) | Общая отрисовка пергаментной карты мира в духе Европы. | 0 | 0 | 100.0% |
| [`game.mapping.mapview.core`](modules/game.mapping.mapview.core.py.md) | Камера и навигация карты: масштаб, сдвиг и уровни детализации. | 2 | 19 | 100.0% |
| [`game.mapping.mapview.geometry`](modules/game.mapping.mapview.geometry.py.md) | Геометрия карты: проекция, сглаживание, контуры и пунктир. | 0 | 10 | 100.0% |
| [`game.mapping.mapview.scene`](modules/game.mapping.mapview.scene.py.md) | Отрисовка карты мира: море, подложка, суша, туман, рельеф и дороги. | 0 | 10 | 100.0% |

### `game/politics`

| Module | Summary | Types | Callables | Coverage |
|---|---|---|---|---|
| [`game.politics`](modules/game.politics.__init__.py.md) | Политика: ведомства, проекты, решения и штаб. | 0 | 0 | 100.0% |
| [`game.politics.actions`](modules/game.politics.actions.py.md) | Политические действия Империи: указы, законы, суд и шкалы поддержки. | 7 | 8 | 100.0% |
| [`game.politics.decisions`](modules/game.politics.decisions.py.md) | Динамический перечень доступных решений на текущий ход. | 1 | 4 | 100.0% |
| [`game.politics.institutions`](modules/game.politics.institutions.py.md) | Ключевые ведомства Империи: парламент, правительство, суд, прокуратура и Синод. | 7 | 19 | 100.0% |
| [`game.politics.strategy`](modules/game.politics.strategy.py.md) | Оперативно-стратегическое планирование: приказы штаба. | 0 | 10 | 100.0% |

### `game/politics/factions`

| Module | Summary | Types | Callables | Coverage |
|---|---|---|---|---|
| [`game.politics.factions`](modules/game.politics.factions.__init__.py.md) | Правила недовольства фракций и переворота из ``politics.json``. | 0 | 0 | 100.0% |
| [`game.politics.factions.catalog`](modules/game.politics.factions.catalog.py.md) | Проверка разделов фракций и переворота в ``politics.json``. | 8 | 2 | 100.0% |
| [`game.politics.factions.coup`](modules/game.politics.factions.coup.py.md) | Переворот фракций: вероятность, детерминированный бросок и состояние. | 1 | 6 | 100.0% |
| [`game.politics.factions.state`](modules/game.politics.factions.state.py.md) | Недовольство фракций, дебаффы и их влияние на состояние партии. | 1 | 28 | 100.0% |

### `game/politics/laws`

| Module | Summary | Types | Callables | Coverage |
|---|---|---|---|---|
| [`game.politics.laws`](modules/game.politics.laws.__init__.py.md) | Имперские законы: каталог, законопроекты и действующие законы. | 0 | 0 | 100.0% |
| [`game.politics.laws.catalog`](modules/game.politics.laws.catalog.py.md) | Законы Империи: строгий разбор JSON, модели и загрузка каталога. | 5 | 21 | 100.0% |
| [`game.politics.laws.consequences`](modules/game.politics.laws.consequences.py.md) | Модель последствий законов: разовые эффекты и сила действия во времени. | 2 | 7 | 100.0% |
| [`game.politics.laws.effects`](modules/game.politics.laws.effects.py.md) | Эффекты действующих законов: правила державы и модификаторы юнитов. | 0 | 4 | 100.0% |
| [`game.politics.laws.state`](modules/game.politics.laws.state.py.md) | Нормализация и строгая проверка состояния законов для сохранений. | 0 | 12 | 100.0% |

### `game/politics/projects`

| Module | Summary | Types | Callables | Coverage |
|---|---|---|---|---|
| [`game.politics.projects`](modules/game.politics.projects.__init__.py.md) | Имперские проекты: стройки, баффы державы и дебаффы соседей. | 0 | 0 | 100.0% |
| [`game.politics.projects.catalog`](modules/game.politics.projects.catalog.py.md) | Имперские проекты: стройки в провинциях, баффы державы и дебаффы соседей. | 6 | 6 | 100.0% |
| [`game.politics.projects.inflation`](modules/game.politics.projects.inflation.py.md) | Инфляция золотых цен: прозрачный детерминированный множитель. | 0 | 6 | 100.0% |
| [`game.politics.projects.operations`](modules/game.politics.projects.operations.py.md) | Исполнение проектов: платные стройки, эффекты, статусы и рост. | 0 | 20 | 100.0% |

### `game/presentation`

| Module | Summary | Types | Callables | Coverage |
|---|---|---|---|---|
| [`game.presentation`](modules/game.presentation.__init__.py.md) | Презентация: приложение, ассеты и элементы интерфейса. | 0 | 0 | 100.0% |
| [`game.presentation.app`](modules/game.presentation.app.py.md) | Приложение: игровой цикл, общий каркас интерфейса, меню паузы. | 1 | 14 | 100.0% |
| [`game.presentation.asset_tables`](modules/game.presentation.asset_tables.py.md) | Таблицы ассетов: координаты спрайтов, пути гербов и значки. | 0 | 0 | 100.0% |
| [`game.presentation.assets`](modules/game.presentation.assets.py.md) | Графические ассеты игры: загрузка, кэш, спрайты и отрисовка. | 0 | 33 | 100.0% |

### `game/presentation/ui`

| Module | Summary | Types | Callables | Coverage |
|---|---|---|---|---|
| [`game.presentation.ui`](modules/game.presentation.ui.__init__.py.md) | Простые UI-примитивы: шрифты, панели, текст, кнопки и поля ввода. | 0 | 0 | 100.0% |
| [`game.presentation.ui.drawing`](modules/game.presentation.ui.drawing.py.md) | Графические примитивы: шрифты, панели, штриховка и плейсхолдеры. | 1 | 13 | 100.0% |
| [`game.presentation.ui.text`](modules/game.presentation.ui.text.py.md) | Текстовые примитивы: перенос, обрезка, подбор кегля и отрисовка строк. | 1 | 14 | 93.8% |
| [`game.presentation.ui.widgets`](modules/game.presentation.ui.widgets.py.md) | Виджеты интерфейса: кнопка, поле ввода и заголовок секции. | 3 | 13 | 100.0% |

### `game/screens`

| Module | Summary | Types | Callables | Coverage |
|---|---|---|---|---|
| [`game.screens`](modules/game.screens.__init__.py.md) | Экраны игры: реализация разложена по тематическим подпакетам. | 0 | 0 | 100.0% |

### `game/screens/command`

| Module | Summary | Types | Callables | Coverage |
|---|---|---|---|---|
| [`game.screens.command`](modules/game.screens.command.__init__.py.md) | Экраны управления: магия, армия/оборона, штаб и мир. | 0 | 0 | 100.0% |
| [`game.screens.command.magic`](modules/game.screens.command.magic.py.md) | Экран магии: пул маны, цель, активные чары и карточки заклинаний. | 1 | 6 | 87.5% |
| [`game.screens.command.strategy`](modules/game.screens.command.strategy.py.md) | Экран оперативно-стратегического планирования (штаб). | 1 | 6 | 87.5% |
| [`game.screens.command.world`](modules/game.screens.command.world.py.md) | Карта мира: Европа 1923 года на пергаменте с гербами держав. | 1 | 10 | 91.7% |

### `game/screens/command/military`

| Module | Summary | Types | Callables | Coverage |
|---|---|---|---|---|
| [`game.screens.command.military`](modules/game.screens.command.military.__init__.py.md) | Экран Министерства обороны: конструктор подразделений и академии. | 1 | 0 | 100.0% |
| [`game.screens.command.military.base`](modules/game.screens.command.military.base.py.md) | Экран Министерства обороны: конструктор подразделений и академии. | 1 | 21 | 100.0% |
| [`game.screens.command.military.draw`](modules/game.screens.command.military.draw.py.md) | Отрисовка экрана обороны: конструктор, детали, карточки и академии. | 1 | 1 | 100.0% |
| [`game.screens.command.military.events`](modules/game.screens.command.military.events.py.md) | События экрана обороны: выбор, клики, клавиатура и шаг пропорций. | 1 | 4 | 100.0% |
| [`game.screens.command.military.layout`](modules/game.screens.command.military.layout.py.md) | Разметка экрана обороны: кнопки, прокрутка и видимые элементы. | 1 | 0 | 100.0% |

### `game/screens/core`

| Module | Summary | Types | Callables | Coverage |
|---|---|---|---|---|
| [`game.screens.core`](modules/game.screens.core.__init__.py.md) | Базовые экраны, меню, карта и сохранения. | 0 | 0 | 100.0% |
| [`game.screens.core.base`](modules/game.screens.core.base.py.md) | Базовый экран и общие помощники. | 1 | 12 | 92.9% |
| [`game.screens.core.main_menu`](modules/game.screens.core.main_menu.py.md) | Главное меню. | 1 | 5 | 85.7% |
| [`game.screens.core.saves`](modules/game.screens.core.saves.py.md) | Экран сохранений: автослот и три ручных слота. | 1 | 8 | 90.0% |

### `game/screens/core/map_screen`

| Module | Summary | Types | Callables | Coverage |
|---|---|---|---|---|
| [`game.screens.core.map_screen`](modules/game.screens.core.map_screen.__init__.py.md) | Экран карты: фронты и провинции Империи, выбор, хроника, конец хода. | 1 | 0 | 100.0% |
| [`game.screens.core.map_screen.base`](modules/game.screens.core.map_screen.base.py.md) | Экран карты: фронты и провинции Империи, выбор, хроника, конец хода. | 1 | 10 | 58.3% |
| [`game.screens.core.map_screen.map_view`](modules/game.screens.core.map_screen.map_view.py.md) | Отрисовка карты провинций: подложка, поселения и военный оверлей. | 1 | 0 | 100.0% |
| [`game.screens.core.map_screen.side`](modules/game.screens.core.map_screen.side.py.md) | Боковая панель, хроника и общая отрисовка экрана провинций. | 1 | 1 | 66.7% |

### `game/screens/narrative`

| Module | Summary | Types | Callables | Coverage |
|---|---|---|---|---|
| [`game.screens.narrative`](modules/game.screens.narrative.__init__.py.md) | Сюжетные экраны: пролог, доклады и демографическая статистика. | 0 | 0 | 100.0% |
| [`game.screens.narrative.demography`](modules/game.screens.narrative.demography.py.md) | Экран демографической статистики: пол, возраст, ум и физическая сила. | 1 | 8 | 100.0% |
| [`game.screens.narrative.story`](modules/game.screens.narrative.story.py.md) | Полноэкранные слайды: пролог и доклады хода. | 1 | 7 | 88.9% |

### `game/screens/politics`

| Module | Summary | Types | Callables | Coverage |
|---|---|---|---|---|
| [`game.screens.politics`](modules/game.screens.politics.__init__.py.md) | Политические экраны: совет, решения, дипломатия и державы. | 0 | 0 | 100.0% |
| [`game.screens.politics.council`](modules/game.screens.politics.council.py.md) | Экран совета: разговор с FSM-советником по сценариям из JSON. | 1 | 5 | 85.7% |
| [`game.screens.politics.decisions`](modules/game.screens.politics.decisions.py.md) | Экран решений: динамический перечень действий на текущий ход. | 1 | 6 | 87.5% |
| [`game.screens.politics.diplomacy`](modules/game.screens.politics.diplomacy.py.md) | Экран дипломатии: подарки, пакты, перемирия и требование дани. | 1 | 7 | 88.9% |
| [`game.screens.politics.nations`](modules/game.screens.politics.nations.py.md) | Экран держав: карточки игрока и соседей, их правители и состояние. | 1 | 5 | 85.7% |

### `game/screens/politics/laws`

| Module | Summary | Types | Callables | Coverage |
|---|---|---|---|---|
| [`game.screens.politics.laws`](modules/game.screens.politics.laws.__init__.py.md) | Экран «Законы»: разделы законопроектов и действующих законов. | 1 | 0 | 100.0% |
| [`game.screens.politics.laws.base`](modules/game.screens.politics.laws.base.py.md) | База экрана законов: разметка, данные карточек, вкладки и кнопки. | 1 | 3 | 80.0% |
| [`game.screens.politics.laws.draw`](modules/game.screens.politics.laws.draw.py.md) | Отрисовка экрана законов: шапка, вкладки, карточки и прокрутка. | 1 | 1 | 66.7% |
| [`game.screens.politics.laws.events`](modules/game.screens.politics.laws.events.py.md) | События экрана законов: клики, прокрутка, выбор раздела и режима. | 1 | 4 | 50.0% |

### `game/screens/politics/support`

| Module | Summary | Types | Callables | Coverage |
|---|---|---|---|---|
| [`game.screens.politics.support`](modules/game.screens.politics.support.__init__.py.md) | Экран политики: шкалы поддержки народа и институтов из JSON. | 0 | 0 | 100.0% |
| [`game.screens.politics.support.screen`](modules/game.screens.politics.support.screen.py.md) | Экран политики: шкалы поддержки, фракции, переворот и их данные из JSON. | 1 | 7 | 88.9% |

### `game/screens/realm`

| Module | Summary | Types | Callables | Coverage |
|---|---|---|---|---|
| [`game.screens.realm`](modules/game.screens.realm.__init__.py.md) | Экраны державы: экономика, армия, ведомства и проекты. | 0 | 0 | 100.0% |
| [`game.screens.realm.army`](modules/game.screens.realm.army.py.md) | Экран армии: найм, роспуск, людские ресурсы. | 1 | 10 | 91.7% |
| [`game.screens.realm.court`](modules/game.screens.realm.court.py.md) | Панель Верховного Суда: статусы актов и решения суда. | 1 | 0 | 100.0% |
| [`game.screens.realm.economy`](modules/game.screens.realm.economy.py.md) | Экран экономики: казна, налоговая ставка, развитие провинций. | 1 | 6 | 87.5% |
| [`game.screens.realm.institutions`](modules/game.screens.realm.institutions.py.md) | Экран ключевых ведомств: вкладки, сводка и карточки учреждений. | 1 | 11 | 92.3% |

### `game/screens/realm/projects`

| Module | Summary | Types | Callables | Coverage |
|---|---|---|---|---|
| [`game.screens.realm.projects`](modules/game.screens.realm.projects.__init__.py.md) | Экран «Проекты»: стройки в провинциях и наём боевых единиц. | 1 | 0 | 100.0% |
| [`game.screens.realm.projects.base`](modules/game.screens.realm.projects.base.py.md) | Экран «Проекты»: стройки в провинциях и наём боевых единиц. | 1 | 8 | 70.0% |
| [`game.screens.realm.projects.draw`](modules/game.screens.realm.projects.draw.py.md) | Отрисовка экрана проектов: карточки, шапка, полосы прокрутки. | 1 | 1 | 66.7% |
| [`game.screens.realm.projects.events`](modules/game.screens.realm.projects.events.py.md) | События экрана проектов: клики, прокрутка и обновление кнопок. | 1 | 2 | 50.0% |

### `game/society`

| Module | Summary | Types | Callables | Coverage |
|---|---|---|---|---|
| [`game.society`](modules/game.society.__init__.py.md) | Общество Империи: демография, распределения способностей, учёба и спорт. | 0 | 0 | 100.0% |
| [`game.society.demography`](modules/game.society.demography.py.md) | Примитивная демография Империи: пол, возраст, ум, сила, учёба и спорт. | 0 | 1 | 100.0% |
| [`game.society.demography_catalog`](modules/game.society.demography_catalog.py.md) | Примитивная демография Империи: пол, возраст, ум, сила, учёба и спорт. | 10 | 0 | 100.0% |
| [`game.society.demography_core`](modules/game.society.demography_core.py.md) | Состояние демографии и демографические расчёты Империи. | 1 | 19 | 100.0% |
| [`game.society.demography_profile`](modules/game.society.demography_profile.py.md) | Контекст, сводка и половозрастной профиль демографии Империи. | 0 | 11 | 100.0% |

### `game/world`

| Module | Summary | Types | Callables | Coverage |
|---|---|---|---|---|
| [`game.world`](modules/game.world.__init__.py.md) | Мир: правила, державы, география и поселения. | 0 | 0 | 100.0% |
| [`game.world.mapdata`](modules/game.world.mapdata.py.md) | Геометрия карты Европы 1923 года в духе вселенной Youjo Senki. | 0 | 0 | 100.0% |
| [`game.world.nations`](modules/game.world.nations.py.md) | Справочник держав мира: правители, описания и черты ИИ. | 3 | 7 | 100.0% |
| [`game.world.rules`](modules/game.world.rules.py.md) | Базовые правила мира: календарь, налоги, развитие, мана и доклады. | 2 | 1 | 100.0% |
| [`game.world.settlements`](modules/game.world.settlements.py.md) | Населённые пункты карты: центры провинций и малые города/деревни. | 1 | 2 | 100.0% |
