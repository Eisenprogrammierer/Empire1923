# Index

| File | Purpose | Subsystem | Symbols | Used by |
|------|---------|-----------|---------|---------|
| `game/__init__.py` | Пакет игры: состояние, интерфейс, экраны.  Реализация разложена по подпакетам (core, world... | game | 8 | 22 |
| `game/agents/__init__.py` | Советники и дипломатия: ИИ, FSM и внешние сношения. | agents | 0 | 0 |
| `game/agents/ai.py` | Примитивный UtilityAI для соседних держав.  Каждая неигровая держава в конце хода оценивает... | agents | 9 | 3 |
| `game/agents/diplomacy.py` | Дипломатия: подарки, торговые пакты, перемирия и требование дани.  Действия влияют на отношение... | agents | 11 | 4 |
| `game/agents/fsm.py` | Конечный автомат (FSM) для офлайн-советника: сценарии из JSON.  Модуль заменяет обращение к... | agents | 35 | 5 |
| `game/app.py` | - | game | 2 | 4 |
| `game/army/__init__.py` | - | army | 0 | 7 |
| `game/army/military/__init__.py` | ruff: noqa: F401 | military | 0 | 7 |
| `game/army/military/catalog.py` | Военная система Империи: округа, подразделения, академии, RPS и бои.  Все сведения о военных... | military | 20 | 5 |
| `game/army/military/models.py` | Модели военной системы: правила, каталог, экземпляры и формирования.  Выделено из... | military | 18 | 4 |
| `game/army/military/operations.py` | Конструктор подразделений, переводы, бои и сохранение военной системы.  Выделено из... | military | 26 | 1 |
| `game/army/military/runtime.py` | Боевые расчёты, размещение, экземпляры и академии военной системы.  Выделено из... | military | 48 | 2 |
| `game/army/units.py` | Боевые единицы (юниты): стоимость найма, людские ресурсы и сила.  Данные загружаются из... | army | 3 | 19 |
| `game/campaign/__init__.py` | - | campaign | 0 | 0 |
| `game/campaign/saves.py` | JSON-сохранения партии в четыре слота: авто + три ручных.  Формат файла::  { "version": 1... | campaign | 27 | 2 |
| `game/campaign/spells.py` | Заклинания: категории, цена маны, длительность и эффекты.  Заклинания загружаются из... | campaign | 23 | 11 |
| `game/campaign/state/__init__.py` | ruff: noqa: F401 | state | 1 | 34 |
| `game/campaign/state/actions.py` | Магические действия и завершение хода партии.  Выделено из ``game.campaign.state`` в миксин... | state | 21 | 1 |
| `game/campaign/state/base.py` | Базовая часть состояния партии: поля, видимость, экономика и армия.  Выделено из... | state | 75 | 1 |
| `game/campaign/state/models.py` | Состояние гранд-стратегии: метрики, провинции, державы, армия, штаб, ходы.  Модуль намеренно не... | state | 51 | 4 |
| `game/campaign/state/serialization.py` | Сериализация и загрузка состояния партии.  Выделено из ``game.campaign.state`` в миксин... | state | 8 | 1 |
| `game/campaign/story.py` | Слайды пролога и докладов. Без pygame — список слайдов можно тестировать.  Каждый ход состоит из... | campaign | 21 | 3 |
| `game/config.py` | - | game | 0 | 30 |
| `game/core/__init__.py` | - | core | 0 | 0 |
| `game/core/content.py` | Загрузка игровых данных из JSON с фоллбеком на встроенные значения.  Все игровые сущности... | core | 22 | 53 |
| `game/core/settings.py` | SettingsStore: ``path=None`` означает стандартный ``settings_path()`` на момент вызова; | core | 10 | 3 |
| `game/core/storage.py` | Расположение пользовательских данных: сохранений и настроек.  По умолчанию всё лежит в каталоге... | core | 4 | 4 |
| `game/core/validation.py` | Общие проверки значений из JSON-конфигов и сохранений.  Раньше каждый модуль держал собственный... | core | 9 | 27 |
| `game/map_audit.py` | Диагностика геометрии карты (совместимый фасад для ``python -m``). | game | 0 | 1 |
| `game/mapping/__init__.py` | - | mapping | 0 | 5 |
| `game/mapping/audit.py` | Диагностика геометрии карты для ручной правки конфигов.  Запуск из корня проекта::  python -m... | mapping | 12 | 2 |
| `game/mapping/map_labels.py` | Раскладка подписей населённых пунктов на карте провинций.  Экран передаёт видимые поселения... | mapping | 10 | 2 |
| `game/mapping/mapview/__init__.py` | Общая отрисовка пергаментной карты мира в духе Европы.  Публичный фасад пакета: камера и LOD — в... | mapview | 0 | 1 |
| `game/mapping/mapview/core.py` | Камера и навигация карты: масштаб, сдвиг и уровни детализации.  Выделено из... | mapview | 23 | 2 |
| `game/mapping/mapview/geometry.py` | Геометрия карты: проекция, сглаживание, контуры и пунктир.  Выделено из... | mapview | 13 | 3 |
| `game/mapping/mapview/scene.py` | Отрисовка карты мира: море, подложка, суша, туман, рельеф и дороги.  Выделено из... | mapview | 25 | 1 |
| `game/politics/__init__.py` | - | politics | 0 | 13 |
| `game/politics/actions.py` | Политические действия Империи: указы, законы, суд и шкалы поддержки.  Каталог читает... | politics | 30 | 19 |
| `game/politics/decisions.py` | Динамический перечень доступных решений на текущий ход.  Список не хранится в состоянии: он... | politics | 20 | 2 |
| `game/politics/factions/__init__.py` | Правила недовольства фракций и переворота из ``politics.json``. | factions | 0 | 3 |
| `game/politics/factions/catalog.py` | Проверка разделов фракций и переворота в ``politics.json``.  Модуль не зависит от pygame и от... | factions | 18 | 4 |
| `game/politics/factions/coup.py` | Переворот фракций: вероятность, детерминированный бросок и состояние.  Формула вероятности берёт... | factions | 9 | 4 |
| `game/politics/factions/state.py` | Недовольство фракций, дебаффы и их влияние на состояние партии.  Модуль содержит примесь... | factions | 35 | 3 |
| `game/politics/institutions.py` | Ключевые ведомства Империи: парламент, правительство, суд, прокуратура и Синод.  Содержимое... | politics | 36 | 5 |
| `game/politics/laws/__init__.py` | Имперские законы: каталог, законопроекты и действующие законы.  Публичный фасад пакета: модели и... | laws | 0 | 10 |
| `game/politics/laws/catalog.py` | Законы Империи: строгий разбор JSON, модели и загрузка каталога.  Весь контент экрана «Законы» —... | laws | 45 | 3 |
| `game/politics/laws/consequences.py` | Модель последствий законов: разовые эффекты и сила действия во времени.  Однократные последствия... | laws | 12 | 1 |
| `game/politics/laws/effects.py` | Эффекты действующих законов: правила державы и модификаторы юнитов.  Законопроекты здесь не... | laws | 5 | 1 |
| `game/politics/laws/state.py` | Нормализация и строгая проверка состояния законов для сохранений.  Функции работают со списками... | laws | 16 | 1 |
| `game/politics/projects/__init__.py` | ruff: noqa: F401 | projects | 0 | 11 |
| `game/politics/projects/catalog.py` | Имперские проекты: стройки в провинциях, баффы державы и дебаффы соседей.  Весь каталог проектов... | projects | 20 | 3 |
| `game/politics/projects/inflation.py` | Инфляция золотых цен: прозрачный детерминированный множитель.  Параметры формулы живут в... | projects | 6 | 2 |
| `game/politics/projects/operations.py` | Исполнение проектов: платные стройки, эффекты, статусы и рост.  Выделено из... | projects | 23 | 2 |
| `game/politics/strategy.py` | Оперативно-стратегическое планирование: приказы штаба.  Игрок каждый ход отмечает любые... | politics | 12 | 2 |
| `game/presentation/__init__.py` | - | presentation | 0 | 35 |
| `game/presentation/app.py` | show_story: Показывает слайды и вызывает ``on_complete`` после последнего. | presentation | 38 | 0 |
| `game/presentation/asset_tables.py` | Таблицы ассетов: координаты спрайтов, пути гербов и значки.  Выделено из... | presentation | 0 | 1 |
| `game/presentation/assets.py` | Графические ассеты игры: загрузка, кэш, спрайты и отрисовка.  Ассеты лежат в ``assets/`` в корне... | presentation | 42 | 0 |
| `game/presentation/ui/__init__.py` | Простые UI-примитивы: шрифты, панели, текст, кнопки и поля ввода.  Публичный фасад пакета... | ui | 0 | 0 |
| `game/presentation/ui/drawing.py` | Графические примитивы: шрифты, панели, штриховка и плейсхолдеры.  Выделено из... | ui | 14 | 3 |
| `game/presentation/ui/text.py` | Текстовые примитивы: перенос, обрезка, подбор кегля и отрисовка строк.  Выделено из... | ui | 15 | 2 |
| `game/presentation/ui/widgets.py` | Виджеты интерфейса: кнопка, поле ввода и заголовок секции.  Выделено из... | ui | 16 | 1 |
| `game/screens/__init__.py` | Экраны игры: реализация разложена по тематическим подпакетам.  Старые пути импорта вроде... | misc | 0 | 0 |
| `game/screens/command/__init__.py` | - | command | 0 | 0 |
| `game/screens/command/magic.py` | - | command | 21 | 1 |
| `game/screens/command/military/__init__.py` | ruff: noqa: F401 | game_screens_command_military | 1 | 1 |
| `game/screens/command/military/base.py` | handle_escape: Снимает фокус с поля шага; иначе ESC открывает паузу. | game_screens_command_military | 41 | 4 |
| `game/screens/command/military/draw.py` | - | game_screens_command_military | 17 | 1 |
| `game/screens/command/military/events.py` | - | game_screens_command_military | 7 | 1 |
| `game/screens/command/military/layout.py` | - | game_screens_command_military | 13 | 1 |
| `game/screens/command/strategy.py` | - | command | 19 | 1 |
| `game/screens/command/world.py` | - | command | 34 | 1 |
| `game/screens/core/__init__.py` | - | game_screens_core | 0 | 0 |
| `game/screens/core/base.py` | state: Текущее состояние партии или ``None`` до её старта. | game_screens_core | 13 | 19 |
| `game/screens/core/main_menu.py` | - | game_screens_core | 12 | 1 |
| `game/screens/core/map_screen/__init__.py` | ruff: noqa: F401 | map_screen | 1 | 1 |
| `game/screens/core/map_screen/base.py` | visible_settlements: Населённые пункты, попадающие в текущий уровень LOD. | map_screen | 28 | 3 |
| `game/screens/core/map_screen/map_view.py` | Отрисовка карты провинций: подложка, поселения и военный оверлей.  Выделено из... | map_screen | 9 | 1 |
| `game/screens/core/map_screen/side.py` | Боковая панель, хроника и общая отрисовка экрана провинций.  Выделено из... | map_screen | 4 | 1 |
| `game/screens/core/saves.py` | - | game_screens_core | 16 | 1 |
| `game/screens/narrative/__init__.py` | - | narrative | 0 | 0 |
| `game/screens/narrative/demography.py` | handle_escape: ESC закрывает статистику и возвращает на предыдущий экран. | narrative | 18 | 1 |
| `game/screens/narrative/story.py` | Полноэкранные слайды: пролог и доклады хода.  Экран ничего не знает о сценарии: он получает... | narrative | 19 | 1 |
| `game/screens/politics/__init__.py` | - | game_screens_politics | 0 | 0 |
| `game/screens/politics/council.py` | Экран совета: разговор с FSM-советником по сценариям из JSON. | game_screens_politics | 25 | 1 |
| `game/screens/politics/decisions.py` | - | game_screens_politics | 16 | 1 |
| `game/screens/politics/diplomacy.py` | - | game_screens_politics | 22 | 1 |
| `game/screens/politics/laws/__init__.py` | Экран «Законы»: разделы законопроектов и действующих законов.  Публичный фасад пакета: разметка... | game_screens_politics_laws | 1 | 3 |
| `game/screens/politics/laws/base.py` | База экрана законов: разметка, данные карточек, вкладки и кнопки.  Экран не хранит копий текстов... | game_screens_politics_laws | 22 | 3 |
| `game/screens/politics/laws/draw.py` | - | game_screens_politics_laws | 8 | 1 |
| `game/screens/politics/laws/events.py` | - | game_screens_politics_laws | 8 | 1 |
| `game/screens/politics/nations.py` | - | game_screens_politics | 12 | 1 |
| `game/screens/politics/support/__init__.py` | Экран политики: шкалы поддержки народа и институтов из JSON. | support | 0 | 1 |
| `game/screens/politics/support/screen.py` | Экран политики: шкалы поддержки, фракции, переворот и их данные из JSON.  Экран ничего не хранит... | support | 29 | 3 |
| `game/screens/realm/__init__.py` | - | realm | 0 | 0 |
| `game/screens/realm/army.py` | recruit_quantity: Текущее количество найма в пределах правил JSON. | realm | 38 | 2 |
| `game/screens/realm/court.py` | Панель Верховного Суда: статусы актов и решения суда.  Вынесена из... | realm | 7 | 1 |
| `game/screens/realm/economy.py` | - | realm | 17 | 1 |
| `game/screens/realm/institutions.py` | handle_escape: Снимает фокус с поля шага; иначе ESC открывает паузу. | realm | 40 | 1 |
| `game/screens/realm/projects/__init__.py` | ruff: noqa: F401 | game_screens_realm_projects | 1 | 1 |
| `game/screens/realm/projects/base.py` | recruit_quantity: Текущее количество найма в пределах правил JSON. | game_screens_realm_projects | 43 | 3 |
| `game/screens/realm/projects/draw.py` | Отрисовка экрана проектов: карточки, шапка, полосы прокрутки.  Выделено из... | game_screens_realm_projects | 16 | 1 |
| `game/screens/realm/projects/events.py` | События экрана проектов: клики, прокрутка и обновление кнопок.  Выделено из... | game_screens_realm_projects | 3 | 1 |
| `game/society/__init__.py` | - | society | 0 | 9 |
| `game/society/demography.py` | Примитивная демография Империи: пол, возраст, ум, сила, учёба и спорт.  Публичный фасад пакета... | society | 1 | 3 |
| `game/society/demography_catalog.py` | Примитивная демография Империи: пол, возраст, ум, сила, учёба и спорт.  Все пороги, доли... | society | 15 | 3 |
| `game/society/demography_core.py` | Состояние демографии и демографические расчёты Империи.  Выделено из... | society | 39 | 2 |
| `game/society/demography_profile.py` | Контекст, сводка и половозрастной профиль демографии Империи.  Выделено из... | society | 17 | 1 |
| `game/world/__init__.py` | - | world | 0 | 14 |
| `game/world/mapdata.py` | Геометрия карты Европы 1923 года в духе вселенной Youjo Senki.  Очертания держав, береговые... | world | 7 | 8 |
| `game/world/nations.py` | Справочник держав мира: правители, описания и черты ИИ.  Данные загружаются из... | world | 13 | 27 |
| `game/world/rules.py` | Базовые правила мира: календарь, налоги, развитие, мана и доклады.  Значения загружаются из... | world | 7 | 3 |
| `game/world/settlements.py` | Населённые пункты карты: центры провинций и малые города/деревни.  Дополнительные поселения... | world | 4 | 5 |
| `main.py` | main: Запускает приложение и корректно обрабатывает Ctrl+C. | misc | 1 | 0 |
| `tests/conftest.py` | Общие фикстуры тестов: изолированные данные, headless pygame, помощники. | tests | 10 | 0 |
| `tests/test_ai.py` | - | tests | 11 | 0 |
| `tests/test_app_flow.py` | - | tests | 32 | 0 |
| `tests/test_army_screen.py` | - | tests | 9 | 0 |
| `tests/test_assets.py` | Новые значки из ``assets/icons``: загрузка, кэш и фоллбек. | tests | 11 | 0 |
| `tests/test_config_integration.py` | - | tests | 9 | 0 |
| `tests/test_content.py` | - | tests | 19 | 0 |
| `tests/test_data_driven.py` | Сквозные проверки: новый контент добавляется только правкой JSON. | tests | 5 | 0 |
| `tests/test_decisions.py` | - | tests | 12 | 0 |
| `tests/test_demography.py` | - | tests | 25 | 0 |
| `tests/test_diplomacy.py` | - | tests | 8 | 0 |
| `tests/test_fsm.py` | FSM-советник: сценарии из JSON, переходы, условия и контекст державы. | tests | 9 | 0 |
| `tests/test_inflation.py` | _completed_state: Партия с ``count`` завершёнными дружественными проектами (0.01 каждый). | tests | 10 | 0 |
| `tests/test_institutions.py` | Ключевые ведомства Империи: JSON-справочник, вкладки и прокрутка. | tests | 15 | 0 |
| `tests/test_laws.py` | - | tests | 21 | 0 |
| `tests/test_magic.py` | - | tests | 11 | 0 |
| `tests/test_map_audit.py` | - | tests | 6 | 0 |
| `tests/test_map_features.py` | - | tests | 17 | 0 |
| `tests/test_military.py` | Военная система: округа, конструктор 13 типов, академии, RPS и бои. | tests | 28 | 0 |
| `tests/test_ministries.py` | - | tests | 16 | 0 |
| `tests/test_nations.py` | - | tests | 13 | 0 |
| `tests/test_package_layout.py` | Структура пакетов ``game`` и совместимость старых путей импорта. | tests | 4 | 0 |
| `tests/test_paid_content.py` | - | tests | 12 | 0 |
| `tests/test_politics.py` | Политические действия и каталог политики: JSON, режимы, суд и контекст. | tests | 33 | 0 |
| `tests/test_politics_coup.py` | - | tests | 18 | 0 |
| `tests/test_politics_court.py` | Верховный Суд: правила из JSON, детерминизм, сроки и отмена указов. | tests | 14 | 0 |
| `tests/test_politics_discontent.py` | - | tests | 22 | 0 |
| `tests/test_politics_enactment.py` | - | tests | 17 | 0 |
| `tests/test_politics_factions.py` | Фракции, недовольство и переворот: JSON-схема и проверка каталога. | tests | 7 | 0 |
| `tests/test_politics_overview_ui.py` | - | tests | 18 | 0 |
| `tests/test_politics_support.py` | Шкалы поддержки политики: старт из JSON, границы, сохранение и миграция. | tests | 17 | 0 |
| `tests/test_politics_support_ui.py` | Экран политики: шкалы поддержки народа и институтов из JSON. | tests | 12 | 0 |
| `tests/test_politics_ui.py` | - | tests | 11 | 0 |
| `tests/test_projects.py` | - | tests | 11 | 0 |
| `tests/test_projects_recruit_quantity.py` | - | tests | 10 | 0 |
| `tests/test_saves.py` | - | tests | 20 | 0 |
| `tests/test_state.py` | - | tests | 26 | 0 |
| `tests/test_story.py` | - | tests | 16 | 0 |
| `tests/test_strategy.py` | - | tests | 11 | 0 |
| `tests/test_text_fit.py` | - | tests | 17 | 0 |
| `tests/test_ui_buttons.py` | - | tests | 10 | 0 |
| `tests/test_validation.py` | - | tests | 9 | 0 |
