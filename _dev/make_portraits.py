"""Make every in-game picture of the hero (the Traveller) from the three "dark leader" portraits.

    py -I -X utf8 _dev/make_portraits.py [--game "<path to Hearts of Iron IV>"] [--preview sheet.png]

Sources: Dark_leader_male.png, Dark_leader_female.png, Dark_leader_robot.png in the pictures folder of the
design folder (found by _dev/tools/project.py; the design folder is not part of this repository).
The player picks one of the three looks at game start and may change it at any time; every picture below
exists once per look and the game switches between them by the country flag PUSSR_look_<look>.

Writes, for <look> in male / female / robot (uncompressed 32-bit BGRA .dds, which HOI4 reads natively):
  gfx/leaders/SOV/Portrait_PUSSR_hero_<look>.dds                 156x210  leader portrait (as is)
  gfx/interface/ideas/idea_PUSSR_hero_<look>.dds                 65x67    advisor card in the vanilla style:
        tilted photo + sheet of paper, taken from the vanilla advisor cards (the photo area is found as the
        pixels that differ between vanilla cards, everything else is the shared template)
  gfx/interface/goals/focus_PUSSR_critical_theory_<look>.dds     100x88   focus icon in the style of the vanilla
        Left / Right Opposition icons: wreath and shield of the vanilla "Bukharinists" icon with the hero
        instead of Bukharin
  gfx/interface/decisions/PUSSR_decision_place_hq_<look>.dds         HQ building + hero   (map icon)
  gfx/interface/decisions/PUSSR_decision_opposition_state_<look>.dds red flag + hero      (map icon)
  gfx/interface/decisions/PUSSR_decision_hq_marker_<look>.dds        desaturated HQ icon  (working HQ)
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
# the head in the 1181x1332 sources: (left, top, right) of a box that holds hair, ears and chin of all three
HEAD_BOX = (170, 0, 1010)
BACKDROP = (214, 180, 126)  # the warm studio background of the sources


def source(look):
    return Image.open(project.find_file(f'Dark_leader_{look}.png')).convert('RGB')


# The leader portrait (156x210, the screen of the choice of a country and the politics windows) is drawn on the background of the other rulers of
# the game (the author, 14 December 2026, Г-303..Г-305: "I changed their background, to match the others in the game"). The advisor card, the focus
# icon and the map icons keep the head with the warm background of the three sources above.
RULER_FILES = {'male': 'Портрет героя — Мужской образ (фон правителей).png',
               'female': 'Портрет героя — Женский образ (фон правителей).png',
               'robot': 'Портрет героя — Робот (фон правителей).png'}


def ruler_source(look):
    return Image.open(project.find_file(RULER_FILES[look])).convert('RGB')


# The pictures on the background of the rulers are the three sources above scaled by 1470 / 1332 = 1.1035 and cut at the sides by 105 px (1092 x 1470 instead of
# 1181 x 1332), so the numbers measured on the old sources (HEAD_BOX, the crop of the advisor card) move the same way: x' = x * 1.1035 - 105, widths * 1.1035.
# The advisor card and the map icons are made from the new pictures too (the author, 14 December 2026); the focus icon is not (it keeps the standard
# template of the Right Opposition icon with the warm shield, the author said to leave it).
RULER_HEAD_BOX = (83, 0, 1010)      # HEAD_BOX (170, 0, 1010) on the new pictures
RULER_CARD_CROP = (160, 1214)       # left 240 and width 1100 of the card crop on the new pictures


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
    x0, y0, x1 = box or HEAD_BOX
    return src.crop((x0, y0, x1, y0 + round((x1 - x0) / ratio)))


def cutout(src):
    """RGBA copy of the portrait without its studio background.
    The figure is a dark silhouette on a light background: background = light pixels connected to the
    top / left / right border (the white collar is enclosed by the dark suit, so it stays)."""
    lum = np.array(ImageOps.grayscale(src)).astype(int)
    light = lum > 118
    light = ndimage.binary_opening(light, iterations=2)
    lab, n = ndimage.label(light)
    border = set(lab[0, :]) | set(lab[:, 0]) | set(lab[:, -1])
    border.discard(0)
    bg = np.isin(lab, list(border))
    fg = ndimage.binary_fill_holes(~bg)
    fg = ndimage.binary_opening(fg, iterations=2)
    alpha = Image.fromarray((fg * 255).astype('uint8')).filter(ImageFilter.GaussianBlur(2.0))
    out = src.convert('RGBA')
    out.putalpha(alpha)
    return out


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
    # the photo: the head with its own warm background, slightly tilted like the vanilla ones
    # The sheet of paper covers the lower right of the photo, so the head sits in the upper left
    # (the source is padded to the right and at the bottom by repeating its edge).
    k = 8
    pw, ph = (x1 - x0 + 7) * k, (y1 - y0 + 7) * k
    left, cw = crop or (240, 1100)                      # left edge and width of the crop in source pixels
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


def focus_icon(src, cut, look, game):
    """Vanilla 'Bukharinists' icon: red-and-gold wreath, shield frame, the head on top.
    The hero is a dark silhouette, so the shield gets the warm backdrop of the portrait instead of the
    vanilla dark one, and the head keeps its colours (the red glasses are what makes it readable)."""
    base = Image.open(os.path.join(game, 'gfx', 'interface', 'goals', 'focus_SOV_bukharinists.dds')).convert('RGBA')
    a = np.array(base).astype(int)
    al = a[..., 3]
    sat = np.max(a[..., :3], -1) - np.min(a[..., :3], -1)
    yy, xx = np.indices(al.shape)
    grey = (sat < 26) & (al > 0) & (xx > 22) & (xx < 78) & (yy > 4) & (yy < 80)  # the old portrait
    grey = ndimage.binary_closing(grey, iterations=1)
    shield_top = 31
    k = 8
    W, H = base.size
    interior = [(28.5, 20), (28.5, 61.5), (33, 65.5), (41, 68.5), (50, 73.5), (59, 68.5), (67, 65.5),
                (71.5, 61.5), (71.5, 20)]
    mi = Image.new('L', (W * k, H * k), 0)
    ImageDraw.Draw(mi).polygon([(x * k, y * k) for x, y in interior], fill=255)
    inside = np.array(mi.resize((W, H), Image.LANCZOS)) > 110

    px = np.array(base)
    # inside the shield the old portrait becomes the warm backdrop, above the shield - nothing;
    # grey pixels elsewhere (shadows of the wreath) are left alone
    shade = np.clip(1.0 - (yy - shield_top) / 90.0, 0.55, 1.0)
    for c in range(3):
        px[..., c] = np.where(grey & inside & (yy >= shield_top), (BACKDROP[c] * shade).astype('uint8'), px[..., c])
    px[..., 3] = np.where(grey & inside & (yy >= shield_top), 255, px[..., 3])
    px[grey & (yy < shield_top) & (xx > 25) & (xx < 75)] = (0, 0, 0, 0)
    frame = Image.fromarray(px, 'RGBA')

    # where the new portrait may show: the shield interior and everything above its top edge
    m = mi.copy()
    ImageDraw.Draw(m).rectangle((14 * k, 0, 86 * k, shield_top * k), fill=255)
    m = m.resize((W, H), Image.LANCZOS)

    w, h = cut.size
    hw = 62                                             # width of the whole photo on the icon, px
    hh = round(hw * h / w)
    head = cut.resize((hw, hh), Image.LANCZOS)
    # a thin light rim keeps the dark head readable where it leaves the shield
    ha = head.getchannel('A')
    rim = ImageChops_subtract(ha.filter(ImageFilter.MaxFilter(3)), ha)
    glow = Image.new('RGBA', head.size, (236, 204, 150, 0))
    glow.putalpha(rim)
    layer = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    layer.alpha_composite(glow, ((W - hw) // 2, 6))
    layer.alpha_composite(head, ((W - hw) // 2, 6))
    la = np.array(layer)
    la[..., 3] = (la[..., 3].astype(int) * np.array(m).astype(int) // 255).astype('uint8')
    layer = Image.fromarray(la, 'RGBA')

    out = frame.copy()
    out.alpha_composite(layer)
    # the gold shield edge and the wreath stay in front of the shoulders
    fa, oa = np.array(frame), np.array(out)
    front = (sat >= 26) & (al > 60) & (yy >= shield_top + 1) & ~(grey & inside)
    oa[front] = fa[front]
    out = Image.fromarray(oa, 'RGBA')
    save_dds(out, os.path.join(MOD, 'gfx', 'interface', 'goals', f'focus_PUSSR_critical_theory_{look}.dds'))
    return out


def ImageChops_subtract(a, b):
    return Image.fromarray(np.clip(np.array(a).astype(int) - np.array(b).astype(int), 0, 255).astype('uint8'))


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
    g = ImageOps.grayscale(hq.convert('RGB'))
    marker = Image.merge('RGBA', (g, g, g, hq.getchannel('A')))
    save_dds(marker, os.path.join(out, f'PUSSR_decision_hq_marker_{look}.dds'))
    return hq, flag, marker


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--game', default=DEFAULT_GAME)
    ap.add_argument('--preview', help='also save an enlarged preview sheet (png) to this path')
    a = ap.parse_args()
    template = advisor_template(a.game)
    rows = []
    for look in LOOKS:
        src = source(look)
        cut = cutout(src)
        ruler = ruler_source(look)
        big = leader_portrait(ruler, look)
        card = advisor_card(ruler, look, template, RULER_CARD_CROP)
        icon = focus_icon(src, cut, look, a.game)     # the old source: the standard template, left as it is
        hq, flag, marker = map_icons(ruler, look, a.game, RULER_HEAD_BOX)
        rows.append([(big, 2), (card, 5), (icon, 4), (hq, 6), (flag, 6), (marker, 6),
                     (cut.resize((cut.width // 4, cut.height // 4), Image.LANCZOS), 1)])
    if a.preview:
        rh = 440
        sheet = Image.new('RGBA', (1800, rh * len(rows)), (70, 84, 76, 255))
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
