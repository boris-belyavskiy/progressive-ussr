"""Texts of the economy direction (focus tree slide "Ветка экономических фокусов - 1", design document on the
economy focuses). The same rules as in PUSSR_loc.py. The Russian descriptions are the author's own.
"""

DEV_LINES = 10  # the developed regions listed in the tooltip of "Investment in Heavy Industry": 2 + 4 + 2 + 2
# the groups of regions chosen beforehand (PUSSR_economy_scripted_effects.txt): name of the array without PUSSR_pick_, size
PICK_GROUPS = [('plan', 1), ('central', 2), ('south', 4), ('ural', 2), ('fareast', 2), ('steel', 2), ('reserves', 3)]

SECTIONS = [
    ('Economy focuses', [
        ('PUSSR_new_economic_theory', 'Новая экономическая теория', 'New Economic Theory'),
        ('PUSSR_new_economic_theory_desc',
         'Опыт первых двух пятилеток наглядно показал неэффективность догматического следования классикам. Чтобы '
         'построить коммунизм, мы должны ставить в приоритет экономическое развитие, а также благосостояние '
         'населения. Если для этого потребуется вернуть частную собственность, мы сделаем это. Для начала мы '
         'легализуем малую частную собственность на средства производства и внутреннюю торговлю. А все '
         'государственные предприятия будут переведены на хозрасчет.',
         'The first two Five-Year Plans have shown plainly that following the classics as dogma does not work. To '
         'build communism we must put economic development and the welfare of the people first. If that means '
         'bringing private property back, we will do it. To begin with, we will legalize small private ownership '
         'of the means of production and domestic trade, and every state enterprise will move to cost accounting.'),
        ('PUSSR_socialist_development_plan', 'План социалистического развития', 'Socialist '
                                                                                                             'Development '
                                                                                                             'Plan'),
        ('PUSSR_socialist_development_plan_desc',
         'Наш новый план построения социализма теперь учитывает отношения между государством, частным капиталом и '
         'иностранными инвесторами. Наши новые принципы экономического развития включают: (1) проверку результатов '
         'на статистических данных, (2) экспериментирование с формами хозяйства на отдельных предприятиях, (3) '
         'поощрение инициативы рыночными способами, (4) рост благосостояния рядового гражданина.',
         'Our new plan for building socialism takes into account the relations between the state, private capital '
         'and foreign investors. Our new principles of economic development are: (1) results checked against '
         'statistics, (2) experiments with forms of enterprise at individual plants, (3) initiative encouraged by '
         'market means, (4) a rising standard of living for the ordinary citizen.'),
        ('PUSSR_ussr_academy_of_sciences', '$SOV_the_ussr_academy_of_sciences$', '$SOV_the_ussr_academy_of_sciences$'),
        ('PUSSR_ussr_academy_of_sciences_desc', '$SOV_the_ussr_academy_of_sciences_desc$',
         '$SOV_the_ussr_academy_of_sciences_desc$'),
        ('PUSSR_privatise_medium_property', 'Приватизация средней промышленности', 'Privatize '
                                                                                                                    'Medium '
                                                                                                                    'Industry'),
        ('PUSSR_privatise_medium_property_desc',
         'Мы приватизируем средние предприятия и позволим частным владельцам создавать новые предприятия среднего '
         'размера. Каждое среднее предприятие, включая государственные, обязано иметь фабричные комитеты.',
         'We will privatize medium-sized enterprises and let private owners found new ones of that size. Every '
         'medium-sized enterprise, state-owned ones included, must have factory committees.'),
        ('PUSSR_abolish_kolkhozes', 'Упразднение колхозов', 'Abolish the Collective Farms'),
        ('PUSSR_abolish_kolkhozes_desc',
         'Мы полностью упраздняем колхозы: крестьяне могут работать на личных фермерских хозяйствах, '
         'организовывать фирмы и кооперативы, а также работать на государственные совхозы. Совхозы работают по '
         'принципам рынка, работники получают зарплату и могут наниматься и увольняться на общих основаниях. '
         'Совхозы-гиганты и машинно-тракторные станции обеспечат рост производительности труда и помогут навсегда '
         'победить голод.',
         'We abolish the collective farms altogether: peasants may farm for themselves, set up firms and '
         'cooperatives, or work for the state farms. The state farms run on market principles: their workers earn '
         'wages and are hired and dismissed like anyone else. Giant state farms and Machine and Tractor Stations '
         'will raise the productivity of labor and help to defeat hunger for good.'),
        ('PUSSR_reorganise_gosplan', 'Реорганизовать Госплан', 'Reorganize Gosplan'),
        ('PUSSR_reorganise_gosplan_desc',
         'Первые две пятилетки Госплан определял планы для всех предприятий в экономике. С переходом к новой форме '
         'социалистической экономики его задача – прогнозировать результаты деятельности предприятий, '
         'моделировать эффекты от вводимых реформ и планов государственных учреждений, а также разрабатывать планы '
         'государственного инвестирования, определять, какой эффект должны давать налоги и субсидии для достижения целевых '
         'показателей экономического и социального развития, заданных Политбюро.',
         'During the first two Five-Year Plans Gosplan set the plan of every enterprise in the economy. In the new '
         'socialist economy its task is to forecast what enterprises will achieve, to model the effects of reforms '
         'and of the plans of state bodies, to draw up plans of state investment and to decide what effect '
         'taxes and subsidies should have to reach the economic and social goals set by the Politburo.'),
        ('PUSSR_national_academies', '$SOV_national_academies_of_sciences$', '$SOV_national_academies_of_sciences$'),
        ('PUSSR_national_academies_desc', '$SOV_national_academies_of_sciences_desc$',
         '$SOV_national_academies_of_sciences_desc$'),
        ('PUSSR_auction_ownership', 'Аукционное владение и налогообложение', 'Auction Ownership and Taxation'),
        ('PUSSR_auction_ownership_desc',
         'Землю нельзя покупать, но можно арендовать. Вся коммерческая частная собственность и вся аренда земли '
         'будут постоянно находиться в состоянии аукциона. Собственник (или арендатор земли) комбинирует '
         'собственность в единый лот и назначает цену. По этой цене рассчитывается государственный налог, а любой '
         'желающий может подать заявку на выкуп лота по установленной цене. Собственник (или арендатор земли) будет '
         'обязан либо продать лот по заявленной цене, либо увеличить стоимость. Исключение из аукциона '
         'составят малые подсобные хозяйства и предприятия – так мы защитим простых граждан и обеспечим '
         'справедливое налогообложение капиталистов.',
         'Land cannot be bought, only leased. All commercial private property and every lease of land will be up '
         'for auction at all times. The owner (or the leaseholder) combines the property into a single lot and '
         'names its price. The state tax is reckoned from that price, and anyone may bid to buy the lot for that '
         'amount. The owner must then either sell at the declared price or raise it. Small household plots and '
         'small businesses are exempt from the auction - this way we protect ordinary citizens and tax the '
         'capitalists fairly.'),
    ]),
    ('Economy focuses, slides 2 and 3', [
        # as in vanilla: the vanilla names and descriptions
        ('PUSSR_modernise_railways', '$SOV_improve_railway_network$', '$SOV_improve_railway_network$'),
        ('PUSSR_modernise_railways_desc', '$SOV_improve_railway_network_desc$', '$SOV_improve_railway_network_desc$'),
        ('PUSSR_steel_casting', '$SOV_steel_casting_industry$', '$SOV_steel_casting_industry$'),
        ('PUSSR_steel_casting_desc', '$SOV_steel_casting_industry_desc$', '$SOV_steel_casting_industry_desc$'),
        ('PUSSR_synthetic_rubber', '$SOV_synthetic_rubber$', '$SOV_synthetic_rubber$'),
        ('PUSSR_synthetic_rubber_desc', '$SOV_synthetic_rubber_desc$', '$SOV_synthetic_rubber_desc$'),
        ('PUSSR_oil_production', '$SOV_oil_production$', '$SOV_oil_production$'),
        ('PUSSR_oil_production_desc', '$SOV_oil_production_desc$', '$SOV_oil_production_desc$'),
        ('PUSSR_state_reserves', '$SOV_increase_state_reserves$', '$SOV_increase_state_reserves$'),
        ('PUSSR_state_reserves_desc', '$SOV_increase_state_reserves_desc$', '$SOV_increase_state_reserves_desc$'),
        # new focuses: names from the slides; descriptions of the investment, the pay and the large privatisation
        # are the author's own, the four development focuses are written by the agent
        ('PUSSR_central_development', 'Центральное развитие', 'Central Development'),
        ('PUSSR_central_development_desc',
         'Великороссия остается сердцем нашей промышленности. Новые дороги, площадки и коммуникации позволят '
         'предприятиям центра и северо-запада расти без тесноты и перебоев.',
         'Great Russia remains the heart of our industry. New roads, sites and utilities will let the enterprises '
         'of the center and the northwest grow without crowding or disruption.'),
        ('PUSSR_southern_development', 'Южное развитие', 'Southern Development'),
        ('PUSSR_southern_development_desc',
         'Украина и Кавказ дают стране хлеб, уголь, металл и нефть. Мы свяжем южные регионы надежными дорогами и '
         'подготовим в них места для новых производств.',
         'Ukraine and the Caucasus give the country bread, coal, metal and oil. We will tie the southern regions '
         'together with reliable roads and prepare sites there for new industry.'),
        ('PUSSR_ural_development', 'Развитие Урала', 'Development of the Urals'),
        ('PUSSR_ural_development_desc',
         'Урал — опорный край державы. Вложения в его дороги и строительные площадки сделают нашу промышленность '
         'менее уязвимой и приблизят заводы к сырью.',
         'The Urals are the mainstay of the country. Investment in their roads and building sites will make our '
         'industry less exposed and bring the plants closer to the raw materials.'),
        ('PUSSR_far_east_development', 'Развитие Дальнего Востока', 'Development of the Far East'),
        ('PUSSR_far_east_development_desc',
         'Дальний Восток не должен оставаться окраиной. Дороги и новые стройки привлекут туда людей и капитал и '
         'укрепят наши позиции на Тихом океане.',
         'The Far East must not remain a backwater. Roads and new building sites will draw people and capital there '
         'and strengthen our position on the Pacific.'),
        ('PUSSR_heavy_industry_investment', 'Инвестиции в тяжелую промышленность', 'Investment in Heavy Industry'),
        ('PUSSR_heavy_industry_investment_desc',
         'В регионах уже подготовлена инфраструктура, а из училищ и вузов выпускаются квалифицированные кадры. '
         'Теперь мы перейдем к строительству фабрик и заводов. Проект Госплана включает стройки по целостным '
         'цепочкам добавленной стоимости: от обработки ресурсов до изготовления станков и товаров народного '
         'потребления. Для ускорения сроков план включает закупку иностранного оборудования.',
         'The regions now have their infrastructure, and the technical schools and universities are turning out '
         'skilled people. Next, we move on to building factories and plants. The Gosplan project covers whole '
         'value chains: from the processing of raw materials to the making of machine tools and consumer goods. To '
         'save time, the plan includes buying equipment abroad.'),
        ('PUSSR_performance_wages', 'Зарплаты госслужащих пропорционально результату',
         'Performance Pay for Civil Servants'),
        ('PUSSR_performance_wages_desc',
         'Логика диалектического материализма подсказывает, что труд каждого, включая высших руководителей и '
         'народных избранников, должен вознаграждаться пропорционально результату. Госплан и комитеты Верховного Совета '
         'будут готовить модель инерционного развития страны в начале каждого нового созыва и срока службы. Затем '
         'чиновники и коллективы будут готовить планы развития на срок своих полномочий сверх инерционного. В конце '
         'срока независимые оценщики будут сравнивать результат с инерционным сценарием и награждать исполнителей '
         'пропорционально результату. Верховный Совет будет оценивать деятельность Политбюро и наоборот, но лишь '
         'на 50% от награды. Вторые 50% награды будут решаться на народном голосовании вместе с выбором нового '
         'созыва депутатов.',
         'The logic of dialectical materialism suggests that labor should be rewarded in proportion to its result. '
         'That includes the highest leaders and the elected representatives of the people. At the start of every '
         'new convocation and term of office Gosplan and the committees of the Supreme Soviet will model how the '
         'country would develop by inertia. Officials and work collectives will then draw up plans for their term '
         'that go beyond it. At the end of the term independent assessors will compare the result with the '
         'inertial scenario and reward those who did the work in proportion to what they achieved. The Supreme '
         'Soviet will assess the Politburo and vice versa, but only for 50% of the reward. The other 50% will be '
         'decided by popular vote, together with the election of the new convocation of deputies.'),
        ('PUSSR_privatise_large_industry', 'Приватизация крупной промышленности', 'Privatize '
                                                                                                                   'Large '
                                                                                                                   'Industry'),
        ('PUSSR_privatise_large_industry_desc',
         'Наше народное хозяйство сильно окрепло, методы управления подтвердили свою эффективность. Пришло время '
         'приватизировать крупную промышленность. На каждом крупном предприятии действуют те же требования к '
         'наличию фабричных комитетов и распределению части прибыли среди работников. Кроме того, у государства '
         'по профильным министерствам сохраняется доля в каждом крупном предприятии, а также право голоса и вета в '
         'совете директоров. Разумеется, некоторые стратегически важные и секретные предприятия остаются под полным '
         'контролем государства.',
         'Our economy has grown much stronger, and our methods of management have proved their worth. The time has '
         'come to privatize large industry. Every large enterprise is bound by the same requirements: it must have '
         'factory committees and share out part of the profit among its workers. The state, through the ministry '
         'concerned, also keeps a share in every large enterprise, with a vote and a veto on its board of '
         'directors. Naturally, some strategically important and secret enterprises remain wholly in the hands of '
         'the state.'),
        ('PUSSR_hydropower', 'Развитие гидроэнергетики', 'Development of Hydropower'),
        ('PUSSR_hydropower_desc',
         'Великие реки страны текут без пользы. Мы перегородим Волгу, Днепр и Дон плотинами, построим '
         'гидроэлектростанции и водохранилища: дешёвая энергия придёт на заводы, а вода — на засушливые поля юга.',
         'The great rivers of the country flow to no purpose. We will dam the Volga, the Dnieper and the Don and '
         'build hydroelectric stations and reservoirs: cheap energy will reach the factories, and water will reach '
         'the dry fields of the south.'),
        ('PUSSR_hydropower_idea', 'Гидроэнергетика', 'Hydropower'),
        ('PUSSR_hydropower_idea_desc',
         'Плотины на Волге, Днепре и Дону дают стране дешёвую энергию, а полям — воду.',
         'The dams on the Volga, the Dnieper and the Don give the country cheap energy and the fields water.'),
    ]),
    ('Socialist economy and its plan', [
        ('PUSSR_socialist_economy', 'Социалистическая экономика', 'Socialist Economy'),
        ('PUSSR_socialist_economy_desc',
         'Малая частная собственность на средства производства и внутренняя торговля разрешены, а государственные '
         'предприятия переведены на хозрасчет. Это единственный закон об экономике нашей страны.',
         'Small private ownership of the means of production and domestic trade are legal, and state enterprises '
         'run on cost accounting. This is the only economy law of our country.'),
        # the line of the conditions of the trade laws Limited Exports and Closed Economy (build.py, patch_trade_laws); the
        # words are those of the vanilla line TRIGGER_HAS_IDEA_ECONOMY
        ('PUSSR_socialist_economy_law_tt', 'Есть хозяйственное законодательство §H$PUSSR_socialist_economy$§!',
         'Has economy law §H$PUSSR_socialist_economy$§!'),
        ('PUSSR_development_plan', '$PUSSR_socialist_development_plan$', '$PUSSR_socialist_development_plan$'),
        ('PUSSR_development_plan_desc', '$PUSSR_socialist_development_plan_desc$',
         '$PUSSR_socialist_development_plan_desc$'),
        # the focus tooltips: the lines of the vanilla five year plan tooltips
        ('PUSSR_plan_replaces_fyp_tt',
         'Замена: §Y$SOV_second_five_year_plan_dynamic_modifier$§! на §Y$PUSSR_development_plan$§!\n'
         'Затраты на промышленный концерн: §G-15%§!',
         'Replaces §Y$SOV_second_five_year_plan_dynamic_modifier$§! with §Y$PUSSR_development_plan$§!\n'
         'Industrial Concern Cost: §G-15%§!'),
        # the regions are chosen beforehand: the names come from [SOV.PUSSR_GetPick...] (PUSSR_economy_scripted_loc.txt)
        ('PUSSR_plan_new_factory_tt',
         'В регионе [SOV.PUSSR_GetPickPlan]: §G+1§! ячейка для строительства и §G+1§! гражданская фабрика',
         'In [SOV.PUSSR_GetPickPlan]: §G+1§! Building Slot and §G+1§! Civilian Factory'),
        ('PUSSR_plan_intro', '§Y$PUSSR_development_plan$§! изменится на:', 'Modify §Y$PUSSR_development_plan$§! by:'),
        ('PUSSR_plan_privatisation_tt',
         '$PUSSR_plan_intro$\nСкорость строительства: §G+10%§!\nМаксимум фабрик в регионе: §G+10%§!',
         '$PUSSR_plan_intro$\nConstruction Speed: §G+10%§!\nMax Factories in a State: §G+10%§!'),
        ('PUSSR_plan_kolkhozes_tt',
         '$PUSSR_plan_intro$\nФабрики, производящие товары народного потребления: §G-5%§!',
         '$PUSSR_plan_intro$\nConsumer Goods Factories: §G-5%§!'),
        ('PUSSR_plan_auction_tt',
         '$PUSSR_plan_intro$\n£prod_eff_cap Макс. эффективность производства: §G+10%§!\n'
         'Объем заводского производства: §G+10%§!\nПроизводительность верфи: §G+10%§!',
         '$PUSSR_plan_intro$\n£prod_eff_cap Production Efficiency Cap: §G+10%§!\n'
         'Factory Output: §G+10%§!\nDockyard Output: §G+10%§!'),
        ('PUSSR_plan_wages_tt',
         '$PUSSR_plan_intro$\n£prod_eff Рост эффективности производства: §G+5%§!',
         '$PUSSR_plan_intro$\n£prod_eff Production Efficiency Growth: §G+5%§!'),
        ('PUSSR_plan_large_privatisation_tt',
         '$PUSSR_plan_intro$\nФабрики, производящие товары народного потребления: §G-5%§!\n'
         'Ресурсы на продажу: §G-20%§!',
         '$PUSSR_plan_intro$\nConsumer Goods Factories: §G-5%§!\nResources to Market: §G-20%§!'),
        # regional development: the regions that the focus builds in (the author, 5 December: the name of the
        # region that the game has chosen, not "random")
        ('PUSSR_develop_central_tt', '[SOV.PUSSR_GetBlockCentral]', '[SOV.PUSSR_GetBlockCentral]'),
        ('PUSSR_develop_southern_tt', '[SOV.PUSSR_GetBlockSouth]', '[SOV.PUSSR_GetBlockSouth]'),
        ('PUSSR_develop_ural_tt', '[SOV.PUSSR_GetBlockUral]', '[SOV.PUSSR_GetBlockUral]'),
        ('PUSSR_develop_far_east_tt', '[SOV.PUSSR_GetBlockFarEast]', '[SOV.PUSSR_GetBlockFarEast]'),
        ('PUSSR_heavy_investment_tt',
         # the words of the vanilla SOV_expand_shipbuilding_plants_tt (the author, 9 December, 00-2)
         'Добавляет §Yячейку для строительства§! и §Yгражданскую фабрику§! в каждый регион, получивший развитие предыдущими '
         'фокусами.'
         + ''.join(f'[SOV.PUSSR_GetDevLine{i}]' for i in range(DEV_LINES)),
         'Adds a §YBuilding Slot§! and a §YCivilian Factory§! to every state developed by the previous '
         'focuses.[SOV.PUSSR_GetDevLine0][SOV.PUSSR_GetDevLine1][SOV.PUSSR_GetDevLine2][SOV.PUSSR_GetDevLine3][SOV.PUSSR_GetDevLine4][SOV.PUSSR_GetDevLine5][SOV.PUSSR_GetDevLine6][SOV.PUSSR_GetDevLine7][SOV.PUSSR_GetDevLine8][SOV.PUSSR_GetDevLine9]'),
        # the decision of the academies (the author, 9 December, 4-2)
        ('PUSSR_invite_research_group', 'Пригласить в группу совместных исследований',
         'Invite to the Joint Research Group'),
        ('PUSSR_invite_research_group_desc',
         'Союзники по альянсу ещё не вошли в нашу группу совместных исследований академий наук. Пригласим их: '
         'исследования участников группы пойдут быстрее.',
         'Our faction allies have not yet joined our joint research group of the academies of sciences. Let us '
         'invite them: research will go faster for every member of the group.'),
        ('PUSSR_invite_research_group_tt',
         'Все страны нашего альянса вступят в группу совместных исследований академий наук',
         'Every country in our faction joins the joint research group of the academies of sciences'),
        # the condition on the factories (the author, 9 December, 4-1 and 00-4): the number, and how many there are now;
        # (the vanilla form of such a line: nsb_focus_l_russian.yml, "... (now [?ROOT.num_of_controlled_factories])")
        *[(f'PUSSR_need_factories_{n}_tt',
           f'Не менее §Y{n}§! фабрик (сейчас §Y[?SOV.num_of_owned_factories|0]§!)',
           f'At least §Y{n}§! Factories (now §Y[?SOV.num_of_owned_factories|0]§!)')
          for n in (100, 110, 120, 130, 140, 150, 170, 190)],
        ('PUSSR_steel_states_tt',
         'В регионах [SOV.PUSSR_GetPickSteel]: ячейка для строительства §G+1§!, гражданская фабрика §G+1§!, сталь §G+5§!',
         'In [SOV.PUSSR_GetPickSteel]: §G+1§! Building Slot, §G+1§! Civilian Factory and §G+5§! Steel'),
        ('PUSSR_reserves_states_tt',
         'В регионах [SOV.PUSSR_GetPickReserves]: ячейка для строительства §G+1§!, §Yтопливное хранилище§! §G+1§!',
         'In [SOV.PUSSR_GetPickReserves]: §G+1§! Building Slot and §G+1§! §YFuel Silo§!'),
        # no region fits (the text of an empty group, never met in a normal game)
        ('PUSSR_pick_none', '§Rнет подходящего§!', '§Rnone suitable§!'),
    ] + [  # the names: PUSSR_pick_<group>_<n regions> - n names in a row, as the arrays of the scripted texts
        (f'PUSSR_pick_{key}_{n}',
         ', '.join(f'§Y[?SOV.PUSSR_pick_{key}^{i}.GetName]§!' for i in range(n)),
         ', '.join(f'§Y[?SOV.PUSSR_pick_{key}^{i}.GetName]§!' for i in range(n)))
        for key, size in PICK_GROUPS for n in range(1, size + 1)
    ] + [  # the tooltips of the regional development in the manner of the vanilla "Develop the Urals": the name of each
        # region and under it the lines of the effect, with the words of the game (EFFECT_ADD_BUILDING_CONSTRUCTION_INSTANT,
        # EFFECT_ADD_EXTRA_STATE_SHARED_BUILDING_SLOTS); PUSSR_block_<group>_<n regions>, called by PUSSR_GetBlock<Group>
        (f'PUSSR_block_{key}_{n}',
         '\n'.join(f'§Y[?SOV.PUSSR_pick_{key}^{i}.GetName]§!:\n    Будет получено §G+1§! ед. сооружения §YИнфраструктура§!.\n'
                    f'    Будет добавлено ячеек для строительства: §G1§!.' for i in range(n)),
         '\n'.join(f'§Y[?SOV.PUSSR_pick_{key}^{i}.GetName]§!:\n    Add §G+1§! §YInfrastructure§!.\n'
                    f'    Add §G1§! Building Slots.' for i in range(n)))
        for key, size in (('central', 2), ('south', 4), ('ural', 2), ('fareast', 2)) for n in range(1, size + 1)
    ] + [  # the developed regions, one line each (the tooltip of "Investment in Heavy Industry")
        (f'PUSSR_dev_line_{i}', f'\n§Y[?SOV.PUSSR_developed^{i}.GetName]§!',
         f'\n§Y[?SOV.PUSSR_developed^{i}.GetName]§!') for i in range(DEV_LINES)
    ]),
]
