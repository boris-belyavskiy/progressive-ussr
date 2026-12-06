"""Texts of the defence industry direction (focus tree slides "Ветка оборонных фокусов - 1" and "- 2", slide
"Ветка политических фокусов 3", design document "Оборонные фокусы и решения"). The same rules as in PUSSR_loc.py.
Focuses that copy a vanilla one take its name and description ($KEY$); the texts that are ours are written here.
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
    ]),
    ('Defence industry spirit', [
        ('PUSSR_defence_industry_dynamic_modifier', '$SOV_defense_industry_dynamic_modifier$',
         '$SOV_defense_industry_dynamic_modifier$'),
    ]),
]
