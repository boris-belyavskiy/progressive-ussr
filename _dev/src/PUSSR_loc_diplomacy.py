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
        ('PUSSR_liberation_training', 'Политическое обучение освободительных движений',
         'Political Training of Liberation Movements'),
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
         'Страны, на которые мы влияем. В слоты открытого влияния (до 3) и тайного влияния (до 2) страна выбирается '
         'на карте за §Y25§! политической власти; одна страна может стоять и в открытом, и в тайном слоте. Убрать '
         'страну можно бесплатно, щелчком по её флагу: всё, что ей уже дали наши решения, останется.',
         'The countries we influence. A country is chosen on the map for §Y25§! political power, for the slots of '
         'open influence (up to 3) and of covert influence (up to 2); one country may stand in an open and in a covert '
         'slot. A country is removed for free, by a click on its flag: whatever our decisions gave it stays.'),
        ('PUSSR_ci_open_title', 'Открытое влияние: [?PUSSR_ci_open^num] из 3',
         'Open influence: [?PUSSR_ci_open^num] of 3'),
        ('PUSSR_ci_covert_title', 'Тайное влияние: [?PUSSR_ci_covert^num] из 2',
         'Covert influence: [?PUSSR_ci_covert^num] of 2'),
        ('PUSSR_ci_security_title', 'Ревизия системы безопасности: [?PUSSR_ci_security^num] из 1',
         'Revision of the security system: [?PUSSR_ci_security^num] of 1'),
        ('PUSSR_ci_pick_button', 'Выбрать страну', 'Choose a country'),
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
        ('PUSSR_ci_confirm_text', 'Убрать §Y[?PUSSR_ci_confirm.GetNameDef]§! из слота?',
         'Remove §Y[?PUSSR_ci_confirm.GetNameDef]§! from the slot?'),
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
         '§G0,15§! в день (вдвое быстрее, если там стоят наши базы), а мы тратим столько же политической власти '
         'в день.',
         'Grants, exhibitions and lectures in §Y[FROM.GetNameDef]§!: for 90 days the support of communism there grows '
         'by §G0.15§! a day (twice as fast with our bases there), and we spend as much political power a day.'),
        ('PUSSR_ci_support_dynamic_modifier', 'Советское влияние', 'Soviet Influence'),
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
