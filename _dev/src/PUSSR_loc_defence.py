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
         'Добавляется §Y$SOV_defense_industry_dynamic_modifier$§!, что даст (£prod_eff сохранение эффективности '
         'производства: §G+5,00%§!) \n\n',
         'Add §Y$SOV_defense_industry_dynamic_modifier$§!, which grants (£prod_eff Production Efficiency Retention: '
         '§G+5.00%§!) \n\n'),
        ('PUSSR_signals_supply_directorate', 'Главк Связи и Снабжения', 'Main Directorate of Signals and Supply'),
        ('PUSSR_signals_supply_directorate_desc',
         'Лучшие танки и пушки бесполезны, если к ним не доходят снаряды, бензин и приказы. Мы создадим единое '
         'управление, которое возьмёт на себя связь и снабжение войск: радиостанции в каждом штабе, склады на '
         'каждой станции, колонны грузовиков по расписанию.',
         'The best tanks and guns are useless if shells, fuel and orders do not reach them. We will create a '
         'single directorate to take charge of the signals and supply of the troops: a radio set in every staff, '
         'a depot at every station, columns of trucks on a timetable.'),
        ('PUSSR_signals_supply_tt',
         '$SOV_modify_defense_industry_ns_intro$ \n$MODIFIER_SUPPLY_CONSUMPTION_FACTOR$: §G-5,0%§! '
         '\n$MODIFIER_ARMY_FUEL_CONSUMPTION_FACTOR$: §G-5,0%§! \n$PUSSR_defence_line_reliability$ '
         '\n$MODIFIER_OUT_OF_SUPPLY_FACTOR$: §G-10,0%§!\n',
         '$SOV_modify_defense_industry_ns_intro$ \n$MODIFIER_SUPPLY_CONSUMPTION_FACTOR$: §G-5.0%§! '
         '\n$MODIFIER_ARMY_FUEL_CONSUMPTION_FACTOR$: §G-5.0%§! \n$PUSSR_defence_line_reliability$ '
         '\n$MODIFIER_OUT_OF_SUPPLY_FACTOR$: §G-10.0%§!\n'),
        ('PUSSR_machine_building_directorate', '$SOV_pc_of_mechanical_engineering$', '$SOV_pc_of_mechanical_engineering$'),
        ('PUSSR_machine_building_directorate_desc', '$SOV_pc_of_mechanical_engineering_desc$',
         '$SOV_pc_of_mechanical_engineering_desc$'),
        ('PUSSR_machine_building_tt',
         '$SOV_modify_defense_industry_ns_intro$ \n$MODIFIER_LINE_CHANGE_PRODUCTION_EFFICIENCY_FACTOR$: §G+5,0%§!\n',
         '$SOV_modify_defense_industry_ns_intro$ \n$MODIFIER_LINE_CHANGE_PRODUCTION_EFFICIENCY_FACTOR$: §G+5.0%§!\n'),
        ('PUSSR_land_facility_gorky_tt',
         'В Горьком строится §Yэкспериментальный комплекс наземной войны§!, если там нет другого комплекса\n',
         'An §Yexperimental land warfare facility§! is built in Gorky, unless another facility stands there\n'),
        ('PUSSR_military_engineering_university', '$SOV_military_engineering_university$',
         '$SOV_military_engineering_university$'),
        ('PUSSR_military_engineering_university_desc', '$SOV_military_engineering_university_desc$',
         '$SOV_military_engineering_university_desc$'),
        ('PUSSR_superior_war_machines', '$SOV_superior_war_machines$', '$SOV_superior_war_machines$'),
        ('PUSSR_superior_war_machines_desc', '$SOV_superior_war_machines_desc$', '$SOV_superior_war_machines_desc$'),
        ('PUSSR_defence_tank_cost_tt',
         '$SOV_modify_defense_industry_ns_intro$ \n$PUSSR_defence_line_tank_cost$\n',
         '$SOV_modify_defense_industry_ns_intro$ \n$PUSSR_defence_line_tank_cost$\n'),
        ('PUSSR_means_to_wage_war', '$SOV_the_means_to_wage_war$', '$SOV_the_means_to_wage_war$'),
        ('PUSSR_means_to_wage_war_desc', '$SOV_the_means_to_wage_war_desc$', '$SOV_the_means_to_wage_war_desc$'),
        ('PUSSR_experts_in_camouflage', '$SOV_experts_in_camouflage$', '$SOV_experts_in_camouflage$'),
        ('PUSSR_experts_in_camouflage_desc', '$SOV_experts_in_camouflage_desc$', '$SOV_experts_in_camouflage_desc$'),
        ('PUSSR_theatre_adaptation', 'Адаптация к театру военных действий', 'Adaptation to the Theatre of War'),
        ('PUSSR_theatre_adaptation_desc', '$SOV_an_adaptable_army_desc$', '$SOV_an_adaptable_army_desc$'),
        ('PUSSR_cold_regions_troops_tt', 'В холодных регионах стоит не менее §Y100 тыс.§! войск',
         'At least §Y100 thousand§! troops stand in the cold regions'),
        ('PUSSR_hot_regions_troops_tt', 'В жарких регионах стоит не менее §Y100 тыс.§! войск',
         'At least §Y100 thousand§! troops stand in the hot regions'),
        ('PUSSR_soviet_artillery', '$SOV_soviet_artillery$', '$SOV_soviet_artillery$'),
        ('PUSSR_soviet_artillery_desc', '$SOV_soviet_artillery_desc$', '$SOV_soviet_artillery_desc$'),
        ('PUSSR_mortar_directorate', '$SOV_pc_of_mortar_armament$', '$SOV_pc_of_mortar_armament$'),
        ('PUSSR_mortar_directorate_desc', '$SOV_pc_of_mortar_armament_desc$', '$SOV_pc_of_mortar_armament_desc$'),
        ('PUSSR_tankograd', '$SOV_development_of_tankograd$', '$SOV_development_of_tankograd$'),
        ('PUSSR_tankograd_desc', '$SOV_development_of_tankograd_desc$', '$SOV_development_of_tankograd_desc$'),
        ('PUSSR_closed_cities_network', 'Сеть закрытых городов', 'Closed Cities Network'),
        ('PUSSR_closed_cities_network_desc',
         'Работа над самыми сложными задачами требует тишины, снабжения и людей, которым можно доверять. Мы '
         'построим сеть закрытых городов: каждый со своими лабораториями, жильём и охраной, а все вместе они '
         'позволят вести ещё одно исследование одновременно.',
         'Work on the hardest problems calls for quiet, supplies and people who can be trusted. We will build a '
         'network of closed cities, each with its own laboratories, housing and guard, and together they will let '
         'us carry on one more research at a time.'),
        ('PUSSR_atomic_bomb_project', '$SOV_soviet_atomic_bomb_project$', '$SOV_soviet_atomic_bomb_project$'),
        ('PUSSR_atomic_bomb_project_desc', '$SOV_soviet_atomic_bomb_project_desc$',
         '$SOV_soviet_atomic_bomb_project_desc$'),
        ('PUSSR_no_time_for_peace', '$SOV_no_time_for_peace$', '$SOV_no_time_for_peace$'),
        ('PUSSR_no_time_for_peace_desc', '$SOV_no_time_for_peace_desc$', '$SOV_no_time_for_peace_desc$'),
        ('PUSSR_no_time_for_peace_tt',
         '$SOV_modify_defense_industry_ns_intro$ \n$MODIFIER_NUCLEAR_PRODUCTION_FACTOR$: §G+15,0%§! '
         '\n$modifier_production_speed_radar_station_factor$: §G+10,0%§! '
         '\n$modifier_production_speed_rocket_site_factor$: §G+10,0%§! '
         '\n$modifier_production_speed_nuclear_reactor_factor$: §G+10,0%§!\n',
         '$SOV_modify_defense_industry_ns_intro$ \n$MODIFIER_NUCLEAR_PRODUCTION_FACTOR$: §G+15.0%§! '
         '\n$modifier_production_speed_radar_station_factor$: §G+10.0%§! '
         '\n$modifier_production_speed_rocket_site_factor$: §G+10.0%§! '
         '\n$modifier_production_speed_nuclear_reactor_factor$: §G+10.0%§!\n'),
        ('PUSSR_northern_logistics', 'Логистика Севера', 'Logistics of the North'),
        ('PUSSR_northern_logistics_desc',
         'Порты, лес и никель Севера связаны с остальной страной единственной веткой Мурманской дороги. Мы '
         'усилим её, проложим подъездные пути, создадим узел снабжения и прикроем Мурманск зенитной обороной.',
         'The ports, timber and nickel of the North are tied to the rest of the country by a single branch of the '
         'Murmansk railway. We will strengthen it, lay approach lines, set up a supply hub and cover Murmansk with '
         'anti-air defences.'),
        ('PUSSR_northern_logistics_tt',
         'На Севере строятся узел снабжения, железные дороги и ПВО 2 уровня в Мурманске; железная дорога '
         'Волхов — Мурманск получает 2 уровень\n',
         'A supply hub, railways and level 2 anti-air in Murmansk are built in the North; the Volkhov - Murmansk '
         'railway becomes level 2\n'),
        ('PUSSR_far_east_logistics', 'Логистика Дальнего Востока', 'Logistics of the Far East'),
        ('PUSSR_far_east_logistics_desc',
         'Дальний Восток держится на двух ниточках: Транссибе и линии к Амуру. Мы усилим обе, проведём новые '
         'ветки к побережью, построим морскую базу и узел снабжения, чтобы армия и флот не зависели от одной '
         'дороги.',
         'The Far East hangs on two threads: the Trans-Siberian and the line to the Amur. We will strengthen both, '
         'lay new branches to the coast, build a naval base and a supply hub, so that the army and the fleet no '
         'longer depend on a single road.'),
        ('PUSSR_far_east_logistics_tt',
         'На Дальнем Востоке строятся узел снабжения, железные дороги и морская база; железные дороги Красноярск — '
         'Иркутск и Чита — Биробиджан получают 2 уровень\n',
         'A supply hub, railways and a naval base are built in the Far East; the Krasnoyarsk - Irkutsk and '
         'Chita - Birobidzhan railways become level 2\n'),
        ('PUSSR_central_asia_logistics', 'Логистика Центральной Азии', 'Logistics of Central Asia'),
        ('PUSSR_central_asia_logistics_desc',
         'Хлопок, нефть и руда Центральной Азии должны идти на запад быстрее, а войска на южных рубежах — получать '
         'всё необходимое. Мы построим узлы снабжения и проложим железные дороги в Туркмении, Киргизии и '
         'Казахстане.',
         'The cotton, oil and ore of Central Asia must travel west faster, and the troops on the southern borders '
         'must receive everything they need. We will build supply hubs and lay railways in Turkmenia, Kirghizia and '
         'Kazakhstan.'),
        ('PUSSR_central_asia_logistics_tt',
         'В Средней Азии и Казахстане строятся узлы снабжения и железные дороги\n',
         'Supply hubs and railways are built in Central Asia and Kazakhstan\n'),
        ('PUSSR_three_facilities_tt', 'Построено не менее §Y3§! экспериментальных комплексов',
         'At least §Y3§! experimental facilities are built'),
        ('PUSSR_merge_plants', '$SOV_merge_tank_and_materiel_plants$', '$SOV_merge_tank_and_materiel_plants$'),
        ('PUSSR_merge_plants_desc', '$SOV_merge_tank_and_materiel_plants_desc$',
         '$SOV_merge_tank_and_materiel_plants_desc$'),
    ]),
    ('Defence industry spirit', [
        ('PUSSR_defence_industry_dynamic_modifier', '$SOV_defense_industry_dynamic_modifier$',
         '$SOV_defense_industry_dynamic_modifier$'),
        # the equipment lines of the spirit (the hidden ideas): [SOV.PUSSR_GetDefenceEquipmentLines]
        ('PUSSR_defence_equipment_tt', '[SOV.PUSSR_GetDefenceEquipmentLines]', '[SOV.PUSSR_GetDefenceEquipmentLines]'),
        ('PUSSR_defence_line_reliability', 'Надёжность бронетехники и автотранспорта: §G+5,0%§!',
         'Reliability of armour and trucks: §G+5.0%§!'),
        ('PUSSR_defence_line_tank_cost', 'Стоимость производства танков: §G-10,0%§!',
         'Tank production cost: §G-10.0%§!'),
        ('PUSSR_defence_lines_both', '$PUSSR_defence_line_reliability$\n$PUSSR_defence_line_tank_cost$\n',
         '$PUSSR_defence_line_reliability$\n$PUSSR_defence_line_tank_cost$\n'),
        ('PUSSR_defence_lines_reliability', '$PUSSR_defence_line_reliability$\n',
         '$PUSSR_defence_line_reliability$\n'),
        ('PUSSR_defence_lines_tank_cost', '$PUSSR_defence_line_tank_cost$\n', '$PUSSR_defence_line_tank_cost$\n'),
        ('PUSSR_defence_lines_none', ' ', ' '),
        # hidden ideas: the texts are never shown, validate.py asks for them
        ('PUSSR_defence_reliability_ns', 'Надёжность техники оборонпрома', 'Defence industry: reliability'),
        ('PUSSR_defence_reliability_ns_desc', 'Скрытый дух: надёжность бронетехники и автотранспорта.',
         'Hidden spirit: reliability of armour and trucks.'),
        ('PUSSR_defence_tank_cost_ns', 'Стоимость танков оборонпрома', 'Defence industry: tank cost'),
        ('PUSSR_defence_tank_cost_ns_desc', 'Скрытый дух: стоимость производства танков.',
         'Hidden spirit: production cost of tanks.'),
    ]),
]
