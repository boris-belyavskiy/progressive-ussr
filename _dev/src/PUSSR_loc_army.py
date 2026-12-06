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
         '\nОрганизация дивизии: §G+5,0%§!\n',
         'Modify §Y$SOV_the_red_army_dynamic_modifier$§! by \nArmy Experience Gain: §G+5.0%§! '
         '\nDivision Organization: §G+5.0%§!\n'),
    ]),
    ('Army spirit', [
        ('PUSSR_red_army_dynamic_modifier', '$SOV_the_red_army_dynamic_modifier$',
         '$SOV_the_red_army_dynamic_modifier$'),
    ]),
]
