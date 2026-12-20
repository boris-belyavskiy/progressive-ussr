"""Translations of the mod's texts into the other languages of the game.

    py -I -X utf8 _dev/tools/translate.py status                          how much is translated, per language
    py -I -X utf8 _dev/tools/translate.py start german                    begin a language (folder + glossary)
    py -I -X utf8 _dev/tools/translate.py todo german --module economy    the next texts to translate, as JSON
    py -I -X utf8 _dev/tools/translate.py put german <file.json>          accept translations {"KEY": "text"}
    py -I -X utf8 _dev/tools/translate.py vanilla german "Пятилетний план"   the game's own wording
    py -I -X utf8 _dev/tools/translate.py check                           every stored translation once more
    py -I -X utf8 _dev/tools/translate.py audit                           the English text against the Russian one
    py -I -X utf8 _dev/tools/translate.py audit --portions 32             the portions for the readers (RU+EN, thousand signs)
    py -I -X utf8 _dev/tools/translate.py audit --dump 3 --out f.txt      one portion as text for a reader
    py -I -X utf8 _dev/tools/translate.py audit --names --out f.txt       the short names, for the glossary
    py -I -X utf8 _dev/tools/translate.py audit --proposals f.json        check proposed English texts {"KEY": "text"}
    py -I -X utf8 _dev/tools/translate.py audit --apply f.json            check them and write the accepted ones into _dev/src
    py -I -X utf8 _dev/tools/translate.py audit --extract reply.md --out f.json   the json block of a reader's answer

How it is laid out (project-architect, 2026-12-14; rules for the translator: _dev/rules/translations.md):
  - The source of every text is _dev/src/PUSSR_loc*.py: (key, Russian, English). Russian is the original the
    author writes; English is written with it. Both are never touched by this script.
  - A translation lives in _dev/src/lang/<language>/<module>.json as {key: {"src": hash of the Russian text,
    "text": translation}}. The files are written by `put` only - never by hand.
  - A translation whose Russian text has changed since is STALE: the game gets the English text for that key
    until it is translated again (English follows every change of the Russian; an old translation may now lie
    about a number or a condition). Texts that are equal in Russian and English need no translation.
  - make_loc.py writes localisation/<language>/PUSSR_l_<language>.yml for every started language.
  - `put` refuses a text that lost or gained a piece of script: [scripted text], $KEY$, £icon, §colour.
"""
import argparse
import collections
import functools
import glob
import hashlib
import importlib
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import project as P  # noqa: E402

SRC = os.path.join(P.DEV, 'src')
LANG_DIR = os.path.join(SRC, 'lang')
# folders of the game's localisation other than russian and english (game 1.20)
LANGS = ('german', 'french', 'spanish', 'polish', 'braz_por', 'japanese', 'korean', 'simp_chinese')
GLOSSARY = '_glossary.md'
TOKENS = re.compile(r'\[[^\]\n]*\]|\$[^$\s]+\$|£[\w|]+|§.')
CYRILLIC = re.compile(r'[А-Яа-яЁё]')
LOC_LINE = re.compile(r'^\s*([\w.\-]+):\d*\s*"(.*)"\s*(?:#.*)?$')
# Keys whose text is data, not wording: the letters of the alias (Cyrillic -> Latin, ъ and ь -> nothing), the keys of the
# keyboard, the number of its layout (rules/translations.md). `todo` does not offer them, `audit` does not judge them.
DATA_KEYS = re.compile(r'^PUSSR_(?:ch_\w+|key_\d+|key_lang_to_(?:native|lat)|key_hyphen|key_apostrophe|kb_native_id)$')
# The forms of a country that only one language of the game has (15.12.2026, project-architect). `file` is the game's own
# file of the grammar of countries (common/scripted_localisation) and `own` picks its calls by name: they show a text in
# that language only, so no other language may have them ([FROM.GetNameRuGen] leads to keys of RU_LOCKEYS_l_russian.yml).
# A language with a row here may use its forms where the English text names a country with GetNameDef or GetAdjective
# (that is how a country is told from a state): `lead` are the articles that stand right before [S.GetName], `nolen` do
# not count in the length. A new language needs a row only if the game has a grammar file for it.
GRAMMAR = {
    'russian': {'file': '00_scripted_localisation_countries_RU_loc.txt', 'own': r'Get\w+'},
    'french': {'file': 'FR_SCRIPTING_FULL_AUTOMATED.txt', 'own': r'Get(?:\w+NP(?:Cap)?|Adj[FM][SP])',
               'lead': r'Get(?:LeLaL|DuDelaDel|DuDeD|AuAlaAl|AuEnA)NP(?:Cap)?', 'nolen': r'Get\w+NP(?:Cap)?'}}
SAME_CALL = {'GetNameDefCap': 'GetNameDef', 'GetAdjectiveCap': 'GetAdjective'}  # the same in every language but Russian
COUNTRY_ENGLISH = ('GetName', 'GetNameDef', 'GetAdjective')                     # how the English text names a country
CALL = re.compile(r'^\[(?:(.*)\.)?(\w+)\]$')                                   # [scope.Call]
# The typography of the game in a language: `put` sets it itself (a translator cannot see the sign), `check` guards it.
# French: a no-break space before : ; ! ? and the closing quote, and after the opening one, as vanilla writes.
TYPO = {'french': [(r' (?=[:;!?»])', ' '), (r'(?<=«) ', ' ')]}
REPLACE_MODULE = 'PUSSR_replace'  # the pseudo source of the texts of the game that the mod writes again (see source())
LABEL = {'german': 'DE', 'french': 'FR', 'spanish': 'ES', 'polish': 'PL', 'braz_por': 'PT', 'japanese': 'JA', 'korean': 'KO',
         'simp_chinese': 'ZH'}  # the label of the translated text in the portions of the readers (portions)


def source():
    """{module name: [(key, Russian, English)]} in the order of the source files."""
    if SRC not in sys.path:
        sys.path.insert(0, SRC)
    out = collections.OrderedDict()
    for path in sorted(glob.glob(os.path.join(SRC, 'PUSSR_loc*.py'))):
        name = os.path.splitext(os.path.basename(path))[0]
        module = importlib.import_module(name)
        rows = []
        for _title, section in module.SECTIONS:
            rows += [(row[0], row[1], row[2]) for row in section]
        # the quotes of the loading screen (PUSSR_loc_tips.TIPS): the key is the place of the quote in the list, as the
        # game numbers them; make_loc.py writes them into its own files, not into PUSSR_l_<language>.yml
        rows += [(f'LOADING_TIP_{i}', ru, en) for i, (_id, ru, en) in enumerate(getattr(module, 'TIPS', ()))]
        out[name] = rows
    # The texts of the game itself that the mod writes again (the folder "replace"): the two descriptions of the screen of
    # 1939 (PUSSR_loc_start.REPLACE_VANILLA). They are translated like the rest; build.py writes them into the replace file of
    # every started language, the English text where there is no translation yet (14.12.2026).
    rep = importlib.import_module('PUSSR_loc_start').REPLACE_VANILLA
    out[REPLACE_MODULE] = [(key, rep['russian'][key], rep['english'][key]) for key in rep['russian'] if key in rep['english']]
    return out


def digest(text):
    return hashlib.sha1(text.encode('utf-8')).hexdigest()[:10]


def started():
    return [lang for lang in LANGS if os.path.isdir(os.path.join(LANG_DIR, lang))]


def load(lang, module):
    path = os.path.join(LANG_DIR, lang, module + '.json')
    if not os.path.isfile(path):
        return {}
    with open(path, encoding='utf-8') as fh:
        return json.load(fh)


def save(lang, module, data, order):
    path = os.path.join(LANG_DIR, lang, module + '.json')
    ordered = collections.OrderedDict((k, data[k]) for k in order if k in data)
    with open(path, 'w', encoding='utf-8', newline='\n') as fh:
        json.dump(ordered, fh, ensure_ascii=False, indent=1)
        fh.write('\n')


def lang_data(lang):
    """The keys of the keyboard that are data of the language (the number of its layout, the labels of the switch buttons):
    PUSSR_identity.lang_data. The other data keys are the English column."""
    if SRC not in sys.path:
        sys.path.insert(0, SRC)
    return importlib.import_module('PUSSR_identity').lang_data(lang)


def state(lang, src=None):
    """[(module, key, Russian, English, text for the game, 'same' | 'done' | 'stale' | 'missing')]."""
    out = []
    data = lang_data(lang)
    for module, rows in (src or source()).items():
        stored = load(lang, module)
        for key, ru, en in rows:
            if ru == en or not ru.strip() or DATA_KEYS.match(key):
                out.append((module, key, ru, en, data.get(key, en), 'same'))
                continue
            have = stored.get(key)
            if have and have.get('src') == digest(ru) and have.get('text'):
                out.append((module, key, ru, en, have['text'], 'done'))
            else:
                out.append((module, key, ru, en, en, 'stale' if have else 'missing'))
    return out


def ready(states):
    """A ready language: more rows translated than left (the author, 20.12.2026). The only place of this rule."""
    return states.count('done') > states.count('stale') + states.count('missing')


def texts(lang):
    """{key: text} for the game's file of this language: the translation, or English where there is none."""
    return {key: text for _m, key, _ru, _en, text, _s in state(lang)}


@functools.lru_cache(maxsize=None)
def own_calls(lang):
    """The names of the calls that only this language has (GRAMMAR), read from the game's file of its grammar."""
    row = GRAMMAR.get(lang)
    if not row:
        return frozenset()
    path = os.path.join(P.game_dir(), 'common', 'scripted_localisation', row['file'])
    if not os.path.isfile(path):
        raise SystemExit(f'translate.py: нет файла грамматики стран игры: {path}')
    with open(path, encoding='utf-8-sig', errors='replace') as fh:
        names = re.findall(r'(?m)^\s*name\s*=\s*(\w+)', fh.read())
    return frozenset(n for n in names if re.fullmatch(row['own'], n))


def foreign_calls(lang):
    """The names of the calls that belong to the other languages: they show nothing in this one."""
    return frozenset().union(*(own_calls(other) for other in GRAMMAR if other != lang)) - own_calls(lang)


def split_call(token):
    """(scope, name) of a [scope.Call] piece of script, (None, None) of any other piece."""
    m = CALL.match(token)
    return (m.group(1), m.group(2)) if m else (None, None)


def calls(lang, text):
    """The pieces of script of a text; the calls that mean the same (SAME_CALL) are made equal."""
    out = []
    for token in TOKENS.findall(text):
        scope, name = split_call(token)
        if name in SAME_CALL and lang != 'russian':
            token = f'[{scope}.{SAME_CALL[name]}]' if scope else f'[{SAME_CALL[name]}]'
        out.append(token)
    return out


def typo(lang, text):
    """(the text with the typography of the language, the number of changes); the pieces of script are not touched."""
    if lang not in TYPO:
        return text, 0
    parts, last, count = [], 0, 0
    for m in list(TOKENS.finditer(text)) + [None]:
        part = text[last:m.start() if m else len(text)]
        for pattern, sign in TYPO[lang]:
            part, n = re.subn(pattern, sign, part)
            count += n
        parts.append(part)
        if m:
            parts.append(m.group(0))
            last = m.end()
    return ''.join(parts), count


def country_problem(lang, en_calls, got, want, text):
    """For a language with its own forms of countries (GRAMMAR): why the calls of the text do not fit, or (got, want)
    without the calls that name a country - the rest must be equal as in any language."""
    row, own = GRAMMAR[lang], own_calls(lang)
    countries = {split_call(t)[0] for t in en_calls if split_call(t)[1] in ('GetNameDef', 'GetAdjective')}
    forms = own | set(COUNTRY_ENGLISH)

    def of_country(token):
        scope, name = split_call(token)
        return scope in countries and name in forms

    for token in got:
        scope, name = split_call(token)
        if name in own and scope not in countries:
            return f'форма страны {token}: у этой области в английском тексте нет GetNameDef или GetAdjective', None, None
    named = {split_call(t)[0] for t in got if of_country(t)}
    if named != {split_call(t)[0] for t in en_calls if of_country(t)}:
        return 'названы не те страны, что в английском тексте', None, None
    for m in TOKENS.finditer(text):
        scope, name = split_call(m.group(0))
        if scope and re.fullmatch(row['lead'], name) \
                and not re.match(r'[\s ]*(?:§[^!])?\[%s\.GetName\]' % re.escape(scope), text[m.end():]):
            return f'артикль {m.group(0)} стоит только прямо перед [{scope}.GetName]', None, None
    rest = collections.Counter(t for t in got.elements() if not of_country(t))
    return None, rest, collections.Counter(t for t in want.elements() if not of_country(t))


def problem(lang, ru, en, text):
    """Why this translation cannot be accepted, or None."""
    if not text or not text.strip():
        return 'пустой перевод'
    other = foreign_calls(lang)
    for token in TOKENS.findall(text):
        if split_call(token)[1] in other:
            return f'подстановка другого языка: {token}'
    got = collections.Counter(calls(lang, text))
    # the pieces of script of the Russian text, but not the substitutions of the Russian game: the other languages follow the English
    want_ru = collections.Counter(t for t in calls(lang, ru) if split_call(t)[1] not in other)
    en_calls = calls(lang, en)
    want_en = collections.Counter(en_calls)
    if 'lead' in GRAMMAR.get(lang, {}):
        why, got_rest, want_rest = country_problem(lang, en_calls, got, want_en, text)
        if why:
            return why
        got, want_en, want_ru = got_rest, want_rest, want_rest
    if got != want_ru and got != want_en:
        lost = ' '.join(sorted((want_ru - got).elements()))
        extra = ' '.join(sorted((got - want_ru).elements()))
        return 'куски скрипта не совпадают с исходным текстом' + (f'; потеряно: {lost}' if lost else '') \
            + (f'; лишнее: {extra}' if extra else '')
    if typo(lang, text)[1]:
        return 'поставьте неразрывный пробел перед : ; ! ? » и после « (это делает put)'
    if CYRILLIC.search(TOKENS.sub('', text)):
        return 'в переводе остались русские буквы'
    if text.count('\n') != ru.count('\n') and text.count('\n') != en.count('\n'):
        return f'число переносов строки другое (в исходном {ru.count(chr(10))}, в переводе {text.count(chr(10))})'
    if text.count('\\n') != ru.count('\\n') and text.count('\\n') != en.count('\\n'):  # the two signs \ and n: a line break of a replace text
        return f'число переносов «\\n» другое (в исходном {ru.count(chr(92) + "n")}, в переводе {text.count(chr(92) + "n")})'
    # a text that is only pieces of script and signs has nothing to translate: it equals the English one by nature
    if text.strip() == en.strip() and ' ' in en.strip() and len(en) > 30 and LETTERS.search(TOKENS.sub('', ru)):
        return 'перевод совпадает с английским текстом'
    nolen = GRAMMAR.get(lang, {}).get('nolen')
    size = len(text) if not nolen else len(TOKENS.sub(
        lambda m: '' if re.fullmatch(nolen, split_call(m.group(0))[1] or '') else m.group(0), text))
    if size > 1.5 * len(ru) + 10:
        return f'перевод длиннее русского текста больше чем в полтора раза ({size} знаков против {len(ru)})'
    return None


def pick(module, name):
    """Does the source file `module` answer the --module word? An exact name (PUSSR_loc, PUSSR_loc_army or just
    army) picks that file alone; otherwise any file with the word in its name."""
    if not name:
        return True
    name = name.lower()
    names = [m.lower() for m in source_names()]
    exact = [m for m in names if m in (name, 'pussr_loc_' + name)]
    return module.lower() in exact if exact else name in module.lower()


def source_names():
    return [os.path.splitext(os.path.basename(p))[0] for p in sorted(glob.glob(os.path.join(SRC, 'PUSSR_loc*.py')))] + [REPLACE_MODULE]


def problems():
    """Every stored translation checked again: (errors, notes). Used by validate.py."""
    errors, notes = [], []
    src = source()
    for lang in started():
        known = {}
        for module, rows in src.items():
            known.update({key: (ru, en) for key, ru, en in rows})
            for key, have in load(lang, module).items():
                if key not in known:
                    notes.append(f'{lang}/{module}.json: ключа {key} больше нет в текстах мода')
                    continue
                ru, en = known[key]
                if have.get('src') != digest(ru):
                    continue  # stale: the game gets English, `status` counts it
                why = problem(lang, ru, en, have.get('text', ''))
                if why:
                    errors.append(f'перевод {lang} {key}: {why}')
    for name in (os.listdir(LANG_DIR) if os.path.isdir(LANG_DIR) else []):
        # english has a folder of its own only for the glossary (the audit of the English text, 14.12.2026)
        if os.path.isdir(os.path.join(LANG_DIR, name)) and name not in LANGS + ('english',):
            errors.append(f'_dev/src/lang/{name}: такого языка у игры нет (есть: {", ".join(LANGS)})')
    return errors, notes


def need_lang(lang, must_exist=True):
    if lang not in LANGS:
        raise SystemExit(f'Языка «{lang}» у игры нет. Есть: {", ".join(LANGS)}.')
    if must_exist and lang not in started():
        raise SystemExit(f'Язык {lang} ещё не начат: py -I -X utf8 _dev/tools/translate.py start {lang}')


# ---------------------------------------------------------------- commands
def cmd_status(a):
    langs = started()
    if not langs:
        print('Переводы не начаты. Языки игры: ' + ', '.join(LANGS))
        return
    src = source()
    for lang in langs:
        rows = state(lang, src)
        count = collections.Counter(s for *_x, s in rows)
        need = count['done'] + count['stale'] + count['missing']
        print(f"{lang}: переведено {count['done']} из {need}; устарело {count['stale']}, не переведено "
              f"{count['missing']} (в игре на их месте английский текст); одинаковых в двух языках {count['same']}; "
              f"{'готовый' if ready([s for *_x, s in rows]) else 'не готовый: английский текст'}")
        if a.modules:
            per = collections.defaultdict(collections.Counter)
            for module, *_x, s in rows:
                per[module][s] += 1
            for module, c in per.items():
                print(f"    {module}: переведено {c['done']}, устарело {c['stale']}, не переведено {c['missing']}")
    rest = [lang for lang in LANGS if lang not in langs]
    if rest:
        print('не начаты: ' + ', '.join(rest))


def cmd_start(a):
    need_lang(a.lang, must_exist=False)
    folder = os.path.join(LANG_DIR, a.lang)
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, GLOSSARY)
    if not os.path.isfile(path):
        with open(path, 'w', encoding='utf-8', newline='\n') as fh:
            fh.write(f'# Словарь перевода: {a.lang}\n\n'
                     'Слова мода, которые везде переводятся одинаково. Читать перед каждой порцией, дополнять после неё.\n'
                     'Слова самой игры сюда не выписывать: их показывает команда `translate.py vanilla`.\n\n'
                     '| По-русски | Перевод | Откуда или почему так |\n|---|---|---|\n')
    print(f'Язык {a.lang} начат: {folder}. Дальше: make_loc.py (появится файл игры с английским текстом), '
          f'затем translate.py todo {a.lang}')


def cmd_todo(a):
    need_lang(a.lang)
    rows = [r for r in state(a.lang) if r[5] in ('stale', 'missing') and pick(r[0], a.module)
            and (not a.max_len or len(r[2]) <= a.max_len)]
    batch = rows[a.offset:a.offset + a.limit]
    head = (f'# {a.lang}: осталось {len(rows)}' + (f' в модулях «{a.module}»' if a.module else '')
            + (f', русских до {a.max_len} знаков' if a.max_len else '') + (f'; начиная с {a.offset}-й' if a.offset else '')
            + f'; показано {len(batch)}. Ответ — файл JSON вида {{"КЛЮЧ": "перевод"}} для команды put.')
    body = json.dumps([{'key': key, 'ru': ru, 'en': en} for _m, key, ru, en, _t, _s in batch], ensure_ascii=False, indent=1)
    if a.out:  # a portion for a translator: a file of pure JSON (--offset N --limit M cuts the same list every time)
        with open(a.out, 'w', encoding='utf-8', newline='\n') as fh:
            fh.write(body + '\n')
        print(f'{head}\nзаписано: {a.out} ({len(batch)} строк из {len(rows)})')
    else:
        print(head + '\n' + body)


def cmd_put(a):
    need_lang(a.lang)
    with open(a.file, encoding='utf-8-sig') as fh:
        batch = json.load(fh)
    if not isinstance(batch, dict):
        raise SystemExit('Файл должен быть объектом JSON: {"КЛЮЧ": "перевод", ...}')
    src = source()
    owner = {key: (module, ru, en) for module, rows in src.items() for key, ru, en in rows}
    changed, bad, fixed = collections.defaultdict(dict), [], 0
    for key, text in batch.items():
        if key not in owner:
            bad.append(f'{key}: такого ключа в текстах мода нет')
            continue
        module, ru, en = owner[key]
        text, n = typo(a.lang, text) if isinstance(text, str) else ('', 0)
        fixed += n
        why = problem(a.lang, ru, en, text)
        if why:
            bad.append(f'{key}: {why}')
            continue
        changed[module][key] = {'src': digest(ru), 'text': text}
    if fixed:
        print(f'типографика языка: неразрывных пробелов поставлено {fixed}')
    if a.check:  # a trial: what would be accepted, nothing written (a translator checks his answer so)
        print(f'пробный приём: принято бы {sum(len(v) for v in changed.values())}; отклонено {len(bad)}; ничего не записано')
        for line in bad:
            print('  НЕ ПРИНЯЛ БЫ ' + line)
        raise SystemExit(1 if bad else 0)
    for module, items in changed.items():
        data = load(a.lang, module)
        data.update(items)
        save(a.lang, module, data, [key for key, _ru, _en in src[module]])
    print(f'принято: {sum(len(v) for v in changed.values())}; отклонено: {len(bad)}')
    for line in bad:
        print('  НЕ ПРИНЯТО ' + line)
    if bad:
        raise SystemExit(1)


def game_loc(lang):
    out = {}
    for path in glob.glob(os.path.join(P.game_dir(), 'localisation', lang, '**', '*.yml'), recursive=True):
        with open(path, encoding='utf-8-sig', errors='replace') as fh:
            for line in fh:
                m = LOC_LINE.match(line)
                if m:
                    out.setdefault(m.group(1), m.group(2))
    return out


def cmd_vanilla(a):
    if a.lang != 'english':  # english is not a language to translate into, but the game's wording can be asked in it
        need_lang(a.lang, must_exist=False)
    phrase = a.phrase.lower()
    hits = [(key, text) for key, text in game_loc('russian').items() if phrase in text.lower()]
    hits.sort(key=lambda kv: len(kv[1]))
    if not hits:
        print('В русских текстах игры такой фразы нет: это слово мода — переведи сам и запиши в словарь языка.')
        return
    target = game_loc(a.lang)
    for key, text in hits[:a.limit]:
        print(f'{key}\n  ru: {text[:200]}\n  {a.lang}: {target.get(key, "— (в игре этот ключ не переведён)")[:200]}')
    if len(hits) > a.limit:
        print(f'… и ещё {len(hits) - a.limit}: уточни фразу')


def cmd_check(_a):
    errors, notes = problems()
    for line in notes:
        print('заметка: ' + line)
    for line in errors:
        print('ОШИБКА: ' + line)
    print(f'ошибок: {len(errors)}, заметок: {len(notes)}')
    if errors:
        raise SystemExit(1)


def cmd_portions(a):
    """Portions for the readers of a finished translation: the key with the Russian, the translated and the English text of
    every accepted row, cut into `count` files of about the same size (read_1.txt ...) in the folder `--out`."""
    need_lang(a.lang)
    os.makedirs(a.out, exist_ok=True)
    rows = [r for r in state(a.lang) if r[5] == 'done']
    size = lambda r: len(r[2]) + len(r[3]) + len(r[4]) + 30  # noqa: E731
    goal = sum(size(r) for r in rows) / a.count
    parts, cur, acc = [], [], 0
    for r in rows:
        cur.append(r)
        acc += size(r)
        if acc >= goal and len(parts) < a.count - 1:
            parts.append(cur)
            cur, acc = [], 0
    parts.append(cur)
    esc = lambda s: s.replace('\n', '\\n').replace('"', '\\"')  # noqa: E731
    for i, part in enumerate(parts, 1):
        path = os.path.join(a.out, f'read_{i}.txt')
        with open(path, 'w', encoding='utf-8', newline='\n') as fh:
            fh.write(f'# Порция {i} из {len(parts)}: {len(part)} ключей, язык {a.lang}\n\n')
            for _m, key, ru, en, text, _s in part:
                fh.write(f'## {key}\nRU: {esc(ru)}\n{LABEL.get(a.lang, a.lang[:2].upper())}: {esc(text)}\nEN: {esc(en)}\n\n')
        print(f'{path}: {len(part)} ключей, {sum(size(r) for r in part)} знаков')


def numbers_of(text):
    """The numbers of a text as a multiset, a decimal comma and a decimal point alike; the pieces of script are not counted."""
    return collections.Counter(m.replace(',', '.') for m in NUMBER.findall(TOKENS.sub(' ', text)))


def cmd_numbers(a):
    """The numbers of every accepted translation against the Russian text (`put` does not compare them): a number that is not
    in the translation, or one that is new. A text whose numbers equal the English ones but not the Russian ones is a note: the
    Russian text may differ from the English on purpose or by mistake (rules/translations.md)."""
    need_lang(a.lang)
    bad = []
    for module, key, ru, en, text, status in state(a.lang):
        if status != 'done':
            continue
        want, got = numbers_of(ru), numbers_of(text)
        if want != got:
            lost = ' '.join(sorted((want - got).elements()))
            extra = ' '.join(sorted((got - want).elements()))
            kind = 'как в английском' if got == numbers_of(en) else 'ошибка'
            bad.append((kind, key, lost, extra))
    for kind, key, lost, extra in sorted(bad):
        print(f'{kind}: {key}' + (f'; нет в переводе: {lost}' if lost else '') + (f'; лишнее: {extra}' if extra else ''))
    print(f'{a.lang}: чисел не совпало в {len(bad)} строках')
    if any(k == 'ошибка' for k, *_x in bad):
        raise SystemExit(1)


# ---------------------------------------------------------------- audit: the English text against the Russian one
# (project-architect and architect, 14.12.2026; rules: _dev/rules/translations.md, "Сверка языка с образцом"). English only for now. The script reads
# the BUILT files localisation/russian and localisation/english (line N of the one is line N of the other), finds what a
# program can see, and cuts the rest into portions for readers. Run make_loc.py and build.py first.
LOC_DIR = os.path.join(P.MOD, 'localisation')
LETTERS = re.compile(r'[A-Za-zА-Яа-яЁё]')
NUMBER = re.compile(r'\d+(?:[.,]\d+)?')
PRONOUN = re.compile(r'\b(?:he|she|his|her|hers|him|himself|herself)\b', re.I)
COUNTRY_CALL = re.compile(r'\.Get(?:NameRu\w*|NameDef(?:Cap)?|Name|AdjRuLower|Adjective\w*)\]')  # the same thing in two languages
ODD_MARKS = re.compile(r'[«»„“”—–№]|\d,\d{1,2}(?!\d)')  # Russian typography in an English text
GROUPS = collections.OrderedDict([
    ('cyr', 'русские буквы в английском тексте'),
    ('empty', 'английский текст пуст, русский нет'),
    ('same', 'английский текст равен русскому (не переведён?)'),
    ('pieces', 'куски скрипта расходятся с русским'),
    ('colour', 'в английском открывающих цветовых кодов § и закрывающих §! не поровну'),
    ('newline', 'число переносов строки другое'),
    ('numbers', 'числа расходятся с русским'),
    ('length', 'английское название длиннее русского больше чем в 1,3 раза'),
    ('pronoun', 'he/she/his/her: слова о герое?'),
    ('typo', 'русская типографика или знак, которого нет в ванильном английском'),
    ('dup_ru', 'один русский текст — разные английские'),
    ('dup_en', 'один английский текст — разные русские'),
    ('vanilla', 'русский текст дословно как в игре, английский не как в игре'),
    ('replace', 'ключ перекрытия ванили только в одном языке'),
    ('code', 'НАШ ключ из кода, которого нет ни в английском файле мода, ни в ванильном английском'),
    ('code_vanilla', 'то же в перекрытых ванильных файлах: пробелы самой игры (события без текста, картинки), не наши'),
])


def unesc(raw):
    return raw.replace('\\n', '\n').replace('\\"', '"')


def esc(text):
    return text.replace('"', '\\"').replace('\n', '\\n')


def read_yml(path):
    """[(line, key, raw text, section)] of one localisation file; a section is the last '# ...' line before the key."""
    with open(path, encoding='utf-8-sig', newline='') as fh:
        lines = fh.read().split('\n')
    rows, section = [], ''
    for n, line in enumerate(lines, 1):
        line = line.rstrip('\r')
        if line.strip().startswith('#'):
            if 'GENERATED' not in line:
                section = line.strip().lstrip('# ').strip()
            continue
        m = LOC_LINE.match(line)
        if m:
            rows.append((n, m.group(1), m.group(2), section))
    return rows


def own_rows(lang):
    """{key: (line, raw text, section, file)} of the mod's own files of a language, the folder 'replace' too."""
    out = collections.OrderedDict()
    paths = [os.path.join(LOC_DIR, lang, f'PUSSR_l_{lang}.yml')] \
        + sorted(glob.glob(os.path.join(LOC_DIR, lang, 'replace', '*.yml')))
    for path in paths:
        for n, key, raw, section in read_yml(path):
            out[key] = (n, raw, section, os.path.relpath(path, LOC_DIR).replace('\\', '/'))
    return out


def vanilla_texts(lang):
    return {key: unesc(text) for key, text in game_loc(lang).items()}


def pieces(text):
    """The pieces of script of a text; the calls that name a country are made equal in the two languages."""
    out = collections.Counter()
    for token in TOKENS.findall(text):
        if not token.startswith('§'):
            out[COUNTRY_CALL.sub('.GetName]', token)] += 1
    return out


def numbers(text, lang):
    """The numbers of a text: 1 000 and 0,5 in Russian, 1,000 and 0.5 in English, the same number in both."""
    text = TOKENS.sub(' ', text)
    if lang == 'ru':
        text = re.sub(r'(?<=\d)[\s\u00a0](?=\d{3}(?!\d))', '', text)
    else:
        text = re.sub(r'(?<=\d),(?=\d{3}(?!\d))', '', text)
    return collections.Counter(n.replace(',', '.') for n in NUMBER.findall(text))


def row_flags(key, ru, en, vanilla_chars=None):
    """[(group, detail)] for one key: what a program sees in the English text against the Russian one (both unescaped)."""
    out = []
    if DATA_KEYS.match(key):
        return out
    bare = TOKENS.sub('', en)
    if CYRILLIC.search(bare):
        out.append(('cyr', ''.join(sorted(set(CYRILLIC.findall(bare))))[:30]))
    if not en.strip() and ru.strip():
        out.append(('empty', ''))
    elif en == ru and LETTERS.search(bare) and not re.fullmatch(r'[a-z0-9_]+', en):
        out.append(('same', ''))
    want, got = pieces(ru), pieces(en)
    if want != got:
        lost, extra = ' '.join(sorted((want - got).elements())), ' '.join(sorted((got - want).elements()))
        out.append(('pieces', (f'нет в английском: {lost}; ' if lost else '') + (f'лишнее: {extra}' if extra else '')))
    opens, closes = len(re.findall(r'§[^!]', en)), en.count('§!')
    if opens != closes:
        out.append(('colour', f'открывающих {opens}, закрывающих {closes}'))
    if ru.count('\n') != en.count('\n'):
        out.append(('newline', f'русский {ru.count(chr(10))}, английский {en.count(chr(10))}'))
    want_n, got_n = numbers(ru, 'ru'), numbers(en, 'en')
    if want_n != got_n:
        lost, extra = ' '.join(sorted((want_n - got_n).elements())), ' '.join(sorted((got_n - want_n).elements()))
        out.append(('numbers', (f'нет в английском: {lost}; ' if lost else '') + (f'лишнее: {extra}' if extra else '')))
    if len(en) > 40 and len(en) > 1.3 * len(ru) and not key.endswith(('_desc', '_tt', '.d')):
        out.append(('length', f'{len(en)} знаков против {len(ru)}'))
    if PRONOUN.search(en):
        out.append(('pronoun', ' '.join(sorted({w.lower() for w in PRONOUN.findall(en)}))))
    odd = ''.join(sorted({c for c in bare if vanilla_chars and c not in vanilla_chars and c != '\n'}))
    if ODD_MARKS.search(en) or odd:
        out.append(('typo', (ODD_MARKS.search(en).group(0) if ODD_MARKS.search(en) else '') + (f' нет в ваниле: {odd}' if odd else '')))
    return out


CODE_FIELDS = (  # the fields of the mod's scripts that name a key of the localisation: (folder, extension, fields)
    ('events', '.txt', ('title', 'desc', 'name', 'text', 'tooltip', 'custom_effect_tooltip', 'custom_override_tooltip',
                        'custom_cost_text')),
    ('common', '.txt', ('tooltip', 'custom_effect_tooltip', 'custom_override_tooltip', 'custom_cost_text',
                        'custom_modifier_tooltip', 'localization_key')),
    ('interface', '.gui', ('text', 'buttonText', 'pdx_tooltip', 'pdx_tooltip_delayed')),
)


def code_keys():
    """{key: 'file:line'} named by the mod's scripts and windows; what a player could be shown."""
    found = {}
    for folder, ext, fields in CODE_FIELDS:
        rx = re.compile(r'(?<![\w.])(?:%s)\s*=\s*"?([A-Za-z_][\w.\-]*)(?:\|[^\s"}]*)?"?' % '|'.join(fields))
        for path in glob.glob(os.path.join(P.MOD, folder, '**', '*' + ext), recursive=True):
            with open(path, encoding='utf-8-sig', errors='replace') as fh:
                for n, line in enumerate(fh, 1):
                    line = line.split('#')[0] if ext == '.txt' else line
                    for key in rx.findall(line):
                        # GFX_...: a scripted text that answers with the name of a picture is not a text
                        if key not in ('yes', 'no', 'always', 'none') and not key.startswith('GFX_'):
                            found.setdefault(key, f'{os.path.relpath(path, P.MOD)}:{n}'.replace('\\', '/'))
    return found


def audit_state(full=True):
    """Everything the audit needs: rows, flags and the checks that compare rows with each other and with the game."""
    ru, en = own_rows('russian'), own_rows('english')
    if [k for k, v in ru.items() if '/replace/' not in v[3]] != [k for k, v in en.items() if '/replace/' not in v[3]]:
        print('ВНИМАНИЕ: ключи и порядок в основных файлах русского и английского не совпадают: make_loc.py не запускали?')
    vanilla_en = vanilla_texts('english') if full else {}
    chars = set()
    for text in vanilla_en.values():
        chars.update(text)
    flags = {}
    for key in en:
        if key in ru:
            flags[key] = row_flags(key, unesc(ru[key][1]), unesc(en[key][1]), chars if full else None)
    found = collections.defaultdict(list)  # group -> [(key or '', detail)]
    for key, items in flags.items():
        for group, detail in items:
            found[group].append((key, detail))
    if full:
        vanilla_ru = vanilla_texts('russian')
        by_ru, by_en = collections.defaultdict(set), collections.defaultdict(set)
        van_index = collections.defaultdict(list)
        for key, text in vanilla_ru.items():
            van_index[text].append(key)
        for key in en:
            if key not in ru or DATA_KEYS.match(key):
                continue
            r, e = unesc(ru[key][1]).strip(), unesc(en[key][1]).strip()
            if len(LETTERS.findall(TOKENS.sub('', r))) < 3:
                continue
            if len(r) <= 80:
                by_ru[r].add(e)
            if len(e) <= 80:
                by_en[e].add(r)
            if r in van_index and len(LETTERS.findall(TOKENS.sub('', r))) >= 4:
                theirs = {vanilla_en[k] for k in van_index[r] if k in vanilla_en}
                if theirs and e not in theirs:
                    found['vanilla'].append((key, 'в игре: ' + ' / '.join(sorted(theirs)[:2])))
        for key in en:
            if key in ru and not DATA_KEYS.match(key):
                r, e = unesc(ru[key][1]).strip(), unesc(en[key][1]).strip()
                if len(by_ru.get(r, ())) > 1:
                    found['dup_ru'].append((key, 'другие английские: ' + ' / '.join(sorted(by_ru[r] - {e})[:2])))
                if len(by_en.get(e, ())) > 1:
                    found['dup_en'].append((key, 'другие русские: ' + ' / '.join(sorted(by_en[e] - {r})[:2])))
        rep = {lang: {k for k, v in own_rows(lang).items() if v[3].startswith(lang + '/replace/')}
               for lang in ('russian', 'english')}
        for key in sorted(rep['russian'] ^ rep['english']):
            found['replace'].append((key, 'только в ' + ('русском' if key in rep['russian'] else 'английском')))
        known = set(en) | set(vanilla_en)
        for key, where in sorted(code_keys().items()):
            if key not in known:
                # our own key, or a gap of the game itself in the vanilla files that build.py copies (the events of the
                # mod "No Step Back" without a text in the game, pictures named in scripted texts, words typed in windows)
                found['code' if re.search(r'PUSSR|^pussr\.', key) else 'code_vanilla'].append((key, where))
    return ru, en, flags, found


def readable(key, ru, en):
    """A row that a reader has to read: not data, and it has words."""
    return not DATA_KEYS.match(key) and bool(LETTERS.search(TOKENS.sub('', ru + en)))


def portions(ru, en, size):
    """[[(key, ...)]]: the readable rows of the main file, consecutive sections packed up to `size` signs (RU + EN);
    a section longer than that is cut."""
    sections = collections.OrderedDict()
    for key, (line, raw, section, file) in en.items():
        if file.endswith(f'PUSSR_l_english.yml') and key in ru and readable(key, ru[key][1], raw):
            sections.setdefault(section, []).append(key)
    weight = {key: len(ru[key][1]) + len(en[key][1]) + 40 for rows in sections.values() for key in rows}
    out, cur, cur_w = [], [], 0
    for section, rows in sections.items():
        total = sum(weight[k] for k in rows)
        if total > size:
            if cur:
                out.append(cur)
                cur, cur_w = [], 0
            piece, piece_w = [], 0
            for k in rows:
                if piece and piece_w + weight[k] > size:
                    out.append(piece)
                    piece, piece_w = [], 0
                piece.append(k)
                piece_w += weight[k]
            if piece:
                out.append(piece)
            continue
        if cur and cur_w + total > size:
            out.append(cur)
            cur, cur_w = [], 0
        cur += rows
        cur_w += total
    if cur:
        out.append(cur)
    return out


def dump(keys, ru, en, flags, title):
    """The text a reader gets: per key the section, the Russian text, the English text, what the script saw."""
    lines = [title, '']
    last = None
    for key in keys:
        line, raw_en, section, _f = en[key]
        section = section or 'тексты, которыми мод заменяет ванильные (папка replace)'
        if section != last:
            lines += [f'=== {section}', '']
            last = section
        lines += [f'## {key}  (строка {line})', 'RU: ' + ru[key][1], 'EN: ' + raw_en]
        for group, detail in flags.get(key, []):
            lines.append(f'!! {GROUPS[group]}' + (f': {detail}' if detail else ''))
        lines.append('')
    return '\n'.join(lines)


def check_proposal(key, ru, new):
    """Why a proposed English text cannot be accepted, or None."""
    if not new or not new.strip():
        return 'пустой текст'
    bad = [f'{GROUPS[g]}' + (f' ({d})' if d else '') for g, d in row_flags(key, ru, new)
           if g in ('cyr', 'empty', 'same', 'pieces', 'colour', 'newline', 'numbers')]
    return '; '.join(bad) or None


def literal(text, indent, width=118):
    """Python literals (implicit concatenation) that give `text` back exactly, each short enough to stand at column
    `indent`; the words keep their trailing spaces, so the pieces glue together without a change."""
    pieces_, cur = [], ''
    for word in re.findall(r'\S+\s*|\s+', text) or ['']:
        if cur and indent + len(repr(cur + word)) + 2 > width:
            pieces_.append(repr(cur))
            cur = ''
        cur += word
    pieces_.append(repr(cur))
    return pieces_


def apply_english(batch):
    """Write English texts into _dev/src/PUSSR_loc*.py: only rows written out as tuples (key, Russian, English); the
    rest (a row built by a loop or from names, the texts of build.py) is returned for a hand. -> (done, manual)"""
    import ast
    wanted, done = dict(batch), []
    for path in sorted(glob.glob(os.path.join(SRC, 'PUSSR_loc*.py'))):
        with open(path, 'rb') as fh:
            data = fh.read()
        eol = b'\r\n' if b'\r\n' in data else b'\n'
        starts = [0]
        for line in data.splitlines(keepends=True):
            starts.append(starts[-1] + len(line))
        edits = []
        for node in ast.walk(ast.parse(data)):
            if isinstance(node, ast.Tuple) and len(node.elts) >= 3 and isinstance(node.elts[0], ast.Constant) \
                    and node.elts[0].value in wanted and isinstance(node.elts[2], (ast.Constant, ast.BinOp, ast.JoinedStr)):
                el = node.elts[2]
                new = (eol + b' ' * el.col_offset).join(p.encode('utf-8') for p in literal(wanted[node.elts[0].value], el.col_offset))
                edits.append((starts[el.lineno - 1] + el.col_offset, starts[el.end_lineno - 1] + el.end_col_offset, new,
                              node.elts[0].value))
        for begin, end, new, key in sorted(edits, reverse=True):
            data = data[:begin] + new + data[end:]
        if edits:
            with open(path, 'wb') as fh:
                fh.write(data)
            done += [e[3] for e in edits]
    return sorted(done), sorted(set(wanted) - set(done))


def write_out(a, text):
    if a.out:
        with open(a.out, 'w', encoding='utf-8', newline='\n') as fh:
            fh.write(text + '\n')
        print(f'записано: {a.out} ({len(text)} знаков)')
    else:
        print(text)


def cmd_audit(a):
    if a.extract:  # the answer of a reader (a file): its last ```json block as a file of proposals
        with open(a.extract, encoding='utf-8-sig') as fh:
            blocks = re.findall(r'```json\s*(.*?)```', fh.read(), re.S)
        if not blocks:
            raise SystemExit('В файле нет блока ```json.')
        write_out(a, json.dumps(json.loads(blocks[-1]), ensure_ascii=False, indent=1))
        return
    ru, en, flags, found = audit_state(full=not (a.portions or a.dump or a.lines or a.names or a.proposals or a.apply))
    if a.proposals or a.apply:
        with open(a.apply or a.proposals, encoding='utf-8-sig') as fh:
            batch = json.load(fh)
        bad, done, accepted = [], 0, {}
        for key, text in batch.items():
            if key not in en:
                bad.append(f'{key}: такого ключа нет')
                continue
            why = check_proposal(key, unesc(ru[key][1]), text if isinstance(text, str) else '')
            if why:
                bad.append(f'{key}: {why}')
            elif unesc(en[key][1]) == text:
                done += 1
            else:
                accepted[key] = text
        print(f'предложений: {len(batch)}; отклонено проверкой: {len(bad)}; уже внесено в английский файл: {done}')
        for line in bad:
            print('  НЕ ПРИНЯТО ' + line)
        if a.apply:
            written, manual = apply_english(accepted)
            print(f'записано в исходники _dev/src/PUSSR_loc*.py: {len(written)}; руками (строка собрана циклом, именем или '
                  f'это текст build.py): {len(manual)}' + ''.join(f'\n  РУКАМИ {k}' for k in manual))
            print('Дальше: make_loc.py → build.py → validate.py, затем audit --proposals тот же файл — «внесено N из N».')
        if bad:
            raise SystemExit(1)
        return
    if a.names:
        rows = {}
        for key, (_line, raw, _section, _f) in en.items():
            if key not in ru or not readable(key, ru[key][1], raw) or key.endswith(('_desc', '_tt')) or '\\n' in raw:
                continue
            r, e = unesc(ru[key][1]), unesc(raw)
            if r != e and len(TOKENS.sub('', r)) <= 45:
                rows.setdefault((r, e), []).append(key)
        text = '\n'.join(f'{r} | {e} | {", ".join(keys[:3])}' for (r, e), keys in sorted(rows.items()))
        write_out(a, '# Короткие названия: русский | английский | ключи\n' + text)
        return
    if a.portions or a.dump:
        size = int((a.portions or 25) * 1000)
        parts = portions(ru, en, size)
        if a.dump:
            if not 1 <= a.dump <= len(parts):
                raise SystemExit(f'порций {len(parts)}: номер от 1 до {len(parts)}')
            keys = list(parts[a.dump - 1])
            if a.dump == len(parts):  # the texts of the replaced vanilla files are read with the last portion
                keys += [k for k, v in en.items() if '/replace/' in v[3] and k in ru]
            lines = [en[k][0] for k in keys if '/replace/' not in en[k][3]]
            title = (f'# Порция {a.dump} из {len(parts)}: строки {min(lines)}–{max(lines)} файлов '
                     f'PUSSR_l_russian.yml и PUSSR_l_english.yml, ключей {len(keys)}')
            write_out(a, dump(keys, ru, en, flags, title))
            return
        print(f'порций: {len(parts)} (до {size} знаков русского и английского вместе). Выгрузка: audit --portions {a.portions} --dump N --out файл')
        for n, keys in enumerate(parts, 1):
            lines = [en[k][0] for k in keys]
            names = list(collections.OrderedDict.fromkeys(en[k][2] for k in keys))
            weight = sum(len(en[k][1]) for k in keys)
            print(f'{n:>3}. строки {min(lines)}–{max(lines)}, ключей {len(keys)}, английских знаков {weight}: '
                  f'{names[0][:60]}' + (f' … ({len(names)} разделов)' if len(names) > 1 else ''))
        rep = [k for k, v in en.items() if '/replace/' in v[3]]
        print(f'  + ключи перекрытия ванили (файл replace), читаются вместе с последней порцией: {len(rep)}: ' + ', '.join(rep))
        return
    if a.lines:
        first, last = (int(x) for x in a.lines.split('-'))
        keys = [k for k, v in en.items() if first <= v[0] <= last and k in ru]
        write_out(a, dump(keys, ru, en, flags, f'# Строки {first}–{last}'))
        return
    shown = 10 ** 9 if a.all or a.out else a.limit
    out = [f'# Сверка английского текста с русским: {len(en)} ключей в английском, {len(ru)} в русском']
    for group, title in GROUPS.items():
        items = found.get(group, [])
        out.append(f'\n== {title}: {len(items)}')
        for key, detail in items[:shown]:
            if group.startswith('code'):
                out.append(f'  {key}  ({detail})')
                continue
            line = en[key][0] if key in en else 0
            out.append(f'  {key} (строка {line}){": " + esc(detail) if detail else ""}')
            if group not in ('replace',) and key in en and key in ru and a.verbose:
                out.append(f'      RU: {ru[key][1][:a.width]}\n      EN: {en[key][1][:a.width]}')
        if len(items) > shown:
            out.append(f'  … и ещё {len(items) - shown}: --all или --out файл')
    write_out(a, '\n'.join(out))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest='cmd', required=True)
    s = sub.add_parser('status')
    s.add_argument('--modules', action='store_true', help='per source file')
    for name in ('start', 'todo', 'put', 'vanilla'):
        p = sub.add_parser(name)
        p.add_argument('lang')
        if name == 'todo':
            p.add_argument('--module', help='a source file: economy, army ... ; PUSSR_loc - the first one alone')
            p.add_argument('--limit', type=int, default=60)
            p.add_argument('--offset', type=int, default=0, help='skip this many rows of the list (to cut portions for several translators)')
            p.add_argument('--out', help='write the portion as pure JSON to this file (UTF-8; a temporary folder of the session, '
                                         'never the folder of the code) instead of printing it')
            p.add_argument('--max-len', type=int, default=0, help='only the rows whose Russian text is not longer than this (the short names)')
        if name == 'put':
            p.add_argument('file')
            p.add_argument('--check', action='store_true', help='a trial: say what would be refused, write nothing')
        if name == 'vanilla':
            p.add_argument('phrase')
            p.add_argument('--limit', type=int, default=12)
    sub.add_parser('check')
    sub.add_parser('numbers', help='the numbers of the accepted translations of a language against the Russian text').add_argument('lang')
    s = sub.add_parser('portions', help='portions RU / translation / EN for the readers of a finished translation')
    s.add_argument('lang')
    s.add_argument('count', type=int, help='how many files')
    s.add_argument('--out', required=True, help='a folder for read_1.txt ...')
    s = sub.add_parser('audit', help='the English text against the Russian one (built files)')
    s.add_argument('--portions', type=float, help='cut into portions of about this many thousand signs (RU + EN)')
    s.add_argument('--dump', type=int, help='the text of this portion (with --portions N: the same cut)')
    s.add_argument('--lines', help='A-B: the keys on these lines of the yml files')
    s.add_argument('--names', action='store_true', help='the short names, for the glossary')
    s.add_argument('--proposals', help='a JSON file {"KEY": "English text"}: check it, count what is already in')
    s.add_argument('--extract', help='an answer file of a reader: write its last ```json block (with --out) as a file of proposals')
    s.add_argument('--apply', help='a JSON file {"KEY": "English text"}: check it and write the accepted texts into the sources')
    s.add_argument('--out', help='write the result to this file (UTF-8)')
    s.add_argument('--all', action='store_true', help='all rows of every group')
    s.add_argument('--verbose', action='store_true', help='the Russian and the English text under every row')
    s.add_argument('--limit', type=int, default=15, help='rows per group')
    s.add_argument('--width', type=int, default=200, help='signs of a text with --verbose')
    a = ap.parse_args()
    {'status': cmd_status, 'start': cmd_start, 'todo': cmd_todo, 'put': cmd_put, 'vanilla': cmd_vanilla,
     'check': cmd_check, 'numbers': cmd_numbers, 'portions': cmd_portions, 'audit': cmd_audit}[a.cmd](a)


if __name__ == '__main__':
    main()
