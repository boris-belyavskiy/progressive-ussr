"""Texts of the diplomacy direction (focus tree slides "Ветка дипломатических фокусов - 1" and "- 2", slide "Ветка
политических фокусов 3", design document "Дипломатические фокусы и решения"). The same rules as in PUSSR_loc.py.
Focuses that copy a vanilla one take its name and description ($KEY$); the texts that are ours are written here.
"""

# the focuses that copy a vanilla one: our id -> the vanilla id
COPIES = [
    ('PUSSR_comintern', 'SOV_the_comintern'),
    ('PUSSR_eastern_allies_aid', 'SOV_development_aid_for_eastern_allies'),
    ('PUSSR_advisors_to_spain', 'SOV_send_military_advisors_to_spain'),
    ('PUSSR_annex_tannu_tuva', 'SOV_annex_tannu_tuva'),
]

_COPY_ROWS = []
for _ours, _van in COPIES:
    _COPY_ROWS.append((_ours, f'${_van}$', f'${_van}$'))
    _COPY_ROWS.append((f'{_ours}_desc', f'${_van}_desc$', f'${_van}_desc$'))

_INTRO = ('$PUSSR_comintern_intro$\n', '$PUSSR_comintern_intro$\n')

SECTIONS = [
    ('Diplomacy focuses', _COPY_ROWS + [
        ('PUSSR_civilian_attache_corps', 'Расширить корпус гражданских атташе', 'Expand the Corps of Civilian Attachés'),
        ('PUSSR_civilian_attache_corps_desc',
         'Военный атташе видит казармы и полигоны, а гражданский — заводы, университеты и газеты. Мы откроем при '
         'посольствах отделы по науке, культуре и торговле: они будут знать страну изнутри и находить в ней друзей.',
         'A military attaché sees barracks and ranges; a civilian one sees factories, universities and newspapers. We '
         'will open sections for science, culture and trade at our embassies: they will know the country from within '
         'and find friends in it.'),
        ('PUSSR_intelligence_network', 'Расширение разведсети', 'Expand the Intelligence Network'),
        ('PUSSR_intelligence_network_desc',
         'Чтобы помогать друзьям за границей, нужно знать, что там происходит на самом деле. Мы расширим сеть '
         'разведки, подготовим новых оперативников и научимся действовать тихо и дёшево.',
         'To help our friends abroad, we must know what really happens there. We will widen the intelligence network, '
         'train new operatives and learn to act quietly and cheaply.'),
        ('PUSSR_strategic_security', 'Ставка на стратегическую безопасность', 'Bet on Strategic Security'),
        ('PUSSR_strategic_security_desc',
         'Границы Союза длинны, а соседи не всегда дружелюбны. Мы пересмотрим систему безопасности: где нужен '
         'договор, где — базы, а где — новая граница. Для этой работы нам нужны опытные дипломаты обеих школ.',
         'The borders of the Union are long, and its neighbours are not always friendly. We will revise the system of '
         'security: where a treaty is needed, where bases, and where a new border. This work needs experienced '
         'diplomats of both schools.'),
        ('PUSSR_integrate_mongolia', 'Интеграция Монголии', 'Integrate Mongolia'),
        ('PUSSR_integrate_mongolia_desc',
         'Монгольская Народная Республика давно идёт рядом с нами. Мы предложим ей войти в советскую систему: '
         'общая оборона, общие планы и новые фабрики в степи.',
         'The Mongolian People\'s Republic has long walked beside us. We will offer it a place in the Soviet system: '
         'a common defence, common plans and new factories in the steppe.'),
        ('PUSSR_investments_for_bases', 'Инвестиции в обмен на базы', 'Investments in Exchange for Bases'),
        ('PUSSR_investments_for_bases_desc',
         'Иногда землю, важную для нашей безопасности, выгоднее купить, чем завоевать. Мы готовы платить фабриками '
         'и товарами, а народ, который знает, за что воюет, легче переносит тяготы войны.',
         'Sometimes land that matters to our security is cheaper to buy than to conquer. We are ready to pay in '
         'factories and goods, and a people that knows what it fights for bears the burden of war more easily.'),
        ('PUSSR_science_culture_grants', 'Гранты на науку и культуру', 'Grants for Science and Culture'),
        ('PUSSR_science_culture_grants_desc',
         'Лучший агитатор — учёный, которому мы помогли закончить работу, и художник, которого мы пригласили на '
         'выставку. Мы учредим международные гранты, и о советской стране заговорят те, кого слушают.',
         'The best agitator is a scientist we helped to finish his work and an artist we invited to an exhibition. We '
         'will found international grants, and those whom people listen to will speak of the Soviet country.'),
        ('PUSSR_liberation_training', 'Обучение освободительных движений',
         'Training of Liberation Movements'),
        ('PUSSR_liberation_training_desc',
         'Угнетённые народы мира борются за свободу, но им не хватает организации и знаний. Мы откроем для их '
         'активистов курсы политической и организационной работы.',
         'The oppressed peoples of the world fight for their freedom, but they lack organisation and knowledge. We will '
         'open courses of political and organisational work for their activists.'),
        ('PUSSR_liberation_supplies', 'Поставка ресурсов освободительным движениям',
         'Supply Liberation Movements'),
        ('PUSSR_liberation_supplies_desc',
         'Слова без оружия мало что значат перед карателями. Мы наладим тайные поставки движениям сопротивления, '
         'а заодно научимся закрывать такие же каналы против нас.',
         'Words without weapons mean little before punitive troops. We will set up secret supplies for the resistance '
         'movements and learn to close such channels against ourselves as well.'),
        ('PUSSR_military_cooperation', 'Программа военного сотрудничества', 'Military Cooperation Programme'),
        ('PUSSR_military_cooperation_desc',
         'Друзьям, которые нам доверяют, мы предложим защиту: советские базы, совместные учения и договоры. А '
         'правительствам, которые идут против воли своего народа, напомним, чья это страна.',
         'To friends who trust us we will offer protection: Soviet bases, joint exercises and treaties. And '
         'governments that go against the will of their people we will remind whose country it is.'),
        ('PUSSR_economic_integration', 'Программа экономической интеграции', 'Economic Integration Programme'),
        ('PUSSR_economic_integration_desc',
         'Союзники крепче, когда их хозяйства связаны общими планами. Мы откроем двери Коминтерна и Совета '
         'экономической взаимопомощи для стран, которые разделяют наш путь.',
         'Allies are stronger when their economies are bound by common plans. We will open the doors of the Comintern '
         'and of the Council for Mutual Economic Assistance to the countries that share our path.'),
        ('PUSSR_internationalist_volunteers', 'Школа добровольцев-интернационалистов',
         'School of Internationalist Volunteers'),
        ('PUSSR_internationalist_volunteers_desc',
         'Тысячи советских людей готовы ехать туда, где народ защищает свою свободу. Мы обучим их и будем '
         'отправлять туда, где они нужнее всего, не дожидаясь, пока мир окончательно охватит война.',
         'Thousands of Soviet people are ready to go where a people defends its freedom. We will train them and send '
         'them where they are needed most, without waiting for war to engulf the world.'),
        ('PUSSR_integration_protocols', 'Стандартизированные протоколы интеграции',
         'Standardised Integration Protocols'),
        ('PUSSR_integration_protocols_desc',
         'Каждая страна, которая хочет идти с нами дальше, должна знать, как это происходит: какие законы, какие '
         'обязательства и какие права. Мы запишем единые правила вступления в советскую систему.',
         'Every country that wants to go further with us must know how it is done: which laws, which duties and which '
         'rights. We will write down common rules for joining the Soviet system.'),
        ('PUSSR_internationalise_experience', 'Интернационализация советского опыта',
         'Internationalisation of the Soviet Experience'),
        ('PUSSR_internationalise_experience_desc',
         'Наш опыт строительства нового общества принадлежит не только нам. Республики, идущие нашим путём, '
         'получат его целиком: от школы управленцев до общих институтов.',
         'Our experience of building a new society does not belong to us alone. The republics that follow our path '
         'will receive all of it: from the school of administrators to common institutions.'),
    ]),
    ('Comintern spirit', [
        ('PUSSR_comintern_dynamic_modifier', '$SOV_the_comintern$', '$SOV_the_comintern$'),
        ('PUSSR_comintern_intro',
         'Национальный дух §Y$PUSSR_comintern_dynamic_modifier$§! изменится на:',
         'Modify the national spirit §Y$PUSSR_comintern_dynamic_modifier$§! by:'),
        ('PUSSR_comintern_created_tt',
         'Добавляет национальный дух §Y$PUSSR_comintern_dynamic_modifier$§!:\n'
         'Коммунистические страны: мнение о нас §G+25§!',
         'Adds the national spirit §Y$PUSSR_comintern_dynamic_modifier$§!:\n'
         'Communist countries: opinion of us §G+25§!'),
        ('PUSSR_comintern_extra_tt', '[SOV.PUSSR_GetCominternExtraLines]', '[SOV.PUSSR_GetCominternExtraLines]'),
        ('PUSSR_comintern_line_opinion', 'Коммунистические страны: мнение о нас §G+25§!\n',
         'Communist countries: opinion of us §G+25§!\n'),
        ('PUSSR_comintern_line_opinion_puppets',
         'Коммунистические страны: мнение о нас §G+25§!\nСтоимость марионеток на мирной конференции: §G-15%§!\n',
         'Communist countries: opinion of us §G+25§!\nPuppets at the peace conference cost: §G-15%§!\n'),
        ('PUSSR_ci_attaches_tt', _INTRO[0] + 'Ячейки для оперативников: §G+1§!',
         _INTRO[1] + 'Operative Slots: §G+1§!'),
        ('PUSSR_ci_network_tt',
         _INTRO[0] + 'Ячейки для оперативников: §G+1§!\nСтоимость подрывной деятельности: §G-75%§!',
         _INTRO[1] + 'Operative Slots: §G+1§!\nSubversive Activities Cost: §G-75%§!'),
        ('PUSSR_ci_bases_tt', _INTRO[0] + '$MODIFIER_STABILITY_WAR_FACTOR$: §G+15%§!',
         _INTRO[1] + '$MODIFIER_STABILITY_WAR_FACTOR$: §G+15%§!'),
        ('PUSSR_ci_grants_tt', _INTRO[0] + '$MODIFIER_BOOST_IDEOLOGY_MISSION_FACTOR$: §G+25%§!',
         _INTRO[1] + '$MODIFIER_BOOST_IDEOLOGY_MISSION_FACTOR$: §G+25%§!'),
        ('PUSSR_ci_training_tt', _INTRO[0] + '$MODIFIER_BOOST_RESISTANCE_FACTOR$: §G+25%§!',
         _INTRO[1] + '$MODIFIER_BOOST_RESISTANCE_FACTOR$: §G+25%§!'),
        ('PUSSR_ci_supplies_tt', _INTRO[0] + '$MODIFIER_INTELLIGENCE_AGENCY_DEFENSE$: §G+1,00§!',
         _INTRO[1] + '$MODIFIER_INTELLIGENCE_AGENCY_DEFENSE$: §G+1.00§!'),
        ('PUSSR_ci_cooperation_tt', _INTRO[0] + '$MODIFIER_PROPAGANDA_MISSION_FACTOR$: §G+25%§!',
         _INTRO[1] + '$MODIFIER_PROPAGANDA_MISSION_FACTOR$: §G+25%§!'),
        ('PUSSR_ci_volunteers_tt',
         _INTRO[0] + '$MODIFIER_SEND_VOLUNTEER_FACTOR$: §G+50%§!\n'
         'Уровень напряжённости для отправки добровольцев: §G-100%§!',
         _INTRO[1] + '$MODIFIER_SEND_VOLUNTEER_FACTOR$: §G+50%§!\n'
         'World tension required to send volunteers: §G-100%§!'),
        ('PUSSR_ci_experience_tt',
         _INTRO[0] + 'Ежедневный прирост автономии субъектов: §G-0,50§!\n'
         '$MODIFIER_ANNEX_SUBJECT_COST_FACTOR$: §G-50%§!\nСтоимость марионеток на мирной конференции: §G-15%§!',
         _INTRO[1] + 'Daily subject autonomy gain: §G-0.50§!\n'
         '$MODIFIER_ANNEX_SUBJECT_COST_FACTOR$: §G-50%§!\nPuppets at the peace conference cost: §G-15%§!'),
        ('PUSSR_ci_economic_tt',
         _INTRO[0] + '$MODIFIER_CONSUMER_GOODS_FACTOR$: §G-5%§!',
         _INTRO[1] + '$MODIFIER_CONSUMER_GOODS_FACTOR$: §G-5%§!'),
        ('PUSSR_ci_protocols_tt',
         _INTRO[0] + '$MODIFIER_POLITICAL_POWER_FACTOR$: §G+5%§!',
         _INTRO[1] + '$MODIFIER_POLITICAL_POWER_FACTOR$: §G+5%§!'),
        ('PUSSR_family_of_nations', 'Единая семья народов', 'One Family of Peoples'),
        ('PUSSR_family_of_nations_desc',
         'Народы, которые живут в Союзе, должны стать его полноправными гражданами, а не подданными. Мы откроем им '
         'дорогу в советские школы, на заводы и в органы власти, и каждый край, принявший советский уклад, войдёт в '
         'единую семью народов.',
         'The peoples who live in the Union must become its full citizens, not its subjects. We will open to them '
         'the way to Soviet schools, factories and organs of power, and every land that has accepted the Soviet way '
         'of life will join the one family of peoples.'),
        ('PUSSR_ci_family_tt',
         _INTRO[0] + '$MODIFIER_COMPLIANCE_GAIN_ADD$: §G+0,01§!',
         _INTRO[1] + '$MODIFIER_COMPLIANCE_GAIN_ADD$: §G+0.01§!'),
        ('PUSSR_integration_category', 'Интернациональная интеграция', 'International Integration'),
        ('PUSSR_integration_category_desc',
         'Народ, все регионы которого вошли в состав Союза и признали советскую власть (подчинение не ниже §Y80%§!), '
         'может стать частью единой семьи народов: его регионы станут национальными для СССР. Цена — §Y5§! '
         'политической власти и §Y7§! дней за каждый такой регион.',
         'A people whose every state has joined the Union and accepted the Soviet power (compliance §Y80%§! or more) '
         'may join the one family of peoples: its states become cores of the USSR. It costs §Y5§! political power '
         'and §Y7§! days for each such state.'),
        ('PUSSR_ci_integrate_nation', 'Интеграция народа: [FROM.GetName]', 'Integration of the People: [FROM.GetName]'),
        ('PUSSR_ci_integrate_nation_desc',
         'Все регионы, где живёт народ §Y[FROM.GetNameDef]§!, уже в составе Союза и признали советскую власть. '
         'Пора сделать их национальными регионами СССР.',
         'Every state where the people of §Y[FROM.GetNameDef]§! live is in the Union already and has accepted the '
         'Soviet power. It is time to make them cores of the USSR.'),
        ('PUSSR_ci_integrate_nation_tt',
         'Регионы, где живёт народ §Y[FROM.GetNameDef]§!, станут национальными для СССР.',
         'The states where the people of §Y[FROM.GetNameDef]§! live become cores of the USSR.'),
    ]),
    ('Diplomacy unlocks', [
        ('PUSSR_ci_security_unlocked_tt',
         'Открывает во вкладке решений §Y$SOV_the_comintern$§! слот §Y«Ревизия системы безопасности»§! и решение '
         '§Y«Ревизия системы безопасности»§!',
         'Unlocks the slot §Y"Revision of the Security System"§! and the decision §Y"Revision of the Security '
         'System"§! in the decision tab §Y$SOV_the_comintern$§!'),
        ('PUSSR_ci_advisors_unlocked_tt',
         '§Y$SOV_vyacheslav_molotov$§! и §Y$SOV_maksim_litvinov$§! становятся доступны как политические советники',
         '§Y$SOV_vyacheslav_molotov$§! and §Y$SOV_maksim_litvinov$§! become available as political advisors'),
        ('PUSSR_ci_buyout_unlocked_tt', 'Открывает решение §Y«Выкуп стратегического региона»§!',
         'Unlocks the decision §Y"Buy Out a Strategic Region"§!'),
        ('PUSSR_ci_support_unlocked_tt', 'Открывает решение §Y«Поддержка советского влияния»§!',
         'Unlocks the decision §Y"Support Soviet Influence"§!'),
        ('PUSSR_ci_resistance_unlocked_tt', 'Открывает решение §Y«Поддержать национальное сопротивление»§!',
         'Unlocks the decision §Y"Support the National Resistance"§!'),
        ('PUSSR_ci_weapons_unlocked_tt', 'Открывает решение §Y«Поставка оружия движению сопротивления»§!',
         'Unlocks the decision §Y"Supply Weapons to the Resistance"§!'),
        ('PUSSR_ci_bases_unlocked_tt', 'Открывает решение §Y«Разместить военные базы»§!',
         'Unlocks the decision §Y"Place Military Bases"§!'),
        ('PUSSR_ci_pressure_unlocked_tt', 'Открывает решение §Y«Надавить на правительство»§!',
         'Unlocks the decision §Y"Press the Government"§!'),
        ('PUSSR_ci_invite_unlocked_tt', 'Открывает решение §Y«Пригласить в Коминтерн»§!',
         'Unlocks the decision §Y"Invite to the Comintern"§!'),
        ('PUSSR_ci_comecon_unlocked_tt', 'Открывает решение §Y«Пригласить в СЭВ»§!',
         'Unlocks the decision §Y"Invite to the Comecon"§!'),
        ('PUSSR_ci_integration_unlocked_tt', 'Открывает решение §Y«Приглашение к интеграции»§!',
         'Unlocks the decision §Y"Invitation to Integration"§!'),
        ('PUSSR_ci_sovietise_unlocked_tt', 'Открывает решение §Y«Советизировать экономику»§!',
         'Unlocks the decision §Y"Sovietise the Economy"§!'),
    ]),
    ('Comintern tab', [
        ('PUSSR_comintern_category', '$SOV_the_comintern$', '$SOV_the_comintern$'),
        ('PUSSR_comintern_category_desc',
         'Цель Коммунистических партий всего мира — устроить Мировую Революцию пролетариата. Но выбор средств на пути '
         'к Революции не менее важен, чем конечная цель. Чем меньше крови прольётся и чем меньше выстрелов прогремит, '
         'тем лучше будет общество, которое мы строим. Мы будем действовать всеми доступными методами, но в первую '
         'очередь — будем стремиться мирно распространять наше влияние.',
         'The goal of the Communist Parties of the whole world is to bring about the World Revolution of the '
         'proletariat. But the choice of means on the way to the Revolution is no less important than the final goal. '
         'The less blood is shed and the fewer shots are fired, the better the society we build. We shall act by all '
         'available methods, but first of all we shall strive to spread our influence peacefully.'),
        # the window of the slots by the slide 22 (the author, 9 December): the rows, the numbers, the question
        ('PUSSR_ci_slot_o1', 'Открытое влияние 1', 'Open influence 1'),
        ('PUSSR_ci_slot_o2', 'Открытое влияние 2', 'Open influence 2'),
        ('PUSSR_ci_slot_o3', 'Открытое влияние 3', 'Open influence 3'),
        ('PUSSR_ci_slot_c1', 'Тайное влияние 1', 'Covert influence 1'),
        ('PUSSR_ci_slot_c2', 'Тайное влияние 2', 'Covert influence 2'),
        ('PUSSR_ci_slot_s1', 'Безопасность', 'Security'),
        ('PUSSR_ci_select_tt',
         'Щёлкните по строке, чтобы под окном остались действия для этой страны\nЩелчок по флагу — сменить цель влияния',
         'Click the row to leave only the actions for this country below the window\nA click on the flag changes the '
         'target of influence'),
        ('PUSSR_ci_stat_opinion', 'Мнение страны о нас:\n§Y[?THIS.opinion@SOV|+0]§!',
         'Opinion of us:\n§Y[?THIS.opinion@SOV|+0]§!'),
        ('PUSSR_ci_stat_power', 'Наша мощь против их:\n§Y[?THIS.PUSSR_ci_power|0]%§!',
         'Our power against theirs:\n§Y[?THIS.PUSSR_ci_power|0]%§!'),
        ('PUSSR_ci_stat_resistance', 'Цель сопротивления:\n§Y[?THIS.PUSSR_ci_res_target|0]%§!',
         'Target of the resistance:\n§Y[?THIS.PUSSR_ci_res_target|0]%§!'),
        ('PUSSR_ci_stat_claims', 'Число претензий:\n§Y[?THIS.PUSSR_ci_claims|0]§!',
         'Number of claims:\n§Y[?THIS.PUSSR_ci_claims|0]§!'),
        # the small slots of peoples under a covert slot (the author, slide 22): the choice on the map, compliance and
        # resistance of the people (p. 8-8)
        ('PUSSR_ci_pick_nation_button', 'Выбрать народ', 'Choose a people'),
        ('PUSSR_ci_pick_nation_tt',
         'Показать на карте регионы, по которым можно выбрать народ: регион с наибольшим населением народа в этой стране. '
         'Действия пойдут на все регионы народа в стране. Бесплатно.',
         'Show on the map the states by which a people can be chosen: the state of the people with the largest population '
         'in this country. The actions go to all the states of the people in the country. Free.'),
        ('PUSSR_ci_nation_wait', 'Народы появятся на карте через сутки', 'The peoples appear on the map in a day'),
        ('PUSSR_ci_picking_nation_hint', 'Щёлкните на карте по региону нужного народа.',
         'Click the state of the people on the map.'),
        ('PUSSR_ci_nation_flag_tt', '§Y[THIS.GetName]§!\nЩёлкните, чтобы сменить цель поддержки',
         '§Y[THIS.GetName]§!\nClick to change the target of support'),
        ('PUSSR_ci_stat_compliance', 'Подчинение: §Y[?THIS.PUSSR_ci_nat_comp|0]%§!',
         'Compliance: §Y[?THIS.PUSSR_ci_nat_comp|0]%§!'),
        ('PUSSR_ci_stat_people_resistance', 'Сопротивление: §Y[?THIS.PUSSR_ci_nat_res|0]%§!',
         'Resistance: §Y[?THIS.PUSSR_ci_nat_res|0]%§!'),
        ('PUSSR_ci_pick_nation', 'Выбрать народ', 'Choose a people'),
        ('PUSSR_ci_pick_nation_desc', 'Народ этого региона встанет в слот поддержки.',
         'The people of this state will take the slot of support.'),
        # the repeat of the decisions (a variable of the target, not a counter of the copy)
        ('PUSSR_ci_support_cd_tt', 'С конца прошлой поддержки в стране прошло не меньше §Y14§! дней',
         'At least §Y14§! days have passed since the end of the last support in the country'),
        ('PUSSR_ci_weapons_cd_tt', 'С конца прошлой поставки оружия этому народу прошло не меньше §Y14§! дней',
         'At least §Y14§! days have passed since the end of the last delivery of weapons to this people'),
        ('PUSSR_ci_confirm_title_influence', 'Сменить цель влияния', 'Change the target of influence'),
        ('PUSSR_ci_confirm_title_support', 'Сменить цель поддержки', 'Change the target of support'),
        ('PUSSR_ci_confirm_text_influence',
         'Вы уверены, что хотите прекратить операции в стране §Y[?PUSSR_ci_confirm.GetNameDef]§!?',
         'Are you sure you want to stop the operations in §Y[?PUSSR_ci_confirm.GetNameDef]§!?'),
        ('PUSSR_ci_confirm_text_support',
         'Вы уверены, что хотите прекратить поддержку: §Y[?PUSSR_ci_confirm.GetNameDef]§!?',
         'Are you sure you want to stop the support of §Y[?PUSSR_ci_confirm.GetNameDef]§!?'),
        ('PUSSR_ci_cancel_button', 'Отменить выбор', 'Cancel the choice'),
        ('PUSSR_ci_pick_open_tt',
         'Показать на карте страны, которые можно взять в слот открытого влияния (§Y25§! политической власти)',
         'Show on the map the countries that can be taken into a slot of open influence (§Y25§! political power)'),
        ('PUSSR_ci_pick_covert_tt',
         'Показать на карте страны, которые можно взять в слот тайного влияния (§Y25§! политической власти)',
         'Show on the map the countries that can be taken into a slot of covert influence (§Y25§! political power)'),
        ('PUSSR_ci_pick_security_tt',
         'Показать на карте наших соседей и страны, до которых можно добраться морем (§Y25§! политической власти)',
         'Show on the map our neighbours and the countries that can be reached by sea (§Y25§! political power)'),
        ('PUSSR_ci_picking_hint',
         'Щёлкните на карте по значку на столице нужной страны.',
         'Click the icon on the capital of the country on the map.'),
        ('PUSSR_ci_flag_tt', '§Y[THIS.GetName]§!\nЩёлкните, чтобы убрать страну из слота',
         '§Y[THIS.GetName]§!\nClick to remove the country from the slot'),
        ('PUSSR_ci_yes_button', 'Да', 'Yes'),
        ('PUSSR_ci_no_button', 'Нет', 'No'),
        ('PUSSR_ci_pick_open', 'Взять в открытое влияние: [FROM.Owner.GetName]',
         'Take into open influence: [FROM.Owner.GetName]'),
        ('PUSSR_ci_pick_covert', 'Взять в тайное влияние: [FROM.Owner.GetName]',
         'Take into covert influence: [FROM.Owner.GetName]'),
        ('PUSSR_ci_pick_security', 'Взять в ревизию безопасности: [FROM.Owner.GetName]',
         'Take into the revision of security: [FROM.Owner.GetName]'),
        ('PUSSR_ci_pick_open_desc', 'Страна §Y[FROM.Owner.GetNameDef]§! встанет в слот открытого влияния.',
         '§Y[FROM.Owner.GetNameDef]§! will take a slot of open influence.'),
        ('PUSSR_ci_pick_covert_desc', 'Страна §Y[FROM.Owner.GetNameDef]§! встанет в слот тайного влияния.',
         '§Y[FROM.Owner.GetNameDef]§! will take a slot of covert influence.'),
        ('PUSSR_ci_pick_security_desc',
         'Страна §Y[FROM.Owner.GetNameDef]§! встанет в слот ревизии системы безопасности.',
         '§Y[FROM.Owner.GetNameDef]§! will take the slot of the revision of the security system.'),
        ('PUSSR_ci_country_name', '[THIS.GetName]', '[THIS.GetName]'),
        ('PUSSR_ci_support_influence', 'Поддержка советского влияния', 'Support Soviet Influence'),
        ('PUSSR_ci_support_influence_desc',
         'Гранты, выставки и лекции в стране §Y[FROM.GetNameDef]§!: 90 дней поддержка коммунизма там растёт на '
         '[FROM.PUSSR_GetCiSupportRate], а мы тратим §R0,15§! политической власти в день.',
         'Grants, exhibitions and lectures in §Y[FROM.GetNameDef]§!: for 90 days the support of communism there grows '
         'by [FROM.PUSSR_GetCiSupportRate], and we spend §R0.15§! political power a day.'),
        # the rate in the description follows the bases (the author, 9 December, 8-5): PUSSR_GetCiSupportRate
        ('PUSSR_ci_rate_bases', '§G0,3§! в день (там стоят наши базы)', '§G0.3§! a day (our bases are there)'),
        ('PUSSR_ci_rate_plain', '§G0,15§! в день (вдвое быстрее, если там стоят наши базы)',
         '§G0.15§! a day (twice as fast with our bases there)'),
        # the clocks of the decisions, with the days left (8-7)
        ('PUSSR_ci_wait_red_tt',
         'Страна коммунистическая не меньше §Y60§! дней (осталось: §Y[?FROM.PUSSR_ci_left_red|0]§!)',
         'The country has been communist for at least §Y60§! days (left: §Y[?FROM.PUSSR_ci_left_red|0]§!)'),
        ('PUSSR_ci_wait_ally_tt',
         'Страна в нашем альянсе не меньше §Y60§! дней (осталось: §Y[?FROM.PUSSR_ci_left_ally|0]§!)',
         'The country has been in our faction for at least §Y60§! days (left: §Y[?FROM.PUSSR_ci_left_ally|0]§!)'),
        ('PUSSR_ci_wait_comecon_tt',
         'Страна в СЭВ не меньше §Y60§! дней (осталось: §Y[?FROM.PUSSR_ci_left_comecon|0]§!)',
         'The country has been in the Comecon for at least §Y60§! days (left: §Y[?FROM.PUSSR_ci_left_comecon|0]§!)'),
        ('PUSSR_ci_buyout_wait_tt', 'Страна не отказывала нам в продаже региона в последние §Y180§! дней',
         'The country has not refused to sell us a region in the last §Y180§! days'),
        ('PUSSR_ci_revision_one_tt', 'Другая претензия сейчас не оформляется',
         'No other claim is being made now'),
        ('PUSSR_ci_supply_stock_tt',
         'На складе не меньше §Y5000§! винтовок, §Y1000§! единиц дополнительного оснащения, §Y500§! артиллерии, '
         '§Y100§! грузовиков и §Y10§! поездов',
         'The stockpile has at least §Y5000§! rifles, §Y1000§! support equipment, §Y500§! artillery, §Y100§! trucks '
         'and §Y10§! trains'),
        ('PUSSR_ci_support_dynamic_modifier', 'Советское влияние', 'Soviet Influence'),
    ]),
    ('Open influence', [
        ('PUSSR_ci_military_bases', 'Разместить военные базы', 'Place Military Bases'),
        ('PUSSR_ci_military_bases_desc',
         'Через 14 дней §Y[FROM.GetNameDef]§! получит предложение разместить у себя советские базы: проход войск, '
         'авиации и флота и пакт о ненападении. Шанс согласия зависит от соотношения мощи нашего альянса и её '
         'альянса. Нужно больше §Y25%§! поддержки коммунизма в стране.',
         'In 14 days §Y[FROM.GetNameDef]§! will be offered Soviet bases: passage of troops, planes and ships and a '
         'non-aggression pact. The chance that it accepts depends on the power of our faction against its faction. '
         'More than §Y25%§! support of communism in the country is needed.'),
        ('PUSSR_ci_press_government', 'Надавить на правительство', 'Press the Government'),
        ('PUSSR_ci_press_government_desc',
         'Через 14 дней в стране §Y[FROM.GetNameDef]§! пройдёт народный референдум о смене правительства. Нужно '
         'больше §Y50%§! поддержки коммунизма в стране.',
         'In 14 days a people\'s referendum on a change of government will be held in §Y[FROM.GetNameDef]§!. More '
         'than §Y50%§! support of communism in the country is needed.'),
        ('PUSSR_ci_invite_comintern', 'Пригласить в Коминтерн', 'Invite to the Comintern'),
        ('PUSSR_ci_invite_comintern_desc',
         'Через 14 дней §Y[FROM.GetNameDef]§! получит приглашение в наш альянс; если она состоит в другом альянсе, '
         'то, согласившись, перейдёт к нам. Шанс согласия зависит от её мнения о нас. Страна должна быть '
         'независимой и коммунистической не меньше 60 дней.',
         'In 14 days §Y[FROM.GetNameDef]§! will be invited to our faction; if it is in another faction, it comes over '
         'to us when it accepts. The chance depends on its opinion of us. The country must be independent and '
         'communist for at least 60 days.'),
        ('PUSSR_ci_invite_comecon', 'Пригласить в СЭВ', 'Invite to the Comecon'),
        ('PUSSR_ci_invite_comecon_desc',
         'Через 14 дней §Y[FROM.GetNameDef]§! получит приглашение в Совет экономической взаимопомощи. Шанс '
         'согласия зависит от её мнения о нас. Страна должна быть в нашем альянсе не меньше 60 дней.',
         'In 14 days §Y[FROM.GetNameDef]§! will be invited to the Council for Mutual Economic Assistance. The chance '
         'depends on its opinion of us. The country must be in our faction for at least 60 days.'),
        ('PUSSR_ci_invite_integration', 'Приглашение к интеграции', 'Invitation to Integration'),
        ('PUSSR_ci_invite_integration_desc',
         'Через 60 дней §Y[FROM.GetNameDef]§! получит предложение стать нашей марионеткой. Шанс согласия равен '
         'её мнению о нас. Страна должна быть в СЭВ не меньше 60 дней.',
         'In 60 days §Y[FROM.GetNameDef]§! will be offered to become our puppet. The chance equals its opinion of us. '
         'The country must be in the Comecon for at least 60 days.'),
        ('PUSSR_ci_sovietise_economy', 'Советизировать экономику', 'Sovietise the Economy'),
        ('PUSSR_ci_sovietise_economy_desc',
         'Через 60 дней наша марионетка §Y[FROM.GetNameDef]§! получит закон §Y$PUSSR_socialist_economy$§!, который '
         'всегда будет таким же, как у нас.',
         'In 60 days our puppet §Y[FROM.GetNameDef]§! will get the law §Y$PUSSR_socialist_economy$§!, always the same '
         'as ours.'),
        ('PUSSR_comecon_dynamic_modifier', 'СЭВ', 'Comecon'),
        ('PUSSR_comecon_subject_dynamic_modifier', 'СЭВ', 'Comecon'),
        ('PUSSR_ci_comecon_joined_tt',
         'Получаем модификатор §YСЭВ§!:\nФабрики, производящие товары народного потребления: §G-15%§!',
         'We get the modifier §YComecon§!:\nConsumer Goods Factories: §G-15%§!'),
        ('pussr.810.t', 'Советские базы', 'Soviet Bases'),
        ('pussr.810.d',
         'Москва предлагает разместить в нашей стране советские военные базы: проход войск, авиации и флота и пакт '
         'о ненападении. Советский Союз силён, и отказ может дорого нам обойтись.',
         'Moscow offers to place Soviet military bases in our country: passage of troops, planes and ships and a '
         'non-aggression pact. The Soviet Union is strong, and a refusal may cost us dearly.'),
        ('pussr.810.a', 'Согласиться', 'Agree'),
        ('pussr.810.b', 'Отказать', 'Refuse'),
        ('pussr.811.t', 'Базы согласованы', 'The Bases Are Agreed'),
        ('pussr.811.d', 'Правительство §Y[FROM.GetNameDef]§! согласилось на наши условия.',
         'The government of §Y[FROM.GetNameDef]§! has agreed to our terms.'),
        ('pussr.811.a', 'Хорошо', 'Good'),
        ('pussr.812.t', 'Отказ в базах', 'The Bases Are Refused'),
        ('pussr.812.d', 'Правительство §Y[FROM.GetNameDef]§! отвергло наше предложение. Отношения ухудшились.',
         'The government of §Y[FROM.GetNameDef]§! has turned down our offer. Relations have worsened.'),
        ('pussr.812.a', 'Жаль', 'A pity'),
        ('pussr.820.t', 'Народный референдум', 'A People\'s Referendum'),
        ('pussr.820.d',
         'Под давлением улицы и Москвы правительство вынесло на референдум вопрос о смене власти. Народ высказался '
         'за правительство коммунистов, которое будет проводить всеобщие выборы раз в четыре года.',
         'Under the pressure of the street and of Moscow the government has put the change of power to a referendum. '
         'The people have voted for a communist government that will hold general elections every four years.'),
        ('pussr.820.a', 'Воля народа', 'The will of the people'),
        ('pussr.821.t', 'Референдум прошёл', 'The Referendum Is Over'),
        ('pussr.821.d', 'В стране §Y[FROM.GetNameDef]§! к власти пришли коммунисты.',
         'The communists have come to power in §Y[FROM.GetNameDef]§!.'),
        ('pussr.821.a', 'Отлично', 'Excellent'),
        ('pussr.830.t', 'Приглашение в Коминтерн', 'An Invitation to the Comintern'),
        ('pussr.830.d',
         'Советский Союз приглашает нас вступить в Коминтерн. Если мы состоим в другом альянсе, нам придётся его '
         'покинуть.',
         'The Soviet Union invites us to join the Comintern. If we are in another faction, we will have to leave it.'),
        ('pussr.830.a', 'Вступить', 'Join'),
        ('pussr.830.b', 'Отказаться', 'Decline'),
        ('pussr.831.t', 'Новый член Коминтерна', 'A New Member of the Comintern'),
        ('pussr.831.d', '§Y[FROM.GetNameDef]§! вступила в Коминтерн.', '§Y[FROM.GetNameDef]§! has joined the Comintern.'),
        ('pussr.831.a', 'Добро пожаловать', 'Welcome'),
        ('pussr.832.t', 'Отказ от вступления', 'The Invitation Is Declined'),
        ('pussr.832.d', '§Y[FROM.GetNameDef]§! отклонила приглашение в Коминтерн.',
         '§Y[FROM.GetNameDef]§! has declined the invitation to the Comintern.'),
        ('pussr.832.a', 'Жаль', 'A pity'),
        ('pussr.840.t', 'Приглашение в СЭВ', 'An Invitation to the Comecon'),
        ('pussr.840.d',
         'Советский Союз приглашает нас в Совет экономической взаимопомощи: общие планы, взаимные поставки и '
         'помощь в производстве товаров для населения.',
         'The Soviet Union invites us to the Council for Mutual Economic Assistance: common plans, mutual deliveries '
         'and help in producing goods for the population.'),
        ('pussr.840.a', 'Вступить', 'Join'),
        ('pussr.840.b', 'Отказаться', 'Decline'),
        ('pussr.841.t', 'Новый член СЭВ', 'A New Member of the Comecon'),
        ('pussr.841.d', '§Y[FROM.GetNameDef]§! вступила в СЭВ.', '§Y[FROM.GetNameDef]§! has joined the Comecon.'),
        ('pussr.841.a', 'Хорошо', 'Good'),
        ('pussr.842.t', 'Отказ от СЭВ', 'The Comecon Is Declined'),
        ('pussr.842.d', '§Y[FROM.GetNameDef]§! отклонила приглашение в СЭВ.',
         '§Y[FROM.GetNameDef]§! has declined the invitation to the Comecon.'),
        ('pussr.842.a', 'Жаль', 'A pity'),
        ('pussr.850.t', 'Предложение интеграции', 'An Offer of Integration'),
        ('pussr.850.d',
         'Москва предлагает нам войти в советскую систему: оборону и внешнюю политику берёт на себя Советский Союз, '
         'а наша экономика будет работать вместе с советской.',
         'Moscow offers us a place in the Soviet system: the Soviet Union takes over our defence and foreign policy, '
         'and our economy will work together with the Soviet one.'),
        ('pussr.850.a', 'Принять', 'Accept'),
        ('pussr.850.b', 'Отказаться', 'Decline'),
        ('pussr.851.t', 'Интеграция принята', 'The Integration Is Accepted'),
        ('pussr.851.d', '§Y[FROM.GetNameDef]§! вошла в советскую систему.',
         '§Y[FROM.GetNameDef]§! has joined the Soviet system.'),
        ('pussr.851.a', 'Отлично', 'Excellent'),
        ('pussr.852.t', 'Интеграция отклонена', 'The Integration Is Declined'),
        ('pussr.852.d', '§Y[FROM.GetNameDef]§! отклонила наше предложение.',
         '§Y[FROM.GetNameDef]§! has declined our offer.'),
        ('pussr.852.a', 'Жаль', 'A pity'),
    ]),
    ('Covert influence and security', [
        ('PUSSR_ci_support_resistance', 'Поддержать национальное сопротивление: [FROM.GetAdjective]',
         'Support the National Resistance: [FROM.GetAdjective]'),
        ('PUSSR_ci_support_resistance_desc',
         'Через 30 дней во всех регионах, где народ §Y[FROM.GetNameDef]§! живёт под властью страны тайного '
         'влияния, согласие с властью упадёт, сопротивление вырастет, а следующий год оно будет расти быстрее. '
         'Пока решение идёт, производительность заводов ниже.',
         'In 30 days, in every state where the people of §Y[FROM.GetNameDef]§! live under a country of covert '
         'influence, compliance will fall, resistance will grow, and for a year it will grow faster. While the '
         'decision runs, factory output is lower.'),
        ('PUSSR_ci_cost_cp_25', '£command_power §Y25§!', '£command_power §Y25§!'),
        ('PUSSR_ci_cost_cp_25_blocked', '£command_power §R25§!', '£command_power §R25§!'),
        ('PUSSR_ci_cost_cp_25_tooltip', 'Стоит §Y25§! командования', 'Costs §Y25§! command power'),
        ('PUSSR_ci_supply_weapons', 'Поставка оружия движению сопротивления: [FROM.GetAdjective]',
         'Supply Weapons to the Resistance: [FROM.GetAdjective]'),
        ('PUSSR_ci_supply_weapons_desc',
         'Через 60 дней с нашего склада уйдут 5000 винтовок, 1000 единиц дополнительного оснащения, 500 орудий, '
         '100 грузовиков и 10 поездов. Сопротивление народа §Y[FROM.GetNameDef]§! вырастет сразу, а оружие он '
         'получит, когда поднимет восстание и станет страной. Пока решение идёт, мы тратим §Y0,15§! '
         'политической власти в день.',
         'In 60 days 5000 rifles, 1000 support equipment, 500 guns, 100 trucks and 10 trains will leave our '
         'stockpile. The resistance of the people of §Y[FROM.GetNameDef]§! grows at once, and it gets the weapons '
         'when it rises and becomes a country. While the decision runs we spend §Y0.15§! political power a day.'),
        ('PUSSR_ci_security_revision', 'Ревизия системы безопасности: [FROM.GetName]',
         'Revision of the Security System: [FROM.GetName]'),
        ('PUSSR_ci_security_revision_desc',
         'Через 30 дней Советский Союз заявит претензию на регион §Y[FROM.GetName]§!.',
         'In 30 days the Soviet Union will claim §Y[FROM.GetName]§!.'),
        ('PUSSR_ci_buyout', 'Выкуп стратегического региона', 'Buy Out a Strategic Region'),
        ('PUSSR_ci_buyout_desc',
         'Через 30 дней §Y[FROM.GetNameDef]§! получит предложение продать нам все регионы, на которые у нас есть '
         'претензии. Шанс согласия зависит от соотношения мощи наших альянсов. Отказ испортит отношения; мы решим, '
         'добиваться ли цели войны.',
         'In 30 days §Y[FROM.GetNameDef]§! will be offered to sell us every state we claim. The chance depends on the '
         'power of our factions. A refusal spoils relations; we shall decide whether to seek a war goal.'),
        ('PUSSR_ci_resistance_state_modifier', 'Советская поддержка сопротивления',
         'Soviet Support for the Resistance'),
        ('PUSSR_ci_buyout_buyer_modifier', 'Выкуп региона', 'Buy-out of a Region'),
        ('PUSSR_ci_buyout_seller_modifier', 'Выкуп региона', 'Buy-out of a Region'),
        ('PUSSR_ci_buyout_accepted_tt',
         'Все регионы, на которые у СССР есть претензии, переходят к СССР\nНа 90 дней: §YВыкуп региона§! — '
         'фабрики, производящие товары народного потребления: меньше на столько фабрик, сколько СССР отдаёт на свои',
         'Every state the USSR claims goes to the USSR\nFor 90 days: §YBuy-out of a Region§! - consumer goods '
         'factories: fewer by as many factories as the USSR gives to its own'),
        ('pussr.860.t', 'Выкуп региона', 'The Buy-out of a Region'),
        ('pussr.860.d',
         'Москва предлагает выкупить у нас земли, которые считает важными для своей безопасности. Взамен Советский '
         'Союз на три месяца возьмёт на себя часть наших расходов на товары для населения. Отказ может обернуться '
         'войной.',
         'Moscow offers to buy from us the lands it considers vital for its security. In return the Soviet Union will '
         'take over part of our spending on consumer goods for three months. A refusal may mean war.'),
        ('pussr.860.a', 'Согласиться', 'Agree'),
        ('pussr.860.b', 'Отказать', 'Refuse'),
        ('pussr.861.t', 'Регион выкуплен', 'The Region Is Bought'),
        ('pussr.861.d', '§Y[FROM.GetNameDef]§! согласилась продать нам спорные регионы.',
         '§Y[FROM.GetNameDef]§! has agreed to sell us the disputed states.'),
        ('pussr.861.a', 'Отлично', 'Excellent'),
        ('pussr.862.t', 'Отказ в выкупе', 'The Buy-out Is Refused'),
        ('pussr.862.d',
         '§Y[FROM.GetNameDef]§! отказалась продать нам спорные регионы. Отношения испорчены. Решим, что делать '
         'дальше.',
         '§Y[FROM.GetNameDef]§! has refused to sell us the disputed states. Relations are spoiled. We must decide what '
         'to do next.'),
        ('pussr.862.a', 'Мы раздавим их за пару недель', 'We shall crush them in a couple of weeks'),
        ('pussr.862.b', 'Не стоит сейчас нагнетать обстановку', 'It is not the time to heat things up'),
        ('PUSSR_ci_buyout_crush_tt',
         'У нас появится цель войны против §Y[FROM.GetNameDef]§! на §Y180§! дней\nОтношения между странами '
         'ухудшатся на §R25§!',
         'We get a war goal against §Y[FROM.GetNameDef]§! for §Y180§! days\nRelations between the countries worsen '
         'by §R25§!'),
        ('PUSSR_ci_buyout_calm_tt',
         'Отношения между нашими странами и §Y[FROM.GetNameDef]§! ухудшатся на §R25§!',
         'Relations between us and §Y[FROM.GetNameDef]§! worsen by §R25§!'),
        ('PUSSR_ci_buyout_tension', 'Спор о выкупе региона', 'The dispute over the buy-out of a region'),
    ]),
    ('Mongolia', [
        ('PUSSR_ci_mongolia_offer_tt',
         '§YМонголии§! будет предложено стать нашей марионеткой. Шанс согласия зависит от её мнения о нас.',
         '§YMongolia§! will be offered to become our puppet. The chance that it accepts depends on its opinion of us.'),
        ('PUSSR_ci_mongolia_accepts_tt',
         '§YМонголия§! становится нашей марионеткой\nДва её региона получают по §G2§! ячейки строительства и по '
         '§G2§! гражданские фабрики\nЕсли у нас был закон §Y$PUSSR_socialist_economy$§!, Монголия получает его',
         '§YMongolia§! becomes our puppet\nTwo of its states get §G2§! building slots and §G2§! civilian factories '
         'each\nIf we had the law §Y$PUSSR_socialist_economy$§!, Mongolia gets it'),
        ('pussr.800.t', 'Интеграция с СССР', 'Integration with the USSR'),
        ('pussr.800.d',
         'Москва предлагает нам войти в советскую систему. Оборону и внешнюю политику Советский Союз берёт на себя, '
         'а взамен обещает построить у нас фабрики и помочь с хозяйством. Наше правительство должно решить, '
         'принять ли это предложение.',
         'Moscow offers us a place in the Soviet system. The Soviet Union will take over our defence and foreign '
         'policy, and in return promises to build factories here and to help our economy. Our government must decide '
         'whether to accept the offer.'),
        ('pussr.800.a', 'Принять предложение', 'Accept the offer'),
        ('pussr.800.b', 'Отказаться', 'Refuse'),
        ('pussr.801.t', 'Монголия приняла предложение', 'Mongolia Accepts'),
        ('pussr.801.d',
         'Правительство в Улан-Баторе согласилось войти в советскую систему. Наши инженеры уже едут строить '
         'фабрики.',
         'The government in Ulaanbaatar has agreed to join the Soviet system. Our engineers are already on their way '
         'to build factories.'),
        ('pussr.801.a', 'Добро пожаловать', 'Welcome'),
        ('pussr.802.t', 'Монголия отказалась', 'Mongolia Refuses'),
        ('pussr.802.d',
         'Правительство в Улан-Баторе отклонило наше предложение. Отношения с Монголией заметно охладели.',
         'The government in Ulaanbaatar has turned down our offer. Our relations with Mongolia have cooled.'),
        ('pussr.802.a', 'Жаль', 'A pity'),
        ('PUSSR_comintern_opinion', '$SOV_the_comintern$', '$SOV_the_comintern$'),
        ('PUSSR_ci_refused_opinion', 'Отказ от предложения СССР', 'Refused an offer of the USSR'),
    ]),
]


# The decisions of the slots and the blocks of the slots (PUSSR_diplomacy.py): the text of a decision is written once above,
# the copy of every slot takes it; a block has a name and no description (the author, 9 December)
import PUSSR_diplomacy as DP  # noqa: E402

_TEXT = {_k: (_ru, _en) for _title, _rows in SECTIONS for _k, _ru, _en in _rows}
_SLOT_ROWS = []
for _key, _kind, _num, _ru, _en, _prio in DP.SLOTS:
    for _d in DP.decision_names(_kind):
        for _suffix in ('', '_desc'):
            _SLOT_ROWS.append((f'{_d}_{_key}{_suffix}',) + _TEXT[_d + _suffix])
    _SLOT_ROWS.append((f'PUSSR_ci_{_key}_category', _ru, _en))
    _SLOT_ROWS.append((f'PUSSR_ci_{_key}_category_desc', '', ''))
SECTIONS.append(('Slots of the Comintern', _SLOT_ROWS))
