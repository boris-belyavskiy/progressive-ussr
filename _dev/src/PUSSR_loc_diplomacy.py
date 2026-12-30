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

# copies whose description is ours (the author's text in SECTIONS below)
OWN_DESC = {'PUSSR_annex_tannu_tuva'}

_COPY_ROWS = []
for _ours, _van in COPIES:
    _COPY_ROWS.append((_ours, f'${_van}$', f'${_van}$'))
    if _ours not in OWN_DESC:
        _COPY_ROWS.append((f'{_ours}_desc', f'${_van}_desc$', f'${_van}_desc$'))

_INTRO = ('$PUSSR_comintern_intro$\n', '$PUSSR_comintern_intro$\n')

# the tooltips of the window "Great Power Score"
SORT_RU = 'Щелчок: по убыванию, ещё раз: по возрастанию'
SORT_EN = 'Click: from the largest, again: from the smallest'
# the order of the lines: resources as the trade window shows them from left to right
SCORE_RESOURCES = (('oil', 'Нефть', 'Oil'), ('aluminium', 'Алюминий', 'Aluminium'), ('rubber', 'Каучук', 'Rubber'),
                   ('tungsten', 'Вольфрам', 'Tungsten'), ('steel', 'Сталь', 'Steel'), ('chromium', 'Хром', 'Chromium'),
                   ('coal', 'Уголь', 'Coal'))
SCORE_BUILDINGS = (('civ', 'Фабрики', 'Civilian factories'), ('mil', 'Военные заводы', 'Military factories'),
                   ('dock', 'Верфи', 'Dockyards'), ('reac', 'Ядерные реакторы', 'Nuclear reactors'))
SCORE_SHIPS = (('carrier', 'Авианосцы', 'Carriers'), ('battleship', 'Линкоры', 'Battleships'),
               ('battle_cruiser', 'Линейные крейсеры', 'Battlecruisers'),
               ('heavy_cruiser', 'Тяжёлые крейсеры', 'Heavy cruisers'), ('light_cruiser', 'Лёгкие крейсеры', 'Light cruisers'),
               ('destroyer', 'Эсминцы', 'Destroyers'), ('submarine', 'Подлодки', 'Submarines'),
               ('support', 'Корабли поддержки и ремонтные', 'Support and repair ships'))
SCORE_PLANES = (('large', 'Крупные самолёты', 'Large planes'), ('medium', 'Средние самолёты', 'Medium planes'),
                ('small', 'Малые самолёты', 'Small planes'), ('trans', 'Транспортные самолёты', 'Transport planes'))

# the list of the members in the tooltip of the rule of political power (PUSSR_ci_pp_list_effect)
PP_LIST = '[SOV.PUSSR_GetPpHead][SOV.PUSSR_GetPpMember1][SOV.PUSSR_GetPpMember2][SOV.PUSSR_GetPpMember3][SOV.PUSSR_GetPpMember4][SOV.PUSSR_GetPpMember5][SOV.PUSSR_GetPpMember6][SOV.PUSSR_GetPpMember7][SOV.PUSSR_GetPpMember8][SOV.PUSSR_GetPpMember9][SOV.PUSSR_GetPpMember10][SOV.PUSSR_GetPpRest]'

SECTIONS = [
    ('Diplomacy focuses', _COPY_ROWS + [
        ('PUSSR_annex_tannu_tuva_desc',
         'Братский тувинский народ доказал свою преданность делу социализма, и пришло время закрепить наш нерушимый '
         'союз на государственном уровне, приняв Танну-Туву в состав Советского Союза. Её жители станут полноправными '
         'гражданами СССР и получат широкий доступ к современной системе образования и здравоохранения, а масштабные '
         'союзные инвестиции уже запланированы для ускоренного промышленного и культурного развития региона.',
         'The brotherly Tuvan people have proved their devotion to the cause of socialism, and the time has come to '
         'seal our unbreakable union in law by receiving Tannu Tuva into the Soviet Union. Its people will become '
         'full citizens of the USSR with wide access to modern schools and medicine, and large Union investments are '
         'already planned to speed up the industry and culture of the region.'),
        ('PUSSR_civilian_attache_corps','Расширить корпус гражданских атташе', 'Expand the Corps of Civilian Attachés'),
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
         'To help our friends abroad, we must know what is really happening there. We will widen the intelligence '
         'network, train new operatives and learn to act quietly and cheaply.'),
        ('PUSSR_strategic_security', 'Ставка на стратегическую безопасность', 'Prioritize '
                                                                                                                'Strategic '
                                                                                                                'Security'),
        ('PUSSR_strategic_security_desc',
         'Границы Союза длинны, а соседи не всегда дружелюбны. Мы пересмотрим систему безопасности: где нужен '
         'договор, где — базы, а где — новая граница. Для этой работы нам нужны опытные дипломаты обеих школ.',
         'The borders of the Union are long, and its neighbors are not always friendly. We will revise our '
         'security system: where a treaty is needed, where bases, and where a new border. This work needs '
         'experienced diplomats of both schools.'),
        ('PUSSR_integrate_mongolia', 'Интеграция Монголии', 'Integrate Mongolia'),
        ('PUSSR_integrate_mongolia_desc',
         'Монгольская Народная Республика давно идёт рядом с нами. Мы предложим ей войти в советскую систему: '
         'общая оборона, общие планы и новые фабрики в степи.',
         "The Mongolian People's Republic has long walked beside us. We will offer it a place in the Soviet "
         'system: a common defense, common plans and new factories in the steppe.'),
        ('PUSSR_investments_for_bases', 'Инвестиции в обмен на базы', 'Investments in Exchange for Bases'),
        ('PUSSR_investments_for_bases_desc',
         'Иногда землю, важную для нашей безопасности, выгоднее купить, чем завоевать. Мы готовы платить '
         'фабриками и товарами — это дешевле, чем платить жизнями.',
         'Sometimes land that matters to our security is cheaper to buy than to conquer. We are ready '
         'to pay in factories and goods: that is cheaper than paying in lives.'),
        ('PUSSR_science_culture_grants', 'Гранты на науку и культуру', 'Grants for Science and Culture'),
        ('PUSSR_science_culture_grants_desc',
         'Лучший агитатор — учёный, которому мы помогли закончить работу, и художник, которого мы пригласили на '
         'выставку. Мы учредим международные гранты, и о советской стране заговорят те, кого слушают.',
         'The best agitator is a scientist we helped to finish his work and an artist we invited to an exhibition. '
         'We will establish international grants, and those whom people listen to will speak of the Soviet country.'),
        ('PUSSR_liberation_training', 'Обучение освободительных движений',
         'Training of Liberation Movements'),
        ('PUSSR_liberation_training_desc',
         'Угнетённые народы мира борются за свободу, но им не хватает организации и знаний. Мы откроем для их '
         'активистов курсы политической и организационной работы.',
         'The oppressed peoples of the world fight for their freedom, but they lack organization and knowledge. We '
         'will open courses in political and organizational work for their activists.'),
        ('PUSSR_liberation_supplies', 'Поставка ресурсов освободительным движениям',
         'Supply Liberation Movements'),
        ('PUSSR_liberation_supplies_desc',
         'Слова без оружия мало что значат перед карателями. Мы наладим тайные поставки движениям сопротивления, '
         'а заодно научимся закрывать такие же каналы против нас.',
         'Words without weapons mean little against punitive troops. We will set up secret supply lines to the '
         'resistance movements and learn to close the same channels when they are used against us.'),
        ('PUSSR_military_cooperation', 'Программа военного сотрудничества', 'Military '
                                                                                                           'Cooperation '
                                                                                                           'Program'),
        ('PUSSR_military_cooperation_desc',
         'Друзьям, которые нам доверяют, мы предложим защиту: советские базы, совместные учения и договоры. А '
         'правительствам, которые идут против воли своего народа, напомним, чья это страна.',
         'To friends who trust us we will offer protection: Soviet bases, joint exercises and treaties. And '
         'governments that go against the will of their people we will remind whose country it is.'),
        ('PUSSR_economic_integration', 'Программа экономической интеграции', 'Economic '
                                                                                                             'Integration '
                                                                                                             'Program'),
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
         'Standardized Integration Protocols'),
        ('PUSSR_integration_protocols_desc',
         'Каждая страна, которая хочет идти с нами дальше, должна знать, как это происходит: какие законы, какие '
         'обязательства и какие права. Мы запишем единые правила вступления в советскую систему.',
         'Every country that wants to go further with us must know how it is done: which laws, which duties and which '
         'rights. We will write down common rules for joining the Soviet system.'),
        ('PUSSR_internationalise_experience', 'Интернационализация советского опыта',
         'Internationalization of the Soviet Experience'),
        ('PUSSR_internationalise_experience_desc',
         'Наш опыт строительства нового общества принадлежит не только нам. Республики, идущие нашим путём, '
         'получат его целиком: от школы управленцев до общих институтов.',
         'Our experience of building a new society does not belong to us alone. The republics that follow our path '
         'will receive all of it: from a school for administrators to common institutions.'),
        ('PUSSR_political_struggle', 'Поддержка политической борьбы', 'Support for the Political Struggle'),
        ('PUSSR_political_struggle_desc',
         'Там, где коммунистов не пускают к власти честным путём, им нужна помощь. Наша разведка научится поддерживать '
         'их борьбу: протесты, подпольную печать и разоблачения.',
         'Where the communists are kept from power by unfair means, they need help. Our intelligence will learn to '
         'support their struggle: protests, an underground press and exposures.'),
        ('PUSSR_self_determination', 'Поддержка движений за самоопределение',
         'Support for Self-Determination Movements'),
        ('PUSSR_self_determination_desc',
         'Право народов на самоопределение мы провозгласили ещё в 1917 году. Пора помочь народам колоний и зависимых '
         'стран добиться его на деле.',
         'We proclaimed the right of nations to self-determination as early as 1917. It is time to help the peoples '
         'of colonies and dependent countries win it in practice.'),
        ('PUSSR_operation_representation', 'Коммунисты требуют представительства',
         'Communists Demand Representation'),
        ('PUSSR_operation_corruption', 'Кампания коррупционных разоблачений', 'Corruption Exposure Campaign'),
        ('PUSSR_operation_separatism', 'Поддержать движение за отделение', 'Support the Independence Movement'),
    ]),
    ('Intelligence operations', [
        ('PUSSR_operation_representation_desc',
         'Фашистские и буржуазные партии блокируют попытки коммунистов в стране [From.GetNameDef] легально победить на '
         'выборах, устраивают погромы в типографиях и сажают левых активистов. Наши агенты выйдут на связь с '
         'представителями местных партийных верхов и помогут им устроить протесты с требованиями демократизации '
         'правительства.',
         'Fascist and bourgeois parties keep the communists of [From.GetNameDef] from winning elections by legal means, '
         'smash their print shops and jail left-wing activists. Our agents will reach the local party leadership and '
         'help it raise protests that demand a more democratic government.'),
        ('PUSSR_phase_representation', 'Организация протестов', 'Organizing the Protests'),
        ('PUSSR_phase_representation_desc', 'Митинги, подпольная печать и фабричные собрания.',
         'Rallies, underground presses and factory meetings.'),
        ('PUSSR_phase_representation_outcome',
         'Наши агенты помогли организовать скоординированные митинги. На подпольных типографиях были напечатаны '
         'агит-материалы, а на еженедельных фабричных собраниях были подготовлены планы митингов и проведены репетиции '
         'речей. В назначенный день площади всех крупных городов страны [From.GetNameDef] были заполнены нашими '
         'сторонниками, чьи требования были удовлетворены.',
         'Our agents helped to organize coordinated rallies. Underground presses printed leaflets, and weekly factory '
         'meetings planned the marches and rehearsed the speeches. On the appointed day the squares of every large city '
         'of [From.GetNameDef] filled with our supporters, and their demands were met.'),
        ('PUSSR_operation_corruption_desc',
         'Правительство страны [From.GetNameDef] активно замалчивает вопиющие факты взяточничества, кумовства при '
         'назначении на должности и разворовывания государственных бюджетов. Наши агенты помогут донести до народа '
         'правду и тем самым приблизить приход коммунистического большинства к власти.',
         'The government of [From.GetNameDef] is hushing up flagrant bribery, nepotism in appointments and the plunder '
         'of state budgets. Our agents will help to bring the truth to the people and so bring a communist majority '
         'closer to power.'),
        ('PUSSR_phase_corruption', 'Публикация разоблачений', 'Publishing the Exposures'),
        ('PUSSR_phase_corruption_desc', 'Компромат, тайные типографии и радио.',
         'Compromising files, secret presses and the radio.'),
        ('PUSSR_phase_corruption_outcome',
         'Наши агенты вышли на местных журналистов и тайно передали им собранный компромат на местных чиновников. На '
         'тайных типографиях были отпечатаны журналистские материалы, которые агитаторы распространили среди работников '
         'фабрик и заводов. В столице удалось захватить радиовещание на несколько часов, за это время коммунистические '
         'журналисты успели рассказать народу много горькой правды.',
         'Our agents found local journalists and secretly handed them the files gathered on local officials. Secret '
         'presses printed their reports, and agitators spread them among the workers of mills and factories. In the '
         'capital the radio was seized for several hours, long enough for communist journalists to tell the people many '
         'bitter truths.'),
        ('PUSSR_operation_separatism_desc',
         'Слишком долго народ страны [From.GetNameDef] находился под гнётом колонизаторов страны '
         '[From.Overlord.GetNameDef]. Наши агенты помогут местным оппозиционным партиям устроить митинги и забастовки '
         'в пользу отделения. Одновременно мы поможем членам местных коммунистических партий подготовить программу '
         'реформ, которые они смогут быстро реализовать сразу после обретения независимости.',
         'For too long the people of [From.GetNameDef] have lived under the yoke of the colonizers of '
         '[From.Overlord.GetNameDef]. Our agents will help the local opposition parties to hold rallies and strikes for '
         'separation. At the same time we will help the local communists to prepare a program of reforms that they can '
         'carry out as soon as independence is won.'),
        ('PUSSR_phase_separatism', 'Забастовки за отделение', 'Strikes for Separation'),
        ('PUSSR_phase_separatism_desc', 'Митинги, забастовки и программа реформ.',
         'Rallies, strikes and a program of reforms.'),
        ('PUSSR_phase_separatism_outcome',
         'Забастовки по всей стране парализовали работу колониальной администрации государства '
         '[From.Overlord.GetNameDef]. Местные чиновники согласились на уступки, а коммунистическая партия обрела новых '
         'сторонников на волне энтузиазма.',
         'Strikes across the country paralyzed the colonial administration of [From.Overlord.GetNameDef]. The local '
         'officials agreed to concessions, and the communist party won new supporters on the wave of enthusiasm.'),
        ('PUSSR_ci_separatism_dynamic_modifier', 'Движение за отделение', 'Movement for Separation'),
        ('PUSSR_ci_separatism_score', 'Движение за отделение', 'Movement for Separation'),
        ('PUSSR_ci_separatism_tt',
         'Национальный дух §Y$PUSSR_ci_separatism_dynamic_modifier$§!: ежедневный прирост автономии §G+0,2§!',
         'National spirit §Y$PUSSR_ci_separatism_dynamic_modifier$§!: daily autonomy gain §G+0.2§!'),
    ]),
    ('Independence strikes', [
        ('PUSSR_ci_strike_name', '[THIS.PUSSR_GetStrikeName]', '[THIS.PUSSR_GetStrikeName]'),
        ('PUSSR_ci_strike_cost', '[THIS.PUSSR_GetStrikeCost]', '[THIS.PUSSR_GetStrikeCost]'),
        ('PUSSR_ci_strike_name_on', 'Поддержать забастовки за отделение', 'Support the Independence Strikes'),
        ('PUSSR_ci_strike_name_off', '§gПоддержать забастовки за отделение§!', '§gSupport the Independence Strikes§!'),
        ('PUSSR_ci_strike_price', '£pol_power §Y50§!', '£pol_power §Y50§!'),
        ('PUSSR_ci_strike_days', 'осталось [?THIS.PUSSR_ci_strike_left|0] дн.', '[?THIS.PUSSR_ci_strike_left|0] days left'),
        ('PUSSR_ci_tick_yes', '£trigger_yes', '£trigger_yes'),
        ('PUSSR_ci_tick_no', '£trigger_no', '£trigger_no'),
        ('PUSSR_ci_strike_tt',
         '§HПоддержать забастовки за отделение§!\n'
         'Стоимость: £pol_power §Y50§!, длится §Y30§! дней.\n'
         'По завершении страна поднимается на одну ступень самостоятельности, с последней — становится независимой.\n\n'
         '[THIS.PUSSR_GetStrikeTickFocus] Фокус §Y$PUSSR_self_determination$§!\n'
         '[THIS.PUSSR_GetStrikeTickSubject] Чужая зависимая страна\n'
         '[THIS.PUSSR_GetStrikeTickNear] До следующей ступени осталось не больше §Y10%§! очков '
         '(набрано [?THIS.PUSSR_ci_autonomy_pct|0]%)\n'
         '[THIS.PUSSR_GetStrikeTickPower] Политической власти не меньше §Y50§!',
         '§HSupport the Independence Strikes§!\n'
         'Cost: £pol_power §Y50§!, takes §Y30§! days.\n'
         'When they end, the country rises one level of autonomy; from the last one it becomes independent.\n\n'
         '[THIS.PUSSR_GetStrikeTickFocus] Focus §Y$PUSSR_self_determination$§!\n'
         '[THIS.PUSSR_GetStrikeTickSubject] A subject of another country\n'
         '[THIS.PUSSR_GetStrikeTickNear] Not more than §Y10%§! of the score to the next level is left '
         '(gathered [?THIS.PUSSR_ci_autonomy_pct|0]%)\n'
         '[THIS.PUSSR_GetStrikeTickPower] At least §Y50§! political power'),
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
        ('PUSSR_comintern_extra_tt', '[SOV.PUSSR_GetCominternExtraLines][SOV.PUSSR_GetCominternPpLine]',
         '[SOV.PUSSR_GetCominternExtraLines][SOV.PUSSR_GetCominternPpLine]'),
        ('PUSSR_comintern_line_pp', 'Политическая власть от участниц альянса: §G+[?SOV.PUSSR_ci_pp_got|2]§! в день\n',
         'Political power from the members of the alliance: §G+[?SOV.PUSSR_ci_pp_got|2]§! a day\n'),
        ('rule_group_PUSSR_political_power', 'Политическая власть', 'Political Power'),
        ('PUSSR_pp_rule_contribution', 'Пятая часть власти — лидеру', 'A Fifth of the Power to the Leader'),
        ('PUSSR_pp_rule_contribution_tt',
         'Каждая участница передаёт лидеру альянса §Y20%§! своего ежедневного прироста политической власти'
         + PP_LIST,
         'Every member gives the leader of the alliance §Y20%§! of its daily political power gain' + PP_LIST),
        ('PUSSR_ci_pp_head_on', '\nСейчас это §G+[?SOV.PUSSR_ci_pp_tenth|2]§! в день:',
         '\nNow it is §G+[?SOV.PUSSR_ci_pp_tenth|2]§! a day:'),
        ('PUSSR_ci_pp_head_off', '\nПри этом правиле было бы §G+[?SOV.PUSSR_ci_pp_tenth|2]§! в день:',
         '\nUnder this rule it would be §G+[?SOV.PUSSR_ci_pp_tenth|2]§! a day:'),
        ('PUSSR_ci_pp_row_rest',
         '\nЕщё стран: [?SOV.PUSSR_ci_pp_rest_n|0], вместе §G+[?SOV.PUSSR_ci_pp_rest_v|2]§!',
         '\nOther countries: [?SOV.PUSSR_ci_pp_rest_n|0], together §G+[?SOV.PUSSR_ci_pp_rest_v|2]§!'),
        ('PUSSR_ci_pp_share_modifier', 'Лидер альянса', 'Faction Leader'),
        ('PUSSR_pp_rule_own', 'Своя власть у каждой', 'Each Keeps Its Own'),
        ('PUSSR_pp_rule_own_tt', 'Каждая страна пользуется своей политической властью сама',
         'Every country uses its political power itself'),
    ] + [(f'PUSSR_ci_pp_row_{_i}', f'\n[?SOV.PUSSR_ci_pp_c{_i}.GetNameWithFlag]: §G+[?SOV.PUSSR_ci_pp_v{_i}|2]§!',
          f'\n[?SOV.PUSSR_ci_pp_c{_i}.GetNameWithFlag]: §G+[?SOV.PUSSR_ci_pp_v{_i}|2]§!') for _i in range(1, 11)] + [
        ('PUSSR_comintern_line_opinion', 'Коммунистические страны: мнение о нас §G+25§!\n',
         'Communist countries: opinion of us §G+25§!\n'),
        ('PUSSR_comintern_line_opinion_puppets',
         'Коммунистические страны: мнение о нас §G+25§!\nСтоимость марионеток на мирной конференции: §G-15%§!\n',
         'Communist countries: opinion of us §G+25§!\nPuppet cost in peace conferences: §G-15%§!\n'),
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
        ('PUSSR_ci_supplies_tt', _INTRO[0] + '$MODIFIER_INTELLIGENCE_AGENCY_DEFENSE$: §G+1§!',
         _INTRO[1] + '$MODIFIER_INTELLIGENCE_AGENCY_DEFENSE$: §G+1§!'),
        ('PUSSR_ci_cooperation_tt', _INTRO[0] + '$MODIFIER_PROPAGANDA_MISSION_FACTOR$: §G+25%§!',
         _INTRO[1] + '$MODIFIER_PROPAGANDA_MISSION_FACTOR$: §G+25%§!'),
        ('PUSSR_ci_volunteers_tt',
         _INTRO[0] + '$MODIFIER_SEND_VOLUNTEER_FACTOR$: §G+50%§!\n'
         'Уровень напряжённости для отправки добровольцев: §G-100%§!',
         _INTRO[1] + '$MODIFIER_SEND_VOLUNTEER_FACTOR$: §G+50%§!\n'
         'World tension required to send volunteers: §G-100%§!'),
        ('PUSSR_ci_struggle_tt', _INTRO[0] + '$MODIFIER_INTELLIGENCE_OPERATION_SPEED$: §G+25%§!',
         _INTRO[1] + '$MODIFIER_INTELLIGENCE_OPERATION_SPEED$: §G+25%§!'),
        ('PUSSR_ci_determination_tt', _INTRO[0] + '$MODIFIER_OWN_OPERATIVE_DETECTION_CHANCE_FACTOR$: §G-20%§!',
         _INTRO[1] + '$MODIFIER_OWN_OPERATIVE_DETECTION_CHANCE_FACTOR$: §G-20%§!'),
        ('PUSSR_ci_struggle_ops_tt',
         'Открывает разведывательные операции §Y$PUSSR_operation_representation$§! и §Y$PUSSR_operation_corruption$§!',
         'Unlocks the intelligence operations §Y$PUSSR_operation_representation$§! and '
         '§Y$PUSSR_operation_corruption$§!'),
        ('PUSSR_ci_determination_ops_tt',
         'Открывает разведывательную операцию §Y$PUSSR_operation_separatism$§!',
         'Unlocks the intelligence operation §Y$PUSSR_operation_separatism$§!'),
        ('PUSSR_ci_operations_dlc_tt', 'Разведывательные операции доступны только с дополнением §YLa Résistance§!',
         'Intelligence operations need the §YLa Résistance§! expansion'),
        ('PUSSR_ci_strikes_unlocked_tt', 'Открывает решение §YПоддержать забастовки за отделение§!',
         'Unlocks the decision §YSupport the Independence Strikes§!'),
        ('PUSSR_ci_experience_tt',
         _INTRO[0] + 'Ежедневный прирост автономии субъектов: §G-0,50§!\n'
         '$MODIFIER_ANNEX_SUBJECT_COST_FACTOR$: §G-50%§!\nСтоимость марионеток на мирной конференции: §G-15%§!',
         '$PUSSR_comintern_intro$\nDaily subject autonomy gain: §G-0.50§!\n$MODIFIER_ANNEX_SUBJECT_COST_FACTOR$: '
         '§G-50%§!\nPuppet cost in peace conferences: §G-15%§!'),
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
         'The peoples who live in the Union must become its full citizens, not its subjects. We will open the '
         'doors of Soviet schools, factories and organs of power to them, and every land that has accepted the '
         'Soviet way of life will join the one family of peoples.'),
        ('PUSSR_ci_family_tt',
         _INTRO[0] + '$MODIFIER_COMPLIANCE_GAIN_ADD$: §G+0,01§!\n$PUSSR_ci_family_subjects$\n$PUSSR_ci_family_actions$',
         _INTRO[1] + '$MODIFIER_COMPLIANCE_GAIN_ADD$: §G+0.01§!\n$PUSSR_ci_family_subjects$\n$PUSSR_ci_family_actions$'),
        ('PUSSR_ci_family_actions',
         'Открывает в дипломатии с нашими субъектами §Y«$PUSSR_ci_tr_give_button$»§! и '
         '§Y«$PUSSR_ci_tr_take_button$»§!',
         'Unlocks §Y"$PUSSR_ci_tr_give_button$"§! and §Y"$PUSSR_ci_tr_take_button$"§! in the diplomacy with our '
         'subjects'),
        ('PUSSR_ci_family_subjects',
         'Субъекты в §YСЭВ§! передают нам ещё §G+25%§! людских ресурсов и §G50%§! верфей',
         'Subjects in §YCOMECON§! give us §G+25%§! more of their manpower and §G50%§! of their dockyards'),
        ('PUSSR_comecon_subject_line', '[SOV.PUSSR_GetComeconSubjectLines]', '[SOV.PUSSR_GetComeconSubjectLines]'),
        ('PUSSR_comecon_subject_line_on',
         'Людские ресурсы для СССР: §G+25%§!\nВерфи для СССР: §G50%§!\n',
         'Manpower for the Soviet Union: §G+25%§!\nDockyards for the Soviet Union: §G50%§!\n'),
        ('PUSSR_integration_category', 'Интернациональная интеграция', 'International Integration'),
        ('PUSSR_integration_category_desc',
         'Народ, все регионы которого вошли в состав Союза и признали советскую власть (подчинение не ниже §Y80%§!), '
         'может стать частью единой семьи народов: его регионы станут национальными для СССР. Цена — §Y5§! '
         'политической власти и §Y7§! дней за каждый такой регион.',
         'A people whose every state has joined the Union and accepted Soviet power (compliance §Y80%§! or more) '
         'may join the one family of peoples: its states become cores of the USSR. It costs §Y5§! political power '
         'and §Y7§! days for each such state.'),
        ('PUSSR_ci_integrate_nation', 'Интеграция народа: [FROM.GetName]', 'Integration of the People: [FROM.GetName]'),
        ('PUSSR_ci_integrate_nation_desc',
         'Все регионы народа §Y[FROM.GetNameRuGen]§! уже полностью интегрировались в жизнь СССР. Пора '
         'признать их полноправной частью единой семьи народов.',
         'Every region of the §Y[FROM.GetAdjective]§! people is now fully woven into the life of the '
         'USSR. It is time to make them a full part of the one family of peoples.'),
        ('PUSSR_ci_integrate_nation_tt',
         'Регионы, где живёт народ §Y[FROM.GetNameRuGen]§!, станут национальными для СССР.',
         'The states where the people of §Y[FROM.GetNameDef]§! live become cores of the USSR.'),
    ]),
    ('Diplomacy unlocks', [
        ('PUSSR_ci_security_unlocked_tt',
         'Открывает во вкладке решений §Y$SOV_the_comintern$§! слот §Y«Укрепление безопасности»§! и решение '
         '§Y«Ревизия системы безопасности»§!',
         'Unlocks the §Y"Strengthening Security"§! slot and the §Y"Security Review"§! decision in the decision tab '
         '§Y$SOV_the_comintern$§!'),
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
         'Unlocks the decision §Y"Invite to the COMECON"§!'),
        ('PUSSR_ci_integration_unlocked_tt', 'Открывает решение §Y«Приглашение к интеграции»§!',
         'Unlocks the decision §Y"Invitation to Integration"§!'),
        ('PUSSR_ci_sovietise_unlocked_tt', 'Открывает решение §Y«Советизировать экономику»§!',
         'Unlocks the decision §Y"Sovietize the Economy"§!'),
        ('PUSSR_ci_fleet_unlocked_tt', 'Открывает решение §Y«Забрать управление флотом»§!',
         'Unlocks the decision §Y"Take Control of the Fleet"§!'),
        ('PUSSR_ci_subjects_unlocked_tt', 'Открывает решение §Y«Перехватить лидерство субъектов»§!',
         'Unlocks the decision §Y"Take Over the Subjects"§!'),
    ]),
    ('Comintern tab', [
        ('PUSSR_comintern_category', '$SOV_the_comintern$', '$SOV_the_comintern$'),
        ('PUSSR_comintern_category_desc',
         'Цель коммунистических партий всего мира — устроить Мировую Революцию пролетариата. Но выбор средств на пути '
         'к Революции не менее важен, чем конечная цель. Чем меньше крови прольётся и чем меньше выстрелов прогремит, '
         'тем лучше будет общество, которое мы строим. Мы будем действовать всеми доступными методами, но в первую '
         'очередь — будем стремиться мирно распространять наше влияние.',
         'The goal of the Communist Parties of the whole world is to bring about the World Revolution of the '
         'proletariat. But the choice of means on the way to the Revolution is no less important than the final '
         'goal. The less blood is shed and the fewer shots are fired, the better the society we build. We shall '
         'use every available method, but above all we shall strive to spread our influence peacefully.'),
        # the window of the slots by the slide 22 (the author, 9 December): the rows, the numbers, the question
        ('PUSSR_ci_slot_o1', 'Открытое влияние 1', 'Open Influence 1'),
        ('PUSSR_ci_slot_o2', 'Открытое влияние 2', 'Open Influence 2'),
        ('PUSSR_ci_slot_o3', 'Открытое влияние 3', 'Open Influence 3'),
        ('PUSSR_ci_slot_c1', 'Тайное влияние 1', 'Covert Influence 1'),
        ('PUSSR_ci_slot_c2', 'Тайное влияние 2', 'Covert Influence 2'),
        ('PUSSR_ci_slot_s1', 'Укрепление безопасности', 'Strengthening Security'),
        ('PUSSR_ci_select_tt',
         'Щёлкните по строке, чтобы под окном остались действия для этой страны\nЩелчок по флагу — сменить цель влияния',
         "Click a row to show only this country's actions below the window\nClick the flag to change the target of "
         'influence'),
        ('PUSSR_ci_stat_opinion', 'Мнение страны о нас:\n§Y[?THIS.opinion@SOV|+0]§!',
         'Opinion of us:\n§Y[?THIS.opinion@SOV|+0]§!'),
        ('PUSSR_ci_stat_power', 'Наша мощь против их:\n§Y[?THIS.PUSSR_ci_power|0]%§!',
         'Our power against theirs:\n§Y[?THIS.PUSSR_ci_power|0]%§!'),
        ('PUSSR_ci_stat_resistance', 'Цель сопротивления:\n§Y[?THIS.PUSSR_ci_res_target|0]%§!',
         'Resistance Target:\n§Y[?THIS.PUSSR_ci_res_target|0]%§!'),
        ('PUSSR_ci_stat_claims', 'Число претензий:\n§Y[?THIS.PUSSR_ci_claims|0]§!',
         'Number of claims:\n§Y[?THIS.PUSSR_ci_claims|0]§!'),
        # the row of the slot of the revision of security has three numbers, so its labels are shorter (9 December)
        ('PUSSR_ci_stat_opinion_s', 'Мнение о нас:\n§Y[?THIS.opinion@SOV|+0]§!',
         'Opinion of us:\n§Y[?THIS.opinion@SOV|+0]§!'),
        ('PUSSR_ci_stat_power_s', 'Мощь против их:\n§Y[?THIS.PUSSR_ci_power|0]%§!',
         'Power vs theirs:\n§Y[?THIS.PUSSR_ci_power|0]%§!'),
        ('PUSSR_ci_stat_claims_s', 'Претензий:\n§Y[?THIS.PUSSR_ci_claims|0]§!',
         'Claims:\n§Y[?THIS.PUSSR_ci_claims|0]§!'),
        # the small slots of peoples under a covert slot (the author, slide 22): the choice on the map, compliance and
        # resistance of the people (p. 8-8)
        ('PUSSR_ci_pick_nation_button', 'Выбрать народ', 'Choose a People'),
        ('PUSSR_ci_pick_nation_tt',
         'Показать на карте регионы, по которым можно выбрать народ: для каждого народа — его самый населённый регион в этой стране. '
         'Действия пойдут на все регионы народа в стране. Бесплатно.',
         'Show on the map the states for choosing a people: for each people, its most populous state '
         "in this country. Actions apply to all of that people's states in the country. Free."),
        ('PUSSR_ci_nation_wait', 'Народы появятся на карте через сутки', 'The '
                                                                                                        'peoples '
                                                                                                        'will '
                                                                                                        'appear on '
                                                                                                        'the map '
                                                                                                        'in a day'),
        ('PUSSR_ci_picking_nation_hint', 'Щёлкните на карте по значку нужного народа.',
         'On the map, click the icon of the people you want.'),
        ('PUSSR_ci_nation_flag_tt', '§Y[THIS.GetName]§!\nЩёлкните, чтобы сменить цель поддержки',
         '§Y[THIS.GetName]§!\nClick to change the target of support'),
        ('PUSSR_ci_stat_compliance', 'Подчинение: §Y[?THIS.PUSSR_ci_nat_comp|0]%§!',
         'Compliance: §Y[?THIS.PUSSR_ci_nat_comp|0]%§!'),
        ('PUSSR_ci_stat_people_resistance', 'Сопротивление: §Y[?THIS.PUSSR_ci_nat_res|0]%§!',
         'Resistance: §Y[?THIS.PUSSR_ci_nat_res|0]%§!'),
        # the repeat of the decisions (a variable of the target, not a counter of the copy)
        # 13 December, 8-1: 7 days, and the days left (PUSSR_ci_left_support, the same form as PUSSR_ci_wait_*_tt)
        ('PUSSR_ci_support_cd_tt',
         'С конца прошлой поддержки в стране прошло не меньше §Y7§! дней (осталось: §Y[?FROM.PUSSR_ci_left_support|0]§!)',
         'At least §Y7§! days have passed since the last support in this country ended (left: '
         '§Y[?FROM.PUSSR_ci_left_support|0]§!)'),
        ('PUSSR_ci_weapons_cd_tt', 'С конца прошлой поставки оружия этому народу прошло не меньше §Y14§! дней',
         'At least §Y14§! days have passed since the end of the last delivery of weapons to this people'),
        ('PUSSR_ci_confirm_title_influence', 'Сменить цель влияния', 'Change the target of influence'),
        ('PUSSR_ci_confirm_title_support', 'Сменить цель поддержки', 'Change the target of support'),
        ('PUSSR_ci_confirm_text_influence',
         'Вы уверены, что хотите прекратить операции в стране §Y[?PUSSR_ci_confirm.GetNameDef]§!?',
         'Are you sure you want to stop the operations in §Y[?PUSSR_ci_confirm.GetNameDef]§!?'),
        ('PUSSR_ci_confirm_text_support',
         'Вы уверены, что хотите прекратить поддержку: §Y[?PUSSR_ci_confirm.GetNameDef]§!?',
         'Are you sure you want to stop supporting §Y[?PUSSR_ci_confirm.GetNameDef]§!?'),
        ('PUSSR_ci_cancel_button', 'Отменить выбор', 'Cancel Selection'),
        ('PUSSR_ci_pick_open_tt',
         'Показать на карте страны, которые можно взять в слот открытого влияния (§Y25§! политической власти)',
         'Show on the map the countries that can be placed in an Open Influence slot (§Y25§! political power)'),
        ('PUSSR_ci_pick_covert_tt',
         'Показать на карте страны, которые можно взять в слот тайного влияния (§Y25§! политической власти)',
         'Show on the map the countries that can be placed in a Covert Influence slot (§Y25§! political power)'),
        ('PUSSR_ci_pick_security_tt',
         'Показать на карте наших соседей, соседей наших союзников и марионеток и страны, до которых можно добраться морем (§Y25§! политической власти)',
         'Show on the map our neighbors, the neighbors of our allies and subjects, and the countries that can be reached by sea (§Y25§! political power)'),
        ('PUSSR_ci_picking_hint',
         'Щёлкните на карте по значку на столице нужной страны.',
         'On the map, click the icon on the capital of the country you want.'),
        ('PUSSR_ci_flag_tt', '§Y[THIS.GetName]§!\nЩёлкните, чтобы убрать страну из слота',
         '§Y[THIS.GetName]§!\nClick to remove the country from the slot'),
        ('PUSSR_ci_yes_button', 'Да', 'Yes'),
        ('PUSSR_ci_no_button', 'Нет', 'No'),
        ('PUSSR_ci_pick_open', 'Взять в открытое влияние: [FROM.Owner.GetName]',
         'Assign to Open Influence: [FROM.Owner.GetName]'),
        ('PUSSR_ci_pick_covert', 'Взять в тайное влияние: [FROM.Owner.GetName]',
         'Assign to Covert Influence: [FROM.Owner.GetName]'),
        ('PUSSR_ci_pick_security', 'Взять в ревизию безопасности: [FROM.Owner.GetName]',
         'Assign to Security Review: [FROM.Owner.GetName]'),
        ('PUSSR_ci_pick_open_desc', 'Страна §Y[FROM.Owner.GetNameDef]§! встанет в слот открытого влияния.',
         '§Y[FROM.Owner.GetNameDef]§! will take an Open Influence slot.'),
        ('PUSSR_ci_pick_covert_desc', 'Страна §Y[FROM.Owner.GetNameDef]§! встанет в слот тайного влияния.',
         '§Y[FROM.Owner.GetNameDef]§! will take a Covert Influence slot.'),
        ('PUSSR_ci_pick_security_desc',
         'Страна §Y[FROM.Owner.GetNameDef]§! встанет в слот укрепления безопасности.',
         '§Y[FROM.Owner.GetNameDef]§! will take the Strengthening Security slot.'),
        # the tooltips of the icons of the peoples on the map (the author, 18.12.2026)
        ('PUSSR_ci_rm_sup_tt', 'Сопротивление поднято', 'The resistance has been raised'),
        # the choice of a people: the name and the description of every copy refer to these two
        ('PUSSR_ci_pick_nation', 'Выбрать народ', 'Choose a People'),
        ('PUSSR_ci_pick_nation_desc', 'Народ этого региона встанет в слот поддержки.',
         'The people of this state will take the support slot.'),
        # the words of the copies (the icons of the peoples)
        ('PUSSR_ci_rm_operation', 'Наша операция', 'Our Operation'),
        ('PUSSR_ci_rm_operation_desc', 'Обведены регионы, на которые действует наша тайная операция.',
         'The outlined states are those our covert operation acts on.'),
        ('PUSSR_ci_rm_deliveries', 'Поставок оружия', 'Deliveries of weapons'),
        ('PUSSR_ci_rm_res_avg', 'Сопротивление (в среднем)', 'Resistance (average)'),
        ('PUSSR_ci_rm_res_target', 'цель сопротивления', 'resistance target'),
        ('PUSSR_ci_rm_sent', 'Отправлено', 'Sent'),
        ('PUSSR_ci_rm_w_inf', 'винтовки', 'rifles'),
        ('PUSSR_ci_rm_w_sup', 'дополнительное оснащение', 'support equipment'),
        ('PUSSR_ci_rm_w_art', 'артиллерия', 'artillery'),
        ('PUSSR_ci_rm_w_mot', 'грузовики', 'trucks'),
        ('PUSSR_ci_rm_w_trn', 'поезда', 'trains'),
        ('PUSSR_ci_rm_run_support_tt', 'Идёт подготовка: поддержка национального сопротивления',
         'Being prepared: support for the national resistance'),
        ('PUSSR_ci_rm_run_arms_tt', 'Идёт подготовка: поставка оружия', 'Being prepared: a delivery of weapons'),
        ('PUSSR_ci_rm_arms_waiting_tt', 'Оружие ждёт восстания', 'The weapons are waiting for the uprising'),
        ('PUSSR_ci_rm_calm_tt', 'Сопротивление вернулось к норме', 'The resistance is back to normal'),
        # the line of the running revision in the list of decisions
        # the name of the state stays in the nominative
        ('PUSSR_ci_revision_mission', 'Идёт ревизия: [?SOV.PUSSR_ci_revision_state.GetName]',
         'Security Review under way: [?SOV.PUSSR_ci_revision_state.GetName]'),
        ('PUSSR_ci_revision_mission_desc',
         'По окончании регион получит претензию СССР. Новую ревизию можно начать, когда эта закончится.',
         'When it is over, the Soviet Union gets a claim on the state. A new review can be started once this one ends.'),
        ('PUSSR_ci_country_name', '[THIS.GetName]', '[THIS.GetName]'),
        ('PUSSR_ci_support_influence', 'Поддержка советского влияния', 'Support Soviet Influence'),
        ('PUSSR_ci_support_influence_desc',
         'Мы выделим средства на научные исследования, социалистические выставки и лекции в стране '
         '§Y[FROM.GetNameDef]§!, и привлекательность коммунизма вырастет среди населения.',
         'We will fund scientific research, socialist exhibitions and lectures in '
         '§Y[FROM.GetNameDef]§!, and the appeal of communism among its people will grow.'),
        # the line of the decision 'Support Soviet Influence' next to its political power (the author, 22 December);
        # both numbers, because the game does not fill [..] there (the author, 29 December)
        ('PUSSR_ci_support_line_tt',
         ' $communism_drift$: §G+0,15§! (с базами или в альянсе §G+0,3§!)',
         ' $communism_drift$: §G+0.15§! (§G+0.3§! with bases or in our faction)'),
        # the clocks of the decisions, with the days left (8-7)
        ('PUSSR_ci_wait_red_tt',
         'Страна коммунистическая не меньше §Y60§! дней (осталось: §Y[?FROM.PUSSR_ci_left_red|0]§!)',
         'The country has been communist for at least §Y60§! days (left: §Y[?FROM.PUSSR_ci_left_red|0]§!)'),
        ('PUSSR_ci_wait_ally_tt',
         'Страна в нашем альянсе не меньше §Y60§! дней (осталось: §Y[?FROM.PUSSR_ci_left_ally|0]§!)',
         'The country has been in our faction for at least §Y60§! days (left: §Y[?FROM.PUSSR_ci_left_ally|0]§!)'),
        ('PUSSR_ci_wait_comecon_tt',
         'Страна в СЭВ не меньше §Y60§! дней (осталось: §Y[?FROM.PUSSR_ci_left_comecon|0]§!)',
         'The country has been in the COMECON for at least §Y60§! days (left: §Y[?FROM.PUSSR_ci_left_comecon|0]§!)'),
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
        ('PUSSR_ci_cc_c1',
         '[?SOV.PUSSR_ci_c1^0.GetNameRuPrep]',
         '[?SOV.PUSSR_ci_c1^0.GetNameDef]'),
        ('PUSSR_ci_cc_c2',
         '[?SOV.PUSSR_ci_c2^0.GetNameRuPrep]',
         '[?SOV.PUSSR_ci_c2^0.GetNameDef]'),
        ('PUSSR_ci_cc_none',
         'стране тайного влияния',
         'the country under covert influence'),
    ]),
    ('Open influence', [
        ('PUSSR_ci_military_bases', 'Разместить военные базы', 'Place Military Bases'),
        ('PUSSR_ci_military_bases_desc',
         'Через 14 дней §Y[FROM.GetNameDef]§! получит предложение разместить у себя советские базы: '
         'проход войск, авиации и флота и пакт о ненападении. Шанс согласия зависит от соотношения '
         'мощи двух сторон: нашей и её, вместе с союзниками и марионетками.',
         'In 14 days §Y[FROM.GetNameDef]§! will be asked to host Soviet bases: passage for our troops, aircraft '
         'and ships, and a non-aggression pact. The chance it agrees depends on the balance of power between the '
         'two sides, ours and its own, each with its allies and subjects.'),
        ('PUSSR_ci_press_government', 'Надавить на правительство', 'Pressure the Government'),
        ('PUSSR_ci_press_government_desc',
         'Через 14 дней в стране §Y[FROM.GetNameDef]§! пройдёт народный референдум о смене '
         'правительства.',
         'In 14 days a national referendum on changing the government will be held in '
         '§Y[FROM.GetNameDef]§!.'),
        ('PUSSR_ci_invite_comintern', 'Пригласить в Коминтерн', 'Invite to the Comintern'),
        ('PUSSR_ci_invite_comintern_desc',
         'Через 14 дней §Y[FROM.GetNameDef]§! получит приглашение в наш альянс. Шанс согласия зависит '
         'от её мнения о нас.',
         'In 14 days §Y[FROM.GetNameDef]§! will receive an invitation to join our alliance. The chance it accepts '
         'depends on its opinion of us.'),
        ('PUSSR_ci_invite_comecon', 'Пригласить в СЭВ', 'Invite to the COMECON'),
        ('PUSSR_ci_invite_comecon_desc',
         'Мы начинаем переговоры с §Y[FROM.GetNameRuInst]§! о вступлении в Совет экономической '
         'взаимопомощи.',
         'We are opening negotiations with §Y[FROM.GetNameDef]§! on its accession to the Council for '
         'Mutual Economic Assistance.'),
        ('PUSSR_ci_invite_integration', 'Приглашение к интеграции', 'Invitation to Integration'),
        ('PUSSR_ci_invite_integration_desc',
         'Мы начинаем переговоры с §Y[FROM.GetNameRuInst]§! о вступлении в СССР, пока на правах '
         'ассоциированного члена.',
         'We are opening negotiations with §Y[FROM.GetNameDef]§! on its entry into the USSR, for now '
         'as an associate member.'),
        ('PUSSR_ci_sovietise_economy', 'Советизировать экономику', 'Sovietize the Economy'),
        ('PUSSR_ci_sovietise_economy_desc',
         'Мы гармонизируем экономические законы §Y[FROM.GetNameRuGen]§! с общесоюзными.',
         'We will harmonize the economic laws of §Y[FROM.GetNameDef]§! with those of the Union.'),
        ('PUSSR_ci_take_subjects', 'Перехватить лидерство субъектов', 'Take Over the Subjects'),
        ('PUSSR_ci_take_subjects_desc',
         'Через 14 дней субъекты §Y[FROM.GetNameRuGen]§! перейдут под наше начало.',
         'In 14 days the subjects of §Y[FROM.GetNameDef]§! will answer to us.'),
        ('PUSSR_ci_take_subjects_tt',
         'Все субъекты §Y[FROM.GetNameRuGen]§! становятся марионетками СССР\nК власти в них приходят коммунисты, их '
         'поддержка — не меньше §Y40%§!',
         'All subjects of §Y[FROM.GetNameDef]§! become puppets of the USSR\nThe communists come to power there, with '
         'at least §Y40%§! support'),
        ('PUSSR_ci_take_fleet', 'Забрать управление флотом', 'Take Control of the Fleet'),
        ('PUSSR_ci_take_fleet_desc',
         'Через 14 дней флот §Y[FROM.GetNameRuGen]§! перейдёт под наше командование.',
         'In 14 days the fleet of §Y[FROM.GetNameDef]§! will pass under our command.'),
        ('PUSSR_ci_take_fleet_tt', 'СССР получает от страны §Y[FROM.GetName]§!:',
         'The USSR receives from §Y[FROM.GetNameDef]§!:'),
        ('PUSSR_ci_fleet_destroyer_tt', '$destroyer$: §Y[?FROM.num_ships_with_type@destroyer|0]§!',
         '$destroyer$: §Y[?FROM.num_ships_with_type@destroyer|0]§!'),
        ('PUSSR_ci_fleet_light_cruiser_tt', '$light_cruiser$: §Y[?FROM.num_ships_with_type@light_cruiser|0]§!',
         '$light_cruiser$: §Y[?FROM.num_ships_with_type@light_cruiser|0]§!'),
        ('PUSSR_ci_fleet_heavy_cruiser_tt', '$heavy_cruiser$: §Y[?FROM.num_ships_with_type@heavy_cruiser|0]§!',
         '$heavy_cruiser$: §Y[?FROM.num_ships_with_type@heavy_cruiser|0]§!'),
        ('PUSSR_ci_fleet_battle_cruiser_tt', '$battle_cruiser$: §Y[?FROM.num_ships_with_type@battle_cruiser|0]§!',
         '$battle_cruiser$: §Y[?FROM.num_ships_with_type@battle_cruiser|0]§!'),
        ('PUSSR_ci_fleet_battleship_tt', '$battleship$: §Y[?FROM.num_ships_with_type@battleship|0]§!',
         '$battleship$: §Y[?FROM.num_ships_with_type@battleship|0]§!'),
        ('PUSSR_ci_fleet_carrier_tt', '$carrier$: §Y[?FROM.num_ships_with_type@carrier|0]§!',
         '$carrier$: §Y[?FROM.num_ships_with_type@carrier|0]§!'),
        ('PUSSR_ci_fleet_submarine_tt', '$submarine$: §Y[?FROM.num_ships_with_type@submarine|0]§!',
         '$submarine$: §Y[?FROM.num_ships_with_type@submarine|0]§!'),
        ('PUSSR_ci_fleet_support_ship_tt', '$support_ship$: §Y[?FROM.num_ships_with_type@support_ship|0]§!',
         '$support_ship$: §Y[?FROM.num_ships_with_type@support_ship|0]§!'),
        ('PUSSR_ci_fleet_repair_ship_tt', '$repair_ship$: §Y[?FROM.num_ships_with_type@repair_ship|0]§!',
         '$repair_ship$: §Y[?FROM.num_ships_with_type@repair_ship|0]§!'),
        ('PUSSR_ci_fleet_convoys_tt', '§Y35%§! свободных конвоев', '§Y35%§! of the free convoys'),
        ('PUSSR_soviet_thaw', '$soviet_thaw$', '$soviet_thaw$'),  # the trait of Gomulka (the author, 23 December)
        # the anti-Stalinists abroad (the author, 24 December): the name of the vanilla trait, and "Likes the USSR"
        ('PUSSR_anti_stalinist_marxist', '$anti_stalinist_marxist$', '$anti_stalinist_marxist$'),
        ('PUSSR_likes_soviet', 'Любит СССР', 'Likes the USSR'),
        ('PUSSR_comecon_dynamic_modifier', 'СЭВ', 'COMECON'),
        ('PUSSR_comecon_subject_dynamic_modifier', 'СЭВ', 'COMECON'),
        ('PUSSR_comecon_sov_dynamic_modifier', 'СЭВ', 'COMECON'),
        ('PUSSR_ci_comecon_sov_tt',
         'Модификатор §YСЭВ§! за новую участницу:\nФабрики, производящие товары народного потребления: §G-1%§!\n'
         '$MODIFIER_MIN_EXPORT_FACTOR$: §G-1%§! (в сумме не ниже 10%)',
         '§YCOMECON§! modifier for the new member:\nConsumer Goods Factories: §G-1%§!\n'
         '$MODIFIER_MIN_EXPORT_FACTOR$: §G-1%§! (not below 10% in total)'),
        ('PUSSR_ci_comecon_joined_tt',
         'Получаем модификатор §YСЭВ§!:\nФабрики, производящие товары народного потребления: §G-15%§!\n'
         'Эффективность увеличения ресурсов: §G+1%§! за каждого члена СЭВ',
         'We gain the §YCOMECON§! modifier:\nConsumer Goods Factories: §G-15%§!\n'
         'Resource Gain Efficiency: §G+1%§! for every COMECON member'),
        ('pussr.810.t', 'Советские базы', 'Soviet Bases'),
        ('pussr.810.d',
         'Москва предлагает разместить в нашей стране советские военные базы: проход войск, авиации и флота и пакт '
         'о ненападении. Советский Союз силён, и отказ может дорого нам обойтись.',
         'Moscow offers to station Soviet military bases in our country: passage for troops, aircraft and ships, '
         'and a non-aggression pact. The Soviet Union is strong, and a refusal may cost us dearly.'),
        ('pussr.810.a', 'Согласиться', 'Agree'),
        ('pussr.810.b', 'Отказать', 'Refuse'),
        ('pussr.811.t',
         'Советские военные базы',
         'Soviet Military Bases'),
        ('pussr.811.d',
         'Из нашего посольства в стране [FROM.GetNameDef] поступили хорошие известия. После '
         'продолжительных переговоров местное правительство согласилось на размещение советских '
         'военных баз на своей территории и заключение пакта о ненападении с СССР.\n\nНовый договор '
         'послужит надёжной гарантией безопасности для обеих стран. Новости о прибытии советских '
         'войск появятся в газетах только утром, но первые дивизии уже обустраивают временные места '
         'расположения в окрестностях [FROM.Capital.GetName], а военный транспорт доставил из '
         'Москвы штабных офицеров, которые принимают командование местными воинскими частями. Местные '
         'коммунисты поделились списками саботажников и вредителей, которые устраивали облавы и '
         'погромы в рабочих кварталах. Теперь в [FROM.GetNameRuPrep] воцарятся долгожданные мир и '
         'порядок.',
         'Good news has reached us from our embassy in [FROM.GetNameDef]. After lengthy '
         'negotiations, the local government has agreed to the stationing of Soviet military bases on '
         'its territory and to a non-aggression pact with the USSR.\n\nThe new treaty will serve as a '
         'firm guarantee of security for both countries. The newspapers will not report the arrival '
         'of Soviet troops until morning, but the first divisions are already settling into temporary '
         'quarters on the outskirts of [FROM.Capital.GetName], and a military transport has flown '
         'in staff officers from Moscow, who are taking command of the local units. The local '
         'communists have shared their lists of saboteurs and wreckers - the very people who staged '
         "raids and pogroms in the workers' districts. Long-awaited peace and order will now reign in "
         '[FROM.GetNameDef].'),
        ('pussr.811.a',
         'Всё ради безопасности наших народов!',
         'Everything for the security of our peoples!'),
        ('pussr.812.t',
         'Переговоры о военных базах провалились',
         'The Talks on Military Bases Have Collapsed'),
        ('pussr.812.d',
         'Несмотря на все усилия наших дипломатов, правительство страны [FROM.GetNameDef] '
         'отвергло предложение о размещении советских военных баз на своей территории. По их мнению, '
         'присутствие Красной армии может поставить под угрозу суверенитет страны.\n\nНесмотря на '
         'заверения министра иностранных дел в намерениях дружбы и сотрудничества, наш посол заметил, '
         'что [FROM.GetNameDef] ведёт тайные переговоры с атташе из капиталистических и '
         'фашистских стран. Нам придётся усилить бдительность и подготовиться на случай возможного '
         'удара в спину.',
         'Despite every effort of our diplomats, the government of [FROM.GetNameDef] has rejected '
         'the proposal to host Soviet military bases on its territory. In its view, the presence of '
         'the Red Army could threaten the sovereignty of the country.\n\nThe foreign minister assured '
         'us of his friendship and goodwill, yet our ambassador has noticed that '
         '[FROM.GetNameDef] is holding secret talks with attachés from the capitalist and fascist '
         'powers. We shall have to redouble our vigilance and prepare for a possible stab in the back.'),
        ('pussr.812.a',
         'Им не стоило отклонять наше предложение',
         'They should not have turned down our offer'),
        ('pussr.820.t', 'Народный референдум', 'A People\'s Referendum'),
        ('pussr.820.d',
         'Под давлением улицы и Москвы правительство вынесло на референдум вопрос о смене власти. Народ высказался '
         'за правительство коммунистов, которое будет проводить всеобщие выборы раз в четыре года.',
         'Under pressure from the street and from Moscow, the government has put a change of power to a '
         'referendum. The people have voted for a communist government that will hold general elections every four '
         'years.'),
        ('pussr.820.a', 'Воля народа', 'The will of the people'),
        ('pussr.821.t',
         'Народ сделал свой выбор',
         'The People Have Chosen'),
        ('pussr.821.d',
         'В стране [FROM.GetNameDef] завершился всенародный референдум. Большинство граждан '
         'высказалось за передачу власти коммунистической партии. В своём первом обращении к народу '
         'новое правительство гарантировало свободу печати, неприкосновенность частной собственности '
         'и проведение всеобщих выборов каждые четыре года. Уже в ближайшие дни парламент рассмотрит '
         'проект закона о государственном социальном страховании.\n\nНакануне голосования несколько '
         'генералов и министров, постоянно саботировавших работу местной коммунистической партии, '
         'собрались за ужином в загородной резиденции военного министра. На случай победы коммунистов '
         'им предстояло согласовать состав временного военного правительства. Как доложили нам '
         'товарищи из НКВД, из всех присутствовавших на ужине к утру домой вернулся только наш '
         'человек.',
         'The national referendum in [FROM.GetNameDef] is over. A majority of citizens voted to '
         'hand power to the Communist Party. In its first address to the nation, the new government '
         'pledged freedom of the press, the inviolability of private property and general elections '
         'every four years. In the coming days, parliament will consider a bill on state social '
         'insurance.\n\nOn the eve of the vote, several generals and ministers who had long sabotaged '
         "the work of the local Communist Party gathered for dinner at the war minister's country "
         'residence. Should the communists win, they were to agree on the makeup of a provisional '
         'military government. According to our comrades in the NKVD, of everyone at that dinner, '
         'only our man was home by morning.'),
        ('pussr.821.a',
         'Воля народа неприкосновенна!',
         'The will of the people is sacred!'),
        ('pussr.830.t', 'Приглашение в Коминтерн', 'An Invitation to the Comintern'),
        ('pussr.830.d',
         'Советский Союз приглашает нас вступить в Коминтерн. Если мы состоим в другом альянсе, нам придётся его '
         'покинуть.',
         'The Soviet Union invites us to join the Comintern. If we are in another faction, we will have to leave it.'),
        ('pussr.830.a', 'Вступить', 'Join'),
        ('pussr.830.b', 'Отказаться', 'Decline'),
        ('pussr.831.t',
         'Новый член Коминтерна',
         'A New Member of the Comintern'),
        ('pussr.831.d',
         'Сегодня страна [FROM.GetNameDef] официально вступила в Коминтерн. Выступая с трибуны '
         'перед делегатами, глава правительства вспомнил, как ещё несколько лет назад вместе с '
         'товарищами собирал последние деньги на издание подпольной рабочей газеты. Сегодня же от '
         'имени своего народа он подписывает договор о взаимной помощи с крупнейшей социалистической '
         'державой мира.\n\nНа торжественном приёме по случаю вступления страны в Коминтерн наш посол '
         'решил познакомить местного министра иностранных дел с советским военным атташе. К '
         'некоторому смущению посла, оба рассмеялись. Как оказалось, последние пятнадцать лет они '
         'были прекрасно знакомы, хотя и под другими именами.',
         'Today [FROM.GetNameDef] formally joined the Comintern. Speaking from the rostrum before '
         'the delegates, the head of government recalled how, only a few years ago, he and his '
         "comrades had scraped together their last coins to print an underground workers' newspaper. "
         'Today, in the name of his people, he signs a treaty of mutual assistance with the greatest '
         "socialist power in the world.\n\nAt the reception celebrating the country's entry into the "
         'Comintern, our ambassador decided to introduce the local foreign minister to the Soviet '
         "military attaché. To the ambassador's mild embarrassment, both men burst out laughing. It "
         'turned out they had known each other perfectly well for the past fifteen years, though '
         'under different names.'),
        ('pussr.831.a',
         'Добро пожаловать в альянс, товарищи!',
         'Welcome to the alliance, comrades!'),
        ('pussr.832.t',
         'У каждого свой путь к социализму',
         "Each Nation's Road to Socialism"),
        ('pussr.832.d',
         'Правительство страны [FROM.GetNameDef] отклонило наше приглашение вступить в Коминтерн, '
         'сославшись на необходимость проведения самостоятельной внешней политики. В своём обращении '
         'к гражданам глава правительства подчеркнул, что каждая нация вправе самостоятельно '
         'определять свой путь к социализму.\n\nВ личном письме в Москву генеральный секретарь местной '
         'коммунистической партии заверил нас, что до последнего отстаивал вступление в Коминтерн, но '
         'уступил перед угрозой раскола партии. По всей видимости, товарищ генеральный секретарь не '
         'знал, что в Москве уже успели ознакомиться со стенограммой заседания политбюро. Предложение '
         'отклонить наше приглашение внёс он сам.',
         'The government of [FROM.GetNameDef] has declined our invitation to join the Comintern, citing the need '
         'for an independent foreign policy. In his address to the citizens, the head of government stressed that '
         'every nation has the right to choose its own road to socialism.\n\nIn a personal letter to Moscow, the '
         'general secretary of the local Communist Party assured us that he had fought for membership to the very '
         'end, yielding only under the threat of a party split. Evidently the comrade general secretary was '
         'unaware that Moscow had already read the minutes of the local Politburo session. The motion to decline '
         'our invitation was his own.'),
        ('pussr.832.a',
         'Мы этого так не оставим.',
         'We will not let this stand.'),
        ('pussr.840.t', 'Приглашение в СЭВ', 'An Invitation to the COMECON'),
        ('pussr.840.d',
         'Советский Союз приглашает нас в Совет экономической взаимопомощи: общие планы, взаимные поставки и '
         'помощь в производстве товаров для населения.',
         'The Soviet Union invites us to join the Council for Mutual Economic Assistance: joint plans, mutual '
         'deliveries and help in producing consumer goods.'),
        ('pussr.840.a', 'Вступить', 'Join'),
        ('pussr.840.b', 'Отказаться', 'Decline'),
        ('pussr.841.t',
         'Совет экономической взаимопомощи расширяет границы',
         'The COMECON Expands Its Borders'),
        ('pussr.841.d',
         'Страна [FROM.GetNameDef] приняла наше приглашение вступить в Совет экономической '
         'взаимопомощи. Уже в следующем году на прилавках советских магазинов появятся новые товары '
         'из дружественной республики, а наши специалисты отправятся за рубеж помогать в '
         'строительстве электростанций, заводов и жилых кварталов для рабочих.\n\nГоспланы обеих стран '
         'уже приступили к совместной корректировке планов экономического развития. Советские '
         'субсидии на развитие тяжёлой промышленности распространятся и на предприятия страны '
         '[FROM.GetNameDef]. В совместном заявлении главы обоих государств заверили '
         'общественность, что в [FROM.GetNameRuPrep] сохранится частная собственность, а на '
         'предприятиях появятся фабричные комитеты по советскому образцу.',
         '[FROM.GetNameDef] has accepted our invitation to join the Council for Mutual Economic Assistance. As '
         'early as next year, new goods from the friendly republic will appear on the shelves of Soviet shops, '
         'while our specialists will travel abroad to help build power stations, factories and housing for '
         'workers.\n\nThe state planning commissions of both countries have already begun jointly adjusting their '
         'plans for economic development. Soviet subsidies for heavy industry will extend to the enterprises of '
         '[FROM.GetNameDef] as well. In a joint statement, the leaders of both states assured the public that '
         'private property will be preserved in [FROM.GetNameDef], while factory committees on the Soviet model '
         'will appear in its enterprises.'),
        ('pussr.841.a',
         'Вместе мы построим экономику будущего!',
         'Together we will build the economy of the future!'),
        ('pussr.842.t',
         'Отказ от вступления в СЭВ',
         'COMECON Membership Refused'),
        ('pussr.842.d',
         'Страна [FROM.GetNameDef] отказалась от вступления в Совет экономической взаимопомощи. '
         'По мнению местного министра экономики, предложенные Москвой условия сотрудничества могут '
         'поставить национальную промышленность в чрезмерную зависимость от советского сырья и '
         'оборудования. Правительство намерено сохранить сложившиеся торговые отношения с западными '
         'державами.\n\nНам хорошо известно, насколько дороги господину министру эти торговые '
         'отношения. В распоряжении советской разведки оказались выписки из нескольких швейцарских '
         'банков, свидетельствующие о том, что за каждый заключённый с иностранными промышленниками '
         'контракт господин министр получал весьма щедрое вознаграждение. Завтра утром с этими '
         'документами смогут ознакомиться и читатели местных газет.',
         '[FROM.GetNameDef] has refused to join the Council for Mutual Economic Assistance. According to the local '
         'minister of the economy, the terms of cooperation proposed by Moscow could make national industry '
         'excessively dependent on Soviet raw materials and equipment. The government intends to preserve its '
         'established trade relations with the Western powers.\n\nWe know very well how dear these trade relations '
         'are to the honorable minister. Soviet intelligence has come into possession of statements from several '
         'Swiss banks showing that for every contract signed with foreign industrialists the honorable minister '
         'received a most generous reward. Tomorrow morning the readers of the local newspapers will be able to '
         'examine these documents too.'),
        ('pussr.842.a',
         'Его народ не простит расхищения собственности!',
         'His people will not forgive the plunder of their property!'),
        ('pussr.850.t', 'Предложение интеграции', 'An Offer of Integration'),
        ('pussr.850.d',
         'Москва предлагает нам войти в советскую систему: оборону и внешнюю политику берёт на себя Советский Союз, '
         'а наша экономика будет работать вместе с советской.',
         'Moscow offers us a place in the Soviet system: the Soviet Union takes over our defense and foreign '
         'policy, and our economy will work together with the Soviet one.'),
        ('pussr.850.a', 'Принять', 'Accept'),
        ('pussr.850.b', 'Отказаться', 'Decline'),
        ('pussr.851.t',
         'Новая братская республика',
         'A New Fraternal Republic'),
        ('pussr.851.d',
         'Сегодня в Большом Кремлёвском дворце состоялось торжественное подписание договора, по '
         'которому [FROM.GetNameDef] входит в состав Советского Союза на правах ассоциированного '
         'члена. Тысячи людей вышли на улицы столицы нового члена Союза с красными знамёнами и '
         'портретами руководителей обеих стран. Вечером по всему Советскому Союзу пройдут праздничные '
         'концерты, посвящённые дружбе наших народов.\n\nСогласно положениям договора, вопросы внешней '
         'политики и обороны [FROM.GetNameRuGen] переходят в ведение Политбюро СССР. За местным '
         'правительством сохраняются широкие полномочия в области экономической политики, '
         'налогообложения, образования, здравоохранения и охраны общественного порядка. Граждане '
         'нового члена Союза получат право свободно перемещаться по территории СССР, поступать в '
         'советские университеты и пользоваться всеми преимуществами общесоюзной системы социального '
         'обеспечения.',
         'Today, in the Grand Kremlin Palace, the treaty was solemnly signed under which [FROM.GetNameDef] joins '
         'the Soviet Union as an associate member. Thousands of people have poured into the streets of the new '
         "member's capital with red banners and portraits of the leaders of both countries. This evening, festive "
         'concerts celebrating the friendship of our peoples will be held across the Soviet Union.\n\nUnder the '
         'terms of the treaty, the foreign policy and defense of [FROM.GetNameDef] pass to the jurisdiction of the '
         'Politburo of the USSR. The local government retains broad powers over economic policy, taxation, '
         'education, healthcare and public order. Citizens of the new member will be free to travel across the '
         'territory of the USSR, enter Soviet universities and enjoy all the benefits of the Union-wide social '
         'security system.'),
        ('pussr.851.a',
         'Наша великая семья становится больше!',
         'Our great family grows larger!'),
        ('pussr.852.t',
         'Отказ от членства',
         'Membership Refused'),
        ('pussr.852.d',
         'После продолжительных парламентских дебатов страна [FROM.GetNameDef] отклонила наше '
         'предложение о вступлении в состав СССР на правах ассоциированного члена. В своей '
         'заключительной речи председатель правительства заявил, что никакие экономические выгоды не '
         'стоят утраты национального суверенитета, а местные трудящиеся вполне способны '
         'самостоятельно решать свою судьбу.\n\nУже на следующее утро крупнейшие профсоюзы страны '
         'объявили всеобщую забастовку с требованием пересмотреть решение парламента. К полудню '
         'остановились железные дороги, прекратилась работа портов и большинства промышленных '
         'предприятий. Поздним вечером председатель правительства лично позвонил в советское '
         'посольство с настоятельной просьбой воспользоваться нашим влиянием на руководство '
         'профсоюзов.',
         'After lengthy parliamentary debate, [FROM.GetNameDef] has rejected our proposal to join '
         'the USSR as an associate member. In his closing speech, the head of government declared '
         'that no economic advantage is worth the loss of national sovereignty, and that the local '
         'working people are perfectly capable of deciding their own fate.\n\nBy the very next morning, '
         "the country's largest trade unions had called a general strike demanding that parliament "
         'reverse its decision. By noon the railways had stopped, the ports had fallen silent and '
         'most industrial enterprises had ceased work. Late that night the head of government '
         'telephoned the Soviet embassy in person, urgently asking us to use our influence with the '
         'union leadership.'),
        ('pussr.852.a',
         'Им не остановить объединение народов!',
         'They cannot halt the union of peoples!'),
    ]),
    ('Covert influence and security', [
        ('PUSSR_ci_support_resistance', 'Поддержать национальное сопротивление: [FROM.GetName]',
         'Support the [FROM.GetAdjective] National Resistance'),
        ('PUSSR_ci_support_resistance_desc',
         'Мы соберём лидеров §Y[FROM.GetNameRuGen]§! в Москве для партийного обучения. Затем мы '
         'снабдим их средствами и поделимся контактами агентурной сети в '
         '§Y[FROM.PUSSR_GetCovertCountry]§!, чтобы помочь разжечь пламя национального восстания.',
         'We will bring the leaders of the §Y[FROM.GetAdjective]§! people to Moscow for Party '
         'training. Then we will supply them with funds and share the contacts of our agent network '
         'in §Y[FROM.PUSSR_GetCovertCountry]§!, to help kindle the flame of a national uprising.'),
        ('PUSSR_ci_cost_cp_25', '£command_power §Y25§!', '£command_power §Y25§!'),
        ('PUSSR_ci_cost_cp_25_blocked', '£command_power §R25§!', '£command_power §R25§!'),
        ('PUSSR_ci_cost_cp_25_tooltip', 'Стоит §Y25§! командования', 'Costs §Y25§! Command Power'),
        ('PUSSR_ci_supply_weapons', 'Поставка оружия движению сопротивления: [FROM.GetName]',
         'Supply Weapons to the [FROM.GetAdjective] Resistance'),
        ('PUSSR_ci_supply_weapons_desc',
         'Мы передадим оружие и боеприпасы лидерам §Y[FROM.GetNameRuGen]§! и поможем организовать '
         'боевые ячейки. В назначенный час это оружие пробьёт дорогу к победе народа за свою свободу.',
         'We will deliver arms and ammunition to the leaders of the §Y[FROM.GetAdjective]§! people and help them '
         'organize fighting cells. When the appointed hour comes, those weapons will cut a path to the victory of '
         'a people fighting for its freedom.'),
        ('PUSSR_ci_security_revision', 'Ревизия системы безопасности: [FROM.GetName]',
         'Security Review: [FROM.GetName]'),
        ('PUSSR_ci_security_revision_desc',
         'Командование изучит роль региона §Y[FROM.GetName]§! для безопасности страны.',
         'The High Command will study what §Y[FROM.GetName]§! means for the security of our country.'),
        ('PUSSR_ci_buyout', 'Выкуп стратегического региона', 'Buy Out a Strategic Region'),
        ('PUSSR_ci_buyout_desc',
         'Мы предложим §Y[FROM.GetNameRuDat]§! продать нам регионы, стратегически значимые для '
         'обеспечения безопасности. Им не стоит отказываться от нашего предложения.',
         'We will propose that §Y[FROM.GetNameDef]§! sell us the regions that matter strategically '
         'for our security. They would do well not to turn down our offer.'),
        ('PUSSR_ci_resistance_state_modifier', 'Советская поддержка сопротивления',
         'Soviet Support for the Resistance'),
        ('PUSSR_ci_buyout_buyer_modifier', 'Выкуп региона', 'Buyout of a Region'),
        ('PUSSR_ci_buyout_seller_modifier', 'Выкуп региона', 'Buyout of a Region'),
        ('PUSSR_ci_buyout_accepted_tt',
         'Все регионы, на которые у СССР есть претензии, переходят к СССР\nНа 90 дней §YВыкуп региона§!: у СССР '
         'фабрики, производящие товары народного потребления, §Y+5%§!, а у нас на них уходит на столько же фабрик меньше',
         'Every state the USSR claims goes to the USSR\nFor 90 days, §YBuyout of a Region§!: '
         "the USSR's Consumer Goods Factories §Y+5%§!, and that many fewer of our factories go into consumer goods"),
        ('pussr.860.t', 'Выкуп региона', 'The Buyout of a Region'),
        ('pussr.860.d',
         'Москва предлагает выкупить у нас земли, которые считает важными для своей безопасности. Взамен Советский '
         'Союз на три месяца возьмёт на себя часть наших расходов на товары для населения. Отказ может обернуться '
         'войной.',
         'Moscow offers to buy from us the lands it considers vital for its security. In return the Soviet Union will '
         'take over part of our spending on consumer goods for three months. A refusal may mean war.'),
        ('pussr.860.a', 'Согласиться', 'Agree'),
        ('pussr.860.b', 'Отказать', 'Refuse'),
        ('pussr.861.t',
         'Новые рубежи Советского Союза',
         'New Frontiers of the Soviet Union'),
        ('pussr.861.d',
         'После продолжительных переговоров страна [FROM.GetNameDef] согласилась уступить '
         'Советскому Союзу территории, имеющие стратегическое значение для обороны нашей страны. В '
         'обмен на территориальные уступки СССР в течение ближайших трёх месяцев будет обеспечивать '
         'население соседнего государства товарами народного потребления на весьма выгодных '
         'условиях.\n\nПервые подразделения советских пограничников уже приступили к обустройству новой '
         'государственной границы. Местным жителям будет предоставлено советское гражданство с '
         'сохранением прав на частную собственность и земельные наделы. По распоряжению Совнаркома в '
         'ближайшее время в новых регионах начнётся строительство школ, больниц и объектов '
         'транспортной инфраструктуры. Генеральный штаб уже представил свои пожелания относительно '
         'ширины и направления будущих автомобильных дорог.',
         'After lengthy negotiations, [FROM.GetNameDef] has agreed to cede to the Soviet Union territories of '
         'strategic importance to the defense of our country. In exchange for the territorial concessions, over '
         'the next three months the USSR will supply the population of the neighboring state with consumer goods '
         'on highly favorable terms.\n\nThe first units of Soviet border guards have already begun setting up the '
         'new state frontier. The local residents will be granted Soviet citizenship, with their rights to private '
         "property and land allotments preserved. By order of the Council of People's Commissars, construction of "
         'schools, hospitals and transport infrastructure will soon begin in the new regions. The General Staff '
         'has already submitted its wishes as to the width and direction of the future highways.'),
        ('pussr.861.a',
         'Коммунизм расширяет границы!',
         'Communism pushes back the frontiers!'),
        ('pussr.862.t',
         'Отказ от продажи региона',
         'The Region Is Not for Sale'),
        ('pussr.862.d',
         'Страна [FROM.GetNameDef] категорически отвергла наше предложение о продаже '
         'стратегически важных для Советского Союза территорий. Несмотря на неоднократные попытки '
         'советской делегации улучшить условия сделки, представители соседнего государства отказались '
         'даже обсуждать размеры возможной компенсации.\n\nНа последнем заседании глава иностранной '
         'делегации с нескрываемым раздражением заявил, что если Советский Союз так сильно желает '
         'заполучить эти земли, то ему придётся прийти и взять их силой. Наш посол попросил '
         'переводчика уточнить, правильно ли он расслышал слова своего собеседника, после чего '
         'распорядился дословно занести их в протокол встречи. Уже через час в советское посольство '
         'поступила настоятельная просьба не воспринимать последнее заявление буквально.',
         '[FROM.GetNameDef] has flatly rejected our proposal to sell the territories of strategic importance to '
         'the Soviet Union. Despite repeated attempts by the Soviet delegation to improve the terms of the deal, '
         'the representatives of the neighboring state refused even to discuss the size of possible '
         'compensation.\n\nAt the final session, the head of the foreign delegation declared with undisguised '
         'irritation that if the Soviet Union wanted these lands so badly, it would have to come and take them by '
         'force. Our ambassador asked the interpreter to confirm that he had heard his counterpart correctly, then '
         'ordered the words entered into the minutes verbatim. Within the hour, an urgent request reached the '
         'Soviet embassy not to take the last statement literally.'),
        ('pussr.862.a',
         'Они выбрали себе незавидную судьбу',
         'They have chosen an unenviable fate'),
        ('pussr.862.b',
         'Не стоит сейчас нагнетать обстановку',
         'This is no time to heat things up'),
        ('PUSSR_ci_buyout_crush_tt',
         'У нас появится цель войны против §Y[FROM.GetNameRuGen]§! на §Y180 дней§!\nОтношения между '
         'нашими странами ухудшатся на §R25§!',
         'We will gain a war goal against §Y[FROM.GetNameDef]§! for §Y180 days§!\nRelations between '
         'our countries will worsen by §R25§!'),
        ('PUSSR_ci_buyout_calm_tt',
         'Отношения между нашими странами ухудшатся на §R25§!',
         'Relations between our countries will worsen by §R25§!'),
        ('PUSSR_ci_refusal_tt',
         'Отношения между нашими странами ухудшатся на §R25§!',
         'Relations between our countries will worsen by §R25§!'),
        ('PUSSR_ci_spain_bypass_tt',
         'Фокусы §Y$SPR_subvert_soviet_control$§! и §Y$SPR_war_of_independence$§! будут пропущены.',
         'The focuses §Y$SPR_subvert_soviet_control$§! and §Y$SPR_war_of_independence$§! will be skipped.'),
        ('PUSSR_ci_spain_integrated_tt',
         'Принято §Y«Приглашение к интеграции»§! СССР',
         'The Soviet §Y"Invitation to Integration"§! has been accepted'),
        ('PUSSR_ci_buyout_tension', 'Спор о выкупе региона', 'The dispute over the buyout of a '
                                                                               'region'),
        ('PUSSR_ci_refusal_tension',
         'Отказ от предложения Москвы',
         'A refused Soviet offer'),
    ]),
    ('Mongolia', [
        ('PUSSR_ci_mongolia_offer_tt',
         '§YМонголии§! будет предложено стать нашей марионеткой. Шанс согласия зависит от её мнения о нас.',
         '§YMongolia§! will be asked to become our puppet. The chance it accepts depends on its opinion of us.'),
        ('PUSSR_ci_mongolia_accepts_tt',
         '§YМонголия§! становится нашей марионеткой\nДва её региона получают по §G2§! ячейки строительства и по '
         '§G2§! гражданские фабрики\nЕсли у нас действует закон §Y$PUSSR_socialist_economy$§!, Монголия получает его',
         '§YMongolia§! becomes our puppet\nTwo of its states get §G2§! building slots and §G2§! civilian factories '
         'each\nIf we have the law §Y$PUSSR_socialist_economy$§!, Mongolia gets it too'),
        ('pussr.800.t', 'Интеграция с СССР', 'Integration with the USSR'),
        ('pussr.800.d',
         'Москва предлагает нам войти в советскую систему. Оборону и внешнюю политику Советский Союз берёт на себя, '
         'а взамен обещает построить у нас фабрики и помочь с хозяйством. Наше правительство должно решить, '
         'принять ли это предложение.',
         'Moscow offers us a place in the Soviet system. The Soviet Union will take over our defense and foreign '
         'policy, and in return promises to build factories here and to help our economy. Our government must '
         'decide whether to accept the offer.'),
        ('pussr.800.a', 'Принять предложение', 'Accept the offer'),
        ('pussr.800.b', 'Отказаться', 'Decline'),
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
         'The government in Ulaanbaatar has turned down our offer. Our relations with Mongolia have cooled '
         'noticeably.'),
        ('PUSSR_comintern_opinion', '$SOV_the_comintern$', '$SOV_the_comintern$'),
        ('PUSSR_ci_refused_opinion', 'Отказ от предложения СССР', 'Refused a Soviet offer'),
    ]),
    ('The puppets we release', [
        ('PUSSR_ci_released_tt',
         'Отпущенные нами марионетки и коллаборационистские правительства вступают в §YСЭВ§! и получают '
         'социалистическую экономику',
         'Puppets we release and collaboration governments join §YCOMECON§! and take our socialist economy'),
    ]),
    ('The window "Great Power Score"', [
        ('PUSSR_score_star_tt', 'Счёт держав', 'Great Power Score'),
        ('PUSSR_score_title', 'Счёт держав', 'Great Power Score'),
        ('PUSSR_score_col_country', 'Страна', 'Country'),
        ('PUSSR_score_col_faction', 'Альянс', 'Faction'),
        ('PUSSR_score_col_total', 'Всего', 'Total'),
        ('PUSSR_score_col_people', 'Население', 'People'),
        ('PUSSR_score_col_res', 'Ресурсы', 'Resources'),
        ('PUSSR_score_col_ind', 'Заводы', 'Industry'),
        ('PUSSR_score_col_army', 'Армия', 'Army'),
        ('PUSSR_score_col_navy', 'Флот', 'Navy'),
        ('PUSSR_score_col_air', 'Авиация', 'Air Force'),
        ('PUSSR_score_col_total_tt',
         'Сумма шести колонок, в каждой уже учтён её вес:\nНаселение × §Y1§!\nРесурсы × §Y0,5§!\nЗаводы × §Y0,7§!\n'
         'Армия × §Y0,1§!\nФлот × §Y0,7§!\nАвиация × §Y0,08§!\nПо этой сумме считается манифест '
         '§YКоммунистическая гегемония§!\n' + SORT_RU,
         'The sum of the six columns, each already with its weight:\nPeople × §Y1§!\nResources × §Y0.5§!\nIndustry × '
         '§Y0.7§!\nArmy × §Y0.1§!\nNavy × §Y0.7§!\nAir Force × §Y0.08§!\nThe manifest §YCommunist Hegemony§! is '
         'counted by this sum\n' + SORT_EN),
        ('PUSSR_score_col_people_tt', 'Население под контролем: §Y1§! очко за миллион\n' + SORT_RU,
         'People under control: §Y1§! point for a million\n' + SORT_EN),
        ('PUSSR_score_col_res_tt',
         'Добыча в своих регионах, за 10 единиц: сталь и уголь §Y1§!, алюминий, вольфрам и хром §Y2§!, нефть и '
         'каучук §Y3§!\n' + SORT_RU,
         'Output of our own states, for 10 units: steel and coal §Y1§!, aluminium, tungsten and chromium §Y2§!, oil and '
         'rubber §Y3§!\n' + SORT_EN),
        ('PUSSR_score_col_ind_tt',
         'Фабрики × §Y2§!, военные заводы, верфи и реакторы × §Y1§!, коммерческие реакторы × §Y2§!\n' + SORT_RU,
         'Civilian factories × §Y2§!, military factories, dockyards and reactors × §Y1§!, commercial reactors × '
         '§Y2§!\n' + SORT_EN),
        ('PUSSR_score_col_army_tt',
         'Солдаты в войсках (тыс.) × обеспеченность техникой (от §Y0,5§! до §Y1,25§! с запасом на складе) и очки самой '
         'техники\n' + SORT_RU,
         'Men in the divisions (thousands) × how well they are armed (from §Y0.5§! to §Y1.25§! with the stockpile) plus '
         'the points of the equipment\n' + SORT_EN),
        ('PUSSR_score_col_navy_tt',
         'Эсминец и подлодка §Y1§!, крейсеры §Y3§! и §Y5§!, линейный крейсер §Y7§!, линкор §Y10§!, авианосец §Y15§!, '
         'корабли поддержки §Y0,25§!\n' + SORT_RU,
         'Destroyer and submarine §Y1§!, cruisers §Y3§! and §Y5§!, battlecruiser §Y7§!, battleship §Y10§!, carrier '
         '§Y15§!, support ships §Y0.25§!\n' + SORT_EN),
        ('PUSSR_score_col_air_tt',
         'Самолёты в авиакрыльях: малый и транспортный §Y1§!, средний §Y3§!, крупный §Y5§!, атомная бомба '
         '§Y50§!\n' + SORT_RU,
         'Planes in the air wings: small and transport §Y1§!, medium §Y3§!, large §Y5§!, an atomic bomb §Y50§!\n'
         + SORT_EN),
        ('PUSSR_score_col_country_tt', 'Щелчок: по алфавиту, ещё раз: в обратном порядке',
         'Click: alphabetically, again: the other way round'),
        ('PUSSR_score_col_faction_tt', 'Щелчок: альянсы по алфавиту, ещё раз: в обратном порядке',
         'Click: factions alphabetically, again: the other way round'),
        # the tooltips of the cells (THIS - the country of the row)
        ('PUSSR_score_cell_total_tt',
         'Доля от общемирового счёта: §Y[?THIS.PUSSR_score_share|1]%§!\nВместе с субъектами: '
         '§Y[?THIS.PUSSR_score_share_sub|1]%§!',
         'Share of the world score: §Y[?THIS.PUSSR_score_share|1]%§!\nWith subjects: '
         '§Y[?THIS.PUSSR_score_share_sub|1]%§!'),
        ('PUSSR_score_cell_faction_tt',
         'Счёт альянса: §Y[?THIS.PUSSR_score_fac|0]§!\nДоля от общемирового: §Y[?THIS.PUSSR_score_fac_share|1]%§!\n'
         'На вкладке альянсов счёт считается по другой методике, вместе с очками влияния.',
         'Score of the faction: §Y[?THIS.PUSSR_score_fac|0]§!\nShare of the world: '
         '§Y[?THIS.PUSSR_score_fac_share|1]%§!\nThe faction tab counts its score differently, with influence points.'),
        ('PUSSR_score_cell_people_tt',
         'Население: §Y[?THIS.PUSSR_score_pop_i|0],[?THIS.PUSSR_score_pop_d|0]§! млн',
         'Population: §Y[?THIS.PUSSR_score_pop_i|0].[?THIS.PUSSR_score_pop_d|0]§! million'),
        ('PUSSR_score_cell_res_tt',
         '\n'.join(f'{ru}: §Y[?THIS.PUSSR_score_n_{k}|0]§!' for k, ru, _ in SCORE_RESOURCES),
         '\n'.join(f'{en}: §Y[?THIS.PUSSR_score_n_{k}|0]§!' for k, _, en in SCORE_RESOURCES)),
        ('PUSSR_score_cell_ind_tt',
         '\n'.join(f'{ru}: §Y[?THIS.PUSSR_score_n_{k}|0]§!' for k, ru, _ in SCORE_BUILDINGS),
         '\n'.join(f'{en}: §Y[?THIS.PUSSR_score_n_{k}|0]§!' for k, _, en in SCORE_BUILDINGS)),
        ('PUSSR_score_cell_army_tt',
         'Численность войск: §Y[?THIS.PUSSR_score_men_i|0],[?THIS.PUSSR_score_men_d1|0][?THIS.PUSSR_score_men_d2|0]§! '
         'млн',
         'Men in the divisions: §Y[?THIS.PUSSR_score_men_i|0].[?THIS.PUSSR_score_men_d1|0]'
         '[?THIS.PUSSR_score_men_d2|0]§! million'),
        ('PUSSR_score_cell_navy_tt',
         '\n'.join(f'{ru}: §Y[?THIS.PUSSR_score_n_{k}|0]§!' for k, ru, _ in SCORE_SHIPS),
         '\n'.join(f'{en}: §Y[?THIS.PUSSR_score_n_{k}|0]§!' for k, _, en in SCORE_SHIPS)),
        ('PUSSR_score_cell_air_tt',
         '\n'.join(f'{ru}: §Y[?THIS.PUSSR_score_n_{k}|0]§!' for k, ru, _ in SCORE_PLANES)
         + '[This.PUSSR_GetScoreBombs]',
         '\n'.join(f'{en}: §Y[?THIS.PUSSR_score_n_{k}|0]§!' for k, _, en in SCORE_PLANES)
         + '[This.PUSSR_GetScoreBombs]'),
        ('PUSSR_score_bombs_line', '\nАтомные бомбы: §Y[?THIS.PUSSR_score_n_bombs|0]§!',
         '\nAtomic bombs: §Y[?THIS.PUSSR_score_n_bombs|0]§!'),
        ('PUSSR_score_bombs_none', '', ''),
        ('PUSSR_score_abc_lang', 'ru', 'en'),
        ('PUSSR_score_footer',
         'Весь мир: §Y[?global.PUSSR_score_all|0]§!   Коммунистические страны: §R[?global.PUSSR_score_red|0]§! '
         '(§R[?global.PUSSR_score_pct|1]%§!)',
         'The world: §Y[?global.PUSSR_score_all|0]§!   Communist countries: §R[?global.PUSSR_score_red|0]§! '
         '(§R[?global.PUSSR_score_pct|1]%§!)'),
        ('PUSSR_score_row_name', '[THIS.GetName]', '[THIS.GetName]'),
        ('PUSSR_score_row_faction', '[THIS.GetFactionName]', '[THIS.GetFactionName]'),
    ] + [(f'PUSSR_score_row_{_k}', f'[?THIS.{_v}|0]', f'[?THIS.{_v}|0]') for _k, _v in (
        ('total', 'PUSSR_score'), ('people', 'PUSSR_score_people'), ('res', 'PUSSR_score_res'),
        ('ind', 'PUSSR_score_ind'), ('army', 'PUSSR_score_army'), ('navy', 'PUSSR_score_navy'),
        ('air', 'PUSSR_score_air'))]),
    ('The manifest "Communist Hegemony"', [
        ('PUSSR_manifest_communist_hegemony_name', 'Коммунистическая гегемония', 'Communist Hegemony'),
        ('PUSSR_manifest_communist_hegemony_desc',  # the author's text, 28.12.2026
         'Коммунистическое влияние растет по всему миру. И мы сделаем все возможное, чтобы красный стал главным '
         'политическим цветом на планете, по возможности, мирно. Чем большее влияние у коммунистических стран в счете '
         'держав, тем легче нам будет добиться своего.',
         'Communist influence is growing all over the world. And we will do everything possible to make red the main '
         'political colour of the planet, peacefully if we can. The greater the weight of the communist countries in the '
         'score of the powers, the easier it will be for us to get our way.'),
        ('PUSSR_ci_heg_completed_tt', 'Счёт коммунистических стран', 'Score of the communist countries'),
        ('PUSSR_ci_heg_total_tt', 'Счёт всех стран', 'Score of all countries'),
        ('PUSSR_heg_opinion', 'Авторитет', 'Authority'),
        ('PUSSR_heg_guarantees', 'Гарантии и сплочённость', 'Guarantees and Cohesion'),
        ('PUSSR_heg_neutrals', 'Влияние на нейтралов', 'Influence on the Neutral'),
        ('PUSSR_heg_all', 'Влияние на весь мир', 'Influence on the World'),
        ('PUSSR_heg_opinion_tt',
         'Мнение всех стран о нас: от §G+1§! до §G+50§!, по доле в счёте стран. Сейчас: §G+[?SOV.PUSSR_ci_heg_op_now|0]§!',
         "Every country's opinion of us: from §G+1§! to §G+50§!, with our share of the country score. Now: "
         '§G+[?SOV.PUSSR_ci_heg_op_now|0]§!'),
        ('PUSSR_heg_communists_tt',
         'Коммунистические страны получают §Y«Коммунистическое влияние»§!: поддержка коммунизма §G+0,2§! в день',
         'Communist countries get §YCommunist Influence§!: communism support §G+0.2§! a day'),
        ('PUSSR_heg_neutrals_tt',
         'Нейтральные страны получают §Y«Коммунистическое влияние»§!: поддержка коммунизма §G+0,1§! в день',
         'Neutral countries get §YCommunist Influence§!: communism support §G+0.1§! a day'),
        ('PUSSR_heg_all_tt',
         '§Y«Коммунистическое влияние»§! получают и фашистские, и демократические страны (§G+0,1§! в день), у '
         'нейтральных оно растёт до §G+0,2§!',
         'Fascist and democratic countries get §YCommunist Influence§! too (§G+0.1§! a day); in neutral countries it '
         'rises to §G+0.2§!'),
        ('PUSSR_ci_hegemony_influence', 'Коммунистическое влияние', 'Communist Influence'),
    ] + [(f'PUSSR_ci_hegemony_opinion_{_n}', '$PUSSR_manifest_communist_hegemony_name$',
          '$PUSSR_manifest_communist_hegemony_name$') for _n in range(1, 51)]),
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
    # a covert slot has two blocks (the narrow one with no country, the full one), the same name
    for _name, _gui, _cond in DP.blocks_of(_key, _kind):
        _SLOT_ROWS.append((f'PUSSR_ci_{_name}_category', _ru, _en))
        _SLOT_ROWS.append((f'PUSSR_ci_{_name}_category_desc', '', ''))
SECTIONS.append(('Slots of the Comintern', _SLOT_ROWS))

# "Transfer a State" and "Take over a State" with our puppets, the world tension (the author, 30 December 2026)
SECTIONS.append(('Transfer of states and world peace', [
    ('PUSSR_ci_security_revision_subject', '$PUSSR_ci_security_revision$', '$PUSSR_ci_security_revision$'),
    ('PUSSR_ci_security_revision_subject_desc', '$PUSSR_ci_security_revision_desc$',
     '$PUSSR_ci_security_revision_desc$'),
    ('PUSSR_ci_revision_subject_mission', '$PUSSR_ci_revision_mission$', '$PUSSR_ci_revision_mission$'),
    ('PUSSR_ci_revision_subject_mission_desc', '$PUSSR_ci_revision_mission_desc$',
     '$PUSSR_ci_revision_mission_desc$'),
    ('PUSSR_ci_tr_give_button', 'Передать регион в управление', 'Transfer a State'),
    ('PUSSR_ci_tr_give_button_tt',
     'Передать субъекту наши регионы. Ему решать, принять ли их. Пока мы ждём ответа на прошлое предложение, кнопка '
     'не нажимается.',
     'Hand some of our states to the subject. It decides whether to take them. The button cannot be pressed while we '
     'wait for an answer to an earlier offer.'),
    ('PUSSR_ci_tr_take_button', 'Взять управление регионом', 'Take over a State'),
    ('PUSSR_ci_tr_take_button_tt',
     'Забрать у субъекта регионы, на которые у нас есть претензии или которые национальны для СССР. Ему решать, '
     'согласиться ли. Пока мы ждём ответа на прошлое предложение, кнопка не нажимается.',
     'Take from the subject the states we claim or hold as our cores. It decides whether to agree. The button cannot '
     'be pressed while we wait for an answer to an earlier offer.'),
    ('PUSSR_ci_tr_title_give', 'Передать регион в управление\n[?SOV.PUSSR_ci_tr_target.GetName]',
     'Transfer a State\n[?SOV.PUSSR_ci_tr_target.GetName]'),
    ('PUSSR_ci_tr_title_take', 'Взять управление регионом\n[?SOV.PUSSR_ci_tr_target.GetName]',
     'Take over a State\n[?SOV.PUSSR_ci_tr_target.GetName]'),
    ('PUSSR_ci_tr_empty', 'Подходящих регионов нет', 'There are no suitable states'),
    ('PUSSR_ci_tr_info',
     'Выбрано: §Y[?SOV.PUSSR_ci_tr_picked^num|0]§!\nВероятность согласия: §Y[?SOV.PUSSR_ci_tr_chance|0]%§!',
     'Chosen: §Y[?SOV.PUSSR_ci_tr_picked^num|0]§!\nChance of consent: §Y[?SOV.PUSSR_ci_tr_chance|0]%§!'),
    ('PUSSR_ci_tr_close', 'Закрыть', 'Close'),
    ('PUSSR_ci_tr_label_tt', '§Y[THIS.GetName]§!: щелчок отмечает регион', '§Y[THIS.GetName]§!: a click ticks the state'),
    ('PUSSR_ci_tr_search_text', '[SOV.PUSSR_GetSearch1][SOV.PUSSR_GetSearch2][SOV.PUSSR_GetSearch3][SOV.PUSSR_GetSearch4]',
     '[SOV.PUSSR_GetSearch1][SOV.PUSSR_GetSearch2][SOV.PUSSR_GetSearch3][SOV.PUSSR_GetSearch4]'),
    ('PUSSR_ci_tr_search_hint', 'Поиск региона', 'Search state'),
    ('PUSSR_ci_tr_search_tt', 'Поиск по первым буквам названия: щелчок открывает клавиатуру',
     'Search by the first letters of a name: a click opens the keyboard'),
    ('PUSSR_ci_tr_wipe_tt', 'Очистить поиск', 'Clear the search'),
    ('PUSSR_ci_tr_kb_title', 'Начало названия', 'Start of the name'),
    ('PUSSR_ci_tr_last_text', 'Последний: §Y[?SOV.PUSSR_ci_tr_last.GetName]§!',
     'Last: §Y[?SOV.PUSSR_ci_tr_last.GetName]§!'),
    ('PUSSR_ci_tr_hint', 'Отмечайте регионы в списке или на карте', 'Tick states in the list or on the map'),
    ('PUSSR_ci_tr_confirm', 'Подтвердить', 'Confirm'),
    ('pussr.880.t', 'Советские регионы под наше управление', 'Soviet States under Our Administration'),
    ('pussr.880.d',
     'Советский Союз предлагает передать нам часть своих земель. Регионов в предложении: '
     '[?SOV.PUSSR_ci_tr_picked^num|0].',
     'The Soviet Union offers to hand us some of its land. States in the offer: [?SOV.PUSSR_ci_tr_picked^num|0].'),
    ('pussr.880.a', 'Принимаем', 'We accept'),
    ('pussr.880.b', 'Откажемся', 'We decline'),
    ('pussr.881.t', 'Москва берёт управление', 'Moscow Takes Over'),
    ('pussr.881.d',
     'Советский Союз просит передать под его управление часть наших земель. Регионов в просьбе: '
     '[?SOV.PUSSR_ci_tr_picked^num|0].',
     'The Soviet Union asks to take some of our land under its administration. States in the request: '
     '[?SOV.PUSSR_ci_tr_picked^num|0].'),
    ('pussr.881.a', 'Согласиться', 'Agree'),
    ('pussr.881.b', 'Отказать', 'Refuse'),
    ('pussr.882.t', 'Согласие получено', 'Consent Given'),
    ('pussr.882.d', 'Согласие получено: регионы переходят стране [FROM.GetName].',
     'Consent is given: the states pass to [FROM.GetName].'),
    ('pussr.882.a', 'Хорошо', 'Good'),
    ('pussr.884.t', 'Согласие получено', 'Consent Given'),
    ('pussr.884.d', 'Страна [FROM.GetNameDef] согласилась: регионы переходят Советскому Союзу.',
     '[FROM.GetNameDefCap] has agreed: the states pass to the Soviet Union.'),
    ('pussr.884.a', 'Хорошо', 'Good'),
    ('pussr.883.t', 'Отказ', 'Refusal'),
    ('pussr.883.d', 'Страна [FROM.GetNameDef] отклонила наше предложение о регионах.',
     '[FROM.GetNameDefCap] has turned down our offer about the states.'),
    ('pussr.883.a', 'Что ж', 'So be it'),
    ('PUSSR_world_peace_threat', 'Мир под советским флагом', 'The world at peace under the Soviet banner'),
]))

# The atmosphere events (the author, 30 December 2026): the world news 885-890 and our reports 891-894.
# 885.a and 889.a are lines of the Internationale in the Russian original; the other languages say the
# phrase in their own words, no line of an anthem is quoted
SECTIONS.append(('Atmosphere events', [
    ('pussr.885.t',
     'Новый залп «Авроры»',
     'The Aurora Fires Again'),
    ('pussr.885.d',
     'В Ленинграде, колыбели Революции, открылся восьмой конгресс Коминтерна. Съезд был организован Львом '
     'Троцким, вернувшимся на Родину после свержения Сталина, по поручению Политбюро. На нём Коминтерн, '
     'прежний Третий интернационал, обновился и принял новое имя — Четвёртый интернационал.\n\nДелегаты со '
     'всех континентов приняли декларацию об укреплении коммунистической гегемонии во всём мире. Первый '
     'путь к ней — мирное объединение народов, насилие декларация осуждает. Мир, где у каждого есть '
     'работа, крыша над головой, школа для детей и время для себя, нельзя навязать штыком. Зато его можно '
     'построить и показать.\n\nВ завершение делегации отправились на крейсер «Аврора». В октябре 1917 года '
     'его залп возвестил начало Великой Октябрьской революции. И вот в [GetYear] году над Невой прогремел '
     'новый залп, ознаменовавший новый этап всемирной революционной борьбы. Гости, не сговариваясь, '
     'запели — каждый на своём языке, но на один мотив.',
     'The Eighth Congress of the Comintern has opened in Leningrad, cradle of the Revolution. It was '
     'organized, on behalf of the Politburo, by Lev Trotsky, who returned to the motherland after '
     "Stalin's overthrow. At this congress the Comintern, the former Third International, renewed itself "
     'and took a new name: the Fourth International.\n\nDelegates from every continent adopted a '
     'declaration on strengthening communist hegemony throughout the world. The first road to it is the '
     'peaceful union of peoples, and the declaration condemns violence. A world where everyone has work, '
     'a roof overhead, a school for the children and time of their own cannot be imposed at bayonet '
     'point. But it can be built, for all to see.\n\nAt the close, the delegations went to the cruiser '
     'Aurora. In October 1917 her salvo heralded the start of the Great October Revolution. And now, in '
     '[GetYear], a new salvo thundered over the Neva, marking a new stage in the world revolutionary '
     'struggle. Unprompted, the guests burst into song - each in their own language, but all to one tune.'),
    ('pussr.885.a',
     'Мы наш, мы новый мир построим!',
     'We will build a new world of our own!'),
    ('pussr.885.b',
     'Это не предвещает ничего хорошего.',
     'This bodes no good.'),
    ('pussr.886.t',
     'Четверть мира коммунистическая',
     'A Quarter of the World Is Communist'),
    ('pussr.886.d',
     'Четверть мира теперь за коммунистическими странами. Когда Коминтерн, ставший Четвёртым '
     'интернационалом, принимал в Ленинграде декларацию о новом мире, её называли красивой мечтой. '
     'Сегодня в эту мечту верят миллионы людей на разных концах земли.\n\nДекларация обещала, что новый мир '
     'можно построить и показать. Коминтерн берётся за первое дело — взаимную помощь. С ленинградского '
     'вокзала уходит поезд с врачами, учителями и инженерами: они едут туда, где нужны больницы, школы и '
     'электростанции.\n\nПровожать их пришли тысячи горожан. Когда состав тронулся, на перроне запели ту же '
     'песню, что и после залпа «Авроры», и пассажиры подхватили её из открытых окон.',
     'A quarter of the world now belongs to the communist countries. When the Comintern, reborn as the '
     'Fourth International, adopted its declaration on a new world in Leningrad, people called it a '
     'beautiful dream. Today millions in every corner of the earth believe in that dream.\n\nThe '
     'declaration promised that a new world could be built for all to see. The Comintern is taking up the '
     'first task: mutual aid. A train is leaving a Leningrad station with doctors, teachers and '
     'engineers, bound for places that need hospitals, schools and power stations.\n\nThousands of '
     'townspeople have come to see them off. As the train pulled out, the platform struck up the same '
     "song that had followed the Aurora's salvo, and the passengers joined in from the open windows."),
    ('pussr.886.a',
     'В добрый путь, товарищи!',
     'A safe journey, comrades!'),
    ('pussr.886.b',
     'Три четверти пока за нами.',
     'Three quarters are still ours.'),
    ('pussr.887.t',
     'Полмира коммунистические',
     'Half the World Is Communist'),
    ('pussr.887.d',
     'Половина мира теперь за коммунистическими странами. От того, как две половины мира будут говорить '
     'друг с другом, зависит будущее обеих.\n\nКоминтерн собрал новый конгресс и впервые позвал на него '
     'наблюдателей из стран, выбравших другой путь. Гостей провели по Красной площади, показали им '
     'заводы, школы и рабочие кварталы и разрешили спрашивать о чём угодно. Спрашивали о заработках, о '
     'выборах и о том, можно ли здесь спорить с правительством. Споры затянулись до утра, и это был '
     'лучший ответ.\n\nЗадача теперь другая. Раньше Коминтерн добивался, чтобы его услышали, а сегодня '
     'учится слушать сам. Ленинградская декларация ставит на первое место мирное объединение, а '
     'договориться можно только с тем, кого понимаешь.',
     'Half the world now belongs to the communist countries. How the two halves of the world speak to '
     'each other will decide the future of both.\n\nThe Comintern has convened a new congress and, for the '
     'first time, invited observers from countries that chose a different path. The guests were shown '
     "around Red Square, then factories, schools and workers' districts, and were free to ask about "
     'anything. They asked about wages, about elections and whether one could argue with the government '
     'here. The arguments went on until morning, and that was the best answer of all.\n\nThe task is '
     'different now. Once the Comintern strove to be heard; today it is learning to listen. The Leningrad '
     'Declaration puts peaceful union first, and you can only come to terms with those you understand.'),
    ('pussr.887.a',
     'Место за столом найдётся каждому!',
     'A place at the table for everyone!'),
    ('pussr.887.b',
     'Пора выслушать их внимательнее.',
     'It is time we heard them out.'),
    ('pussr.888.t',
     'Три четверти мира коммунистические',
     'Three Quarters of the World Is Communist'),
    ('pussr.888.d',
     'Уже три четверти мира за коммунистическими странами. На конгрессе Коминтерна прозвучал вопрос, '
     'которого ждали: не пора ли поторопить остальных? Делегаты ответили словами Ленинградской '
     'декларации, осуждающей насилие. Остальным решено предложить мир, торговлю и место за общим '
     'столом.\n\nГлавной заботой становятся раны, которые оставило это трудное время. Коминтерн призывает '
     'вместе восстанавливать разрушенное, бороться с голодом и болезнями и переводить военные заводы на '
     'мирный труд.\n\nПо поручению Политбюро Челябинский танковый завод переориентирован на мирную '
     'продукцию — в знак добрых намерений для всего мира. Под аплодисменты и музыку заводского оркестра с '
     'конвейера, где собирали танки, сошёл первый трактор. За ним уже выстроились следующие, и каждому '
     'найдётся своё поле.',
     'Already three quarters of the world belong to the communist countries. At the Comintern congress '
     'came the question everyone expected: was it not time to hurry the rest along? The delegates '
     'answered in the words of the Leningrad Declaration, which condemns violence. The others are to be '
     'offered peace, trade and a place at the common table.\n\nThe chief concern now is the wounds left by '
     'these hard times. The Comintern calls on all to rebuild together what was destroyed, to fight '
     'hunger and disease and to turn war plants to peaceful work.\n\nOn behalf of the Politburo, the '
     'Chelyabinsk Tank Plant has switched to civilian production - a token of goodwill to the whole '
     "world. To applause and the music of the plant's band, the first tractor rolled off the line that "
     'once built tanks. More are already lined up behind it, and there is a field waiting for every one.'),
    ('pussr.888.a',
     'Перекуём мечи на орала!',
     'Let us beat our swords into plowshares!'),
    ('pussr.888.b',
     'Может быть, мы зря их боялись?',
     'Perhaps we were wrong to fear them?'),
    ('pussr.889.t',
     'Весь мир коммунистический',
     'The Whole World Is Communist'),
    ('pussr.889.d',
     'Коммунистическим стал весь мир. То, что Коминтерн, ставший Четвёртым интернационалом, провозгласил '
     'в Ленинграде, стало жизнью всей планеты.\n\nВ эти дни многие вспоминают, с чего всё начиналось. '
     'Страной правил страх, и казалось, что так будет всегда. Но Верховный Совет избрал новое Политбюро, '
     'и эпоха Сталина ушла в прошлое. Её конец навсегда связан с одним именем: [SOV.PUSSR_GetHeroName]. '
     'Без тех дней Троцкий не вернулся бы на Родину, не собрался бы конгресс в Ленинграде и не прогремел '
     'бы новый залп «Авроры».\n\nКорреспонденты спрашивают, можно ли было тогда предвидеть такое будущее. В '
     'ответ [SOV.PUSSR_GetHeroName] только улыбается и напоминает, что работа не окончена: новый мир мало '
     'построить, его нужно обустроить и сберечь.',
     'The whole world has turned communist. What the Comintern, reborn as the Fourth International, '
     'proclaimed in Leningrad has become the life of the entire planet.\n\nThese days many recall how it '
     'all began. Fear ruled the country, and it seemed it always would. But the Supreme Soviet elected a '
     'new Politburo, and the age of Stalin passed into history. Its end is forever linked with one name: '
     '[SOV.PUSSR_GetHeroName]. Without those days, Trotsky would not have come home, the congress in '
     "Leningrad would never have met, and the Aurora's new salvo would never have rung out.\n\nReporters "
     'ask whether such a future could have been foreseen back then. [SOV.PUSSR_GetHeroName] only smiles '
     'and replies that the work is not over: it is not enough to build a new world - it must be put in '
     'order and kept safe.'),
    ('pussr.889.a',
     'Мы наш, мы новый мир построили!',
     'We have built a new world of our own!'),
    ('pussr.889.b',
     'Нам тоже жить в этом мире.',
     'We, too, have to live in this world.'),
    ('pussr.890.t',
     'Весь мир под одним флагом',
     'The Whole World Under One Flag'),
    ('pussr.890.d',
     'На Земле больше нет враждующих держав: все народы объединены вокруг Советского Союза. Мир, о '
     'котором мечтали столько поколений, наступил.\n\nКрейсер «Аврора» снова дал залп над Невой. Первый '
     'возвестил революцию, второй — новый этап борьбы за лучшую жизнь, а третий стал салютом миру. После '
     'него орудие зачехлили навсегда.\n\nСилы, которые уходили на войны, теперь нужны самой планете: '
     'оросить пустыни, освоить Арктику и океан, победить голод и болезни. А в Калуге, где жил и работал '
     'Циолковский, открывается Институт межпланетных сообщений. Учёный называл Землю колыбелью разума, в '
     'которой нельзя оставаться вечно. Путь, начатый в колыбели Революции, ведёт теперь к звёздам.',
     'There are no more warring powers on Earth: all peoples are united around the Soviet Union. The '
     'peace that so many generations dreamed of has come.\n\nThe cruiser Aurora has once again fired a '
     'salvo over the Neva. Her first heralded the Revolution, the second a new stage in the struggle for '
     'a better life, and the third was a salute to peace. After it, the gun was covered for good.\n\nThe '
     'strength once spent on wars is now needed by the planet itself: to water the deserts, to open up '
     'the Arctic and the ocean, to conquer hunger and disease. And in Kaluga, where Tsiolkovsky lived and '
     'worked, an Institute of Interplanetary Travel is opening. The scientist called the Earth the cradle '
     'of reason, where no one can stay forever. The road that began in the cradle of the Revolution now '
     'leads to the stars.'),
    ('pussr.890.a',
     'К звёздам, товарищи!',
     'To the stars, comrades!'),
    ('pussr.890.b',
     'Пусть наши дети не узнают войны.',
     'May our children never know war.'),
    ('pussr.891.t',
     'Советизация экономики',
     'Sovietization of the Economy'),
    ('pussr.891.d',
     'В стране [FROM.GetNameDef] экономическое законодательство по всем пунктам приведено в соответствие '
     'с советским. То, что Совет экономической взаимопомощи начинал с общих планов и взаимных поставок, '
     'получило продолжение: общими стали и сами правила хозяйствования.\n\nЧастная собственность '
     'сохраняется, но на средних и крупных предприятиях создаются фабричные комитеты, и у рабочих '
     'появляется свой голос в управлении. Аренда земли и собственность от среднего размера и выше '
     'выставляются на постоянный аукцион: владелец сам называет цену, платит с неё налог и обязан '
     'уступить тому, кто готов эту цену дать, — либо поднять её. Малые хозяйства аукцион не '
     'затрагивает.\n\nВнутри блока стран с социалистической экономикой разрешена свобода передвижения: '
     'можно ехать работать, учиться или навестить родных. Это ещё один шаг на пути к единому всемирному '
     'хозяйству.',
     'In [FROM.GetNameDef], economic law has been brought into line with Soviet law on every point. What '
     'the Council for Mutual Economic Assistance began with common plans and mutual deliveries has now '
     'gone further: the very rules of economic life are now shared.\n\nPrivate property remains, but '
     'factory committees are being set up at medium and large enterprises, giving workers their own voice '
     'in management. Land leases and property of medium size and above are up for auction at all times: '
     'owners name their own price, pay tax on it and must give way to anyone willing to pay it - or else '
     'raise it. Smallholdings and small businesses are not affected by the auction.\n\nWithin the bloc of '
     'socialist economies, freedom of movement is now allowed: people may travel to work, to study or to '
     'visit their families. It is one more step toward a single world economy.'),
    ('pussr.891.a',
     'Землю — крестьянам, заводы — рабочим, лаборатории — ученым!',
     'Land to peasants, factories to workers, laboratories to scientists!'),
    ('pussr.892.t',
     'Передача флота',
     'Transfer of the Fleet'),
    ('pussr.892.d',
     'Сегодня утром адмиралтейство страны [FROM.GetNameDef] получило приказ о передаче флота под '
     'управление штаба ВМФ СССР. Этим приказом завершён давно начатый переход. Моряки обучены русскому '
     'языку, капитаны уже давно вели единые операции с советскими кораблями.\n\nВсе корабли и часть '
     'транспортных судов поступают в распоряжение советского командования. Новый порядок подчинения '
     'упростит морские коммуникации и укрепит обороноспособность всего социалистического содружества.',
     'This morning the Admiralty of [FROM.GetNameDef] received orders to place its fleet under the '
     'command of the Soviet Naval Staff. The order completes a transition long under way. The sailors '
     'have been taught Russian, and the captains have long been conducting joint operations with Soviet '
     'ships.\n\nAll the warships and some of the transport vessels now pass to the Soviet command. The new '
     'chain of command will simplify sea communications and strengthen the defense of the whole socialist '
     'community.'),
    ('pussr.892.a',
     'Начинайте морские маневры!',
     'Begin the naval maneuvers!'),
    ('pussr.893.t',
     'Независимость',
     'Independence'),
    ('pussr.893.d',
     'Страна [FROM.GetNameDef] обрела независимость. Сегодня утром на главной площади столицы подняли '
     'флаг свободного государства, и посмотреть на это вышел, кажется, весь город. Старики снимали шапки, '
     'дети сидели у отцов на плечах.\n\nСоветский Союз поддерживал этот народ, когда независимость казалась '
     'далёкой мечтой. Теперь мечта сбылась: о своей судьбе здесь будут решать сами. В школах вместо '
     'обычного урока географии дети рисуют карту своей страны и старательно выводят на ней её имя.\n\nИз '
     'Москвы отправлена поздравительная телеграмма. Каким путём идти дальше, этот народ выберет сам, а '
     'друзья в Советском Союзе у него всегда найдутся.',
     'Independence has come to [FROM.GetNameDef]. This morning the flag of a free state was raised over '
     'the main square of the capital, and it seemed the whole city had turned out to see it. Old men took '
     "off their caps, and children sat on their fathers' shoulders.\n\nThe Soviet Union stood by this "
     'people when independence seemed a distant dream. Now the dream has come true: from here on, they '
     'will decide their own fate. In the schools, instead of the usual geography lesson, children are '
     'drawing maps of their country and carefully lettering its name across them.\n\nMoscow has sent a '
     'telegram of congratulations. Which road to take from here, the people will choose for themselves, '
     'and they will always have friends in the Soviet Union.'),
    ('pussr.893.a',
     'Добро пожаловать в семью свободных народов!',
     'Welcome to the family of free peoples!'),
    ('pussr.894.t',
     'Народное восстание',
     "A People's Uprising"),
    ('pussr.894.d',
     'В стране [FROM.GetNameDef] народ поднялся против захватчиков. На рассвете загудели заводские гудки, '
     'рабочие остановили станки, и на улицы вышли целые семьи. Женщины достают из сундуков флаги, '
     'спрятанные до лучших времён, и вывешивают их в окнах.\n\nСоветский Союз был рядом с этим народом в '
     'самое тёмное время. Мы помогали тем, кто не смирился, и они знали, что не одни. Сегодня эта надежда '
     'вышла на улицы.\n\nВпереди трудная борьба: захватчик ещё силён, и до победы далеко. Мы хотим мира для '
     'всех народов, но у каждого народа есть право защищать свой дом и самому решать, как в нём жить.',
     'In [FROM.GetNameDef], the people have risen against the occupiers. At dawn the factory whistles '
     'sounded, the workers stopped their machines, and whole families poured into the streets. Women are '
     'taking out of their chests the flags hidden away for better days and hanging them in the '
     'windows.\n\nThe Soviet Union stood beside this people in their darkest hour. We helped those who '
     'would not submit, and they knew they were not alone. Today that hope has taken to the streets.\n\nA '
     'hard struggle lies ahead: the occupier is still strong, and victory is far off. We want peace for '
     'all peoples, but every people has the right to defend its home and to decide for itself how to live '
     'in it.'),
    ('pussr.894.a',
     'Ваше дело правое, победа будет за вами!',
     'Your cause is just, victory will be yours!'),
]))

# The icons of the peoples on the map: a copy for every number of a list (PUSSR_diplomacy.py), so every copy has its texts
_PEOPLE_ROWS = []


def _same(key, text):
    """A copy: the same references in both languages, so there is nothing to translate."""
    _PEOPLE_ROWS.append((key, text, text))


for _i in range(DP.CAND_MAX):
    _c = f'SOV.PUSSR_ci_cand_{_i}'
    _same(f'PUSSR_ci_pick_nation_{_i}', f'$PUSSR_ci_pick_nation$: [?{_c}.GetName]')
    _same(f'PUSSR_ci_pick_nation_{_i}_desc', '$PUSSR_ci_pick_nation_desc$')
    _same(f'PUSSR_ci_cand_arms_tt_{_i}', f'$PUSSR_ci_rm_deliveries$: §Y[?SOV.PUSSR_ci_cand_arms_{_i}|0]§!')
for _i in range(DP.OP_MAX):
    _o = f'SOV.PUSSR_ci_op_{_i}'
    _same(f'PUSSR_ci_op_marker_{_i}', f'$PUSSR_ci_rm_operation$: [?{_o}.GetName]')
    _same(f'PUSSR_ci_op_marker_{_i}_desc', '$PUSSR_ci_rm_operation_desc$')
    _same(f'PUSSR_ci_op_res_tt_{_i}',
          f'$PUSSR_ci_rm_res_avg$: §Y[?SOV.PUSSR_ci_op_res_{_i}|0]%§!, '
          f'$PUSSR_ci_rm_res_target$: §Y[?SOV.PUSSR_ci_op_tgt_{_i}|0]%§!')
    _same(f'PUSSR_ci_op_arms_tt_{_i}',
          '$PUSSR_ci_rm_sent$: ' + ', '.join(f'$PUSSR_ci_rm_w_{_w}$ §Y[?SOV.PUSSR_ci_op_{_w}_{_i}|0]§!'
                                            for _w in ('inf', 'sup', 'art', 'mot', 'trn')))
SECTIONS.append(('Icons of the peoples on the map', _PEOPLE_ROWS))
