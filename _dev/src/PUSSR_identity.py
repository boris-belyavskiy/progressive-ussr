"""The hero's identity: the look (one of three portraits) and the alias typed by the player.

HOI4 has no text input for mods, so the alias is typed on an on-screen keyboard (a scripted GUI) and kept
as two arrays of letter codes on SOV: PUSSR_first (first name) and PUSSR_last (surname). Texts show it
through scripted localisation, one tiny "letter N of the name" text per position:

    [SOV.PUSSR_GetHeroName]     first name + surname ("Traveller" until something is typed)
    [SOV.PUSSR_GetHeroSurname]  surname only (first name if there is no surname)

Letter codes: Latin 1..26, German 27..30 (a-umlaut, o-umlaut, u-umlaut, sharp s), Cyrillic 31..63, +100 = capital letter;
90 space, 91 hyphen, 92 apostrophe. The codes 64..89 are kept for the letters of the other languages (the author, 14
December 2026: French 64..74, Spanish 75..79, Polish 80..87, Portuguese 88..89), see RESERVED_CODES. Spanish (15 December 2026):
A-acute I-acute O-acute U-acute N-tilde 75..79, E-acute is the first letter of the French block (64), U-umlaut is the German 29.
Portuguese (15 December 2026): A-tilde and O-tilde 88..89; E-circumflex, A-grave, A-circumflex, C-cedilla and O-circumflex are the
letters 66, 68, 69, 70, 73 of the French block (its order is fixed by the author's list, see FRENCH), the acute vowels are the Spanish ones.
French (15 December 2026): the whole block 64..74 is built.
Polish (15 December 2026): A-ogonek C-acute E-ogonek L-stroke N-acute S-acute Z-acute Z-dot 80..87, O-acute is the Spanish 77.

The keyboard always has the Latin layout (QWERTY) and, if the language of the game has a layout of its own, that layout
too, and a button switches between the two (the author, 14 December 2026: English - Latin only, Russian - Russian first,
Latin second; German - German first (QWERTZ and a row of a-umlaut, o-umlaut, u-umlaut, sharp s), English QWERTY second;
Spanish - Spanish first (QWERTY with N-tilde and a row of the accented vowels and u-umlaut), English QWERTY second;
Portuguese, 15 December 2026 - Portuguese first (QWERTY with C-cedilla and a row of eleven accented vowels), English QWERTY second;
French, 15 December 2026 - French first (AZERTY and a row of the eleven French letters), English QWERTY second;
Polish, 15 December 2026 - Polish first (the QWERTY of a modern keyboard and a row of the nine Polish letters, which such a
keyboard types with AltGr), English QWERTY second).
Scripts do not know the language of the game, its localisation does: the string PUSSR_kb_native_id is the number of the
layout of the language (NATIVE_LAYOUT), and PUSSR_open_name_window_effect reads it into the variable PUSSR_kb_native
through meta_effect. The variable PUSSR_kb_lang is the number of the layout shown now: 1 English QWERTY, 2 Russian
(JCUKEN), 3 German (QWERTZ + the row), 4 French (AZERTY + the row), 5 Spanish (QWERTY + N-tilde + the row), 6 Polish
(QWERTY + the row), 7 Portuguese (QWERTY + C-cedilla + the row). A game with a layout of its own that has a row of letters gets
a taller window of its own (NAME_WINDOWS): PUSSR_name_window_ext for German, PUSSR_name_window_fr for French,
PUSSR_name_window_es for Spanish, PUSSR_name_window_pl for Polish, PUSSR_name_window_pt for Portuguese; the Russian and the
English game keep PUSSR_name_window.

This module is the single source for the alphabet; _dev/build.py turns it into
    interface/PUSSR_identity.gui                                   the windows
    common/scripted_guis/PUSSR_identity_scripted_gui.txt           what their buttons do
    common/scripted_localisation/PUSSR_generated_name_loc.txt      the letters of the name
and _dev/src/PUSSR_loc.py takes the letter texts from name_loc_rows().
"""

LATIN = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
CYRILLIC = 'АБВГДЕЁЖЗИЙКЛМНОПРСТУФХЦЧШЩЪЫЬЭЮЯ'
SPACE, HYPHEN, APOSTROPHE = 90, 91, 92
SPECIALS = {SPACE: ' ', HYPHEN: '-', APOSTROPHE: "'"}
CAPITAL = 100                     # added to the code of a letter typed as a capital
MAX_FIRST, MAX_LAST = 12, 14      # longest first name / surname, letters
LOOKS = ('male', 'female', 'robot')   # PUSSR_look = 1, 2, 3 (country flags PUSSR_look_1 ...)

# The layout that a language of the game adds to the Latin one = the number in LAYOUTS (below): 0 - Latin only. The value
# of a language goes into the string PUSSR_kb_native_id of its localisation (lang_data). The languages that are not here
# have 0: one Latin keyboard, like English. Russian, German, French, Spanish, Polish and Portuguese have layouts of their own
# (Д-361; Japanese, Korean and Chinese do not, Н-39). What the game shows in a language without a file of the mod is not checked
# (rules/translations.md).
NATIVE_LAYOUT = {'russian': 2, 'english': 0, 'german': 3, 'french': 4, 'spanish': 5, 'polish': 6, 'braz_por': 7}
# The labels of the two buttons that switch the layout (to the layout of the language / to English QWERTY). Russian and
# English have theirs in PUSSR_loc.py; a language that is not here has the English ones.
LANG_BUTTONS = {'german': ('DE', 'EN'), 'french': ('FR', 'EN'), 'spanish': ('ES', 'EN'), 'polish': ('PL', 'EN'),
                'braz_por': ('PT', 'EN')}
# Codes of the letters of the other languages.
RESERVED_CODES = {'french': (64, 74), 'spanish': (75, 79), 'polish': (80, 87), 'braz_por': (88, 89)}

GERMAN = 'ÄÖÜß'                   # sharp s has no capital in the fonts of the game: it stays itself
SPANISH = 'ÁÍÓÚÑ'                 # codes 75..79 (Д-361); E-acute is the first letter of the French block (64), U-umlaut is German
FRENCH = 'ÉÈÊËÀÂÇÎÏÔÛ'            # codes 64..74 in this order (Д-361, the list of the author); Spanish and Portuguese type some too
PORTUGUESE = 'ÃÕ'                 # codes 88..89 (Д-361); the other letters of Portuguese are the Spanish acute vowels and the French block
POLISH = 'ĄĆĘŁŃŚŹŻ'               # codes 80..87 (Д-361); O-acute is the Spanish 77

LETTERS = {}                      # code -> capital letter
for _n, _c in enumerate(LATIN):
    LETTERS[1 + _n] = _c
for _n, _c in enumerate(GERMAN):
    LETTERS[27 + _n] = _c
for _n, _c in enumerate(FRENCH):
    LETTERS[64 + _n] = _c
for _n, _c in enumerate(SPANISH):
    LETTERS[75 + _n] = _c
for _n, _c in enumerate(POLISH):
    LETTERS[80 + _n] = _c
for _n, _c in enumerate(PORTUGUESE):
    LETTERS[88 + _n] = _c
for _n, _c in enumerate(CYRILLIC):
    LETTERS[31 + _n] = _c

FIELDS = (('F', 'PUSSR_first', MAX_FIRST), ('L', 'PUSSR_last', MAX_LAST))

HEADER = (
    "# =====================================================================\n"
    "# GENERATED by progressive_ussr/_dev/build.py from _dev/src/PUSSR_identity.py.\n"
    "# DO NOT EDIT BY HAND - edit the source and rebuild.\n"
    "# =====================================================================\n"
)


# ---------------------------------------------------------------- localisation rows
# The English game writes a Cyrillic letter of the alias in Latin (the author, 13 December 2026: "in English the name of the
# hero is in Latin"): Alla Pervomayskaya, Venyamin Pobedonostsev, Klod Dymov. The keys of the keyboard keep their own letters.
TRANSLIT = dict(zip(CYRILLIC, ('A', 'B', 'V', 'G', 'D', 'E', 'Yo', 'Zh', 'Z', 'I', 'Y', 'K', 'L', 'M', 'N', 'O', 'P', 'R', 'S',
                               'T', 'U', 'F', 'Kh', 'Ts', 'Ch', 'Sh', 'Shch', '', 'Y', '', 'E', 'Yu', 'Ya')))


def name_loc_rows():
    """(key, russian, english) rows: the letters and the formats that glue them into a name."""
    rows = [('PUSSR_ch_none', '', ''),
            ('PUSSR_kb_native_id', str(NATIVE_LAYOUT['russian']), str(NATIVE_LAYOUT['english']))]  # not text: the layout number
    # (the other languages: lang_data)
    for code, ch in sorted(LETTERS.items()):
        latin = TRANSLIT.get(ch, ch)                            # a Latin letter stays itself
        rows.append(('PUSSR_ch_%d' % code, ch.lower(), latin.lower()))
        rows.append(('PUSSR_ch_%d' % (code + CAPITAL), ch, latin))
        rows.append(('PUSSR_key_%d' % code, ch, ch))            # the label of the key
    for code, ch in SPECIALS.items():
        rows.append(('PUSSR_ch_%d' % code, ch, ch))
    for prefix, array, size in FIELDS:
        for i in range(size):
            rows.append(('PUSSR_%s%d_capital' % (prefix, i), '[SOV.PUSSR_%s%dU]' % (prefix, i),
                         '[SOV.PUSSR_%s%dU]' % (prefix, i)))
    first = ''.join('[SOV.PUSSR_F%d]' % i for i in range(MAX_FIRST))
    last = ''.join('[SOV.PUSSR_L%d]' % i for i in range(MAX_LAST))
    rows += [
        ('PUSSR_hero_first_fmt', first, first),
        ('PUSSR_hero_last_fmt', last, last),
        ('PUSSR_hero_full_fmt', first + ' ' + last, first + ' ' + last),
        ('PUSSR_kb_first_typing', first + '§Y_§!', first + '§Y_§!'),
        ('PUSSR_kb_last_typing', last + '§Y_§!', last + '§Y_§!'),
    ]
    return rows


def lang_data(lang):
    """{key: text} of the keys that are data of the keyboard, not text to translate, where the file of this language differs from
    the English column: the number of its layout and the labels of the two switch buttons. Everything else of the keyboard
    (the letters of the name, the labels of the keys) is the English column: a Cyrillic letter of the name is written in Latin
    in every game but the Russian one (Д-362), and a letter with an umlaut is itself. translate.py gives these keys to the file
    of the language; make_loc.py writes them."""
    data = {'PUSSR_kb_native_id': str(NATIVE_LAYOUT.get(lang, 0))}
    if lang in LANG_BUTTONS:
        data['PUSSR_key_lang_to_native'], data['PUSSR_key_lang_to_lat'] = LANG_BUTTONS[lang]
    return data


# ---------------------------------------------------------------- the presets
def name_codes(word):
    """The codes of a name written with a capital first letter: Cyrillic 31..63, +100 for the capital."""
    codes = []
    for i, ch in enumerate(word):
        if ch.upper() not in CODE_OF:
            raise SystemExit(f'PUSSR_identity.py: the letter "{ch}" of "{word}" is not in the alphabet of the keyboard')
        codes.append(CODE_OF[ch.upper()] + (CAPITAL if i == 0 else 0))
    return codes


def gen_identity_effects():
    """common/scripted_effects/PUSSR_identity_generated_effects.txt: the three heroes of PRESETS and the draw among them.
    The alias is written the way the player writes it (the arrays of letter codes), then the look, then the name of the
    character (PUSSR_apply_hero_name_effect). COUNTRY scope (SOV)."""
    if sorted(p[0] for p in PRESETS) != [1, 2, 3] or START_1939_PRESET not in (p[0] for p in PRESETS):
        raise SystemExit('PUSSR_identity.py: PRESETS must have the looks 1, 2 and 3, and START_1939_PRESET one of them')
    out = [HEADER, '# The pack of the author (13 December 2026): ' + ', '.join(f'{p[1]} {p[2]} (look {p[0]})' for p in PRESETS) + '.',
           '# Used: the Soviet Union of the AI at the start of any scenario (the preset %d on the first day, the draw by the event' % START_1939_PRESET,
           '# pussr.900 on the second), the Soviet Union of a human in the scenario of 1939 (the preset %d).' % START_1939_PRESET,
           '# Call: PUSSR_init_identity_effect.', '']
    for look, first, last in PRESETS:
        for word, size, label in ((first, MAX_FIRST, 'first name'), (last, MAX_LAST, 'surname')):
            if len(word) > size:
                raise SystemExit(f'PUSSR_identity.py: the {label} "{word}" is longer than {size} letters')
        out.append('PUSSR_identity_preset_%d_effect = {' % look)
        for word, array in ((first, 'PUSSR_first'), (last, 'PUSSR_last')):
            out.append('\tclear_array = %s' % array)
            out += ['\tadd_to_array = { %s = %d }' % (array, c) for c in name_codes(word)]
        out += ['\tPUSSR_set_look_%d_effect = yes' % look, '\tPUSSR_apply_hero_name_effect = yes', '}', '']
    # the draw: the seed is made of the numbers of the country of the human player (his regions and factories), so the draw
    # differs between countries and not between games of one country (the first throw of a new game is always the same)
    out += ['PUSSR_identity_random_preset_effect = {',
            '\tset_temp_variable = { t_seed_days = global.num_days }',
            '\tset_temp_variable = { t_seed_a = 0 }', '\tset_temp_variable = { t_seed_b = 0 }', '\tset_temp_variable = { t_seed_c = 0 }',
            '\tevery_country = {', '\t\tlimit = { is_ai = no }',
            '\t\tadd_to_temp_variable = { t_seed_a = num_owned_states }',
            '\t\tadd_to_temp_variable = { t_seed_b = num_of_civilian_factories }',
            '\t\tadd_to_temp_variable = { t_seed_c = num_of_military_factories }', '\t}',
            '\tPUSSR_lot_seed_effect = yes', '\trandom_list = {', '\t\tseed = PUSSR_lot_seed']
    for look, first, last in PRESETS:
        out += ['\t\t1 = { PUSSR_identity_preset_%d_effect = yes }' % look]
    out += ['\t}', '}', '']
    return '\n'.join(out)


# ---------------------------------------------------------------- scripted localisation
def gen_name_scripted_loc():
    out = [HEADER,
           '# COUNTRY scope (always called as [SOV.<name>]). The alias of the hero, letter by letter:',
           '# PUSSR_F<i> / PUSSR_L<i> - letter i of the first name / surname ("" past the end);',
           '# capital letters (code > 100) go through PUSSR_<F|L><i>U to keep the lists short.', '']
    for prefix, array, size in FIELDS:
        for i in range(size):
            out.append('defined_text = {\n\tname = PUSSR_%s%d' % (prefix, i))
            out.append('\ttext = {\n\t\ttrigger = { check_variable = { %s^num < %d } }\n'
                       '\t\tlocalization_key = PUSSR_ch_none\n\t}' % (array, i + 1))
            out.append('\ttext = {\n\t\ttrigger = { check_variable = { %s^%d > %d } }\n'
                       '\t\tlocalization_key = PUSSR_%s%d_capital\n\t}' % (array, i, CAPITAL - 1, prefix, i))
            for code in sorted(list(LETTERS) + list(SPECIALS)):
                out.append('\ttext = {\n\t\ttrigger = { check_variable = { %s^%d = %d } }\n'
                           '\t\tlocalization_key = PUSSR_ch_%d\n\t}' % (array, i, code, code))
            out.append('\ttext = {\n\t\tlocalization_key = PUSSR_ch_none\n\t}\n}\n')
            out.append('defined_text = {\n\tname = PUSSR_%s%dU' % (prefix, i))
            for code in sorted(LETTERS):
                out.append('\ttext = {\n\t\ttrigger = { check_variable = { %s^%d = %d } }\n'
                           '\t\tlocalization_key = PUSSR_ch_%d\n\t}' % (array, i, code + CAPITAL, code + CAPITAL))
            out.append('\ttext = {\n\t\tlocalization_key = PUSSR_ch_none\n\t}\n}\n')
    out.append('# The layout that the language of the game adds to the Latin one (NATIVE_LAYOUT): the number is the string of the\n'
               '# localisation; PUSSR_open_name_window_effect reads it into PUSSR_kb_native.\n'
               'defined_text = {\n\tname = PUSSR_GetKbNative\n\ttext = {\n\t\tlocalization_key = PUSSR_kb_native_id\n\t}\n}\n')
    return '\n'.join(out)


# ---------------------------------------------------------------- windows
KEY_W, KEY_H, KEY_GAP = 38, 36, 4
NAME_W, NAME_H = 600, 426
LOOK_W, LOOK_H = 600, 400
# One layout at a time, in the standard keyboard layouts; a button switches between them
# (PUSSR_kb_lang: 1 Latin / QWERTY, 2 Cyrillic / JCUKEN, 3 German / QWERTZ and the row of umlauts, 4 French / AZERTY and the
# row of the French letters, 5 Spanish / QWERTY with N-tilde and the row of the accented vowels, 6 Polish / QWERTY and the row
# of the Polish letters, 7 Portuguese / QWERTY with C-cedilla and the row of eleven accented vowels).
# Only the layouts that the language of the game allows are offered
# (NATIVE_LAYOUT above): QWERTY always, the layout of the language as the second one.
LAYOUTS = {
    1: ('QWERTYUIOP', 'ASDFGHJKL', 'ZXCVBNM'),
    2: ('ЙЦУКЕНГШЩЗХЪ', 'ФЫВАПРОЛДЖЭ', 'ЯЧСМИТЬБЮЁ'),
    3: ('QWERTZUIOP', 'ASDFGHJKL', 'YXCVBNM', GERMAN),
    4: ('AZERTYUIOP', 'QSDFGHJKLM', 'WXCVBN', FRENCH),                    # eleven letters in the row, as in Portuguese
    5:('QWERTYUIOP', 'ASDFGHJKLÑ', 'ZXCVBNM', 'ÁÉÍÓÚÜ'),
    6: ('QWERTYUIOP', 'ASDFGHJKL', 'ZXCVBNM', 'ĄĆĘŁŃÓŚŹŻ'),
    7: ('QWERTYUIOP', 'ASDFGHJKLÇ', 'ZXCVBNM', 'ÁÀÂÃÉÊÍÓÔÕÚ'),   # the row is wider than the first one: it sticks out by half a key (row_shift)
}
# The windows: (window, scripted GUI, the layouts it offers, the condition on the number of the layout of the language
# PUSSR_kb_native under which the game gets this window). A layout with a fourth row makes the window taller (by one row of
# keys), so the games that have one get a window of their own and the others keep the old one; the height does not depend on
# the layout shown now, so it does not jump. Every number of NATIVE_LAYOUT must be covered by exactly one window (validate.py).
NAME_WINDOWS = (('PUSSR_name_window', 'PUSSR_name_gui', (1, 2), '< 3'),
                ('PUSSR_name_window_ext', 'PUSSR_name_gui_ext', (1, 3), '= 3'),
                ('PUSSR_name_window_es', 'PUSSR_name_gui_es', (1, 5), '= 5'),
                ('PUSSR_name_window_pt', 'PUSSR_name_gui_pt', (1, 7), '= 7'),
                ('PUSSR_name_window_fr', 'PUSSR_name_gui_fr', (1, 4), '= 4'),
                ('PUSSR_name_window_pl', 'PUSSR_name_gui_pl', (1, 6), '= 6'))
ROW_SHIFT = (0, 21, 63)           # the rows are staggered like on a real keyboard; the fourth row is centred (row_shift)


def window_shows(condition, native):
    """Does the window with this condition ('< 3', '= 3') on PUSSR_kb_native show in a game whose layout number is native?"""
    op, value = condition.split()
    return {'<': native < int(value), '=': native == int(value), '>': native > int(value)}[op]


def row_shift(rows, r):
    """The shift of the row r of a layout: the three rows are staggered like on a real keyboard, the fourth is centred under
    the first (German 126, Spanish 84, Portuguese -21: eleven keys against ten)."""
    if r < len(ROW_SHIFT):
        return ROW_SHIFT[r]
    return (len(rows[0]) - len(rows[r])) * (KEY_W + KEY_GAP) // 2


KEYS_Y = 178
CODE_OF = {ch: code for code, ch in LETTERS.items()}

# ---------------------------------------------------------------- the three heroes of the author (13 December 2026)
# The pack the game picks from when nobody types an alias: a human plays another country than the Soviet Union (the
# Soviet Union is the AI's: Alla on the first day, the draw on the second), and the default hero of the scenario of 1939
# for a human who plays the Soviet Union. The
# number of a preset is the number of its look (PUSSR_look_<n>): 1 male, 2 female, 3 robot.
PRESETS = ((1, 'Веньямин', 'Победоносцев'), (2, 'Алла', 'Первомайская'), (3, 'Клод', 'Дымов'))
START_1939_PRESET = 2             # Alla Pervomayskaya: the hero of the save of the author


def _text(name, x, y, key, width, font='hoi_18mbs', fmt='left', height=24):
    return ('\t\tinstantTextBoxType = {\n\t\t\tname = "%s"\n\t\t\tposition = { x = %d y = %d }\n'
            '\t\t\tfont = "%s"\n\t\t\ttext = "%s"\n\t\t\tformat = %s\n\t\t\tmaxWidth = %d\n\t\t\tmaxHeight = %d\n'
            '\t\t\talwaystransparent = yes\n\t\t}\n' % (name, x, y, font, key, fmt, width, height))


def _button(name, x, y, sprite, text=None, font='hoi_18mbs', tooltip=None):
    s = ('\t\tbuttonType = {\n\t\t\tname = "%s"\n\t\t\tposition = { x = %d y = %d }\n'
         '\t\t\tquadTextureSprite = "%s"\n' % (name, x, y, sprite))
    if text:
        s += '\t\t\tbuttonText = "%s"\n' % text
    s += '\t\t\tbuttonFont = "%s"\n' % font  # always: a button without a font logs an error
    if tooltip:
        s += '\t\t\tpdx_tooltip = "%s"\n' % tooltip
    return s + '\t\t\tclicksound = click_default\n\t\t}\n'


def _icon(name, x, y, sprite):
    return ('\t\ticonType = {\n\t\t\tname = "%s"\n\t\t\tposition = { x = %d y = %d }\n'
            '\t\t\tspriteType = "%s"\n\t\t\talwaystransparent = yes\n\t\t}\n' % (name, x, y, sprite))


def _window(name, w, h, body):
    return ('\tcontainerWindowType = {\n\t\tname = "%s"\n\t\tposition = { x = %d y = %d }\n'
            '\t\tsize = { width = %d height = %d }\n\t\torientation = center\n\t\tmoveable = yes\n'
            '\t\tclipping = no\n\n'
            '\t\tbackground = {\n\t\t\tname = "Background"\n\t\t\tspriteType = "GFX_tiled_window_thin_border2"\n\t\t}\n\n'
            % (name, -w // 2, -h // 2, w, h)) + body + '\t}\n'


def key_positions(layouts):
    """[(button, code, x, y, layouts)] of every letter key of an alias window that offers these layouts. A letter on the same
    place in several layouts is one button (visible in all of them); a letter on another place (Y and Z of QWERTZ) is a
    button of its own: key_<code> for the first place, key_<code>_2 for the second."""
    where, order = {}, []
    step = KEY_W + KEY_GAP
    for lang in layouts:
        rows = LAYOUTS[lang]
        x0 = (NAME_W - (len(rows[0]) * step - KEY_GAP)) // 2
        for r, row in enumerate(rows):
            for n, ch in enumerate(row):
                spot = (CODE_OF[ch], x0 + row_shift(rows, r) + n * step, KEYS_Y + r * (KEY_H + 2))
                if spot not in where:
                    where[spot] = []
                    order.append(spot)
                where[spot].append(lang)
    out, seen = [], {}
    for spot in order:
        code = spot[0]
        seen[code] = seen.get(code, 0) + 1
        button = 'key_%d' % code if seen[code] == 1 else 'key_%d_%d' % (code, seen[code])
        out.append((button, code, spot[1], spot[2], tuple(where[spot])))
    return out


def key_visible(button_layouts, layouts):
    """The condition under which a key of an alias window that offers these layouts is visible."""
    latin = {n for n in layouts if n != 2}
    if set(button_layouts) == latin:
        return 'PUSSR_kb_is_latin = yes'
    if set(button_layouts) == {2}:
        return 'NOT = { PUSSR_kb_is_latin = yes }'
    if len(button_layouts) == 1:
        return 'check_variable = { PUSSR_kb_lang = %d }' % button_layouts[0]
    raise SystemExit(f'PUSSR_identity.py: a key in the layouts {button_layouts} of the window {layouts} has no condition')


def gen_gui():
    # --- the look
    body = _text('look_title', 20, 16, 'PUSSR_look_title', LOOK_W - 40, 'hoi_24header', 'center', 30)
    body += _text('look_hint', 30, 50, 'PUSSR_look_hint', LOOK_W - 60, 'hoi_16mbs', 'center', 40)
    for n, look in enumerate(LOOKS, 1):
        x = 42 + (n - 1) * 180
        body += _button('look_%d' % n, x, 96, 'GFX_portrait_PUSSR_hero_%s' % look)
        body += _icon('look_frame_%d' % n, x - 6, 90, 'GFX_PUSSR_look_frame')
        body += _text('look_name_%d' % n, x - 10, 312, 'PUSSR_look_name_%d' % n, 176, 'hoi_18mbs', 'center')
    body += _button('look_done', (LOOK_W - 123) // 2, 348, 'GFX_button_123x34', 'PUSSR_identity_done')
    look = _window('PUSSR_look_window', LOOK_W, LOOK_H, body)

    # --- the alias: one window per set of layouts (NAME_WINDOWS)
    names = ''
    for window, _gui, layouts, _native in NAME_WINDOWS:
        rows = max(len(LAYOUTS[n]) for n in layouts)
        body = _text('name_title', 20, 16, 'PUSSR_name_title', NAME_W - 40, 'hoi_24header', 'center', 30)
        body += _text('name_hint', 30, 50, 'PUSSR_name_hint', NAME_W - 60, 'hoi_16mbs', 'center', 40)
        for field, x, label in (('first', 40, 'PUSSR_name_first_label'), ('last', 330, 'PUSSR_name_last_label')):
            body += _text('label_' + field, x, 92, label, 230, 'hoi_16mbs')
            body += _button('field_' + field, x, 112, 'GFX_PUSSR_field', tooltip='PUSSR_name_field_tt')
            body += _icon('field_%s_active' % field, x, 112, 'GFX_PUSSR_field_active')
            body += _text('text_' + field, x + 8, 117, 'PUSSR_kb_%s_text' % field, 216)
        body += _text('name_preview', 30, 150, 'PUSSR_name_preview', NAME_W - 60, 'hoi_18mbs', 'center')
        for button, code, x, y, _layouts in key_positions(layouts):
            body += _button(button, x, y, 'GFX_PUSSR_key', 'PUSSR_key_%d' % code)
        y = KEYS_Y + rows * (KEY_H + 2) + 12
        x = 48
        # the language button names the layout it switches to (the layout of the language of the game, or English QWERTY);
        # only one of the two is visible
        body += _button('key_lang_to_native', x, y, 'GFX_button_123x34', 'PUSSR_key_lang_to_native', tooltip='PUSSR_key_lang_tt')
        body += _button('key_lang_to_lat', x, y, 'GFX_button_123x34', 'PUSSR_key_lang_to_lat', tooltip='PUSSR_key_lang_tt')
        body += _button('key_caps', x + 127, y, 'GFX_PUSSR_key', 'PUSSR_key_caps', tooltip='PUSSR_key_caps_tt')
        body += _button('key_%d' % SPACE, x + 169, y, 'GFX_button_123x34', 'PUSSR_key_space')
        body += _button('key_%d' % HYPHEN, x + 296, y, 'GFX_PUSSR_key', 'PUSSR_key_hyphen')
        body += _button('key_%d' % APOSTROPHE, x + 338, y, 'GFX_PUSSR_key', 'PUSSR_key_apostrophe')
        body += _button('key_backspace', x + 380, y, 'GFX_button_123x34', 'PUSSR_key_backspace')
        body += _text('caps_line', 30, y + 40, 'PUSSR_kb_caps_line', NAME_W - 60, 'hoi_16mbs', 'center', 20)
        body += _button('key_clear', 70, y + 64, 'GFX_button_123x34', 'PUSSR_key_clear')
        body += _button('name_done', NAME_W - 70 - 123, y + 64, 'GFX_button_123x34', 'PUSSR_identity_done')
        names += '\n' + _window(window, NAME_W, NAME_H + (rows - 3) * (KEY_H + 2), body)
    return HEADER + 'guiTypes = {\n\n' + look + names + '}\n'


def gen_scripted_gui():
    out = [HEADER, 'scripted_gui = {', '',
           '\t# The look of the hero: three portraits. Shown at game start and by the decision "Change the look".',
           '\tPUSSR_look_gui = {', '\t\tcontext_type = player_context', '\t\twindow_name = "PUSSR_look_window"', '',
           '\t\tvisible = {\n\t\t\thas_country_flag = PUSSR_look_window_open\n\t\t}', '',
           '\t\tai_enabled = { always = no }', '', '\t\teffects = {']
    for n in range(1, len(LOOKS) + 1):
        out.append('\t\t\tlook_%d_click = {\n\t\t\t\tPUSSR_set_look_%d_effect = yes\n\t\t\t}' % (n, n))
    out.append('\t\t\tlook_done_click = {\n\t\t\t\tPUSSR_close_look_window_effect = yes\n\t\t\t}\n\t\t}')
    out.append('\n\t\ttriggers = {')
    for n in range(1, len(LOOKS) + 1):
        out.append('\t\t\tlook_frame_%d_visible = {\n\t\t\t\tPUSSR_has_look_%d = yes\n\t\t\t}' % (n, n))
    out.append('\t\t}\n\t}\n')

    # The alias of the hero: an on-screen keyboard (the game has no text input for mods). One scripted GUI per window: the
    # window follows the number of the layout of the language of the game (see NAME_WINDOWS).
    for window, gui, layouts, native in NAME_WINDOWS:
        which = 'PUSSR_kb_native %s' % native
        buttons = key_positions(layouts)
        out += ['\t# The alias of the hero: an on-screen keyboard (the game has no text input for mods).',
                '\t# Shown at game start after the look and by the decision "Change the alias"; this window is for the games '
                'where %s.' % which.replace('PUSSR_kb_native', 'the layout number of the language'),
                '\t%s = {' % gui, '\t\tcontext_type = player_context', '\t\twindow_name = "%s"' % window, '',
                '\t\tvisible = {\n\t\t\thas_country_flag = PUSSR_name_window_open\n\t\t\tcheck_variable = { %s }\n\t\t}' % which, '',
                '\t\tai_enabled = { always = no }', '', '\t\teffects = {']
        for button, code in sorted(((b[0], b[1]) for b in buttons), key=lambda t: (t[1], t[0])):
            out.append('\t\t\t%s_click = {\n\t\t\t\tset_temp_variable = { pussr_key = %d }\n'
                       '\t\t\t\tPUSSR_kb_type_effect = yes\n\t\t\t}' % (button, code))
        for code in sorted(SPECIALS):
            out.append('\t\t\tkey_%d_click = {\n\t\t\t\tset_temp_variable = { pussr_key = %d }\n'
                       '\t\t\t\tPUSSR_kb_type_effect = yes\n\t\t\t}' % (code, code))
        for button, effect in (('key_lang_to_native', 'PUSSR_kb_native_effect'), ('key_lang_to_lat', 'PUSSR_kb_latin_effect'),
                               ('key_caps', 'PUSSR_kb_toggle_caps_effect'), ('key_backspace', 'PUSSR_kb_backspace_effect'),
                               ('key_clear', 'PUSSR_kb_clear_effect'), ('field_first', 'PUSSR_kb_select_first_effect'),
                               ('field_last', 'PUSSR_kb_select_last_effect'), ('name_done', 'PUSSR_close_name_window_effect')):
            out.append('\t\t\t%s_click = {\n\t\t\t\t%s = yes\n\t\t\t}' % (button, effect))
        out.append('\t\t}')
        out.append('\n\t\ttriggers = {\n'
                   '\t\t\tfield_first_active_visible = {\n\t\t\t\tcheck_variable = { PUSSR_kb_field = 1 }\n\t\t\t}\n'
                   '\t\t\tfield_last_active_visible = {\n\t\t\t\tcheck_variable = { PUSSR_kb_field = 2 }\n\t\t\t}\n'
                   # the button to the layout of the language: only on English QWERTY and only in a game that has such a layout;
                   # the button back to English: on any other layout
                   '\t\t\tkey_lang_to_native_visible = {\n\t\t\t\tcheck_variable = { PUSSR_kb_lang = 1 }\n'
                   '\t\t\t\tcheck_variable = { PUSSR_kb_native > 1 }\n\t\t\t}\n'
                   '\t\t\tkey_lang_to_lat_visible = {\n\t\t\t\tNOT = { check_variable = { PUSSR_kb_lang = 1 } }\n\t\t\t}')
        for button, code, x, y, button_layouts in buttons:  # only the keys of the chosen layout
            out.append('\t\t\t%s_visible = {\n\t\t\t\t%s\n\t\t\t}' % (button, key_visible(button_layouts, layouts)))
        out.append('\t\t}\n\t}\n')
    out.append('}\n')
    return '\n'.join(out)
