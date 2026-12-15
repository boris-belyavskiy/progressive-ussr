# Словарь перевода: braz_por

Слова мода, которые везде переводятся одинаково. Читать перед каждой порцией, дополнять после неё.
Слова самой игры сюда не выписывать: их показывает команда `translate.py vanilla` (ниже выписаны только те, что мод
употребляет по-своему или где легко ошибиться). Составлен 15.12.2026 перед проходом коротких названий; слова — по
ванильной бразильской игре (папка `localisation\braz_por`), не по испанскому переводу мода: испанские тексты
переводчикам не давать (риск «portunhol»).

Стиль: бразильский португальский, как в ванильной бразильской игре. К игроку в подсказках и кнопках — на «você» в
повелительном наклонении 3-го лица («Clique para…», «Tem certeza de que quer…?»); в текстах от лица страны — «nós»
(«Devemos…»). Заглавные — как в ваниле: в названиях фокусов, решений, событий, духов только первое слово и имена
собственные («Culto à personalidade», «Eleições para o Politburo»). Кавычки — прямые "…" (так в ванильном
бразильском и в английском тексте мода); `«…»` не писать. Десятичная запятая (`§G0,3§!`), знак % без пробела
(`§G+10%§!`). Тире — «—» с пробелами. Подсказки эффектов короткие, как в ванильном бразильском («Desbloqueia a
decisão…», «Custo da decisão: …»). Куски скрипта (`[...]`, `$...$`, `£...`, `§Y…§!`) — как в исходнике, без
изменений. Правописание — после реформы 2009 года, бразильские формы («pseudônimo», «equipe», «gênero»).

Герой — без рода: имя только подстановкой `[SOV.PUSSR_GetHeroName]` (имя и фамилия) и `[SOV.PUSSR_GetHeroSurname]`
(фамилия) и без артикля («de [SOV.PUSSR_GetHeroName]» верно, «do/da» не писать); не делать имя подлежащим при причастии
или прилагательном; действительный залог, «o Viajante», «o personagem principal».

Подстановки стран `[…GetNameDef]` уже содержат артикль («a Alemanha», «o Japão», «os Estados Unidos»): предлог перед ними
не ставить («de a», «em a», «por o» нельзя — игра сама не стягивает). Страну ставить подлежащим или прямым дополнением
(«[FROM.GetNameDef] realizará um referendo»), без предлога; в начале фразы после тега цвета строчный артикль допустим, как
в ваниле. Местоимения «ele/ela» о стране не писать — «o país». `[…GetAdjective]` («Alemão(ã)», «Russo(a)») ставить только
после существительного мужского рода («o governo [X.GetAdjective]») либо перестроить фразу. Русские `GetNameRuGen`,
`GetNameRuPrep` и т. п. в переводе не нужны: подстановка по английскому тексту.

| По-русски | Перевод | Откуда или почему так |
|---|---|---|
| Путешественник | o Viajante (имя без артикля: «Viajante») | наш; мужской род как обобщающая форма (Борис 15.12.2026) |
| Путешественник во времени | o Viajante do Tempo | наш |
| герой (в подсказках и описаниях) | o personagem principal | наш; «herói» — слово с родом, не писать |
| Герой СССР (жребий, где мало места) | Protagonista da URSS | наш; «protagonista» общего рода |
| Герой Советского Союза | Herói da União Soviética | ваниль |
| псевдоним | pseudônimo | наш |
| образ (героя) | aparência | наш; «Alterar aparência» |
| мужественный / женственный / искусственный | masculino / feminino / artificial | наш |
| Коминтерн | a Comintern | ваниль `SOV_the_comintern` «A Comintern» (женский род); в заголовках без артикля «Comintern» |
| СЭВ | COMECON | в бразильской ваниле нет; общепринятая аббревиатура, как в английском тексте |
| Интернационал | a Internacional | наш |
| Международные бригады | Brigadas Internacionais | ваниль |
| Политбюро | Politburo (o Politburo) | ваниль |
| Верховный Совет | Supremo Soviético (o Supremo Soviético) | ваниль `SOV_the_supreme_soviet` |
| Совет (орган) | soviete, мн. sovietes | наш |
| Госплан | Gosplan | наш |
| НКВД | NKVD (a NKVD) | ваниль «braço militar da NKVD» (женский род) |
| партия (ВКП(б)) | o Partido | наш, с заглавной |
| Главк | Diretoria («Diretoria de …»; «Principal» не пишем: `put` не принимает длиннее 1,5 русского + 10 знаков) | наш |
| наркомат | comissariado | наш |
| оппозиция | a oposição | наш |
| штаб оппозиции | quartel-general da oposição | наш |
| Секретарь по политической работе | Secretário de Trabalho Político | наш |
| Московский процесс | julgamento de Moscou («Primeiro / Segundo / Terceiro julgamento de Moscou») | ваниль |
| Десталинизация | De-Stalinização | ваниль |
| Культ личности | culto à personalidade | ваниль |
| Политическая паранойя | Paranoia política | ваниль |
| гражданская война | guerra civil | ваниль |
| глава государства | chefe de Estado | наш |
| глава НКВД | chefe da NKVD | наш |
| Сталин | Stalin | ваниль |
| Лев Троцкий | Lev Trotskij | ваниль `NOR_lev_trotsky` |
| Николай Бухарин | Nikolay Bukharin | ваниль `SOV_nikolay_bukharin` |
| Михаил Томский | Mikhail Tomsky | ваниль `SOV_mikhail_tomsky` |
| Лаврентий Берия | Lavrenty Beriya | ваниль `SOV_lavrenty_beriya` (в тексте с `$SOV_lavrenty_beriya$`) |
| имена героев и персонажей мода (карточки, пресеты) | английская транслитерация: Nikolay Barykov, Aleksey Krylov, Sergey Lebedev, Yuliya Klubkova, Alla Pervomayskaya | Д-362 |
| Украина / Беларусь / Великороссия | Ucrânia / Bielorrússia / Grande Rússia | ваниль / наш |
| Север / Поволжье / Кавказ / Урал / Сибирь / Степь / Дальний Восток | Norte / Volga (região do Volga) / Cáucaso / Urais / Sibéria / Estepe / Extremo Oriente | наш; ваниль «Extremo Oriente», «Sibéria» |
| Центральная Азия | Ásia Central | ваниль |
| СССР | URSS | ваниль |
| регион (штат на карте) | estado | ваниль; «estado» везде, «região» только в названиях макрорегионов |
| завербовать регион / вербовка | recrutar um estado / recrutamento | ваниль «Recrutar» |
| выкуп региона | compra de um estado | наш |
| национальный регион (core) | estado central | ваниль `STATE_CORE` |
| претензии | reivindicações | ваниль |
| подчинение | conformidade | ваниль `COMPLIANCE` |
| сопротивление | resistência | ваниль |
| очки командования | poder de comando | ваниль `COMMAND_POWER` |
| политическая власть | poder político | ваниль |
| опыт армии / флота / авиации | experiência do exército / naval / aérea | ваниль |
| армия / флот / ВВС | exército / marinha / força aérea | ваниль |
| открытое влияние | influência aberta | наш |
| тайное влияние | influência secreta | наш |
| ревизия безопасности | revisão de segurança | наш |
| слот / ячейка (влияния, оперативников) | espaço (ваниль «Espaços para agentes») | ваниль |
| ячейка строительства | espaço de construção | ваниль |
| оперативник | agente | ваниль |
| народ (окно Коминтерна) | povo, мн. povos | наш |
| советизировать | sovietizar | наш |
| фокус (в тексте) | foco | ваниль |
| национальный дух / скрытый дух | espírito nacional / espírito oculto | ваниль / наш |
| решение | decisão | ваниль |
| «Изменит X на:» | «X será alterado em:» | наш |
| стоимость решения | Custo da decisão: £… §Y…§! | ваниль «Custo de decisão» |
| нанят советником | contratado como conselheiro | наш |
| Открывает решение X | Desbloqueia a decisão §Y"X"§! | ваниль `unlocks_decision` «Desbloqueia decisões:» |
| бронебойность | perfuração | ваниль `STAT_COMMON_PIERCING` |
| прорыв (в бою) | avanço | ваниль `MODIFIER_BREAKTHROUGH` |
| прогресс прорыва (в науке) | progresso de avanço | ваниль |
| Взаимодействие родов войск | armas combinadas | наш |
| Большой план операций / Молниеносная (Манёвренная) война / Превосходство огневой мощи / Массированный штурм | Grande plano de batalha / Guerra de manobra / Poder de fogo superior / Ataque em massa | ваниль `GRAND_DOCTRINE_*` |
| учения по … методике | exercícios no estilo … («Exercícios no estilo britânico») | наш |
| колхозы | fazendas coletivas | ваниль `SOV_curtailment_of_the_collective_farms` |
| профсоюзы | sindicatos | ваниль |
| Равенство полов | Igualdade de gênero | наш |
| Свобода совести / печати | Liberdade de consciência / de imprensa | наш / ваниль |
| сверхтяжёлый танк | tanque superpesado | ваниль |
| Парк научно-технической кооперации | Parque de cooperação científico-tecnológica (мн. Parques de …; коротко «parque») | наш |
| Вычислительный центр | Centro de computação (коротко «centro») | наш |
| Кластер здравоохранения | Polo de saúde | наш |
| Комплекс городской инфраструктуры | Complexo de infraestrutura urbana | наш |
| Комплекс социально-экономического развития | Complexo de desenvolvimento socioeconômico | наш |
| Сеть закрытых городов (и другие названия построек и проектов) | в названиях построек и проектов заглавная только у первого слова: «Rede de cidades fechadas» | как в ваниле |
| Дом / квартал / район (проекты) | casa / quarteirão / distrito | наш |
| трамвай / трамвайная линия | bonde / linha de bonde | наш |
| колода (перфокарт) | pacote de cartões | наш |
| бюро (конструкторское) | bureau de projetos (коротко «bureau») | наш |
| кибернетик | cibernetista | наш |
| вечерний максимум / пик | pico da noite | наш |
| кочегарка / котельная | casa de caldeiras / caldeira | наш |
| змеевик / стенд | serpentina / bancada | наш |
| ТЭЦ | usina de cogeneração | наш |
| исполком / горсовет | comitê executivo / soviete municipal | наш |
| медпункт / ясли / поликлиника | posto médico / creche / policlínica | наш |
| ячейка строительства | espaço de construção | ваниль |
| выездная бригада | equipe itinerante (мн. равноправно «equipe»; слово «equipa» не писать — европейское) | наш |
| Национальные академии наук | Academias de Ciências Nacionais | ваниль `SOV_national_academy_of_sciences_dec_cat` |
| технопарк | tecnoparque | наш |
| Сеть закрытых городов | Rede de Cidades Fechadas | наш |
| Родина | pátria | наш |
| Тихоокеанский флот | Frota do Pacífico | ваниль |
| авианосец | porta-aviões | ваниль |
| Транссиб | Transiberiana | ваниль |
| пятилетка | plano quinquenal | ваниль |
| Улан-Батор | Ulaanbaatar | ваниль `STATE_330` |
| города и регионы (рельсы) | Volkhov, Murmansk, Khabarovsk, Bratsk, Tannu Tuva, Buriácia, Ulaanbaatar, Krasnoyarsk, Irkutsk, Chita, Birobidjan, Tashkent, Alma-Ata, Omsk, Semipalatinsk; регионы Onega и Asgabate | ваниль (`state_names_l_braz_por.yml`) |

## Дополнено после перевода порций (15.12.2026; слова из отчётов переводчиков)

| По-русски | Перевод | Откуда или почему так |
|---|---|---|
| Наркомат обороны | Comissariado do Povo da Defesa | ваниль «Comissariado do Povo da Indústria de Defesa» |
| Совнарком | Conselho de Comissários do Povo | ваниль |
| Совет Министров | Conselho de Ministros | ваниль |
| Генеральный секретарь / глава партии | secretário-geral | ваниль |
| Секретариат по политической работе | Secretariado de Trabalho Político | наш, в паре с «Secretário de Trabalho Político» |
| Председатель Политбюро | Presidente do Politburo | наш |
| Лубянка / чекисты / обком | Lubianka / tchekistas / comitê regional | наш |
| зиновьевцы / бухаринцы / троцкисты / сталинисты | zinovievistas / bukharinistas / trotskistas / stalinistas; в названиях судов — как в ванильных фокусах («centro terrorista Zinovyevita») | ваниль / наш |
| Иосиф Сталин (полное имя) | Iosif Stalin | ваниль `SOV_iosif_stalin` |
| имена в подсказках | Zinovyev, Kamenev, Smirnov, Sokolnikov, Shlyapnikov, Radek, Smilga, Preobrazhensky, Ryutin, Ustryalov, Rykov, Litvinov, Kirov | ваниль |
| Красная армия / РККА | Exército Vermelho | ваниль |
| Красный флот (имя собственное) | Frota Vermelha | наш |
| «Красные» / «Синие» (манёвры) | "Vermelhos" / "Azuis" | наш |
| Совет экономической взаимопомощи (полностью) | Conselho para Assistência Econômica Mútua (COMECON) | в ваниле нет; в связном тексте с аббревиатурой в скобках |
| альянс | facção — когда речь о механике фракции (ваниль `FACTION`); «aliança» — только в свободной прозе и обращениях | ваниль / наш |
| марионетка / субъект (подчинённая страна) | fantoche / súdito | ваниль |
| хозрасчёт | autonomia financeira (не «autofinanciamento») | наш |
| вредители | sabotadores (не «destruidores») | наш |
| гранты | subsídios | наш, как в названии `PUSSR_science_culture_grants` |
| ведомство | ministério (прил. «ministeriais») | наш |
| налоговые каникулы | isenção fiscal temporária | наш |
| Севастополь | Sevastopol | ваниль |
| экспериментальный комплекс (ванильный) | instalação de engenharia naval (морской), instalação de guerra terrestre (наземной войны); наши комплексы — «complexo» | ваниль |
| Прирост опыта армии | Experiência de exército obtida | ваниль `MODIFIER_XP_GAIN_ARMY_FACTOR` |
| прирост освоения доктрины | ganho de maestria da doutrina (terrestre / aérea / naval) | ваниль «Ganho de maestria de …» |
| Скорость пополнения / планирования | proporção de reforços / velocidade de planejamento | ваниль |
| Главная армейская доктрина / подчинённая | Grande Doutrina Terrestre / subdoutrina | ваниль |
| «Модифицирует X следующим образом:» | «Modifica X em:» (для имён женского рода, где «será alterado» не годится) | ваниль `SOV_modify_fyp_ns_intro` |
| млн (в подсказках с числом) | mi | наш |
| вид гарнизона (закон об оккупации) | lei de ocupação (не «política de ocupação») | ваниль |
| Стоимость требований на мирной конференции | Custo da oferta na conferência de paz | ваниль |
| Макс. эффективность производства (£prod_eff_cap) | Capacidade de eficiência de produção | ваниль |
| Скорость специального проекта | Velocidade de projetos especiais de … | ваниль |
| диспетчерская | central de despacho | наш |
| энергоблок | unidade geradora (коротко «unidade») | наш |
| прогиб (балок) | deflexão | наш |
| методичка | guia (слово «manual» занято под руководство FORTRAN) | наш |
| машинный зал | sala de máquinas | наш |
| плавка | fundição | наш |
| главные обвиняемые | acusados | наш |
| «Красные» (группа учений) | grupo dos "Vermelhos" (рядом «Azuis») | наш |
| название войны | Guerra Sino-Japonesa (заглавные, как в ваниле) | ваниль |
| герой в описаниях: «молодой партийный теоретик» | jovem teórico — мужской род как обобщающий, как и в русском оригинале (Борис 15.12.2026) | наш |
| штаб (войсковой) / Генеральный штаб | quartel-general / Estado-Maior General | ваниль |
| политработник / политрук | oficial político / instrutor político | наш |
| сестра (районная) / участковый врач | enfermeira / médico da área | наш |
| диспетчер | despachante | наш |
| пакт о ненападении | pacto de não agressão | ваниль |
| Мировая Революция | Revolução Mundial | ваниль |
| совхоз / машинно-тракторные станции | fazenda estatal / Estações de Máquinas e Tratores | наш |
| фабричные комитеты | comitês de fábrica | наш |
| Приамурье / Приморье | região do Amur / Primorsky Krai | ваниль |
| Туркмения / Узбекистан / Киргизия / Казахстан | Turquemenistão / Uzbequistão / Quirguízia / Cazaquistão | ваниль |
| Монгольская Народная Республика | República Popular da Mongólia | ваниль |

## Решения Бориса для португальского (15.12.2026)

Язык — бразильский, как в ванильной бразильской игре (папка `braz_por`; европейского португальского у игры нет): к игроку на
«você», «Comintern», названия мест и стран как в бразильской игре. Герой — «o Viajante» и «o Viajante do Tempo» (мужской род
как обобщающая форма, как в русском, немецком и испанском); в подсказках — «o personagem principal». Должности при герое —
мужской род как обобщающий («o Secretário»). Клавиатура: португальская (английская QWERTY с Ç и рядом Á À Â Ã É Ê Í Ó Ô Õ Ú)
первой, английская QWERTY второй, кнопки «PT» и «EN».
