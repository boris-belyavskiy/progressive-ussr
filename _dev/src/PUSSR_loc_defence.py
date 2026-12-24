"""Texts of the defence industry direction (focus tree slides "Ветка оборонных фокусов - 1" and "- 2", slide
"Ветка политических фокусов 3", design document "Оборонные фокусы и решения"). The same rules as in PUSSR_loc.py.
Focuses that copy a vanilla one take its name and description ($KEY$); the texts that are ours are written here
(the descriptions are the agent's: the author's slides give effects only).
"""

SECTIONS = [
    ('Defence industry focuses', [
        ('PUSSR_defence_commissariat', '$SOV_found_the_pcdi$', '$SOV_found_the_pcdi$'),
        ('PUSSR_defence_commissariat_desc', '$SOV_found_the_pcdi_desc$', '$SOV_found_the_pcdi_desc$'),
        ('PUSSR_defence_commissariat_tt',
         'Добавляется §Y$SOV_defense_industry_dynamic_modifier$§!, что даст (£PUSSR_prod_eff_ret сохранение '
         'эффективности производства: §G+5%§!) \n'
         '$modifier_production_speed_anti_air_building_factor$: §G+10%§!\n$modifier_production_speed_radar_station_factor$: §G+10%§!\n$modifier_production_speed_air_base_factor$: §G+10%§!\n$modifier_production_speed_bunker_factor$: §G+10%§!\n$modifier_production_speed_coastal_bunker_factor$: §G+10%§!\n\n',
         'Add §Y$SOV_defense_industry_dynamic_modifier$§!, which grants (£PUSSR_prod_eff_ret Production Efficiency '
         'Retention: §G+5%§!) \n'
         '$modifier_production_speed_anti_air_building_factor$: §G+10%§!\n$modifier_production_speed_radar_station_factor$: §G+10%§!\n$modifier_production_speed_air_base_factor$: §G+10%§!\n$modifier_production_speed_bunker_factor$: §G+10%§!\n$modifier_production_speed_coastal_bunker_factor$: §G+10%§!\n\n'),
        ('PUSSR_signals_supply_directorate', 'Главк Связи и Снабжения', 'Main Directorate of Signals and Supply'),
        ('PUSSR_signals_supply_directorate_desc',
         'Лучшие танки и пушки бесполезны, если к ним не доходят снаряды, бензин и приказы. Мы создадим единое '
         'управление, которое возьмёт на себя связь и снабжение войск: радиостанции в каждом штабе, склады на '
         'каждой станции, колонны грузовиков по расписанию.',
         'The best tanks and guns are useless if shells, fuel and orders do not reach them. We will create a '
         'single directorate to take charge of the signals and supply of the troops: a radio set at every '
         'headquarters, a depot at every station, columns of trucks on a timetable.'),
        ('PUSSR_signals_supply_tt',
         '$SOV_modify_defense_industry_ns_intro$ \n$MODIFIER_SUPPLY_CONSUMPTION_FACTOR$: §G-5%§! '
         '\n$MODIFIER_ARMY_FUEL_CONSUMPTION_FACTOR$: §G-5%§! \n$PUSSR_defence_line_reliability$ '
         '\n$MODIFIER_OUT_OF_SUPPLY_FACTOR$: §G-10%§!\n',
         '$SOV_modify_defense_industry_ns_intro$ \n$MODIFIER_SUPPLY_CONSUMPTION_FACTOR$: §G-5%§! '
         '\n$MODIFIER_ARMY_FUEL_CONSUMPTION_FACTOR$: §G-5%§! \n$PUSSR_defence_line_reliability$ '
         '\n$MODIFIER_OUT_OF_SUPPLY_FACTOR$: §G-10%§!\n'),
        # the author, 13 December: the name is "Главк Машиностроения" as first meant (not the vanilla name, which turns
        # into "Министерство" later); the description stays the vanilla one
        ('PUSSR_machine_building_directorate', 'Главк Машиностроения', 'Main Directorate of '
                                                                                          'Machine Building'),
        ('PUSSR_machine_building_directorate_desc', '$SOV_pc_of_mechanical_engineering_desc$',
         '$SOV_pc_of_mechanical_engineering_desc$'),
        ('PUSSR_machine_building_tt',
         '$SOV_modify_defense_industry_ns_intro$ \n£PUSSR_prod_eff_ret $MODIFIER_LINE_CHANGE_PRODUCTION_EFFICIENCY_FACTOR$: §G+5%§!\n',
         '$SOV_modify_defense_industry_ns_intro$ \n£PUSSR_prod_eff_ret $MODIFIER_LINE_CHANGE_PRODUCTION_EFFICIENCY_FACTOR$: §G+5%§!\n'),
        ('PUSSR_land_facility_gorky_tt',
         'В Горьком строится §Yэкспериментальный комплекс наземной войны§!, если там нет другого комплекса\n',
         'A §YLand Warfare Facility§! is built in Gorky if there is no other Experimental Facility there\n'),
        ('PUSSR_military_engineering_university', '$SOV_military_engineering_university$',
         '$SOV_military_engineering_university$'),
        ('PUSSR_military_engineering_university_desc', '$SOV_military_engineering_university_desc$',
         '$SOV_military_engineering_university_desc$'),
        ('PUSSR_superior_war_machines', '$SOV_superior_war_machines$', '$SOV_superior_war_machines$'),
        ('PUSSR_superior_war_machines_desc', '$SOV_superior_war_machines_desc$', '$SOV_superior_war_machines_desc$'),
        ('PUSSR_defence_tank_cost_tt',
         '$SOV_modify_defense_industry_ns_intro$ \n$PUSSR_defence_line_tank_cost$\n',
         '$SOV_modify_defense_industry_ns_intro$ \n$PUSSR_defence_line_tank_cost$\n'),
        # focus 51: the production cost of the transport (the author, 23 December)
        ('PUSSR_defence_transport_cost_tt',
         '$SOV_modify_defense_industry_ns_intro$ \n$PUSSR_defence_line_transport_cost$\n',
         '$SOV_modify_defense_industry_ns_intro$ \n$PUSSR_defence_line_transport_cost$\n'),
        # focus 46: the trait of GAZ (the author, 23 December: the tooltip speaks of GAZ, not of the spirit)
        ('PUSSR_gaz_trait_tt',
         '§Y$SOV_gaz_organization$§! получает новую черту §Y$PUSSR_mio_trait_transport_resources$§!:\n'
         '$BONUS_PRODUCTION_RESOURCE_NEED_FACTOR$ для грузовиков и бронетранспортёров: §G-10%§!\n',
         '§Y$SOV_gaz_organization$§! gains the new trait §Y$PUSSR_mio_trait_transport_resources$§!:\n'
         '$BONUS_PRODUCTION_RESOURCE_NEED_FACTOR$ of trucks and mechanized equipment: §G-10%§!\n'),
        ('PUSSR_mio_trait_transport_resources', 'Экономия сырья на транспорте',
         'Resource-Saving Transport Production'),
        ('PUSSR_means_to_wage_war', '$SOV_the_means_to_wage_war$', '$SOV_the_means_to_wage_war$'),
        ('PUSSR_means_to_wage_war_desc', '$SOV_the_means_to_wage_war_desc$', '$SOV_the_means_to_wage_war_desc$'),
        ('PUSSR_experts_in_camouflage', '$SOV_experts_in_camouflage$', '$SOV_experts_in_camouflage$'),
        ('PUSSR_experts_in_camouflage_desc', '$SOV_experts_in_camouflage_desc$', '$SOV_experts_in_camouflage_desc$'),
        ('PUSSR_theatre_adaptation', 'Адаптация к театру военных действий', 'Adaptation '
                                                                                                           'to the '
                                                                                                           'Theater '
                                                                                                           'of War'),
        ('PUSSR_theatre_adaptation_desc', '$SOV_an_adaptable_army_desc$', '$SOV_an_adaptable_army_desc$'),
        # the author, 9 December, 00-3 and 00-4: the words, and how many stand there now (build.py counts battalions,
        # a battalion is about a thousand men)
        ('PUSSR_cold_regions_troops_tt',
         'В холодных регионах размещено не менее §Y100 тыс.§! солдат в дивизиях на поле боя (сейчас '
         '§Y[SOV.PUSSR_GetColdTroopsNow]§! тыс.)',
         'At least §Y100 thousand§! soldiers in divisions are deployed on the battlefield in the cold regions (now '
         '§Y[SOV.PUSSR_GetColdTroopsNow]§! thousand)'),
        ('PUSSR_hot_regions_troops_tt',
         'В жарких регионах размещено не менее §Y100 тыс.§! солдат в дивизиях на поле боя (сейчас '
         '§Y[SOV.PUSSR_GetHotTroopsNow]§! тыс.)',
         'At least §Y100 thousand§! soldiers in divisions are deployed on the battlefield in the hot regions (now '
         '§Y[SOV.PUSSR_GetHotTroopsNow]§! thousand)'),
        *[(f'PUSSR_troops_k_{n}', str(n), str(n)) for n in range(0, 101, 10)],
        ('PUSSR_soviet_artillery', '$SOV_soviet_artillery$', '$SOV_soviet_artillery$'),
        ('PUSSR_soviet_artillery_desc', '$SOV_soviet_artillery_desc$', '$SOV_soviet_artillery_desc$'),
        ('PUSSR_mortar_directorate', '$SOV_pc_of_mortar_armament$', '$SOV_pc_of_mortar_armament$'),
        ('PUSSR_mortar_directorate_desc', '$SOV_pc_of_mortar_armament_desc$', '$SOV_pc_of_mortar_armament_desc$'),
        ('PUSSR_tankograd', '$SOV_development_of_tankograd$', '$SOV_development_of_tankograd$'),
        ('PUSSR_tankograd_desc', '$SOV_development_of_tankograd_desc$', '$SOV_development_of_tankograd_desc$'),
        ('PUSSR_closed_cities_network', 'Сеть закрытых городов', 'Closed City Network'),
        ('PUSSR_closed_cities_network_desc',
         'Работа над самыми сложными задачами требует тишины, снабжения и людей, которым можно доверять. Мы '
         'построим сеть закрытых городов: каждый со своими лабораториями, жильём и охраной, а все вместе они '
         'позволят вести ещё одно исследование одновременно.',
         'Work on the hardest problems calls for quiet, supplies and people who can be trusted. We will build a '
         'network of closed cities, each with its own laboratories, housing and guards, and together they will let '
         'us run one more research project at a time.'),
        ('PUSSR_atomic_bomb_project', '$SOV_soviet_atomic_bomb_project$', '$SOV_soviet_atomic_bomb_project$'),
        ('PUSSR_atomic_bomb_project_desc', '$SOV_soviet_atomic_bomb_project_desc$',
         '$SOV_soviet_atomic_bomb_project_desc$'),
        ('PUSSR_no_time_for_peace', '$SOV_no_time_for_peace$', '$SOV_no_time_for_peace$'),
        ('PUSSR_no_time_for_peace_desc', '$SOV_no_time_for_peace_desc$', '$SOV_no_time_for_peace_desc$'),
        ('PUSSR_no_time_for_peace_tt',
         '$SOV_modify_defense_industry_ns_intro$ \n$MODIFIER_NUCLEAR_PRODUCTION_FACTOR$: §G+15%§! '
         '\n$modifier_production_speed_radar_station_factor$: §G+10%§! '
         '\n$modifier_production_speed_rocket_site_factor$: §G+10%§! '
         '\n$modifier_production_speed_nuclear_reactor_factor$: §G+10%§!\n',
         '$SOV_modify_defense_industry_ns_intro$ \n$MODIFIER_NUCLEAR_PRODUCTION_FACTOR$: §G+15%§! '
         '\n$modifier_production_speed_radar_station_factor$: §G+10%§! '
         '\n$modifier_production_speed_rocket_site_factor$: §G+10%§! '
         '\n$modifier_production_speed_nuclear_reactor_factor$: §G+10%§!\n'),
        ('PUSSR_northern_logistics', 'Логистика Севера', 'Logistics of the North'),
        ('PUSSR_northern_logistics_desc',
         'Порты, лес и никель Севера связаны с остальной страной единственной веткой Мурманской дороги. Мы '
         'усилим её, проложим подъездные пути, создадим узел снабжения и прикроем Мурманск зенитной обороной.',
         'The ports, timber and nickel of the North are tied to the rest of the country by a single branch of the '
         'Murmansk railway. We will strengthen it, lay spur lines, set up a supply hub and cover Murmansk with '
         'anti-air defenses.'),
        ('PUSSR_far_east_logistics', 'Логистика Дальнего Востока', 'Logistics of the Far East'),
        ('PUSSR_far_east_logistics_desc',
         'По Транссибу на восток идут эшелоны с пополнением для гарнизонов Приамурья и грузы для Тихоокеанского '
         'флота. Мы увеличим пропускную способность магистрали, построим узел снабжения в Албазино и соединим '
         'Хабаровск железной дорогой с новой морской базой на побережье. От сибирских станций проложим ветки к '
         'Кызылу и Улан-Батору.',
         'Troop trains for the garrisons of the Amur region and cargo for the Pacific Fleet roll east along the '
         'Trans-Siberian. We will raise the capacity of the main line, build a supply hub at Albazino and link '
         'Khabarovsk by rail with a new naval base on the coast. From the Siberian stations branches will run on '
         'to Kyzyl and Ulaanbaatar.'),
        # one line per road, with its small links (the author, 10 December), in the format of EFFECT_BUILD_RAILWAY
        *[(f'PUSSR_rail_{_k}_tt', f'Построить железную дорогу «§Y{_ru}§!» §Y{_lvl}§!-го уровня.',
           f'Build a level §Y{_lvl}§! railway from §Y{_from}§! to {"the " if _to == "coast" else ""}§Y{_to}§!.')
          for _k, _ru, _from, _to, _lvl in (
              ('volkhov_murmansk', 'Волхов—Мурманск', 'Volkhov', 'Murmansk', 2),
              ('khabarovsk_coast', 'Хабаровск—побережье', 'Khabarovsk', 'coast', 1),  # "the" stands outside the colour
              ('bratsk_tuva', 'Братск—Танну-Тува', 'Bratsk', 'Tannu Tuva', 1),
              ('buryatia_ulan_bator', 'Бурятия—Улан-Батор', 'Buryatia', 'Ulaanbaatar', 1),
              ('krasnoyarsk_irkutsk', 'Красноярск—Иркутск', 'Krasnoyarsk', 'Irkutsk', 2),
              ('chita_birobidzhan', 'Чита—Биробиджан', 'Chita', 'Birobidzhan', 2),
              ('tashkent_alma_ata', 'Ташкент—Алма-Ата', 'Tashkent', 'Alma-Ata', 1),
              ('omsk_semipalatinsk', 'Омск—Семипалатинск', 'Omsk', 'Semipalatinsk', 1))],
        # roads within one region, as EFFECT_BUILD_RAILWAY_IN_STATE
        ('PUSSR_rail_onega_tt', 'Построить железную дорогу §Y1§!-го уровня в регионе §YОнега§!.',
         'Build a level §Y1§! railway in §YOnega§!.'),
        ('PUSSR_rail_ashkhabad_tt', 'Построить железную дорогу §Y1§!-го уровня в регионе §YАшхабад§!.',
         'Build a level §Y1§! railway in §YAshkhabad§!.'),
        ('PUSSR_central_asia_logistics', 'Логистика Центральной Азии', 'Logistics of Central Asia'),
        ('PUSSR_central_asia_logistics_desc',
         'Хлопок, нефть и руда Центральной Азии должны идти на запад быстрее, а войска на южных рубежах — получать '
         'всё необходимое. Мы построим узлы снабжения, проложим железные дороги в Туркмении, Узбекистане, Киргизии '
         'и Казахстане и укрепим их связь с Сибирью.',
         'The cotton, oil and ore of Central Asia must travel west faster, and the troops on the southern borders '
         'must receive everything they need. We will build supply hubs, lay railways in Turkmenia, Uzbekistan, '
         'Kirghizia and Kazakhstan and tie them more closely to Siberia.'),
        ('PUSSR_three_facilities_tt', 'Построено не менее §Y3§! экспериментальных комплексов',
         'At least §Y3§! experimental facilities are built'),
        ('PUSSR_merge_plants', '$SOV_merge_tank_and_materiel_plants$', '$SOV_merge_tank_and_materiel_plants$'),
        ('PUSSR_merge_plants_desc', '$SOV_merge_tank_and_materiel_plants_desc$',
         '$SOV_merge_tank_and_materiel_plants_desc$'),
    ]),
    ('Defence industry spirit', [
        ('PUSSR_defence_industry_dynamic_modifier', '$SOV_defense_industry_dynamic_modifier$',
         '$SOV_defense_industry_dynamic_modifier$'),
        ('PUSSR_defence_industry_eq_dynamic_modifier', '$SOV_defense_industry_dynamic_modifier$',
         '$SOV_defense_industry_dynamic_modifier$'),
        # the equipment lines of the spirit (the hidden ideas), PUSSR_defence_scripted_loc.txt
        ('PUSSR_defence_equipment_tt',
         '[SOV.PUSSR_GetDefenceReliabilityLine][SOV.PUSSR_GetDefenceBreak1][SOV.PUSSR_GetDefenceTankLine][SOV.PUSSR_GetDefenceBreak2][SOV.PUSSR_GetDefenceTransportLine]',
         '[SOV.PUSSR_GetDefenceReliabilityLine][SOV.PUSSR_GetDefenceBreak1][SOV.PUSSR_GetDefenceTankLine][SOV.PUSSR_GetDefenceBreak2][SOV.PUSSR_GetDefenceTransportLine]'),
        ('PUSSR_defence_line_reliability', 'Надёжность бронетехники и автотранспорта: §G+5%§!',
         'Reliability of armor and trucks: §G+5%§!'),
        ('PUSSR_defence_line_tank_cost', 'Стоимость производства танков: §G-10%§!',
         'Tank production cost: §G-10%§!'),
        ('PUSSR_defence_line_transport_cost',
         'Стоимость производства грузовиков, бронемашин и бронетранспортёров: §G-10%§!',
         'Production cost of trucks, armored cars and mechanized equipment: §G-10%§!'),
        ('PUSSR_defence_line_none', '', ''),
        ('PUSSR_defence_line_break', '\n', '\n'),
        # hidden ideas: the texts are never shown, validate.py asks for them
        ('PUSSR_defence_reliability_ns', 'Надёжность техники оборонпрома', 'Defense '
                                                                                                       'industry: '
                                                                                                       'reliability'),
        ('PUSSR_defence_reliability_ns_desc', 'Скрытый дух: надёжность бронетехники и автотранспорта.',
         'Hidden spirit: reliability of armor and trucks.'),
        ('PUSSR_defence_tank_cost_ns', 'Стоимость танков оборонпрома', 'Defense '
                                                                                                 'industry: tank '
                                                                                                 'cost'),
        ('PUSSR_defence_tank_cost_ns_desc', 'Скрытый дух: стоимость производства танков.',
         'Hidden spirit: production cost of tanks.'),
        ('PUSSR_defence_transport_cost_ns', 'Стоимость транспорта оборонпрома',
         'Defense industry: transport cost'),
        ('PUSSR_defence_transport_cost_ns_desc', 'Скрытый дух: стоимость производства транспорта.',
         'Hidden spirit: production cost of transport.'),
    ]),
]
