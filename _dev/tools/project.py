"""Where things are on this machine, and how to find the author's design files by the meaning of their names.

The design folder (Word documents, the focus tree deck, pictures, the work journal) is NOT part of this
repository. Its location is machine-specific and is read from, in this order:

    1. the environment variable PUSSR_DESIGN
    2. _dev/local.json  ->  {"design": "<path>"}      (not in git; copy _dev/local.example.json)

The author renames and renumbers the files in that folder freely ("3. Журнал сессий" became "2. Журнал сессий",
"20261129 Focus Tree.pptx" became "20261130 Focus Tree.pptx"). So nothing here relies on an exact name:
files are found by a pattern (ROLES), and a design document is identified by its name without the leading
numbers and dates (key()).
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

# role -> (patterns, is a directory); matched case-insensitively against the names in the design folder
ROLES = {
    'journal': (('*журнал*',), True),
    'service': (('*служебн*',), True),
    'images': (('*portraits*', '*портрет*', '*картин*', '*images*'), True),
    'archive': (('*archive*', '*архив*'), True),
    'errors': (('*разбор ошибок*.md',), False),
    'questions': (('*допущени*.md',), False),
    'architecture': (('*архитектур*.md',), False),
    'map': (('*карта*.md',), False),
}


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
        if any(fnmatch.fnmatch(name.lower(), p.lower()) for p in patterns):
            out.append(os.path.join(base, name))
    return out


def role(name, base=None):
    """Path of the file / folder that plays this role in the design folder, or None.
    Several matches: the most recently changed one."""
    patterns, dirs = ROLES[name]
    hits = find(patterns, base, dirs)
    return max(hits, key=os.path.getmtime) if hits else None


def find_file(filename):
    """A picture or another file of the author by its exact name: the pictures folder first, then anywhere
    in the design folder except the archive. Returns the path or raises SystemExit."""
    base = design_dir()
    images = role('images')
    if images and os.path.isfile(os.path.join(images, filename)):
        return os.path.join(images, filename)
    archive = role('archive')
    for root, dirnames, files in os.walk(base):
        dirnames[:] = [d for d in dirnames if os.path.join(root, d) != archive and not d.startswith('.')]
        if filename in files:
            return os.path.join(root, filename)
    raise SystemExit(f'"{filename}" was not found in the design folder ({base}).')
