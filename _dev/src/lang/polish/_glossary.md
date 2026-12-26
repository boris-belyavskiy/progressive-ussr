# Словарь перевода: polish

Слова мода, которые везде переводятся одинаково. Читать перед каждой порцией, дополнять после неё.
Слова самой игры сюда не выписывать: их показывает команда `translate.py vanilla` (ниже выписаны только те, что мод
употребляет по-своему или где легко ошибиться). Составлен 15.12.2026 по проходу коротких названий (839 строк приняты
через `put`) и по ванильной польской игре; решения Бориса для польского — в конце.

## Стиль

Как в ванильной польской игре. К игроку в подсказках и кнопках — на «ты» («Kliknij…», «Czy na pewno chcesz…?»); в текстах
от лица страны — «my» («Musimy…»). Названия решений и фокусов — чаще отглагольным существительным («Utworzenie…»,
«Zaproszenie…», «Wsparcie…»), кнопки — повелительным («Wybierz», «Zmień»). Заглавная только у первого слова названия и
имён собственных. Кавычки прямые "…" (не „…“ и не «…»). Тире – с пробелами, знак «–» (не «—»). Десятичная запятая
(`§G0,3§!`), знак % без пробела. Подсказки эффектов короткие («Odblokowuje decyzję §Y"…"§!», «Podjęcie tej decyzji
kosztuje …», «… zostaje doradcą»). Куски скрипта (`[...]`, `$...$`, `£...`, `§Y…§!`) — как в исходнике, без изменений.

## Подстановки стран и склонение (обязательно)

Подстановка даёт название только в именительном падеже, а прилагательное страны в польской игре — сокращение («niem.»,
«radziec.»). Своих форм стран у польской игры нет, поэтому склонение обходим словами:

- `[X.GetNameDef]`, `[X.GetName]` — подлежащим в настоящем или будущем времени («[X.GetNameDef] naciska»), после
  двоеточия, в скобках, или после родового слова: «państwo / w państwie / z państwem / kraju [X.GetNameDef]». Ни в коем
  случае не после предлога без родового слова («w [X.GetNameDef]» нельзя).
- Регион: «region / w regionie §Y[S.GetName]§!», город — «miasto [S.GetName]», или после двоеточия.
- `[X.GetAdjective]` — только после существительного: «władze [X.GetAdjective]», «lud kraju [X.GetAdjective]»; тогда
  глагол согласуется с существительным.
- Глагол согласуется с «władze», «rząd», «państwo», а не с названием страны (род и число у стран разные).

## Герой без пола (обязательно)

Польский глагол прошедшего времени и прилагательное-сказуемое выдают пол. О герое и об игроке **не писать**:
прошедшее время ед. ч. (zrobił/zrobiła, wybrałeś/wybrałaś), сослагательное (zrobiłby, chciałbyś), будущее с причастием
(będzie robił), прилагательные-сказуемые (gotowy/gotowa, sam/sama). Вместо них: настоящее время, совершенное будущее
(«obali», «zbuduje»), «będzie + инфинитив», безличные формы на -no/-to («Obalono», «Zbudowano»), повелительное
(«Wybierz»), «my». Имя героя — только подстановкой `[SOV.PUSSR_GetHeroName]` / `[SOV.PUSSR_GetHeroSurname]` и только в
именительном падеже (подлежащим, после двоеточия, «pseudonim: …»), не после предлога. Прозвище — «Podróżnik» (мужской род
как обобщающий); согласование с самим прозвищем в мужском роде допустимо, но прошедшего времени и там избегать.

## Числа

После подстановки — форма «5+» («[?x] dni») или «Dni: [?x]». После числа, написанного в тексте, — правильная форма
(1 dzień / 2–4 dni / 5+ dni; punkt / punkty / punktów). Разделитель тысяч — пробел («1 000»), как в русском.

## Слова мода

| По-русски | Перевод | Откуда или почему так |
|---|---|---|
| Путешественник | Podróżnik | Борис 15.12.2026 |
| Путешественник во времени | Podróżnik w czasie | наш |
| герой (в подсказках) | postać, główna postać | нейтрально по роду; «bohater» о нашем герое не писать |
| Герой Советского Союза | Bohater Związku Radzieckiego | ваниль |
| псевдоним | pseudonim | наш |
| образ (героя) | wygląd | наш |
| мужественный / женственный / искусственный | męski / kobiecy / sztuczny | наш |
| СССР / Советский Союз | ZSRR / Związek Radziecki | ваниль |
| советский | radziecki | ваниль |
| Коминтерн | Komintern | ваниль |
| СЭВ / Совет экономической взаимопомощи | RWPG / Rada Wzajemnej Pomocy Gospodarczej | ваниль |
| Интернационал | Międzynarodówka | наш |
| Международные бригады | Brygady Międzynarodowe | ваниль |
| Политбюро | Politbiuro | ваниль |
| Верховный Совет | Rada Najwyższa | ваниль |
| Совет (орган) / Советам | Rada, мн. Rady («Cała władza w ręce Rad!») | ваниль |
| Совнарком | Rada Komisarzy Ludowych | ваниль |
| Госплан | Gospłan | наш |
| НКВД | NKWD | ваниль; не склоняется («szef NKWD») |
| партия (ВКП(б)) | partia; с заглавной — только там, где она в русском тексте | как в русском образце |
| Главк / Главное управление | Zarząd Główny | наш |
| Главнефть | Gławnieft | наш |
| наркомат / нарком | komisariat ludowy / komisarz ludowy | ваниль |
| оппозиция | opozycja | ваниль |
| штаб оппозиции | sztab opozycji | наш |
| Секретарь по политической работе | Sekretarz ds. pracy politycznej | наш |
| Генеральный секретарь | sekretarz generalny | ваниль |
| глава государства | głowa państwa | наш |
| глава НКВД | szef NKWD | ваниль |
| Московский процесс | proces moskiewski («Pierwszy / Drugi / Trzeci proces moskiewski») | ваниль |
| Десталинизация | Destalinizacja | ваниль |
| культ личности | kult jednostki | ваниль |
| Политическая паранойя | Paranoja polityczna | ваниль |
| гражданская война | wojna domowa | ваниль |
| Сталинская конституция | Konstytucja stalinowska | ваниль |
| зиновьевцы / бухаринцы / троцкисты / сталинисты | zinowiewowcy / bucharinowcy / trockiści / staliniści | наш / ваниль |
| левые / правые (в партии) | lewica / prawica | наш |
| Сталин, Троцкий, Бухарин, Томский | Stalin, Trocki, Bucharin, Tomski | ваниль |
| Берия, Ягода, Ежов, Молотов, Ворошилов | Beria, Jagoda, Jeżow, Mołotow, Woroszyłow | ваниль |
| Жуков, Рокоссовский, Зиновьев, Каменев | Żukow, Rokossowski, Zinowiew, Kamieniew | ваниль |
| Смирнов, Вознесенский | Smirnow, Wozniesienski | наш |
| персонажи мода (карточки) | польская транскрипция: Nikołaj Barykow, Aleksiej Kryłow, Siergiej Lebiediew, Julia Kłubkowa | как французская транскрипция во французском |
| пресет героя | Alla Pervomayskaya (английская латиница, как набирает клавиатура) | Д-362 |
| Украина / Беларусь / Великороссия | Ukraina / Białoruś / Wielkoruś | наш |
| Север / Поволжье / Кавказ / Урал / Сибирь / Степь / Дальний Восток | Północ / Powołże / Kaukaz / Ural / Syberia / Step / Daleki Wschód | наш / ваниль |
| Центральная Азия | Azja Środkowa | наш |
| регион (штат на карте) | region | ваниль |
| макрорегион | makroregion | наш |
| завербовать регион / вербовка | pozyskać region / pozyskiwanie (вербовка как дело — werbunek) | наш |
| выкуп региона | wykup regionu | наш |
| национальный регион (core) | region narodowy | ваниль |
| претензии | roszczenia | ваниль |
| подчинение / сопротивление | posłuszeństwo / ruch oporu | ваниль |
| марионетка | państwo marionetkowe | ваниль |
| очки командования | siła dowodzenia | ваниль |
| политическая власть | siła polityczna | ваниль |
| опыт армии / флота / авиации | doświadczenie armii / marynarki / lotnictwa | ваниль |
| армия / флот / ВВС | armia / marynarka wojenna / lotnictwo (siły powietrzne) | ваниль |
| Красная армия | Armia Czerwona | ваниль |
| открытое влияние / тайное влияние | otwarty wpływ / tajny wpływ | наш |
| ревизия безопасности | rewizja bezpieczeństwa | наш |
| слот (влияния, советников) | miejsce («Miejsca dla agentów») | ваниль |
| оперативник | agent | ваниль |
| народ (окно Коминтерна) | naród; «лидеры народа» — przywódcy ludu | наш |
| советизировать | sowietyzować («Sowietyzacja gospodarki») | наш |
| фокус (в тексте) | cel (narodowy) | ваниль |
| национальный дух / скрытый дух | duch narodowy / ukryty duch | ваниль / наш |
| решение | decyzja | ваниль |
| «Открывает решение X» | Odblokowuje decyzję §Y"X"§! | ваниль |
| «Стоимость принятия решения» | Podjęcie tej decyzji kosztuje … | ваниль |
| «Изменит X на:» | §Y…§! zmieni się: | наш |
| нанят советником | zostaje doradcą | наш |
| ячейка строительства | miejsce na budynki (строки эффектов «Dodaj miejsca budowlane:» — дословно из игры) | ваниль |
| бронебойность / прорыв (в бою) | przebicie pancerza / przełamanie | ваниль |
| прогресс прорыва (в науке) | postęp przełomu | ваниль |
| взаимодействие родов войск | wojska połączone | ваниль |
| доктрины (Маневренная война / Превосходство огневой мощи / Массированный штурм / Большой план операции) | Wojna mobilna / Przewaga ogniowa / Zmasowany atak / Plan wielkiej bitwy | ваниль |
| учения по … методике | manewry metodą brytyjską (amerykańską, niemiecką, japońską) | наш |
| военная игра | gra wojenna | ваниль |
| колхозы / совхозы | kołchozy / sowchozy | наш |
| профсоюзы | związki zawodowe | ваниль |
| Равенство полов | Równość płci | наш |
| Свобода совести / печати | Wolność sumienia / prasy | ваниль |
| сверхтяжёлый танк | czołg superciężki | ваниль |
| авианосец / корабли охранения | lotniskowiec / okręty eskorty | ваниль |
| Тихоокеанский флот | Flota Pacyfiku | наш |
| Парк научно-технической кооперации / технопарк | Park współpracy naukowo-technicznej (коротко «park») / technopark | наш |
| Вычислительный центр | Centrum obliczeniowe | наш |
| Кластер здравоохранения | Klaster zdrowia | наш |
| Комплекс городской инфраструктуры | Kompleks infrastruktury miejskiej | наш |
| Комплекс социально-экономического развития | Kompleks rozwoju społeczno-gospodarczego | наш |
| экспериментальный комплекс | ośrodek doświadczalny | наш |
| опытная установка / стенд / змеевик | instalacja doświadczalna / stanowisko (doświadczalne) / wężownica | наш |
| ТЭЦ / энергоблок / котельная | elektrociepłownia / blok energetyczny / kotłownia | наш |
| исполком / горсовет | komitet wykonawczy / rada miejska | наш |
| бригада (в событиях проектов) | brygada | наш |
| медпункт / поликлиника / ясли | punkt medyczny / przychodnia / żłobek | наш |
| диспетчерская / диспетчер | dyspozytornia / dyspozytor | наш |
| квартал / посёлок / окраина | kwartał / osiedle / przedmieście | наш |
| колода (перфокарт) / перфокарты | talia / karty perforowane | наш |
| транслятор (ЭВМ) | translator | наш |
| Родина | Ojczyzna | наш |
| пятилетка | plan pięcioletni | ваниль |
| Транссиб | Kolej Transsyberyjska | наш |
| города | Murmańsk, Wołchow, Chabarowsk, Brack, Tannu-Tuwa, Buriacja, Ułan Bator, Krasnojarsk, Irkuck, Czyta, Birobidżan, Taszkient, Ałma-Ata, Omsk, Semipałatyńsk, Aszchabad, Onega, Tomsk | ваниль |

## Дополнено после перевода порций (15.12.2026; слова из отчётов переводчиков)

| По-русски | Перевод | Откуда или почему так |
|---|---|---|
| партийное просвещение / аттестация | oświata partyjna / atestacja | наш |
| обком | komitet obwodowy | наш |
| народная поддержка | poparcie ludu | наш |
| счётная комиссия | komisja skrutacyjna | наш |
| гражданский рейтинг | ranking obywatelski | как в названии фокуса |
| подвергнуть чистке | objąć czystką | наш |
| освоение доктрины / прирост освоения | biegłość w doktrynie / wzrost biegłości | ваниль |
| главная / второстепенная доктрина | wielka doktryna / doktryna dodatkowa | ваниль |
| скорость пополнения | szansa wsparcia | ваниль (так в польской игре) |
| узел снабжения | punkt zaopatrzenia | ваниль |
| Наркомат обороны | Komisariat Ludowy Obrony | ваниль |
| «Красные» / «Синие» (манёвры) | "Czerwoni" / "Niebiescy" | наш |
| разбор (учений) | omówienie | наш |
| Приморье / Приамурье / Албазино / Кызыл | Kraj Nadmorski / Przyamurze / Ałbazino / Kyzył | наш |
| созыв / комитеты Верховного Совета | kadencja / komisje Rady Najwyższej | наш |
| народное хозяйство / хозрасчет | gospodarka narodowa / rozrachunek gospodarczy | наш |
| лот (аукцион) | pakiet | наш |
| вместимость палубы | pojemność pokładu | ваниль |
| ассоциированный член | członek stowarzyszony | наш |
| пакт о ненападении / проход войск / цель войны | pakt o nieagresji / prawo przemarszu / cel wojenny | ваниль / наш |
| вкладка решений | zakładka decyzji | наш |
| скорость исследований / темпы исследований | Szybkość rozwoju | ваниль (так игра называет модификатор) |
| Академии наук СССР | Radziecka Akademia Nauk | ваниль |
| палата Профессионалов / Совет Веры | Izba Profesjonalistów / Rada Wiary | наш |
| приёмка / заключение комиссии / порядок допуска | odbiór / orzeczenie / tryb dopuszczenia | наш |
| методичка / руководство к программе / перфоратор / цех | poradnik / podręcznik / dziurkarka / wydział | наш |
| участковый / врачебный участок | lekarz rejonowy / obwód lekarski | наш |
| район (здравоохранение / город) | rejon / dzielnica | наш |
| эксп. комплекс морской / наземной войны | ośrodek inżynierii morskiej / ośrodek doświadczalny wojsk lądowych | ваниль |
| топливное хранилище | zbiornik paliwowy | ваниль |
| заявка на машинное время (ЭВМ) | zlecenie | наш |
| паропровод / пилотный запуск / прогон / сверхкритические параметры | rurociąg parowy / rozruch pilotażowy / przebieg / parametry nadkrytyczne | наш |
| субъекты (зависимые страны) | poddani | ваниль |

## Решения Бориса для польского (15.12.2026, Д-388, Д-389)

Прозвище героя — «Podróżnik» (мужской род как обобщающий), полностью «Podróżnik w czasie». Названия, обращение и кавычки —
как в польской игре. Клавиатура: польская (QWERTY с рядом Ą Ć Ę Ł Ń Ó Ś Ź Ż) первой, английская QWERTY второй, кнопки «PL»
и «EN».
