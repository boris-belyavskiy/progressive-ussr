"""Data of the direction "start": the screens of the choice of a country (1936 and 1939) and, later, the state of the
world of the 1939 scenario. Lists only, the same kind of file as PUSSR_art.py; build.py makes the files of the mod
from them (patch_bookmark_1936, patch_bookmark_1939, the generated start effect).

The author, 10 December (screen of 1936) and 13 December 2026 ("1. Общие принципы", 1-2).
"""

# the three focuses of the Soviet Union on the screen of 1936, left to right (the author, 10 December)
SCREEN_1936_FOCUSES = ('PUSSR_society_of_solidarity', 'PUSSR_new_constitution_draft', 'PUSSR_new_economic_theory')

# The screen of 1939, left to right (the author, 13 December, 1-2). "Politicised Army" is the vanilla idea
# SOV_politicized_military (the save still has it: focus 58 has not been taken); "Plan of Socialist Development" and
# "Soviet Solidarity" are dynamic modifiers, and a dynamic modifier does not show on this screen, so each stands as a
# fake idea of common/ideas/PUSSR_start_ideas.txt (the way vanilla does: SOV_second_five_year_plan_fake_1939_ns),
# and the lines of the fake idea hold the values of the start.
SCREEN_1939_IDEAS = ('SOV_politicized_military', 'PUSSR_start_1939_development_plan',
                     'PUSSR_start_1939_soviet_solidarity')
SCREEN_1939_FOCUSES = ('PUSSR_cultural_hegemony', 'PUSSR_privatise_large_industry', 'PUSSR_new_army_doctrine')
# the leader of the Soviet Union on that screen: Alla Pervomayskaya, the hero of the save (the author, 13 December). The
# history of 1939 makes this character the leader, the start effect retires her; the bookmark names her portrait too
SCREEN_1939_PORTRAIT = 'SOV_PUSSR_hero_screen'   # common/characters/PUSSR_start_characters.txt

# The Spanish entry of the screen of 1939 (the author, 13 December): the Republic won, so the entry shows it - three of the
# spirits the Republic has in the save (the Soviet advisors, the opposition to the communists - the fragile balance,
# the recovery from the war) and the three focuses open after the democratic focuses of the save: political (more
# Soviet aid), army (the experience of the civil war), economy (rebuilding the nation). The text of the entry -
# PUSSR_loc_start.py (REPLACE_VANILLA, the key SPAIN_BLITZKRIEG_DESC).
SCREEN_1939_SPAIN_IDEOLOGY = 'democratic'
SCREEN_1939_SPAIN_IDEAS = ('SOV_soviet_advisors_spr', 'SPR_oppose_the_communists', 'SPA_recovering_from_civil_war_2')
SCREEN_1939_SPAIN_FOCUSES = ('SPR_expand_soviet_aid', 'SPR_experiences_from_the_civil_war', 'SPR_rebuild_the_nation')


# ---------------------------------------------------------------- the special project "Park"
# The author, 13 December 2026: the project counts as completed at the start of 1939, its reward from the first day.
# The stages (the flags the project sets, see common/special_projects/projects/PUSSR_science_projects.txt): 1 - variant a, 2 - the only
# variant, 3 - variant a, as in the save; 4 - variant a (the default, the author did not play it). The effect:
# PUSSR_sp_park_done_at_start_effect (common/scripted_effects/PUSSR_science_scripted_effects.txt).
START_1939_PARK_CHOICES = (('PUSSR_sp_park_s1', 'PUSSR_sp_park_s1_a'), ('PUSSR_sp_park_s2', None),
                           ('PUSSR_sp_park_s3', 'PUSSR_sp_park_s3_a'), ('PUSSR_sp_park_s4', 'PUSSR_sp_park_s4_a'))

# ---------------------------------------------------------------- commanders, advisors, intelligence, the Comintern, production
# The author, 13 December 2026: Berzarin the general is an advisor of the high command ("infantry"), the intelligence agency and the goals of the
# Comintern as in the save, the production lines as the author set them. The data: the helper "ext_state" (rank, skills and traits of
# Berzarin are those of the save: level 6 = army_infantry_2 by the rank rules of the game; the record of his hire keeps army_infantry_1).
START_1939_BERZARIN = {
    'character': 'SOV_nikolay_berzarin',
    'traits': ('organizer', 'infantry_leader', 'infantry_expert'),     # infantry_expert needs infantry_leader first
    'skill_levels': 3,                                                 # 3 -> 6
    'skills': (('attack', 6, 3), ('defense', 4, 1), ('planning', 6, 4), ('logistics', 3, 1)),   # (skill, aim, points to add)
    'xp': 322.94,                                                      # inside the 6th level (the 7th starts at 5000)
    'advisor': {'slot': 'high_command', 'ledger': 'army', 'cost': 50, 'idea_token': 'PUSSR_SOV_nikolay_berzarin_high_command',
                'traits': ('army_infantry_2',)},
}
START_1939_FIELD_MARSHALS = ('SOV_aleksandr_gorbatov', 'SOV_filipp_golikov', 'SOV_maksim_purkayev')   # corps commanders in 1936
START_1939_LEADER_XP = (('SOV_mikhail_tukhachevsky', 278.1), ('SOV_gordey_levchenko', 75.94))

# the faction of the Comintern (goals and rules of the save; the faction is created by the history: SOV, MON, TAN)
START_1939_FACTION_GOAL_SLOTS = (('short_term', 1), ('medium_term', 1))   # PUSSR_civilian_attache_corps, PUSSR_comintern
START_1939_FACTION_GOALS = ('faction_goal_industrial_research', 'faction_goal_ensure_military_r_d', 'faction_goal_an_armored_fist')
START_1939_FACTION_RULES = ('joining_rule_non_fascist', 'war_declaration_rule_independent_countries_only', 'call_to_war_rule_independent_only')

# the intelligence agency (La Resistance): the historical name and logo, the upgrades in the order the branches need them
START_1939_AGENCY_UPGRADES = ('upgrade_form_department', 'upgrade_decryption_boost', 'upgrade_decryption_boost', 'upgrade_crypto_strength',
                              'upgrade_blueprint_stealing', 'upgrade_economy_civilian', 'upgrade_passive_defense', 'upgrade_passive_defense')
# (name, portrait, traits, nationalities, gender, straight into the agency); the history of 1939 no longer creates the vanilla four.
# The operatives are made by the history now (14 December: the player sees them at the first frame). The agency has 3 slots at the start (the run
# of 13 December), so only the first START_1939_OPERATIVES_STRAIGHT of the "straight" ones go into it, the rest wait in the list of the spy master
START_1939_OPERATIVES_STRAIGHT = 3
START_1939_OPERATIVES = (
    ('SOV_alexander_rado', 'GFX_portrait_alexander_rado', ('operative_natural_orator',), ('SOV', 'HUN'), 'male', False),
    ('SOV_kim_philby', 'GFX_portrait_kim_philby', ('operative_double_agent', 'operative_infiltrator', 'operative_escape_artist'), ('SOV', 'ENG'), 'male', True),
    ('SOV_richard_sorge', 'GFX_portrait_richard_sorge', ('operative_well_groomed',), ('SOV', 'GER'), 'male', True),
    ('SOV_yan_chernyak', 'GFX_portrait_SOV_yan_chernyak', ('operative_linguist', 'operative_infiltrator', 'operative_escape_artist'),
     ('SOV', 'GER', 'FRA', 'CZE', 'ROM', 'HUN', 'SLO'), 'male', True),
    ('PUSSR_operative_klubkova', None, ('operative_seducer',), ('SOV',), 'female', True),   # hired by the author; the name is a text key
)

# production lines of the save (the dlc that holds the type; None - any): (dlc, type, version name, factories, progress, efficiency %, organisation)
# progress is the share of one unit done, efficiency in per cent (the save: points of the unit / its cost); no stock is carried over
START_1939_PRODUCTION = (
    ('No Step Back', 'infantry_equipment_1', None, 20, 0.23, 60, 'SOV_tula_arms_plant_organization'),
    ('No Step Back', 'support_equipment_1', None, 4, 0.28, 29, 'SOV_kolomna_organization'),
    ('No Step Back', 'artillery_equipment_2', None, 3, 0.67, 31, 'SOV_grabin_design_bureau_organization'),
    ('No Step Back', 'anti_air_equipment_1', None, 1, 0.17, 59, 'SOV_grabin_design_bureau_organization'),
    ('No Step Back', 'motorized_equipment_1', None, 2, 0.42, 57, 'SOV_gaz_organization'),
    ('No Step Back', 'light_tank_chassis_2', 'BT-7', 1, 0.20, 57, 'SOV_morozov_design_bureau_organization'),
    ('By Blood Alone', 'small_plane_airframe_1', 'I-16', 1, 0.94, 57, 'SOV_mig_design_bureau_organization'),
    (None, 'train_equipment_1', None, 1, 0.79, 61, 'SOV_kolomna_organization'),
    (None, 'convoy_1', None, 6, 0.05, 50, None),
)

# ---------------------------------------------------------------- the world of the save (Spain)
# In the save the Spanish Civil War ended in a victory of the Republic (global flags republican_victory and
# SPR_democrats_won, 9 November 1938): the republic holds all 26 regions (a dynamic tag D01 there), the Nationalists
# do not exist. The scenario of 1939 does what vanilla does for the victory of Franco - the tag SPR itself becomes
# the winner - for the Republic (build.py patch_history_spr, the file history/countries/SPR - Spain.txt).
# Source: world_diff of the save (D01); the order is the order of the save.
SPAIN_REPUBLIC_FOCUSES = (
    'SPR_the_popular_front', 'SPR_secure_the_guardia_de_asalto', 'SPR_train_the_union_youth',
    'SPR_enlarge_the_weapon_caches', 'SPR_distribute_arms_to_the_people', 'SPR_disband_the_army',
    'SPR_maintain_the_second_republic', 'SPR_new_leadership', 'SPR_the_future_of_the_republic',
    'SPR_petition_for_french_aid', 'SPR_reaffirm_the_popular_front_strategy', 'SPR_crush_the_revolution',
    'SPR_relocate_the_gold_reserves', 'SPR_ensure_loyalty', 'SPR_enlist_the_carabineros', 'SPR_the_popular_army',
    'SPR_take_the_initiative', 'SPR_no_pasaran', 'SPR_strengthen_the_anti_fascist_coalition',
    'SPR_a_frontline_suited_for_intellectuals', 'SPR_oppose_the_communists', 'SPR_fortify_the_central_government',
    'SPR_reprofessionalize_the_military', 'SPR_secure_democratic_principles', 'SPR_stabilize_the_nation',
    'SPR_engineering_advances',
)
SPAIN_REPUBLIC_IDEAS = (
    'SPR_oppose_the_communists', 'SPR_seized_spanish_gold_reserves_spain',
    'SPR_professional_military_1', 'SPA_recovering_from_civil_war_2', 'SPR_compania_telefonica_nacional',
    'war_economy', 'limited_exports', 'limited_conscription',
)
# the Soviet advisors are timed in vanilla (1095 days from the focus): the days left of the save (the same focus as
# the Soviet "military advisors in Spain", 429 days), set by the world effect
SPAIN_TIMED_IDEAS = (('SOV_soviet_advisors_spr', 429),)
SPAIN_NO_LAR_SKIP_IDEAS = ('SPR_compania_telefonica_nacional',)   # allowed only with "La Resistance" (spain_republic.txt)
SPAIN_REMOVE_IDEAS = ('SPA_carlism_1',)   # the Carlist spirit of the start of 1936 (the save has none)
# the author, 14 December 2026: "50% communists, 50% democrats in power, as I asked by the save" (the first reading of the save gave 67 / 33)
SPAIN_REPUBLIC_POPULARITY = (('democratic', 50), ('communism', 50))
SPAIN_GLOBAL_FLAGS = ('republican_victory', 'SPR_democrats_won')
SPAIN_LEADER = 'SPR_manuel_azana'   # Azana, conservatism (the vanilla event LAR_Spain.255-275)

# ================================================================ GENERATED DATA (make_start_data.py)
# The state of the Soviet Union and of the Baltic states in the save of the author (24 August 1939).
# Do not edit by hand: rerun the one-off script. Nothing about the name or the look of the hero is here (validate.py checks).

# the focuses of the hero path, in the order of the save: unlock_national_focus (no rewards)
START_1939_FOCUSES = (
    'PUSSR_critical_theory',
    'PUSSR_lead_ideological_apparatus',
    'PUSSR_infiltrate_the_nkvd',
    'PUSSR_standard_party_exam',
    'PUSSR_political_purge_campaign',
    'PUSSR_civic_rating',
    'PUSSR_new_constitution_draft',
    'PUSSR_conspiracy_against_stalin',
    'PUSSR_local_and_regional_elections',
    'PUSSR_supreme_soviet_elections',
    'PUSSR_civilian_control_of_nkvd',
    'PUSSR_denounce_personality_cult',
    'PUSSR_adopt_new_constitution',
    'PUSSR_new_economic_theory',
    'PUSSR_ussr_academy_of_sciences',
    'PUSSR_comintern',
    'PUSSR_advisors_to_spain',
    'PUSSR_socialist_development_plan',
    'PUSSR_abolish_kolkhozes',
    'PUSSR_reorganise_gosplan',
    'PUSSR_society_of_solidarity',
    'PUSSR_party_management_reform',
    'PUSSR_national_academies',
    'PUSSR_democratise_trade_unions',
    'PUSSR_strategic_security',
    'PUSSR_steel_casting',
    'PUSSR_civilian_attache_corps',
    'PUSSR_leningrad_technopark',
    'PUSSR_science_culture_grants',
    # 20 December 2026 (the author): the first focus of the air branch is now 78, not 73 as in the save
    'PUSSR_expand_aviation_institutes',
    'PUSSR_officer_amnesty',
    'PUSSR_defence_commissariat',
    # the author, 14 December 2026: also done at the start (not in the save) - it opens the decisions "Place Military Bases" and "Press the Government";
    # its reward, the propaganda of the Comintern +25%, is PUSSR_ci_propaganda below
    'PUSSR_military_cooperation',
    # 23 December 2026 (the author): eight more done at the start (not in the save); their rewards are the lines marked with the
    # same date below, in START_1939_ADD_IDEAS, in the buildings and in build.py (navy experience, ships, Gorky)
    'PUSSR_machine_building_directorate',
    'PUSSR_signals_supply_directorate',
    'PUSSR_factory_committees_law',
    'PUSSR_gender_equality',
    'PUSSR_komsomol',
    'PUSSR_modernize_aircraft_facilities',
    'PUSSR_expand_the_red_fleet',
    'PUSSR_economic_integration',
)

# spirits of the vanilla start the path has gone from
START_1939_REMOVE_IDEAS = (
    'home_of_revolution',  # the vanilla key stays in the list: an old save or another way in may still have it
    'PUSSR_home_of_revolution_start',  # what the history of 1936 gives now (17.12.2026)
    'trotskyite_plot_nsb',
    'civilian_economy',
)

# spirits and laws added since the start of 1936 (not the timed ones)
START_1939_ADD_IDEAS = (
    'PUSSR_home_of_revolution_4',
    'SOV_gosproyektstroy_2_usa',
    'PUSSR_socialist_economy_3',
    'air_crew_surveys_spirit',
    'academy_scholarships_spirit',
    'PUSSR_defence_reliability_ns',  # the focus 72 (23 December 2026); before the takeover: the copy with lines
)

START_1939_TIMED_IDEAS = (  # (idea, days left in the save)
    ('SOV_military_advisors_in_spain', 429),
    ('SOV_molotov_ribbentrop_pact', 667),
)

START_1939_OCCUPATION_LAW = 'liberate_workers_occupation'

# the dynamic modifiers the save has
START_1939_MODIFIERS = (
    'SOV_ussr_academy_of_sciences_dynamic_modifier',
    'PUSSR_comintern_dynamic_modifier',
    'PUSSR_development_plan',
    'PUSSR_soviet_solidarity',
    'PUSSR_science_infrastructure',
    'PUSSR_soviet_airforce_dynamic_modifier',
    'PUSSR_red_army_dynamic_modifier',
    'PUSSR_defence_industry_eq_dynamic_modifier',
)

START_1939_VARIABLES = (  # (variable, value): the lines of those modifiers, all of them
    ('SOV_academy_of_sciences_research_speed_factor', 0.04),
    ('PUSSR_ci_operative', 1.0),
    ('PUSSR_ci_subversive', 0.0),
    ('PUSSR_ci_war_stability', 0.0),
    ('PUSSR_ci_ideology', 0.25),
    ('PUSSR_ci_resistance', 0.0),
    ('PUSSR_ci_counterintel', 0.0),
    ('PUSSR_ci_propaganda', 0.25),   # the reward of the focus 119 (14 December 2026; the save had 0.0 before the focus)
    ('PUSSR_ci_volunteers', 0.0),
    ('PUSSR_ci_volunteer_tension', 0.0),
    ('PUSSR_ci_autonomy', 0.0),
    ('PUSSR_ci_annex', 0.0),
    ('PUSSR_ci_compliance', 0.0),
    ('PUSSR_ci_consumer', -0.05),  # 23 December 2026 (the author): the focus of economic integration
    ('PUSSR_ci_pp', 0.0),
    ('SOV_fyp_production_factory_efficiency_gain_factor', -0.1),  # 23 December 2026 (the author): -0.15 of the save and gender equality
    ('SOV_fyp_production_factory_max_efficiency_factor', 0.05),
    ('SOV_fyp_consumer_goods_factor', 0.05),
    ('SOV_fyp_production_speed_industrial_complex_factor', 0.05),
    ('SOV_fyp_industrial_concern_cost_factor', -0.15),
    ('SOV_fyp_local_resources_factor', 0.0),
    ('SOV_fyp_line_change_production_efficiency_factor', 0.0),
    ('SOV_fyp_production_speed_arms_factory_factor', 0.0),
    ('SOV_fyp_production_factory_start_efficiency_factor', 0.0),
    ('SOV_fyp_industrial_capacity_factory', 0.05),
    ('SOV_fyp_industrial_capacity_dockyard', 0.05),
    ('SOV_fyp_fuel_gain_factor_from_states', 0.0),
    ('SOV_fyp_production_oil_factor', 0.0),
    ('SOV_fyp_industry_repair_factor', 0.0),
    ('PUSSR_sdp_build_speed', 0.0),
    ('PUSSR_sdp_slots', 0.0),
    ('PUSSR_sdp_min_export', 0.0),
    ('PUSSR_sol_conscription', 0.01),
    ('PUSSR_sol_population', 0.05),  # not in the save: the focus 14 gives it since 23.12.2026
    ('PUSSR_sol_noncore_mp', 0.0),
    ('PUSSR_sol_max_eff', 0.05),
    ('PUSSR_sol_cg', 0.05),  # 23 December 2026 (the author): the law on factory committees
    ('PUSSR_sol_pp', 0.05),  # 23 December 2026 (the author): the Komsomol
    ('PUSSR_sol_research', 0.0),
    ('PUSSR_sol_pol_adv', 0.0),
    ('PUSSR_sol_factory', 0.05),  # 23 December 2026 (the author): the law on factory committees
    ('PUSSR_sol_dockyard', 0.05),
    ('PUSSR_sol_intel', 0.0),
    ('PUSSR_sol_surrender', 0.0),
    ('PUSSR_sol_operative', 0.0),
    ('PUSSR_sci_energy', 0.0),
    ('PUSSR_sci_sp_speed', 0.0),
    ('PUSSR_sci_cyber', 0.2),
    # 20 December 2026 (the author): the focus 78 is done at the start, so its lines are added to the save's: accidents
    # 0.75 - 0.25, weather 0.3 - 0.1, training experience -0.1 + 0.05, experience loss 0.3 - 0.15, mastery +0.05
    ('SOV_soviet_airforce_air_accidents_factor', 0.5),
    ('SOV_soviet_airforce_air_ace_generation_chance_factor', -0.5),
    ('SOV_soviet_airforce_air_night_penalty', 0.3),
    ('SOV_soviet_airforce_air_weather_penalty', 0.2),
    ('SOV_soviet_airforce_air_wing_xp_loss_when_killed_factor', 0.15),
    ('SOV_soviet_airforce_air_mission_xp_gain_factor', 0.1),
    ('SOV_soviet_airforce_air_training_xp_gain_factor', -0.05),
    ('SOV_soviet_airforce_aircraft_manufacturer_cost_factor', 0.0),
    ('SOV_soviet_airforce_air_range_factor', 0.05),  # 23 December 2026 (the author): modernised airfields
    ('SOV_soviet_airforce_air_fuel_consumption_factor', -0.05),
    ('SOV_soviet_airforce_air_agility_factor', 0.05),
    ('SOV_soviet_airforce_air_strategic_bomber_night_penalty', 0.0),
    ('SOV_soviet_airforce_air_cas_present_factor', 0.0),
    ('SOV_soviet_airforce_strategic_bomb_visibility', 0.0),
    ('SOV_soviet_airforce_air_mission_efficiency', 0.0),
    ('SOV_soviet_airforce_air_nav_efficiency', 0.0),
    ('PUSSR_air_mastery', 0.05),
    ('SOV_the_red_army_mobilization_laws_cost_factor', -0.1),
    ('SOV_the_red_army_army_org_factor', -0.1),
    ('SOV_the_red_army_mastery_loss_factor', -0.1),
    ('SOV_the_red_army_experience_loss_factor', 0.25),
    ('SOV_the_red_army_mobilization_speed', 0.0),
    ('SOV_the_red_army_conscription_factor', 0.0),
    ('SOV_the_red_army_modifier_army_sub_unit_cavalry_speed_factor', 0.0),
    ('SOV_the_red_army_cavalry_attack_factor', 0.0),
    ('SOV_the_red_army_training_time_factor', 0.0),
    ('SOV_the_red_army_heat_attrition_factor', 0.0),
    ('SOV_the_red_army_winter_attrition_factor', 0.0),
    ('SOV_the_red_army_acclimatization_cold_climate_gain_factor', 0.0),
    ('SOV_the_red_army_acclimatization_hot_climate_gain_factor', 0.0),
    ('SOV_the_red_army_terrain_trait_xp_gain_factor', 0.0),
    ('SOV_the_red_army_unit_infantry_design_cost_factor', 0.0),
    ('SOV_the_red_army_unit_artillery_brigade_design_cost_factor', 0.0),
    ('SOV_the_red_army_army_org_regain', 0.0),
    ('SOV_the_red_army_special_forces_cap', 0.0),
    ('SOV_the_red_army_land_doctrine_cost_factor', 0.0),
    ('SOV_the_red_army_cas_damage_reduction', 0.0),
    ('SOV_the_red_army_max_dig_in', 0.0),
    ('SOV_the_red_army_dig_in_speed_factor', 0.0),
    ('SOV_the_red_army_operative_slot', 0.0),
    ('SOV_the_red_army_max_command_power_mult', 0.0),
    ('PUSSR_ra_xp', 0.05),
    ('PUSSR_ra_max_cp', 0.0),
    ('PUSSR_ra_morale', 0.0),
    ('PUSSR_ra_initiative', 0.0),
    ('PUSSR_ra_capture', 0.0),
    ('PUSSR_ra_leader_xp', 0.0),
    ('SOV_defense_industry_conversion_cost_civ_to_mil_factor', 0.0),
    ('SOV_defense_industry_production_factory_max_efficiency_factor', 0.0),
    ('SOV_defense_industry_production_factory_efficiency_gain_factor', 0.0),
    ('SOV_defense_industry_line_change_production_efficiency_factor', 0.1),  # 23 December 2026 (the author): the focuses 41 and 43
    ('SOV_defense_industry_tank_manufacturer_cost_factor', 0.0),
    ('SOV_defense_industry_land_equipment_upgrade_xp_cost', 0.0),
    ('SOV_defense_industry_materiel_manufacturer_cost_factor', 0.0),
    ('SOV_defense_industry_breakthrough_factor', 0.0),
    ('SOV_defense_industry_army_artillery_defence_factor', 0.0),
    ('SOV_defense_industry_production_speed_coastal_bunker_factor', 0.1),  # 23 December 2026 (the author): construction speed of focus 41
    ('SOV_defense_industry_production_speed_bunker_factor', 0.1),
    ('SOV_defense_industry_max_dig_in', 0.0),
    ('PUSSR_di_supply', -0.05),  # 23 December 2026 (the author): signals and supply
    ('PUSSR_di_fuel', -0.05),
    ('PUSSR_di_oos', -0.1),
    ('PUSSR_di_nuclear_prod', 0.0),
    ('PUSSR_di_radar_speed', 0.1),  # 23 December 2026 (the author): construction speed of focus 41
    ('PUSSR_di_aa_speed', 0.1),
    ('PUSSR_di_airbase_speed', 0.1),
    ('PUSSR_di_rocket_speed', 0.0),
    ('PUSSR_di_reactor_speed', 0.0),
    ('PUSSR_hq_state', 219),
    # what the focus 124 and the posters of the save have (the review of the architect, 13 December)
    ('PUSSR_party_campaigns_done', 1), ('PUSSR_propaganda_regional_complaints_cost', 15),
    ('PUSSR_propaganda_army_review_cost', 15), ('PUSSR_propaganda_ministry_disputes_cost', 30),
    ('SOV_poster_left_icon_frame', 2), ('SOV_propaganda_campaigns_taken', 1),
    ('SOV_poster_center_icon_frame', 2), ('SOV_poster_right_icon_frame', 2),  # 23 December 2026 (the author): two slots more
)

# country flags of the Soviet Union (value 1, no days)
START_1939_FLAGS = (
    'SOV_stalinist_focuses_started',
    'PUSSR_stalin_constitution_skipped_flag',
    'PUSSR_hq_selected_flag',
    'PUSSR_zinovyevites_exiled_flag',
    'SOV_first_moscow_trial_flag',
    'PUSSR_left_exiled_flag',
    'PUSSR_terror_unlocked_great_russia',
    'PUSSR_terror_unlocked_belarus',
    'PUSSR_right_exiled_flag',
    'PUSSR_terror_unlocked_caucasus',
    'PUSSR_terror_unlocked_volga',
    'PUSSR_terror_unlocked_ukraine',
    'PUSSR_terror_unlocked_urals',
    'PUSSR_assassinated_stalin_flag',
    'PUSSR_terror_unlocked_north',
    'SOV_last_purge_flag',
    'SOV_second_moscow_trial_flag',
    'PUSSR_terror_unlocked_steppe',
    'PUSSR_terror_unlocked_siberia',
    'PUSSR_stalin_removed_flag',
    'SOV_the_stalin_constitution_completed_flag',
    'PUSSR_hero_in_power_flag',
    'SOV_the_zinovyevite_terrorist_center_completed_flag',
    'SOV_behead_the_snake_completed_flag',
    'PUSSR_paranoia_ended_flag',
    'SOV_the_anti_soviet_trotskyist_center_completed_flag',
    'PUSSR_coup_started_flag',
    'SOV_the_workers_dictatorship_completed_flag',
    'SOV_the_military_conspiracy_completed_flag',
    'SOV_socialism_in_one_country_completed_flag',
    'SOV_secure_the_administration_completed_flag',
    'SOV_the_bloc_of_rights_and_trotskyites_completed_flag',
    'SPR_relocated_gold_reserves_selection_flag_sov',
    'SOV_spanish_refugee_generals_welcome_flag',
    'SOV_gosproyektstroy_level_2_flag',
    'SOV_national_academy_of_sciences_built_BLR_flag',
    'SOV_national_academy_of_sciences_built_KAZ_flag',
    'SOV_national_academy_of_sciences_built_UKR_flag',
    'TUR_soviet_turkish_pact',
    'PUSSR_di_build_speed_given',  # the construction speed of focus 41 is in the variables already (23 December)
)

# 79 technologies of the save (set_technology)
START_1939_TECHNOLOGIES = (
    'early_ship_hull_light', 'basic_ship_hull_light', 'basic_depth_charges', 'early_ship_hull_cruiser',
    'basic_ship_hull_cruiser', 'early_ship_hull_heavy', 'early_ship_hull_submarine', 'basic_ship_hull_submarine',
    'basic_battery', 'basic_light_battery', 'basic_torpedo', 'basic_naval_mines',
    'submarine_mine_laying', 'mtg_transport', 'gwtank_chassis', 'basic_light_tank_chassis',
    'improved_light_tank_chassis', 'engine_tech_1', 'engine_tech_2', 'PUSSR_socioeconomic_facility_tech',
    'gw_artillery', 'interwar_artillery', 'artillery1', 'interwar_antiair',
    'antiair1', 'bba_early_transport_plane', 'iw_small_airframe', 'basic_small_airframe',
    'iw_medium_airframe', 'basic_medium_airframe', 'iw_large_airframe', 'early_bombs',
    'air_torpedoe_1', 'aa_lmg', 'aa_cannon_1', 'engines_1',
    'engines_2', 'aircraft_construction', 'electronic_mechanical_engineering', 'radio',
    'mechanical_computing', 'computing_machine', 'basic_fortification_tech', 'basic_machine_tools',
    'improved_machine_tools', 'advanced_machine_tools', 'improved_equipment_conversion', 'advanced_equipment_conversion',
    'concentrated_industry', 'concentrated_industry2', 'concentrated_industry3', 'fuel_silos',
    'fuel_refining', 'synth_oil_experiments', 'rubber_processing', 'construction1',
    'excavation1', 'construction2', 'excavation2', 'construction3',
    'infantry_weapons', 'infantry_weapons1', 'infantry_weapons2', 'paratroopers',
    'tech_mountaineers', 'support_weapons', 'support_weapons2', 'tech_trucks',
    'motorised_infantry', 'armored_car1', 'tech_support', 'tech_engineers',
    'tech_recon', 'tech_military_police', 'tech_maintenance_company', 'tech_field_hospital',
    'tech_logistics_company', 'basic_train', 'armor_tech_1',
)

# advisors of the save: the idea tokens of their roles (activate_advisor)
START_1939_ADVISORS = (
    'SOV_ivan_smirnov',
    'nikolay_kuznetsov',
    'SOV_aleksandr_yegorov',
    'SOV_nikolay_voznesensky',
    'aleksandr_vasilevsky',
    'pavel_rychagov',
    'SOV_mikhail_tomsky',
)

START_1939_STABILITY = 0.6
START_1939_WAR_SUPPORT = 0.35
START_1939_ELECTION_LAST = '1936.12.20'  # 48 months from it
START_1939_POLITICAL_POWER = 250  # the author, 13 December: the one change over the save

# the popularity of the ideologies of the Baltic states (the save, rounded to 100; the Soviet support shows here). The author, 14 December
# 2026: 30% of communists in Estonia and Latvia and 35% in Lithuania (it loses its share fast), so that the player can send "Place Military Bases"
# at once (the decision needs more than 25%). The save had EST 27, LAT 21, LIT 15; the difference is taken from the strongest party of the country
# (the ruling one stays first): EST democratic 42 -> 39, LAT neutrality 63 -> 54, LIT neutrality 58 -> 38. They are set by the histories of the three
# countries (the screen of the choice of a country reads them: build.py patch_history_baltic) and again by on_startup
START_1939_POPULARITY = {
    'EST': {'democratic': 39, 'communism': 30, 'fascism': 14, 'neutrality': 17},
    'LAT': {'democratic': 16, 'communism': 30, 'neutrality': 54},
    'LIT': {'democratic': 27, 'communism': 35, 'neutrality': 38},
}

START_1939_COMINTERN_OPEN = ('EST', 'LAT', 'LIT')  # the slots 1-3 of open influence, in order
START_1939_COMINTERN_SECURITY = ('FIN',)  # the slot of the revision of the security system

# (region, building, levels to add): the save above vanilla 1939 (55 pairs differ, 29 of them up; the rest is the history of the game:
# the save began in 1936 and never met the blocks of 1938-1939). add_building_construction with instant_build.
START_1939_BUILDINGS = (
    (193, 'industrial_complex', 9),
    (193, 'infrastructure', 1),
    (195, 'industrial_complex', 4),
    (195, 'dockyard', 2),  # the reward of the focus of the Red Fleet (23 December 2026), in Leningrad
    (198, 'industrial_complex', 8),
    (198, 'infrastructure', 1),
    (202, 'industrial_complex', 3),
    (203, 'industrial_complex', 7),
    (203, 'infrastructure', 1),
    (205, 'infrastructure', 1),
    (205, 'synthetic_refinery', 2),
    (206, 'industrial_complex', 6),
    (206, 'infrastructure', 1),
    (217, 'industrial_complex', 5),
    (219, 'industrial_complex', 5),
    (220, 'industrial_complex', 8),
    (220, 'infrastructure', 1),
    (221, 'industrial_complex', 6),
    (222, 'industrial_complex', 1),
    (224, 'infrastructure', 1),
    (224, 'synthetic_refinery', 2),
    (225, 'industrial_complex', 4),
    (225, 'infrastructure', 1),
    (227, 'industrial_complex', 8),
    (227, 'infrastructure', 2),
    (242, 'industrial_complex', 4),
    (242, 'infrastructure', 1),
    (263, 'industrial_complex', 4),
    (263, 'infrastructure', 1),
    (401, 'industrial_complex', 1),
)

# (region, building, levels to take away): the save has fewer than vanilla 1939 (it began in 1936 and never met the blocks of
# 1938-1939); the world of the save is the aim, so they go down to the save
START_1939_BUILDINGS_REMOVE = (
    (137, 'dockyard', 1),
    (192, 'industrial_complex', 1),
    (195, 'arms_factory', 1),
    (197, 'dockyard', 1),
    (200, 'industrial_complex', 1),
    (202, 'arms_factory', 1),
    (214, 'industrial_complex', 1),
    (218, 'arms_factory', 1),
    (219, 'arms_factory', 3),
    (221, 'arms_factory', 1),
    (223, 'arms_factory', 1),
    (230, 'industrial_complex', 1),
    (231, 'industrial_complex', 1),
    (240, 'industrial_complex', 1),
    (249, 'arms_factory', 1),
    (251, 'arms_factory', 1),
    (252, 'arms_factory', 1),
    (398, 'arms_factory', 1),
    (405, 'industrial_complex', 1),
    (570, 'industrial_complex', 1),
    (571, 'arms_factory', 1),
    (586, 'industrial_complex', 1),
    (653, 'arms_factory', 1),
    (834, 'industrial_complex', 2),
    (879, 'industrial_complex', 2),
    (880, 'industrial_complex', 2),
)

# (region, extra shared slots): the levels of the save are more than the category of the region has slots
START_1939_EXTRA_SLOTS = (
    (193, 3),
    (195, 6),
    (198, 3),
    (202, 3),
    (203, 3),
    (206, 3),
    (217, 2),
    (219, 4),
    (220, 2),
    (221, 2),
    (227, 2),
)
