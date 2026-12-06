"""Texts of the science direction (the area "Socio-Economic Development": general principles of 4 December, p. 4,
and the design document on the economy focuses, pp. 1-2 and the technology park). The same rules as in
PUSSR_loc.py. The names of the projects and the buildings are the author's own, the description of the park is
the author's own; the other descriptions and the English texts are written by the agent.
"""

PARK_LINES = 20  # the parks listed in the tooltip of the ribbon, the rest is "and N more"

SECTIONS = [
    ('Technology park (focus 31, source: PUSSR_focuses_economy.txt)', [
        ('PUSSR_leningrad_technopark', 'Открыть технопарк «Ленинград»', 'Open the "Leningrad" Technology Park'),
        ('PUSSR_leningrad_technopark_desc',
         'В первую очередь, наука должна служить целям развития народного хозяйства и общественного благополучия, а не '
         'войне. Мы откроем экспериментальный парк для развития технологий гражданского назначения. В новом технопарке '
         'будут соседствовать научные комплексы и экспериментальные цеха предприятий. Частные собственники также смогут '
         'открывать свои офисы в технопарке. Госплан будет выделять гранты на научные исследования по приоритетным '
         'направлениям развития. А хозяйственные предприятия в технопарке, работающие над экспериментальными проектами, '
         'получат налоговые каникулы и послабления в регулирующем законодательстве.',
         'Above all, science must serve the growth of the national economy and the common good, not war. We will open an '
         'experimental park for civilian technologies. In the new technology park research facilities and experimental '
         'workshops of enterprises will stand side by side. Private owners will be able to open offices there too. '
         'Gosplan will grant funds for research in the priority directions of development. And the enterprises in the '
         'park that work on experimental projects will get tax holidays and lighter regulation.'),
        ('PUSSR_leningrad_technopark_tt',
         'Строит в Ленинграде: §Y$PUSSR_socioeconomic_facility$§! (если там нет другого комплекса)',
         'Builds a §Y$PUSSR_socioeconomic_facility$§! in Leningrad (if no other facility stands there)'),
        ('PUSSR_three_national_academies_tt', 'Построено не менее §Y3§! национальных академий наук',
         'At least §Y3§! national academies of sciences have been built'),
    ]),
    ('The area and its facility', [
        ('PUSSR_specialization_socioeconomic', 'Социо-экономическое развитие', 'Socio-Economic Development'),
        ('PUSSR_specialization_socioeconomic_short', 'Развитие', 'Development'),
        ('PUSSR_specialization_socioeconomic_speed_factor',
         'Скорость специального проекта ($PUSSR_specialization_socioeconomic$)',
         '$PUSSR_specialization_socioeconomic$ Special Projects Speed'),
        ('PUSSR_specialization_socioeconomic_speed_factor_tt',
         '$PUSSR_specialization_socioeconomic_speed_factor$: $RIGHT|+=%1$',
         ' $PUSSR_specialization_socioeconomic_speed_factor$: $RIGHT|+=%1$'),
        ('PUSSR_socioeconomic_facility', 'Комплекс социо-экономического развития',
         'Socio-Economic Development Research Facility'),
        ('PUSSR_socioeconomic_facility_plural', 'Комплексы социо-экономического развития',
         'Socio-Economic Development Research Facilities'),
        ('PUSSR_socioeconomic_facility_desc',
         'Экспериментальные комплексы социо-экономического развития позволяют запускать гражданские проекты: от '
         'энергетики и вычислительной техники до городов и здравоохранения.',
         'Experimental facilities of socio-economic development allow you to start civilian research projects: from '
         'power generation and computing to cities and health care.'),
    ]),
    ('The ribbon of the technology parks (window of the experimental facilities; the list lines are generated)', [
        ('PUSSR_parks_ribbon_label', 'Парки Научно-Технической Кооперации', 'Science and Technology Cooperation Parks'),
        ('PUSSR_parks_ribbon_num', '[SOV.PUSSR_GetParksDay]', '[SOV.PUSSR_GetParksDay]'),
        ('PUSSR_parks_day_fmt', '+[?SOV.PUSSR_sci_bt_day|2]%', '+[?SOV.PUSSR_sci_bt_day|2]%'),
        # from 10% a day the ribbon shows whole percents only (the author, 05.12.2026)
        ('PUSSR_parks_day_big', '+[?SOV.PUSSR_sci_bt_day|0]%', '+[?SOV.PUSSR_sci_bt_day|0]%'),
        ('PUSSR_parks_day_none', '0%', '0%'),
        ('PUSSR_parks_count_num', '[?SOV.PUSSR_sci_parks_n|0]', '[?SOV.PUSSR_sci_parks_n|0]'),
        ('PUSSR_parks_count_zero', '0', '0'),
        ('PUSSR_parks_sum_have',
         '\n§G+[?SOV.PUSSR_sci_bt_day|2]%§! прогресса прорыва в день во всех направлениях',
         '\n§G+[?SOV.PUSSR_sci_bt_day|2]%§! breakthrough progress a day in every area'),
        ('PUSSR_parks_sum_none', '\nПостроенных парков нет', '\nNo parks built'),
        ('PUSSR_parks_more', '\nи ещё [?SOV.PUSSR_sci_bt_more|0]', '\nand [?SOV.PUSSR_sci_bt_more|0] more'),
        ('PUSSR_empty', '', ''),
        # the tooltip of the ribbon: the progress of the parks a day only; the list of the parks is in the tooltip of
        # the box with their number, to the left of the ribbon (the author, 05.12.2026)
        ('PUSSR_parks_ribbon_tt',
         'Парки Научно-Технической Кооперации[SOV.PUSSR_GetParksSum]',
         'Science and Technology Cooperation Parks[SOV.PUSSR_GetParksSum]'),
        ('PUSSR_parks_count_tt',
         'Построено парков научно-технической кооперации: §Y[?SOV.PUSSR_sci_parks_n|0]§!' + ''.join(
             f'[SOV.PUSSR_GetParkLine{i}]' for i in range(PARK_LINES)) + '[SOV.PUSSR_GetParksMore]',
         'Science and technology cooperation parks built: §Y[?SOV.PUSSR_sci_parks_n|0]§!' + ''.join(
             f'[SOV.PUSSR_GetParkLine{i}]' for i in range(PARK_LINES)) + '[SOV.PUSSR_GetParksMore]'),
    ] + [(f'PUSSR_park_line_{i}',
          f'\n[?SOV.PUSSR_park_states^{i}.GetName]: §G+[?SOV.PUSSR_park_bt^{i}|2]%§!',
          f'\n[?SOV.PUSSR_park_states^{i}.GetName]: §G+[?SOV.PUSSR_park_bt^{i}|2]%§!') for i in range(PARK_LINES)]),
    ('Buildings of the projects', [
        ('PUSSR_ntk_park', 'Парк научно-технической кооперации', 'Science and Technology Cooperation Park'),
        ('PUSSR_ntk_park_plural', 'Парки научно-технической кооперации', 'Science and Technology Cooperation Parks'),
        ('PUSSR_ntk_park_desc',
         'Прогресс прорыва по каждому направлению: §G+0,06%§! в день, а с вычислительным центром в том же '
         'регионе §G+0,08%§!.\nПотребляет энергию, как §Y1,25§! гражданской фабрики.',
         'Breakthrough progress in every area: §G+0.06%§! a day, §G+0.08%§! with a computing centre in the same '
         'state.\nUses the energy of §Y1.25§! civilian factories.'),
        ('PUSSR_computing_centre', 'Вычислительный центр', 'Computing Centre'),
        ('PUSSR_computing_centre_plural', 'Вычислительные центры', 'Computing Centres'),
        ('PUSSR_computing_centre_desc',
         'Ускоряет любые специальные проекты. С парком научно-технической кооперации в том же регионе на четверть '
         'сильнее.\nПотребляет энергию, как §Y1,25§! гражданской фабрики.',
         'Speeds up every special project. A quarter more with a cooperation park in the same state.\n'
         'Uses the energy of §Y1.25§! civilian factories.'),
        ('PUSSR_urban_complex', 'Комплекс городской инфраструктуры', 'Urban Infrastructure Complex'),
        ('PUSSR_urban_complex_plural', 'Комплексы городской инфраструктуры', 'Urban Infrastructure Complexes'),
        ('PUSSR_urban_complex_desc',
         'Каждый уровень повышает категорию развития региона на одну ступень. Мегалополис можно один раз поднять до '
         'постиндустриального мегалополиса.\nКаждый уровень потребляет энергию, как §Y0,5§! гражданской фабрики.',
         'Every level raises the state category by one step. A megalopolis can be raised once to a post-industrial '
         'megalopolis.\nEvery level uses the energy of §Y0.5§! civilian factories.'),
        ('PUSSR_health_cluster', 'Кластер здравоохранения', 'Health Cluster'),
        ('PUSSR_health_cluster_plural', 'Кластеры здравоохранения', 'Health Clusters'),
        ('PUSSR_health_cluster_desc',
         'Повышает численность населения региона.\nПотребляет энергию, как §Y0,5§! гражданской фабрики.',
         'Raises the population of the state.\nUses the energy of §Y0.5§! civilian factories.'),
    ]),
    ('Projects', [
        ('PUSSR_sp_supercritical_steam', 'Энергетика на сверхкритических параметрах пара',
         'Supercritical Steam Power Generation'),
        ('PUSSR_sp_supercritical_steam_desc',
         'Пар под сверхкритическим давлением и при сверхвысокой температуре даст из той же тонны угля гораздо больше '
         'энергии. Нужны новые стали, котлы и турбины.',
         'Steam at supercritical pressure and very high temperature will give far more power from the same ton of coal. '
         'It calls for new steels, boilers and turbines.'),
        ('PUSSR_sp_supercritical_steam_tt', 'Прирост энергии на единицу угля: §G+60%§!',
         'Energy gain per coal: §G+60%§!'),
        ('PUSSR_sp_ntk_park', '$PUSSR_ntk_park$', '$PUSSR_ntk_park$'),
        ('PUSSR_sp_ntk_park_desc',
         'Площадка, где институты и предприятия работают бок о бок: от идеи до опытного цеха один шаг.',
         'A place where institutes and enterprises work side by side, a single step from an idea to a pilot workshop.'),
        ('PUSSR_sp_scientific_programming', 'Научное программирование', 'Scientific Programming'),
        ('PUSSR_sp_scientific_programming_desc',
         'Формула прогиба мостовой балки занимает в тетради инженера одну строку. Чтобы поручить этот расчёт '
         'машине, программисту приходится расписать каждое действие и отвести ячейки памяти под промежуточные '
         'результаты.\n\n'
         'Мы разработаем FORTAN — язык, на котором инженер сможет записать формулу почти так же, как в тетради, и '
         'указать, для каких нагрузок повторить расчёт. Оператор пробьёт строки программы на перфокартах, а '
         'транслятор переведёт их в машинные команды. Когда из конструкторского бюро принесут чертёж балки с '
         'другим сечением, достаточно будет заменить карты с исходными данными. Проверенная программа послужит '
         'снова.',
         'The formula for the deflection of a bridge beam takes up a single line in an engineer’s notebook. To '
         'put that calculation on a computer, a programmer must spell out every operation and assign memory '
         'locations for the intermediate results.\n\n'
         'We will develop FORTAN, a language in which an engineer can write the formula much as it appears on '
         'paper and specify the loads for which the calculation is to be repeated. An operator will punch the '
         'program onto cards, and a compiler will translate it into machine instructions. When the design bureau '
         'sends over a drawing with a different beam section, only the data cards will need replacing. The tested '
         'program can run again.'),
        ('PUSSR_sp_scientific_programming_tt',
         'Темпы исследований: §G+2%§!\nОткрывает специальный проект «§Y$PUSSR_sp_computing_centre$§!»',
         'Research speed: §G+2%§!\nUnlocks the special project "§Y$PUSSR_sp_computing_centre$§!"'),
        ('PUSSR_sp_computing_centre', '$PUSSR_computing_centre$', '$PUSSR_computing_centre$'),
        ('PUSSR_sp_computing_centre_desc',
         'Большие вычислительные машины, собранные в одном месте и открытые для институтов и конструкторских бюро.',
         'Large computing machines gathered in one place and open to institutes and design bureaus.'),
        ('PUSSR_sp_urban_complex', '$PUSSR_urban_complex$', '$PUSSR_urban_complex$'),
        ('PUSSR_sp_urban_complex_desc',
         'Транспорт, жилье, коммуникации и службы, спроектированные как одно целое: так города смогут расти дальше.',
         'Transport, housing, utilities and services designed as one whole: this is how cities can go on growing.'),
        ('PUSSR_sp_health_cluster', '$PUSSR_health_cluster$', '$PUSSR_health_cluster$'),
        ('PUSSR_sp_health_cluster_desc',
         'Больницы, клиники и медицинские институты, связанные в одну систему, сберегут жизни и здоровье людей.',
         'Hospitals, clinics and medical institutes bound into one system will save lives and health.'),
        ('PUSSR_sp_socio_scientist_xp_generic_reward', '$sp_nuclear_scientist_xp_generic_reward$',
         '$sp_nuclear_scientist_xp_generic_reward$'),
        ('PUSSR_sp_socio_scientist_xp_generic_reward_desc',
         'Работа над очередным опытным образцом многому научила нашего ученого.',
         'The work on the latest prototype has taught our scientist a great deal.'),
        ('PUSSR_sp_socio_scientist_xp_generic_reward_option', '$sp_nuclear_scientist_xp_generic_reward$',
         '$sp_nuclear_scientist_xp_generic_reward$'),
    ]),
    ('Hidden technologies of the area', [
        ('PUSSR_socioeconomic_facility_tech', '$PUSSR_socioeconomic_facility$', '$PUSSR_socioeconomic_facility$'),
        ('PUSSR_supercritical_steam_tech', '$PUSSR_sp_supercritical_steam$', '$PUSSR_sp_supercritical_steam$'),
        ('PUSSR_ntk_park_tech', '$PUSSR_ntk_park$', '$PUSSR_ntk_park$'),
        ('PUSSR_scientific_programming_tech', '$PUSSR_sp_scientific_programming$', '$PUSSR_sp_scientific_programming$'),
        ('PUSSR_computing_centre_tech', '$PUSSR_computing_centre$', '$PUSSR_computing_centre$'),
        ('PUSSR_urban_complex_tech', '$PUSSR_urban_complex$', '$PUSSR_urban_complex$'),
        ('PUSSR_health_cluster_tech', '$PUSSR_health_cluster$', '$PUSSR_health_cluster$'),
        ('PUSSR_socioeconomic_facility_tech_desc', '$PUSSR_socioeconomic_facility_desc$',
         '$PUSSR_socioeconomic_facility_desc$'),
        ('PUSSR_supercritical_steam_tech_desc', '$PUSSR_sp_supercritical_steam_desc$',
         '$PUSSR_sp_supercritical_steam_desc$'),
        ('PUSSR_ntk_park_tech_desc', '$PUSSR_ntk_park_desc$', '$PUSSR_ntk_park_desc$'),
        ('PUSSR_scientific_programming_tech_desc', '$PUSSR_sp_scientific_programming_desc$',
         '$PUSSR_sp_scientific_programming_desc$'),
        ('PUSSR_computing_centre_tech_desc', '$PUSSR_computing_centre_desc$', '$PUSSR_computing_centre_desc$'),
        ('PUSSR_urban_complex_tech_desc', '$PUSSR_urban_complex_desc$', '$PUSSR_urban_complex_desc$'),
        ('PUSSR_health_cluster_tech_desc', '$PUSSR_health_cluster_desc$', '$PUSSR_health_cluster_desc$'),
    ]),
    ('Scientists, states and the national spirit', [
        ('SOV_PUSSR_sergey_lebedev', 'Сергей Лебедев', 'Sergey Lebedev'),
        ('PUSSR_scientist_trait_cybernetician', 'Кибернетик', 'Cybernetician'),
        ('PUSSR_scientist_trait_cybernetician_desc',
         'Строит вычислительные машины и знает, где для них строить дома.',
         'Builds computing machines and knows where to build houses for them.'),
        ('PUSSR_scientist_trait_cybernetician_tt',
         'Пока ведет проект или работает в экспериментальном комплексе:\n'
         '$modifier_production_speed_PUSSR_computing_centre_factor$: §G+20%§!',
         'While leading a project or working in an experimental facility:\n'
         '$modifier_production_speed_PUSSR_computing_centre_factor$: §G+20%§!'),
        ('modifier_production_speed_PUSSR_computing_centre_factor',
         'Скорость строительства §Yвычислительных центров§!', '§YComputing Centre§! construction speed'),
        ('modifier_production_speed_PUSSR_computing_centre_factor_desc',
         'Изменяет скорость строительства вычислительных центров.',
         'Modifies the speed of computing centre construction.'),
        ('production_speed_PUSSR_computing_centre_factor_tt',
         ' $modifier_production_speed_PUSSR_computing_centre_factor$: $RIGHT|+=%1$',
         ' $modifier_production_speed_PUSSR_computing_centre_factor$: $RIGHT|+=%1$'),
        ('PUSSR_postindustrial_megalopolis', 'Постиндустриальный мегалополис', 'Post-Industrial Megalopolis'),
        ('PUSSR_science_infrastructure', 'Социо-экономическая инфраструктура', 'Socio-Economic Infrastructure'),
        ('PUSSR_science_infrastructure_desc',
         'Расход энергии зданиями социо-экономического развития, прибавка от соседства парков научно-технической '
         'кооперации с вычислительными центрами и работа Сергея Лебедева. Пересчитывается раз в неделю.',
         'The energy use of the buildings of socio-economic development, the gain of cooperation parks next to '
         'computing centres and the work of Sergey Lebedev. Counted once a week.'),
    ]),
]
