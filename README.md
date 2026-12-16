# Progressive USSR

An alternate-history mod for **Hearts of Iron IV** (game version 1.20, the *No Step Back* expansion is required).
Languages: English, Russian, German, French, Spanish, Polish and Brazilian Portuguese.

"Popadantsy" are heroes from the future who end up in the past and set about fixing it. The genre is hugely
popular across the post-Soviet space, in books and on screen alike. So what could you actually do with the Soviet
Union, armed with modern knowledge of economics, management and political theory? This mod offers an entertaining
answer to that question.

It is 1936. Instead of faction fights and the Great Terror, the party is changed from within. Your hero, a
traveller from the future, poses as a young party theorist, becomes Secretary of the Politburo for political work
and, step by step, builds a system where power is earned by knowledge and elections rather than by personal
loyalty to the leader: party exams, a civic rating, a new Constitution, elections from the bottom up — from local
Soviets to the Supreme Soviet. All this time Stalin stays in power and answers the way he knows best: with purges
and terror in the regions.

The hero is yours to make: pick a look — masculine, feminine or artificial — and type a name. Change the alias and
the look as often as you like in the course of the game: it will help you keep the "butterfly effect" under control.

## What is in (version 0.8)

- A new political branch of 10 focuses in place of "Beaten but not defeated" — up to the change of power.
- Your own hero: three looks and any name, both changeable at any moment — the portrait and every icon follow at once.
- The hero as a political advisor (+25% political power) whom Stalin can purge. If that happens, the game is over.
- An opposition headquarters in Moscow or Leningrad and recruitment of regions across the country: four zones with
  different cost, risk and weight.
- Popular, army and navy support depend on which regions are on your side.
- Stalin's terror wherever the opposition is at work, while Stalin goes through his own focuses.
- Recruiting the head of the NKVD, sending oppositionists into exile, a plot against Stalin.
- The finale: elections to the Politburo. The higher your popular support, the better the odds of a bloodless
  change of power — otherwise a civil war, with the country and the army split by your support.
- An "Opposition" map mode.

## What is planned

- Political democratisation: merging the Soviets and the party, the Supreme Soviet, reform of the security services.
- Economic transformation: return of the NEP, trade unions and factory committees, abolition of collective farms.
- Scientific infrastructure: academies of sciences, research centres, technology parks.
- Reforms of the army, navy and air force.
- Diplomatic expansion: reorganisation of the Comintern, integration of allies.

Work in progress: everything after the change of power is yet to come.
Not compatible with mods that change the Soviet focus tree.

## Installing by hand

1. Download this repository into a folder whose path has **Latin letters only**, for example
   `C:\hoi4_mods\progressive_ussr`. With other letters in the path the game lists the mod as enabled but reads
   none of its files.
2. In `Documents\Paradox Interactive\Hearts of Iron IV\mod\` create a file `progressive_ussr.mod`: a copy of
   `descriptor.mod` with one more line, `path="C:/hoi4_mods/progressive_ussr"`.
3. Enable **Progressive USSR** in the launcher and start a new game as the Soviet Union. The branch begins with
   the focus "Development of Critical Theory" at the right edge of the focus tree.

## For developers

The folder `_dev` holds everything used to build and test the mod: sources of the focus branch, zones, texts and
the hero's windows, the build and validation scripts, in-game test scenarios. The notes are in Russian:
[`_dev/README.md`](_dev/README.md). Four vanilla files are overridden as whole files (the game cannot patch them);
they are regenerated from the installed game by `_dev/build.py` and are not edited by hand.

---

# Progressive USSR — по-русски

Мод альтернативной истории для **Hearts of Iron IV** (версия игры 1.20, нужно дополнение *No Step Back*).

Попаданцы — это герои из будущего, которые попадают в прошлое и принимаются его исправлять. Жанр популярен на
постсоветском пространстве и в книгах, и в кино. Что можно сделать с Советским Союзом, имея современные знания
в экономике, менеджменте и политической теории? Этот мод предлагает развлекательный ответ на этот вопрос.

1936 год. Вместо борьбы фракций и Большого террора партию меняют изнутри. Ваш герой — путешественник из будущего
под видом молодого партийного теоретика — становится секретарём Политбюро по политической работе и шаг за шагом
строит систему, в которой власть получают по знаниям и по итогам выборов, а не по личной преданности вождю:
партийные экзамены, гражданский рейтинг, новая Конституция, выборы снизу вверх — от местных Советов до Верховного.
Сталин всё это время остаётся у власти и отвечает так, как умеет: чистками и террором в регионах.

Героя вы создаёте сами: выберите образ — мужественный, женственный или искусственный — и введите имя. Псевдоним и
образ можно менять по ходу игры сколько угодно: это поможет вам контролировать «эффект бабочки».

## Что уже есть (версия 0.8)

- Новая политическая ветка из 10 фокусов на месте ветки «Сокрушены, но не побеждены» — до момента смены власти.
- Свой герой: три образа и любое имя; и то и другое можно сменить в любой момент — портрет и все значки меняются
  сразу.
- Герой — политический советник (+25% политической власти), которого Сталин может подвергнуть чистке. Если это
  случится, игра окончена.
- Штаб оппозиции в Москве или Ленинграде и вербовка регионов по всей стране: четыре зоны с разной ценой, риском
  и весом.
- Народная поддержка и поддержка армии и флота зависят от того, какие регионы за вас.
- Террор Сталина там, где работает оппозиция; параллельно Сталин проводит свои фокусы.
- Вербовка главы НКВД, отправка оппозиционеров в изгнание, заговор против Сталина.
- Развязка: выборы в Политбюро. Чем выше народная поддержка, тем больше шанс бескровной смены власти — иначе
  гражданская война, где страна и армия делятся по вашей поддержке.
- Режим карты «Оппозиция».

## Что планируется

- Политическая демократизация: объединение Советов и партии, Верховный Совет, реформа спецслужб.
- Экономическая трансформация: возврат НЭПа, профсоюзы и фабричные комитеты, упразднение колхозов.
- Научная инфраструктура: академии наук, научные центры, технопарки.
- Реформы армии, флота и авиации.
- Дипломатическая экспансия: реорганизация Коминтерна, интеграция союзников.

Мод в разработке: всё, что идёт после смены власти, ещё не сделано.
Несовместим с модами, которые меняют древо фокусов СССР.

---

Hearts of Iron IV is a game by Paradox Interactive. This is an unofficial fan modification; the overridden game
files contain Paradox's original script with the mod's changes.
