"""Texts of the army direction (focus tree slides "Ветка армейских фокусов - 1, - 2, - 3", slide "Ветка
политических фокусов 3", design document "Армейские фокусы и решения"). The same rules as in PUSSR_loc.py.
Focuses that copy a vanilla one take its name and description ($KEY$); the texts that are ours are written here
(the descriptions are the agent's: the author's slides give effects only).
"""

SECTIONS = [
    ('Army focuses', [
        ('PUSSR_officer_amnesty', 'Амнистия репрессированных офицеров', 'Amnesty for Repressed Officers'),
        ('PUSSR_officer_amnesty_desc',
         'Тысячи командиров расстреляны или сидят в лагерях, а те, кто остался на свободе, боятся принять любое '
         'решение: за неудачу в приказе можно ответить жизнью. Армия, в которой командир не смеет командовать, '
         'воевать не сможет. Мы освободим осуждённых без вины, вернём им звания и места в строю, а оставшимся '
         'скажем прямо: за ошибку в бою командира будут судить товарищи по оружию, а не НКВД.',
         'Thousands of commanders have been shot or sit in the camps, and those who remain free are afraid to take '
         'any decision: a failed order can cost a life. An army whose commanders dare not command cannot fight. We '
         'will free those convicted without guilt and give them back their ranks and their places in the line, and '
         'we will tell the rest plainly: a commander who errs in battle will be judged by his comrades in arms, not '
         'by the NKVD.'),
        ('PUSSR_officer_amnesty_tt',
         'Изменить §Y$SOV_the_red_army_dynamic_modifier$§! следующим образом: \nПрирост опыта армии: §G+5,0%§! '
         '\nОрганизация дивизии: §G+5,0%§!\nПрирост освоения наземной доктрины: §G+5,0%§!\n',
         'Modify §Y$SOV_the_red_army_dynamic_modifier$§! by \nArmy Experience Gain: §G+5.0%§! '
         '\nDivision Organization: §G+5.0%§!\nLand Doctrine Mastery Gain: §G+5.0%§!\n'),
        ('PUSSR_doctrine_review', 'Ревизия доктрины и мобилизации', 'Revision of the Doctrine and the Mobilisation'),
        ('PUSSR_doctrine_review_desc',
         'Мобилизационные планы и уставы писались для другой войны. Мы пересмотрим их по итогам учений и разведданным: '
         'сколько людей мы можем призвать, как их обучить и чему учить командиров, чтобы армия в семьсот пятьдесят '
         'тысяч штыков стала не толпой, а оружием.',
         'The mobilisation plans and the regulations were written for another war. We will revise them in the light of '
         'the exercises and the intelligence: how many men we can call up, how to train them and what to teach the '
         'commanders, so that an army of seven hundred and fifty thousand bayonets becomes a weapon and not a crowd.'),
        ('PUSSR_doctrine_review_tt',
         '$SOV_modify_the_red_army_ns_intro$ \nПрирост опыта армии: §G+5,0%§! \n$MODIFIER_ARMY_ORG_FACTOR$: §G+5,0%§! '
         '\nПрирост освоения наземной доктрины: §G+5,0%§! \n$MODIFIER_CONSCRIPTION_FACTOR$: §G+10,0%§!\n',
         '$SOV_modify_the_red_army_ns_intro$ \nArmy Experience Gain: §G+5.0%§! \n$MODIFIER_ARMY_ORG_FACTOR$: §G+5.0%§! '
         '\nLand Doctrine Mastery Gain: §G+5.0%§! \n$MODIFIER_CONSCRIPTION_FACTOR$: §G+10.0%§!\n'),
        ('PUSSR_unity_of_command', 'Установление единоначалия в армии', 'Establishing Unity of Command in the Army'),
        ('PUSSR_unity_of_command_desc',
         'Двоевластие командира и комиссара медленно разрушает армию: приказ нужно согласовывать, а ответственность '
         'делить. Командир получит всю полноту власти, а политработники будут помогать ему, а не проверять.',
         'The double authority of the commander and the commissar slowly wears the army down: an order has to be '
         'agreed on and the responsibility shared. The commander will receive the whole of the authority, and the '
         'political workers will help him instead of checking on him.'),
        ('PUSSR_unity_of_command_tt',
         'Изменить §Y$SOV_politicized_military$§! следующим образом: \n$MODIFIER_COMMAND_ABILITIES_COST_FACTOR$: §G-10,0%§! \nСтоимость доктрин: §G-10,0%§! \n$MODIFIER_COMMAND_POWER_GAIN_MULT$: §G+10,0%§!\n',
         'Modify §Y$SOV_politicized_military$§! by \n$MODIFIER_COMMAND_ABILITIES_COST_FACTOR$: §G-10.0%§! \nDoctrine Cost: §G-10.0%§! \n$MODIFIER_COMMAND_POWER_GAIN_MULT$: §G+10.0%§!\n'),
        ('PUSSR_study_british_experience', 'Изучить британский опыт', 'Study the British Experience'),
        ('PUSSR_study_british_experience_desc',
         'У британцев есть опыт колониальных войн, десантных операций и тщательного планирования. Мы пошлём '
         'наблюдателей, переведём их уставы и посмотрим, что из этого пригодится нам.',
         'The British have the experience of colonial wars, landings and careful planning. We will send observers, '
         'translate their regulations and see what of it will be useful to us.'),
        ('PUSSR_study_british_experience_tt',
         'Добавить или изменить §Y$PUSSR_lessons_of_war_dynamic_modifier$§! следующим образом: \n$MODIFIER_MAX_PLANNING_FACTOR$: §G+10,0%§!\n',
         'Add or modify §Y$PUSSR_lessons_of_war_dynamic_modifier$§! by \n$MODIFIER_MAX_PLANNING_FACTOR$: §G+10.0%§!\n'),
        ('PUSSR_study_american_experience', 'Изучить американский опыт', 'Study the American Experience'),
        ('PUSSR_study_american_experience_desc',
         'Американцы лучше всех умеют снабжать армию: склады, грузовики, дороги, организация производства. Нам '
         'есть чему у них поучиться.',
         'The Americans are best at supplying an army: depots, trucks, roads, the organisation of production. We have '
         'something to learn from them.'),
        ('PUSSR_study_american_experience_tt',
         'Добавить или изменить §Y$PUSSR_lessons_of_war_dynamic_modifier$§! следующим образом: \n$MODIFIER_SUPPLY_CONSUMPTION_FACTOR$: §G-10,0%§!\n',
         'Add or modify §Y$PUSSR_lessons_of_war_dynamic_modifier$§! by \n$MODIFIER_SUPPLY_CONSUMPTION_FACTOR$: §G-10.0%§!\n'),
        ('PUSSR_study_german_experience', 'Изучить германский опыт', 'Study the German Experience'),
        ('PUSSR_study_german_experience_desc',
         'Германский генеральный штаб — школа, у которой учится вся Европа: взаимодействие танков, пехоты и '
         'авиации, жёсткая дисциплина и инициатива младших командиров.',
         'The German general staff is a school from which the whole of Europe learns: the co-operation of tanks, '
         'infantry and aircraft, strict discipline and the initiative of junior commanders.'),
        ('PUSSR_study_german_experience_tt',
         'Добавить или изменить §Y$PUSSR_lessons_of_war_dynamic_modifier$§! следующим образом: \n$MODIFIER_ARMY_ORG_FACTOR$: §G+5,0%§!\n',
         'Add or modify §Y$PUSSR_lessons_of_war_dynamic_modifier$§! by \n$MODIFIER_ARMY_ORG_FACTOR$: §G+5.0%§!\n'),
        ('PUSSR_study_japanese_experience', 'Изучить японский опыт', 'Study the Japanese Experience'),
        ('PUSSR_study_japanese_experience_desc',
         'Японская армия умеет быстро восстанавливаться и выдерживает тяготы, перед которыми отступают другие. Мы '
         'изучим, как она готовит солдат и пополняет части.',
         'The Japanese army recovers quickly and endures hardships before which others give way. We will study how it '
         'trains its soldiers and brings its units up to strength.'),
        ('PUSSR_study_japanese_experience_tt',
         'Добавить или изменить §Y$PUSSR_lessons_of_war_dynamic_modifier$§! следующим образом: \n$MODIFIER_ARMY_MORALE_FACTOR$: §G+10,0%§!\n',
         'Add or modify §Y$PUSSR_lessons_of_war_dynamic_modifier$§! by \n$MODIFIER_ARMY_MORALE_FACTOR$: §G+10.0%§!\n'),
        ('PUSSR_foreign_study_ns', 'Изучение иностранного опыта', 'Study of Foreign Experience'),
        ('PUSSR_foreign_study_ns_desc',
         'Наши офицеры в командировках, переводчики за работой, а часть заводов выпускает учебные пособия и '
         'наглядные модели вместо товаров для населения.',
         'Our officers are on missions abroad, the translators are at work, and some of the factories make textbooks '
         'and models instead of goods for the people.'),
        ('PUSSR_new_army_doctrine', 'Разработка новой армейской доктрины', 'Development of a New Army Doctrine'),
        ('PUSSR_new_army_doctrine_desc',
         'Мы изучили чужой опыт и провели свои учения. Пришло время свести всё в единую доктрину и выбрать, как '
         'будет воевать Красная Армия.',
         'We have studied the experience of others and held our own exercises. It is time to bring it together into '
         'a single doctrine and to choose how the Red Army will fight.'),
        ('PUSSR_exercises_two_tt', 'Проведены не менее §Y2§! военных игр по иностранной методике',
         'At least §Y2§! war games have been held after a foreign method'),
        # the condition on the soldiers in the divisions (the author, 9 December, 00-4): and how many are deployed now
        ('PUSSR_need_manpower_1200_tt',
         'В дивизиях размещено не менее §Y1,2 млн§! солдат (сейчас §Y[?SOV.deployed_army_manpower_k|0]§! тыс.)',
         'At least §Y1.2 million§! soldiers are deployed in divisions (now §Y[?SOV.deployed_army_manpower_k|0]§! thousand)'),
        ('PUSSR_need_manpower_1500_tt',
         'В дивизиях размещено не менее §Y1,5 млн§! солдат (сейчас §Y[?SOV.deployed_army_manpower_k|0]§! тыс.)',
         'At least §Y1.5 million§! soldiers are deployed in divisions (now §Y[?SOV.deployed_army_manpower_k|0]§! thousand)'),
        ('PUSSR_new_army_doctrine_tt',
         '$SOV_modify_the_red_army_ns_intro$ \n$MODIFIER_EXPERIENCE_LOSS_FACTOR$: §G-25,0%§!\n'
         'Прирост освоения наземной доктрины: §G+5,0%§!\n'
         'Будет пересмотрена главная армейская доктрина, Георгий Жуков станет экспертом выбранной доктрины\n',
         '$SOV_modify_the_red_army_ns_intro$ \n$MODIFIER_EXPERIENCE_LOSS_FACTOR$: §G-25.0%§!\n'
         'Land Doctrine Mastery Gain: §G+5.0%§!\n'
         'The main army doctrine will be reviewed; Georgy Zhukov becomes an expert of the chosen doctrine\n'),
        ('PUSSR_army_reorganisation', '$SOV_military_reorganization$', '$SOV_military_reorganization$'),
        ('PUSSR_army_reorganisation_desc', '$SOV_military_reorganization_desc$', '$SOV_military_reorganization_desc$'),
        ('PUSSR_army_reorganisation_tt',
         '$SOV_modify_the_red_army_ns_intro$ \nПрирост освоения наземной доктрины: §G+5,0%§! \n'
         'Стоимость проекта пехоты: §G-10,0%§! \nСтоимость проекта артиллерии: §G-10,0%§!\n',
         '$SOV_modify_the_red_army_ns_intro$ \nLand Doctrine Mastery Gain: §G+5.0%§! \n'
         'Infantry Unit Design Cost: §G-10.0%§! \nArtillery Unit Design Cost: §G-10.0%§!\n'),
        ('PUSSR_junior_officer_courses', 'Курсы младших офицеров', "Junior Officers' Courses"),
        ('PUSSR_junior_officer_courses_desc',
         'Армии не хватает лейтенантов, которые умеют не только выполнять приказ, но и принимать решение. Мы откроем '
         'краткие курсы при каждом округе: командиры взводов и рот будут выходить с них быстрее и лучше '
         'подготовленными.',
         'The army lacks lieutenants who can not only carry out an order but take a decision. We will open short '
         'courses in every district: platoon and company commanders will leave them sooner and better prepared.'),
        ('PUSSR_junior_officer_courses_tt',
         '$SOV_modify_the_red_army_ns_intro$ \n$MODIFIER_MAX_COMMAND_POWER$: §G+50§! '
         '\n$MODIFIER_ARMY_MORALE_FACTOR$: §G+10,0%§!\n',
         '$SOV_modify_the_red_army_ns_intro$ \n$MODIFIER_MAX_COMMAND_POWER$: §G+50§! '
         '\n$MODIFIER_ARMY_MORALE_FACTOR$: §G+10.0%§!\n'),
        ('PUSSR_combined_arms', 'Взаимодействие родов войск', 'Combined Arms'),
        ('PUSSR_combined_arms_desc',
         'Танк без пехоты слеп, пехота без артиллерии беспомощна, а ни тот ни другая без авиации не видят дальше '
         'горизонта. Штабные игры по взаимодействию родов войск научат командиров вести бой всеми силами сразу. Для '
         'руководства играми мы пригласим Константина Рокоссовского.',
         'A tank without infantry is blind, infantry without artillery is helpless, and neither sees past the horizon '
         'without aircraft. War games on the co-operation of the arms will teach commanders to fight with all their '
         'forces at once. We will invite Konstantin Rokossovsky to lead the games.'),
        ('PUSSR_combined_arms_tt',
         '$SOV_modify_the_red_army_ns_intro$ \n$MODIFIER_INITIATIVE_FACTOR$: §G+25,0%§! '
         '\n$MODIFIER_ARMY_ORG_FACTOR$: §G+5,0%§!\nКонстантин Рокоссовский становится доступен в роли советника\n',
         '$SOV_modify_the_red_army_ns_intro$ \n$MODIFIER_INITIATIVE_FACTOR$: §G+25.0%§! '
         '\n$MODIFIER_ARMY_ORG_FACTOR$: §G+5.0%§!\nKonstantin Rokossovsky becomes available as an adviser\n'),
        ('PUSSR_special_operations_directorate', 'Управление специальных операций', 'Special Operations Directorate'),
        ('PUSSR_special_operations_directorate_desc',
         'Диверсанты, разведчики и штурмовые группы должны подчиняться одному управлению: общая подготовка, общие '
         'задачи, общий учёт трофеев. Трофейная техника, захваченная в тылу врага, пойдёт в наши части.',
         'Saboteurs, scouts and assault groups must be under a single directorate: common training, common tasks, '
         'a common account of the spoils. Equipment captured behind the enemy lines will go to our units.'),
        ('PUSSR_special_operations_directorate_tt',
         '$SOV_modify_the_red_army_ns_intro$ \n$MODIFIER_SPECIAL_FORCES_CAP$: §G+10,0%§! '
         '\n$MODIFIER_EQUIPMENT_CAPTURE$: §G+10,0%§!\n',
         '$SOV_modify_the_red_army_ns_intro$ \n$MODIFIER_SPECIAL_FORCES_CAP$: §G+10.0%§! '
         '\n$MODIFIER_EQUIPMENT_CAPTURE$: §G+10.0%§!\n'),
        ('PUSSR_smersh', '$SOV_smersh$', '$SOV_smersh$'),
        ('PUSSR_smersh_desc', '$SOV_smersh_desc$', '$SOV_smersh_desc$'),
        ('PUSSR_political_instructors', 'Политинструкторы боевой подготовки', 'Political Instructors of Combat Training'),
        ('PUSSR_political_instructors_desc',
         'Беседа политрука должна быть такой же частью обучения, как стрельба и строевая. Мы подготовим политических '
         'инструкторов, которые объяснят бойцу, за что он сражается, и научат его воевать, а не только терпеть.',
         'A political instructor\'s talk must be as much a part of training as shooting and drill. We will train '
         'political instructors who will explain to the soldier what he fights for and teach him to fight and not '
         'merely to endure.'),
        ('PUSSR_political_instructors_tt',
         'Изменить §Y$SOV_politicized_military$§! следующим образом: \nСтоимость доктрин: §G-10,0%§! '
         '\n$MODIFIER_EXPERIENCE_LOSS_FACTOR$: §G-15,0%§! \nПрорыв: §G+5,0%§!\n',
         'Modify §Y$SOV_politicized_military$§! by \nDoctrine Cost: §G-10.0%§! '
         '\n$MODIFIER_EXPERIENCE_LOSS_FACTOR$: §G-15.0%§! \nBreakthrough: §G+5.0%§!\n'),
        ('PUSSR_seven_campaigns_tt', 'Проведено не менее §Y7§! пропагандистских кампаний',
         'At least §Y7§! propaganda campaigns have been held'),
        ('PUSSR_partisan_detachments', '$SOV_organization_of_the_partisans$', '$SOV_organization_of_the_partisans$'),
        ('PUSSR_partisan_detachments_desc', '$SOV_organization_of_the_partisans_desc$',
         '$SOV_organization_of_the_partisans_desc$'),
    ]),
    ('Army spirits', [
        ('PUSSR_politicized_army_dynamic_modifier', '$SOV_politicized_military$', '$SOV_politicized_military$'),
        ('PUSSR_red_army_dynamic_modifier', '$SOV_the_red_army_dynamic_modifier$',
         '$SOV_the_red_army_dynamic_modifier$'),
        ('PUSSR_lessons_of_war_dynamic_modifier', 'Уроки войны', 'Lessons of War'),
        ('PUSSR_lessons_equipment_tt', '[SOV.PUSSR_GetLessonsEquipmentLines]', '[SOV.PUSSR_GetLessonsEquipmentLines]'),
        ('PUSSR_lessons_line_ap', 'Бронебойность: §G+10,0%§!\n', 'Armour Piercing: §G+10.0%§!\n'),
        ('PUSSR_lessons_line_none', ' ', ' '),
        ('PUSSR_exercise_american_ns', 'Бронебойность после американских учений',
         'Armour piercing after the American exercises'),
        ('PUSSR_exercise_american_ns_desc', 'Скрытый дух: бронебойность оружия +10%.',
         'Hidden spirit: armour piercing of weapons +10%.'),
    ]),
    ('Army decisions and events', [
        ('PUSSR_army_exercises_category', 'Учения по иностранным методикам', 'Exercises after Foreign Methods'),
        ('PUSSR_army_exercises_category_desc',
         'Изучив чужой опыт, мы можем проверить его на своих войсках. Каждые учения идут 60 дней и стоят политической '
         'власти и оружия.',
         'Having studied the experience of others, we can try it on our own troops. Each exercise lasts 60 days and '
         'costs political power and weapons.'),
        ('PUSSR_exercise_british', 'Провести учения по британской методике', 'Hold Exercises after the British Method'),
        ('PUSSR_exercise_british_desc',
         'Стоимость: 50 политической власти, 5000 винтовок, 500 дополнительного оснащения. По завершении «Уроки '
         'войны»: скорость планирования +10%.',
         'Cost: 50 political power, 5000 rifles, 500 support equipment. On completion "Lessons of War": planning '
         'speed +10%.'),
        ('PUSSR_exercise_american', 'Провести учения по американской методике', 'Hold Exercises after the American Method'),
        ('PUSSR_exercise_american_desc',
         'Стоимость: 50 политической власти, 5000 винтовок, 500 артиллерийских орудий. По завершении «Уроки '
         'войны»: бронебойность +10%.',
         'Cost: 50 political power, 5000 rifles, 500 artillery pieces. On completion "Lessons of War": armour '
         'piercing +10%.'),
        ('PUSSR_exercise_german', 'Провести учения по германской методике', 'Hold Exercises after the German Method'),
        ('PUSSR_exercise_german_desc',
         'Стоимость: 50 политической власти, 5000 винтовок, 500 лёгких танков. По завершении «Уроки войны»: прорыв '
         '+10%.',
         'Cost: 50 political power, 5000 rifles, 500 light tanks. On completion "Lessons of War": breakthrough +10%.'),
        ('PUSSR_exercise_japanese', 'Провести учения по японской методике', 'Hold Exercises after the Japanese Method'),
        ('PUSSR_exercise_japanese_desc',
         'Стоимость: 50 политической власти, 7500 винтовок. По завершении «Уроки войны»: скорость пополнения +3,0%.',
         'Cost: 50 political power, 7500 rifles. On completion "Lessons of War": reinforce rate +3.0%.'),
        ('pussr.500.t', 'Новая армейская доктрина', 'A New Army Doctrine'),
        ('pussr.500.d',
         'Штаб закончил работу над новой доктриной. Чужой опыт и наши учения показали, как должна воевать армия '
         'страны, где фронт растянут на тысячи километров. Остался выбор: какой доктрине следовать, и Георгий Жуков '
         'возглавит её разработку.',
         'The staff has finished work on the new doctrine. The experience of others and our own exercises have shown '
         'how the army of a country whose front runs for thousands of kilometres must fight. One choice is left: which '
         'doctrine to follow; Georgy Zhukov will head its development.'),
        ('pussr.500.a', 'Большой план операций.', 'Grand Battle Plan.'),
        ('pussr.500.b', 'Молниеносная война.', 'Mobile Warfare.'),
        ('pussr.500.c', 'Превосходство огневой мощи.', 'Superior Firepower.'),
        ('pussr.500.e', 'Оставить массированный штурм: следующая сухопутная доктрина бесплатно.',
         'Keep Mass Assault: the next land doctrine is free.'),
    ]),
]
