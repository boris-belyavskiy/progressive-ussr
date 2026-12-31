# Карта файлов: что править, что сгенерировано, что перекрыто

Часть справки по коду: ядро — `_dev/README.md`. Новое правило — одна строка с датой в конец этого файла; что можно ловить скриптом — проверкой в `validate.py`, а не только строкой.

Править:

| Файл | Что в нём |
|---|---|
| `_dev/src/PUSSR_focuses.txt`, `PUSSR_focuses_<направление>.txt` | фокусы: первая политическая ветка с корнем и по файлу на каждое новое направление; затем `build.py` |
| `_dev/src/PUSSR_zones.py` | зоны поддержки и макрорегионы террора; затем `build.py` |
| `_dev/src/PUSSR_identity.py` | герой: алфавит, раскладки клавиатуры, окна образа и псевдонима; затем `build.py` |
| `_dev/src/PUSSR_loc.py`, `PUSSR_loc_<направление>.py` | все тексты, русский и английский рядом; затем `make_loc.py` |
| `common/decisions/PUSSR_decisions.txt` | штаб, НКВД, изгнание, убийство Сталина, выборы, инспекции, академии, решения героя |
| `common/scripted_effects/PUSSR_scripted_effects.txt`, `common/scripted_triggers/PUSSR_scripted_triggers.txt` | механики, в том числе клавиатура и образ героя |
| `events/PUSSR_events.txt`, `common/on_actions/PUSSR_on_actions.txt`, `common/scripted_localisation/PUSSR_scripted_loc.txt` | события, обработчики, динамические тексты |
| `common/ideas/PUSSR_ideas.txt` | ступени «Родины революции» |
| `common/characters/PUSSR_characters.txt`, `common/country_leader/PUSSR_traits.txt`, `common/map_modes/PUSSR_map_modes.txt` | персонаж героя, черты, режим карты |
| `PUSSR_social_*.txt` в папках `common`: dynamic_modifiers, scripted_effects, scripted_triggers, country_leader, occupation_laws, opinion_modifiers ; `common/decisions/PUSSR_social_decisions.txt` (кампании Политбюро в ванильной категории агитпропа), `common/peace_conference/cost_modifiers/PUSSR_social_peace.txt`, `interface/PUSSR_social.gfx` и `gfx/interface/propaganda/PUSSR_propaganda_strip*.dds` (`make_icons.py`) | социальное направление: «Советская солидарность», профсоюзы, гарнизон, мнение держав |
| `common/frontend/backgrounds/base_backgrounds.txt`, `interface/PUSSR_backgrounds.gfx`, `interface/frontendmainviewbg*.gfx` (сгенерированы `build.py`; список `LOADING_SCREENS` в `_dev/src/PUSSR_art.py`), `gfx/loadingscreens/load_PUSSR_*.dds` (`make_icons.py`) | только свои загрузочные заставки и фоны главного меню (G-167, G-409…G-423): наш список стоит на месте ванильного, поэтому ванильных картин игра не предлагает |
| `_dev/src/PUSSR_loc_tips.py`, `localisation/<язык>/loading_tips_l_<язык>.yml` (пишет `make_loc.py`) | только свои цитаты экрана загрузки: файл стоит на месте ванильного |
| `PUSSR_economy_*.txt` в папках `common`: ideas, dynamic_modifiers, scripted_effects, scripted_triggers, scripted_localisation, on_actions, decisions (решение «Пригласить в группу совместных исследований» в ванильной категории академий; 09.12.2026) | экономическое направление: закон «Социалистическая экономика», «План социалистического развития», развитие регионов; регионы, в которых фокусы строят, выбираются заранее, и подсказки называют их |
| `PUSSR_science_*.txt` в папках `common`: special_projects (specialization, projects), buildings, technologies, state_category, scientist_traits, characters, scripted_effects, scripted_triggers, dynamic_modifiers, ideas, on_actions; `events/PUSSR_science_events.txt`; `interface/PUSSR_science.gfx`, `gfx/entities/PUSSR_science_buildings.asset` | наука «Социо-экономическое развитие»: область, комплекс и четыре здания, шесть проектов с сюжетными этапами (07.12.2026: пять циклов, этапы — награды в самих проектах, финалы — события pussr.3x3, временные духи), учёные, ежедневный пересчёт |
| `PUSSR_defence_*.txt` в папках `common`: dynamic_modifiers, scripted_effects, ideas, scripted_localisation; `_dev/src/PUSSR_focuses_defence.txt`, `PUSSR_loc_defence.py`, `interface/PUSSR_defence.gfx` | оборонпром (06.12.2026): наш дух «Оборонная промышленность» вместо ванильного (копия на тех же переменных `SOV_defense_industry_*` и свои строки `PUSSR_di_*`), скрытые духи с бонусами техники, фокусы 41–51 и 71; в именах файлов `defence`, не `defense` |
| `PUSSR_army_*.txt` в папках `common` (файл событий армии в `events` заведут вместе с первым событием, этап 3); `_dev/src/PUSSR_focuses_army.txt`, `PUSSR_loc_army.py` | армия (06.12.2026): наш дух «Красная Армия» вместо ванильного (копия на переменных `SOV_the_red_army_*` и свои строки `PUSSR_ra_*`), фокусы 42 «Амнистия» и 57–70, решения об учениях |
| `PUSSR_air_*.txt` в папках `common` (dynamic_modifiers, scripted_effects, scripted_triggers, ideas, decisions и decisions/categories); `_dev/src/PUSSR_focuses_air.txt`, `PUSSR_loc_air.py` | ВВС (06.12.2026): наш дух «Советские ВВС» вместо четырёх ванильных вариантов (копия на переменных `SOV_soviet_airforce_*`, скрытая идея −10% на самолёты), фокусы 73 и 75–87, решение «Диверсифицировать ВВС» |
| `PUSSR_navy_*.txt` в папках `common` (те же, что у ВВС, и scripted_localisation); `_dev/src/PUSSR_focuses_navy.txt`, `PUSSR_loc_navy.py` | флот (06.12.2026): один наш дух «Красный флот» вместо десяти ванильных вариантов (копия на переменных `SOV_red_fleet_*` и `PUSSR_rf_mastery`), фокусы 74 и 88–106, решение «Диверсифицировать флот». Файл фокусов флота собран скриптом из ванильного `soviet.txt` (награды дословно) |
| `PUSSR_diplomacy_*.txt` в папках `common` (dynamic_modifiers, scripted_effects, scripted_triggers, scripted_localisation, opinion_modifiers, on_actions; `common/peace_conference/cost_modifiers/PUSSR_diplomacy_peace.txt`), `events/PUSSR_diplomacy_events.txt`; `common/operations/`, `common/operation_phases/` и картинки операций `interface/PUSSR_diplomacy.gfx` (24.12.2026); `_dev/src/PUSSR_focuses_diplomacy.txt`, `PUSSR_loc_diplomacy.py` | дипломатия (07.12.2026, этап 1): фокусы 107–123 (107, 108, 109, 113 — ванильные награды дословно), дух «Коминтерн» на переменных `PUSSR_ci_*`, мнение коммунистов +25, событие Монголии pussr.800, закон марионеток следует закону СССР; Молотов и Литвинов от 112 (`patch_characters`). Вкладка «Коминтерн» и решения по странам — этапы 2–4 |
| `_dev/src/PUSSR_diplomacy.py`, `PUSSR_decisions_diplomacy.txt` | блоки слотов вкладки «Коминтерн» (09.12.2026): таблица слотов, шаблон решений открытого и тайного влияния, генераторы решений, блоков и окон; затем `make_loc.py` и `build.py` |
| `_dev/src/PUSSR_start.py`, `PUSSR_loc_start.py`, `PUSSR_start_*.txt` в папках `common` | старт игры (13.12.2026): экраны выбора страны 1936 и 1939 годов (три фокуса СССР; на экране 1939 ещё три идеи, две из них — «фальшивые» в `common/ideas/PUSSR_start_ideas.txt`) и сценарий 1939 года — состояние мира и СССР из сохранения автора, записанное списками; из списков `build.py` собирает `common/scripted_effects/PUSSR_start_generated_effects.txt`, вызывает его `common/on_actions/PUSSR_start_on_actions.txt` (то, что видно в первом кадре, ставит история СССР: последний блок `1939.1.1` зовёт `PUSSR_start_1939_history_effect`, 14.12.2026); строка «Правительство» экрана выбора страны берётся из правящей партии истории и в 1939 остаётся «Тоталитарный режим» (см. `start.md`). Часть данных — «GENERATED DATA» в конце файла — пересчитывается одноразовым скриптом из сохранения, руками её не править |
| `_dev/build.py` | генераторы; читать по функциям (`patch_…`, `gen_…`), не целиком |

Генерируются — руками не править, в первой строке у них стоит GENERATED:

- Перекрытые ванильные файлы (игра умеет перекрывать только файл целиком): `common/national_focus/soviet.txt`
  (ваниль; скрыта ветка «Сокрушены, но не побеждены», на её месте корень нашего пути; ветки вне двух политических
  путей вынесены в общие фокусы), `common/national_focus/spain.txt` (пропуск «Подорвать советское влияние» и
  «Войны за независимость» у Испании, принявшей наше приглашение, `SOU` → `SOV` в двух фокусах хвоста и повод к войне
  ПОУМ не против нашего СССР; `patch_spain_focus`, 21.12.2026 и 24.12.2026), `common/national_focus/norway.txt`,
  `common/national_focus/poland.txt` и `common/scripted_localisation/AAT_Norway_scripted_loc.txt` (где ваниль узнаёт
  «СССР не Сталина» по взятому фокусу оппозиции, смотрит и наш флаг `PUSSR_stalin_removed_flag`; `anti_stalinist`,
  24.12.2026), `common/on_actions/13_goe_on_actions.txt` (свободная коммунистическая Индия не получает «Раздел Индии»; `patch_goe_on_actions`, 30.12.2026), `events/LAR_Spain.txt` (событие `lar_spain.83` о захвате испанских регионов не
  смотрит на Испанию, принявшую наше приглашение; `patch_spain_events`), `events/LAR_occupation.txt` (восстание, которое мы поддержали, приводит к власти коммунистов, в том числе вместо правительства в изгнании; `patch_lar_occupation`, 24.12.2026), `common/scripted_effects/SOV_scripted_effects.txt`
  (по одной строке-«крючку» в восьми эффектах: четыре — поддержка оппозиций, четыре — проверки Сталина), `history/countries/SOV - Soviet union.txt` (герой нанят
  с начала игры и защищён от случайных чисток; ванильный вызов паранойи на 90–100-й день заменён нашим `pussr.31`), `common/characters/SOV.txt` (фокус 12 снимает ванильные условия найма
  у 15 противников Сталина; «План социалистического развития» открывает Кагановича),
  `common/ideas/_economic.txt` (наш закон «Социалистическая экономика» открывает торговые законы «Ограниченный экспорт» и «Закрытая
  экономика»; `patch_trade_laws`, 14.12.2026), `interface/countryconstructionsview.gui` (подписи групп зданий по центру плашек), `common/decisions/SOV.txt`,
  `common/decisions/categories/SOV_decision_categories.txt` и
  `common/scripted_localisation/NSB_soviet_scripted_loc.txt` (наши социальные фокусы открывают окно агитпропа,
  его кампании и кампании комсомола, наши «Нацакадемии» — решения академий; на нашем пути кампании агитпропа с невыполненными условиями не показаны; подсказки закрытых ячеек называют наши
  фокусы, а подсказки пятилетки — наш план), `common/ideas/SOV.txt` («Реорганизовать Госплан» открывает
  Госпроектстрой, наш фокус о железных дорогах — «Советские железные дороги»), `interface/nationalfocusview.gui`
  (описание фокуса выше и с прокруткой), `common/technologies/industry.txt` (технологии вкладки «Промышленность» дают
  прорыв нашей области; вкладка «Электроника» с 18.12.2026 ванильная), `interface/countrystateview.gfx` (полоса значков зданий с пятью нашими кадрами 32–36),
  `events/NSB_Soviet.txt` (одна строка: картинка события о начале паранойи Сталина на нашем пути),
  `common/scripted_triggers/diplomacy_scripted_triggers.txt` (фокус 123 разрешает отпускать советские республики; `patch_diplomacy_triggers`, 28.12.2026),
  `common/military_industrial_organization/organizations/SOV_organization.txt` (наша черта ГАЗа; `patch_sov_mio`, 23.12.2026),
  `common/characters/POL.txt` (Гомулка носит нашу копию черты с приростом автономии −0,5 из
  `common/country_leader/PUSSR_diplomacy_traits.txt`; `patch_characters_pol`, 23.12.2026),
  `common/bookmarks/the_gathering_storm.txt` (три фокуса СССР на экране выбора страны 1936 года; 11.12.2026),
  `common/bookmarks/blitzkrieg.txt` (экран 1939 года: три идеи и три фокуса СССР; 13.12.2026),
  `history/countries/SPR - Spain.txt` (в сценарии 1939 года гражданскую войну выигрывает республика; 13.12.2026),
  `history/countries/EST - Estonia.txt`, `LAT - Latvia.txt`, `LIT - Lithuania.txt` (в конец файла — блок `1939.1.1` с популярностями партий сохранения: на экране выбора страны
  видна поддержка коммунистов; `patch_history_baltic`, 14.12.2026),
  `common/scripted_effects/PUSSR_start_generated_effects.txt` (из `PUSSR_start.py`),
- `common/scripted_effects/PUSSR_inspection_generated_effects.txt` (случайные чистки инспекций без имён в подсказке; копия ванильных `SOV_pick_regular_purge_*`, 26.12.2026)
  `common/scripted_effects/PUSSR_social_generated_effects.txt` (скидка кампании регионов; цены читаются из ванильного `common/decisions/SOV.txt`, 18.12.2026),
  `interface/menubar.gfx` (один спрайт: звезда вместо кубка достижений на верхней панели в партии; 11.12.2026),
  `localisation/russian/replace/PUSSR_vanilla_fixes_l_russian.yml` (не файл целиком, а пять русских надписей самой
  игры: «Центральная Азия» вместо «Средней» — правило Бориса от 10.12.2026, проверяет `validate.py`). Наука меняет и
  `history/countries/SOV - Soviet union.txt` (технология комплекса, найм Лебедева) и `common/characters/SOV.txt`
  (Иоффе).
- Из `PUSSR_focuses*.txt`: `common/national_focus/PUSSR_focus_tree.txt` — наше древо: корень (общий фокус обоих
  древ, при взятии грузит это древо), наши ветки и ванильные ветки, скрытые, чтобы взятые раньше остались
  выполненными; окно непрерывных фокусов слева вверху.
- Из `PUSSR_zones.py`: `common/scripted_triggers/PUSSR_generated_triggers.txt`,
  `common/scripted_effects/PUSSR_generated_effects.txt`, `common/scripted_localisation/PUSSR_generated_scripted_loc.txt`,
  `common/decisions/PUSSR_generated_decisions.txt` — вербовка по зонам, террор по макрорегионам, метки на карте,
  строка «Территория оппозиции», копии девяти ванильных миссий «Сталин проводит свой фокус».
- Из `PUSSR_identity.py`: `interface/PUSSR_identity.gui` (семь окон: образ, `PUSSR_name_window`, `PUSSR_name_window_ext` для немецкого (число раскладки 3), `_es` для испанского (5), `_pt` для португальского (7), `_fr` для французского (4), `_pl` для польского (6)),
  `common/scripted_guis/PUSSR_identity_scripted_gui.txt` (шесть скриптовых окон имени, 14.12.2026 и 15.12.2026),
  `common/scripted_localisation/PUSSR_generated_name_loc.txt`, `interface/PUSSR_portraits.gfx`,
  `interface/PUSSR_goals.gfx`, `interface/PUSSR_decisions.gfx`, `interface/PUSSR_identity.gfx`.
- Для каждого начатого языка (`translate.py start`, 14.12.2026): `localisation/<язык>/PUSSR_l_<язык>.yml` (`make_loc.py`) и
  `localisation/<язык>/replace/PUSSR_vanilla_fixes_l_<язык>.yml` (`build.py`: две подмены описаний экрана 1939 года,
  `SOV_BLITZKRIEG_DESC` и `SPAIN_BLITZKRIEG_DESC`; перевод или английский текст).
- Из `PUSSR_state_names.py` (30.12.2026): `common/scripted_effects/PUSSR_diplomacy_state_names_generated_effects.txt`, `common/scripted_guis/PUSSR_diplomacy_search_generated_scripted_gui.txt`, `common/scripted_localisation/PUSSR_diplomacy_search_generated_loc.txt`, `interface/PUSSR_diplomacy_search_generated.gui` — алфавит регионов и клавиатура поиска.
- Из `PUSSR_diplomacy.py` и `PUSSR_decisions_diplomacy.txt` (блоки слотов вкладки «Коминтерн», 09.12.2026):
  `common/decisions/PUSSR_diplomacy_generated_decisions.txt`, `common/decisions/categories/PUSSR_diplomacy_generated_decision_categories.txt`,
  `common/scripted_guis/PUSSR_diplomacy_generated_scripted_gui.txt`, `interface/PUSSR_diplomacy_generated.gui`,
  `common/scripted_effects/PUSSR_diplomacy_generated_effects.txt` (списки и флаги значков народов, 18.12.2026).
  `common/scripted_effects/PUSSR_diplomacy_score_generated_effects.txt` (подсчёт счёта стран), `common/synchronized_dynamic_tokens/PUSSR_tokens.txt` (имена, читаемые переменной, для сетевой игры) и `common/opinion_modifiers/PUSSR_diplomacy_generated_opinion_modifiers.txt` (мнение +1…+50) —
  манифест «Коммунистическая гегемония» (28.12.2026).
- Из `PUSSR_loc*.py`: оба файла `PUSSR_l_russian.yml` и `PUSSR_l_english.yml` в `localisation`.

Большие файлы целиком не читать: перекрытые ванильные (до 480 КБ), `PUSSR_generated_name_loc.txt` (330 КБ),
журналы прогонов (десятки МБ). Искать в них поиском по слову и читать нужный кусок.

Нетронутые копии ванильных файлов по версиям игры `build.py` складывает в `_dev/vanilla` (в репозиторий не идут).
- `common/scripted_effects/PUSSR_diplomacy_news_effects.txt` — когда приходят атмосферные новости и сообщения (30.12.2026).
