"""Texts of the direction "start". The same rules as in PUSSR_loc.py. The fake ideas of the screen of 1939 take their
names from the dynamic modifiers they stand for (`name =` in common/ideas/PUSSR_start_ideas.txt); the screen reads the
description by the key of the idea itself, so the descriptions are written here, after those of the modifiers.
"""

# Texts of the game itself that the mod writes again: build.py puts them in the files of a folder "replace" (russian and
# english), which override the keys of the game. The screen of 1939: the entry of Spain (the author, 13 December 2026: "the
# help of the USSR was enough, the Republic won; the balance of democrats and communists is fragile, the country is weak
# after the civil war"). The entry of the Soviet Union: the vanilla text (it is about foreign policy) with one new sentence in front (see below).
# The line "Government" of the screen of 1939 cannot be "Democratic State" (the author, 14 December 2026): the game writes it by the ideology of the ruling party
# (communism_desc, one key for every start), the screen does not process scripted texts, and the field ideology of the bookmark does not change it; the
# architect: the vanilla USA with communists says the same. So the first sentence of the historical note of the Soviet Union of 1939 says it (SOV_BLITZKRIEG_DESC,
# the key exists only in the bookmark of 1939); the rest is the vanilla text word for word (validate.py compares it with the game). See rules/start.md.
REPLACE_VANILLA = {
    'russian': {
        'SOV_BLITZKRIEG_DESC':
            'Советский Союз — демократическое государство. Сталин отстранён от власти, ВКП(б) правит по воле избирателей, а следующие выборы назначены на декабрь 1940 года.\\n\\n'
            'Своей поддержкой Мануэля Асаньи и «Второй испанской республики» в ходе гражданской войны в Испании Советский Союз ясно продемонстрировал, в каких отношениях он находится с Италией и Германией. Одержав победу над Японией в нескольких приграничных конфликтах, Советский Союз укрепил свои позиции, и теперь никакое государство в одиночку не готово ему противостоять.\\n\\nДоговоренность с Германией о разделе стран Балтии и Польши становится на этом этапе особенно актуальной.',
        'SPAIN_BLITZKRIEG_DESC':
            'Гражданская война закончилась победой Республики. Помощи из СССР — советников, оружия и добровольцев — хватило, '
            'чтобы остановить националистов, и правительство Асаньи удержало страну.\\n\\nНо победа хрупкая. Баланс между '
            'демократами и коммунистами в правительстве шаткий: союз, рождённый войной с фашизмом, держится на общем враге. '
            'Страна истощена, промышленность и армия разорены, а Европа уже готовится к новой, куда более кровавой войне. '
            'Республике нужно залечить раны и не дать партнёрам по коалиции расколоть её.',
    },
    'english': {
        'SOV_BLITZKRIEG_DESC':
            'The Soviet Union is a democratic state. Stalin has been removed from power, the All-Union Communist Party governs by the will of the voters, and the next elections are set for December 1940.\\n\\n'
            "Supporting Manuel Azaña and the 'Second Spanish Republic' during the Spanish Civil War has clearly shown where the Soviet Union stands in relation to Italy and Germany. Victorious over the Japanese army in several recent border conflicts, the Soviet Union currently seems a power too major for any single country to oppose. \\n\\nThe promise made by Germany to partition the Baltic States and Poland is welcome at this time.",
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
        ('PUSSR_operative_klubkova', 'Юлия Клубкова', 'Yuliya Klubkova'),
    ]),
    ('Start: screen of 1939', [
        ('PUSSR_start_1939_development_plan_desc', '$PUSSR_development_plan_desc$', '$PUSSR_development_plan_desc$'),
        ('PUSSR_start_1939_soviet_solidarity_desc', '$PUSSR_soviet_solidarity_desc$', '$PUSSR_soviet_solidarity_desc$'),
    ]),
]
