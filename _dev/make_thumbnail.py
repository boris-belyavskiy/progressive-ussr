"""Thumbnail of the mod (thumbnail.png: the launcher and the Paradox Mods page) from the author's poster.

    python -I -X utf8 _dev/make_thumbnail.py [poster.png]

Source: the newest picture named like "Миниатюра ..." / "thumbnail" / "poster" in the pictures folder of the
design folder (found by _dev/tools/project.py), or the file given on the command line.   (16:9)
The poster is kept whole (16:9, no cropping) and scaled down until the PNG is under 1 MB - the size
the launcher accepts for an upload.
"""
import fnmatch
import os
import sys

from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
MOD = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(HERE, 'tools'))
import project  # noqa: E402

OUT = os.path.join(MOD, 'thumbnail.png')
LIMIT = 1_000_000  # bytes


def poster():
    if len(sys.argv) > 1:
        return sys.argv[1]
    names = ('*миниатюр*', '*thumbnail*', '*poster*', '*постер*')  # in any subfolder, archives not counted
    hits = [path for path in project.pictures(('.png', '.jpg', '.jpeg')).values()
            if any(fnmatch.fnmatch(os.path.basename(path).lower(), n) for n in names)]
    if not hits:
        raise SystemExit('No poster found in the pictures folder: pass the file as an argument.')
    return max(hits, key=os.path.getmtime)


def main():
    path = poster()
    src = Image.open(path).convert('RGB')
    for width in (1280, 1152, 1024, 960, 896, 800, 720, 640):
        height = round(width * src.height / src.width)
        img = src.resize((width, height), Image.LANCZOS)
        img.save(OUT, optimize=True)
        if os.path.getsize(OUT) <= LIMIT:
            break
    print(f'thumbnail.png from "{os.path.basename(path)}": {img.width}x{img.height}, {os.path.getsize(OUT) // 1024} KB')


if __name__ == '__main__':
    main()
