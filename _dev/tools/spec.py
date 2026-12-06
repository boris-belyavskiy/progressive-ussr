"""What is new in the author's design since the state that was last accepted as implemented.

    python -I -X utf8 _dev/tools/spec.py status                  one line per design document
    python -I -X utf8 _dev/tools/spec.py diff [filter] [--art]   only what was added, removed or changed
    python -I -X utf8 _dev/tools/spec.py show <filter> [--slide N] [--pictures DIR]
                                                                  the full current text of one document
    python -I -X utf8 _dev/tools/spec.py accept [filter] [--from FILE]
                                                                  remember the current state as implemented
    python -I -X utf8 _dev/tools/spec.py accept --art            the same for the graphics alone

Two kinds of design are accepted apart, because different sessions (and different programs) work on them:
  mechanics  every document but the one with the tasks for the graphics: plain `accept`
  graphics   the document with the tasks for the graphics ("Доработка дизайна", project.ART_DOC) and the pictures
             folder: `accept --art`, run by the mod-design scenario once every new task has a row in the list of
             graphics. Plain `accept` leaves them alone and says so.

The design lives in Word documents (.docx) and a PowerPoint deck (.pptx) in the design folder (see project.py).
Each document is turned into plain text lines:
  .docx  through pandoc: one line per paragraph / list item, nesting shown by indentation
  .pptx  through python-pptx: per slide the blocks (focuses), the arrows between them (the author glues the
         connectors to the blocks, so "what requires what" is data, not a picture), other text, pictures
The lines are compared with the snapshot: the folder "Снимок замысла" next to the architecture files in the
design folder (it is found by its manifest.json, so the author may move or rename it).
Lines are matched without list markers and slide numbers, so a new list item or a new slide does not show its
neighbours as changed. Pictures (the pictures folder) are compared by content.

<filter> is any part of a file name, e.g. "полит" or "focus".
"""
import argparse
import datetime
import difflib
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import project as P  # noqa: E402

SNAP_NAME = 'Снимок замысла'
ART_NOTE = ' [графика: сценарий mod-design]'
PIC_EXT = ('.png', '.jpg', '.jpeg', '.psd', '.tga', '.dds', '.gif', '.bmp', '.webp', '.svg')
LIST_MARKER = re.compile(r'^(\(?\d+[.)]|\(?[a-zа-яё]{1,4}[.)]|[-*•–])\s+', re.I)  # 1)  a.  iv.  -
SLIDE_HEAD = re.compile(r'^## Слайд \d+: ?')
NS = {'a': 'http://schemas.openxmlformats.org/drawingml/2006/main',
      'p': 'http://schemas.openxmlformats.org/presentationml/2006/main'}


# ---------------------------------------------------------------- files and the snapshot
def sha(path):
    h = hashlib.sha256()
    with open(path, 'rb') as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b''):
            h.update(chunk)
    return h.hexdigest()


def snap_dir(create=False):
    """Where the accepted state of the design is kept. An existing snapshot is found by its manifest.json
    wherever the author has moved it; a new one is created next to the architecture files."""
    path = P.snapshot_dir() or os.path.join(P.bridge_dir(), SNAP_NAME)
    if create:
        os.makedirs(path, exist_ok=True)
    return path


def load_manifest():
    try:
        with open(os.path.join(snap_dir(), 'manifest.json'), encoding='utf-8') as fh:
            return json.load(fh)
    except (OSError, ValueError):
        return {'accepted': None, 'sources': {}, 'pictures': {}}


def sources():
    """key -> {'path', 'name', 'kind', 'twins'} for every .docx / .pptx in the root of the design folder.
    The key is the name without leading numbers and dates plus the extension ('focus tree.pptx')."""
    groups = {}
    for path in P.find(('*.docx', '*.pptx')):
        ext = os.path.splitext(path)[1].lower()
        groups.setdefault(P.key(path) + ext, []).append(path)
    out = {}
    for k, paths in groups.items():
        paths.sort(key=os.path.getmtime, reverse=True)  # several files with one name: the newest counts
        same = len({sha(p) for p in paths}) == 1
        out[k] = {'path': paths[0], 'name': os.path.basename(paths[0]), 'kind': k.rsplit('.', 1)[1],
                  'twins': [os.path.basename(p) for p in paths[1:]], 'twins_identical': same}
    return out


def pictures_now():
    """The pictures in use, keyed by the file name alone: the author regroups them into subfolders, and a
    picture that was only moved is not new. Two files with one name: the later ones keep their path.
    Archives inside the pictures folder and hidden folders are left out (project.pictures)."""
    out = {}
    for rel, path in sorted(P.pictures(PIC_EXT).items(), key=lambda kv: (kv[0].count('/'), kv[0])):
        name = os.path.basename(rel)
        out[rel if name in out else name] = {'sha256': sha(path), 'size': os.path.getsize(path)}
    return out


# ---------------------------------------------------------------- documents -> text lines
def pandoc():
    exe = shutil.which('pandoc')
    if not exe:
        cand = os.path.join(os.environ.get('LOCALAPPDATA', ''), 'Pandoc', 'pandoc.exe')
        exe = cand if os.path.isfile(cand) else None
    if not exe:
        raise SystemExit('pandoc was not found (https://pandoc.org): it is needed to read .docx files.')
    return exe


def docx_lines(path):
    if not os.path.getsize(path):
        return []  # a document the author has just created and not written yet (2026-12-05)
    res = subprocess.run([pandoc(), '-f', 'docx', '-t', 'markdown-smart', '--wrap=none', path],
                         capture_output=True)
    if res.returncode:
        raise SystemExit(f'pandoc failed on {path}: {res.stderr.decode("utf-8", "replace")[:300]}')
    lines = []
    for line in res.stdout.decode('utf-8').splitlines():
        line = line.rstrip()
        if line.strip():
            lines.append(re.sub(r'\\([\\"\'\-\[\]()*_#.!~<>|`$@^&+=:{}])', r'\1', line))  # markdown escapes
    return lines


def _flat(shapes):
    for shape in shapes:
        if hasattr(shape, 'shapes'):  # a group
            yield from _flat(shape.shapes)
        else:
            yield shape


def _paragraphs(shape):
    return [(p.level or 0, p.text.strip()) for p in shape.text_frame.paragraphs if p.text.strip()]


def _label(first_line):
    """How an arrow names a block: the focus number, or the first words of its title."""
    m = re.match(r'\s*(\d+)\s*[.)]', first_line)
    return m.group(1) if m else ' '.join(first_line.split()[:5])


def pptx_lines(path, only_slide=None, pictures_dir=None):
    from pptx import Presentation
    from pptx.util import Emu
    prs = Presentation(path)
    lines = []
    for n, slide in enumerate(prs.slides, 1):
        if only_slide and n != only_slide:
            continue
        shapes = list(_flat(slide.shapes))
        title_shape = slide.shapes.title
        if title_shape is None:  # decks whose title placeholder has a custom type: take it by name, else the topmost one
            holders = [s for s in shapes if s.is_placeholder and s.has_text_frame and s.text_frame.text.strip()]
            named = [s for s in holders if s.name.lower().startswith(('title', 'заголовок'))]
            title_shape = named[0] if named else (min(holders, key=lambda s: s.top or 0) if holders else None)
        title = title_shape.text_frame.text.strip() if title_shape is not None and title_shape.has_text_frame else ''
        lines.append(f'## Слайд {n}: {" ".join(title.split())}')

        arrows, loose = [], 0
        for shape in shapes:
            el = shape._element
            if not el.tag.endswith('}cxnSp'):
                continue
            start, end = el.find('.//a:stCxn', NS), el.find('.//a:endCxn', NS)
            if start is None or end is None:
                loose += 1
                continue
            a, b = int(start.get('id')), int(end.get('id'))
            ln = el.find('.//a:ln', NS)
            head = ln.find('a:headEnd', NS) if ln is not None else None  # decoration of the START of the line
            tail = ln.find('a:tailEnd', NS) if ln is not None else None  # decoration of the END of the line
            if head is not None and head.get('type', 'none') != 'none' and \
                    (tail is None or tail.get('type', 'none') == 'none'):
                a, b = b, a  # the arrowhead sits on the start: the arrow points the other way
            arrows.append((a, b))

        is_tree = bool(arrows) or loose > 0
        blocks, texts, pictures = [], [], []
        for shape in shapes:
            if shape._element.tag.endswith('}cxnSp') or shape == title_shape:
                continue
            if getattr(shape, 'has_table', False) and shape.has_table:
                for row in shape.table.rows:
                    texts.append((0, ' | '.join(' '.join(c.text.split()) for c in row.cells)))
            elif shape.shape_type == 13:  # a picture
                try:
                    w, h = shape.image.size
                    pictures.append(f'{shape.name} ({w}x{h} px)')
                    if pictures_dir:
                        os.makedirs(pictures_dir, exist_ok=True)
                        out = os.path.join(pictures_dir, f'slide{n}_{shape.shape_id}.{shape.image.ext}')
                        with open(out, 'wb') as fh:
                            fh.write(shape.image.blob)
                        pictures[-1] += f' -> {out}'
                except Exception:  # a linked or unsupported picture
                    pictures.append(shape.name)
            elif shape.has_text_frame and _paragraphs(shape):
                if is_tree and not shape.is_placeholder:
                    blocks.append(shape)
                else:
                    texts.extend(_paragraphs(shape))

        if blocks:
            blocks.sort(key=lambda s: (round(Emu(s.top).inches * 2), round(Emu(s.left).inches * 2)))
            names = {s.shape_id: _label(_paragraphs(s)[0][1]) for s in blocks}
            seen = list(names.values())
            for s in blocks:  # two blocks with one number: tell them apart by the title
                if seen.count(names[s.shape_id]) > 1:
                    title = re.sub(r'^\s*\d+\s*[.)]\s*', '', _paragraphs(s)[0][1]).split('(')[0]
                    names[s.shape_id] += ' «' + ' '.join(title.split()[:3]) + '»'
            lines.append('Блоки:')
            for s in blocks:
                paras = _paragraphs(s)
                lines.append('  ' + paras[0][1])
                lines.extend('      ' + text for _lvl, text in paras[1:])
            if arrows:
                lines.append('Связи (что нужно → что открывается):')
                pairs = sorted({(names.get(a, f'?{a}'), names.get(b, f'?{b}')) for a, b in arrows},
                               key=lambda ab: [(0, int(x)) if x.isdigit() else (1, x) for x in ab])
                lines.extend(f'  {a} → {b}' for a, b in pairs)
            if loose:
                lines.append(f'Стрелки, не приклеенные к блокам: {loose} (связь по ним не читается)')
        if texts:
            lines.append('Текст:')
            lines.extend('  ' + '    ' * lvl + text for lvl, text in texts)
        if pictures:
            lines.append('Картинки:')
            lines.extend('  ' + p for p in pictures)
        if blocks:
            lines.append('Расположение блоков (дюймы от левого верхнего угла, шаг 0,5):')
            for s in blocks:
                x, y = round(Emu(s.left).inches * 2) / 2, round(Emu(s.top).inches * 2) / 2
                lines.append(f'  {names[s.shape_id]}: x {x}, y {y}')
    return lines


def render(path, kind=None):
    kind = kind or os.path.splitext(path)[1].lower().lstrip('.')
    return pptx_lines(path) if kind == 'pptx' else docx_lines(path)


# ---------------------------------------------------------------- comparison
def indent(line):
    return len(line) - len(line.lstrip(' '))


def norm(line, kind):
    """What two lines are matched by: no list marker (docx) or slide number (pptx), nesting kept."""
    text = ' '.join(line.split())
    if kind == 'pptx':
        text = SLIDE_HEAD.sub('## Слайд: ', text)
    else:
        text = LIST_MARKER.sub('', text)
    return f'{indent(line)}|{text}'


def ancestors(lines, idx):
    """Indexes of the headings and parent list items above line idx."""
    out = []
    level = indent(lines[idx]) if idx < len(lines) else 0
    if idx < len(lines) and lines[idx].startswith('#'):
        head = len(lines[idx]) - len(lines[idx].lstrip('#'))
        level = 0
    else:
        head = 99
    for k in range(idx - 1, -1, -1):
        line = lines[k]
        if line.startswith('#'):
            h = len(line) - len(line.lstrip('#'))
            if h < head:
                out.append(k)
                head = h
                if h == 1:
                    break
            level = 0  # nothing above a heading is a list parent
        elif level > 0 and indent(line) < level:
            out.append(k)
            level = indent(line)
    return sorted(out)


def compare(old, new, kind):
    """-> (hunks, added, removed); a hunk is (i1, i2, j1, j2): old[i1:i2] became new[j1:j2]."""
    sm = difflib.SequenceMatcher(None, [norm(x, kind) for x in old], [norm(x, kind) for x in new],
                                 autojunk=False)
    hunks = [(i1, i2, j1, j2) for tag, i1, i2, j1, j2 in sm.get_opcodes() if tag != 'equal']
    return hunks, sum(h[3] - h[2] for h in hunks), sum(h[1] - h[0] for h in hunks)


def print_diff(old, new, hunks):
    shown = set()
    for i1, i2, j1, j2 in hunks:
        if j2 > j1:
            for k in ancestors(new, j1):
                if k not in shown:
                    print('  ' + new[k])
                    shown.add(k)
        else:  # a pure removal: show where it was
            for k in ancestors(old, i1):
                print('  ' + old[k])
        for line in old[i1:i2]:
            print('- ' + line)
        for k in range(j1, j2):
            print('+ ' + new[k])
            shown.add(k)


def changed_slides(new, hunks):
    out = []
    for _i1, _i2, j1, j2 in hunks:
        for j in range(j1, max(j2, j1 + 1)):
            if j >= len(new):
                continue
            heads = [new[j]] if new[j].startswith('## ') else [new[k] for k in ancestors(new, j) if new[k].startswith('## ')]
            for head in heads:
                name = head[3:] + (' (новый)' if j1 <= new.index(head) < j2 else '')
                if name not in out and name.replace(' (новый)', '') not in [o.replace(' (новый)', '') for o in out]:
                    out.append(name)
    return out


def examine():
    """-> list of dicts, one per design document: state is new / same / resaved / changed / gone."""
    man = load_manifest()
    snap = snap_dir()
    now = sources()
    out = []
    for k, src in sorted(now.items(), key=lambda kv: kv[1]['name']):
        item = dict(src, key=k, state='new', added=0, removed=0, hunks=[], old=[], new=None)
        accepted = man['sources'].get(k)
        if accepted:
            if accepted['sha256'] == sha(src['path']):
                item['state'] = 'same'
            else:
                try:
                    with open(os.path.join(snap, k + '.txt'), encoding='utf-8') as fh:
                        item['old'] = fh.read().splitlines()
                except OSError:
                    item['old'] = []
                item['new'] = render(src['path'], src['kind'])
                item['hunks'], item['added'], item['removed'] = compare(item['old'], item['new'], src['kind'])
                item['state'] = 'changed' if item['hunks'] else 'resaved'
        out.append(item)
    for k, accepted in sorted(man['sources'].items()):
        if k not in now:
            out.append({'key': k, 'name': accepted['file'], 'kind': accepted['kind'], 'state': 'gone',
                        'twins': [], 'twins_identical': True})
    return out


def examine_pictures():
    man = load_manifest()
    old, new = man.get('pictures', {}), pictures_now()
    added = sorted(k for k in new if k not in old)
    changed = sorted(k for k in new if k in old and old[k]['sha256'] != new[k]['sha256'])
    removed = sorted(k for k in old if k not in new)
    return added, changed, removed


def status_lines():
    """The short report (also printed by status.py)."""
    man = load_manifest()
    lines = []
    if not man.get('accepted'):
        lines.append('  снимка замысла ещё нет: все документы считаются новыми')
    same = []
    for item in examine():
        if P.is_art_doc(item['name']) and item['state'] in ('new', 'changed'):
            item['name'] += ART_NOTE
        if item['twins']:
            how = 'одинаковые' if item['twins_identical'] else 'РАЗНЫЕ, взят самый свежий'
            lines.append(f"  ! файлы с одним именем ({how}): {item['name']} и {', '.join(item['twins'])}")
        if item['state'] == 'same':
            same.append(item['name'])
        elif item['state'] == 'resaved':
            same.append(item['name'] + ' (сохранён заново, текст тот же)')
        elif item['state'] == 'new':
            lines.append(f"  новый документ: {item['name']}")
        elif item['state'] == 'gone':
            lines.append(f"  нет файла: {item['name']} (удалён или переименован до неузнаваемости)")
        else:
            extra = ''
            if item['kind'] == 'pptx':
                slides = changed_slides(item['new'], item['hunks'])
                extra = '; слайды: ' + '; '.join(slides) if slides else ''
            lines.append(f"  изменён: {item['name']} — добавлено строк {item['added']}, убрано {item['removed']}{extra}")
    if same:
        lines.append('  без изменений: ' + '; '.join(same))
    added, changed, removed = examine_pictures()
    for title, names in (('новые картинки', added), ('изменённые картинки', changed), ('убранные картинки', removed)):
        if names:
            lines.append(f'  {title}{ART_NOTE}: ' + '; '.join(names))
    return lines


def has_changes(art=None):
    """Is anything new? art=True: in the graphics alone; art=False: in everything else; None: anywhere."""
    docs = any(i['state'] in ('new', 'changed', 'gone') for i in examine()
               if art is None or P.is_art_doc(i['name']) == art)
    return docs or (art is not False and any(examine_pictures()))


# ---------------------------------------------------------------- commands
def match(item_or_name, flt):
    name = item_or_name if isinstance(item_or_name, str) else item_or_name['name'] + ' ' + item_or_name['key']
    return not flt or flt.lower() in name.lower()


def cmd_status(_a):
    man = load_manifest()
    print(f"Замысел относительно принятого снимка ({man.get('accepted') or 'снимка нет'}):")
    print('\n'.join(status_lines()))


READ_FILE = 'read.json'  # the documents whose diff `spec.py diff` showed, with the checksum of the file at that moment


def load_reads():
    try:
        with open(os.path.join(snap_dir(), READ_FILE), encoding='utf-8') as fh:
            return json.load(fh)
    except (OSError, ValueError):
        return {}


def save_reads(reads):
    with open(os.path.join(snap_dir(create=True), READ_FILE), 'w', encoding='utf-8', newline='\n') as fh:
        json.dump(reads, fh, ensure_ascii=False, indent=1, sort_keys=True)


def cmd_diff(a):
    printed = False
    reads = load_reads()
    for item in examine():
        if not match(item, a.filter) or item['state'] in ('same', 'resaved', 'gone'):
            continue
        art = P.is_art_doc(item['name'])
        if a.art and not art:
            continue
        printed = True
        reads[item['key']] = sha(item['path'])  # accept takes only what was shown after the last save of the file
        note = ART_NOTE if art else ''
        if item['state'] == 'new':
            new = render(item['path'], item['kind'])
            print(f"=== {item['name']}{note} — новый документ, {len(new)} строк")
            print('\n'.join('+ ' + line for line in new))
        else:
            print(f"=== {item['name']}{note} — добавлено строк {item['added']}, убрано {item['removed']}")
            print_diff(item['old'], item['new'], item['hunks'])
        print()
    added, changed, removed = examine_pictures()
    if not a.filter and (added or changed or removed):
        printed = True
        print(f'=== Картинки{ART_NOTE} (' + (P.role('images') or '') + ')')
        for sign, names in (('+', added), ('~', changed), ('-', removed)):
            for name in names:
                print(f'{sign} {name}')
    save_reads(reads)
    if not printed:
        print('Нового нет: замысел совпадает с принятым снимком.')
    else:
        print('Строки с "+" добавлены, с "-" убраны; строки без знака — заголовок и пункт, внутри которых изменение.')


def cmd_show(a):
    hits = [s for s in sources().values() if match(s['name'], a.filter)]
    if len(hits) != 1:
        raise SystemExit('Нужен ровно один документ; подходят: ' + (', '.join(h['name'] for h in hits) or 'ни одного'))
    src = hits[0]
    if src['kind'] == 'pptx':
        lines = pptx_lines(src['path'], a.slide, a.pictures)
    else:
        lines = docx_lines(src['path'])
    print(f"=== {src['name']}")
    print('\n'.join(lines))


def cmd_accept(a):
    man = load_manifest()
    snap = snap_dir(create=True)
    stamp = datetime.datetime.now().strftime('%Y-%m-%d %H:%M')
    if a.source:  # an older copy of a document is what is implemented
        ext = os.path.splitext(a.source)[1].lower()
        k = P.key(a.source) + ext
        todo = [(k, a.source, os.path.basename(a.source), ext.lstrip('.'))]
    else:  # without a filter: the mechanics or (--art) the graphics, never both at once
        todo = [(k, s['path'], s['name'], s['kind']) for k, s in sources().items() if match(s['name'], a.filter)
                and (a.filter or P.is_art_doc(s['name']) == a.art)]
        # a document the author saved after the last `spec.py diff` was not read: accept would mark it as done
        # (06.12.2026: the author fixed a slide and a province number while the agent worked)
        reads = load_reads()
        unread = [name for k, path, name, kind in todo
                  if (k not in man['sources'] or man['sources'][k]['sha256'] != sha(path)) and reads.get(k) != sha(path)]
        if unread and not a.unread:
            raise SystemExit('Не принято: после последнего `spec.py diff` изменились или не были прочитаны: '
                             + '; '.join(unread) + '. Прочитай `spec.py diff` ещё раз (весь вывод), потом accept. '
                             'Всё прочитано — `accept --unread`.')
    for k, path, name, kind in todo:
        lines = render(path, kind)
        with open(os.path.join(snap, k + '.txt'), 'w', encoding='utf-8', newline='\n') as fh:
            fh.write('\n'.join(lines) + '\n')
        man['sources'][k] = {'file': name, 'kind': kind, 'sha256': sha(path), 'lines': len(lines), 'accepted': stamp}
        print(f'принят: {name} ({len(lines)} строк)')
    if not a.filter and not a.source:
        for k in [k for k in man['sources'] if k not in sources()]:
            print(f"убран из снимка (файла больше нет): {man['sources'][k]['file']}")
            del man['sources'][k]
            try:
                os.remove(os.path.join(snap, k + '.txt'))
            except OSError:
                pass
    if a.art:
        man['pictures'] = pictures_now()
        print(f"приняты картинки: {len(man['pictures'])}")
    elif not a.filter and not a.source and has_changes(art=True):
        print('Не приняты: документ с заданиями по графике и картинки. Их принимает сценарий mod-design, когда '
              'каждое новое задание занесено в «Перечень графики»: spec.py accept --art')
    man['accepted'] = stamp
    with open(os.path.join(snap, 'manifest.json'), 'w', encoding='utf-8', newline='\n') as fh:
        json.dump(man, fh, ensure_ascii=False, indent=1, sort_keys=True)
    print(f'Снимок замысла: {snap}')


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest='cmd', required=True)
    sub.add_parser('status')
    d = sub.add_parser('diff')
    d.add_argument('filter', nargs='?')
    d.add_argument('--art', action='store_true', help='only the graphics: its document and the pictures')
    s = sub.add_parser('show')
    s.add_argument('filter')
    s.add_argument('--slide', type=int)
    s.add_argument('--pictures', help='folder to save the pictures of the slide(s) into')
    c = sub.add_parser('accept')
    c.add_argument('filter', nargs='?')
    c.add_argument('--from', dest='source', help='accept this file (an older copy) instead of the current document')
    c.add_argument('--art', action='store_true', help='accept the graphics: its document and the pictures')
    c.add_argument('--unread', action='store_true',
                   help='accept documents that `spec.py diff` has not shown since they were last saved')
    a = ap.parse_args()
    {'status': cmd_status, 'diff': cmd_diff, 'show': cmd_show, 'accept': cmd_accept}[a.cmd](a)


if __name__ == '__main__':
    main()
