"""Where things are on this machine, and how to find the author's design files by the meaning of their names.

The design folder (Word documents, the focus tree deck, pictures, the work journal) is NOT part of this
repository. Its location is machine-specific and is read from, in this order:

    1. the environment variable PUSSR_DESIGN
    2. _dev/local.json  ->  {"design": "<path>"}      (not in git; copy _dev/local.example.json)

The author renames, renumbers and moves the files in that folder freely ("3. Журнал сессий" became
"2. Журнал сессий" and then "Журнал сессий" inside another folder; "20261129 Focus Tree.pptx" became
"20261130 Focus Tree.pptx"). So nothing here relies on an exact name or place:
  - the working files of the agents are found by a pattern anywhere in the design folder (ROLES, role());
  - the snapshot of the design is found by its manifest.json (snapshot_dir());
  - a design document is identified by its name without the leading numbers and dates (key()).
The layout the author keeps (2026-12-03): the design documents and the current deck in the root, one folder
for architecture, programming and the work of the agents, one folder for portraits and design, and an archive
with the older versions of the deck.
"""
import fnmatch
import json
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))  # _dev/tools
DEV = os.path.dirname(HERE)
MOD = os.path.dirname(DEV)
LOCAL = os.path.join(DEV, 'local.json')
DEFAULT_GAME = r"C:\Program Files (x86)\Steam\steamapps\common\Hearts of Iron IV"

# role -> (patterns, is a directory); matched case-insensitively against names anywhere in the design folder
ROLES = {
    'journal': (('*журнал*',), True),
    'images': (('*portraits*', '*портрет*', '*картин*', '*images*'), True),
    'archive': (('*archive*', '*архив*'), True),
    'errors': (('*разбор ошибок*.md',), False),
    'questions': (('*допущени*.md',), False),
    'architecture': (('*архитектур*.md',), False),
    'map': (('*карта*.md',), False),
    'art': (('*перечень график*.md',), False),
}
# a design document with the tasks for the graphics ("Доработка дизайна"): it and the pictures folder are the
# business of the mod-design scenario and are accepted into the snapshot apart from the rest (spec.py accept --art)
ART_DOC = ('*дизайн*', '*design*')
DEPTH = 3  # how deep in the design folder the working files of the agents are looked for


def _local():
    try:
        with open(LOCAL, encoding='utf-8-sig') as fh:
            return json.load(fh)
    except (OSError, ValueError):
        return {}


def design_dir(required=True):
    """The author's design folder, or None (SystemExit when required and not found)."""
    for cand in (os.environ.get('PUSSR_DESIGN'), _local().get('design')):
        if cand and os.path.isdir(os.path.expandvars(cand)):
            return os.path.expandvars(cand)
    if required:
        raise SystemExit('The design folder was not found. Put its path into _dev/local.json as '
                         '{"design": "<path>"} (see _dev/local.example.json) or set PUSSR_DESIGN.')
    return None


def game_dir():
    """The installed game (vanilla files, read only)."""
    cand = _local().get('game')
    return os.path.expandvars(cand) if cand else DEFAULT_GAME


def user_dir():
    """The game's user folder (logs, save games, mod descriptors), or None."""
    home = os.path.expanduser('~')
    tail = os.path.join('Paradox Interactive', 'Hearts of Iron IV')
    cands = [_local().get('user_dir'),
             os.path.join(home, 'OneDrive', 'Документы', tail),
             os.path.join(home, 'OneDrive', 'Documents', tail),
             os.path.join(home, 'Documents', tail)]
    for cand in cands:
        if cand and os.path.isdir(os.path.expandvars(cand)):
            return os.path.expandvars(cand)
    return None


def key(name):
    """Identity of a design document that survives renumbering and re-dating:
    '20261130 Focus Tree.pptx' -> 'focus tree', '2. Политические фокусы и решения.docx' -> 'политические фокусы и решения'."""
    stem = os.path.splitext(os.path.basename(name))[0]
    return re.sub(r'\s+', ' ', re.sub(r'^[\d.\s_\-]+', '', stem)).strip().lower()


def find(patterns, base=None, dirs=False):
    """Names in `base` (the design folder by default) that match any pattern, case-insensitively."""
    base = base or design_dir()
    if isinstance(patterns, str):
        patterns = (patterns,)
    out = []
    for name in sorted(os.listdir(base)):
        if name.startswith('~$'):  # lock file of an open Office document
            continue
        if os.path.isdir(os.path.join(base, name)) != dirs:
            continue
        if _match(name, patterns):
            out.append(os.path.join(base, name))
    return out


def _match(name, patterns):
    return any(fnmatch.fnmatch(name.lower(), p.lower()) for p in patterns)


def is_archive(name):
    """Is a folder with this name an archive? The author keeps one in the root and one inside the pictures
    folder ("0. Archived", 2026-12-05); what lies in an archive is neither design nor a source of graphics."""
    return _match(name, ROLES['archive'][0])


def is_art_doc(name):
    return _match(os.path.splitext(os.path.basename(name))[0], ART_DOC)


def _entries():
    """(depth, path, is a directory) for everything in the design folder down to DEPTH levels.
    The archive, hidden folders and the snapshot of the design are listed but not entered."""
    out = []

    def visit(folder, depth):
        try:
            names = sorted(os.listdir(folder))
        except OSError:
            return
        for name in names:
            if name.startswith(('~$', '.')):
                continue
            path = os.path.join(folder, name)
            is_dir = os.path.isdir(path)
            out.append((depth, path, is_dir))
            if is_dir and depth < DEPTH and not _match(name, ROLES['archive'][0]) \
                    and not os.path.isfile(os.path.join(path, 'manifest.json')):
                visit(path, depth + 1)

    base = design_dir(required=False)
    if base:
        visit(base, 1)
    return out


def role(name):
    """Path of the file / folder that plays this role, wherever in the design folder the author keeps it, or
    None. Several matches: the one closest to the root, then the most recently changed."""
    patterns, dirs = ROLES[name]
    hits = [(depth, path) for depth, path, is_dir in _entries()
            if is_dir == dirs and _match(os.path.basename(path), patterns)]
    if not hits:
        return None
    top = min(depth for depth, _path in hits)
    return max((path for depth, path in hits if depth == top), key=os.path.getmtime)


def bridge_dir():
    """The folder with the working files of the agents (architecture, map, register, error guide): the one
    that holds the architecture file; the root of the design folder if there is no such file yet."""
    arch = role('architecture')
    return os.path.dirname(arch) if arch else design_dir()


def snapshot_dir():
    """The folder with the accepted state of the design (see spec.py), found by its manifest.json wherever
    the author has moved or renamed it; None if there is no snapshot yet."""
    hits = []
    for _depth, path, is_dir in _entries():
        manifest = os.path.join(path, 'manifest.json')
        if not is_dir or not os.path.isfile(manifest):
            continue
        try:
            with open(manifest, encoding='utf-8') as fh:
                data = json.load(fh)
        except (OSError, ValueError):
            continue
        if isinstance(data, dict) and 'sources' in data:
            hits.append(path)
    return max(hits, key=lambda p: os.path.getmtime(os.path.join(p, 'manifest.json'))) if hits else None


def find_file(filename):
    """A picture or another file of the author by its exact name: the pictures folder and its subfolders
    first (the author regroups them), then anywhere in the design folder. Archives and hidden folders (the
    scratch folders of the agents) are never searched. Returns the path or raises SystemExit."""
    base = design_dir()
    for top in (role('images'), base):
        for root, dirnames, files in os.walk(top or base):
            dirnames[:] = sorted(d for d in dirnames if not is_archive(d) and not d.startswith('.'))
            if filename in files:
                return os.path.join(root, filename)
    raise SystemExit(f'"{filename}" was not found in the design folder ({base}), archives not counted.')


def pictures(exts):
    """Every picture of the pictures folder that is in use: {path from that folder with '/': full path}.
    Archives inside it and hidden folders are left out."""
    folder = role('images')
    out = {}
    if not folder:
        return out
    for root, dirnames, files in os.walk(folder):
        dirnames[:] = [d for d in dirnames if not is_archive(d) and not d.startswith('.')]
        for name in files:
            if name.lower().endswith(exts) and not name.startswith('~$'):
                path = os.path.join(root, name)
                out[os.path.relpath(path, folder).replace('\\', '/')] = path
    return out
