"""Texts of the direction "start". The same rules as in PUSSR_loc.py. The fake ideas of the screen of 1939 take their
names from the dynamic modifiers they stand for (`name =` in common/ideas/PUSSR_start_ideas.txt); the screen reads the
description by the key of the idea itself, so the descriptions are written here, after those of the modifiers.
"""

# Texts of the game itself that the mod writes again: build.py puts them in the files of a folder "replace" (russian and
# english), which override the keys of the game. The screen of 1939: the entry of Spain (the author, 13 December 2026: "the
# help of the USSR was enough, the Republic won; the balance of democrats and communists is fragile, the country is weak
# after the civil war"). The entry of the Soviet Union keeps the text of the game (it is about foreign policy).
# communism_desc, the line "Government" of the screen (the author, 14 December 2026: "Soviet democracy"): a call of the scripted text of
# common/scripted_localisation/PUSSR_start_scripted_loc.txt; outside the scenario of 1939 it is the vanilla text. NOT YET SEEN IN THE GAME.
REPLACE_VANILLA = {
    'russian': {
        'communism_desc': '[SOV.PUSSR_GetCommunistGovDesc]',
        'SPAIN_BLITZKRIEG_DESC':
            'Гражданская война закончилась победой Республики. Помощи из СССР — советников, оружия и добровольцев — хватило, '
            'чтобы остановить националистов, и правительство Асаньи удержало страну.\\n\\nНо победа хрупкая. Баланс между '
            'демократами и коммунистами в правительстве шаткий: союз, рождённый войной с фашизмом, держится на общем враге. '
            'Страна истощена, промышленность и армия разорены, а Европа уже готовится к новой, куда более кровавой войне. '
            'Республике нужно залечить раны и не дать партнёрам по коалиции расколоть её.',
    },
    'english': {
        'communism_desc': '[SOV.PUSSR_GetCommunistGovDesc]',
        'SPAIN_BLITZKRIEG_DESC':
            'The civil war has ended with the victory of the Republic. The help of the Soviet Union - advisors, arms and '
            'volunteers - was enough to stop the Nationalists, and the government of Azaña has held the country together.'
            '\\n\\nBut the victory is fragile. The balance between the democrats and the communists in the government is '
            'delicate: the alliance born of the war against fascism rests on a common enemy. The country is drained, its '
            'industry and army are in ruins, and Europe is already preparing for a new and far bloodier war. The Republic '
            'must heal its wounds without letting its coalition partners tear it apart.',
    },
}

SECTIONS = [
    ('Start: hero of the pack and the portrait of the screen of 1939', [
        ('pussr.900.t', 'Герой СССР: жребий', 'Hero of the Soviet Union: the draw'),
        ('pussr.900.d', 'Скрытое событие: на вторые сутки при СССР под управлением ИИ герой остаётся прежним или меняется на одного из пака.',
         'A hidden event: on the second day, with the Soviet Union under the AI, the hero stays or is replaced by one of the pack.'),
        ('SOV_PUSSR_hero_screen', 'Алла Первомайская', 'Alla Pervomayskaya'),
        # the tooltip of the leader on the screen of the choice of a country (the author, 14 December): the trait of the hero as it is at the start
        # (PUSSR_secretary_for_political_work_leader_2: the focus 124 is done, political power gain +20%, common/country_leader/PUSSR_traits.txt)
        ('SOV_PUSSR_hero_screen_override_instant',
         '§H$PUSSR_secretary_for_political_work$§!\n $MODIFIER_POLITICAL_POWER_FACTOR$: §G+20%§!\n\n$PUSSR_secretary_for_political_work_desc$',
         '§H$PUSSR_secretary_for_political_work$§!\n $MODIFIER_POLITICAL_POWER_FACTOR$: §G+20%§!\n\n$PUSSR_secretary_for_political_work_desc$'),
        ('SOV_PUSSR_hero_screen_override_delayed', '', ''),
        # the line "Government" of the screen: the two texts of the scripted PUSSR_GetCommunistGovDesc (the vanilla text is the default)
        ('PUSSR_government_soviet_democracy', 'Советская демократия', 'Soviet Democracy'),
        ('PUSSR_government_communism_default', 'Тоталитарный режим', 'Totalitarian Regime'),
        ('PUSSR_operative_klubkova', 'Юлия Клубкова', 'Yuliya Klubkova'),
    ]),
    ('Start: screen of 1939', [
        ('PUSSR_start_1939_development_plan_desc', '$PUSSR_development_plan_desc$', '$PUSSR_development_plan_desc$'),
        ('PUSSR_start_1939_soviet_solidarity_desc', '$PUSSR_soviet_solidarity_desc$', '$PUSSR_soviet_solidarity_desc$'),
    ]),
]
