"""One screen about the project - run it first in every session.

    py -I -X utf8 _dev/tools/status.py

Prints: versions (the mod, the installed game, the game version the overridden files were built from),
the state of the code (git), what is new in the design (see spec.py), the register of questions and
assumptions, leftovers of test runs and of publishing, and references in the instruction files that
point to nothing (the author renames his files; the instructions must follow).
"""
import glob
import json
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import project as P  # noqa: E402
import records as R  # noqa: E402
import spec as S  # noqa: E402

PATH_EXT = ('.md', '.docx', '.pptx', '.py', '.sh', '.txt', '.png', '.jpg', '.json', '.yml', '.gui', '.gfx',
            '.mod', '.dds')
STATUSES = (('открыто', 'открыт'), ('принято молча', 'принято молча'), ('решено', 'решено'), ('снято', 'снято'))
# the list of graphics: a picture goes "не начато" -> "нарисовано" -> "одобрено" (by the author) -> "в моде"
ART_STATUSES = (('не начато', 'не начат'), ('нарисовано', 'нарисован'), ('одобрено', 'одобрен'),
                ('в моде', 'в моде'), ('отложено', 'отложен'))
ART_NEEDS_FILE = ('нарисовано', 'одобрено', 'в моде')
# Every pack file of the journal written from this day on names the advice of the strong model it was built on
# (the line "Совет сильной модели: ..."): packs planned by the working model alone were the trouble of December 2026.
ADVICE_SINCE = '2026-12-14'
ADVICE_LINE = re.compile(r'^[\s*_>-]*совет сильной модели[\s*_]*:\s*(.*)$', re.IGNORECASE | re.MULTILINE)
# new files in these places mean new mechanics (texts, pictures, tests, tools and translations do not)
LOGIC_DIRS = ('common/', 'events/', 'history/', 'interface/', '_dev/src/')
NOT_LOGIC = ('_dev/src/PUSSR_loc', '_dev/src/PUSSR_art', '_dev/src/lang/')


def read(path):
    with open(path, encoding='utf-8-sig', errors='replace') as fh:
        return fh.read()


def git(*args):
    try:
        res = subprocess.run(['git', '-C', P.MOD, *args], capture_output=True, text=True,
                             encoding='utf-8', errors='replace')
        return res.returncode, res.stdout.strip()
    except OSError:
        return 1, ''


# ---------------------------------------------------------------- sections
def versions():
    out, warn = [], []
    m = re.search(r'version\s*=\s*"([^"]+)"', read(os.path.join(P.MOD, 'descriptor.mod')))
    mod_ver = m.group(1) if m else '?'
    try:
        with open(os.path.join(P.game_dir(), 'launcher-settings.json'), encoding='utf-8') as fh:
            game_ver = json.load(fh)['rawVersion'].lstrip('v')
    except (OSError, ValueError, KeyError):
        game_ver = None
    try:
        head = read(os.path.join(P.MOD, 'common', 'national_focus', 'soviet.txt'))[:600]
        built = re.search(r'from vanilla HOI4 ([\d.]+\d)', head)
        built = built.group(1) if built else None
    except OSError:
        built = None
    out.append(f"Мод {mod_ver} · игра установлена: {game_ver or 'не найдена'} · перекрытые файлы собраны под: {built or '?'}")
    if game_ver and built and game_ver != built:
        warn.append('игра обновилась: пересобрать (build.py, затем validate.py) и сделать короткий прогон')
    user = P.user_dir()
    launcher = os.path.join(user, 'mod', 'progressive_ussr.mod') if user else None
    if launcher and os.path.isfile(launcher):
        text = read(launcher)
        lv = re.search(r'version\s*=\s*"([^"]+)"', text)
        path = re.search(r'path\s*=\s*"([^"]+)"', text)
        if lv and lv.group(1) != mod_ver:
            warn.append(f'версия в дескрипторе лаунчера ({lv.group(1)}) не совпадает с версией мода ({mod_ver})')
        if path and not path.group(1).isascii():
            warn.append('в path= дескриптора лаунчера есть кириллица: игра покажет мод включённым, но файлы не прочитает')
        if re.search(r'(?m)^\s*remote_file_id\s*=', text):
            warn.append('в дескрипторе лаунчера mod/progressive_ussr.mod есть remote_file_id: игра примет мод за предмет '
                        'Steam и запустится без мода; закрыть лаунчер и удалить строку («Разбор ошибок», случай 37)')
    elif user:
        warn.append('дескриптор лаунчера mod/progressive_ussr.mod не найден: игра мод не увидит')
    if user and os.path.isdir(os.path.join(user, 'mod')):
        # two descriptors with the same name and no remote_file_id, or with the same remote_file_id, are one mod for the
        # game: it loads neither of them, with an empty error.log (16.12.2026, case 37: the copy from Paradox Mods)
        seen = {}
        for f in sorted(os.listdir(os.path.join(user, 'mod'))):
            if not f.endswith('.mod'):
                continue
            text = read(os.path.join(user, 'mod', f))
            name = re.search(r'(?m)^\s*name\s*=\s*"([^"]*)"', text)
            rid = re.search(r'(?m)^\s*remote_file_id\s*=\s*"([^"]*)"', text)
            key = ('id', rid.group(1)) if rid else ('name', name.group(1) if name else f)
            seen.setdefault(key, []).append(f)
        for key, files in seen.items():
            if len(files) > 1 and 'progressive_ussr.mod' in files:
                warn.append(f'в папке mod игры описатели-двойники {", ".join(files)}: игра не загрузит ни один; '
                            'убрать копию (отписаться на этой машине) — «Разбор ошибок», случай 37')
    return out, warn


def code():
    rc, branch = git('rev-parse', '--abbrev-ref', 'HEAD')
    if rc:
        return ['Код: история Git не подключена к этой папке'], []
    _rc, dirty = git('status', '--porcelain')
    _rc, last = git('log', '-1', '--format=%cs «%s»')
    n = len([x for x in dirty.splitlines() if x.strip()])
    line = f"Код: ветка {branch}, " + ('всё сохранено' if not n else f'несохранённых правок: {n} файл(ов)')
    line += f'; последняя запись {last}' if last else '; записей ещё нет'
    warn = []
    if n:
        warn.append('есть правки без записи в истории: посмотреть git status / git diff и довести до конца или записать')
    rc, ahead = git('rev-list', '--count', '@{u}..HEAD')
    if not rc and ahead.isdigit() and int(ahead):
        warn.append(f'не отправлено на GitHub записей: {ahead} (bash _dev/tools/push.sh)')
    return [line], warn


def bridge(design):
    """Where the working files of the agents are right now: the author moves and renumbers them, so the
    instructions name them by meaning and this section gives the current addresses."""
    folder = P.bridge_dir()
    lines, warn = [], []

    def rel(path):  # the name alone inside the folder of the bridge files, else the path from the design folder
        return os.path.basename(path) if os.path.dirname(path) == folder else os.path.relpath(path, design)

    where = 'в корне папки замысла' if os.path.normcase(folder) == os.path.normcase(design) \
        else 'в папке «' + os.path.relpath(folder, design) + '»'
    lines.append(f'Рабочие файлы агентов — {where}:')
    for name, title in (('architecture', 'Архитектура проекта'), ('map', 'Карта и состояние мода'),
                        ('questions', 'Вопросы и допущения'), ('errors', 'Разбор ошибок')):
        path = P.role(name)
        if not path:
            lines.append(f'  {title}: не найден')
            warn.append(f'файл «{title}» не найден в папке замысла: удалён или переименован до неузнаваемости')
        else:
            lines.append(f'  {title}: {rel(path)}' + (' — ' + register_counts(path) if name == 'questions' else ''))
    art = P.role('art')
    if art:
        # the rows "в моде" live in the archive file (records.py archive); they are counted and checked all the same
        rows = [(status, cells) for status, cells, _place in R.rows('art') if 'файл' in cells]
        lines.append(f'  Перечень графики: {rel(art)} — ' + counts_line(rows, ART_STATUSES))
        have = {os.path.basename(k).lower() for k in P.pictures(S.PIC_EXT)}
        vanilla_refs = {cells['файл'].strip('`* ') for status, cells in rows if status in ART_NEEDS_FILE}
        vanilla_refs = {name for name in vanilla_refs if name.startswith('GFX_')}
        if vanilla_refs:
            gfx_files = glob.glob(os.path.join(P.game_dir(), 'interface', '**', '*.gfx'), recursive=True)
            if gfx_files:
                sprite_names = re.compile(r'^\s*name\s*=\s*"?(GFX_[\w-]+)"?', re.MULTILINE)
                for path in gfx_files:
                    vanilla_refs.difference_update(sprite_names.findall(read(path)))
                    if not vanilla_refs:
                        break
                for name in sorted(vanilla_refs):
                    warn.append(f'в игре не найден ванильный значок из перечня графики: {name}')
            else:
                warn.append('не найдена папка интерфейса игры для проверки ванильных значков')
        for status, cells in rows:
            name = cells.get('файл', '').strip('`* ')
            if status in ART_NEEDS_FILE and not name.startswith('GFX_') and name.lower() not in have:
                warn.append(f'в перечне графики стоит «{status}», а файла «{name}» в папке картинок нет (архив не в счёт): '
                            'переименован или убран — поправить строку перечня')
    else:
        lines.append('  Перечень графики: не найден')
        warn.append('файл «Перечень графики» не найден в папке замысла: удалён или переименован до неузнаваемости')
    journal = P.role('journal')
    if journal:
        entries = [f for f in os.listdir(journal) if f.lower().endswith('.md') and not f.startswith('_')]
        last = max(entries, key=lambda f: os.path.getmtime(os.path.join(journal, f))) if entries else 'записей нет'
        lines.append(f'  Журнал: {rel(journal)} — последняя запись: {last}')
        if not any(f.startswith('_') for f in os.listdir(journal)):
            warn.append('в папке журнала нет образца записи (файл, имя которого начинается с подчёркивания)')
        warn += advice(journal, entries)
    else:
        lines.append('  Журнал: папка не найдена')
        warn.append('папка журнала не найдена в папке замысла')
    snap = P.snapshot_dir()
    lines.append('  Снимок замысла: ' + (rel(snap) if snap else 'нет'))
    if not snap:
        warn.append('снимка замысла нет, поэтому все документы показаны как новые. Если замысел уже вносили в мод — '
                    'папку снимка удалили: найти её (внутри лежит manifest.json) и вернуть. Команду accept ради '
                    '«починки» не выполнять: она пометит невнесённое как внесённое')
    return lines, warn


def table_rows(path, statuses):
    """Rows of every table of the file that has a column "Статус": [(status name or None, {heading: cell})]."""
    out, head, col = [], None, None
    for line in read(path).splitlines():
        if not line.lstrip().startswith('|'):
            if not line.strip():
                head = col = None
            continue
        cells = [c.strip() for c in line.strip().strip('|').split('|')]
        if any(c.lower() == 'статус' for c in cells):
            head = [c.lower() for c in cells]
            col = head.index('статус')
            continue
        if col is None or col >= len(cells) or set(cells[col]) <= set('-: '):
            continue
        status = next((name for name, stem in statuses if cells[col].lower().startswith(stem)), None)
        out.append((status, dict(zip(head, cells))))
    return out


def counts_line(rows, statuses):
    return ', '.join(f'{name} {sum(1 for status, _ in rows if status == name)}' for name, _ in statuses)


def register_counts(path):
    """Counts of the register of questions, its archive file included; the closed rows that still sit in the
    working file are named, so that somebody runs records.py archive."""
    rows = R.rows('questions')
    line = counts_line([(status, cells) for status, cells, _place in rows], STATUSES)
    closed = R.REGISTERS['questions'][1]
    stay = sum(1 for status, _cells, place in rows if place == 'working' and status in closed)
    return line + (f' (закрытых строк в рабочем файле: {stay} — records.py archive)' if stay else '')


def advice(journal, entries):
    """Pack files of the journal that do not say which advice of the strong model the pack was built on, and
    the newest one that says "не нужен" although new files of mechanics appeared since its date."""
    warn = []
    dated = sorted((f for f in entries if f[:10] >= ADVICE_SINCE and re.match(r'\d{4}-\d{2}-\d{2}', f)), reverse=True)
    said = {}  # file -> what its line says, lower case; the line of the template left as it is does not count
    for f in dated:
        m = ADVICE_LINE.search(read(os.path.join(journal, f)))
        if m and '— или —' not in m.group(1).lower():
            said[f] = m.group(1).lower().lstrip('*_ ')
    silent = [f for f in dated if f not in said]
    if silent:
        warn.append('в файле пака нет строки «Совет сильной модели: …» (кого спросили и о чём, или «не нужен» с '
                    'причиной из закрытого списка AGENTS.md): ' + '; '.join(silent[:5]))
    if dated:
        # all the pack files of the newest day: a drawing session that needed no advice must not raise the
        # alarm about the mechanics another session of the same day built with the advice of the architect
        day = dated[0][:10]
        today = [said[f] for f in dated if f[:10] == day and f in said]
        if today and all(s.startswith('не нуж') for s in today):
            since = day + 'T00:00'
            _rc, added = git('log', f'--since={since}', '--diff-filter=A', '--name-only', '--format=')
            _rc, build = git('log', f'--since={since}', '--format=%h', '--', '_dev/build.py')
            new = sorted({f for f in added.splitlines() if f.startswith(LOGIC_DIRS) and not f.startswith(NOT_LOGIC)})
            if new or build.strip():
                what = (f'новые файлы механики ({", ".join(new[:4])}{" …" if len(new) > 4 else ""})' if new else '') \
                    + (' и ' if new and build.strip() else '') + ('правки build.py' if build.strip() else '')
                warn.append(f'в файлах паков за {day} записано, что совет сильной модели не нужен, а с этой даты в коде '
                            f'{what}: это новая механика — показать сделанное роли architect и записать её ответ')
    return warn


def translations():
    """The author, 20 December 2026: a changed text the player sees goes into every ready language in the same pack."""
    import translate
    src = translate.source()
    behind = []
    for lang in translate.started():
        states = [row[-1] for row in translate.state(lang, src)]
        left = states.count('stale') + states.count('missing')
        # a new language still being translated is not warned about
        if left and translate.ready(states):
            behind.append(f'{lang} {left}')
    if not behind:
        return []
    return ['переводы отстали от русского текста, строк: ' + ', '.join(behind)
            + ' — переводит тот, кто менял тексты, в конце своего пака (mod-change, шаг 5а); сессии, которая тексты '
              'не меняла (рисование, продвижение), эта строка закрыться не мешает']


def leftovers():
    warn = []
    if os.path.isfile(os.path.join(P.MOD, 'common', 'on_actions', 'zz_PUSSR_test.txt')):
        warn.append('в моде остался тестовый файл common/on_actions/zz_PUSSR_test.txt: удалить (прогон оборвался)')
    user = P.user_dir()
    spots = {os.path.dirname(P.MOD)}
    if user and os.path.isfile(os.path.join(user, 'mod', 'progressive_ussr.mod')):
        m = re.search(r'path\s*=\s*"([^"]+)"', read(os.path.join(user, 'mod', 'progressive_ussr.mod')))
        if m:
            spots.add(os.path.dirname(os.path.normpath(m.group(1))))
    if any(os.path.isfile(os.path.join(s, 'progressive_ussr.zip')) for s in spots):
        warn.append('рядом с папкой мода лежит progressive_ussr.zip: следующая публикация упадёт (publish.sh finish)')
    if user and os.path.isdir(os.path.join(user, 'mod', '_progressive_ussr_dev_tmp')):
        warn.append('публикация не завершена: _dev вынесена из папки мода (publish.sh finish)')
    try:
        tasks = subprocess.run(['tasklist', '/FI', 'IMAGENAME eq hoi4.exe', '/NH'], capture_output=True,
                               text=True, errors='replace').stdout
        if 'hoi4.exe' in tasks.lower():
            warn.append('игра сейчас запущена: тестовый прогон её закроет — сначала спросить автора')
    except OSError:
        pass
    return warn


def instruction_files(design):
    files = []
    if design:
        files += [os.path.join(design, 'AGENTS.md')]
        files += [P.role(r) for r in ('architecture', 'map', 'errors', 'questions', 'art')]
        files += glob.glob(os.path.join(design, '.claude', 'skills', '*', 'SKILL.md'))
        files += glob.glob(os.path.join(design, '.claude', 'agents', '*.md'))
    # the README in the root of the mod is for the players (example paths), it is not checked
    files += [os.path.join(P.DEV, 'README.md'), os.path.join(P.DEV, 'tests', 'README.md')]
    files += sorted(glob.glob(os.path.join(P.DEV, 'rules', '*.md')))
    return [f for f in files if f and os.path.isfile(f)]


def looks_like_path(s):
    """Is this `code span` a reference to a file or folder of the project that must exist?"""
    if not s or len(s) > 200 or any(c in s for c in '*<>|…{}$=[]') or '...' in s or '://' in s:
        return False  # patterns, placeholders, script, shortened paths, links
    if s.startswith(('-', '/mod-', 'http', 'python ', 'py ', 'bash ', 'git ', 'gh ')):
        return False  # commands
    is_dir = s.endswith(('\\', '/'))
    has_sep = '\\' in s or '/' in s
    last = re.split(r'[\\/]', s.rstrip('\\/'))[-1]
    ext = os.path.splitext(last)[1].lower()
    if ' ' in ext:
        ext = ''  # "2. Журнал сессий": the dot is not an extension
    if ' ' in s and not (ext in PATH_EXT or is_dir or (has_sep and os.path.isabs(s))):
        return False  # a phrase
    if ext and ext not in PATH_EXT and not is_dir:
        return False  # .log, .zip, .hoi4, .exe: files of the game and of other programs
    if not has_sep and ext == '.txt' and not last.startswith(('PUSSR_', 'test_')):
        return False  # log names of other programs
    return ext in PATH_EXT or is_dir or has_sep


def broken_links(design):
    names = set()  # every file and folder name of the mod and of the design folder
    skip = {os.path.join(P.DEV, 'tests', 'logs'), os.path.join(P.DEV, 'vanilla')}
    roots = [P.MOD] + ([design] if design else [])
    for top in roots:
        for root, dirnames, files in os.walk(top):
            dirnames[:] = [d for d in dirnames if os.path.join(root, d) not in skip and d != '__pycache__']
            names.update(files)
            names.update(dirnames)
    user = P.user_dir()
    bases = [b for b in (design, P.bridge_dir() if design else None, P.MOD, P.DEV, P.game_dir(),
                         os.path.join(P.game_dir(), 'documentation'), user,
                         os.path.join(user, 'mod') if user else None, os.path.expanduser('~')) if b]
    out = []
    for path in instruction_files(design):
        fenced = False
        for n, line in enumerate(read(path).splitlines(), 1):
            if line.lstrip().startswith('```'):
                fenced = not fenced
                continue
            if fenced:
                continue
            for span in re.findall(r'`([^`]+)`', line):
                span = span.strip()
                if not looks_like_path(span):
                    continue
                target = os.path.expandvars(span).rstrip('\\/').replace('/', os.sep)
                if os.path.isabs(target):
                    found = os.path.exists(target)
                elif os.sep in target:
                    found = any(os.path.exists(os.path.join(b, target)) for b in bases)
                else:
                    found = target in names or any(os.path.exists(os.path.join(b, target)) for b in bases)
                if not found:
                    out.append(f'{os.path.basename(path)}:{n}: `{span}`')
    return out


def main():
    if '_progressive_ussr_dev_tmp' in HERE:
        raise SystemExit('_dev вынесена из папки мода на время публикации: сначала publish.sh finish')
    design = P.design_dir(required=False)
    lines, warn = ['Progressive USSR — обстановка'], []
    for section in (versions, code):
        a, b = section()
        lines += a
        warn += b
    if design:
        man = S.load_manifest()
        lines.append(f"Замысел относительно принятого снимка ({man.get('accepted') or 'снимка нет'}):")
        lines += S.status_lines()
        if S.has_changes():
            lines.append('  подробно: py -I -X utf8 _dev/tools/spec.py diff')
        a, b = bridge(design)
        lines += a
        warn += b
    else:
        warn.append('папка замысла не найдена: указать её в _dev/local.json (см. local.example.json)')
    warn += translations()
    warn += leftovers()
    links = broken_links(design)
    lines.append('Ссылки в инструкциях: все на месте' if not links else
                 'Ссылки в инструкциях, которые никуда не ведут (файл переименован? поправить инструкцию):')
    lines += ['  ' + x for x in links[:25]]
    if warn:
        lines.append('ВНИМАНИЕ:')
        lines += ['  - ' + w for w in warn]
    print('\n'.join(lines))


if __name__ == '__main__':
    main()
