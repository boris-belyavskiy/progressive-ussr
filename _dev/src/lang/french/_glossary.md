# Словарь перевода: french

Слова мода, которые везде переводятся одинаково. Читать перед каждой порцией, дополнять после неё.
Слова самой игры сюда не выписывать: их показывает команда `translate.py vanilla` (ниже выписаны только те, что мод
употребляет по-своему или где легко ошибиться). Составлен 15.12.2026; решения Бориса для французского — в конце.

## Стиль

- Французский, как в ванильной французской игре. К игроку на «vous» («Voulez-vous…», «Cliquez…»); в текстах от лица
  страны — «nous» («Nous devrions…»).
- Заглавные — как в ваниле: в названиях фокусов, решений, событий, духов только первое слово и имена собственные
  («Culte de la personnalité», «Élections au Politburo»). Заглавные буквы с акцентом: «É», «À», «Ê» пишутся с акцентом.
- Кавычки «…» (латинские "…" не писать). Апостроф прямой ('), типографского ’ не писать. Перед `: ; ! ?` и внутри « » —
  пробел (обычный: `put` сам заменит его на неразрывный). Десятичная запятая (`§G0,3§!`), процент без пробела (`§G+10%§!`),
  тире — с пробелами.
- Подсказки эффектов короткие, как в французской ваниле («Déverrouille la décision §Y…§!», «Coûte £pol_power §Y50§!»).
- Куски скрипта (`[...]`, `$...$`, `£...`, `§Y…§!`) — как в английском исходнике, без изменений (кроме форм стран, см. ниже).
  Число переносов строки то же. Длина — не больше русской в полтора раза (+10 знаков).

## Герой (без рода и без склонения)

- Имя героя — только подстановкой `[SOV.PUSSR_GetHeroName]` (имя и фамилия) и `[SOV.PUSSR_GetHeroSurname]` (фамилия).
- Перед этими подстановками **не писать «de», «à», «que»** (перед «Alla» получилось бы «de Alla»): перестроить фразу —
  имя подлежащим, дополнением без предлога или после двоеточия, запятой.
- Не делать имя героя подлежащим при слове, которое меняется по роду («a été élu/élue» нельзя): действительный залог,
  «on», «le Voyageur».

## Слова мода

| По-русски | Перевод | Откуда или почему так |
|---|---|---|
| Путешественник | le Voyageur (имя персонажа без артикля: «Voyageur») | Борис 15.12.2026; мужской род как обобщающий |
| Путешественник во времени | le Voyageur du temps (имя-заголовок «Voyageur du temps») | Борис 15.12.2026 |
| герой (в подсказках и описаниях) | le personnage principal | наш |
| Герой СССР (жребий, мало места) | Protagoniste de l'URSS | наш |
| псевдоним | pseudonyme | наш; «Changer de pseudonyme» |
| образ (героя) | apparence | наш; «Changer d'apparence» |
| Секретарь по политической работе | Secrétaire au travail politique | наш |
| молодой теоретик | jeune théoricien du Parti | наш |
| партия (ВКП(б)) | le Parti | с заглавной |
| Интернационал | l'Internationale | наш |
| Коминтерн | le Komintern | ваниль |
| СЭВ | le Comecom | ваниль (так пишет игра) |
| Международные бригады | Brigades internationales | ваниль |
| Политбюро | Politburo | ваниль |
| Верховный Совет | Soviet suprême | ваниль |
| Советы | les soviets | ваниль |
| Госплан | Gosplan (le Gosplan) | ваниль |
| Главнефть | Glavneft | наш |
| Главк (в коротких названиях) | Direction …  («Direction des constructions mécaniques») | наш |
| приоритет (национальный фокус в тексте) | priorité (nationale) | ваниль |
| национальная территория (core) | territoire national | ваниль |
| конструкторское бюро / бюро | bureau d'études / le bureau | наш |
| стенд (опытный) | banc d'essai | наш |
| диспетчерская | (poste de) régulation | наш |
| НКВД | NKVD (le NKVD) | ваниль |
| оппозиция | l'opposition | наш |
| штаб оппозиции | quartier général de l'opposition (коротко «QG de l'opposition») | наш |
| завербовать регион / вербовка | rallier un État / ralliement | наш; регион игры — «État» |
| регион | État | ваниль (state) |
| Сталин провёл террор | la terreur stalinienne | наш |
| Террор в … | Terreur en / au … | наш |
| выслать / изгнать | exiler | наш |
| зиновьевцы / левые / правые | les zinoviévistes / la gauche / la droite | ваниль «zinoviéviste» |
| Московский процесс | procès de Moscou («Premier / Deuxième / Troisième procès de Moscou») | ваниль |
| Десталинизация | Déstalinisation | ваниль |
| культ личности | culte de la personnalité | ваниль |
| политическая паранойя | paranoïa politique | ваниль |
| гражданская война | guerre civile | ваниль |
| глава государства | chef de l'État | наш |
| глава НКВД | chef du NKVD | наш |
| инспекция | inspection | ваниль |
| Подчинение (compliance) | Accommodement | ваниль |
| Сопротивление | Résistance | ваниль |
| командование (ресурс) | puissance de commandement | ваниль |
| политическая власть | poids politique | ваниль |
| армейский / морской / авиационный опыт | expérience terrestre / navale / aérienne | ваниль |
| стабильность / поддержка войны | stabilité / soutien à la guerre | ваниль |
| фабрики (гражданские / военные) | usines civiles / militaires; «использовать фабрики» — usines | ваниль |
| ячейка для строительства | emplacement de construction | ваниль |
| рост эффективности производства | gain de productivité | ваниль |
| макс. эффективность производства | limite de productivité | ваниль |
| ячейки для оперативников | postes d'agents | ваниль |
| прогресс прорыва | progression de percée | ваниль |
| особый проект | projet spécial | ваниль |
| комплекс (сооружение) | complexe | наш |
| прорыв (бой) | percée | ваниль |
| бронебойность | perforation | ваниль |
| надёжность | fiabilité | ваниль |
| стоимость производства | coût de production | ваниль |
| законы об оккупации / вид гарнизона | politique d'occupation / loi d'occupation | ваниль |
| Большой план операций | Grand plan de bataille | ваниль |
| Молниеносная война | Guerre mobile | ваниль |
| Превосходство огневой мощи | Puissance de feu supérieure | ваниль |
| Массированный штурм | Assaut en masse | ваниль |
| взаимодействие родов войск | armes combinées | ваниль |
| учения (военные игры) | manœuvres | ваниль |
| национальный дух | esprit national | ваниль |
| решение / фокус / миссия | décision / objectif (priorité) / mission | ваниль: «national focus» = «priorité nationale»; в подсказках «la priorité §Y…§!» |
| открытое / тайное влияние | influence ouverte / secrète | наш |
| ревизия системы безопасности | audit de sécurité | наш |
| советские военные базы | bases militaires soviétiques | наш |
| выкуп региона | rachat d'un État | наш |
| претензии (на регион) | revendications | наш |
| советизировать экономику | soviétiser l'économie | наш |
| интеграция | intégration | наш |
| народный референдум | référendum populaire | наш |
| парк научно-технической кооперации | parc de coopération scientifique (коротко «parc scientifique») | наш |
| вычислительный центр | centre de calcul | наш |
| комплекс городской инфраструктуры | complexe d'infrastructures urbaines | наш |
| кластер здравоохранения | pôle de santé | наш |
| фабричные комитеты | comités d'usine | наш |
| Общество Солидарности | Société de solidarité | наш |
| Великороссия | Grande Russie | наш |
| Украина / Беларусь | Ukraine / Biélorussie | ваниль |
| Север / Поволжье / Кавказ / Урал / Сибирь / Степь / Дальний Восток | le Nord / la région de la Volga / le Caucase / l'Oural / la Sibérie / la Steppe / l'Extrême-Orient | ваниль / наш |
| Центральная Азия | Asie centrale | ваниль |
| Улан-Батор / Мурманск / Ашхабад | Oulan-Bator / Mourmansk / Achkhabad | ваниль |
| Сталин / Лев Троцкий | Staline / Léon Trotski | ваниль |
| Бухарин / Берия / Томский | Boukharine / Béria / Tomski | ваниль |
| Смирнов / Вознесенский | Smirnov / Voznessenski | ваниль |
| Алла Первомайская, Веньямин Победоносцев, Клод Дымов (герой) | Alla Pervomayskaya, Venyamin Pobedonostsev, Klod Dymov | так имя пишет сама игра (Д-362) |
| Барыков / Крылов / Лебедев / Клубкова | Nikolaï Barykov / Alekseï Krylov / Sergueï Lebedev / Ioulia Kloubkova | как пишет французская ваниль русские имена |
| гражданский рейтинг | note civique | из перевода 15.12.2026 |
| народная поддержка | soutien populaire | из перевода 15.12.2026 |
| обком | comité régional | из перевода 15.12.2026 |
| наркомат / нарком / Совнарком | commissariat / commissaire du peuple / Conseil des commissaires du peuple | из перевода 15.12.2026 |
| союзные республики | républiques de l'Union | из перевода 15.12.2026 |
| ассоциированный член | membre associé | из перевода 15.12.2026 |
| подрывная деятельность | activités subversives | из перевода 15.12.2026 |
| хозрасчёт | autonomie comptable | из перевода 15.12.2026 |
| смена (время / люди) | poste / équipe | из перевода 15.12.2026 |
| энергоблок / теплоэлектроцентраль / котельная | groupe / centrale de cogénération / chaufferie | из перевода 15.12.2026 |
| технопарк | parc technologique | из перевода 15.12.2026 |
| пульт | pupitre | из перевода 15.12.2026 |
| Красный флот / Тихоокеанский флот | la Flotte rouge / la flotte du Pacifique | из перевода 15.12.2026 |
| освоение доктрины (наземной / морской) | maîtrise terrestre / de doctrine navale | из перевода 15.12.2026 |
| узел снабжения | nœud logistique | из перевода 15.12.2026 |
| разбор учений | bilan | из перевода 15.12.2026 |
| «Красные» / «Синие» на манёврах | les « Rouges » / les « Bleus » | из перевода 15.12.2026 |
| Ленинград | Léningrad | ваниль пишет с акцентом |
| флот (род войск) / флот (соединение кораблей) | la Marine / la flotte | ваниль; сверка 15.12.2026 |
| ВВС (род войск) / авиация (самолёты) | l'Armée de l'air / l'aviation | ваниль; сверка 15.12.2026 |
| мнение о нас | opinion à notre égard | ваниль; сверка 15.12.2026 |
| изменится на: | Modifie … ainsi : | ваниль; сверка 15.12.2026 |
| $MODIFIER_…$: (название показателя) | без пробела перед двоеточием: пробел уже в названии | сверка 15.12.2026 |

## Подстановки стран

Французская игра ставит артикль и предлог своими подстановками. **Их можно писать только там, где в английском у этой
области есть `GetNameDef` или `GetAdjective`** (это страна, а не регион). Область `X` — та же, что в английском
(`FROM`, `ROOT`, `FROM.Owner` …). Артикль стоит **только прямо перед** `[X.GetName]` (между ними можно ` §Y`).

| Английский | Французский |
|---|---|
| of X (le gouvernement / les lois / le peuple de X) | `[X.GetDuDelaDelNP] [X.GetName]` → du Japon, de la France, de l'Italie, des États-Unis |
| in X | `[X.GetAuEnANP] [X.GetName]` → au Japon, en France, à Cuba, aux États-Unis |
| to X (кому) | `[X.GetAuAlaAlNP] [X.GetName]` → au / à la / à l' / aux |
| with, against, for, by X | предлог не меняется: `avec [X.GetNameDef]`, `contre`, `pour`, `par` |
| X в начале фразы | `[X.GetNameDefCap]` |
| X — подлежащее или дополнение без предлога | `[X.GetNameDef]` |
| X has rejected / accepted / joined | `[X.GetNameDefCap] [X.GetAOntNP] rejeté` → a / ont (причастие не согласуется) |
| X is …-ed (с être) | `[X.GetNameDefCap] [X.GetEstSontNP] entré[X.GetXENP] …` → est / sont; окончание «», e, s, es |
| X will take / receive / sell | будущее: основа + `[X.GetAOntNP]`: `prendr[X.GetAOntNP]`, `recevr…`, `vendr…` |
| X joins (настоящее, глагол на -er) | `entr[X.GetEEntNP]`, `mèn[X.GetEEntNP]` → e / ent |
| its (муж. род или перед гласной / жен. род / мн. ч.) | `[X.GetSonLeurNP] adhésion`, `[X.GetSaLeurNP] …`, `[X.GetSesLeursNP] …` |
| it (подлежащее во второй части фразы) | `[X.GetIlElleNP]` |
| the [Adj] people / Resistance | `le peuple [X.GetAdjMS]`, `la résistance [X.GetAdjFS]` — не голый `GetAdjective` |
| подпись после двоеточия («…: X») | просто `[X.GetName]`, перед двоеточием пробел |
| субъекты (зависимые страны) | sujets | ваниль |

Страны во множественном числе (États-Unis, Pays-Bas) получаются сами: каждое окончание выбирает форму по стране.
Поэтому любой глагол и причастие при стране-подлежащем — только через эти подстановки.

Где область — регион или город, французские формы запрещены: писать «dans l'État §Y[FROM.GetName]§!», «aux abords de
la capitale, [FROM.Capital.GetName],», чтобы не получить «de Ankara».

## Решения Бориса

- 15.12.2026: клавиатура имени — французская AZERTY с рядом букв и переключением на английскую.
- 15.12.2026: герой — «le Voyageur» (мужской род как обобщающий, как в испанском и португальском).
