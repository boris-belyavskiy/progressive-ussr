"""Is the version ready to be released, and what has changed since the last one.

    py -I -X utf8 _dev/tools/release.py check [0.9.0]    the checklist before publishing (Paradox Mods, Steam)
    py -I -X utf8 _dev/tools/release.py notes            commits and journal entries since the last version tag

`check` only reads (it runs validate.py). НЕТ - the release must not go out; ВНИМАНИЕ - the author decides.
The publishing itself is the scenario mod-publish: it is done by the author in the launcher of the game.
"""
import argparse
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import project as P  # noqa: E402
import records as R  # noqa: E402
import status as ST  # noqa: E402
import translate as T  # noqa: E402

THUMB_LIMIT = 1024 * 1024  # the launcher refuses a bigger picture
TRANSLIT = (('ya', 'я'), ('yu', 'ю'), ('zh', 'ж'), ('ch', 'ч'), ('sh', 'ш'), ('a', 'а'), ('b', 'б'), ('v', 'в'),
            ('g', 'г'), ('d', 'д'), ('e', 'е'), ('z', 'з'), ('i', 'и'), ('y', 'й'), ('k', 'к'), ('l', 'л'),
            ('m', 'м'), ('n', 'н'), ('o', 'о'), ('p', 'п'), ('r', 'р'), ('s', 'с'), ('t', 'т'), ('u', 'у'),
            ('f', 'ф'), ('h', 'х'), ('c', 'ц'))


def former_name():
    """A pattern for the former name of the hero, or None. The hero once bore the surname of the author and has
    no fixed name now; that name must not be written anywhere in the mod, this script included. So the stem is
    taken from the owner of the repository in the address of `origin` and transliterated."""
    rc, url = ST.git('remote', 'get-url', 'origin')
    m = re.search(r'github\.com[:/]([^/]+)/', url if not rc else '')
    if not m:
        return None
    stem = m.group(1).split('-')[-1].lower()[:8]
    cyr = stem
    for lat, ru in TRANSLIT:
        cyr = cyr.replace(lat, ru)
    return re.compile('|'.join({stem, stem.replace('ya', 'ia'), cyr}), re.IGNORECASE)


def last_tag():
    rc, tag = ST.git('describe', '--tags', '--abbrev=0', '--match', 'v*')
    return tag if not rc and tag else None


def cmd_check(a):
    rows = []  # (mark, text)

    def say(ok, text, soft=False):
        rows.append(('ok  ' if ok else ('ВНИМАНИЕ' if soft else 'НЕТ '), text))

    desc = ST.read(os.path.join(P.MOD, 'descriptor.mod'))
    ver = (re.search(r'version\s*=\s*"([^"]+)"', desc) or [None, '?'])[1]
    if a.version:
        say(ver == a.version.lstrip('v'), f'версия в descriptor.mod: {ver} (нужна {a.version.lstrip("v")})')
    user = P.user_dir()
    launcher = os.path.join(user, 'mod', 'progressive_ussr.mod') if user else None
    if launcher and os.path.isfile(launcher):
        lv = (re.search(r'version\s*=\s*"([^"]+)"', ST.read(launcher)) or [None, '?'])[1]
        say(lv == ver, f'версия в дескрипторе лаунчера: {lv}, в моде: {ver}')
        replaced = [sorted(re.findall(r'(?m)^replace_path\s*=\s*"([^"]+)"', t)) for t in (ST.read(launcher), desc)]
        say(replaced[0] == replaced[1], 'строки replace_path в дескрипторе лаунчера и в descriptor.mod одинаковы'
            if replaced[0] == replaced[1] else f'replace_path различается: у лаунчера {replaced[0]}, в моде {replaced[1]}')
        remote = [bool(re.search(r'(?m)^\s*remote_file_id\s*=', t)) for t in (ST.read(launcher), desc)]
        say(not any(remote), 'remote_file_id нет ни в дескрипторе лаунчера, ни в descriptor.mod' if not any(remote)
            else 'remote_file_id в локальном дескрипторе: игра запустится без мода («Разбор ошибок», случай 37)')
    else:
        say(False, 'дескриптор лаунчера mod/progressive_ussr.mod не найден')
    rc, tags = ST.git('tag', '--list', 'v' + ver)
    say(not tags.strip(), f'метки v{ver} ещё нет' if not tags.strip()
        else f'метка v{ver} уже есть: эта версия уже выпущена. Ту же версию выкладывают на вторую площадку — так и '
             'должно быть; иначе нужен новый номер — его называет автор', soft=True)

    rc, branch = ST.git('rev-parse', '--abbrev-ref', 'HEAD')
    _rc, dirty = ST.git('status', '--porcelain')
    rc_u, ahead = ST.git('rev-list', '--count', 'origin/main..HEAD')
    say(branch == 'main' and not dirty.strip(), 'ветка main, несохранённых правок нет')
    say(not rc_u and ahead.strip() == '0', 'история отправлена на GitHub' if not rc_u and ahead.strip() == '0'
        else f'на GitHub не отправлено записей: {ahead.strip() or "?"} (bash _dev/tools/push.sh)')

    res = subprocess.run([sys.executable, '-I', '-X', 'utf8', os.path.join(P.DEV, 'validate.py')],
                         capture_output=True, text=True, encoding='utf-8', errors='replace')
    tail = (res.stdout.strip().splitlines() or ['нет вывода'])[-1]
    say(res.returncode == 0, 'validate.py: ' + tail[:120])

    sup = (re.search(r'supported_version\s*=\s*"([^"]+)"', desc) or [None, '?'])[1]
    try:
        import json
        with open(os.path.join(P.game_dir(), 'launcher-settings.json'), encoding='utf-8') as fh:
            game = json.load(fh)['rawVersion'].lstrip('v')
    except (OSError, ValueError, KeyError):
        game = None
    if game:
        say(re.fullmatch(re.escape(sup).replace(r'\*', '.*'), game) is not None,
            f'supported_version "{sup}" подходит установленной игре {game}')
    thumb = os.path.join(P.MOD, 'thumbnail.png')
    say(os.path.isfile(thumb) and os.path.getsize(thumb) < THUMB_LIMIT,
        f'миниатюра thumbnail.png есть и меньше 1 МБ ({os.path.getsize(thumb) // 1024 if os.path.isfile(thumb) else 0} КБ)')

    # a one-time repair of the author's own game must not reach the players (30.12.2026: India)
    temporary = []
    for folder in ('common', 'events'):
        for root, _dirs, files in os.walk(os.path.join(P.MOD, folder)):
            temporary += [os.path.relpath(os.path.join(root, name), P.MOD) for name in files
                          if name.endswith('.txt') and 'TEMPORARY SAVE FIX' in ST.read(os.path.join(root, name))]
    say(not temporary, 'временной починки сохранения в коде нет' if not temporary
        else 'в коде временная починка сохранения (TEMPORARY SAVE FIX), снять: ' + ', '.join(temporary[:5]))

    former = former_name()
    if former:
        hits = []
        for folder in ('localisation', 'common', 'events', 'history', 'interface'):
            for root, _dirs, files in os.walk(os.path.join(P.MOD, folder)):
                for name in files:
                    if name.lower().endswith(('.yml', '.txt', '.gui', '.gfx')) and \
                            former.search(ST.read(os.path.join(root, name))):
                        hits.append(os.path.relpath(os.path.join(root, name), P.MOD))
        for name in ('descriptor.mod', 'README.md'):
            # the address of the repository holds the name of the account: that is not the hero
            if former.search(re.sub(r'github\.com/\S+', '', ST.read(os.path.join(P.MOD, name)))):
                hits.append(name)
        say(not hits, 'прежнего имени героя в файлах мода нет' if not hits
            else 'прежнее имя героя в файлах: ' + ', '.join(hits[:5]))
    else:
        say(False, 'прежнее имя героя не проверено: у репозитория нет адреса origin на GitHub', soft=True)

    # the page of the repository on GitHub is README.md in the root: written for the players, kept by hand
    page = ST.read(os.path.join(P.MOD, 'README.md'))
    said = set(re.findall(r'\((?:version|версия)\s+(\d+\.\d+)\)', page))  # "What is in (version 0.8)"
    short = '.'.join(ver.split('.')[:2])
    if said == {short}:
        say(True, f'README.md в корне (страница на GitHub) говорит о версии {short}')
    else:
        say(False, f'README.md в корне (страница на GitHub) говорит о версии {", ".join(sorted(said)) or "?"}, а '
            f'выпускается {short}: обновить разделы «что уже есть» и «что планируется» на обоих языках')
    stale = [line for line in page.splitlines() if re.search(r'yet to come|ещё не сделано', line)]
    if stale:
        say(False, 'README.md в корне: фраза о состоянии мода «' + stale[0].strip()[:70] + '…» — верна ли она ещё',
            soft=True)

    left = ST.leftovers()
    say(not left, 'остатков прогонов и прошлой публикации нет' if not left else '; '.join(left))

    card = P.role('map')
    if card:
        m = re.search(r'(?ms)^## Не проверено в игре.*?(?=^## |\Z)', ST.read(card))
        n = len(re.findall(r'(?m)^(?:\s*[-*] |\|(?!\s*-))', m.group(0))) if m else 0
        say(n == 0, f'в «Карте» в разделе «Не проверено в игре» строк: {n} — выпускать с ними или нет, решает автор',
            soft=True)
    mech = sum(1 for status, cells, _p in R.rows('questions', with_archive=False)
               if status == 'открыто' and cells.get('механика', '').lower().startswith('да'))
    say(mech == 0, f'открытых вопросов, от которых зависит механика: {mech}', soft=True)
    english_only = []
    for lang in T.started():
        st = [s for *_x, s in T.state(lang)]
        rest = st.count('stale') + st.count('missing')
        if st.count('done') == 0 and rest:  # nothing translated: the file holds the English text on purpose (Д-376, 14.12.2026)
            english_only.append(lang)
            continue
        say(rest == 0, f'перевод {lang}: не переведено или устарело {rest} (в игре там английский текст)', soft=True)
    if english_only:
        say(True, 'языки с английским текстом вместо перевода (решение автора 14.12.2026, Д-376): ' + ', '.join(english_only))
    rest = [lang for lang in T.LANGS if lang not in T.started()]
    if rest:
        say(False, 'языки без файла текстов мода (игрок увидит то, что игра показывает без перевода): '
            + ', '.join(rest), soft=True)

    print(f'Готовность версии {ver} к выпуску')
    for mark, text in rows:
        print(f'  [{mark.strip():^8}] {text}')
    no = sum(1 for mark, _t in rows if mark.startswith('НЕТ'))
    soft = sum(1 for mark, _t in rows if mark == 'ВНИМАНИЕ')
    print(f'Итог: {"выпускать нельзя — исправить строки НЕТ" if no else "препятствий нет"}; '
          f'на решение автора: {soft}')
    if no:
        raise SystemExit(1)


def cmd_notes(_a):
    tag = last_tag()
    if not tag:
        print('Меток версий ещё нет: изменения считать от начала истории.')
        rng, since = 'HEAD', None
    else:
        rng = tag + '..HEAD'
        _rc, since = ST.git('log', '-1', '--format=%cs', tag)
    _rc, log = ST.git('log', rng, '--reverse', '--format=%cs %s')
    lines = log.splitlines()
    print(f'Записей в истории после {tag or "начала"}: {len(lines)}')
    for line in lines:
        print('  ' + line)
    journal = P.role('journal')
    if journal:
        names = sorted(f for f in os.listdir(journal) if f.lower().endswith('.md') and not f.startswith('_')
                       and (not since or f[:10] >= since))
        print(f'Файлы журнала с {since or "начала"}: {len(names)} (читать раздел «Что сделано», не целиком)')
        for name in names:
            print('  ' + name)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest='cmd', required=True)
    c = sub.add_parser('check')
    c.add_argument('version', nargs='?')
    sub.add_parser('notes')
    a = ap.parse_args()
    {'check': cmd_check, 'notes': cmd_notes}[a.cmd](a)


if __name__ == '__main__':
    main()
