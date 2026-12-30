"""Localisation source of the mod: every key with its Russian and English text side by side.

    py -I -X utf8 _dev/make_loc.py   ->  localisation/russian/PUSSR_l_russian.yml
                                             localisation/english/PUSSR_l_english.yml

Sections are (title, [(key, russian, english), ...]). A line break inside a text is a real line break
in the Python string (make_loc.py turns it into the game's escape).

Style rule (the author, after the first test): effect tooltips stay short, as in vanilla - they name what is
unlocked, the details (where, how much, how it is calculated) show in the decisions themselves.

The hero has no fixed name: the player types an alias and picks a look (male, female, robot). In texts use
    [SOV.PUSSR_GetHeroName]     first name + surname          (HERO below)
    [SOV.PUSSR_GetHeroSurname]  surname only                  (SURNAME below)
Russian: the name cannot be declined, so it only ever stands in the nominative case; no gendered words about
the hero in either language (no "he / him / his", no past tense verbs with the hero as the subject in Russian).
"""
import PUSSR_identity as ID

HERO = '[SOV.PUSSR_GetHeroName]'
SURNAME = '[SOV.PUSSR_GetHeroSurname]'

# key, Russian name, English name, Russian "terror in ...", English "terror in ..."
MACROS = [
    ('ukraine', 'Украина', 'Ukraine', 'в Украине', 'in Ukraine'),
    ('belarus', 'Беларусь', 'Byelorussia', 'в Беларуси', 'in Byelorussia'),
    ('great_russia', 'Великороссия', 'Great Russia', 'в Великороссии', 'in Great Russia'),
    ('north', 'Север', 'the North', 'в Северном регионе', 'in the North'),
    ('volga', 'Поволжье', 'the Volga Region', 'в Поволжье', 'in the Volga Region'),
    ('caucasus', 'Кавказ', 'the Caucasus', 'в Кавказском регионе', 'in the Caucasus'),
    ('urals', 'Урал', 'the Urals', 'в Уральском регионе', 'in the Urals'),
    ('siberia', 'Сибирь', 'Siberia', 'в Сибири', 'in Siberia'),
    ('steppe', 'Степь', 'the Steppe', 'в Степи', 'in the Steppe'),
    ('far_east', 'Дальний Восток', 'the Far East', 'в Дальневосточном регионе', 'in the Far East'),
]

STALIN_FOCUSES = [  # as in _dev/build.py STALIN_MISSIONS
    'the_stalin_constitution', 'the_zinovyevite_terrorist_center', 'the_anti_soviet_trotskyist_center',
    'the_workers_dictatorship', 'the_military_conspiracy', 'socialism_in_one_country',
    'secure_the_administration', 'the_bloc_of_rights_and_trotskyites', 'behead_the_snake',
]
TRIAL_DESC = {  # missions whose description depends on the exile of the defendants (scripted loc)
    'the_zinovyevite_terrorist_center': '[GetPUSSRZinovyeviteTrialDesc]',
    'the_anti_soviet_trotskyist_center': '[GetPUSSRLeftTrialDesc]',
    'the_bloc_of_rights_and_trotskyites': '[GetPUSSRRightTrialDesc]',
}

RECRUIT_NAME_RU = '§WЗавербовать регион§! [FROM.GetName] §W([FROM.GetPUSSRMacroRegion])§!'
RECRUIT_NAME_EN = '§WRecruit§! [FROM.GetName] §W([FROM.GetPUSSRMacroRegion])§!'
RECRUIT_DESC_RU = 'Сторонники оппозиции займут партийные и советские посты в регионе.'
RECRUIT_DESC_EN = 'Supporters of the opposition will take Party and Soviet posts in the region.'

SECTIONS = [
    ('Character and trait', [
        # the name of the character until the player types an alias (then the alias is written into the
        # character as plain text: PUSSR_apply_hero_name_effect)
        ('SOV_PUSSR_traveller', 'Путешественник', 'Traveller'),
        ('PUSSR_secretary_for_political_work', 'Секретарь по политической работе', 'Secretary for Political Work'),
        ('PUSSR_secretary_for_political_work_desc',
         'Секретарь Политбюро по политической работе: партийное просвещение, экзамены и аттестация.',
         'Politburo Secretary for Political Work: Party education, examinations and certification.'),
        # the same post once the hero is the head of state (its bonus: PUSSR_traits.txt)
        ('PUSSR_secretary_for_political_work_leader', 'Секретарь по политической работе',
         'Secretary for Political Work'),
        ('PUSSR_secretary_for_political_work_leader_desc',
         'Секретарь Политбюро по политической работе: партийное просвещение, экзамены и аттестация.',
         'Politburo Secretary for Political Work: Party education, examinations and certification.'),
        ('PUSSR_hero_default', 'Путешественник', 'Traveller'),  # the name until the player types an alias
        # the rulers of the fourth repeated elections of the Politburo (the author's names, 26 December)
        ('PUSSR_strong_manager', 'Крепкий хозяйственник', 'Capable Manager'),
        ('PUSSR_war_hero_leader', 'Герой войны', 'War Hero'),
        # the trait of the hero elected again in a row (the steps: PUSSR_traits.txt)
        ('PUSSR_people_favorite_1', 'Любимец народа', 'Popular Figurehead'),
        ('PUSSR_people_favorite_2', '$PUSSR_people_favorite_1$', '$PUSSR_people_favorite_1$'),
        ('PUSSR_people_favorite_3', '$PUSSR_people_favorite_1$', '$PUSSR_people_favorite_1$'),
        ('PUSSR_people_favorite_4', '$PUSSR_people_favorite_1$', '$PUSSR_people_favorite_1$'),
        ('PUSSR_people_favorite_5', '$PUSSR_people_favorite_1$', '$PUSSR_people_favorite_1$'),
        ('PUSSR_people_favorite_6', '$PUSSR_people_favorite_1$', '$PUSSR_people_favorite_1$'),
        ('PUSSR_people_favorite_7', '$PUSSR_people_favorite_1$', '$PUSSR_people_favorite_1$'),
        ('PUSSR_people_favorite_8', '$PUSSR_people_favorite_1$', '$PUSSR_people_favorite_1$'),
        ('PUSSR_people_favorite_9', '$PUSSR_people_favorite_1$', '$PUSSR_people_favorite_1$'),
        ('PUSSR_people_favorite_10', '$PUSSR_people_favorite_1$', '$PUSSR_people_favorite_1$'),
        ('PUSSR_people_favorite_up_tt',
         'Черта §Y$PUSSR_people_favorite_1$§!: ещё §G+2%§! к приросту политической власти, скорости дивизий и '
         'поддержке войны.',
         'Trait §Y$PUSSR_people_favorite_1$§!: another §G+2%§! to political power gain, division speed and war '
         'support.'),
    ]),

    ('The hero: decisions "Change the alias" and "Change the look"', [
        ('PUSSR_traveller_category', 'Путешественник во времени', 'The Time Traveller'),
        ('PUSSR_traveller_category_desc',
         'Гостю из будущего нельзя примелькаться: псевдонимы и образы приходится время от времени менять — '
         'это помогает держать под контролем «эффект бабочки».\n\nСейчас героя зовут §Y' + HERO + '§!.',
         'A guest from the future must not become a familiar face: aliases and looks have to change from time to '
         'time - it helps to keep the "butterfly effect" under control.\n\nRight now the hero goes by '
         '§Y[SOV.PUSSR_GetHeroName]§!.'),
        ('PUSSR_change_alias', 'Сменить псевдоним', 'Change the Alias'),
        ('PUSSR_change_alias_desc',
         'Путешественнику во времени требуется время от времени менять псевдонимы.',
         'A time traveller has to change aliases from time to time.'),
        ('PUSSR_change_alias_tt',
         'Откроется окно, в котором можно ввести новые имя и фамилию героя.',
         "Opens a window to enter the hero's new first name and surname."),
        ('PUSSR_change_look', 'Сменить образ', 'Change the Look'),
        ('PUSSR_change_look_desc',
         'Новый образ — новая жизнь. Портрет героя и все значки с ним меняются сразу и везде.',
         "A new look, a new life. The hero's portrait and every icon showing it change at once, everywhere."),
        ('PUSSR_change_look_tt',
         'Откроется окно выбора образа героя.',
         "Opens a window to choose the hero's look."),
    ]),

    ('The hero: the look window and the alias window (interface/PUSSR_identity.gui)', [
        ('PUSSR_look_title', 'Образ Путешественника', 'The Look of the Traveller'),
        ('PUSSR_look_hint',
         'Выберите, как выглядит ваш герой. Образ можно сменить в любой момент: решения, раздел '
         '«Путешественник во времени».',
         'Choose what your hero looks like. The look can be changed at any time: Decisions, "The Time Traveller" '
         'category.'),
        ('PUSSR_look_name_1', 'Мужественный', 'Masculine'),
        ('PUSSR_look_name_2', 'Женственный', 'Feminine'),
        ('PUSSR_look_name_3', 'Искусственный', 'Artificial'),
        ('PUSSR_identity_done', 'Готово', 'Done'),
        ('PUSSR_name_title', 'Псевдоним Путешественника', 'The Alias of the Traveller'),
        ('PUSSR_name_hint',
         'Щёлкните по полю и наберите имя и фамилию героя клавишами ниже. Сменить псевдоним можно в любой '
         'момент: решения, раздел «Путешественник во времени».',
         "Click a field and type the hero's first name and surname with the keys below. The alias can be changed "
         'at any time: Decisions, "The Time Traveller" category.'),
        ('PUSSR_name_first_label', 'Имя', 'First name'),
        ('PUSSR_name_last_label', 'Фамилия', 'Surname'),
        ('PUSSR_name_field_tt', 'Щёлкните, чтобы печатать в это поле', 'Click to type into this field'),
        ('PUSSR_kb_first_text', '[SOV.PUSSR_KbFirst]', '[SOV.PUSSR_KbFirst]'),
        ('PUSSR_kb_last_text', '[SOV.PUSSR_KbLast]', '[SOV.PUSSR_KbLast]'),
        ('PUSSR_name_preview', 'В игре: §Y' + HERO + '§!', 'In the game: §Y' + HERO + '§!'),
        ('PUSSR_key_lang_to_native', 'РУС', 'РУС'),   # data of the keyboard: ID.lang_data (German: DE)
        ('PUSSR_key_lang_to_lat', 'ENG', 'ENG'),      # data of the keyboard: ID.lang_data (German: EN)
        ('PUSSR_key_lang_tt', 'Сменить раскладку клавиатуры', 'Switch the keyboard layout'),
        ('PUSSR_key_caps', 'Аа', 'Aa'),
        ('PUSSR_key_caps_tt', 'Сделать следующую букву заглавной или строчной',
         'Make the next letter uppercase or lowercase'),
        ('PUSSR_key_space', 'Пробел', 'Space'),
        ('PUSSR_key_hyphen', '-', '-'),
        ('PUSSR_key_apostrophe', "'", "'"),
        ('PUSSR_key_backspace', 'Стереть', 'Backspace'),
        ('PUSSR_key_clear', 'Очистить', 'Clear'),
        ('PUSSR_kb_caps_line', 'Следующая буква: [SOV.PUSSR_KbCaps]', 'Next letter: [SOV.PUSSR_KbCaps]'),
        ('PUSSR_kb_caps_on', '§Yзаглавная§!', '§Yuppercase§!'),
        ('PUSSR_kb_caps_off', 'строчная', 'lowercase'),
    ]),

    ('The hero: letters of the alias (generated from _dev/src/PUSSR_identity.py)', ID.name_loc_rows()),

    ('Focuses', [
        ('PUSSR_critical_theory', 'Развитие критической теории', 'Development of Critical Theory'),
        ('PUSSR_critical_theory_desc',
         'Марксизм задумывался как критика, а не как катехизис. Молодой партийный теоретик '
         '[SOV.PUSSR_GetHeroName] предлагает вернуть партии её метод: проверять решения аргументом и '
         'результатом, а не верностью вождю. Иосиф Сталин заинтересовался энергией молодого теоретика и '
         'предложением развития теории как рычага обновления партии. Время покажет, одинаково ли понимают '
         '«обновление партии» вождь и новый теоретик.',
         'Marxism was meant to be a critique, not a catechism. The young Party theorist [SOV.PUSSR_GetHeroName] '
         'proposes to give the Party its method back: testing decisions by argument and result, not by loyalty to '
         'the leader. Joseph Stalin has taken an interest in the energy of the young theorist and in the idea of '
         'theory as a lever for renewing the Party. Time will tell whether the leader and the new theorist mean '
         'the same thing by "renewing the Party".'),
        ('PUSSR_lead_ideological_apparatus', 'Возглавить идеологический аппарат партии',
         'Take Charge of the Party\'s Ideological Apparatus'),
        ('PUSSR_lead_ideological_apparatus_desc',
         'Идеологическое крыло партии — агитпроп, партийные школы, печать — получит единого руководителя и '
         'кодекс партийного просвещения. Сталин доволен новой критической теорией социализма: по его '
         'поручению идеологический аппарат партии возглавит [SOV.PUSSR_GetHeroSurname], а работа аппарата '
         'будет выстроена вокруг новой теории. Пришло время начинать работу на местах.',
         'The ideological wing of the Party - agitprop, Party schools, the press - gets a single head and a code '
         'of Party education. Stalin is pleased with the new critical theory of socialism: on his orders '
         "[SOV.PUSSR_GetHeroSurname] takes charge of the Party's ideological apparatus and builds its work around "
         'the new theory. It is time to start working on the ground.'),
        ('PUSSR_infiltrate_the_nkvd', 'Внедриться в НКВД', 'Infiltrate the NKVD'),
        ('PUSSR_infiltrate_the_nkvd_desc',
         'Пока органы принадлежат одному человеку, любая дискуссия в партии кончается на Лубянке. '
         'Политическая работа среди чекистов и свои люди в наркомате дадут нам глаза и уши — а со временем '
         'и самого наркома.',
         'As long as the security organs belong to one man, every debate in the Party ends in the Lubyanka. '
         'Political work among the Chekists and our own people in the commissariat will give us eyes and ears - '
         "and, in time, the People's Commissar himself."),
        ('PUSSR_standard_party_exam', 'Стандартный партийный экзамен', 'Standard Party Exam'),
        ('PUSSR_standard_party_exam_desc',
         'В партию будут принимать по единому экзамену, а действующие члены пройдут аттестацию. Экзамены '
         'принимают наши люди: в каждом обкоме появляются те, кто обязан своим положением знаниям, а не '
         'покровителю. Организация экзаменов поручена нам, но Сталин будет проводить личные инспекции.',
         'Admission to the Party will be by a single exam, and current members will undergo certification. The '
         'exams are administered by our people: every regional committee gets members who owe their position to '
         'knowledge, not to a patron. Organizing the exams is entrusted to us, but Stalin will carry out personal '
         'inspections.'),
        ('PUSSR_political_purge_campaign', 'Кампания политических чисток', 'Campaign of Political Purges'),
        ('PUSSR_political_purge_campaign_desc',
         'Если проверки неизбежны, лучше возглавить их самим. Секретариат по политической работе берёт '
         'на себя инспекции администрации, армии, флота и авиации: вождь видит бдительность, а мы решаем, '
         'куда смотрит проверяющий.',
         'If inspections are inevitable, it is better to lead them ourselves. The Secretariat for Political Work '
         'takes over the inspections of the administration, the army, the navy and the air force: the leader sees '
         'vigilance, and we decide where the inspector looks.'),
        ('PUSSR_civic_rating', 'Гражданский рейтинг', 'Civic Rating'),
        ('PUSSR_civic_rating_desc',
         'Партийная карьера больше не зависит от личной преданности, а определяется гражданским рейтингом. '
         'Рейтинг будет определяться по результатам экзамена, а также по обновляемому списку заслуг, включая '
         'выполнение спускаемых планов. Какой рейтинг нужен для выборов и назначений, '
         'мы определим для каждой должности.',
         'A Party career no longer depends on personal devotion: it is determined by the civic rating. The rating '
         'follows from the exam results and from a running record of merits, including the fulfillment of the '
         'plans handed down. What rating is needed to stand for election or to be appointed, we will set post by post.'),
        ('PUSSR_new_constitution_draft', 'Новый проект Конституции', 'New Draft of the Constitution'),
        ('PUSSR_new_constitution_draft_desc',
         'Наш проект объединяет Советы и партию: Верховный Совет становится высшим законодательным '
         'органом, а Политбюро — исполнительной властью, которую Совет избирает и может отозвать. '
         'Проект обсуждают по всей стране — и с ним обсуждают нас.',
         'Our draft unites the Soviets and the Party: the Supreme Soviet becomes the highest legislative body and '
         'the Politburo the executive power, which the Soviet elects and can recall. The draft is discussed all '
         'over the country - and so are we.'),
        ('PUSSR_local_and_regional_elections', 'Местные и региональные выборы', 'Local and Regional Elections'),
        ('PUSSR_local_and_regional_elections_desc',
         'Выборы идут снизу вверх: сначала городские и районные Советы, затем областные. В каждых выборах '
         'обязательно участвуют два и более кандидата, и каждый, кто проходит по критериям рейтинга, '
         'вправе выдвинуться сам. В исполкомах оказываются люди, которым есть что терять вместе с нами. '
         'В Кремле это замечают.',
         'The elections go from the bottom up: first the town and district Soviets, then the regional ones. '
         'Every election must have two or more candidates, and anyone who meets the rating criteria may '
         'nominate themselves. The executive committees fill with people who have something to lose '
         'together with us. The Kremlin takes notice.'),
        ('PUSSR_conspiracy_against_stalin', 'Заговор против Сталина', 'Conspiracy Against '
                                                                                          'Stalin'),
        ('PUSSR_conspiracy_against_stalin_desc',
         'Не все в нашем кругу верят, что Сталин уступит власть съезду или Совету. Свои люди в НКВД '
         'готовы на крайнюю меру. Чем шире поддержка в стране, тем больше шансов, что у исполнителей не '
         'дрогнет рука — и что их не выдадут.',
         'Not everyone in our circle believes that Stalin will yield power to a congress or a Soviet. Our people '
         'in the NKVD are ready for extreme measures. The wider our support in the country, the better the odds '
         'that those who carry them out will not flinch - and will not be betrayed.'),
        ('PUSSR_supreme_soviet_elections', 'Выборы в Верховный Совет', 'Elections to the Supreme Soviet'),
        ('PUSSR_supreme_soviet_elections_desc',
         'Третий, союзный этап выборов. Новый Верховный Совет первым делом изберёт Политбюро — и '
         'решит, кто возглавит страну. Сталин либо подчинится Совету, либо поднимет против Совета тех, '
         'кто ещё верен вождю.',
         'The third, all-Union stage of the elections. The first thing the new Supreme Soviet does is elect '
         'the Politburo - and decide who leads the country. Stalin will either submit to the Soviet or '
         'raise against it those who are still loyal to him.'),
        ('PUSSR_denounce_personality_cult', 'Осудить культ личности', 'Denounce the Cult of Personality'),
        ('PUSSR_denounce_personality_cult_desc',
         'Портреты сняты, но привычка ждать указаний от одного человека осталась. Доклад о культе личности '
         'прочтут на открытом заседании и напечатают в газетах: страна должна узнать, что делалось от её '
         'имени, и больше не называть города в честь живых вождей.',
         'The portraits are down, but the habit of waiting for orders from one man remains. The report on the '
         'cult of personality will be read at an open session and printed in the newspapers: the country must '
         'learn what was done in its name and stop naming cities after living leaders.'),
        ('PUSSR_civilian_control_of_nkvd', 'Гражданский контроль НКВД', 'Civilian Control of the NKVD'),
        ('PUSSR_civilian_control_of_nkvd_desc',
         'Органы безопасности отчитываются перед комиссией Верховного Совета, а дела о «троцкистском '
         'заговоре» пересматриваются и закрываются. Те, кого выслали или вынудили молчать, могут вернуться '
         'к работе.',
         'The security organs now report to a commission of the Supreme Soviet, and the "Trotskyist plot" cases '
         'are reviewed and closed. Those who were exiled or forced into silence may return to work.'),
        ('PUSSR_adopt_new_constitution', 'Принять новую Конституцию Союза', 'Adopt the New Constitution of the Union'),
        ('PUSSR_adopt_new_constitution_desc',
         'Верховный Совет утвердил весь пакет политических реформ. Право избираться определяется по '
         'гражданскому рейтингу. Политбюро и его Председатель избираются на первом заседании Верховного '
         'Совета и возглавляют Совет Министров. Верховный Совет обладает правом импичмента Политбюро. '
         'Председатель Политбюро становится главой Партии. За Партией закрепляется роль определения '
         'идеологического курса и системы гражданского рейтинга, а также политического просвещения.',
         'The Supreme Soviet has approved the whole package of political reforms. The right to stand for election '
         'is determined by the civic rating. The Politburo and its Chairman are elected at the first session of '
         'the Supreme Soviet and head the Council of Ministers. The Supreme Soviet has the right to impeach the '
         'Politburo. The Chairman of the Politburo becomes the head of the Party. The Party is entrusted with '
         'setting the ideological course, political education and the civic rating system.'),
        ('PUSSR_international_investments', 'Инвестиции Интернационала', 'Investments of the International'),
        ('PUSSR_international_investments_desc',
         'Коммунисты и сочувствующие рабочие всего мира готовы поддержать первое государство рабочих не '
         'только словом. Собранные ими средства пойдут на оружие и новые заводы.',
         'Communists and sympathetic workers the world over are ready to back the first workers\' state with '
         'more than words. The money they raise will buy weapons and build new factories.'),
        ('PUSSR_international_investments_idea', 'Инвестиции Интернационала', 'Investments of the International'),
        ('PUSSR_international_investments_idea_desc',
         'Средства братских партий идут на нашу промышленность.',
         'Funds from our sister parties are flowing into our industry.'),
        ('PUSSR_restoration_and_development_idea',
         '$SOV_restoration_and_development_idea$', '$SOV_restoration_and_development_idea$'),
        ('PUSSR_restoration_and_development_idea_desc',
         '$SOV_restoration_and_development_desc$', '$SOV_restoration_and_development_desc$'),
        ('PUSSR_vanguard_of_the_true_revolution',
         '$SOV_the_vanguard_of_the_true_revolution$', '$SOV_the_vanguard_of_the_true_revolution$'),
        ('PUSSR_vanguard_of_the_true_revolution_desc',
         '$SOV_the_vanguard_of_the_true_revolution_desc$', '$SOV_the_vanguard_of_the_true_revolution_desc$'),
    ]),

    ('National spirits: steps of the vanilla Home of the Revolution', [
        ('PUSSR_home_of_revolution_start', '$home_of_revolution$', '$home_of_revolution$'),
        ('PUSSR_home_of_revolution_start_desc', '$home_of_revolution_desc$', '$home_of_revolution_desc$'),
        ('PUSSR_home_of_revolution_exam', '$home_of_revolution$', '$home_of_revolution$'),
        ('PUSSR_home_of_revolution_exam_desc', '$home_of_revolution_desc$', '$home_of_revolution_desc$'),
        ('PUSSR_home_of_revolution_rating', '$home_of_revolution$', '$home_of_revolution$'),
        ('PUSSR_home_of_revolution_rating_desc', '$home_of_revolution_desc$', '$home_of_revolution_desc$'),
        ('PUSSR_home_of_revolution_1', '$home_of_revolution$', '$home_of_revolution$'),
        ('PUSSR_home_of_revolution_1_desc',
         'Товарищи, мы одолели контрреволюционеров и перешли к мирной жизни. Нам нужно помнить, что главной '
         'целью Революции была и является свобода и власть народа! Пора прекратить поиск внутренних врагов и '
         'заняться укреплением советской демократии! Мы построим образцовое социалистическое общество в '
         'Советском Союзе и будем укреплять связи с коммунистическими партиями всего мира.',
         'Comrades, we have overcome the counter-revolutionaries and turned to peaceful life. We must remember '
         'that the main goal of the Revolution was and remains freedom and the power of the people! It is time '
         'to stop searching for enemies within and to strengthen Soviet democracy! We will build an exemplary '
         'socialist society in the Soviet Union and strengthen our ties with communist parties all over the world.'),
        ('PUSSR_home_of_revolution_2', '$home_of_revolution$', '$home_of_revolution$'),
        ('PUSSR_home_of_revolution_2_desc', '$PUSSR_home_of_revolution_1_desc$', '$PUSSR_home_of_revolution_1_desc$'),
        ('PUSSR_home_of_revolution_3', '$home_of_revolution$', '$home_of_revolution$'),
        ('PUSSR_home_of_revolution_3_desc', '$PUSSR_home_of_revolution_1_desc$', '$PUSSR_home_of_revolution_1_desc$'),
        ('PUSSR_home_of_revolution_4', '$home_of_revolution$', '$home_of_revolution$'),
        ('PUSSR_home_of_revolution_4_desc', '$PUSSR_home_of_revolution_1_desc$', '$PUSSR_home_of_revolution_1_desc$'),
    ]),

    ('Focus tooltips (short, as in vanilla)', [
        ('PUSSR_hero_advisor_available_tt',
         'Политический советник §Y[SOV.PUSSR_GetHeroName]§! теперь доступен для назначения.',
         'The political advisor §Y[SOV.PUSSR_GetHeroName]§! is now available for hire.'),
        ('PUSSR_hq_unlocked_tt',
         'Открывает решение §YСоздать штаб оппозиции§!.',
         'Unlocks the decision §YCreate Opposition HQ§!.'),
        ('PUSSR_skip_stalin_constitution_tt',
         'Сталин §Gпропустит§! фокус §YСталинская конституция§!.',
         'Stalin will §Gskip§! the focus §YStalin Constitution§!.'),
        ('PUSSR_nkvd_recruitment_unlocked_tt',
         'Открывает решение §YЗавербовать главу НКВД§! и решения по тайной высылке в изгнание '
         'противников Сталина.',
         "Unlocks the decision §YRecruit the Head of the NKVD§! and the decisions to secretly exile Stalin's "
         'opponents.'),
        ('PUSSR_expand_nkvd_unlocked_tt',
         'Открывает решение §Y$SOV_expand_nkvd_opposition$§!.',
         'Unlocks the decision §Y$SOV_expand_nkvd_opposition$§!.'),
        ('PUSSR_nkvd_heads_civil_war_tt',
         'Глава НКВД переходит на сторону оппозиции в случае гражданской войны.',
         'The head of the NKVD sides with the opposition in case of a civil war.'),
        ('PUSSR_nkvd_template_unlocked_tt',
         'Шаблон дивизий НКВД можно §Yизменять и удалять§!.',
         'The NKVD division template can be §Yedited and deleted§!.'),
        ('PUSSR_recruitment_unlocked_tt',
         'Открывает §Yвербовку регионов§!.',
         'Unlocks §Ystate recruitment§!.'),
        ('PUSSR_inspections_unlocked_tt',
         'Открывает решения §YИнспекция в администрации§!, §YИнспекция в армии§!, §YИнспекция на флоте§! '
         'и §YИнспекция в ВВС§!.',
         'Unlocks the decisions §YInspection of the Administration§!, §YInspection of the Army§!, §YInspection of '
         'the Navy§! and §YInspection of the Air Force§!.'),
        ('PUSSR_add_five_random_regions_tt',
         '§Y5§! случайных регионов, прилегающих к территории оппозиции, переходят под её контроль.',
         '§Y5§! random states bordering opposition territory come under opposition control.'),
        ('PUSSR_add_ten_random_regions_tt',
         '§Y10§! случайных регионов, прилегающих к территории оппозиции, переходят под её контроль.',
         '§Y10§! random states bordering opposition territory come under opposition control.'),
        ('PUSSR_centre_advisors_civil_war_tt',
         'Политические советники Центра переходят на сторону оппозиции в случае гражданской войны.',
         'The political advisors of the Center side with the opposition in case of a civil war.'),
        ('PUSSR_assassination_unlocked_tt',
         'Открывает решение §YУбить Сталина§!.',
         'Unlocks the decision §YEliminate Stalin§!.'),
        ('PUSSR_politburo_elections_unlocked_tt',
         'Через §Y3§! дня пройдут §Yвыборы в Политбюро§!.',
         'The §YPolitburo elections§! will take place in §Y3§! days.'),
        ('PUSSR_elections_every_4_years_tt',
         'Затем выборы в Политбюро проходят каждые §Y4§! года.',
         'After that the Politburo elections take place every §Y4§! years.'),
        ('PUSSR_destalinization_tt',
         'Запускает событие §Y$pussr.30.t$§!.',
         'Starts the event §Y$pussr.30.t$§!.'),
        ('PUSSR_stalin_removed_tt',
         'Сталин отстранён от власти',
         'Stalin is removed from power'),
        ('PUSSR_brigades_disbanded_tt',
         'Международные бригады будут распущены по окончании гражданской войны.',
         'The International Brigades will be disbanded when the civil war ends.'),
        ('PUSSR_new_power_established_tt',
         'Сталин отстранён от власти, в стране нет гражданской войны',
         'Stalin is removed from power and there is no civil war in the country'),
        ('PUSSR_leader_stays_tt', 'Глава государства не меняется.', 'The head of state stays the same.'),
    ]),

    ('Effect tooltips', [
        ('PUSSR_paranoia_plus_15_tt', 'Политическая паранойя: §R+15§!', 'Political Paranoia: §R+15§!'),
        ('PUSSR_paranoia_plus_1_tt', 'Политическая паранойя: §R+1§!', 'Political Paranoia: §R+1§!'),
        ('PUSSR_paranoia_minus_25_tt', 'Политическая паранойя: §G-25§!', 'Political Paranoia: §G-25§!'),
        ('PUSSR_increase_army_support_small_tt',
         'Поддержка оппозиции в армии может вырасти.',
         'Opposition support in the army may grow.'),
        ('PUSSR_increase_navy_support_small_tt',
         'Поддержка оппозиции на флоте может вырасти.',
         'Opposition support in the navy may grow.'),
        ('PUSSR_decrease_army_support_tt', 'Поддержка оппозиции в армии: §R-2%§!',
         'Opposition support in the army: §R-2%§!'),
        ('PUSSR_decrease_navy_support_tt', 'Поддержка оппозиции на флоте: §R-2%§!',
         'Opposition support in the navy: §R-2%§!'),
        ('PUSSR_inspection_general_accused_tt', 'Произойдет событие «§YГенерал обвиняется в измене§!».',
         "Gets event '§YGeneral Accused of Treason§!'."),
        ('PUSSR_inspection_general_accuses_tt', 'Произойдет событие «§YГенерал обвиняет генерала§!».',
         "Gets event '§YGeneral Accuses General§!'."),
        ('PUSSR_inspection_admiral_accused_tt', 'Произойдет событие «§YАдмирал обвиняется в измене§!».',
         "Gets event '§YAdmiral Accused of Treason§!'."),
        ('PUSSR_inspection_popular_support_tt', 'Народная поддержка оппозиции: §G+2%§!',
         'Popular support for the opposition: §G+2%§!'),
        ('PUSSR_inspection_army_support_tt', 'Поддержка оппозиции в армии: §G+2%§!',
         'Opposition support in the army: §G+2%§!'),
        ('PUSSR_inspection_navy_support_tt', 'Поддержка оппозиции на флоте: §G+2%§!',
         'Opposition support in the navy: §G+2%§!'),
        ('PUSSR_inspection_air_support_tt', 'Поддержка оппозиции в ВВС: §G+2%§!',
         'Opposition support in the air force: §G+2%§!'),
        ('PUSSR_expand_nkvd_tt',
         'Добавляет пять дивизий НКВД, которые останутся с оппозицией в случае гражданской войны.',
         'Adds five NKVD divisions that will stay with the opposition in case of a civil war.'),
        ('PUSSR_game_over_tt',
         '§R[SOV.PUSSR_GetHeroName] — жертва чистки. Игра окончена:§! страна остаётся под властью Сталина.',
         '§R[SOV.PUSSR_GetHeroName] falls victim to the purge. The game is over:§! the country stays under '
         "Stalin's rule."),
        ('PUSSR_civil_war_tt',
         'Сталинистам отходят все регионы вне территории оппозиции. Вооружённые силы делятся по уровню '
         'поддержки оппозиции.',
         'The Stalinists get every state outside opposition territory. The armed forces split according to their '
         'support for the opposition.'),
        ('PUSSR_elections_chance_tt',
         'Шанс бескровной смены власти равен народной поддержке: §Y[SOV.PUSSR_GetPopularSupport]%§!. '
         'Иначе начнётся §Rгражданская война§!.',
         'The chance of a bloodless change of power equals popular support: §Y[SOV.PUSSR_GetPopularSupport]%§!. '
         'Otherwise a §Rcivil war§! begins.'),
        ('PUSSR_elections_stalin_dead_tt',
         'Главой государства становится §Y[SOV.PUSSR_GetHeroName]§!',
         '§Y[SOV.PUSSR_GetHeroName]§! becomes head of state'),
    ]),

    ('Trigger tooltips', [
        ('PUSSR_coup_not_started_tt', 'Выборы в Политбюро ещё не состоялись',
         'The Politburo elections have not taken place yet'),
        ('PUSSR_has_hq_tt', 'Создан §Yштаб оппозиции§!', 'The §Yopposition headquarters§! is created'),
        ('PUSSR_has_recruited_nkvd_head_tt', 'Действующий §Yглава НКВД§! завербован оппозицией',
         'The current §Yhead of the NKVD§! has been recruited by the opposition'),
        ('PUSSR_hq_not_chosen_tt', 'Штаб ещё не создаётся в другом городе (он может быть только один)',
         'No headquarters is being set up in another city (there can be only one)'),
        ('PUSSR_one_recruitment_at_a_time_tt', 'Сейчас не идёт вербовка в другом регионе (за раз — только один)',
         'No other state is being recruited right now (one at a time)'),
        ('PUSSR_one_exile_at_a_time_tt', 'Сейчас не идёт высылка другой группы (за раз — только одна)',
         'No other group is being sent into exile right now (one at a time)'),
        ('PUSSR_state_no_opposition_yet_tt', 'Регион ещё не завербован, и вербовка в нём не идёт',
         'The state has not been recruited and is not being recruited'),
        ('PUSSR_state_no_terror_tt', 'Сталин не проводил в регионе террор',
         'Stalin has not carried out terror in the state'),
        ('PUSSR_state_borders_opposition_tt', 'Регион граничит со штабом или с завербованными регионами',
         'The state borders the headquarters or recruited states'),
        ('PUSSR_hq_marker_tt', 'Штаб оппозиции уже работает', 'The opposition headquarters is already at work'),
        ('PUSSR_opposition_marker_tt', 'Регион уже на стороне оппозиции', 'The state already backs the opposition'),
        ('PUSSR_terror_marker_tt', 'Сталин провёл в регионе террор: завербовать его нельзя',
         'Stalin has carried out terror here: the state cannot be recruited'),
    ]),

    ('Decision category', [
        ('PUSSR_opposition_category', 'Оппозиция', 'The Opposition'),
        ('PUSSR_opposition_category_desc',
         'Оппозиция, которую ведёт §Y[SOV.PUSSR_GetHeroName]§!, готовит смену руководства '
         'партии.\n\nНародная поддержка: §Y[SOV.PUSSR_GetPopularSupport]%§!\nПоддержка армии: '
         '§Y[SOV.PUSSR_GetArmySupport]§!\nПоддержка флота: §Y[SOV.PUSSR_GetNavySupport]§!\nПоддержка ВВС: '
         '§Y[SOV.PUSSR_GetAirSupport]§!',
         'The opposition led by §Y[SOV.PUSSR_GetHeroName]§! is preparing a change in the Party leadership.\n\n'
         'Popular support: §Y[SOV.PUSSR_GetPopularSupport]%§!\nArmy support: §Y[SOV.PUSSR_GetArmySupport]§!\nNavy '
         'support: §Y[SOV.PUSSR_GetNavySupport]§!\nAir force support: §Y[SOV.PUSSR_GetAirSupport]§!'),
        ('PUSSR_popular_support_whole', '[?SOV.PUSSR_popular_support|0]', '[?SOV.PUSSR_popular_support|0]'),
        ('PUSSR_popular_support_tenths', '[?SOV.PUSSR_popular_support|1]', '[?SOV.PUSSR_popular_support|1]'),
        ('PUSSR_army_support_whole', '[?SOV.PUSSR_army_support|%0]', '[?SOV.PUSSR_army_support|%0]'),
        ('PUSSR_army_support_tenths', '[?SOV.PUSSR_army_support|%1]', '[?SOV.PUSSR_army_support|%1]'),
        ('PUSSR_navy_support_whole', '[?SOV.PUSSR_navy_support|%0]', '[?SOV.PUSSR_navy_support|%0]'),
        ('PUSSR_navy_support_tenths', '[?SOV.PUSSR_navy_support|%1]', '[?SOV.PUSSR_navy_support|%1]'),
        ('PUSSR_air_support_whole', '[?SOV.PUSSR_air_support|%0]', '[?SOV.PUSSR_air_support|%0]'),
        ('PUSSR_air_support_tenths', '[?SOV.PUSSR_air_support|%1]', '[?SOV.PUSSR_air_support|%1]'),
    ]),

    ('Decisions: headquarters', [
        ('PUSSR_create_hq_moscow', 'Создать штаб оппозиции в Москве', 'Create '
                                                                                                 'Opposition HQ in '
                                                                                                 'Moscow'),
        ('PUSSR_create_hq_moscow_desc',
         'Столичный аппарат, наркоматы и редакции центральных газет — всё под рукой. И Лубянка тоже.',
         'The apparatus of the capital, the commissariats and the central newspapers - everything is at '
         'hand. So is the Lubyanka.'),
        ('PUSSR_create_hq_leningrad', 'Создать штаб оппозиции в Ленинграде',
         'Create Opposition HQ in Leningrad'),
        ('PUSSR_create_hq_leningrad_desc',
         'Колыбель революции и вторая парторганизация страны — подальше от Кремля и ближе к флоту.',
         "The cradle of the revolution and the country's second Party organization - farther from the Kremlin and "
         'closer to the fleet.'),
        ('PUSSR_create_hq_tt',
         'В регионе §Y[FROM.GetName]§! начинает работу §Yштаб оппозиции§!.',
         'The §Yopposition headquarters§! starts working in §Y[FROM.GetName]§!.'),
        ('PUSSR_hq_marker', '§WШтаб оппозиции:§! [?PUSSR_hq_state.GetName]',
         '§WOpposition Headquarters:§! [?PUSSR_hq_state.GetName]'),
        ('PUSSR_hq_marker_desc',
         'Отсюда оппозиция ведёт свою работу.',
         'The opposition runs its work from here.'),
    ]),

    ('Decisions: recruitment (one decision per zone, same texts)', [
        ('PUSSR_recruit_state_red', RECRUIT_NAME_RU, RECRUIT_NAME_EN),
        ('PUSSR_recruit_state_red_desc', RECRUIT_DESC_RU, RECRUIT_DESC_EN),
        ('PUSSR_recruit_state_yellow', RECRUIT_NAME_RU, RECRUIT_NAME_EN),
        ('PUSSR_recruit_state_yellow_desc', RECRUIT_DESC_RU, RECRUIT_DESC_EN),
        ('PUSSR_recruit_state_green', RECRUIT_NAME_RU, RECRUIT_NAME_EN),
        ('PUSSR_recruit_state_green_desc', RECRUIT_DESC_RU, RECRUIT_DESC_EN),
        ('PUSSR_recruit_state_blue', RECRUIT_NAME_RU, RECRUIT_NAME_EN),
        ('PUSSR_recruit_state_blue_desc', RECRUIT_DESC_RU, RECRUIT_DESC_EN),
        ('PUSSR_recruit_state_tt',
         'Регион §Y[FROM.GetName]§! переходит под контроль оппозиции.',
         '§Y[FROM.GetName]§! comes under the control of the opposition.'),
        ('PUSSR_macro_none', 'СССР', 'USSR'),
    ] + [('PUSSR_macro_%s' % k, ru, en) for k, ru, en, ru_in, en_in in MACROS]),

    ('Decisions: Stalin\'s terror', sum([[
        ('PUSSR_terror_%s' % k, 'Террор %s' % ru_in, 'Terror %s' % en_in),
        ('PUSSR_terror_%s_desc' % k,
         'НКВД взялся за регионы: массовые аресты и допросы возвращают Сталину лояльность местных '
         'парторганизаций.',
         'The NKVD has turned to the regions: mass arrests and interrogations bring the local Party '
         'organizations back to Stalin.'),
        ('PUSSR_terror_%s_tt' % k,
         'Один свободный регион (%s) больше нельзя будет завербовать.' % ru,
         'One unrecruited state in %s is now closed to recruitment.' % en),
    ] for k, ru, en, ru_in, en_in in MACROS], []) + [
        ('PUSSR_opposition_marker', '§WОппозиция:§! [FROM.GetName]', '§WOpposition:§! [FROM.GetName]'),
        ('PUSSR_opposition_marker_desc', 'Местная парторганизация на нашей стороне.',
         'The local Party organization is on our side.'),
        ('PUSSR_terror_marker', '§WТеррор Сталина:§! [FROM.GetName]', "§WStalin's Terror:§! "
                                                                                     '[FROM.GetName]'),
        ('PUSSR_terror_marker_desc',
         'Местная парторганизация разгромлена, уцелевшие боятся собственной тени.',
         'The local Party organization is crushed; the survivors are afraid of their own shadows.'),
    ]),

    ("Decisions: Stalin's focus missions (copies of the vanilla ones, vanilla texts)", sum([[
        ('PUSSR_stalin_%s_mission' % k, '$SOV_%s_mission$' % k, '$SOV_%s_mission$' % k),
        ('PUSSR_stalin_%s_mission_desc' % k,
         TRIAL_DESC.get(k, '$SOV_%s_mission_desc$' % k),
         TRIAL_DESC.get(k, '$SOV_%s_mission_desc$' % k)),
    ] for k in STALIN_FOCUSES], []) + [
        ('PUSSR_left_trial_desc_exiled',
         '$SOV_the_anti_soviet_trotskyist_center_mission_desc$\n\nГлавные обвиняемые уже за границей. '
         'Сталин всё равно доведёт дело до конца: под удар попадут рядовые члены партии.',
         '$SOV_the_anti_soviet_trotskyist_center_mission_desc$\n\nThe main defendants are already abroad. Stalin '
         'will see the case through all the same: the blow will fall on rank-and-file Party members.'),
        ('PUSSR_right_trial_desc_exiled',
         '$SOV_the_bloc_of_rights_and_trotskyites_mission_desc$\n\nГлавные обвиняемые уже за границей. '
         'Сталин всё равно доведёт дело до конца: под удар попадут рядовые члены партии.',
         '$SOV_the_bloc_of_rights_and_trotskyites_mission_desc$\n\nThe main defendants are already abroad. Stalin '
         'will see the case through all the same: the blow will fall on rank-and-file Party members.'),
        ('PUSSR_trial_in_absentia_tt',
         'Главные обвиняемые в изгнании: процесс пройдёт без них.',
         'The main defendants are in exile: the trial will be held without them.'),
        ('PUSSR_zinovyevite_trial_desc_exiled',
         '$SOV_the_zinovyevite_terrorist_center_mission_desc$\n\nГлавари зиновьевцев уже за границей. '
         'Сталин всё равно доведёт дело до конца: под удар попадут члены ленинградского обкома и рядовые '
         'члены партии.',
         '$SOV_the_zinovyevite_terrorist_center_mission_desc$\n\nThe Zinovyevite ringleaders are already abroad. '
         'Stalin will see the case through all the same: the blow will fall on members of the Leningrad regional '
         'committee and rank-and-file Party members.'),
    ]),

    ('Decisions: NKVD and exile', [
        ('PUSSR_recruit_nkvd_yagoda', '$SOV_the_head_of_the_nkvd_yagoda$', '$SOV_the_head_of_the_nkvd_yagoda$'),
        ('PUSSR_recruit_nkvd_yagoda_desc',
         '$SOV_genrikh_yagoda$ чувствует, что его время уходит. С ним можно договориться — ему есть '
         'что терять.',
         '$SOV_genrikh_yagoda$ feels that his time is running out. A deal is possible - he has a lot to lose.'),
        ('PUSSR_recruit_nkvd_yezhov', '$SOV_the_head_of_the_nkvd_yezhov$', '$SOV_the_head_of_the_nkvd_yezhov$'),
        ('PUSSR_recruit_nkvd_yezhov_desc',
         '$SOV_nikolay_yezhov$ предан вождю, но знает, чем кончили его предшественники. Убедить его '
         'будет долго и опасно.',
         '$SOV_nikolay_yezhov$ is devoted to the leader, but he knows what became of his predecessors. Winning him '
         'over will be slow and dangerous.'),
        ('PUSSR_recruit_nkvd_head_tt',
         'Глава НКВД §Gзавербован оппозицией§!.',
         'The head of the NKVD is §Grecruited by the opposition§!.'),
        ('PUSSR_expand_nkvd', '$SOV_expand_nkvd_opposition$', '$SOV_expand_nkvd_opposition$'),
        ('PUSSR_expand_nkvd_desc', '$SOV_expand_nkvd_opposition_desc$', '$SOV_expand_nkvd_opposition_desc$'),
        ('PUSSR_exile_zinovyevites', 'Тайно выслать зиновьевцев', 'Secretly Exile the Zinovyevites'),
        ('PUSSR_exile_zinovyevites_desc',
         'Сталин готовит процесс «зиновьевского троцкистского центра». Наш человек в НКВД может '
         'устроить обвиняемым тихий отъезд за границу.',
         'Stalin is preparing the trial of the "Zinovyevite Terrorist Center". Our man in the NKVD can arrange a '
         'quiet departure abroad for the defendants.'),
        ('PUSSR_exile_zinovyevites_tt',
         '§YЗиновьев§!, §YКаменев§!, §YСмирнов§!, §YСокольников§! и §YШляпников§! — те из них, кого ещё не '
         'коснулась чистка, — отправляются в изгнание: их §Gнельзя подвергнуть чистке§!.',
         '§YZinovyev§!, §YKamenev§!, §YSmirnov§!, §YSokolnikov§! and §YShlyapnikov§! - those not yet purged - go '
         'into exile: they §Gcannot be purged§!.'),
        ('PUSSR_exile_left', 'Тайно выслать левых', 'Secretly Exile the Left'),
        ('PUSSR_exile_left_desc',
         'Бывшие троцкисты — следующие в списке. Высылка спасёт их от процесса «антисоветского '
         'троцкистского центра».',
         'The former Trotskyists are next on the list. Exile will save them from the trial of the "Anti-Soviet '
         'Trotskyist Center".'),
        ('PUSSR_exile_left_tt',
         '§YРадек§!, §YСмилга§!, §YПреображенский§!, §YРютин§! и §YУстрялов§! — те из них, кого ещё не '
         'коснулась чистка, — отправляются в изгнание: их §Gнельзя подвергнуть чистке§!.',
         '§YRadek§!, §YSmilga§!, §YPreobrazhensky§!, §YRyutin§! and §YUstryalov§! - those not yet purged - go into '
         'exile: they §Gcannot be purged§!.'),
        ('PUSSR_exile_right', 'Тайно выслать правых', 'Secretly Exile the Right'),
        ('PUSSR_exile_right_desc',
         'Бухаринцам готовят процесс «блока правых и троцкистов». Заграничная командировка без '
         'обратного билета — лучшее, что мы можем им предложить.',
         'The Bukharinites face the trial of the "Bloc of Rights and Trotskyites". A posting abroad with '
         'no return ticket is the best we can offer them.'),
        ('PUSSR_exile_right_tt',
         '§YБухарин§!, §YРыков§!, §YТомский§! и §YЛитвинов§! — те из них, кого ещё не коснулась чистка, — '
         'отправляются в изгнание: их §Gнельзя подвергнуть чистке§!.',
         '§YBukharin§!, §YRykov§!, §YTomsky§! and §YLitvinov§! - those not yet purged - go into exile: they '
         '§Gcannot be purged§!.'),
    ]),

    ('Decisions: assassination and elections', [
        ('PUSSR_assassinate_stalin', 'Убить Сталина', 'Eliminate Stalin'),
        ('PUSSR_assassinate_stalin_desc',
         'Крайняя мера, которая избавит страну от гражданской войны — или погубит всех, кто о ней знал.',
         'An extreme measure that will spare the country a civil war - or ruin everyone who knew about it.'),
        ('PUSSR_assassinate_stalin_chance_tt',
         'Шанс успеха равен народной поддержке на этот момент: §Y[SOV.PUSSR_GetPopularSupport]%§!.',
         'The chance of success equals current popular support: §Y[SOV.PUSSR_GetPopularSupport]%§!.'),
        ('PUSSR_assassinate_stalin_outcome_tt',
         '§GУспех§!: Сталин мёртв, страну временно возглавит §YБерия§!.\n§RПровал§!: политическая паранойя '
         '§R+50§!.',
         '§GSuccess§!: Stalin is dead, §YBeriya§! leads the country for the time being.\n§RFailure§!: Political '
         'Paranoia §R+50§!.'),
        # the paranoia window after the assassination: the line of the new head of state, in the form of the vanilla lines
        # of Stalin and of the head of the NKVD (12 December; +2 with La Resistance, +3 without it, as his vanilla role)
        ('PUSSR_paranoia_tooltip_beriya_lar',
         '$SOV_lavrenty_beriya$ (глава государства): §R+2%§!',
         '$SOV_lavrenty_beriya$ (head of state): §R+2%§!'),
        ('PUSSR_paranoia_tooltip_beriya',
         '$SOV_lavrenty_beriya$ (глава государства): §R+3%§!',
         '$SOV_lavrenty_beriya$ (head of state): §R+3%§!'),
        ('PUSSR_politburo_elections_mission', 'Выборы в Политбюро', 'The Politburo Elections'),
        ('PUSSR_politburo_elections_mission_desc',
         'Новый Верховный Совет собирается, чтобы избрать Политбюро и главу государства.',
         'The new Supreme Soviet convenes to elect the Politburo and the head of state.'),
        ('PUSSR_politburo_elections_tt',
         'Верховный Совет избирает Политбюро. Если Сталин убит, глава государства — '
         '§Y[SOV.PUSSR_GetHeroName]§!. Если Сталин жив, шанс бескровной смены власти равен народной '
         'поддержке (сейчас §Y[SOV.PUSSR_GetPopularSupport]%§!), иначе начнётся §Rгражданская война§!.',
         'The Supreme Soviet elects the Politburo. If Stalin is dead, §Y[SOV.PUSSR_GetHeroName]§! becomes the head '
         'of state. If Stalin is alive, the chance of a bloodless change of power equals popular support (now '
         '§Y[SOV.PUSSR_GetPopularSupport]%§!), otherwise a §Rcivil war§! begins.'),
    ]),

    ('Decisions: inspections (vanilla category Political Paranoia)', [
        ('PUSSR_inspection_in_the_administration', 'Инспекция в администрации', 'Inspection '
                                                                                                       'of the '
                                                                                                       'Administration'),
        ('PUSSR_inspection_in_the_administration_desc',
         'Секретариат по политической работе проведёт инспекцию местной и центральной администрации. '
         'Сталин чистит — люди делают выводы.',
         'The Secretariat for Political Work will inspect the local and central administration. Stalin purges - '
         'people draw their own conclusions.'),
        ('PUSSR_inspection_in_the_army', 'Инспекция в армии', 'Inspection of the Army'),
        ('PUSSR_inspection_in_the_army_desc',
         'Секретариат по политической работе проведёт инспекцию армии. Сталин чистит — командиры делают '
         'выводы.',
         'The Secretariat for Political Work will inspect the army. Stalin purges - the commanders draw their own '
         'conclusions.'),
        ('PUSSR_inspection_in_the_navy', 'Инспекция на флоте', 'Inspection of the Navy'),
        ('PUSSR_inspection_in_the_navy_desc',
         'Секретариат по политической работе проведёт инспекцию флота. Сталин чистит — моряки делают '
         'выводы.',
         'The Secretariat for Political Work will inspect the navy. Stalin purges - the sailors draw their own '
         'conclusions.'),
        ('PUSSR_inspection_in_the_airforce', 'Инспекция в ВВС', 'Inspection of the Air Force'),
        ('PUSSR_inspection_in_the_airforce_desc',
         'Секретариат по политической работе проведёт инспекцию военно-воздушных сил. Сталин чистит — '
         'лётчики делают выводы.',
         'The Secretariat for Political Work will inspect the air force. Stalin purges - the airmen draw their own '
         'conclusions.'),
    ]),

    ('Decisions: the military academies after the change of power (vanilla category Political Paranoia)', [
        ('PUSSR_loosen_prohibitions_army', '$SOV_loosen_prohibitions_in_military_academies_dec$: армия',
         '$SOV_loosen_prohibitions_in_military_academies_dec$: Army'),
        ('PUSSR_loosen_prohibitions_army_desc', '$SOV_loosen_prohibitions_in_military_academies_dec_desc$',
         '$SOV_loosen_prohibitions_in_military_academies_dec_desc$'),
        ('PUSSR_loosen_prohibitions_navy', '$SOV_loosen_prohibitions_in_military_academies_dec$: флот',
         '$SOV_loosen_prohibitions_in_military_academies_dec$: Navy'),
        ('PUSSR_loosen_prohibitions_navy_desc', '$SOV_loosen_prohibitions_in_military_academies_dec_desc$',
         '$SOV_loosen_prohibitions_in_military_academies_dec_desc$'),
        ('PUSSR_loosen_prohibitions_airforce', '$SOV_loosen_prohibitions_in_military_academies_dec$: ВВС',
         '$SOV_loosen_prohibitions_in_military_academies_dec$: Air Force'),
        ('PUSSR_loosen_prohibitions_airforce_desc', '$SOV_loosen_prohibitions_in_military_academies_dec_desc$',
         '$SOV_loosen_prohibitions_in_military_academies_dec_desc$'),
        ('PUSSR_paranoia_ended_90_days_tt', 'Прошло §Y90§! дней после окончания политической паранойи',
         '§Y90§! days have passed since Political Paranoia ended'),
    ] + sum([[
        ('PUSSR_cost_%s_xp_25' % b, '£%s_experience  §Y25§!' % b, '£%s_experience  §Y25§!' % b),
        ('PUSSR_cost_%s_xp_25_blocked' % b, '£%s_experience  §R25§!' % b, '£%s_experience  §R25§!' % b),
        ('PUSSR_cost_%s_xp_25_tooltip' % b, 'Стоимость принятия решения: £%s_experience §Y25§!' % b,
         'It costs £%s_experience  §Y25§! to take the decision' % b),
    ] for b in ('army', 'navy', 'air')], [])),

    ('Events', [
        ('pussr.1.t',
         '[SOV.PUSSR_GetHeroSurname]: обвинение в чрезмерной активности',
         '[SOV.PUSSR_GetHeroSurname] Accused of Excessive Activity'),
        ('pussr.1.d',
         '[ROOT.GetLeader] получает докладную записку НКВД: секретарь по политической работе '
         '[SOV.PUSSR_GetHeroName] «проявляет чрезмерную активность» — вокруг секретаря собираются люди, '
         'выступления звучат чаще, чем положено по должности, и в них говорится не только то, что написано '
         'в передовицах. Вопрос вынесен на Политбюро. От того, чем кончится заседание, зависит всё наше '
         'дело.',
         'An NKVD memorandum has landed on the desk of [ROOT.GetLeader]: the Secretary for Political Work '
         '[SOV.PUSSR_GetHeroName] "shows excessive activity" - people gather around the Secretary, the speeches '
         'come more often than the post requires and say more than the editorials do. The matter has been put '
         'before the Politburo. Everything we work for depends on how the session ends.'),
        ('pussr.1.a',
         'Партия не ошибается. Чистка.',
         'The Party makes no mistakes. A purge it is.'),
        ('pussr.1.b', 'Это наговоры.', 'This is slander.'),
        ('pussr.1.c', 'Настоящий виновник — другой.', 'The real culprit is someone else.'),
        ('pussr.3.t', 'Конец оппозиции', 'The End of the Opposition'),
        ('pussr.3.d', 'Сталин восстановил полный контроль над страной.',
         'Stalin has restored full control over the country.'),
        ('pussr.5.t', 'Сталин берётся за следующий фокус', 'Stalin Turns to His Next Focus'),
        ('pussr.5.d', 'Скрытое событие: запускает миссию очередного фокуса Сталина.',
         'Hidden event: starts the mission of Stalin\'s next focus.'),
        ('pussr.5.a', 'Понятно.', 'Understood.'),
        ('pussr.31.a', 'Понятно.', 'Understood.'),
        ('pussr.30.t',
         'Десталинизация',
         'De-Stalinization'),
        ('pussr.30.d',
         'По решению Верховного Совета из госучреждений будут выброшены портреты бывшего тирана. С '
         'площадей уже начали сносить памятники, а в отделениях партии по всей стране будут '
         'организованы кружки поддержки репрессированных. Пришло время вернуть городам названия без '
         'идолопоклонства.',
         'By decision of the Supreme Soviet, the portraits of the former tyrant will be thrown out of government '
         'offices. Monuments are already being pulled down in the squares, and Party branches across the country '
         'will organize circles in support of the repressed. The time has come to give the cities back names free '
         'of idolatry.'),
        ('pussr.30.a',
         '$NSB_soviet_civil_war_common.010.a$',
         '$NSB_soviet_civil_war_common.010.a$'),
        ('pussr.10.t', 'Выборы в Политбюро', 'The Politburo Elections'),
        ('pussr.10.d',
         'Верховный Совет, избранный по новой системе, собрался на первую сессию. В повестке один '
         'вопрос: состав Политбюро. Впервые за многие годы зал не знает итог заранее.\n\nТри кандидата '
         'прошли через жёсткий отбор партийных экзаменов, дебатов и выправления гражданского '
         'рейтинга. Наибольшей поддержкой депутатов и народа пользуется [SOV.PUSSR_GetHeroName], чьи '
         'речи вдохновляют собравшихся. Вероятно, этот кандидат наберёт большинство голосов.\n\nСталин '
         'сидит в президиуме и молчит. Подчинится ли он решению Совета, станет ясно через несколько '
         'часов.',
         'The Supreme Soviet, elected under the new system, has convened for its first session. There is a single '
         'item on the agenda: the composition of the Politburo. For the first time in many years, the hall does '
         'not know the outcome in advance.\n\nThree candidates have come through a grueling selection of Party '
         'examinations, debates and the effort to raise their civic rating. The greatest support among the deputies '
         'and the people belongs to [SOV.PUSSR_GetHeroName], whose speeches inspire the assembly. This candidate '
         'will most likely carry a majority.\n\nStalin sits in the presidium and says nothing. Whether he will '
         'submit to the decision of the Soviet will become clear in a few hours.'),
        ('pussr.10.d_stalin_dead',
         'Верховный Совет, избранный по новой системе, собрался на первую сессию. В повестке один '
         'вопрос: состав Политбюро. Впервые за многие годы зал не знает итог заранее.\n\nПосле смерти '
         'Сталина его ближайшие соратники так и не смогли договориться о едином кандидате на пост '
         'руководителя страны. Последние несколько недель в Кремле непрерывно проходили закрытые '
         'совещания, а представители Берии безуспешно пытались заручиться поддержкой делегаций '
         'союзных республик.\n\nТем временем наибольшие симпатии депутатов завоёвывает '
         '[SOV.PUSSR_GetHeroName]. Особенно бурными овациями зал встретил обещание сохранить всеобщие '
         'выборы и гарантировать неприкосновенность депутатов вне зависимости от их политических '
         'взглядов. Многие из присутствующих ещё совсем недавно не решались высказывать эти взгляды '
         'даже в кругу собственной семьи.',
         'The Supreme Soviet, elected under the new system, has convened for its first session. There is a single '
         'item on the agenda: the composition of the Politburo. For the first time in many years, the hall does '
         "not know the outcome in advance.\n\nAfter Stalin's death, his closest associates never managed to agree "
         'on a single candidate for the leadership of the country. For the past several weeks closed-door meetings '
         "have run ceaselessly in the Kremlin, while Beriya's envoys have tried in vain to win over the "
         'delegations of the Union republics.\n\nMeanwhile the warmest sympathies of the deputies go to '
         '[SOV.PUSSR_GetHeroName]. The hall greeted with particularly stormy applause the promise to keep general '
         'elections and to guarantee the immunity of deputies whatever their political views. Only a short time '
         'ago, many of those present would not have dared to voice such views even within their own families.'),
        ('pussr.10.a', 'Голосование начинается.', 'The vote begins.'),
        ('pussr.14.d',
         'Истекли очередные четыре года полномочий Политбюро. Последние несколько недель кандидаты '
         'провели в поездках по союзным республикам, выступая перед трудовыми коллективами и отвечая '
         'на вопросы граждан. На страницах центральных газет развернулись жаркие дискуссии о '
         'дальнейших путях развития социализма в нашей стране.\n\nСегодня Верховному Совету предстоит '
         'подвести итоги избирательной кампании. Кандидаты выступили с заключительными речами, и '
         'депутаты приступают к тайному голосованию. Кто возглавит Советский Союз на следующие четыре '
         'года?',
         'Another four-year term of the Politburo has come to an end. For the past few weeks the candidates have '
         'traveled across the Union republics, addressing work collectives and answering the questions of '
         'citizens. Heated debates over the further course of socialism in our country have filled the pages of '
         'the central newspapers.\n\nToday the Supreme Soviet must sum up the election campaign. The candidates '
         'have given their closing speeches, and the deputies are proceeding to a secret ballot. Who will lead the '
         'Soviet Union for the next four years?'),
        ('pussr.14.a', HERO, HERO),
        ('pussr.14.b', 'Николай Бухарин', 'Nikolay Bukharin'),
        ('pussr.14.c', 'Лев Троцкий', 'Lev Trotsky'),
        # the later elections: the names are the game's own
        ('pussr.18.a', HERO, HERO),
        ('pussr.18.b', '$SOV_ivan_smirnov$', '$SOV_ivan_smirnov$'),
        ('pussr.18.c', '$SOV_grigory_zinovyev$', '$SOV_grigory_zinovyev$'),
        ('pussr.19.a', HERO, HERO),
        ('pussr.19.b', '$SOV_aleksey_rykov$', '$SOV_aleksey_rykov$'),
        ('pussr.19.c', '$SOV_lev_kamenev$', '$SOV_lev_kamenev$'),
        ('pussr.20.a', HERO, HERO),
        ('pussr.20.b', '$SOV_nikita_khrushchyov$', '$SOV_nikita_khrushchyov$'),
        ('pussr.20.c', '$SOV_georgy_zhukov$', '$SOV_georgy_zhukov$'),
        ('pussr.20.d', '$SOV_konstantin_rokossovsky$', '$SOV_konstantin_rokossovsky$'),
        ('pussr.20.e', '$SOV_leonid_govorov$', '$SOV_leonid_govorov$'),
        ('pussr.24.a', HERO, HERO),
        ('pussr.24.b', '$SOV_ivan_smirnov$', '$SOV_ivan_smirnov$'),
        ('pussr.24.c', '$SOV_nikita_khrushchyov$', '$SOV_nikita_khrushchyov$'),
        ('pussr.25.a', HERO, HERO),
        ('pussr.25.b', '$SOV_lev_kamenev$', '$SOV_lev_kamenev$'),
        ('pussr.25.c', '$SOV_georgy_zhukov$', '$SOV_georgy_zhukov$'),
        ('pussr.26.a', HERO, HERO),
        ('pussr.26.b', '$SOV_nikolay_bukharin$', '$SOV_nikolay_bukharin$'),
        ('pussr.26.c', '$SOV_konstantin_rokossovsky$', '$SOV_konstantin_rokossovsky$'),
        ('pussr.26.d', '$SOV_leonid_govorov$', '$SOV_leonid_govorov$'),
        ('pussr.27.t',
         'Демократия крепнет',
         'Democracy Grows Stronger'),
        ('pussr.27.d',
         'Три дня назад Верховный Совет избрал новый состав Политбюро, и в стране до сих пор праздник. '
         'Советский Союз возглавляет [SOV.GetLeader]. На площадях играют оркестры, а в школах дети выбирают '
         'старост по всем правилам: с программами, дебатами и тайным голосованием.\n\nВчерашние соперники '
         'пожали друг другу руки и вместе вышли к людям. Лучшие предложения из всех программ, от новых '
         'больниц до вечерних университетов, войдут в планы на следующие четыре года. В Верховный Совет '
         'приходят тысячи писем: рабочие, крестьяне и учёные пишут, что ещё можно сделать.\n\nКаждые четыре '
         'года страна спорит о своём будущем и каждый раз выходит из этого спора сильнее. Люди знают, что их '
         'голос важен, и давняя мечта о власти народа становится обычной жизнью.',
         'Three days ago the Supreme Soviet elected a new Politburo, and the country is still celebrating. '
         'The Soviet Union is led by [SOV.GetLeader]. Bands are playing in the squares, and in the schools '
         'children are choosing their class presidents by all the rules: with programs, debates and a secret '
         "ballot.\n\nYesterday's rivals have shaken hands and gone out together to meet the people. The best "
         'proposals from every program, from new hospitals to evening universities, will go into the plans '
         'for the next four years. Thousands of letters are pouring into the Supreme Soviet: workers, '
         'peasants and scientists write about what else can be done.\n\nEvery four years the country argues '
         'about its future, and every time it emerges from the argument stronger. People know that their '
         'voice matters, and the old dream of power to the people is becoming everyday life.'),
        ('pussr.27.a',
         'Будущее выбираем вместе!',
         'Together we choose the future!'),
        ('pussr.11.t',
         'Конец эпохи Сталина',
         'The End of the Stalin Era'),
        ('pussr.11.t_stalin_dead',
         'Советский Союз после Сталина',
         'The Soviet Union After Stalin'),
        ('pussr.11.d',
         'После нескольких часов голосования счётная комиссия огласила результаты выборов. '
         'Большинством голосов обеих палат Верховного Совета избран новый состав Политбюро. Его '
         'возглавит [SOV.PUSSR_GetHeroName]. Зал встретил результаты голосования продолжительными '
         'овациями.\n\nКогда аплодисменты стихли, на трибуне — [SOV.PUSSR_GetHeroName] с '
         'предложением решить ещё один вопрос. В наступившей тишине прозвучали обвинения в '
         'адрес Сталина в узурпации государственной власти, организации незаконных репрессий и '
         'физическом устранении своих политических оппонентов. На голосование было вынесено '
         'предложение лишить Сталина всех государственных и партийных должностей и поместить под '
         'домашний арест до окончания расследования.\n\nПодавляющее большинство депутатов проголосовало '
         '«за». Сталин попытался взять слово, однако председательствующий объявил голосование '
         'состоявшимся. Сотрудники НКВД разоружили личную охрану бывшего генерального секретаря и под '
         'конвоем вывели его из зала Верховного Совета.\n\nВечером по всесоюзному радио прозвучало '
         'обращение нового руководства страны к советскому народу. В ближайшие месяцы будут '
         'пересмотрены тысячи уголовных дел, а родственники пропавших без вести граждан наконец '
         'смогут узнать о судьбе своих близких.',
         'After several hours of voting, the counting commission has announced the results. By a majority of both '
         'chambers of the Supreme Soviet, a new Politburo has been elected. It will be headed by '
         '[SOV.PUSSR_GetHeroName]. The hall greeted the result with prolonged ovations.\n\nWhen the applause died '
         'down, [SOV.PUSSR_GetHeroName] came to the rostrum and proposed that the deputies decide one more '
         'question. In the silence that followed, accusations rang out against Stalin: usurpation of state power, '
         'organizing unlawful repressions and the physical elimination of his political opponents. A motion was '
         'put to the vote to strip Stalin of all state and Party posts and place him under house arrest pending an '
         'investigation.\n\nThe overwhelming majority of deputies voted in favor. Stalin tried to take the floor, '
         "but the chairman declared the vote carried. NKVD officers disarmed the former general secretary's "
         'personal guard and led him out of the Supreme Soviet hall under escort.\n\nThat evening, the new '
         "leadership's address to the Soviet people was broadcast on All-Union radio. In the coming months "
         'thousands of criminal cases will be reviewed, and the relatives of the missing will at last be able to '
         'learn the fate of their loved ones.'),
        ('pussr.11.d_stalin_dead',
         'После нескольких часов голосования счётная комиссия огласила результаты выборов. '
         'Большинством голосов обеих палат Верховного Совета избран новый состав Политбюро. Его '
         'возглавит [SOV.PUSSR_GetHeroName]. Берия одним из первых поднялся со своего места, чтобы '
         'поздравить нового руководителя страны.\n\nОднако вскоре на трибуне вновь '
         '[SOV.PUSSR_GetHeroName] с предложением решить ещё один вопрос. Перед Верховным '
         'Советом были зачитаны выдержки из секретных документов НКВД, свидетельствующих о '
         'непосредственном участии Берии в фабрикации уголовных дел, применении пыток и организации '
         'внесудебных расправ над советскими гражданами.\n\nПредложение лишить Берию всех '
         'государственных и партийных должностей и поместить под домашний арест до окончания '
         'расследования было принято подавляющим большинством голосов. Личная охрана Берии была '
         'разоружена, а самого его под конвоем вывели из зала Верховного Совета.\n\nОднако за долгие '
         'годы в нашей стране привыкли к почитанию вождей, живых и умерших. Что теперь будет с '
         'многочисленными памятниками Сталину? С городами, заводами, университетами и колхозами, '
         'носящими его имя? Какую оценку его правлению дадут советские историки? И самое главное — не '
         'появятся ли вскоре на стенах государственных учреждений портреты нового вождя?',
         'After several hours of voting, the counting commission has announced the results. By a majority of both '
         'chambers of the Supreme Soviet, a new Politburo has been elected. It will be headed by '
         '[SOV.PUSSR_GetHeroName]. Beriya was among the first to rise from his seat to congratulate the new leader '
         'of the country.\n\nBut soon [SOV.PUSSR_GetHeroName] returned to the rostrum and proposed that the '
         'deputies decide one more question. Excerpts from secret NKVD documents were read out to the Supreme '
         "Soviet, proving Beriya's direct involvement in fabricating criminal cases, using torture and organizing "
         'extrajudicial reprisals against Soviet citizens.\n\nThe motion to strip Beriya of all state and Party '
         'posts and place him under house arrest pending an investigation was carried by an overwhelming majority. '
         "Beriya's personal guard was disarmed, and he himself was led out of the Supreme Soviet hall under "
         'escort.\n\nYet for many long years our country has grown used to revering its leaders, living and dead. '
         'What will now become of the countless monuments to Stalin? Of the cities, factories, universities and '
         'collective farms that bear his name? What verdict will Soviet historians pass on his rule? And most '
         'important of all - will portraits of a new leader soon appear on the walls of government offices?'),
        ('pussr.11.a',
         'Вся власть Советам!',
         'All power to the Soviets!'),
        ('pussr.12.t',
         'Вторая гражданская война',
         'The Second Civil War'),
        ('pussr.12.d',
         'После нескольких часов голосования счётная комиссия огласила результаты выборов. '
         'Большинством голосов обеих палат Верховного Совета избран новый состав Политбюро. Его '
         'возглавит [SOV.PUSSR_GetHeroName]. Однако место Сталина в президиуме к этому моменту уже '
         'пустовало.\n\nСпустя несколько часов в эфире всесоюзного радио прозвучало обращение Сталина к '
         'советскому народу. Генеральный секретарь обвинил депутатов Верховного Совета в организации '
         'контрреволюционного переворота при поддержке иностранных разведок и призвал всех верных '
         'идеалам Октябрьской революции граждан встать на защиту социалистического Отечества.\n\nНа '
         'протяжении всей ночи в Москву поступали телеграммы из союзных республик и областных '
         'центров. В регионах, где на местных выборах победили сторонники оппозиции, партийные '
         'комитеты объявили о своей верности Верховному Совету. В остальных регионах власть перешла в '
         'руки сторонников Сталина. Обе стороны приступили к арестам своих политических противников. '
         'Из нескольких городов уже поступают сообщения о первых погибших.\n\nПод утро в секретариат '
         'Верховного Совета поступила короткая телеграмма от командира одной из стрелковых дивизий '
         'Красной армии.\n\n«Получили два взаимоисключающих приказа. Оба предписывают выступить на '
         'защиту советской власти. Прошу разъяснить, какой из них считать подлинным».',
         'After several hours of voting, the counting commission has announced the results. By a majority of both '
         'chambers of the Supreme Soviet, a new Politburo has been elected. It will be headed by '
         "[SOV.PUSSR_GetHeroName]. But by then Stalin's seat in the presidium already stood empty.\n\nA few hours "
         "later, Stalin's address to the Soviet people came over All-Union radio. The general secretary accused "
         'the deputies of the Supreme Soviet of organizing a counter-revolutionary coup with the backing of '
         'foreign intelligence services, and called on every citizen loyal to the ideals of the October Revolution '
         'to rise in defense of the socialist fatherland.\n\nAll night long, telegrams poured into Moscow from the '
         'Union republics and regional centers. In the regions where supporters of the opposition had won the '
         'local elections, Party committees declared their loyalty to the Supreme Soviet. In the rest, power '
         "passed to Stalin's supporters. Both sides began arresting their political opponents. Reports of the "
         'first dead are already coming in from several cities.\n\nToward dawn, a short telegram reached the '
         'secretariat of the Supreme Soviet from the commander of a Red Army rifle division.\n\n"We have received '
         'two mutually exclusive orders. Both instruct us to defend Soviet power. Please clarify which of them is '
         'to be considered genuine."'),
        ('pussr.12.a',
         'Мы защитим выбор советского народа!',
         "We will defend the Soviet people's choice!"),
        ('pussr.21.t', 'Первый московский процесс', 'First Moscow Trial'),
        ('pussr.21.d',
         'Расследование убийства товарища Кирова привело следователей НКВД к «зиновьевскому троцкистскому '
         'центру». Обвинение готово, скамья подсудимых построена — но Зиновьева и Каменева на ней нет. '
         'Главным зачинщикам удалось сбежать за границу, так что чисткам подверглись члены ленинградского '
         'обкома и рядовые члены партии. Всё это только усиливает влияние оппозиции в партии.',
         'The investigation into the murder of Comrade Kirov has led the NKVD to a "Zinovyevite Terrorist '
         'Center". The indictment is ready and the dock is built - but Zinovyev and Kamenev are not in it. The '
         'ringleaders managed to flee abroad, so the purge fell on members of the Leningrad regional committee and '
         "on rank-and-file Party members. This only strengthens the opposition's influence within the Party."),
        ('pussr.21.a', 'Партия запомнит и уехавших, и оставшихся.',
         'The Party will remember both those who left and those who stayed.'),
        ('pussr.22.t', 'Второй московский процесс', 'Second Moscow Trial'),
        ('pussr.22.d',
         'Следователи НКВД раскрыли «антисоветский троцкистский центр» — сеть, которая будто бы опутала '
         'наркоматы и армию. Но Радека и других, чьи имена должны были прозвучать на процессе, в стране '
         'уже нет. Главным зачинщикам удалось сбежать за границу, так что чисткам подверглись рядовые '
         'члены партии. Всё это только усиливает влияние оппозиции в партии.',
         'The NKVD investigators have uncovered an "Anti-Soviet Trotskyist Center" - a network said to reach into '
         'the commissariats and the army. But Radek and the others whose names were to be heard at the trial are '
         'no longer in the country. The ringleaders managed to flee abroad, so the purge fell on rank-and-file '
         "Party members. This only strengthens the opposition's influence within the Party."),
        ('pussr.22.a', 'Партия запомнит и уехавших, и оставшихся.',
         'The Party will remember both those who left and those who stayed.'),
        ('pussr.23.t', 'Третий московский процесс', 'Third Moscow Trial'),
        ('pussr.23.d',
         'Третий процесс должен был покончить с «блоком правых и троцкистов» во главе с Бухариным и '
         'Рыковым. Признания написаны заранее, но подписывать их некому. Главным зачинщикам удалось '
         'сбежать за границу, так что чисткам подверглись рядовые члены партии. Всё это только усиливает '
         'влияние оппозиции в партии.',
         'The third trial was meant to finish off the "Bloc of Rights and Trotskyites" led by Bukharin and Rykov. '
         'The confessions were written in advance, but there is nobody to sign them. The ringleaders managed to '
         "flee abroad, so the purge fell on rank-and-file Party members. This only strengthens the opposition's "
         'influence within the Party.'),
        ('pussr.23.a', 'Партия запомнит и уехавших, и оставшихся.',
         'The Party will remember both those who left and those who stayed.'),
        ('pussr.13.t',
         'Одна страна, один народ',
         'One Country, One People'),
        ('pussr.13.d',
         'Сегодня утром последние крупные соединения сталинистов сложили оружие. По всей стране люди '
         'собираются у репродукторов, чтобы услышать долгожданное сообщение об окончании гражданской '
         'войны. На улицах Москвы незнакомые люди обнимают друг друга, а на железнодорожных вокзалах '
         'уже выстраиваются очереди из желающих вернуться домой.\n\nВ последние дни войны Сталин '
         'предпринял попытку бегства, однако был застрелен командиром собственной охраны. На допросе '
         'тот признался, что рассчитывал таким образом заслужить помилование нового '
         'правительства.\n\nНа чрезвычайном заседании Верховного Совета было принято решение о всеобщей '
         'амнистии рядовых участников вооружённого противостояния. Ответственность за развязывание '
         'гражданской войны понесут её организаторы, а также лица, причастные к совершению военных '
         'преступлений и расправам над мирным населением. Для миллионов советских граждан, '
         'оказавшихся по разные стороны фронта, появилась надежда вернуться к мирной жизни.\n\nВ ходе '
         'заседания один из депутатов предложил учредить государственную награду за победу в '
         'гражданской войне и провести торжественный парад на Красной площади. После '
         'непродолжительного обсуждения предложение было отклонено.\n\nНа вопрос корреспондента газеты '
         '«Правда», почему правительство отказалось от проведения парада в честь столь знаменательной '
         'победы, один из членов Политбюро ответил:\n\n«А над кем, товарищ журналист, мы одержали '
         'победу?»',
         'This morning the last major Stalinist formations laid down their arms. All across the country people are '
         'gathering around loudspeakers to hear the long-awaited announcement that the civil war is over. On the '
         'streets of Moscow strangers embrace one another, and lines of people eager to go home are already '
         'forming at the railway stations.\n\nIn the last days of the war Stalin attempted to flee, but was shot '
         'by the commander of his own guard. Under interrogation the man admitted that he had hoped to earn the '
         "new government's mercy that way.\n\nAt an emergency session of the Supreme Soviet it was decided to "
         'grant a general amnesty to the rank-and-file participants of the armed confrontation. Responsibility for '
         'unleashing the civil war will be borne by its organizers, together with those implicated in war crimes '
         'and in reprisals against the civilian population. For millions of Soviet citizens who found themselves '
         'on opposite sides of the front, there is hope of returning to peaceful life.\n\nDuring the session one '
         'deputy proposed establishing a state award for victory in the civil war and holding a solemn parade on '
         'Red Square. After brief discussion, the proposal was rejected.\n\nAsked by a correspondent of Pravda why '
         'the government had refused to hold a parade in honor of so momentous a victory, a member of the '
         'Politburo replied:\n\n"And over whom, comrade journalist, did we win?"'),
        ('pussr.13.a',
         'Пора залечивать раны нашей Родины.',
         "Time to heal our Motherland's wounds."),
        ('pussr.16.t',
         'Воззвание к международным революционным бригадам',
         'A Call for International Revolutionary Brigades'),
        ('pussr.16.d',
         '[SOV.PUSSR_GetHeroName] зовёт добровольцев на борьбу со сталинской диктатурой. На зов откликнулись '
         'различные группировки, началось формирование международных бригад.',
         '[SOV.PUSSR_GetHeroName] has made a call for volunteers in the struggle against the dictatorship of '
         'Stalin. The call has been answered by various groups, and international brigades are forming.'),
        ('pussr.16.a', 'Это следует поощрять.', 'This should be encouraged'),
        ('pussr.16.b', 'Это нужно прекратить!', 'This must be stopped!'),
        ('pussr.16.c', 'Вот как.', 'Oh'),
        ('pussr.17.t', 'Международные бригады прибывают', 'The International Brigades Arrive'),
        ('pussr.17.d',
         'Революционеры со всего мира прибыли, чтобы сражаться с врагами истинной революции. Добровольцы '
         'организуются в международные бригады, которые скоро пойдут войной на врагов [ROOT.GetNameRuGen].',
         'Revolutionaries from all around the world have arrived to fight against the enemies of the true '
         'revolution. The volunteers are being formed into international brigades that can soon be unleashed '
         'on the enemies of [ROOT.GetNameDef].'),
        ('pussr.17.a', 'Добро пожаловать', 'A welcome addition'),
    ]),

    ('Map mode', [
        ('MAPMODE_PUSSR_OPPOSITION_MAP_MODE', 'Оппозиция', 'Opposition'),
        ('MAPMODE_PUSSR_OPPOSITION_MAP_MODE_NAME', 'Оппозиция', 'Opposition'),
        ('MAPMODE_PUSSR_OPPOSITION_MAP_MODE_DESCRIPTION',
         'Штаб — золотой, регионы оппозиции — красные с контуром, регионы террора — тёмно-серые; '
         'остальные окрашены по весу региона.',
         'Headquarters - gold, opposition states - red with an outline, terror states - dark gray; the rest are '
         'colored by state weight.'),
        ('pussr_opposition_map_mode_tooltip', 'Оппозиция', 'Opposition'),
        ('pussr_opposition_map_mode_tooltip_delayed',
         'Показывает территорию оппозиции и регионы, где Сталин провёл террор.',
         "Shows the opposition territory and the states hit by Stalin's terror."),
    ]),
]
