"""Texts of the air force direction (focus tree slide "Ветка авиационных фокусов - 1", slide "Ветка политических
фокусов 3", design document "Авиационные и морские фокусы и решения"). The same rules as in PUSSR_loc.py.
Focuses that copy a vanilla one take its name and description ($KEY$); the texts that are ours are written here.
"""

SECTIONS = [
    ('Air force focuses', [
        ('PUSSR_transpolar_flights', '$SOV_transpolar_flights$', '$SOV_transpolar_flights$'),
        ('PUSSR_transpolar_flights_desc', '$SOV_transpolar_flights_desc$', '$SOV_transpolar_flights_desc$'),
        ('PUSSR_transpolar_flights_tt',
         '$SOV_modify_airforce_ns_intro$ \nШтраф от плохой погоды: §G-15%§! \n\n',
         '$SOV_modify_airforce_ns_intro$ \nBad Weather Penalty: §G-15%§! \n\n'),
        ('PUSSR_modernize_aircraft_facilities', '$SOV_modernize_aircraft_facilities$',
         '$SOV_modernize_aircraft_facilities$'),
        ('PUSSR_modernize_aircraft_facilities_desc', '$SOV_modernize_aircraft_facilities_desc$',
         '$SOV_modernize_aircraft_facilities_desc$'),
        ('PUSSR_foster_flying_clubs', '$SOV_foster_flying_clubs$', '$SOV_foster_flying_clubs$'),
        ('PUSSR_foster_flying_clubs_desc', '$SOV_foster_flying_clubs_desc$', '$SOV_foster_flying_clubs_desc$'),
        ('PUSSR_increase_aircraft_production', '$SOV_increase_aircraft_production$',
         '$SOV_increase_aircraft_production$'),
        ('PUSSR_increase_aircraft_production_desc', '$SOV_increase_aircraft_production_desc$',
         '$SOV_increase_aircraft_production_desc$'),
        ('PUSSR_increase_aircraft_production_tt',
         '$SOV_modify_airforce_ns_intro$ \n§YВсе типы самолетов§!: '
         '£production_cost стоимость производства: §G-10%§! \n\n',
         '$SOV_modify_airforce_ns_intro$ \n§YAll types of aircraft§!: '
         '£production_cost Production Cost: §G-10%§! \n\n'),
        ('PUSSR_expand_aviation_institutes', '$SOV_expand_aviation_institutes$', '$SOV_expand_aviation_institutes$'),
        ('PUSSR_expand_aviation_institutes_desc', '$SOV_expand_aviation_institutes_desc$',
         '$SOV_expand_aviation_institutes_desc$'),
        # the vanilla lines of SOV_expand_aviation_institutes_ns_tt and ours: air doctrine mastery +5% (9 December, 7-1)
        ('PUSSR_expand_aviation_institutes_tt',
         '$SOV_modify_airforce_ns_intro$ \nПотеря опыта авиакрыла при уничтожении: §G-15%§! \n'
         'Получаемый опыт за подготовку авиакрыла: §G+5%§! \nВероятность лётных происшествий: §G-25%§! \n'
         'Штраф от плохой погоды: §G-10%§! \nПрирост освоения воздушной доктрины: §G+5%§! \n\n',
         '$SOV_modify_airforce_ns_intro$ \nAir Wing Experience loss when killed: §G-15%§! \n'
         'Air Wing Training Experience Gain: §G+5%§! \nAir Accidents Chance: §G-25%§! \n'
         'Bad Weather Penalty: §G-10%§! \nAir Doctrine Mastery Gain: §G+5%§! \n\n'),
        ('PUSSR_women_in_aviation', '$SOV_women_in_aviation$', '$SOV_women_in_aviation$'),
        ('PUSSR_women_in_aviation_desc', '$SOV_women_in_aviation_desc$', '$SOV_women_in_aviation_desc$'),
        ('PUSSR_merge_aircraft_plants', '$SOV_merge_aircraft_plants$', '$SOV_merge_aircraft_plants$'),
        ('PUSSR_merge_aircraft_plants_desc', '$SOV_merge_aircraft_plants_desc$', '$SOV_merge_aircraft_plants_desc$'),
        ('PUSSR_expand_the_aircraft_industry', '$SOV_expand_the_aircraft_industry$',
         '$SOV_expand_the_aircraft_industry$'),
        ('PUSSR_expand_the_aircraft_industry_desc', '$SOV_expand_the_aircraft_industry_desc$',
         '$SOV_expand_the_aircraft_industry_desc$'),
        ('PUSSR_intensify_pilot_training_program', '$SOV_intensify_pilot_training_program$',
         '$SOV_intensify_pilot_training_program$'),
        ('PUSSR_intensify_pilot_training_program_desc', '$SOV_intensify_pilot_training_program_desc$',
         '$SOV_intensify_pilot_training_program_desc$'),
        ('PUSSR_raskovas_aviation_group', '$SOV_raskovas_aviation_group$', '$SOV_raskovas_aviation_group$'),
        ('PUSSR_raskovas_aviation_group_desc', '$SOV_raskovas_aviation_group_desc$',
         '$SOV_raskovas_aviation_group_desc$'),
        ('PUSSR_found_the_jet_institute', '$SOV_found_the_jet_institute$', '$SOV_found_the_jet_institute$'),
        ('PUSSR_found_the_jet_institute_desc', '$SOV_found_the_jet_institute_desc$',
         '$SOV_found_the_jet_institute_desc$'),
        ('PUSSR_ground_support', '$SOV_ground_support$', '$SOV_ground_support$'),
        ('PUSSR_ground_support_desc', '$SOV_ground_support_desc$', '$SOV_ground_support_desc$'),
        ('PUSSR_long_range_aircraft', '$SOV_long_range_aircraft$', '$SOV_long_range_aircraft$'),
        ('PUSSR_long_range_aircraft_desc', '$SOV_long_range_aircraft_desc$', '$SOV_long_range_aircraft_desc$'),
        ('PUSSR_the_modern_war_in_the_skies', '$SOV_the_modern_war_in_the_skies$',
         '$SOV_the_modern_war_in_the_skies$'),
        ('PUSSR_the_modern_war_in_the_skies_desc', '$SOV_the_modern_war_in_the_skies_desc$',
         '$SOV_the_modern_war_in_the_skies_desc$'),
    ]),

    ('Air force: the spirit and the conditions', [
        ('PUSSR_soviet_airforce_dynamic_modifier', '$SOV_soviet_airforce_dynamic_modifier$',
         '$SOV_soviet_airforce_dynamic_modifier$'),
        ('PUSSR_soviet_airforce_eq_dynamic_modifier', '$SOV_soviet_airforce_dynamic_modifier$',
         '$SOV_soviet_airforce_dynamic_modifier$'),
        ('PUSSR_air_line_production',
         '§YВсе типы самолетов§!: £production_cost стоимость производства: §G-10%§!',
         '§YAll types of aircraft§!: £production_cost Production Cost: §G-10%§!'),
        # hidden idea: the text is never shown, validate.py asks for it
        ('PUSSR_air_production_ns', 'Стоимость производства самолётов', 'Aircraft production cost'),
        ('PUSSR_air_production_ns_desc', '', ''),
        ('PUSSR_five_national_academies_tt', 'Построено не менее §Y5§! национальных академий наук',
         'At least §Y5§! national academies of sciences have been built'),
        ('PUSSR_air_ground_support_allowed_tt',
         'Не выполнен фокус «$SOV_long_range_aircraft$» или ВВС диверсифицированы',
         'The focus "$SOV_long_range_aircraft$" has not been completed, or the Air Force has been diversified'),
        ('PUSSR_air_long_range_allowed_tt',
         'Не выполнен фокус «$SOV_ground_support$» или ВВС диверсифицированы',
         'The focus "$SOV_ground_support$" has not been completed, or the Air Force has been diversified'),
    ]),

    ('Air force: the decision', [
        ('PUSSR_air_category', 'Военно-воздушные силы', 'Air Force'),
        ('PUSSR_air_category_desc',
         'Лётные школы, конструкторские бюро и штабы работают над тем, чтобы наша авиация могла делать больше, чем '
         'одно дело сразу.',
         'Flight schools, design bureaus and staffs are working to make our air force capable of more than one '
         'task at a time.'),
        ('PUSSR_diversify_air_force', 'Диверсифицировать ВВС', 'Diversify the Air Force'),
        ('PUSSR_diversify_air_force_desc',
         'Стоимость: 50 политической власти и 50 опыта ВВС. Через 90 дней можно будет взять и фокус «$SOV_ground_support$», '
         'и фокус «$SOV_long_range_aircraft$».',
         'Cost: 50 Political Power and 50 Air Experience. After 90 days, both the focus "$SOV_ground_support$" and '
         'the focus "$SOV_long_range_aircraft$" can be taken.'),
        ('PUSSR_cost_air_xp_50_pp_50', '£pol_power  §Y50§! £air_experience  §Y50§!',
         '£pol_power  §Y50§! £air_experience  §Y50§!'),
        ('PUSSR_cost_air_xp_50_pp_50_blocked', '£pol_power  §R50§! £air_experience  §R50§!',
         '£pol_power  §R50§! £air_experience  §R50§!'),
        ('PUSSR_cost_air_xp_50_pp_50_tooltip',
         'Стоимость принятия решения: £pol_power  §Y50§! £air_experience  §Y50§!',
         'It costs £pol_power  §Y50§! £air_experience  §Y50§! to take the decision'),
    ]),
]
