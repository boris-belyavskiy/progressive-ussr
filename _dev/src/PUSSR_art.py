"""The approved pictures of the design folder and the game files made of them (make_icons.py --approved-only).

Data only, no imports: validate.py reads the list without numpy and scipy. A row is the name of the picture in the
pictures folder (found by name, wherever the author moved it), the game file in the mod and its size; the optional
fourth value is the part of the cell that the picture takes. The game files are never edited or copied by hand.
"""

# Approved artwork is stored with the design documents; only the game-sized DDS files ship.
APPROVED_ART = (
    ('Портрет учёного — Сергей Лебедев.png',
     'gfx/leaders/SOV/Portrait_PUSSR_sergey_lebedev.dds', (156, 210)),
    ('Фокус — Новый проект Конституции.png',
     'gfx/interface/goals/focus_PUSSR_new_constitution_draft.dds', (100, 88)),
    ('Фокус — Центральное развитие.png',
     'gfx/interface/goals/focus_PUSSR_central_development.dds', (100, 88)),
    ('Фокус — Южное развитие.png',
     'gfx/interface/goals/focus_PUSSR_southern_development.dds', (100, 88)),
    ('Фокус — Изучить британский опыт.png',
     'gfx/interface/goals/focus_PUSSR_study_british_experience.dds', (100, 88)),
    ('Фокус — Изучить американский опыт.png',
     'gfx/interface/goals/focus_PUSSR_study_american_experience.dds', (100, 88)),
    ('Фокус — Изучить германский опыт.png',
     'gfx/interface/goals/focus_PUSSR_study_german_experience.dds', (100, 88)),
    ('Фокус — Изучить японский опыт.png',
     'gfx/interface/goals/focus_PUSSR_study_japanese_experience.dds', (100, 88)),
    ('Фокус — Главк связи и снабжения.png',
     'gfx/interface/goals/focus_PUSSR_signals_supply_directorate.dds', (100, 88)),
    ('Фокус — Логистика Севера.png',
     'gfx/interface/goals/focus_PUSSR_northern_logistics.dds', (100, 88)),
    ('Фокус — Логистика Дальнего Востока.png',
     'gfx/interface/goals/focus_PUSSR_far_east_logistics.dds', (100, 88)),
    ('Фокус — Логистика Центральной Азии.png',
     'gfx/interface/goals/focus_PUSSR_central_asia_logistics.dds', (100, 88)),
    ('Блок решений — Коминтерн.png',
     'gfx/interface/decisions/PUSSR_decision_cat_picture_comintern.dds', (114, 101)),
    ('Эмблема КБ — ЦКБ-4.png',
     'gfx/interface/ideas/PUSSR_tskb4.dds', (64, 64), 0.85),  # 15% smaller than the cell (the author, 10 December)
    ('Гарнизон — Советская культурная интеграция.png',
     'gfx/interface/occupation/PUSSR_cultural_integration.dds', (30, 30)),
    ('Модификатор — План социалистического развития.png',
     'gfx/interface/ideas/PUSSR_development_plan.dds', (60, 68), 0.9),  # 10% smaller than the cell (the author, 9 December)
    ('Чертёж — Энергетика на сверхкритических параметрах пара.png',
     'gfx/interface/special_project/project_icons/PUSSR_sp_supercritical_steam.dds', (161, 98)),
    ('Чертёж — Парк научно-технической кооперации.png',
     'gfx/interface/special_project/project_icons/PUSSR_sp_ntk_park.dds', (161, 98)),
    ('Чертёж — Научное программирование.png',
     'gfx/interface/special_project/project_icons/PUSSR_sp_scientific_programming.dds', (161, 98)),
    ('Чертёж — Вычислительный центр.png',
     'gfx/interface/special_project/project_icons/PUSSR_sp_computing_centre.dds', (161, 98)),
    ('Чертёж — Комплекс городской инфраструктуры.png',
     'gfx/interface/special_project/project_icons/PUSSR_sp_urban_complex.dds', (161, 98)),
    ('Чертёж — Кластер здравоохранения.png',
     'gfx/interface/special_project/project_icons/PUSSR_sp_health_cluster.dds', (161, 98)),
    ('Портрет учёного — Николай Барыков.png',
     'gfx/leaders/SOV/Portrait_PUSSR_nikolay_barykov.dds', (156, 210)),
    ('Портрет учёного — Алексей Крылов.png',
     'gfx/leaders/SOV/Portrait_PUSSR_alexey_krylov.dds', (156, 210)),
    # square pictures in the cell of a vanilla spirit (60x68), at the size the author checked them
    ('Модификатор — Уроки войны (винтовки и Золотая Звезда).png',
     'gfx/interface/ideas/PUSSR_lessons_of_war.dds', (60, 68), (58, 58)),
    ('Модификатор — Экспансия на Тихом океане.png',
     'gfx/interface/ideas/PUSSR_pacific_expansion.dds', (60, 68), (58, 58)),
    # in a game, the button of achievements of the top bar, as large as the vanilla one, in the colours of the bar (the
    # author, 11 December, G-166); build.py points the sprite GFX_achievements_button here
    ('Индикатор достижений — Звезда в цветах верхней панели.png',
     'gfx/interface/topbar/PUSSR_achievements_button.dds', (24, 24)),
    # the loading screen and its thumbnail (the author, 11 December, G-167): 1920x1440 for the loading and the main
    # menu, 192x144 for the list of the backgrounds; common/frontend/backgrounds/PUSSR_backgrounds.txt and
    # interface/PUSSR_backgrounds.gfx register them
    ('Заставка — За общий Союз.png', 'gfx/loadingscreens/load_PUSSR_union.dds', (1920, 1440)),
    ('Заставка — За общий Союз.png', 'gfx/loadingscreens/load_PUSSR_union_small.dds', (192, 144)),
)
