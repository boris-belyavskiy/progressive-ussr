"""Texts of the army direction (focus tree slides "Ветка армейских фокусов - 1, - 2, - 3", slide "Ветка
политических фокусов 3", design document "Армейские фокусы и решения"). The same rules as in PUSSR_loc.py.
Focuses that copy a vanilla one take its name and description ($KEY$); the texts that are ours are written here
(the descriptions are the agent's: the author's slides give effects only).
"""

SECTIONS = [
    # the scientist of land warfare (design document, 10 December)
    ('Army scientist', [
        ('SOV_PUSSR_nikolay_barykov', 'Николай Барыков', 'Nikolay Barykov'),
        ('PUSSR_scientist_trait_superheavy_designer', 'Конструктор сверхтяжёлых танков', 'Super-Heavy Tank Designer'),
        ('PUSSR_scientist_trait_superheavy_designer_desc',
         'Проектирует машины, для которых тесны заводские ворота и слабы обычные мосты.',
         'Designs machines too big for the factory gates and too heavy for ordinary bridges.'),
    ]),
    ('Army focuses', [
        ('PUSSR_officer_amnesty', 'Амнистия репрессированных офицеров', 'Amnesty for Repressed Officers'),
        ('PUSSR_officer_amnesty_desc',
         'Тысячи командиров расстреляны или сидят в лагерях, а те, кто остался на свободе, боятся принять любое '
         'решение: за неудачу в приказе можно ответить жизнью. Армия, в которой командир не смеет командовать, '
         'воевать не сможет. Мы освободим осуждённых без вины, вернём им звания и места в строю, а оставшимся '
         'скажем прямо: за ошибку в бою командира будут судить товарищи по оружию, а не НКВД.',
         'Thousands of commanders have been shot or are languishing in the camps, and those still free are afraid '
         'to make any decision: a failed order can cost them their lives. An army whose commanders dare not '
         'command cannot fight. We will free those convicted though innocent and give them back their ranks and '
         'their posts, and we will tell the rest plainly: a commander who errs in battle will be judged by his '
         'comrades in arms, not by the NKVD.'),
        ('PUSSR_officer_amnesty_tt',
         'Изменить §Y$SOV_the_red_army_dynamic_modifier$§! следующим образом: \nПрирост опыта армии: §G+5%§! '
         '\nОрганизация дивизии: §G+5%§!\nПрирост освоения наземной доктрины: §G+5%§!\n',
         'Modify §Y$SOV_the_red_army_dynamic_modifier$§! by \nArmy Experience Gain: §G+5%§! '
         '\nDivision Organization: §G+5%§!\nLand Doctrine Mastery Gain: §G+5%§!\n'),
        ('PUSSR_doctrine_review', 'Ревизия доктрины и мобилизации', 'Review of Doctrine '
                                                                                               'and Mobilization'),
        ('PUSSR_doctrine_review_desc',
         'Мобилизационные планы и уставы писались для другой войны. Мы пересмотрим их по итогам учений и разведданным: '
         'сколько людей мы можем призвать, как их обучить и чему учить командиров, чтобы армия в два миллиона '
         'штыков стала не толпой, а оружием.',
         'The mobilization plans and the regulations were written for another war. We will revise them in light of '
         'the exercises and intelligence reports: how many men we can call up, how to train them and what to teach '
         'the commanders, so that an army of two million bayonets becomes a weapon and not a crowd.'),
        ('PUSSR_doctrine_review_tt',
         '$SOV_modify_the_red_army_ns_intro$ \nПрирост опыта армии: §G+5%§! \n$MODIFIER_ARMY_ORG_FACTOR$: §G+5%§! '
         '\nПрирост освоения наземной доктрины: §G+5%§! \n$MODIFIER_CONSCRIPTION_FACTOR$: §G+10%§!\n',
         '$SOV_modify_the_red_army_ns_intro$ \nArmy Experience Gain: §G+5%§! \n$MODIFIER_ARMY_ORG_FACTOR$: §G+5%§! '
         '\nLand Doctrine Mastery Gain: §G+5%§! \n$MODIFIER_CONSCRIPTION_FACTOR$: §G+10%§!\n'),
        ('PUSSR_unity_of_command', 'Установление единоначалия в армии', 'Establishing Unity of Command in the Army'),
        ('PUSSR_unity_of_command_desc',
         'Двоевластие командира и комиссара медленно разрушает армию: приказ нужно согласовывать, а ответственность '
         'делить. Командир получит всю полноту власти, а политработники будут помогать ему, а не проверять.',
         'Dual command by the commander and the commissar is slowly wearing the army down: every order has to be '
         'agreed on and every responsibility shared. The commander will receive full authority, and the political '
         'workers will help him instead of checking on him.'),
        ('PUSSR_unity_of_command_tt',
         'Изменить §Y$SOV_politicized_military$§! следующим образом: \n$MODIFIER_COMMAND_ABILITIES_COST_FACTOR$: §G-10%§! \nСтоимость доктрин: §G-10%§! \n$MODIFIER_COMMAND_POWER_GAIN_MULT$: §G+10%§!\n',
         'Modify §Y$SOV_politicized_military$§! by \n$MODIFIER_COMMAND_ABILITIES_COST_FACTOR$: §G-10%§! \nDoctrine Cost: §G-10%§! \n$MODIFIER_COMMAND_POWER_GAIN_MULT$: §G+10%§!\n'),
        ('PUSSR_study_british_experience', 'Изучить британский опыт', 'Study the British Experience'),
        ('PUSSR_study_british_experience_desc',
         'У британцев есть опыт колониальных войн, десантных операций и тщательного планирования. Мы пошлём '
         'наблюдателей, переведём их уставы и посмотрим, что из этого пригодится нам.',
         'The British have experience of colonial wars, amphibious landings and careful planning. We will send '
         'observers, translate their regulations and see what we can put to use.'),
        ('PUSSR_study_british_experience_tt',
         'Добавить или изменить §Y$PUSSR_lessons_of_war_dynamic_modifier$§! следующим образом: \n$MODIFIER_MAX_PLANNING_FACTOR$: §G+10%§!\n',
         'Add or modify §Y$PUSSR_lessons_of_war_dynamic_modifier$§! by \n$MODIFIER_MAX_PLANNING_FACTOR$: §G+10%§!\n'),
        ('PUSSR_study_american_experience', 'Изучить американский опыт', 'Study the American Experience'),
        ('PUSSR_study_american_experience_desc',
         'Американцы лучше всех умеют снабжать армию: склады, грузовики, дороги, организация производства. Нам '
         'есть чему у них поучиться.',
         'The Americans are best at supplying an army: depots, trucks, roads, the organization of production. We '
         'have something to learn from them.'),
        ('PUSSR_study_american_experience_tt',
         'Добавить или изменить §Y$PUSSR_lessons_of_war_dynamic_modifier$§! следующим образом: \n$MODIFIER_SUPPLY_CONSUMPTION_FACTOR$: §G-10%§!\n',
         'Add or modify §Y$PUSSR_lessons_of_war_dynamic_modifier$§! by \n$MODIFIER_SUPPLY_CONSUMPTION_FACTOR$: §G-10%§!\n'),
        ('PUSSR_study_german_experience', 'Изучить германский опыт', 'Study the German Experience'),
        ('PUSSR_study_german_experience_desc',
         'Германский генеральный штаб — школа, у которой учится вся Европа: взаимодействие танков, пехоты и '
         'авиации, жёсткая дисциплина и инициатива младших командиров.',
         'The German General Staff is a school from which the whole of Europe learns: the cooperation of tanks, '
         'infantry and aircraft, strict discipline and the initiative of junior commanders.'),
        ('PUSSR_study_german_experience_tt',
         'Добавить или изменить §Y$PUSSR_lessons_of_war_dynamic_modifier$§! следующим образом: \n$MODIFIER_ARMY_ORG_FACTOR$: §G+5%§!\n',
         'Add or modify §Y$PUSSR_lessons_of_war_dynamic_modifier$§! by \n$MODIFIER_ARMY_ORG_FACTOR$: §G+5%§!\n'),
        ('PUSSR_study_japanese_experience', 'Изучить японский опыт', 'Study the Japanese Experience'),
        ('PUSSR_study_japanese_experience_desc',
         'Японская армия умеет быстро восстанавливаться и выдерживает тяготы, перед которыми отступают другие. Мы '
         'изучим, как она готовит солдат и пополняет части.',
         'The Japanese army recovers quickly and endures hardships before which others give way. We will study how it '
         'trains its soldiers and brings its units up to strength.'),
        ('PUSSR_study_japanese_experience_tt',
         'Добавить или изменить §Y$PUSSR_lessons_of_war_dynamic_modifier$§! следующим образом: \n$MODIFIER_ARMY_MORALE_FACTOR$: §G+10%§!\n',
         'Add or modify §Y$PUSSR_lessons_of_war_dynamic_modifier$§! by \n$MODIFIER_ARMY_MORALE_FACTOR$: §G+10%§!\n'),
        ('PUSSR_new_army_doctrine', 'Разработка новой армейской доктрины', 'Development of a New Army Doctrine'),
        ('PUSSR_new_army_doctrine_desc',
         'Учения по иностранным методикам показали уязвимости нашей нынешней доктрины. Зато командиры '
         'продемонстрировали высокую эффективность зарубежных тактик и стратегий в боевых учениях. Пришло время '
         'учесть весь накопленный опыт и утвердить новую общевойсковую доктрину.',
         'Foreign-style exercises have laid bare the weak points of our present doctrine, while our commanders '
         'showed how well foreign tactics and strategy work in the field. It is time to weigh everything we have '
         'learned and adopt a new combined-arms doctrine.'),
        ('PUSSR_exercises_two_tt', 'Проведены не менее §Y2§! военных игр по иностранной методике',
         'At least §Y2§! foreign-style war games have been held'),
        # the condition on the soldiers in the divisions (the author, 9 December, 00-4): and how many are deployed now
        # the same unit as the condition (the author, 13 December, 00-1): millions, [SOV.PUSSR_GetArmyManpowerMln]
        ('PUSSR_need_manpower_2000_tt',
         'В дивизиях размещено не менее §Y2 млн§! солдат (сейчас §Y[SOV.PUSSR_GetArmyManpowerMln]§! млн)',
         'At least §Y2 million§! soldiers are deployed in divisions (now §Y[SOV.PUSSR_GetArmyManpowerMln]§! million)'),
        ('PUSSR_need_manpower_3000_tt',
         'В дивизиях размещено не менее §Y3 млн§! солдат (сейчас §Y[SOV.PUSSR_GetArmyManpowerMln]§! млн)',
         'At least §Y3 million§! soldiers are deployed in divisions (now §Y[SOV.PUSSR_GetArmyManpowerMln]§! million)'),
        ('PUSSR_need_manpower_3500_tt',
         'В дивизиях размещено не менее §Y3,5 млн§! солдат (сейчас §Y[SOV.PUSSR_GetArmyManpowerMln]§! млн)',
         'At least §Y3.5 million§! soldiers are deployed in divisions (now §Y[SOV.PUSSR_GetArmyManpowerMln]§! million)'),
        ('PUSSR_new_army_doctrine_tt',
         '$SOV_modify_the_red_army_ns_intro$ \n$MODIFIER_EXPERIENCE_LOSS_FACTOR$: §G-25%§!\n'
         'Прирост освоения наземной доктрины: §G+5%§!\n'
         'Будет пересмотрена главная армейская доктрина, Георгий Жуков станет экспертом выбранной доктрины\n',
         '$SOV_modify_the_red_army_ns_intro$ \n$MODIFIER_EXPERIENCE_LOSS_FACTOR$: §G-25%§!\nLand Doctrine Mastery '
         'Gain: §G+5%§!\nThe Land Grand Doctrine will be revised; Georgy Zhukov becomes an expert in the chosen '
         'doctrine\n'),
        ('PUSSR_army_reorganisation', '$SOV_military_reorganization$', '$SOV_military_reorganization$'),
        ('PUSSR_army_reorganisation_desc',
         'Обобщив уникальный опыт совместных учений с иностранными специалистами и утвердив на его основе новую '
         'полевую доктрину, Наркомат обороны приступает к тотальной перестройке всей системы боевой подготовки РККА. '
         'В военных академиях и училищах полностью переписываются учебные программы, отбрасывающие устаревшие догмы '
         'позиционной войны прошлого в пользу современных принципов манёвра, огневого взаимодействия и тактической '
         'гибкости. Новые уставы в обязательном порядке внедряются во всех строевых частях от западных границ до '
         'Дальнего Востока, а непрерывная череда крупномасштабных окружных манёвров позволяет обкатать обновлённую '
         'структуру управления в условиях, максимально приближенных к большой войне.',
         'Having drawn together the lessons of joint exercises with foreign specialists and built a new field '
         "doctrine on them, the People's Commissariat of Defense sets about remaking the Red Army's entire system "
         'of combat training. Academies and officer schools rewrite their courses, dropping the dogmas of the old '
         'war of positions for maneuver, coordinated fire and tactical flexibility. The new regulations become '
         'binding in every unit from the western border to the Far East, and one great district maneuver after '
         'another breaks in the new chain of command under conditions as close to a great war as can be made.'),
        ('PUSSR_army_reorganisation_tt',
         '$SOV_modify_the_red_army_ns_intro$ \nПрирост освоения наземной доктрины: §G+5%§! \n'
         'Стоимость проекта пехоты: §G-10%§! \nСтоимость проекта артиллерии: §G-10%§!\n',
         '$SOV_modify_the_red_army_ns_intro$ \nLand Doctrine Mastery Gain: §G+5%§! \n'
         'Infantry Unit Design Cost: §G-10%§! \nArtillery Unit Design Cost: §G-10%§!\n'),
        ('PUSSR_junior_officer_courses', 'Курсы младших офицеров', 'Junior Officer Courses'),
        ('PUSSR_junior_officer_courses_desc',
         'Новая доктрина способна побеждать лишь тогда, когда командир взвода и роты умеет самостоятельно принимать '
         'решения в хаосе боя, не дожидаясь директивы сверху. По всей стране разворачивается сеть ускоренных курсов '
         'для младшего командного состава, впитавшая лучший мировой опыт: германскую школу тактической инициативы на '
         'местах, американские стандарты радиосвязи, вызова миномётного огня и организации полевого снабжения, а '
         'также проверенную советскую практику тесного взаимодействия пехоты с приданными средствами усиления. На '
         'полигонах лейтенантов учат мыслить нестандартно, мгновенно перестраивать боевые порядки при потере связи '
         'со штабом и грамотно распоряжаться каждым ящиком патронов и миномётным расчётом, превращая низовое звено '
         'РККА в главную ударную силу армии.',
         'A new doctrine can win only if platoon and company commanders can decide for themselves in the chaos of '
         'battle without waiting for orders from above. A network of short courses for junior commanders spreads '
         'across the country, drawing on the best experience in the world: the German school of initiative on the '
         'spot, American standards of radio contact, calling down mortar fire and organizing supply in the field, '
         'and the tried Soviet practice of close work between infantry and its attached weapons. On the ranges '
         'lieutenants learn to think creatively, to re-form at once when contact with headquarters is lost and to '
         'make every crate of cartridges and every mortar crew count, turning the lowest link of the Red Army into '
         'its main striking force.'),
        ('PUSSR_junior_officer_courses_tt',
         '$SOV_modify_the_red_army_ns_intro$ \n$MODIFIER_MAX_COMMAND_POWER$: §G+50§! '
         '\n$MODIFIER_ARMY_MORALE_FACTOR$: §G+10%§!\n$MODIFIER_XP_GAIN_FACTOR$: §G+15%§!\n',
         '$SOV_modify_the_red_army_ns_intro$ \n$MODIFIER_MAX_COMMAND_POWER$: §G+50§! '
         '\n$MODIFIER_ARMY_MORALE_FACTOR$: §G+10%§!\n$MODIFIER_XP_GAIN_FACTOR$: §G+15%§!\n'),
        ('PUSSR_combined_arms', 'Взаимодействие родов войск', 'Combined Arms'),
        ('PUSSR_combined_arms_desc',
         'Победа в современной войне невозможна без слаженной работы всех звеньев армии как единого боевого '
         'организма, где пехота, танки, артиллерия и штурмовая авиация действуют по общему замыслу и единой '
         'радиосети. Новая программа боевой подготовки стирает прежние ведомственные барьеры между родами войск, '
         'приучая командиров всех уровней синхронизировать огневые удары, танковые прорывы и поддержку с воздуха с '
         'точностью до минуты. Особо на прошедших общевойсковых манёврах отличился перспективный командир '
         'кавалерийско-механизированного корпуса Константин Рокоссовский, чьё блестящее умение координировать '
         'разнородные силы на поле боя было высоко отмечено руководством Наркомата обороны и принесло ему '
         'приглашение в Академию Генерального штаба для чтения курса лекций старшему командному составу.',
         'No modern war can be won unless every part of the army works as a single fighting body, with infantry, '
         'tanks, artillery and assault aircraft acting on one plan and one radio net. The new training program '
         'tears down the old walls between the arms and teaches commanders at every level to time their fire, tank '
         'breakthroughs and air support to the minute. At the recent combined-arms maneuvers one promising '
         'commander of a cavalry-mechanized corps, Konstantin Rokossovsky, stood out: the Commissariat of Defense '
         'praised his gift for coordinating unlike forces on the battlefield and invited him to lecture senior '
         'commanders at the General Staff Academy.'),
        ('PUSSR_combined_arms_tt',
         '$SOV_modify_the_red_army_ns_intro$ \n$MODIFIER_INITIATIVE_FACTOR$: §G+25%§! '
         '\n$MODIFIER_ARMY_ORG_FACTOR$: §G+5%§!\nКонстантин Рокоссовский становится доступен в роли советника\n',
         '$SOV_modify_the_red_army_ns_intro$ \n$MODIFIER_INITIATIVE_FACTOR$: §G+25%§! \n'
         '$MODIFIER_ARMY_ORG_FACTOR$: §G+5%§!\nKonstantin Rokossovsky becomes available as an advisor\n'),
        ('PUSSR_special_operations_directorate', 'Управление специальных операций', 'Special Operations Directorate'),
        ('PUSSR_special_operations_directorate_desc',
         'Диверсанты, разведчики и штурмовые группы должны подчиняться одному управлению: общая подготовка, общие '
         'задачи, общий учёт трофеев. Трофейная техника, захваченная в тылу врага, пойдёт в наши части.',
         'Saboteurs, scouts and assault groups must be under a single directorate: common training, common tasks, '
         'a common account of the spoils. Equipment captured behind enemy lines will go to our units.'),
        ('PUSSR_special_operations_directorate_tt',
         '$SOV_modify_the_red_army_ns_intro$ \n$MODIFIER_SPECIAL_FORCES_CAP$: §G+10%§! '
         '\n$MODIFIER_EQUIPMENT_CAPTURE$: §G+10%§!\n',
         '$SOV_modify_the_red_army_ns_intro$ \n$MODIFIER_SPECIAL_FORCES_CAP$: §G+10%§! '
         '\n$MODIFIER_EQUIPMENT_CAPTURE$: §G+10%§!\n'),
        ('PUSSR_smersh', '$SOV_smersh$', '$SOV_smersh$'),
        ('PUSSR_smersh_desc', '$SOV_smersh_desc$', '$SOV_smersh_desc$'),
        ('PUSSR_political_instructors', 'Политинструкторы боевой подготовки', 'Political Instructors of Combat Training'),
        ('PUSSR_political_instructors_desc',
         'Преодолевая прежний разрыв между политическим просвещением и реальной боевой выучкой, институт военных '
         'комиссаров перестраивается по образцу жёстких американских строевых инструкторов. На полигонах политруки '
         'отныне лично закаляют новобранцев изнурительной муштрой и психологическим прессингом в условиях, '
         'максимально приближенных к боевым, одновременно внедряя в программу занятий основы критической теории. '
         'Вместо механической зубрёжки уставов бойцов учат анализировать классовую природу войны, вскрывать слабые '
         'места в доктринах империалистических армий и мыслить нестандартно в критической обстановке, превращая '
         'каждую роту в спаянный, идеологически закалённый и тактически гибкий организм.',
         'To close the old gap between political education and real combat training, the corps of military '
         'commissars is remade on the pattern of the hard American drill instructor. On the ranges the political '
         'officers now temper the recruits themselves, with grueling drill and pressure in conditions as close to '
         'battle as can be made, while working the basics of critical theory into the lessons. Instead of learning '
         'regulations by rote, soldiers learn to analyze the class nature of war, to find the weak points in the '
         'doctrines of the imperialist armies and to think creatively in a crisis, until every company is a '
         'close-knit, ideologically steeled and tactically supple whole.'),
        ('PUSSR_political_instructors_tt',
         'Изменить §Y$SOV_politicized_military$§! следующим образом: \nСтоимость доктрин: §G-10%§! '
         '\n$MODIFIER_EXPERIENCE_LOSS_FACTOR$: §G-15%§! \nПрорыв: §G+5%§!\n',
         'Modify §Y$SOV_politicized_military$§! by \nDoctrine Cost: §G-10%§! '
         '\n$MODIFIER_EXPERIENCE_LOSS_FACTOR$: §G-15%§! \nBreakthrough: §G+5%§!\n'),
        ('PUSSR_seven_campaigns_tt',
         'Проведено пропагандистских кампаний: §Y[?SOV.propaganda_counter|0]§! из §Y7§!',
         'Propaganda campaigns held: §Y[?SOV.propaganda_counter|0]§! of §Y7§!'),
        ('PUSSR_partisan_detachments', '$SOV_organization_of_the_partisans$', '$SOV_organization_of_the_partisans$'),
        ('PUSSR_partisan_detachments_desc', '$SOV_organization_of_the_partisans_desc$',
         '$SOV_organization_of_the_partisans_desc$'),
    ]),
    ('Army spirits', [
        ('PUSSR_politicized_army_dynamic_modifier', '$SOV_politicized_military$', '$SOV_politicized_military$'),
        # the description after the focus 58 "Establishing Unity of Command in the Army", which puts the modifier in place of the vanilla spirit (the author, 14 December 2026)
        ('PUSSR_politicized_army_dynamic_modifier_desc',
         'Политическая подготовка работает на укрепление боеспособности. Комиссары подчиняются воинским командирам на каждом уровне. Основной обязанностью комиссаров становится психологическая подготовка к боевым условиям, развитие инициативы и понимание критической социальной теории на уровне членов партии.',
         'Political training works to strengthen combat effectiveness. Commissars are subordinate to military '
         "commanders at every level. The commissars' main duty becomes psychological preparation for combat "
         'conditions, developing initiative and an understanding of critical social theory at the level of Party '
         'members.'),
        ('PUSSR_red_army_dynamic_modifier', '$SOV_the_red_army_dynamic_modifier$',
         '$SOV_the_red_army_dynamic_modifier$'),
        ('PUSSR_lessons_of_war_dynamic_modifier', 'Уроки войны', 'Lessons of War'),
        ('PUSSR_lessons_of_war_ap_dynamic_modifier', '$PUSSR_lessons_of_war_dynamic_modifier$',
         '$PUSSR_lessons_of_war_dynamic_modifier$'),
        ('PUSSR_lessons_line_ap', 'Бронебойность: §G+10%§!', 'Armor Piercing: §G+10%§!'),
        ('PUSSR_exercise_american_ns', 'Бронебойность после американских учений',
         'Armor piercing from American-style exercises'),
        ('PUSSR_exercise_american_ns_desc', 'Скрытый дух: бронебойность оружия +10%.',
         'Hidden spirit: weapon armor piercing +10%.'),
    ]),
    ('Army decisions and events', [
        ('PUSSR_army_exercises_category', 'Учения по иностранным методикам', 'Foreign-Style '
                                                                                                         'Exercises'),
        ('PUSSR_army_exercises_category_desc',
         'Иностранные армии по-разному готовят наступление, организуют прорыв и вводят в бой резервы. На манёврах '
         'наши командиры опробуют изученные за рубежом приёмы и сравнят их с тем, что предписывают наши уставы. Разбор '
         'учений покажет, какие положения стоит пересмотреть и какой опыт взять за основу новой общевойсковой '
         'доктрины.',
         'Foreign armies each have their own way of preparing an offensive, forcing a breakthrough and bringing up '
         'the reserves. On maneuvers our commanders will try what they learned abroad and set it against what our '
         'own regulations prescribe. The post-mortem will show which rules to rewrite and whose experience should '
         'be the foundation of the new combined-arms doctrine.'),
        # the decisions: the author's art text; the change of "Lessons of War" is a line of the consequences (md file, 10 December)
        ('PUSSR_exercise_british', 'Провести учения по британской методике', 'Hold '
                                                                                                               'British-Style '
                                                                                                               'Exercises'),
        ('PUSSR_exercise_british_desc',
         'Сумеют ли три дивизии начать наступление в один час, если у каждой свой путь к исходным позициям? '
         'Британские инструкторы попросят командиров развернуть карты и сверить часы.',
         'Can three divisions attack at the same hour when each has its own road to the start line? The British '
         'instructors will ask our commanders to unfold their maps and synchronize their watches.'),
        ('PUSSR_exercise_american', 'Провести учения по американской методике', 'Hold '
                                                                                                                    'American-Style '
                                                                                                                    'Exercises'),
        ('PUSSR_exercise_american_desc',
         'Чем измерить огневую мощь полка — числом его орудий или тем, какую броню они способны пробить? '
         'Американские инструкторы предлагают отложить спор до конца стрельб и вместе осмотреть мишени.',
         "How do you measure a regiment's firepower: by the number of its guns, or by the armor they can pierce? "
         'The American instructors suggest leaving the argument until the shooting is over and then looking at the '
         'targets together.'),
        ('PUSSR_exercise_german', 'Провести учения по германской методике', 'Hold '
                                                                                                              'German-Style '
                                                                                                              'Exercises'),
        ('PUSSR_exercise_german_desc',
         'Когда вводить в бой танки и как их распределить — собрать в один «кулак» или придать понемногу каждой '
         'части? Немецкие инструкторы обещают показать ответ на манёврах.',
         'When should the tanks go in, and how should they be shared out: massed into a single fist, or parceled '
         'out to every unit? The German instructors promise to show the answer on maneuvers.'),
        ('PUSSR_exercise_japanese', 'Провести учения по японской методике', 'Hold '
                                                                                                            'Japanese-Style '
                                                                                                            'Exercises'),
        ('PUSSR_exercise_japanese_desc',
         'Что станет с наступлением, если передовые роты выдохнутся на полпути? На японских учениях посредник объявит '
         'одну из рот выбывшей и засечёт время, за которое её сменит резерв.',
         'What becomes of an offensive if the leading companies run out of breath halfway? At the Japanese exercises '
         'an umpire will declare one company out of action and time how long the reserve takes to replace it.'),
        # while an exercise runs (the design document of the army, 10 December)
        ('PUSSR_army_exercises_dynamic_modifier', 'Армейские учения', 'Army Exercises'),
        *[(f'PUSSR_exercise_{_k}_run_tt',
           'На время учений §Y$PUSSR_army_exercises_dynamic_modifier$§!: $MODIFIER_CONSUMER_GOODS_FACTOR$: §R+5%§!\n'
           f'[{_tag}.GetName] получает на этот срок столько же фабрик (не меньше одной)\n',
           'While the exercises run, §Y$PUSSR_army_exercises_dynamic_modifier$§!: $MODIFIER_CONSUMER_GOODS_FACTOR$: '
           f'§R+5%§!\n[{_tag}.GetName] receives the same number of factories for the duration (at least one)\n')
          for _k, _tag in (('british', 'ENG'), ('american', 'USA'), ('german', 'GER'), ('japanese', 'JAP'))],
        # what the end of the exercises does: one line (the author's md file, 10 December)
        *[(f'PUSSR_exercise_{_k}_low_tt',
           f'§Y$PUSSR_lessons_of_war_dynamic_modifier$§! изменятся на: {_ru} §G{_val_ru}§!\n',
           f'§Y$PUSSR_lessons_of_war_dynamic_modifier$§! changes by: {_en} §G{_val_en}§!\n')
          for _k, _ru, _val_ru, _en, _val_en in (
              ('british', 'скорость планирования', '+10%', 'planning speed', '+10%'),
              ('american', 'бронебойность', '+10%', 'armor piercing', '+10%'),
              ('german', 'прорыв', '+10%', 'breakthrough', '+10%'),
              ('japanese', 'скорость пополнения', '+3%', 'reinforce rate', '+3%'))],
        ('pussr.500.t', 'Новая армейская доктрина', 'A New Army Doctrine'),
        ('pussr.500.d',
         'Штаб закончил работу над новой доктриной и подготовил несколько альтернатив. Наша армия не может быть всем '
         'сразу, поэтому от нашего решения зависит, на что мы сделаем основную ставку: крупномасштабное планирование '
         'операций, ведение «маневренной войны» при взаимодействии родов войск, акцент на наращивание огневой мощи '
         'или проведение крупных общевойсковых операций. В ходе учений очень ярко проявился полководческий талант '
         'генерала Жукова. Ему будет поручена разработка новой доктрины.',
         'The staff has finished its work on the new doctrine and laid several alternatives before us. Our army '
         'cannot be everything at once, so our decision determines what we rely on most: planning operations on '
         'the grand scale, waging a lightning war with all arms working together, piling up firepower, or mounting '
         'great combined-arms offensives. The exercises revealed a real gift for command in General Zhukov. He '
         'will be charged with working out the new doctrine.'),
        ('pussr.500.a', 'Большой план операции', 'Grand Battleplan'),
        ('PUSSR_ev500_a_tt',
         'Главная армейская доктрина будет заменена на §Y«Большой план операции»§!. Георгий Жуков становится доступен '
         'в роли советника как эксперт по этой доктрине.\n',
         'The Land Grand Doctrine will be replaced with §YGrand Battleplan§!. Georgy Zhukov becomes available as '
         'an advisor and an expert in this doctrine.\n'),
        ('pussr.500.b', 'Маневренная война', 'Mobile Warfare'),
        ('PUSSR_ev500_b_tt',
         'Главная армейская доктрина будет заменена на §Y«Маневренную войну»§!. Георгий Жуков становится доступен в '
         'роли советника как эксперт по этой доктрине.\n',
         'The Land Grand Doctrine will be replaced with §YMobile Warfare§!. Georgy Zhukov becomes available as an '
         'advisor and an expert in this doctrine.\n'),
        ('pussr.500.c', 'Превосходство огневой мощи', 'Superior Firepower'),
        ('PUSSR_ev500_c_tt',
         'Главная армейская доктрина будет заменена на §Y«Превосходство огневой мощи»§!. Георгий Жуков становится '
         'доступен в роли советника как эксперт по этой доктрине.\n',
         'The Land Grand Doctrine will be replaced with §YSuperior Firepower§!. Georgy Zhukov becomes available as '
         'an advisor and an expert in this doctrine.\n'),
        ('pussr.500.e', 'Усовершенствовать массированный штурм', 'Refine Mass Assault'),
        ('PUSSR_ev500_e_tt',
         'Массированный штурм остаётся главной армейской доктриной. Открывается возможность выбрать одну второстепенную '
         'доктрину. Георгий Жуков становится доступен в роли советника.\n',
         'Mass Assault remains the Land Grand Doctrine. One subdoctrine may now be chosen. Georgy Zhukov becomes '
         'available as an advisor.\n'),
        # the buttons of the player who has changed the main doctrine before the focus (the author, 17 December):
        # stay and the discount (f, g, h; only if the method of that doctrine is studied), return to Mass Assault
        # without the discount (m)
        ('pussr.500.f', 'Усовершенствовать большой план операции', 'Refine Grand Battleplan'),
        ('PUSSR_ev500_f_tt',
         'Большой план операции остаётся главной армейской доктриной. Открывается возможность выбрать одну '
         'второстепенную доктрину. Георгий Жуков становится доступен в роли советника как эксперт по этой доктрине.\n',
         'Grand Battleplan remains the Land Grand Doctrine. One subdoctrine may now be chosen. Georgy Zhukov becomes '
         'available as an advisor and an expert in this doctrine.\n'),
        ('pussr.500.g', 'Усовершенствовать маневренную войну', 'Refine Mobile Warfare'),
        ('PUSSR_ev500_g_tt',
         'Маневренная война остаётся главной армейской доктриной. Открывается возможность выбрать одну '
         'второстепенную доктрину. Георгий Жуков становится доступен в роли советника как эксперт по этой доктрине.\n',
         'Mobile Warfare remains the Land Grand Doctrine. One subdoctrine may now be chosen. Georgy Zhukov becomes '
         'available as an advisor and an expert in this doctrine.\n'),
        ('pussr.500.h', 'Усовершенствовать превосходство огневой мощи', 'Refine Superior Firepower'),
        ('PUSSR_ev500_h_tt',
         'Превосходство огневой мощи остаётся главной армейской доктриной. Открывается возможность выбрать одну '
         'второстепенную доктрину. Георгий Жуков становится доступен в роли советника как эксперт по этой доктрине.\n',
         'Superior Firepower remains the Land Grand Doctrine. One subdoctrine may now be chosen. Georgy Zhukov becomes '
         'available as an advisor and an expert in this doctrine.\n'),
        # the four secondary land doctrines are taken (the author, 24 December): the special forces
        ('pussr.500.s', 'Усилим войска спец. назначения', 'Strengthen the special forces'),
        ('PUSSR_ev500_s_mass_assault_tt',
         '§Y«Массированный штурм»§! остаётся главной армейской доктриной. Следующая доктрина войск специального назначения — бесплатно: главная, а если она уже взята — второстепенная. Георгий Жуков становится доступен в роли советника.\n',
         '§YMass Assault§! remains the Land Grand Doctrine. The next special forces doctrine costs nothing: the grand one, or a subdoctrine if the grand one is already taken. Georgy Zhukov becomes available as an advisor.\n'),
        ('PUSSR_ev500_s_grand_battleplan_tt',
         '§Y«Большой план операции»§! остаётся главной армейской доктриной. Следующая доктрина войск специального назначения — бесплатно: главная, а если она уже взята — второстепенная. Георгий Жуков становится доступен в роли советника как эксперт по этой доктрине.\n',
         '§YGrand Battleplan§! remains the Land Grand Doctrine. The next special forces doctrine costs nothing: the grand one, or a subdoctrine if the grand one is already taken. Georgy Zhukov becomes available as an advisor and an expert in this doctrine.\n'),
        ('PUSSR_ev500_s_mobile_warfare_tt',
         '§Y«Маневренная война»§! остаётся главной армейской доктриной. Следующая доктрина войск специального назначения — бесплатно: главная, а если она уже взята — второстепенная. Георгий Жуков становится доступен в роли советника как эксперт по этой доктрине.\n',
         '§YMobile Warfare§! remains the Land Grand Doctrine. The next special forces doctrine costs nothing: the grand one, or a subdoctrine if the grand one is already taken. Georgy Zhukov becomes available as an advisor and an expert in this doctrine.\n'),
        ('PUSSR_ev500_s_superior_firepower_tt',
         '§Y«Превосходство огневой мощи»§! остаётся главной армейской доктриной. Следующая доктрина войск специального назначения — бесплатно: главная, а если она уже взята — второстепенная. Георгий Жуков становится доступен в роли советника как эксперт по этой доктрине.\n',
         '§YSuperior Firepower§! remains the Land Grand Doctrine. The next special forces doctrine costs nothing: the grand one, or a subdoctrine if the grand one is already taken. Georgy Zhukov becomes available as an advisor and an expert in this doctrine.\n'),
        ('pussr.500.m', 'Вернуться к массированному штурму', 'Return to Mass Assault'),
        ('PUSSR_ev500_m_tt',
         'Главная армейская доктрина будет заменена на §Y«Массированный штурм»§!. Георгий Жуков становится доступен '
         'в роли советника как эксперт по этой доктрине.\n',
         'The Land Grand Doctrine will be replaced with §YMass Assault§!. Georgy Zhukov becomes available as an '
         'advisor and an expert in this doctrine.\n'),
    ]),
    # the reports after the exercises (the author's md file, 10 December): 501 British, 502 American, 503 German,
    # 504 Japanese; one title; the text is a despatch for the Politburo
    ('Army reports from the exercises', [
        ('PUSSR_report_title', 'Сводка с учений', 'Report from the Exercises'),
        ('pussr.501.t', '$PUSSR_report_title$', '$PUSSR_report_title$'),
        ('pussr.501.d',
         'В ходе тактических манёвров под Псковом наступление группы «Красных» затормозилось перед глубоко '
         'эшелонированной обороной «Синих», когда дневные атаки с ходу натыкались на плотный заградительный огонь и '
         'минные поля. Применив новую методику штабной подготовки, начальник штаба стрелкового полка капитан Волков '
         'организовал детальную разведку рубежей, составил поминутный график взаимодействия и под покровом ночи скрытно '
         'вывел ударные батальоны через разминированные сапёрами проходы. На рассвете, строго по фазам плана, пехота при '
         'поддержке тяжёлых танков и артиллерии стремительно заняла ключевые высоты и мгновенно закрепилась на них, '
         'сорвав контратаку резервов «Синих» и обеспечив «Красным» полную победу.\n\n'
         'На закрытом разборе приглашённые британские военные специалисты высоко оценили дисциплину войск и точность '
         'выполнения штабного замысла, отметив образцовую слаженность всех родов войск. По итогам учений признано, что '
         'прежняя практика поспешных атак без должной разведки, инженерной подготовки и координации ведёт к '
         'неоправданным потерям и потере темпа. Отныне подготовка РККА переводится на углублённое штабное планирование '
         'операций, отработку ночных действий, тесную увязку пехоты с сапёрами и тяжёлыми танками поддержки, а также '
         'быстрое инженерное закрепление на захваченных рубежах. Кроме того, ночные марши и преодоление заграждений в '
         'ходе манёвров позволили выявить ряд конструктивных недочётов и наметить доработки пехотного и инженерного '
         'снаряжения — в частности, по улучшению приборов ночного ориентирования, средств связи в батальонном звене и '
         'бронирования штурмовых машин.',
         "During tactical maneuvers near Pskov the Red force stalled before the Blue side's defense in depth: "
         'daylight attacks off the march ran straight into heavy barrage fire and minefields. Using the new method '
         'of staff work, Captain Volkov, chief of staff of a rifle regiment, had the lines reconnoitered in '
         'detail, drew up a minute-by-minute coordination schedule and under cover of night slipped his assault '
         'battalions through lanes cleared by the sappers. At dawn, phase by phase according to plan, the '
         'infantry, supported by heavy tanks and artillery, swiftly seized the key heights and dug in at once, '
         'wrecking the counterattack of the Blue reserves and giving the Reds complete victory.\n\nAt the closed '
         'debriefing the invited British specialists praised the discipline of the troops and the exactness with '
         'which the staff plan was carried out, and noted the model cooperation of all arms. The exercises showed '
         'that our old habit of hasty attacks without proper reconnaissance, engineer preparation or coordination '
         'leads to needless losses and a loss of tempo. From now on the Red Army will train in thorough staff '
         'planning, night operations, close teamwork of infantry with sappers and heavy support tanks, and quick '
         'digging-in on captured ground. The night marches and obstacle crossings also exposed a number of design '
         'faults and pointed to improvements in infantry and engineer equipment, above all better night navigation '
         'aids, signals at battalion level and armor for assault vehicles.'),
        ('pussr.501.a', 'Армия работает как часы!', 'The army runs like clockwork!'),
        ('pussr.502.t', '$PUSSR_report_title$', '$PUSSR_report_title$'),
        ('pussr.502.d',
         'В ходе артиллерийско-стрелковых манёвров под Лугой наступление группы «Красных» захлебнулось перед глубоко '
         'эшелонированным укрепрайоном «Синих», когда попытка прорвать оборону традиционным затяжным огневым валом лишь '
         'раскрыла направление удара и позволила противнику подтянуть резервы. Действуя по новой методике, начальник '
         'артиллерии дивизии майор Соколов по радиосвязи от передовых наблюдателей мгновенно перенацелил все дивизионы '
         'и приданные миномётные батареи, обрушив на ключевой узел обороны «Синих» одновременный залп с разных '
         'дистанций. Внезапный огневой шквал за несколько минут полностью подавил батареи и штаб обороняющихся, позволив '
         'пехоте и танкам «Красных» занять позиции практически без потерь и при бесперебойном подвозе боеприпасов '
         'автотранспортом.\n\n'
         'На закрытом разборе приглашённые американские военные специалисты высоко оценили точность расчётов и '
         'слаженность работы артиллеристов, отметив образцовую организацию огневого поражения. По итогам учений признано, '
         'что прежняя практика шаблонной артподготовки по площадям и негибкой, перегруженной обозами системы снабжения '
         'ведёт к колоссальному перерасходу снарядов и срыву темпов наступления. Отныне подготовка РККА переводится на '
         'централизованное управление огнём по вызовам передовых корректировщиков, максимальное насыщение войск '
         'средствами поддержки и создание моторизованных тыловых служб. Кроме того, интенсивная стрельба и марши в ходе '
         'манёвров позволили выявить ряд технических недочётов и наметить доработки конструкции орудий и тягачей — в '
         'частности, по повышению живучести стволов, упрощению прицельных приспособлений и унификации узлов ходовой части '
         'для ускорения полевого ремонта.',
         "During gunnery and infantry maneuvers near Luga the Red attack choked before the Blue side's deep "
         'fortified zone: trying to break through with the old, drawn-out creeping barrage only gave away the '
         'direction of the blow and let the enemy bring up reserves. Working the new way, Major Sokolov, the '
         'divisional artillery chief, took calls by radio from forward observers, switched every battalion and '
         'attached mortar battery at once and dropped a simultaneous salvo from several ranges on the key point of '
         "the Blue defense. Within minutes the sudden storm of fire had silenced the defenders' batteries and "
         'headquarters, and the Red infantry and tanks took the positions almost without loss, with trucks keeping '
         'the shells coming.\n\nAt the closed debriefing the invited American specialists praised the accuracy of '
         'the firing data and the teamwork of the gunners, and called the organization of fire exemplary. The '
         'exercises showed that routine area bombardment and a stiff supply system weighed down by wagon trains '
         'waste shells on a colossal scale and wreck the pace of an attack. From now on the Red Army will train in '
         'centralized fire control on the calls of forward spotters, the fullest provision of support weapons and '
         'motorized rear services. The heavy firing and marching also exposed technical faults and pointed to '
         'improvements in guns and tractors: longer barrel life, simpler sights and common running-gear parts for '
         'faster field repairs.'),
        ('pussr.502.a', 'Воюем металлом, а не людьми!', 'Fight with steel, not with men!'),
        ('pussr.503.t', '$PUSSR_report_title$', '$PUSSR_report_title$'),
        ('pussr.503.d',
         'В ходе манёвров под Бобруйском наступающая группа «Красных» увязла под плотным огнём противотанковой обороны '
         '«Синих», неся потери при попытке лобовой атаки в одном строю с пехотой. Вопреки прежним инструкциям командир '
         '2-й танковой роты старший лейтенант Громов по радиосвязи собрал взводы в единый ударный клин, оторвался от '
         'залёгших стрелковых цепей и на максимальной скорости обошёл узел сопротивления с фланга. Стремительно '
         'прорвавшись в тыл «Синих» при поддержке пикировщиков, рота разгромила штаб дивизии и перерезала линии связи, '
         'парализовав управление противника и обеспечив «Красным» досрочную победу.\n\n'
         'На закрытом разборе приглашённые германские специалисты дали действиям танкистов высочайшую оценку, отметив '
         'образцовое исполнение глубокого прорыва. По итогам манёвров признано, что прежнее распыление танков по '
         'стрелковым частям лишает их главного козыря — скорости и ударной мощи. Отныне подготовка РККА переводится на '
         'массированное применение танковых соединений, полную радиофикацию машин, тесное взаимодействие с мотопехотой и '
         'авиацией, а также поощрение инициативы командиров на местах. Кроме того, жёсткая эксплуатация техники в ходе '
         'учений позволила выявить узкие места и наметить конкретные доработки конструкции самих танков — в частности, '
         'по улучшению обзорности, эргономики башни и надёжности ходовой части на высоких скоростях.',
         'During maneuvers near Bobruisk the attacking Red force bogged down under the heavy fire of the Blue '
         'anti-tank defense, losing machines in a frontal attack made in one line with the infantry. Against the '
         'old instructions, Senior Lieutenant Gromov, commanding the 2nd Tank Company, gathered his platoons by '
         'radio into a single wedge, left the pinned riflemen behind and swept around the strongpoint on its flank '
         'at full speed. Bursting into the Blue rear with dive-bombers overhead, the company smashed a divisional '
         "headquarters and cut the signal lines, paralyzing the enemy's command and winning the Reds an early "
         'victory.\n\nAt the closed debriefing the invited German specialists gave the tank crews the highest '
         'marks and called the deep breakthrough exemplary. The maneuvers showed that scattering tanks among rifle '
         'units throws away their trump cards: speed and striking power. From now on the Red Army will train in '
         'the massed use of tank formations, a radio in every machine, close work with motorized infantry and '
         'aircraft, and initiative by commanders on the spot. Hard use of the machines also exposed weak points '
         'and pointed to changes in the tanks themselves, above all better vision, a roomier turret layout and '
         'running gear that holds up at high speed.'),
        ('pussr.503.a', 'Собираем танки в «кулаки»!', 'Mass the tanks into fists!'),
        ('pussr.504.t', '$PUSSR_report_title$', '$PUSSR_report_title$'),
        ('pussr.504.d',
         'В ходе полевых манёвров в Приморье наступление группы «Красных» оказалось под угрозой срыва: из-за распутицы и '
         'условных ударов авиации «Синих» колонны снабжения отстали, а войска остались без горячего питания и '
         'боеприпасов для тяжёлой артиллерии. Действуя по новой методике, командир стрелкового батальона капитан Морозов '
         'перевёл подразделения на строжайшую экономию патронов, организовал скрытный ночной марш-бросок по сопкам без '
         'обозов и силами штурмовых групп просочился в стыки обороны «Синих». На рассвете батальон стремительно '
         'перегруппировался и внезапным рукопашно-гранатным ударом захватил господствующие высоты и склады противника, '
         'обеспечив «Красным» полную победу.\n\n'
         'На закрытом разборе приглашённые японские военные инструкторы высоко оценили выносливость, стойкость и '
         'наступательный порыв бойцов, отметив образцовую скорость перегруппировки в сложных условиях. По итогам учений '
         'признано, что чрезмерная зависимость частей от громоздких тылов и ожидание подвоза припасов сковывают '
         'инициативу и лишают войска подвижности. Отныне подготовка РККА дополняется усиленной физической закалкой '
         'личного состава, обучением действиям в полном отрыве от баз снабжения, отработкой ночных штурмов и воспитанием '
         'высочайшего боевого духа, позволяющего бойцам переламывать ход боя даже при остром дефиците ресурсов. Кроме '
         'того, многодневный переход по пересечённой местности в ходе манёвров позволил выявить ряд конструктивных '
         'недочётов и наметить доработки пехотного вооружения и экипировки — в частности, по снижению веса носимого '
         'боекомплекта, повышению надёжности ручных гранат в сырости и улучшению эргономики походного снаряжения бойца.',
         'During field maneuvers in the Maritime Province the Red offensive came close to failing: deep mud and '
         'the notional air strikes of the Blue side left the supply columns far behind, and the troops had neither '
         'hot food nor shells for the heavy guns. Working the new way, Captain Morozov, commanding a rifle '
         'battalion, put his men on the strictest ration of cartridges, led them on a covert night march over the '
         'hills without their wagons and slipped assault groups through the junctions of the Blue defense. At dawn '
         'the battalion regrouped swiftly and with a sudden charge of bayonets and grenades took the commanding '
         "heights and the enemy's stores, giving the Reds complete victory.\n\nAt the closed debriefing the "
         'invited Japanese instructors praised the endurance, steadiness and attacking spirit of the soldiers and '
         'called the speed of regrouping in hard conditions exemplary. The exercises showed that leaning too '
         'heavily on a cumbersome rear and waiting for supplies fetters initiative and robs troops of mobility. '
         'From now on Red Army training adds harder physical conditioning, action far from supply bases, night '
         'assaults and the fostering of a fighting spirit that lets soldiers turn a battle even when everything '
         'runs short. The long march over broken country also exposed design faults and pointed to changes in '
         'infantry weapons and kit, above all a lighter load of ammunition, hand grenades that stay reliable in '
         'the damp and more comfortable field gear.'),
        ('pussr.504.a', 'Дух красноармейца не сломить!', "A Red Army man's spirit never "
                                                                                  'breaks!'),
    ]),
    # the lessons of a war won (the author, 24 December): 505 Britain, 506 USA, 507 Germany, 508 Japan
    ('Army lessons of the wars won', [
        ('pussr.505.t', 'Уроки войны с Великобританией', 'Lessons of the War with Britain'),
        ('pussr.505.d',
         'В ходе тяжелой войны с Великобританией мы столкнулись со всеми достоинствами и недостатками британской доктрины. И хотя мы одержали победу, наши генералы и адмиралы включили в наши воинские уставы лучшие стратегии и тактики бывшего противника. Взятые в плен военные специалисты помогли нам отработать изменения на маневрах. Обновленная доктрина Красной Армии стала более гибкой и адаптированной к современной войне.',
         'In the hard war with Great Britain we came up against all the strengths and weaknesses of the British doctrine. And although we won, our generals and admirals have written the best strategies and tactics of our former enemy into our service regulations. Captured military specialists helped us to work out the changes on maneuvers. The renewed doctrine of the Red Army has become more flexible and better suited to modern war.'),
        # the song: "The White Army, the Black Baron ... from the taiga to the British seas the Red Army is strongest"
        ('pussr.505.a', 'Красная Армия всех сильней!', 'The Red Army is the strongest of all!'),
        ('pussr.506.t', 'Уроки войны с США', 'Lessons of the War with the USA'),
        ('pussr.506.d',
         'В ходе тяжелой войны с Соединенными Штатами Америки мы столкнулись со всеми достоинствами и недостатками американской доктрины. И хотя мы одержали победу, наши генералы и адмиралы включили в наши воинские уставы лучшие стратегии и тактики бывшего противника. Взятые в плен военные специалисты помогли нам отработать изменения на маневрах. Обновленная доктрина Красной Армии стала более гибкой и адаптированной к современной войне.',
         'In the hard war with the United States of America we came up against all the strengths and weaknesses of the American doctrine. And although we won, our generals and admirals have written the best strategies and tactics of our former enemy into our service regulations. Captured military specialists helped us to work out the changes on maneuvers. The renewed doctrine of the Red Army has become more flexible and better suited to modern war.'),
        ('pussr.506.a', 'Красная Армия всех сильней!', 'The Red Army is the strongest of all!'),
        ('pussr.507.t', 'Уроки войны с Германией', 'Lessons of the War with Germany'),
        ('pussr.507.d',
         'В ходе тяжелой войны с Германией мы столкнулись со всеми достоинствами и недостатками германской доктрины. И хотя мы одержали победу, наши генералы и адмиралы включили в наши воинские уставы лучшие стратегии и тактики бывшего противника. Взятые в плен военные специалисты помогли нам отработать изменения на маневрах. Обновленная доктрина Красной Армии стала более гибкой и адаптированной к современной войне.',
         'In the hard war with Germany we came up against all the strengths and weaknesses of the German doctrine. And although we won, our generals and admirals have written the best strategies and tactics of our former enemy into our service regulations. Captured military specialists helped us to work out the changes on maneuvers. The renewed doctrine of the Red Army has become more flexible and better suited to modern war.'),
        ('pussr.507.a', 'Красная Армия всех сильней!', 'The Red Army is the strongest of all!'),
        ('pussr.508.t', 'Уроки войны с Японией', 'Lessons of the War with Japan'),
        ('pussr.508.d',
         'В ходе тяжелой войны с Японией мы столкнулись со всеми достоинствами и недостатками японской доктрины. И хотя мы одержали победу, наши генералы и адмиралы включили в наши воинские уставы лучшие стратегии и тактики бывшего противника. Взятые в плен военные специалисты помогли нам отработать изменения на маневрах. Обновленная доктрина Красной Армии стала более гибкой и адаптированной к современной войне.',
         'In the hard war with Japan we came up against all the strengths and weaknesses of the Japanese doctrine. And although we won, our generals and admirals have written the best strategies and tactics of our former enemy into our service regulations. Captured military specialists helped us to work out the changes on maneuvers. The renewed doctrine of the Red Army has become more flexible and better suited to modern war.'),
        ('pussr.508.a', 'Красная Армия всех сильней!', 'The Red Army is the strongest of all!'),
    ]),
    # millions of soldiers in tenths, the lines of the scripted text PUSSR_GetArmyManpowerMln (13 December, 00-1)
    ('Army manpower in millions', [
        ('PUSSR_mln_%d' % n, '%d,%d' % (n // 10, n % 10), '%d.%d' % (n // 10, n % 10)) for n in range(0, 61)
    ]),
]
