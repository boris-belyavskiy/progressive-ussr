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

FORMER_NAME = re.compile('белявск|belyavsk|beliavsk', re.IGNORECASE)  # the hero has no fixed name any more
THUMB_LIMIT = 1024 * 1024  # the launcher refuses a bigger picture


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

    hits = []
    for folder in ('localisation', 'common', 'events', 'history', 'interface'):
        for root, _dirs, files in os.walk(os.path.join(P.MOD, folder)):
            for name in files:
                if name.lower().endswith(('.yml', '.txt', '.gui', '.gfx')) and \
                        FORMER_NAME.search(ST.read(os.path.join(root, name))):
                    hits.append(os.path.relpath(os.path.join(root, name), P.MOD))
    if FORMER_NAME.search(desc):
        hits.append('descriptor.mod')
    say(not hits, 'прежнего имени героя в файлах мода нет' if not hits
        else 'прежнее имя героя в файлах: ' + ', '.join(hits[:5]))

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
    for lang in T.started():
        st = [s for *_x, s in T.state(lang)]
        rest = st.count('stale') + st.count('missing')
        say(rest == 0, f'перевод {lang}: не переведено или устарело {rest} (в игре там английский текст)', soft=True)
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
