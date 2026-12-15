# Словарь перевода: german

Слова мода, которые везде переводятся одинаково. Читать перед каждой порцией, дополнять после неё.
Слова самой игры сюда не выписывать: их показывает команда `translate.py vanilla` (ниже выписаны только те, что мод
употребляет по-своему или где легко ошибиться). Составлен 14.12.2026 по проходу коротких названий (504 строки приняты
через `put`) и по ванильной немецкой игре; решения Бориса для немецкого — в конце.

Стиль: подсказки эффектов короткие, как в немецкой ваниле (безличные формы: «Auf der Karte … anklicken», не «Sie»); числа с
десятичной запятой (`§G0,3§!`); кавычки „…“; тире – с пробелами; кусочки скрипта (`[...]`, `$...$`, `£...`, `§Y…§!`) — как в
исходнике, без изменений. О герое — без «он/она», без слов, зависящих от пола; имя героя только подстановкой
`[SOV.PUSSR_GetHeroName]` (имя и фамилия) и `[SOV.PUSSR_GetHeroSurname]` (фамилия).

| По-русски | Перевод | Откуда или почему так |
|---|---|---|
| Путешественник | Reisender | наш; ваниль fellow_traveller «Gleichgesinnter Reisender»; родовая форма как в русском (вопрос Борису: нужна ли нейтральная) |
| Путешественник во времени | Zeitreisender | наш |
| герой (в подсказках) | die Hauptfigur | наш; «Held» — слово с родом, не писать |
| Герой СССР (жребий, событие) | Hauptfigur der UdSSR | наш |
| Герой Советского Союза | Held der Sowjetunion | ваниль hero_of_the_soviet_union |
| псевдоним | Pseudonym | наш |
| образ (героя) | Aussehen | наш; «Aussehen ändern», «Pseudonym ändern» |
| мужественный / женственный / искусственный | männlich / weiblich / künstlich | наш |
| Коминтерн | die Komintern | ваниль SOV_anti_colonialist_rebels «Die Komintern» |
| СЭВ | RGW | ваниль SOV_found_the_comecon «Den RGW gründen» |
| Интернационал | die Internationale | наш |
| Международные бригады | Internationale Brigaden | ваниль ICE_international_brigades |
| Политбюро | das Politbüro | ваниль |
| Верховный Совет | der Oberste Sowjet | ваниль SOV_the_supreme_soviet |
| Госплан | Gosplan | наш; в ваниле описательно «Staatliches Planungskomitee», мод везде Gosplan |
| НКВД | der NKWD | ваниль |
| партия (ВКП(б)) | die Partei | наш, с заглавной |
| оппозиция | die Opposition (в названиях Opposition) | наш |
| штаб оппозиции | Hauptquartier der Opposition | наш |
| Главк | Hauptverwaltung | наш: «Hauptverwaltung Maschinenbau» |
| наркомат | Volkskommissariat | ваниль peoples_commissariat_focus |
| Секретарь по политической работе | Sekretär für politische Arbeit | наш |
| Московский процесс | Erster / Zweiter / Dritter Moskauer Prozess | ваниль SOV_moscow_trial_real_name |
| Десталинизация | De-Stalinisierung | ваниль NSB_soviet_civil_war_common.010.t |
| Культ личности | Personenkult | ваниль |
| колхозы | kollektive Höfe | ваниль SOV_curtailment_of_the_collective_farms |
| профсоюзы | Gewerkschaften | ваниль |
| организатор профсоюзов | Gewerkschaftsorganisator | наш |
| зиновьевцы | Anhänger Sinowjews | ваниль SOV_align_the_zinovyevites |
| троцкисты | Trotzkisten | ваниль |
| Лев Троцкий | Leo Trotzki | ваниль |
| Николай Бухарин (в тексте) | Nikolai Bucharin | ваниль (в тексте); в карточке героя ваниль пишет Nikolay Bukharin |
| Михаил Томский | Michail Tomski | в тексте; ключ карточки — английская транслитерация |
| Лаврентий Берия | Lawrenti Beria | ваниль SOV_lavrentiy_beria |
| имена героев и персонажей мода (карточки, пресеты) | английская транслитерация: Aleksey Krylov, Nikolay Barykov, Sergey Lebedev, Yuliya Klubkova, Alla Pervomayskaya | Д-362; так ваниль показывает карточки советских персонажей (Mikhail Tomsky, Ivan Smirnov) |
| Великороссия | Großrussland | наш |
| Поволжье | Wolgaregion | наш |
| Урал | Ural (der Ural) | наш |
| Сибирь | Sibirien | ваниль |
| Дальний Восток | Ferner Osten | ваниль STRATEGICREGION_257 |
| Кавказ | Kaukasus | ваниль |
| Степь | Steppe | ваниль |
| Север | Norden | наш |
| Украина | Ukraine (die Ukraine) | ваниль |
| Беларусь | Weißrussland | наш; ваниль для марионетки «Weißruthenien», для советской республики — Weißrussland |
| Улан-Батор | Ulan Bator | ваниль STATE_330 (название региона на карте) |
| Центральная Азия | Zentralasien | ваниль |
| Фортран | FORTRAN | наш |
| Тихоокеанский флот | Pazifikflotte | наш |
| ВВС / флот / армия | Luftwaffe / Marine / Armee | ваниль «Luftwaffe-Erfahrung», «Marine-Erfahrung», «Armee-Erfahrung» |
| опыт армии / флота / авиации | Armee- / Marine- / Luftwaffenerfahrung | ваниль |
| открытое влияние | Offener Einfluss | наш; «Offener Einfluss 1», «Offener Einfluss – 1» |
| тайное влияние | Verdeckter Einfluss | наш |
| ревизия (безопасности, доктрины) | Überprüfung («Sicherheitsüberprüfung») | наш |
| слот | Platz | наш |
| народ (окно Коминтерна) | Volk, мн. Völker | наш |
| регион (карты) | Region | наш; ваниль смешивает Staat и Region, мод везде Region |
| выкуп региона | Aufkauf einer Region | наш; глагол «aufkaufen» |
| Подчинение | Gehorsam | ваниль COMPLIANCE |
| Сопротивление | Widerstand | ваниль RESISTANCE |
| советизировать | sowjetisieren | наш |
| очки командования | Befehlsmacht | ваниль COMMAND_POWER |
| политическая власть | Politische Macht | ваниль POLITICAL_POWER |
| специальный проект | Sonderprojekt | ваниль SPECIAL_PROJECT |
| исследовательский комплекс | Komplex (для социально-экономического развития: «Komplex für sozioökonomische Entwicklung») | наш |
| Комплекс городской инфраструктуры | Komplex für städtische Infrastruktur | наш |
| Вычислительный центр | Rechenzentrum | наш |
| Кластер здравоохранения | Gesundheitscluster | наш |
| Парк научно-технической кооперации | Park für wissenschaftlich-technische Kooperation | наш |
| технопарк | Technologiepark | наш |
| Взаимодействие родов войск | Verbundene Kräfte | ваниль SSB_combined_arms |
| Сеть закрытых городов | Netzwerk aus geschlossenen Städten | ваниль SOV_closed_city_network |
| Убить Сталина | Stalin eliminieren | ваниль SOV_assassinate_stalin |
| Маневренная война | Mobile Kriegsführung | ваниль GRAND_DOCTRINE_MOBILE_WARFARE |
| Превосходство огневой мощи | Feuerüberlegenheit | ваниль |
| Большой план операции | Großer Schlachtplan | ваниль |
| Массированный штурм | Massenangriff | ваниль |
| театр военных действий | Kriegsschauplatz | ваниль |
| бронебойность | Durchschlagskraft | ваниль STAT_COMMON_PIERCING |
| оборонпром | Rüstungsindustrie | наш |
| программа | Programm | наш |
| учения по … методике | Übungen nach … Methode | наш |
| бригада (в событиях проектов) | Brigade; у медиков — Team | наш |
| Единоначалие | Einzelleitung | наш |
| приватизация | Privatisierung | ваниль |
| Свобода печати | Pressefreiheit | ваниль |
| Свобода совести | Gewissensfreiheit | наш |
| Равенство полов | Gleichstellung der Geschlechter | наш |

## Решения Бориса для немецкого

Названия мест, имена и написание: как в ванильной немецкой игре (рекомендация, Борис не возразил, 14.12.2026). Русские
буквы имени героя в немецкой игре показываются английской латиницей (Д-362). Клавиатура: немецкая QWERTZ с рядом Ä Ö Ü ß
первой, английская QWERTY второй, кнопка «DE/EN» (14.12.2026).
