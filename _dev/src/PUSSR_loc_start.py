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
# the key exists only in the bookmark of 1939). The text is the author's, two paragraphs (14 December 2026, the document "00. Доработка дизайна", item 1), shortened by the assistant
# at the author's word ("a bit shorter"): the window holds 12 lines without the mouse wheel (the screenshot of the author, 14 December), about 520 signs; validate.py warns above 560.
REPLACE_VANILLA = {
    'russian': {
        'RULE_ALLOW_RELEASE_NATIONS_SOVIET_TOOLTIP':
            '§Y[ROOT.GetNameDefCap]§! не может освободить это государство, пока не выполнит фокус §Y$PUSSR_internationalise_experience$§!, §Y$SOV_autonomous_soviet_republics$§! или §Y$SOV_reconvene_the_zemsky_sobor$§!.',
        'SOV_BLITZKRIEG_DESC':
            'Демократической советской оппозиции удалось мирно сместить Сталина после выборов в Верховный Совет. Страна оправляется после Большого Террора: голод и дефицит забыты благодаря широким реформам. Советские военные специалисты помогли одолеть фашистов в Испании.\\n\\n'
            'На границах неспокойно: на Востоке бушует японо-китайская война, в Европе близится конфликт Германии и Польши. СССР предстоит реформировать армию и найти союзников против фашистов, а Политбюро рассчитывает расширить влияние через тайные договоры с Германией.',
        'SPAIN_BLITZKRIEG_DESC':
            'Гражданская война закончилась победой Республики. Помощи из СССР — советников, оружия и добровольцев — хватило, '
            'чтобы остановить националистов, и правительство Асаньи удержало страну.\\n\\nНо победа хрупкая. Баланс между '
            'демократами и коммунистами в правительстве шаткий: союз, рождённый войной с фашизмом, держится на общем враге. '
            'Страна истощена, промышленность и армия разорены, а Европа уже готовится к новой, куда более кровавой войне. '
            'Республике нужно залечить раны и не дать партнёрам по коалиции расколоть её.',
    },
    'english': {
        'RULE_ALLOW_RELEASE_NATIONS_SOVIET_TOOLTIP':
            '§Y[ROOT.GetNameDefCap]§! may not release this country unless first completing the focus §Y$PUSSR_internationalise_experience$§!, §Y$SOV_autonomous_soviet_republics$§! or §Y$SOV_reconvene_the_zemsky_sobor$§!.',
        'SOV_BLITZKRIEG_DESC':
            "The democratic Soviet opposition peacefully removed Stalin after the Supreme Soviet elections. The country is recovering from the Great Terror: famine and shortages are forgotten thanks to broad reforms. Soviet military experts helped defeat the fascists in Spain.\\n\\n"
            'The borders are restless: the Sino-Japanese War rages in the East, and in Europe a conflict between Germany and Poland draws near. The USSR must reform its army and find allies against the fascists, while the Politburo hopes to widen its influence through secret deals with Germany.',
        'SPAIN_BLITZKRIEG_DESC':
            'The civil war has ended with the victory of the Republic. Soviet help - advisors, arms and volunteers - was '
            'enough to stop the Nationalists, and the government of Azaña has held the country together.'
            '\\n\\nBut the victory is fragile. The balance between democrats and communists is '
            'delicate: the alliance born of the war on fascism rests on a common enemy. The country is drained, its '
            'industry and army in ruins, and Europe is preparing for a new, far bloodier war. The Republic '
            'must heal its wounds without letting its coalition partners tear it apart.',
    },
}

SECTIONS = [
    ('Start: hero of the pack and the portrait of the screen of 1939', [
        ('pussr.900.t', 'Герой СССР: жребий', "The USSR's Hero: The Draw"),
        ('pussr.900.d', 'Скрытое событие: на вторые сутки при СССР под управлением ИИ герой остаётся прежним или меняется на одного из пака.',
         'A hidden event: on the second day, if the AI controls the Soviet Union, the hero either stays or is '
         'replaced by one from the pack.'),
        ('SOV_PUSSR_hero_screen', 'Алла Первомайская', 'Alla Pervomayskaya'),
        # the tooltip of the leader on the screen of the choice of a country (the author, 14 December): the trait of the hero as it is at the start
        # (PUSSR_secretary_for_political_work_leader_2: the focus 124 is done, political power gain +30%, common/country_leader/PUSSR_traits.txt)
        ('SOV_PUSSR_hero_screen_override_instant',
         '§H$PUSSR_secretary_for_political_work$§!\n $MODIFIER_POLITICAL_POWER_FACTOR$: §G+30%§!\n\n$PUSSR_secretary_for_political_work_desc$',
         '§H$PUSSR_secretary_for_political_work$§!\n $MODIFIER_POLITICAL_POWER_FACTOR$: §G+30%§!\n\n$PUSSR_secretary_for_political_work_desc$'),
        ('SOV_PUSSR_hero_screen_override_delayed', '', ''),
        ('PUSSR_operative_klubkova', 'Юлия Клубкова', 'Yuliya Klubkova'),
    ]),
    ('Start: screen of 1939', [
        ('PUSSR_start_1939_development_plan_desc', '$PUSSR_development_plan_desc$', '$PUSSR_development_plan_desc$'),
        ('PUSSR_start_1939_soviet_solidarity_desc', '$PUSSR_soviet_solidarity_desc$', '$PUSSR_soviet_solidarity_desc$'),
    ]),
]
