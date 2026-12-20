"""Texts of the navy direction (focus tree slide "Ветка флотских фокусов - 1", slide "Ветка политических
фокусов 3", design document "Авиационные и морские фокусы и решения"). The same rules as in PUSSR_loc.py.
Focuses that copy a vanilla one take its name and description ($KEY$); the texts that are ours are written here.
"""

# the focuses that copy a vanilla one: our id without PUSSR_ -> the vanilla id without SOV_ (the same word)
COPIES = [
    'expand_the_red_fleet', 'reinforce_western_naval_bases', 'reinforce_northern_naval_bases',
    'reinforce_southern_naval_bases', 'reinforce_eastern_naval_bases', 'pc_of_the_ussr_navy',
    'expand_shipbuilding_plants', 'rebuild_the_far_eastern_fleet', 'merge_naval_plants', 'surface_warfare',
    'submarine_warfare', 'offensive_maritime_strategy', 'an_oceangoing_navy', 'mine_warfare', 'long_range_raiders',
    'expand_the_morskaya_aviatsiya', 'advanced_maneuvers', 'naval_infantry',
]

# copies whose texts are ours (the author's md file of 10 December): the name, the description
OWN_NAME = {'rebuild_the_far_eastern_fleet'}
OWN_DESC = {'expand_the_red_fleet', 'rebuild_the_far_eastern_fleet'}

_COPY_ROWS = []
for _k in COPIES:
    if _k not in OWN_NAME:
        _COPY_ROWS.append((f'PUSSR_{_k}', f'$SOV_{_k}$', f'$SOV_{_k}$'))
    if _k not in OWN_DESC:
        _COPY_ROWS.append((f'PUSSR_{_k}_desc', f'$SOV_{_k}_desc$', f'$SOV_{_k}_desc$'))

SECTIONS = [
    ('Navy focuses', _COPY_ROWS + [
        ('PUSSR_expand_the_red_fleet_desc',
         'Военно-морской флот всегда был верной опорой революции, но тяжёлые годы Гражданской войны и послевоенной '
         'разрухи оставили нас далеко позади ведущих морских держав. Теперь, опираясь на окрепшую социалистическую '
         'индустрию, Советский Союз приступает к масштабной судостроительной программе, призванной превратить '
         'рабоче-крестьянский Красный флот в грозную океанскую силу, способную защитить морские рубежи Родины.',
         'The Navy has always been a loyal pillar of the revolution, but the hard years of the Civil War and the '
         'ruin that followed left us far behind the great sea powers. Now, leaning on a strengthened socialist '
         "industry, the Soviet Union begins a great shipbuilding program that will turn the Workers' and Peasants' "
         'Red Fleet into a formidable ocean force able to guard the sea frontiers of the Motherland.'),
        ('PUSSR_rebuild_the_far_eastern_fleet', 'Возродить Тихоокеанский флот', 'Rebuild the Pacific Fleet'),
        ('PUSSR_rebuild_the_far_eastern_fleet_desc',
         'Если Балтийский и Черноморский флоты сохранили верность революции, то костяк старого Тихоокеанского флота в '
         'годы Гражданской войны был уведён в эмиграцию белыми адмиралами. Однако отсутствие устаревшего корабельного '
         'состава мы обернём в наше главное преимущество: при поддержке приглашённых иностранных специалистов будут '
         'расширены дальневосточные верфи, со стапелей которых сойдёт абсолютно новый, современный ударный флот, '
         'построенный по передовым чертежам для господства на Тихом океане.',
         'The Baltic and Black Sea fleets stayed true to the revolution, but the core of the old Pacific Fleet was '
         'taken off into exile by White admirals during the Civil War. We will turn the lack of outdated ships into '
         'our greatest advantage: with the help of invited foreign specialists the Far Eastern yards will be '
         'enlarged, and from their slipways will come an entirely new, modern strike fleet, built to the latest '
         'designs to rule the Pacific.'),
        ('PUSSR_naval_projects_directorate','Главк морских проектов', 'Main Directorate of Naval Projects'),
        ('PUSSR_naval_projects_directorate_desc',
         'Корабли строятся годами, а проектируются ещё дольше, и разрозненные конструкторские бюро делают двойную '
         'работу. Мы соберём их под одну крышу и создадим в Севастополе центр, где будут испытываться новые идеи '
         'флота, а адмиралы научатся быстрее осваивать новую доктрину.',
         'Ships take years to build and even longer to design, and the scattered design bureaus do the same work '
         "twice. We will gather them under one roof and set up a center in Sevastopol where the fleet's new ideas "
         'will be tested, and the admirals will master a new doctrine faster.'),
        ('PUSSR_naval_projects_tt',
         'Изменить §Y$SOV_the_red_fleet_dynamic_modifier$§! следующим образом: \nПрирост освоения морской доктрины: '
         '§G+10%§!\n',
         'Modify §Y$SOV_the_red_fleet_dynamic_modifier$§! by \nNaval Doctrine Mastery Gain: §G+10%§!\n'),
        ('PUSSR_navy_facility_sevastopol_tt',
         'В Севастополе строится §Yэкспериментальный морской комплекс§!, если там нет другого комплекса\n',
         'A §YNaval Engineering Facility§! is built in Sevastopol, unless another facility stands there\n'),
        ('PUSSR_floating_airfields_doctrine', 'Доктрина плавучих аэродромов', 'Floating Airfields Doctrine'),
        ('PUSSR_floating_airfields_doctrine_desc',
         'Авианосец перестаёт быть вспомогательным кораблём при линейном флоте: он сам становится аэродромом, '
         'который можно отправить туда, где нет ни одной полосы. Нужны более просторные палубы, а верфи должны '
         'научиться строить такие корабли быстрее и дешевле.',
         'The carrier ceases to be an auxiliary ship of the battle fleet: it becomes an airfield that can be sent '
         'where there is no airstrip at all. We need roomier decks, and the yards have to learn to build such ships '
         'faster and cheaper.'),
        ('PUSSR_vladimir_lenin_tt',
         'На верфях закладываются §Y2§! тяжёлых корабля типа §YVladimir Lenin§! (готовность §Y65%§!) по лучшим '
         'изученным технологиям\n',
         '§Y2§! heavy ships of the §YVladimir Lenin§! class are laid down (§Y65%§! complete), designed with the best '
         'technology we have\n'),
        ('PUSSR_karl_marx_tt',
         'На верфях закладываются §Y2§! авианосца типа §YKarl Marx§! (готовность §Y65%§!) по проекту §YЦКБ-4§!\n',
         '§Y2§! carriers of the §YKarl Marx§! class are laid down (§Y65%§! complete) to a §YTsKB-4§! design\n'),
        ('PUSSR_floating_airfields_tt',
         'Изменить §Y$SOV_the_red_fleet_dynamic_modifier$§! следующим образом: \n§YАвианосец§!: £GFX_production_cost '
         'стоимость производства: §G-10%§! \nВместимость палубы авианосца: §G+10§!\n',
         'Modify §Y$SOV_the_red_fleet_dynamic_modifier$§! by \n§YCarrier§!: £GFX_production_cost Production Cost: '
         '§G-10%§! \nCarrier Deck Capacity: §G+10§!\n'),
    ]),

    # ids of the game read back by meta_effect (common/scripted_localisation/PUSSR_navy_scripted_loc.txt): the same in
    # both languages, never shown to the player
    ('Navy: module ids for the ship classes', [
        (f'PUSSR_mod_{_k}', _v, _v) for _k, _v in (
            ('empty', 'empty'),
            ('radar_1', 'ship_radar_1'), ('radar_2', 'ship_radar_2'), ('radar_3', 'ship_radar_3'),
            ('radar_4', 'ship_radar_4'),
            ('secondaries_1', 'ship_secondaries_1'), ('secondaries_2', 'ship_secondaries_2'),
            ('dp_2', 'dp_ship_secondaries_2'), ('dp_3', 'dp_ship_secondaries_3'), ('dp_4', 'dp_ship_secondaries_4'),
            ('hull_1', '1'), ('hull_2', '2'), ('hull_3', '3'), ('hull_modern', 'modern'),
            ('cv_engine_2', 'carrier_ship_engine_2'), ('cv_engine_3', 'carrier_ship_engine_3'),
            ('cv_engine_4', 'carrier_ship_engine_4'),
            ('cv_engine_nuclear', 'carrier_ship_nuclear_engine_1'),
        )
    ]),

    ('Navy: design bureaus', [
        # TsKB-4 (the author's md file, 10 December)
        ('PUSSR_tskb4_organization', 'ЦКБ-4', 'TsKB-4'),
        ('PUSSR_mio_trait_carrier_specialists', 'Специалисты по авианосцам', 'Carrier Specialists'),
        ('PUSSR_mio_trait_escort_series', 'Серийная постройка кораблей охранения', 'Series Production of Escorts'),
    ]),

    ('Navy: the spirit and the conditions', [
        ('PUSSR_red_fleet_dynamic_modifier', '$SOV_the_red_fleet_dynamic_modifier$',
         '$SOV_the_red_fleet_dynamic_modifier$'),
        ('PUSSR_red_fleet_eq_dynamic_modifier', '$SOV_the_red_fleet_dynamic_modifier$',
         '$SOV_the_red_fleet_dynamic_modifier$'),
        ('PUSSR_red_fleet_equipment_tt',
         '[SOV.PUSSR_GetRfSurfaceLine][SOV.PUSSR_GetRfBreak1][SOV.PUSSR_GetRfSubLine][SOV.PUSSR_GetRfBreak2][SOV.PUSSR_GetRfCarrierLine]',
         '[SOV.PUSSR_GetRfSurfaceLine][SOV.PUSSR_GetRfBreak1][SOV.PUSSR_GetRfSubLine][SOV.PUSSR_GetRfBreak2][SOV.PUSSR_GetRfCarrierLine]'),
        ('PUSSR_rf_line_surface_1', '$SOV_the_red_fleet_surface_1_tt$', '$SOV_the_red_fleet_surface_1_tt$'),
        ('PUSSR_rf_line_surface_2', '$SOV_the_red_fleet_surface_2_tt$', '$SOV_the_red_fleet_surface_2_tt$'),
        ('PUSSR_rf_line_submarine_1', '$SOV_the_red_fleet_submarine_1_tt$', '$SOV_the_red_fleet_submarine_1_tt$'),
        ('PUSSR_rf_line_submarine_2', '$SOV_the_red_fleet_submarine_2_tt$', '$SOV_the_red_fleet_submarine_2_tt$'),
        ('PUSSR_rf_line_carrier',
         '§YАвианосец§!: £GFX_production_cost стоимость производства: §G-10%§!\nВместимость палубы авианосца: §G+10§!',
         '§YCarrier§!: £GFX_production_cost Production Cost: §G-10%§!\nCarrier Deck Capacity: §G+10§!'),
        ('PUSSR_rf_line_cv_air',
         '§YПалубная авиация§!: £GFX_production_cost стоимость производства: §G-10%§!',
         '§YCarrier aircraft§!: £GFX_production_cost Production Cost: §G-10%§!'),
        ('PUSSR_rf_line_carrier_cv_air', '$PUSSR_rf_line_carrier$\n$PUSSR_rf_line_cv_air$',
         '$PUSSR_rf_line_carrier$\n$PUSSR_rf_line_cv_air$'),
        ('PUSSR_rf_line_none', '', ''),
        ('PUSSR_rf_line_break', '\n', '\n'),
        # focus 103: the line it adds to the spirit (the author, 20 December)
        ('PUSSR_naval_aviation_cost_tt',
         'Изменить §Y$SOV_the_red_fleet_dynamic_modifier$§! следующим образом: \n$PUSSR_rf_line_cv_air$\n',
         'Modify §Y$SOV_the_red_fleet_dynamic_modifier$§! by \n$PUSSR_rf_line_cv_air$\n'),
        # hidden ideas: the text is never shown, validate.py asks for it
        ('PUSSR_navy_carrier_ns', 'Авианосцы флота', 'Navy: carriers'),
        ('PUSSR_navy_carrier_ns_desc', '', ''),
        ('PUSSR_navy_cv_air_ns', 'Палубная авиация флота', 'Navy: carrier aircraft'),
        ('PUSSR_navy_cv_air_ns_desc', '', ''),
        ('PUSSR_navy_surface_allowed_tt',
         'Не выполнен фокус «$SOV_submarine_warfare$» или флот диверсифицирован',
         'Has not completed the focus "$SOV_submarine_warfare$", or the Navy has been diversified'),
        ('PUSSR_navy_submarine_allowed_tt',
         'Не выполнен фокус «$SOV_surface_warfare$» или флот диверсифицирован',
         'Has not completed the focus "$SOV_surface_warfare$", or the Navy has been diversified'),
        ('PUSSR_carrier_deck_2_tt', 'Изучена технология §Y$basic_ship_hull_carrier$§! (§Y$carrier_2$§!)',
         'Has researched the technology §Y$basic_ship_hull_carrier$§! (§Y$carrier_2$§!)'),
    ]),

    ('Navy: the decision', [
        ('PUSSR_navy_category', 'Военно-морской флот', 'The Navy'),
        ('PUSSR_navy_category_desc',
         'Верфи, конструкторские бюро и штабы работают над тем, чтобы наш флот мог делать больше, чем одно дело '
         'сразу.',
         'The yards, the design bureaus and the staffs work to make our fleet able to do more than one thing at '
         'once.'),
        ('PUSSR_diversify_navy', 'Диверсифицировать флот', 'Diversify the Navy'),
        ('PUSSR_diversify_navy_desc',
         'Стоимость: 50 политической власти и 50 опыта ВМФ. Через 90 дней можно будет взять и фокус '
         '«$SOV_surface_warfare$», и фокус «$SOV_submarine_warfare$».',
         'Cost: 50 Political Power and 50 Navy Experience. After 90 days, both the "$SOV_surface_warfare$" and the '
         '"$SOV_submarine_warfare$" focuses can be taken.'),
        ('PUSSR_cost_navy_xp_50_pp_50', '£pol_power  §Y50§! £navy_experience  §Y50§!',
         '£pol_power  §Y50§! £navy_experience  §Y50§!'),
        ('PUSSR_cost_navy_xp_50_pp_50_blocked', '£pol_power  §R50§! £navy_experience  §R50§!',
         '£pol_power  §R50§! £navy_experience  §R50§!'),
        ('PUSSR_cost_navy_xp_50_pp_50_tooltip',
         'Стоимость принятия решения: £pol_power  §Y50§! £navy_experience  §Y50§!',
         'It costs £pol_power  §Y50§! £navy_experience  §Y50§! to take the decision'),
        ('PUSSR_pacific_expansion', 'Экспансия на Тихом океане', 'Pacific Expansion'),
        ('PUSSR_pacific_expansion_desc',
         'Возрождённый Тихоокеанский флот должен уметь уходить далеко от своих баз. Мы научим его ходить быстрее и '
         'дальше, чтобы советский флаг видели во всех водах Тихого океана.',
         'The reborn Pacific Fleet must be able to sail far from its bases. We will teach it to sail faster and '
         'farther, so that the Soviet flag is seen in all the waters of the Pacific.'),
        ('PUSSR_pacific_expansion_idea', '$PUSSR_pacific_expansion$', '$PUSSR_pacific_expansion$'),
        ('PUSSR_pacific_expansion_idea_desc', '$PUSSR_pacific_expansion_desc$', '$PUSSR_pacific_expansion_desc$'),
    ]),
    # the scientist of naval projects (design document, 10 December); his traits are vanilla
    ('Navy scientist', [
        ('SOV_PUSSR_alexey_krylov', 'Алексей Крылов', 'Aleksey Krylov'),
    ]),
]
