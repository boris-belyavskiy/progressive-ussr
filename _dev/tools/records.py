"""The registers the agents keep for the author - read by rows, never whole.

    py -I -X utf8 _dev/tools/records.py open [--mech] [--topic слово]   open rows of "Вопросы и допущения"
    py -I -X utf8 _dev/tools/records.py art [статус]                    rows of "Перечень графики" (default: all but "в моде")
    py -I -X utf8 _dev/tools/records.py find <номер или слово>          a row by its number or a word, archive included
    py -I -X utf8 _dev/tools/records.py archive                         move the closed rows into the archive files
    py -I -X utf8 _dev/tools/records.py next                            the next free numbers (Д, Н, Г), archive counted
    py -I -X utf8 _dev/tools/records.py restore Д-120                   a reopened row: back from the archive

Two registers grow without end: the questions and assumptions (346 rows on 2026-12-14, 179 of them closed) and
the list of graphics (297 rows, 196 already in the mod). The working files keep only the rows that are still
alive; the closed ones live in files of the same names in the folder "Архив записей" next to them (the author's
decision, 2026-12-14). `archive` is run at the end of every pack (scenario mod-finish). Nothing is ever deleted.
"""
import argparse
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import project as P  # noqa: E402

# (name, stem the cell starts with)
STATUSES = (('открыто', 'открыт'), ('принято молча', 'принято молча'), ('решено', 'решено'), ('снято', 'снято'))
ART_STATUSES = (('не начато', 'не начат'), ('нарисовано', 'нарисован'), ('одобрено', 'одобрен'),
                ('в моде', 'в моде'), ('отложено', 'отложен'))
# role of the file -> (its statuses, the statuses that are closed and go to the archive)
REGISTERS = {
    'questions': (STATUSES, ('принято молча', 'решено', 'снято')),
    'art': (ART_STATUSES, ('в моде',)),
}
ARCHIVE_DIR = 'Архив записей'  # created inside the folder of the working files; found by "архив" in the name


def read(path):
    with open(path, encoding='utf-8-sig', errors='replace') as fh:
        return fh.read()


def archive_dir(create=False):
    """The folder with the archive files of the registers, inside the folder of the working files."""
    base = P.bridge_dir()
    for name in sorted(os.listdir(base)):
        if os.path.isdir(os.path.join(base, name)) and P.is_archive(name):
            return os.path.join(base, name)
    path = os.path.join(base, ARCHIVE_DIR)
    if create:
        os.makedirs(path, exist_ok=True)
        return path
    return None


def archive_path(working, create=False):
    """The archive file of a working register (same file name), or None if there is no archive yet."""
    folder = archive_dir(create)
    if not folder:
        return None
    path = os.path.join(folder, os.path.basename(working))
    return path if create or os.path.isfile(path) else None


def status_of(cell, statuses):
    cell = cell.lower()
    if statuses is STATUSES and 'открыт' in cell:
        return 'открыто'  # "решено (образец), детали открыто": a part is still open, the row stays alive
    return next((name for name, stem in statuses if cell.startswith(stem)), None)


def is_separator(line):
    cells = cells_of(line)
    return line.lstrip().startswith('|') and bool(cells) and all(c and set(c) <= set('-: ') for c in cells)


def cells_of(line):
    return [c.strip() for c in line.strip().strip('|').split('|')]


def parse(text, statuses):
    """Lines of a register as items: ('text', line) or ('row', line, heading, head line, separator line,
    status name or None, {column: cell}). Only tables with a column "Статус" give rows."""
    out, heading, head, sep, col, names = [], '', None, None, None, None
    lines = text.splitlines()
    for i, line in enumerate(lines):
        if line.startswith('#'):
            if line.startswith('## '):
                heading = line[3:].strip()
            head = sep = col = names = None  # a table ends at a heading, not at a stray empty line inside it
        if not line.lstrip().startswith('|'):
            out.append(('text', line))
            continue
        cells = cells_of(line)
        if i + 1 < len(lines) and is_separator(lines[i + 1]):  # the head line of a table
            head = sep = col = names = None
            if any(c.lower() == 'статус' for c in cells):
                names = [c.lower() for c in cells]
                col = names.index('статус')
                head, sep = line, lines[i + 1]
            out.append(('text', line))
            continue
        if col is None or col >= len(cells) or set(cells[col]) <= set('-: '):
            out.append(('text', line))
            continue
        out.append(('row', line, heading, head, sep, status_of(cells[col], statuses), dict(zip(names, cells))))
    return out


def rows(role, with_archive=True):
    """[(status, {column: cell}, 'working' or 'archive')] of a register."""
    statuses = REGISTERS[role][0]
    working = P.role(role)
    out = []
    for place, path in (('working', working), ('archive', archive_path(working) if working and with_archive else None)):
        if path and os.path.isfile(path):
            out += [(item[5], item[6], place) for item in parse(read(path), statuses) if item[0] == 'row']
    return out


def newline_of(path):
    with open(path, 'rb') as fh:
        data = fh.read()
    return '\r\n' if data.count(b'\r\n') * 2 > data.count(b'\n') else '\n'


def write(path, lines, newline):
    with open(path, 'w', encoding='utf-8', newline='') as fh:
        fh.write(newline.join(lines) + newline)


def keep(table, line):
    """Put a row into a table of the archive without ever replacing another row that has the same number."""
    key = cells_of(line)[0]
    while key in table and table[key] != line:
        key += '*'
    table[key] = line


def load_archive(target, statuses):
    """{heading: [head line, separator line, {number: row line}]} of an archive file, in the order of the file."""
    sections = {}
    if os.path.isfile(target):
        for it in parse(read(target), statuses):
            if it[0] == 'row':
                keep(sections.setdefault(it[2], [it[3], it[4], {}])[2], it[1])
    return sections


def save_archive(target, working, sections):
    title = re.sub(r'^[\d.\s]+', '', os.path.splitext(os.path.basename(working))[0])
    out = [f'# {title} — архив', '',
           'Закрытые строки рабочего файла с тем же именем, который лежит папкой выше. Сюда их переносит команда',
           '`records.py archive` в конце каждого пака; руками строки сюда не дописывают. Найти строку по номеру',
           'или слову — `records.py find`; вернуть строку в рабочий файл — `records.py restore`.']
    for heading, (head, sep, table) in sections.items():
        if table:
            out += ['', f'## {heading}', '', head, sep] + list(table.values())
    write(target, out, '\n')


def next_numbers():
    """The next free number of every series (Д - assumptions, Н - cannot be done exactly, Г - graphics),
    counted over the working files and the archive: a number is never used twice."""
    top = {}
    for role in REGISTERS:
        working = P.role(role)
        for path in (working, archive_path(working) if working else None):
            if path and os.path.isfile(path):
                for letter, num in re.findall(r'(?m)^\|\s*([ДНГ])-(\d+)\s*\|', read(path)):
                    top[letter] = max(top.get(letter, 0), int(num))
    return 'следующие свободные номера: ' + ', '.join(f'{k}-{top[k] + 1}' for k in 'ДНГ' if k in top)


# ---------------------------------------------------------------- commands
def cmd_archive(_a):
    for role, (statuses, closed) in REGISTERS.items():
        working = P.role(role)
        if not working:
            print(f'{role}: рабочий файл не найден')
            continue
        items = parse(read(working), statuses)
        moved = [it for it in items if it[0] == 'row' and it[5] in closed]
        if not moved:
            print(f'{os.path.basename(working)}: закрытых строк нет')
            continue
        target = archive_path(working, create=True)
        sections = load_archive(target, statuses)
        for it in moved:
            keep(sections.setdefault(it[2], [it[3], it[4], {}])[2], it[1])
        save_archive(target, working, sections)
        gone = {id(it) for it in moved}
        write(working, [it[1] for it in items if id(it) not in gone], newline_of(working))
        print(f'{os.path.basename(working)}: в архив перенесено строк: {len(moved)}; '
              f'в рабочем файле осталось: {sum(1 for it in items if it[0] == "row") - len(moved)}')


def cmd_restore(a):
    """A closed row is alive again (the author reopened the question): back from the archive to the working file."""
    want = a.number.lower()
    for role, (statuses, _closed) in REGISTERS.items():
        working = P.role(role)
        target = archive_path(working) if working else None
        if not target:
            continue
        sections = load_archive(target, statuses)
        for heading, (_head, _sep, table) in sections.items():
            for key in [k for k in table if k.rstrip('*').lower() == want]:
                line = table.pop(key)
                items = parse(read(working), statuses)
                last = max((n for n, it in enumerate(items) if it[0] == 'row' and it[2] == heading), default=None)
                if last is None:
                    raise SystemExit(f'В рабочем файле нет таблицы раздела «{heading}»: строку вернуть некуда.')
                lines = [it[1] for it in items]
                lines.insert(last + 1, line)
                write(working, lines, newline_of(working))
                save_archive(target, working, sections)
                print(f'{key}: возвращена в {os.path.basename(working)}, в конец таблицы «{heading}». '
                      'Поправь её статус: со статусом закрытой строки она снова уйдёт в архив.')
                return
    raise SystemExit(f'Строки {a.number} в архиве нет (records.py find {a.number}).')


def cut(s, n):
    return s if len(s) <= n else s[:n - 1].rstrip() + '…'


def cmd_open(a):
    found = 0
    for status, cells, _place in rows('questions', with_archive=False):
        if status != 'открыто':
            continue
        if a.mech and not cells.get('механика', '').lower().startswith('да'):
            continue
        if a.topic and a.topic.lower() not in (cells.get('тема', '') + ' ' + cells.get('допущение', '')).lower():
            continue
        found += 1
        mech = 'МЕХАНИКА' if cells.get('механика', '').lower().startswith('да') else '—'
        print(f"{cells.get('№', '?')} | {cells.get('дата', '')} | {cells.get('тема', '')} | {mech} | "
              f"{cut(cells.get('допущение', ''), a.width)}")
    print(f'открытых строк по запросу: {found}')
    print(next_numbers())


def cmd_art(a):
    want = a.status.lower() if a.status else None
    found = 0
    for status, cells, place in rows('art'):
        if 'файл' not in cells:
            continue
        if (want and (status or '') != want) or (not want and status == 'в моде'):
            continue
        found += 1
        print(f"{cells.get('№', '?')} | {status or '?'} | {cut(cells.get('что это', ''), 70)} | "
              f"{cells.get('файл', '')} | {cut(cells.get('примечание', ''), a.width)}")
    print(f'строк графики по запросу: {found}')
    print(next_numbers())


def cmd_find(a):
    word = a.word.lower()
    found = 0
    for role in REGISTERS:
        working = P.role(role)
        for place, path in (('рабочий файл', working), ('архив', archive_path(working) if working else None)):
            if not path or not os.path.isfile(path):
                continue
            for line in read(path).splitlines():
                if not line.lstrip().startswith('|'):
                    continue
                cells = cells_of(line)
                if cells and (cells[0].lower() == word or (len(word) > 3 and word in line.lower())):
                    found += 1
                    print(f'[{os.path.basename(path)}, {place}]')
                    print('  ' + '\n  '.join(c for c in cells if c))
    print(f'найдено строк: {found}')


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest='cmd', required=True)
    o = sub.add_parser('open')
    o.add_argument('--mech', action='store_true', help='only the rows the mechanics depends on')
    o.add_argument('--topic', help='a word from the topic or the text of the row')
    o.add_argument('--width', type=int, default=220)
    r = sub.add_parser('art')
    r.add_argument('status', nargs='?', help='не начато | нарисовано | одобрено | в моде | отложено')
    r.add_argument('--width', type=int, default=120)
    f = sub.add_parser('find')
    f.add_argument('word')
    sub.add_parser('archive')
    sub.add_parser('next')
    b = sub.add_parser('restore')
    b.add_argument('number', help='the number of a row in the archive, e.g. Д-120')
    a = ap.parse_args()
    {'open': cmd_open, 'art': cmd_art, 'find': cmd_find, 'archive': cmd_archive, 'restore': cmd_restore,
     'next': lambda _a: print(next_numbers())}[a.cmd](a)


if __name__ == '__main__':
    main()
