"""Translations of the mod's texts into the other languages of the game.

    py -I -X utf8 _dev/tools/translate.py status                          how much is translated, per language
    py -I -X utf8 _dev/tools/translate.py start german                    begin a language (folder + glossary)
    py -I -X utf8 _dev/tools/translate.py todo german --module economy    the next texts to translate, as JSON
    py -I -X utf8 _dev/tools/translate.py put german <file.json>          accept translations {"KEY": "text"}
    py -I -X utf8 _dev/tools/translate.py vanilla german "Пятилетний план"   the game's own wording
    py -I -X utf8 _dev/tools/translate.py check                           every stored translation once more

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


def source():
    """{module name: [(key, Russian, English)]} in the order of the source files."""
    if SRC not in sys.path:
        sys.path.insert(0, SRC)
    out = collections.OrderedDict()
    for path in sorted(glob.glob(os.path.join(SRC, 'PUSSR_loc*.py'))):
        name = os.path.splitext(os.path.basename(path))[0]
        rows = []
        for _title, section in importlib.import_module(name).SECTIONS:
            rows += [(row[0], row[1], row[2]) for row in section]
        out[name] = rows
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


def state(lang, src=None):
    """[(module, key, Russian, English, text for the game, 'same' | 'done' | 'stale' | 'missing')]."""
    out = []
    for module, rows in (src or source()).items():
        stored = load(lang, module)
        for key, ru, en in rows:
            if ru == en or not ru.strip():
                out.append((module, key, ru, en, en, 'same'))
                continue
            have = stored.get(key)
            if have and have.get('src') == digest(ru) and have.get('text'):
                out.append((module, key, ru, en, have['text'], 'done'))
            else:
                out.append((module, key, ru, en, en, 'stale' if have else 'missing'))
    return out


def texts(lang):
    """{key: text} for the game's file of this language: the translation, or English where there is none."""
    return {key: text for _m, key, _ru, _en, text, _s in state(lang)}


def problem(lang, ru, en, text):
    """Why this translation cannot be accepted, or None."""
    if not text or not text.strip():
        return 'пустой перевод'
    got = collections.Counter(TOKENS.findall(text))
    if got != collections.Counter(TOKENS.findall(ru)) and got != collections.Counter(TOKENS.findall(en)):
        want = collections.Counter(TOKENS.findall(ru))
        lost = ' '.join(sorted((want - got).elements()))
        extra = ' '.join(sorted((got - want).elements()))
        return 'куски скрипта не совпадают с исходным текстом' + (f'; потеряно: {lost}' if lost else '') \
            + (f'; лишнее: {extra}' if extra else '')
    if CYRILLIC.search(TOKENS.sub('', text)):
        return 'в переводе остались русские буквы'
    if text.count('\n') != ru.count('\n') and text.count('\n') != en.count('\n'):
        return f'число переносов строки другое (в исходном {ru.count(chr(10))}, в переводе {text.count(chr(10))})'
    if text.strip() == en.strip() and ' ' in en.strip() and len(en) > 30:
        return 'перевод совпадает с английским текстом'
    if len(text) > 1.5 * len(ru) + 10:
        return f'перевод длиннее русского текста больше чем в полтора раза ({len(text)} знаков против {len(ru)})'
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
    return [os.path.splitext(os.path.basename(p))[0] for p in sorted(glob.glob(os.path.join(SRC, 'PUSSR_loc*.py')))]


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
        if os.path.isdir(os.path.join(LANG_DIR, name)) and name not in LANGS:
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
              f"{count['missing']} (в игре на их месте английский текст); одинаковых в двух языках {count['same']}")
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
    rows = [r for r in state(a.lang) if r[5] in ('stale', 'missing') and pick(r[0], a.module)]
    batch = rows[:a.limit]
    print(f'# {a.lang}: осталось {len(rows)}' + (f' в модулях «{a.module}»' if a.module else '')
          + f'; показано {len(batch)}. Ответ — файл JSON вида {{"КЛЮЧ": "перевод"}} для команды put.')
    print(json.dumps([{'key': key, 'ru': ru, 'en': en} for _m, key, ru, en, _t, _s in batch],
                     ensure_ascii=False, indent=1))


def cmd_put(a):
    need_lang(a.lang)
    with open(a.file, encoding='utf-8-sig') as fh:
        batch = json.load(fh)
    if not isinstance(batch, dict):
        raise SystemExit('Файл должен быть объектом JSON: {"КЛЮЧ": "перевод", ...}')
    src = source()
    owner = {key: (module, ru, en) for module, rows in src.items() for key, ru, en in rows}
    changed, bad = collections.defaultdict(dict), []
    for key, text in batch.items():
        if key not in owner:
            bad.append(f'{key}: такого ключа в текстах мода нет')
            continue
        module, ru, en = owner[key]
        why = problem(a.lang, ru, en, text if isinstance(text, str) else '')
        if why:
            bad.append(f'{key}: {why}')
            continue
        changed[module][key] = {'src': digest(ru), 'text': text}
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
        if name == 'put':
            p.add_argument('file')
        if name == 'vanilla':
            p.add_argument('phrase')
            p.add_argument('--limit', type=int, default=12)
    sub.add_parser('check')
    a = ap.parse_args()
    {'status': cmd_status, 'start': cmd_start, 'todo': cmd_todo, 'put': cmd_put, 'vanilla': cmd_vanilla,
     'check': cmd_check}[a.cmd](a)


if __name__ == '__main__':
    main()
