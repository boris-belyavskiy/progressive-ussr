# Словарь перевода: spanish

Слова мода, которые везде переводятся одинаково. Читать перед каждой порцией, дополнять после неё.
Слова самой игры сюда не выписывать: их показывает команда `translate.py vanilla` (ниже выписаны только те, что мод
употребляет по-своему или где легко ошибиться). Составлен 15.12.2026 по проходу коротких названий (839 строк приняты
через `put`) и по ванильной испанской игре; решения Бориса для испанского — в конце.

Стиль: кастильский (испанский Испании), как в ванильной испанской игре. К игроку в подсказках и кнопках — на «ты»
(«Haz clic…», «¿Seguro que quieres…?»); в текстах от лица страны — «nosotros» («Deberíamos…»). Заглавные — как в ваниле:
в названиях фокусов, решений, событий, духов только первое слово и имена собственные («Culto a la personalidad»,
«Elecciones al Politburó»). Знаки ¿ ¡ в начале обязательны. Кавычки «…» (латинские "…" не писать). Десятичная запятая
(`§G0,3§!`), знак % без пробела (`§G+10%§!`). Тире — с пробелами. Подсказки эффектов короткие, как в испанской ваниле
(«Desbloquea la decisión…», «Coste de la decisión: …»). Куски скрипта (`[...]`, `$...$`, `£...`, `§Y…§!`) — как в исходнике,
без изменений. Герой — без рода (см. ниже): имя только подстановкой `[SOV.PUSSR_GetHeroName]` (имя и фамилия) и
`[SOV.PUSSR_GetHeroSurname]` (фамилия); не делать имя подлежащим при причастии или прилагательном («ha sido elegido/a» —
нельзя): действительный залог, «se», «el Viajero». Подстановки стран `[…GetNameDef]`, `[…GetAdjective]` — как в английском;
в начале предложения не ставить («El país §Y[...GetNameDef]§!» нельзя: артикль уже внутри), страну лучше в конец фразы.

| По-русски | Перевод | Откуда или почему так |
|---|---|---|
| Путешественник | el Viajero (имя персонажа без артикля: «Viajero») | наш; мужской род как обобщающая форма (Борис 15.12.2026, Д-380) |
| Путешественник во времени | el Viajero del Tiempo | наш |
| герой (в подсказках и описаниях) | el personaje principal | наш; «héroe» — слово с родом, не писать |
| Герой СССР (жребий, где мало места) | Protagonista de la URSS | наш; «protagonista» общего рода |
| Герой Советского Союза | Héroe de la Unión Soviética | ваниль |
| псевдоним | seudónimo | наш; «Cambiar el seudónimo» |
| образ (героя) | aspecto | наш; «Cambiar el aspecto» |
| мужественный / женственный / искусственный | masculino / femenino / artificial | наш |
| Коминтерн | el Comintern | Борис 15.12.2026; ваниль «Comintern», в одном фокусе «La Internacional Comunista» |
| СЭВ | CAME | ваниль «Fundar el CAME» |
| Интернационал | la Internacional | наш |
| Международные бригады | brigadas internacionales | ваниль |
| Политбюро | Politburó | ваниль |
| Верховный Совет | Sóviet Supremo | ваниль |
| Совет (орган) | sóviet, мн. sóviets | ваниль |
| Госплан | Gosplan | наш |
| НКВД | NKVD | ваниль; «el NKVD», «jefe del NKVD» |
| партия (ВКП(б)) | el Partido | наш, с заглавной |
| Главк | Dirección Principal (в коротких названиях «Dirección Principal de …») | наш |
| наркомат | comisariado | наш |
| оппозиция | la oposición | наш |
| штаб оппозиции | cuartel general de la oposición (коротко: cuartel de la oposición) | наш |
| Секретарь по политической работе | Secretario de Trabajo Político | наш |
| Московский процесс | juicio de Moscú («Primer / Segundo / Tercer juicio de Moscú») | ваниль |
| Десталинизация | Desestalinización | ваниль |
| Культ личности | culto a la personalidad | ваниль |
| Политическая паранойя | paranoia política | ваниль |
| гражданская война | guerra civil | ваниль |
| глава государства | jefe de Estado | наш |
| глава НКВД | jefe del NKVD | наш |
| Сталин | Stalin | ваниль |
| Лев Троцкий | León Trotsky | ваниль |
| Николай Бухарин (в тексте) | Nikolái Bujarin | ваниль |
| Михаил Томский (в тексте) | Mijaíl Tomski | ваниль |
| Лаврентий Берия | Lavrenti Beria | ваниль |
| Смирнов, Вознесенский (в тексте) | Smirnov, Voznesenski | наш |
| имена героев и персонажей мода (карточки, пресеты) | английская транслитерация: Nikolay Barykov, Aleksey Krylov, Sergey Lebedev, Yuliya Klubkova, Alla Pervomayskaya | Д-362 |
| Украина / Беларусь / Великороссия | Ucrania / Bielorrusia / Gran Rusia | ваниль / наш |
| Север / Поволжье / Кавказ / Урал / Сибирь / Степь / Дальний Восток | Norte / Región del Volga / Cáucaso / Urales / Siberia / Estepa / Extremo Oriente | наш; ваниль «Extremo Oriente», «Urales» |
| Центральная Азия | Asia Central | ваниль |
| СССР | URSS | ваниль |
| регион (штат на карте) | estado | ваниль; «estado» везде, «región» только в названиях макрорегионов |
| завербовать регион / вербовка | reclutar un estado / reclutamiento | наш |
| выкуп региона | compra de un estado | наш |
| национальный регион (core) | estado esencial | ваниль |
| претензии | reivindicaciones | ваниль |
| подчинение | cumplimiento | ваниль COMPLIANCE |
| сопротивление | resistencia | ваниль |
| очки командования | poder de mando | ваниль |
| политическая власть | poder político | ваниль |
| опыт армии / флота / авиации | experiencia del ejército / de la armada / de las fuerzas aéreas | ваниль |
| армия / флот / ВВС | ejército / armada / fuerzas aéreas | ваниль |
| открытое влияние | influencia abierta | наш |
| тайное влияние | influencia encubierta | наш |
| ревизия безопасности | revisión de seguridad | наш |
| слот / ячейка | espacio (ваниль «Espacios de agente») | наш |
| оперативник | agente | ваниль |
| народ (окно Коминтерна) | pueblo, мн. pueblos | наш |
| советизировать | sovietizar | наш |
| фокус (в тексте) | foco | ваниль |
| национальный дух / скрытый дух | espíritu nacional / espíritu oculto | ваниль / наш |
| решение | decisión | ваниль |
| «Изменит X на:» | «X cambia en:» | наш |
| стоимость решения | Coste de la decisión: £… §Y…§! | ваниль «Coste» |
| нанят советником | contratado como asesor | наш |
| Открывает решение X | Desbloquea la decisión §Y«X»§! | наш |
| бронебойность | perforación de blindaje | ваниль |
| прорыв (в бою) | incursión | ваниль MODIFIER_BREAKTHROUGH |
| прогресс прорыва (в науке) | progreso de avance | ваниль |
| Взаимодействие родов войск | armas combinadas | наш |
| Большой план операций / Маневренная (Молниеносная) война / Превосходство огневой мощи / Массированный штурм | Gran plan de batalla / Guerra móvil / Potencia de fuego superior / Asalto en masa | ваниль GRAND_DOCTRINE_* |
| учения по … методике | maniobras al estilo … | наш |
| колхозы | granjas colectivas | ваниль SOV_curtailment_of_the_collective_farms |
| профсоюзы | sindicatos | ваниль |
| Равенство полов | Igualdad de género | наш |
| Свобода совести / печати | Libertad de conciencia / de prensa | наш / ваниль |
| сверхтяжёлый танк | tanque superpesado | ваниль |
| Парк научно-технической кооперации | Parque de cooperación científico-técnica | наш |
| Вычислительный центр | Centro de computación | наш |
| Кластер здравоохранения | Clúster de salud | наш |
| Комплекс городской инфраструктуры | Complejo de infraestructura urbana | наш |
| Комплекс социально-экономического развития | Complejo de desarrollo socioeconómico | наш |
| технопарк | tecnoparque | наш |
| Сеть закрытых городов | Red de ciudades cerradas | наш |
| вечерний максимум | pico de la tarde | наш |
| змеевик / стенд | serpentín / banco de pruebas (коротко «banco») | наш |
| ТЭЦ | central de cogeneración | наш |
| исполком / горсовет | comité ejecutivo / sóviet municipal | наш |
| бригада (в событиях проектов) | brigada | наш |
| медпункт | puesto sanitario | наш |
| диспетчерская | despacho | наш |
| колода (перфокарт) | mazo (de tarjetas perforadas) | наш |
| Родина | patria | наш |
| Улан-Батор | Ulán Bator | ваниль |
| города (рельсы) | Múrmansk, Vóljov, Jabárovsk, Bratsk, Tannu Tuva, Buriatia, Ulán Bator, Krasnoiarsk, Irkutsk, Chitá, Birobidzhan, Taskent, Alma-Ata, Omsk, Semipalátinsk; регионы Onega и Ashkhabad — как названы на карте | ваниль |

## Дополнено после перевода порций (15.12.2026; слова из отчётов переводчиков)

| По-русски | Перевод | Откуда или почему так |
|---|---|---|
| ячейка строительства | ranura de construcción | ваниль (`EFFECT_ADD_EXTRA_STATE_SHARED_BUILDING_SLOTS`); «espacio» только у слотов влияния и «Espacios de agente» |
| марионетка | títere | ваниль «Coste de títere» |
| Совет экономической взаимопомощи (полностью) | Consejo de Ayuda Mutua Económica (CAME) | в ваниле только «CAME» |
| альянс (наш, в прозе) | alianza | наш (в ваниле «facción» — кнопка) |
| мирная конференция | conferencia de paz | ваниль |
| ассоциированный член | miembro asociado | ваниль |
| Совнарком | Consejo de Comisarios del Pueblo | наш |
| Совет Министров | Consejo de Ministros | ваниль |
| Красная армия | Ejército Rojo | ваниль |
| Генеральный штаб | Estado Mayor | ваниль |
| вредители | elementos perniciosos | наш («saboteadores y elementos perniciosos») |
| зиновьевцы / бухаринцы / троцкисты / сталинисты | zinovievistas / bujarinistas / trotskistas / estalinistas | ваниль / наш |
| зиновьевский центр | centro terrorista de Zinóviev | ваниль |
| правотроцкистский блок | bloque de derechas y los trotskistas | ваниль |
| Лубянка | la Lubianka | наш |
| Секретариат по политической работе | la Secretaría de Trabajo Político | наш |
| обком | comité regional | наш |
| чекисты | chequistas | наш |
| агитпроп | la agitprop | ваниль |
| гражданский рейтинг | calificación cívica | наш (как в названии фокуса) |
| Генеральный секретарь | secretario general | ваниль |
| Иосиф Сталин (полное имя) | Iósif Stalin | ваниль |
| Георгий Жуков / Константин Рокоссовский (в тексте) | Gueorgui Zhúkov / Konstantín Rokossovski | ваниль; в карточках — Д-362 |
| имена в подсказках | Zinóviev, Kámenev, Sokólnikov, Shliápnikov, Preobrazhenski, Rýkov, Litvínov, Kírov | ваниль |
| прирост освоения доктрины | ganancia de maestría de doctrina (terrestre / aérea / naval) | ваниль |
| главная / подчинённая доктрина | doctrina principal / secundaria | ваниль |
| «Изменить X следующим образом» | «Modificar X por» | ваниль |
| скорость пополнения / планирования | índice de refuerzo / velocidad de planificación | ваниль |
| «Красные» / «Синие» (манёвры) | «Rojos» / «Azules» | наш |
| Наркомат обороны | Comisariado de Defensa | наш |
| политработник / политрук | personal político / instructor político | наш |
| втулка / прогиб / диспетчер / мостовик | casquillo / flexión / despachador / puentista | наш |
| бюро (конструкторское) | oficina de diseño | наш |
| ясли / поликлиника / участковый врач | guardería / policlínica / médico de zona | наш |
| карточка (учёта, задания) | ficha | наш |
| закон об оккупации (вид гарнизона) | ley de ocupación | ваниль |
| хозрасчёт / совхоз | cálculo económico / granja estatal | наш |
| Транссиб | el Transiberiano | ваниль |
| Тихоокеанский флот | Flota del Pacífico | ваниль |
| авианосец | portaaviones | ваниль |
| Севастополь | Sebastopol | ваниль |
| пятилетка | plan quinquenal | ваниль |
| экспериментальный комплекс (ванильный) | instalación experimental (морской — «instalación de ingeniería naval», наземной войны — «instalación de guerra terrestre»); наши комплексы — «complejo» | ваниль |
| `$SOV_the_comintern$` (подстановка) | в ванильной игре даёт «La Comintern»; в связном тексте — «el Comintern» | известное расхождение |
| субъекты (зависимые страны) | súbditos | ваниль |

## Решения Бориса для испанского (15.12.2026, Д-379, Д-380)

Язык — кастильский, как в ванильной испанской игре: к игроку на «ты», «Comintern», названия мест и стран как в испанской игре.
Герой — «el Viajero» и «el Viajero del Tiempo» (мужской род как обобщающая форма, как в русском и немецком); в подсказках —
«el personaje principal». Клавиатура: испанская (английская QWERTY с Ñ и рядом Á É Í Ó Ú Ü) первой, английская QWERTY второй,
кнопки «ES» и «EN».
