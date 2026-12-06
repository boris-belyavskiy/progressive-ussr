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
