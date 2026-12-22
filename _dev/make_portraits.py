"""Make every in-game picture of the hero (the Traveller) from the three ruler portraits.

    py -I -X utf8 _dev/make_portraits.py [--game "<path to Hearts of Iron IV>"] [--preview sheet.png]

The approved pictures in RULER_FILES are found by name in the design folder via _dev/tools/project.py.
The player picks one of the three looks at game start and may change it at any time; every picture below
exists once per look and the game switches between them by the country flag PUSSR_look_<look>.

Writes, for <look> in male / female / robot (uncompressed 32-bit BGRA .dds, which HOI4 reads natively):
  gfx/leaders/SOV/Portrait_PUSSR_hero_<look>.dds                 156x210  leader portrait (as is)
  gfx/interface/ideas/idea_PUSSR_hero_<look>.dds                 65x67    advisor card in the vanilla style:
        tilted photo + sheet of paper, taken from the vanilla advisor cards (the photo area is found as the
        pixels that differ between vanilla cards, everything else is the shared template)
  gfx/interface/decisions/PUSSR_decision_place_hq_<look>.dds         HQ building + hero   (map icon)
  gfx/interface/decisions/PUSSR_decision_opposition_state_<look>.dds red flag + hero      (map icon)
  gfx/interface/decisions/PUSSR_decision_hq_marker_<look>.dds        desaturated HQ icon  (working HQ), checked
  gfx/interface/decisions/PUSSR_decision_opposition_marker_<look>.dds grey flag + hero, checked (a recruited state)
"""
import argparse
import glob
import os
import struct
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageOps
from scipy import ndimage

HERE = os.path.dirname(os.path.abspath(__file__))
MOD = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(HERE, 'tools'))
import project  # noqa: E402

LOOKS = ('male', 'female', 'robot')
DEFAULT_GAME = r"C:\Program Files (x86)\Steam\steamapps\common\Hearts of Iron IV"
# One source per look for the leader, advisor and map icons (the icon of the root focus: PUSSR_art.py, CRITICAL_THEORY_ICONS).
RULER_FILES = {'male': 'Портрет героя — Мужской образ (фон правителей).png',
               'female': 'Портрет героя — Женский образ (фон правителей).png',
               'robot': 'Портрет героя — Робот (фон правителей).png'}


def ruler_source(look):
    return Image.open(project.find_file(RULER_FILES[look])).convert('RGB')


# Framing for the 1092x1470 portraits: (left, top, right) and (left, width), respectively.
RULER_HEAD_BOX = (83, 0, 1010)
RULER_CARD_CROP = (160, 1214)


def save_dds(img, path):
    img = img.convert('RGBA')
    w, h = img.size
    r, g, b, a = img.split()
    data = Image.merge('RGBA', (b, g, r, a)).tobytes()  # BGRA in memory
    header = struct.pack(
        '<4s I I I I I I I 11I  I I 4s I I I I I  I I I I I',
        b'DDS ', 124, 0x100F, h, w, w * 4, 0, 0, *([0] * 11),
        32, 0x41, b'\0\0\0\0', 32, 0x00FF0000, 0x0000FF00, 0x000000FF, 0xFF000000,
        0x1000, 0, 0, 0, 0)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'wb') as fh:
        fh.write(header + data)


def crop_to_ratio(img, ratio, top_bias=0.0):
    w, h = img.size
    if w / h > ratio:
        nw = round(h * ratio)
        x = (w - nw) // 2
        return img.crop((x, 0, x + nw, h))
    nh = round(w / ratio)
    y = round((h - nh) * top_bias)
    return img.crop((0, y, w, y + nh))


def head_crop(src, ratio, box=None):
    """The head with its own background: a box of the given width / height ratio from the top of the photo."""
    x0, y0, x1 = box or RULER_HEAD_BOX
    return src.crop((x0, y0, x1, y0 + round((x1 - x0) / ratio)))


def leader_portrait(src, look):
    big = crop_to_ratio(src, 156 / 210, 0.0).resize((156, 210), Image.LANCZOS)
    save_dds(big, os.path.join(MOD, 'gfx', 'leaders', 'SOV', f'Portrait_PUSSR_hero_{look}.dds'))
    return big


def advisor_template(game):
    """Vanilla advisor cards share one template (dark photo frame, sheet of paper, shadow).
    Returns (template RGBA array, boolean mask of the photo area)."""
    cards = []
    for p in sorted(glob.glob(os.path.join(game, 'gfx', 'interface', 'ideas', 'idea_SOV_*.dds'))):
        im = Image.open(p).convert('RGBA')
        if im.size == (65, 67):
            cards.append(np.array(im).astype(int))
    if len(cards) < 8:
        raise SystemExit('advisor card: too few vanilla cards found - vanilla changed?')
    med = np.median(np.stack(cards), axis=0)
    # keep only the cards built on the common template: their paper corner matches the median
    paper = (slice(40, 60), slice(45, 62))
    good = [c for c in cards if np.abs(c[paper] - med[paper]).mean() < 12]
    st = np.stack(good)
    med = np.median(st, axis=0)
    spread = (st.max(0) - st.min(0)).max(-1)
    photo = (spread > 60) & (med[..., 3] > 200)
    photo[:, 46:] = False
    photo[58:, :] = False
    photo = ndimage.binary_closing(photo, iterations=2)
    photo = ndimage.binary_fill_holes(photo)
    lab, n = ndimage.label(photo)
    if n > 1:  # the photo is the biggest blob
        sizes = ndimage.sum(photo, lab, range(1, n + 1))
        photo = lab == (1 + int(np.argmax(sizes)))
    return med, photo


def advisor_card(src, look, template, crop=None):
    med, photo = template
    ys, xs = np.where(photo)
    x0, x1, y0, y1 = xs.min(), xs.max(), ys.min(), ys.max()
    # the photo: the head with its own background, slightly tilted like the vanilla ones
    # The sheet of paper covers the lower right of the photo, so the head sits in the upper left
    # (the source is padded to the right and at the bottom by repeating its edge).
    k = 8
    pw, ph = (x1 - x0 + 7) * k, (y1 - y0 + 7) * k
    left, cw = crop or RULER_CARD_CROP
    ch = round(cw * ph / pw)
    m = 60                                              # m: margin eaten by the rotation
    arr = np.array(src)
    need_r, need_b = max(0, left + cw + m - arr.shape[1]), max(0, ch + m - arr.shape[0])
    arr = np.pad(arr, ((m, need_b), (0, need_r), (0, 0)), mode='edge')
    big = Image.fromarray(arr).crop((left - m, 0, left + cw + m, ch + 2 * m))
    big = big.rotate(3.0, resample=Image.BICUBIC, expand=False).crop((m, m, m + cw, m + ch))
    head = ImageEnhance.Contrast(big).enhance(1.05).convert('RGBA')
    small = head.resize((x1 - x0 + 7, y1 - y0 + 7), Image.LANCZOS)

    base = Image.fromarray(np.clip(med, 0, 255).astype('uint8'), 'RGBA')
    layer = Image.new('RGBA', (65, 67), (0, 0, 0, 0))
    layer.paste(small, (x0 - 3, y0 - 3))
    out = Image.composite(layer, base, Image.fromarray((photo * 255).astype('uint8')))
    # a thin dark inner edge, as on the vanilla photos
    edge = photo & ~ndimage.binary_erosion(photo)
    px = np.array(out)
    px[edge, :3] = (px[edge, :3] * 0.55).astype('uint8')
    out = Image.fromarray(px, 'RGBA')
    save_dds(out, os.path.join(MOD, 'gfx', 'interface', 'ideas', f'idea_PUSSR_hero_{look}.dds'))
    return out


def mini_head(src, w, h, box=None):
    """Tiny head with its background and soft corners, like the vanilla mini portraits on map icons."""
    head = head_crop(src, w / h, box)
    head = ImageEnhance.Contrast(head).enhance(1.15)
    small = head.resize((w, h), Image.LANCZOS).filter(ImageFilter.UnsharpMask(radius=0.6, percent=80, threshold=0))
    tile = small.convert('RGBA')
    alpha = Image.new('L', (w, h), 0)
    ImageDraw.Draw(alpha).rounded_rectangle((0, 0, w - 1, h - 1), radius=3, fill=255)
    tile.putalpha(alpha)
    edge = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    ImageDraw.Draw(edge).rounded_rectangle((0, 0, w - 1, h - 1), radius=3, outline=(24, 18, 12, 255))
    tile.alpha_composite(edge)
    return tile


def spain_mark(game, colour):
    """One mark of the vanilla garrisons of Spain ('green' - a check, 'red' - a cross), cut out with its dark edge."""
    name = 'decision_spr_garrison_control_' + ('none' if colour == 'green' else 'total')  # three checks / three crosses
    with Image.open(os.path.join(game, 'gfx', 'interface', 'decisions', name + '.dds')) as donor:
        donor = donor.convert('RGBA')
    band = np.array(donor.crop((0, 26, donor.width, donor.height)))
    r, g, a = band[..., 0].astype(int), band[..., 1].astype(int), band[..., 3]
    core = ((g - r > 40) if colour == 'green' else (r - g > 60)) & (a > 120)
    band[..., 3] = np.where(ndimage.binary_dilation(core, structure=np.ones((3, 3), dtype=bool)), a, 0)
    columns = np.nonzero(core.any(axis=0))[0]
    left, third = int(columns[0]), (columns[-1] + 1 - columns[0]) / 3.0
    one = Image.fromarray(band).crop((max(left - 1, 0), 0, int(round(left + third)), band.shape[0]))
    return one.crop(one.getchannel('A').getbbox())


def grey(img):
    """The picture without its colours: something that has already happened (the author, 18.12.2026)."""
    g = ImageOps.grayscale(img.convert('RGB'))
    return Image.merge('RGBA', (g, g, g, img.convert('RGBA').getchannel('A')))


def with_mark(icon, mark):
    """The mark (a check, a cross) in the lower right corner of a map icon, half as big again."""
    sign = mark.resize((round(mark.width * 1.5), round(mark.height * 1.5)), Image.LANCZOS)
    w, h = max(icon.width, 40), max(icon.height, 38)
    out = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    out.alpha_composite(icon.convert('RGBA'), ((w - icon.width) // 2, (h - icon.height) // 2))
    out.alpha_composite(sign, (w - sign.width, h - sign.height))
    return out


def map_icons(src, look, game, box=None):
    """Map / decision icons of the opposition, made like the vanilla Right Opposition ones with the hero
    instead of Bukharin; the desaturated HQ icon marks a working headquarters."""
    out = os.path.join(MOD, 'gfx', 'interface', 'decisions')
    vanilla = os.path.join(game, 'gfx', 'interface', 'decisions')
    hq = Image.open(os.path.join(vanilla, 'decision_SOV_place_hq.dds')).convert('RGBA')              # building only
    hq.alpha_composite(mini_head(src, 16, 21, box), (15, 6))                                             # where vanilla puts Bukharin
    save_dds(hq, os.path.join(out, f'PUSSR_decision_place_hq_{look}.dds'))
    flag = Image.open(os.path.join(vanilla, 'decision_SOV_right_opposition_state.dds')).convert('RGBA')  # red flag + Bukharin
    flag.alpha_composite(mini_head(src, 15, 21, box), (15, 9))                                           # the hero covers Bukharin
    save_dds(flag, os.path.join(out, f'PUSSR_decision_opposition_state_{look}.dds'))
    check = spain_mark(game, 'green')
    marker = with_mark(grey(hq), check)  # the working headquarters: grey, as every state that is ours, and checked
    save_dds(marker, os.path.join(out, f'PUSSR_decision_hq_marker_{look}.dds'))
    save_dds(with_mark(grey(flag), check), os.path.join(out, f'PUSSR_decision_opposition_marker_{look}.dds'))
    return hq, flag, marker


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--game', default=DEFAULT_GAME)
    ap.add_argument('--preview', help='also save an enlarged preview sheet (png) to this path')
    a = ap.parse_args()
    template = advisor_template(a.game)
    rows = []
    for look in LOOKS:
        ruler = ruler_source(look)
        big = leader_portrait(ruler, look)
        card = advisor_card(ruler, look, template)
        hq, flag, marker = map_icons(ruler, look, a.game)
        rows.append([(big, 2), (card, 5), (hq, 6), (flag, 6), (marker, 6)])
    if a.preview:
        rh = 440
        width = 24 + max(sum(tile.width * scale for tile, scale in row) + 14 * (len(row) - 1) for row in rows)
        sheet = Image.new('RGBA', (width, rh * len(rows)), (70, 84, 76, 255))
        for r, tiles in enumerate(rows):
            x = 12
            for t, kk in tiles:
                b = t.convert('RGBA').resize((t.width * kk, t.height * kk), Image.LANCZOS)
                sheet.alpha_composite(b, (x, r * rh + 10))
                x += b.width + 14
        sheet.save(a.preview)
    print('hero pictures written for: ' + ', '.join(LOOKS))


if __name__ == '__main__':
    main()
