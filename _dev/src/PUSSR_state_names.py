"""The names of the states for the lists of "Transfer a State" / "Take over a State" (the author, 30 December 2026).

Script cannot read or compare a name, so the alphabet is counted here, from the texts of the game and of the mod, for
every language of the mod:
- gen_effects(game): PUSSR_sn_<lang>_effect (SOV scope) puts the states into PUSSR_sn_order in the alphabet of the
  language and gives every state the codes of the first four letters of its first and second word (PUSSR_sn_c1, c2) -
  the search of the window compares these numbers. A state that has a name of its own under some owner stands by that
  name while the owner holds it.
"""
import glob
import os
import re

import PUSSR_identity as ID
from PUSSR_diplomacy_score import HEAD, LANGUAGES, MOD_DIR, _abc, _loc

CYRILLIC = 'абвгдежзийклмнопрстуфхцчшщъыьэюя'  # ё is read as е
LATIN = 'abcdefghijklmnopqrstuvwxyz'
LETTERS_MAX = 4  # the letters of a word the search compares
BASE = 36


def alphabet(lang):
    return CYRILLIC if lang == 'russian' else LATIN


def _code(word, lang):
    """The first LETTERS_MAX letters of a word as a number in base 36; a letter with a sign counts as its plain one."""
    letters = alphabet(lang)
    digits = []
    for ch in _abc(word, lang).replace('\uffff', ''):
        if ch in letters:
            digits.append(letters.index(ch) + 1)
        if len(digits) == LETTERS_MAX:
            break
    digits += [0] * (LETTERS_MAX - len(digits))
    value = 0
    for d in digits:
        value = value * BASE + d
    return value


def _codes(name, lang):
    words = [w for w in re.split(r'[\s\-–/()]+', name) if _code(w, lang)]
    return (_code(words[0], lang) if words else 0, _code(words[1], lang) if len(words) > 1 else 0)


def _states(game):
    """(id, the key of the name) of every state of the map."""
    out = []
    for p in sorted(glob.glob(os.path.join(game, 'history', 'states', '*.txt'))):
        with open(p, encoding='utf-8-sig', errors='replace') as fh:
            text = re.sub(r'#.*', '', fh.read())
        number = re.search(r'\bid\s*=\s*(\d+)', text)
        key = re.search(r'\bname\s*=\s*"?([A-Za-z0-9_]+)"?', text)
        out.append((int(number.group(1)), key.group(1) if key else f'STATE_{number.group(1)}'))
    return sorted(out)


def _rows(game, lang):
    """[(sort key, state id, the codes, (tags that give this name | None), tags to leave out)] of a language."""
    states = _states(game)
    keys = {k for _, k in states}
    own = re.compile(r'^([A-Z][A-Z0-9]{2})_(STATE_\d+)$')
    texts = {}
    for root in (game, MOD_DIR):
        folder = os.path.join(root, 'localisation', lang)
        texts.update(_loc(folder, lambda k: k in keys or bool(own.match(k))))
    by_state = {}  # key of the name -> {the name: [tags]}
    for k, v in texts.items():
        m = own.match(k)
        if m and m.group(2) in keys and '$' not in v and '[' not in v:
            by_state.setdefault(m.group(2), {}).setdefault(v, []).append(m.group(1))
    rows = []
    for number, key in states:
        plain = texts.get(key, key)
        others = []
        for name, tags in by_state.get(key, {}).items():
            if name != plain:
                others += tags
                rows.append((_abc(name, lang), number, _codes(name, lang), tuple(sorted(tags)), ()))
        rows.append((_abc(plain, lang), number, _codes(plain, lang), None, tuple(sorted(others))))
    return sorted(rows, key=lambda r: (r[0], r[1]))


def gen_effects(game):
    out = [HEAD, '# SOV scope: PUSSR_sn_order - the states in the alphabet of the language; PUSSR_sn_c1, c2 of a state -',
           '# the codes of the first letters of the two first words of its name (the search of "Transfer a State")', '']
    for lang, short in LANGUAGES:
        out += [f'PUSSR_sn_{short}_effect = {{', '\tclear_array = PUSSR_sn_order',
                f'\tset_variable = {{ PUSSR_sn_cyr = {1 if lang == "russian" else 0} }}']
        for _, number, (c1, c2), tags, without in _rows(game, lang):
            body = (f'set_variable = {{ PUSSR_sn_c1 = {c1} }} set_variable = {{ PUSSR_sn_c2 = {c2} }} '
                    f'SOV = {{ add_to_array = {{ PUSSR_sn_order = PREV }} }}')
            if tags:
                who = ' '.join(f'original_tag = {t}' for t in tags)
                limit = f'OWNER = {{ OR = {{ {who} }} }}' if len(tags) > 1 else f'OWNER = {{ {who} }}'
            elif without:
                who = ' '.join(f'original_tag = {t}' for t in without)
                limit = f'NOT = {{ OWNER = {{ OR = {{ {who} }} }} }}'
            else:
                out.append(f'\t{number} = {{ {body} }}')
                continue
            out.append(f'\t{number} = {{ if = {{ limit = {{ {limit} }} {body} }} }}')
        out += ['}', '']
    return '\n'.join(out) + '\n'


# ---------------------------------------------------------------- the on-screen keyboard of the search
# HOI4 gives a mod no text input: the search of the list is typed on a keyboard of its own window (the author, 30
# December 2026: a click on the line of the search opens it beside the list; it has a cross). Two keyboards: JCUKEN
# for the Russian game (PUSSR_sn_cyr = 1), QWERTY for the others (their letters with signs count as the plain ones).
ROWS = {'ru': ('ЙЦУКЕНГШЩЗХЪ', 'ФЫВАПРОЛДЖЭ', 'ЯЧСМИТЬБЮ'), 'en': ('QWERTYUIOP', 'ASDFGHJKL', 'ZXCVBNM')}
ROW_SHIFT = (0, 21, 63)
KB_W, KB_H = 540, 206


def _keys():
    """(element, language of the keyboard, place of the letter in the alphabet, x, y, the key of its label)."""
    out = []
    step = ID.KEY_W + ID.KEY_GAP
    for lang, rows in ROWS.items():
        letters = CYRILLIC if lang == 'ru' else LATIN
        x0 = (KB_W - (len(rows[0]) * step - ID.KEY_GAP)) // 2
        for r, row in enumerate(rows):
            for n, ch in enumerate(row):
                k = letters.index(ch.lower()) + 1
                out.append((f'PUSSR_ci_tr_key_{lang}_{k}', lang, k, x0 + ROW_SHIFT[r] + n * step,
                            44 + r * (ID.KEY_H + 2), f'PUSSR_key_{ID.CODE_OF[ch]}'))
    return out


def gen_gui():
    body = ('\t\tinstantTextBoxType = {\n\t\t\tname = "PUSSR_ci_tr_kb_title"\n\t\t\tposition = { x = 20 y = 14 }\n'
            '\t\t\tfont = "hoi_18mbs"\n\t\t\ttext = "PUSSR_ci_tr_kb_title"\n\t\t\tmaxWidth = %d\n\t\t\tmaxHeight = 24\n'
            '\t\t\tformat = centre\n\t\t\talwaystransparent = yes\n\t\t}\n' % (KB_W - 40))
    body += ('\t\tbuttonType = {\n\t\t\tname = "PUSSR_ci_tr_kb_close"\n\t\t\tposition = { x = %d y = 8 }\n'
             '\t\t\tquadTextureSprite = "GFX_closebutton"\n\t\t\tbuttonFont = "hoi_16mbs"\n'
             '\t\t\tclicksound = click_close\n\t\t}\n' % (KB_W - 40))
    for element, _, _, x, y, label in _keys():
        body += ID._button(element, x, y, 'GFX_PUSSR_key', label)
    body += ID._button('PUSSR_ci_tr_kb_back', (KB_W - 123) // 2, 44 + 3 * (ID.KEY_H + 2) + 4, 'GFX_button_123x34',
                       'PUSSR_key_backspace', 'hoi_16mbs')
    return (HEAD + 'guiTypes = {\n\n\t# the keyboard of the search of "Transfer a State", on the left of the list\n'
            '\tcontainerWindowType = {\n\t\tname = "PUSSR_ci_tr_kb_window"\n\t\tposition = { x = -1040 y = 70 }\n'
            '\t\tsize = { width = %d height = %d }\n\t\torientation = UPPER_RIGHT\n\t\tmoveable = yes\n'
            '\t\tclick_to_front = yes\n\n\t\tbackground = {\n\t\t\tname = "Background"\n'
            '\t\t\tquadTextureSprite = "GFX_tiled_window_pol_goal"\n\t\t}\n\n' % (KB_W, KB_H)) + body + '\t}\n}\n'


def gen_scripted_gui():
    out = [HEAD, 'scripted_gui = {', '\tPUSSR_ci_tr_kb_gui = {', '\t\tcontext_type = player_context',
           '\t\twindow_name = "PUSSR_ci_tr_kb_window"', '',
           '\t\tvisible = {', '\t\t\tis_ai = no', '\t\t\thas_country_flag = PUSSR_ci_tr_open',
           '\t\t\thas_country_flag = PUSSR_ci_tr_kb', '\t\t}', '', '\t\tai_enabled = { always = no }', '',
           '\t\ttriggers = {']
    for element, lang, _, _, _, _ in _keys():
        cond = 'check_variable = { PUSSR_sn_cyr = 1 }'
        out.append(f'\t\t\t{element}_visible = {{ {cond if lang == "ru" else "NOT = { " + cond + " }"} }}')
    out += ['\t\t}', '', '\t\teffects = {',
            '\t\t\tPUSSR_ci_tr_kb_close_click = { clr_country_flag = PUSSR_ci_tr_kb }',
            '\t\t\tPUSSR_ci_tr_kb_back_click = { PUSSR_ci_tr_kb_back_effect = yes }']
    for element, _, k, _, _, _ in _keys():
        out.append(f'\t\t\t{element}_click = {{ set_temp_variable = {{ t_k = {k} }} PUSSR_ci_tr_kb_type_effect = yes }}')
    out += ['\t\t}', '\t}', '}', '']
    return '\n'.join(out)


def gen_scripted_loc():
    """PUSSR_GetSearch1..4 - the typed letters of the search line; the first one is the hint while nothing is typed."""
    out = [HEAD]
    for i in range(1, LETTERS_MAX + 1):
        out += ['defined_text = {', f'\tname = PUSSR_GetSearch{i}',
                '\ttext = {', f'\t\ttrigger = {{ check_variable = {{ SOV.PUSSR_ci_tr_kb_n < {i} }} }}',
                f'\t\tlocalization_key = {"PUSSR_ci_tr_search_hint" if i == 1 else "PUSSR_ch_none"}', '\t}']
        for _, lang, k, _, _, label in _keys():
            cyr = 1 if lang == 'ru' else 0
            out += ['\ttext = {', f'\t\ttrigger = {{ check_variable = {{ SOV.PUSSR_sn_cyr = {cyr} }} '
                    f'check_variable = {{ SOV.PUSSR_ci_tr_kb_{i} = {k} }} }}', f'\t\tlocalization_key = {label}', '\t}']
        out += ['\ttext = { localization_key = PUSSR_ch_none }', '}', '']
    return '\n'.join(out)
