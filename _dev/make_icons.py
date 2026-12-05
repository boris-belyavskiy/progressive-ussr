"""Make the interface pieces of the mod that do not show the hero, from vanilla art.

    python -I -X utf8 _dev/make_icons.py [--game "<path to Hearts of Iron IV>"]

1. Map mode button: the vanilla strips gfx/interface/mapmode/mapmode_buttons_(de)selected_small.dds hold
   18 frames of 20x18 px; frame 10 is a star.
   -> gfx/interface/mapmode/PUSSR_mapmode_(de)selected_small.dds
2. Pieces of the "look" and "alias" windows of the hero (interface/PUSSR_identity.gui):
   -> gfx/interface/PUSSR_key.dds            a letter key: the two ends of the vanilla 123x34 button
   -> gfx/interface/PUSSR_field.dds          the box a name is typed into
   -> gfx/interface/PUSSR_field_active.dds   the same box with a gold edge (the field being typed into)
   -> gfx/interface/PUSSR_look_frame.dds     gold frame around the chosen portrait
3. Focus icon "Denounce the Cult of Personality" (speaker_icon)
   -> gfx/interface/goals/focus_PUSSR_denounce_personality_cult.dds

4. Science direction ("Socio-Economic Development"):
   -> gfx/interface/buildings/PUSSR_building_icon_strip.dds  the vanilla strip of building icons (31 frames
      of 46x46) with five frames of our buildings (32-36); interface/countrystateview.gfx points to it
      (build.py)
   -> gfx/interface/special_project/PUSSR_*_socioeconomic.dds  icons of the area: the large one, the facility
      on the map (3 frames) and the tag on technology cards; sizes and backgrounds as the vanilla ones
   -> gfx/interface/special_project/project_icons/PUSSR_sp_*.dds  pictures of the six projects, white
      drawings as the vanilla ones (161x98)

Every picture with the hero (portraits, advisor cards, focus icon, map icons) is made by make_portraits.py.
Run again after a game update: the strip and the backgrounds come from the installed game.
"""
import argparse
import os
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageOps
from scipy import ndimage

HERE = os.path.dirname(os.path.abspath(__file__))
MOD = os.path.dirname(HERE)
sys.path.insert(0, HERE)
from make_portraits import DEFAULT_GAME, save_dds  # noqa: E402

FRAME, W, H = 10, 20, 18
KEY_W = 38
FIELD = (230, 30)
LOOK = (156, 210)
GOLD = (232, 190, 96, 255)


def speaker_icon(game):
    """Focus icon "Denounce the Cult of Personality": a speaker on the rostrum of the Supreme Soviet, a nod to
    Khrushchev in 1956. Vanilla pieces: the flags and the ribbon of the "Supreme Soviet" icon, the speaker and
    the rostrum of the Japanese "purge speech" icon, the head of the advisor card of Khrushchev."""
    gfx = os.path.join(game, 'gfx', 'interface')
    load = lambda *n: Image.open(os.path.join(gfx, *n)).convert('RGBA')  # noqa: E731
    base = load('goals', 'focus_SOV_the_supreme_soviet.dds')
    speech = load('goals', 'focus_JAP_okadas_military_purge_speech.dds')
    card = load('ideas', 'idea_nikita_khrushchev.dds')
    k = 8

    # the medallion behind the speaker: gold ring, dark red field with a glow
    disc = Image.new('RGBA', (100 * k, 88 * k), (0, 0, 0, 0))
    d = ImageDraw.Draw(disc)
    cx, cy, r = 50 * k, 40 * k, 31 * k
    d.ellipse((cx - r - k, cy - r - k, cx + r + k, cy + r + k), fill=(28, 18, 10, 255))
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=(196, 150, 72, 255))
    d.ellipse((cx - r + k, cy - r + k, cx + r - k, cy + r - k), fill=(120, 84, 34, 255))
    for i in range(40):
        q = (r - 2.6 * k) * (1 - i / 40)
        d.ellipse((cx - q, cy - q, cx + q, cy + q), fill=(70 + i * 2, 12 + i // 2, 12 + i // 2, 255))
    out = disc.resize((100, 88), Image.LANCZOS)

    # the flags stand in front of the medallion, the ribbon below it
    mask = Image.new('L', (100, 88), 0)
    m = ImageDraw.Draw(mask)
    m.polygon([(0, 0), (16, 8), (19, 18), (30, 46), (28, 88), (0, 88)], fill=255)
    m.polygon([(99, 0), (83, 8), (80, 18), (69, 46), (71, 88), (99, 88)], fill=255)
    flags = Image.new('RGBA', (100, 88), (0, 0, 0, 0))
    flags.paste(base, (0, 0), mask)
    out = Image.alpha_composite(out, flags)

    # the speaker and the rostrum: the grey pixels of the Japanese icon, without its gold and blue
    px = np.array(speech).astype(int)
    grey = (px[..., :3].max(-1) - px[..., :3].min(-1) < 26) & (px[..., 3] > 200)
    zone = np.zeros_like(grey)
    zone[16:49, 24:72] = True
    grey &= zone
    grey = ndimage.binary_closing(grey, iterations=1)
    lab, n = ndimage.label(grey)
    grey = lab == 1 + int(np.argmax(ndimage.sum(grey, lab, range(1, n + 1))))
    body = ImageOps.grayscale(speech.convert('RGB')).convert('RGBA')  # no blue left at the edges
    body.putalpha(Image.fromarray((grey * 255).astype('uint8')))
    out.alpha_composite(body, (2, 6))

    # the head
    big = card.crop((9, 6, 39, 46)).resize((30 * k, 40 * k), Image.LANCZOS)
    hm = Image.new('L', big.size, 0)
    ImageDraw.Draw(hm).ellipse((3.4 * k, 3.2 * k, 25.4 * k, 37 * k), fill=255)
    head = ImageOps.autocontrast(ImageOps.grayscale(big.convert('RGB')), cutoff=1).convert('RGBA')
    head.putalpha(hm.filter(ImageFilter.GaussianBlur(k * 0.5)))
    head = head.resize((22, 29), Image.LANCZOS)
    out.alpha_composite(head, (41, 2))

    # the rostrum, with the crest of the Supreme Soviet icon on its front
    ros = Image.new('RGBA', (46 * k, 25 * k), (0, 0, 0, 0))
    d = ImageDraw.Draw(ros)
    d.polygon([(4 * k, 4 * k), (42 * k, 4 * k), (40 * k, 25 * k), (6 * k, 25 * k)], fill=(92, 92, 92, 255), outline=(20, 20, 20, 255))
    for i in range(6):
        d.line([(9 * k + i * 5.6 * k, 5 * k), (9.6 * k + i * 5.4 * k, 25 * k)], fill=(66, 66, 66, 255), width=k // 2)
    d.rectangle((k, 0, 45 * k, 4 * k), fill=(168, 168, 168, 255), outline=(20, 20, 20, 255), width=k // 2)
    d.rectangle((1.5 * k, 2.6 * k, 44.5 * k, 3.6 * k), fill=(110, 110, 110, 255))
    out.alpha_composite(ros.resize((46, 25), Image.LANCZOS), (27, 53))
    crest = base.crop((32, 3, 68, 39))
    cm = Image.new('L', (36 * k, 36 * k), 0)
    ImageDraw.Draw(cm).ellipse((k, k, 35 * k, 35 * k), fill=255)
    crest.putalpha(cm.resize((36, 36), Image.LANCZOS))
    out.alpha_composite(crest.resize((19, 19), Image.LANCZOS), (40, 57))

    # the ribbon
    rib = Image.new('L', (100, 88), 0)
    ImageDraw.Draw(rib).polygon([(21, 68), (36, 71), (64, 71), (79, 68), (79, 76), (64, 84), (36, 84), (21, 76)], fill=255)
    ribbon = Image.new('RGBA', (100, 88), (0, 0, 0, 0))
    ribbon.paste(base, (0, 0), rib)
    out.alpha_composite(ribbon, (0, 2))

    shadow = Image.new('RGBA', (100, 88), (0, 0, 0, 0))
    shadow.putalpha(out.getchannel('A').filter(ImageFilter.GaussianBlur(1.6)).point(lambda v: v * 6 // 10))
    out = Image.alpha_composite(shadow, out)
    save_dds(out, os.path.join(MOD, 'gfx', 'interface', 'goals', 'focus_PUSSR_denounce_personality_cult.dds'))
    return out


# ---------------------------------------------------------------- science direction
SS = 8  # supersampling of every drawing
STRIP_FRAMES, ICON = 31, 46  # the vanilla building strip
SCIENCE_FRAMES = ('facility', 'ntk_park', 'computing_centre', 'urban_complex', 'health_cluster')  # frames 32-36
ORANGE_TOP, ORANGE_BOTTOM = (253, 198, 38), (242, 90, 16)
TAG_TOP, TAG_BOTTOM = (74, 238, 214), (14, 158, 150)
INK = (22, 14, 8)


def _canvas(w, h):
    img = Image.new('L', (w * SS, h * SS), 0)
    return img, ImageDraw.Draw(img)


def _unit(box):
    """Maps the 100x100 drawing space of a glyph into a box (x0, y0, x1, y1) of final pixels, supersampled."""
    x0, y0, x1, y1 = box
    kx, ky = (x1 - x0) / 100 * SS, (y1 - y0) / 100 * SS

    def pt(x, y):
        return (x0 * SS + x * kx, y0 * SS + y * ky)

    def rect(d, a, b, c, e, fill=255, r=0):
        d.rounded_rectangle([pt(a, b), pt(c, e)], radius=r * kx, fill=fill)

    def poly(d, pts, fill=255):
        d.polygon([pt(*q) for q in pts], fill=fill)

    def disc(d, cx, cy, rad, fill=255):
        d.ellipse([pt(cx - rad, cy - rad), pt(cx + rad, cy + rad)], fill=fill)

    def line(d, pts, width, fill=255):
        w = max(1, round(width * kx))
        d.line([pt(*q) for q in pts], fill=fill, width=w, joint='curve')
        for q in (pts[0], pts[-1]):
            cx, cy = pt(*q)
            d.ellipse((cx - w / 2, cy - w / 2, cx + w / 2, cy + w / 2), fill=fill)

    return pt, rect, poly, disc, line


def glyph(name, w, h, box):
    """The mask of one glyph, w x h final pixels, drawn into box."""
    img, d = _canvas(w, h)
    pt, rect, poly, disc, line = _unit(box)
    if name == 'facility':  # growth: three bars and a rising arrow
        for x, top in ((6, 66), (39, 48), (72, 32)):
            rect(d, x, top, x + 22, 96, r=2)
        line(d, [(6, 46), (32, 26), (50, 34), (80, 10)], 10)
        poly(d, [(68, 2), (97, 0), (91, 28)])
    elif name == 'ntk_park':  # cooperation of industry and science: a gear and a flask
        import math
        cx, cy = 34, 62
        pts = []
        for i in range(16):
            r = 33 if i % 2 == 0 else 25
            for da in (-7.5, 7.5):
                a = math.radians(i * 22.5 + da)
                pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
        poly(d, pts)
        disc(d, cx, cy, 11, 0)
        flask = [(60, 4), (88, 4), (88, 12), (83, 12), (83, 38), (100, 78), (95, 88), (53, 88), (48, 78), (65, 38),
                 (65, 12), (60, 12)]
        line(d, flask + [flask[0]], 9, 0)  # a gap between the gear and the flask
        poly(d, flask)
        poly(d, [(70, 17), (78, 17), (78, 40), (85, 58), (63, 58), (70, 40)], 0)  # the empty upper part
        disc(d, 68, 72, 4, 0)
        disc(d, 81, 77, 3, 0)
    elif name == 'computing_centre':  # a computer cabinet of the fifties: two tape reels and a control panel
        rect(d, 10, 2, 90, 98, r=7)
        for cx in (32, 68):
            disc(d, cx, 28, 16, 0)
            disc(d, cx, 28, 12)
            disc(d, cx, 28, 4, 0)
            for dx, dy in ((0, -8), (7, 4), (-7, 4)):
                disc(d, cx + dx, 28 + dy, 3, 0)
        line(d, [(32, 44), (44, 52), (56, 52), (68, 44)], 4, 0)
        rect(d, 18, 60, 82, 64, 0)
        for x in (20, 35, 50, 65):
            rect(d, x, 71, x + 11, 79, 0)
        for x in (24, 40, 56, 72):
            disc(d, x, 88, 4, 0)
    elif name == 'urban_complex':  # high-rise blocks
        for x0, top, x1 in ((2, 42, 30), (35, 14, 65), (70, 28, 98)):
            rect(d, x0, top, x1, 96)
            wx = (x0 + 6, x1 - 13)
            for x in wx:
                for y in range(top + 8, 84, 14):
                    rect(d, x, y, x + 7, y + 7, 0)
        line(d, [(50, 14), (50, 1)], 5)
        rect(d, 0, 92, 100, 99)
    elif name == 'health_cluster':  # a heart with the line of a pulse
        disc(d, 28, 30, 27)
        disc(d, 72, 30, 27)
        poly(d, [(3, 40), (97, 40), (50, 97)])
        poly(d, [(28, 30), (72, 30), (50, 55)])
        line(d, [(-6, 49), (27, 49), (37, 30), (50, 70), (62, 38), (69, 49), (106, 49)], 8.5, 0)
    else:
        raise SystemExit(f'unknown glyph {name}')
    return img


def paint(mask, top, bottom, outline=None, glow=None):
    """A supersampled mask -> an RGBA picture of the final size: a vertical gradient (over the glyph), optionally
    a dark outline or a soft grey glow around it, as the vanilla icons have."""
    w, h = mask.width // SS, mask.height // SS
    a = np.array(mask).astype(float) / 255
    ys = np.where(a.max(axis=1) > 0.5)[0]
    y0, y1 = (ys[0], ys[-1]) if len(ys) else (0, mask.height - 1)
    t = np.clip((np.arange(mask.height) - y0) / max(1, y1 - y0), 0, 1)[:, None]
    rgb = np.array(top, float)[None, None, :] * (1 - t[:, :, None]) + np.array(bottom, float)[None, None, :] * t[:, :, None]
    rgb = np.broadcast_to(rgb, (mask.height, mask.width, 3))
    body = Image.fromarray(np.dstack([rgb, a * 255]).round().astype('uint8'), 'RGBA').resize((w, h), Image.LANCZOS)
    out = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    small = mask.resize((w, h), Image.LANCZOS)
    if glow:
        halo = small.filter(ImageFilter.MaxFilter(3)).filter(ImageFilter.GaussianBlur(glow[1]))
        layer = Image.new('RGBA', (w, h), glow[0] + (0,))
        layer.putalpha(halo.point(lambda v: min(255, v * 14 // 10)))
        out = Image.alpha_composite(out, layer)
    if outline:
        edge = small.filter(ImageFilter.MaxFilter(3))
        layer = Image.new('RGBA', (w, h), outline + (0,))
        layer.putalpha(edge)
        out = Image.alpha_composite(out, layer)
    return Image.alpha_composite(out, body)


def background_of(frames):
    """The empty plate of a family of icons: pixel by pixel the median of the frames that have no glyph there
    (a glyph is bright or coloured, the plate dark)."""
    stack = np.stack([np.array(f.convert('RGBA')).astype(float) for f in frames])
    rgb = stack[..., :3]
    plain = (rgb.max(-1) < 70) & (rgb.max(-1) - rgb.min(-1) < 14)
    masked = np.where(plain[..., None], stack, np.nan)
    with np.errstate(all='ignore'):
        import warnings
        with warnings.catch_warnings():
            warnings.simplefilter('ignore', RuntimeWarning)
            med = np.nanmedian(masked, axis=0)
    whole = np.median(stack, axis=0)
    med = np.where(np.isnan(med), whole, med)
    # the border and the transparency of the plate: as in most frames
    med[..., 3] = whole[..., 3]
    edge = np.zeros(med.shape[:2], bool)
    edge[:6, :] = edge[-6:, :] = edge[:, :6] = edge[:, -6:] = True
    med[edge] = whole[edge]
    return Image.fromarray(med.round().astype('uint8'), 'RGBA')


def building_strip(game):
    """The vanilla strip of building icons with our five frames appended (frames 32-36)."""
    strip = Image.open(os.path.join(game, 'gfx', 'interface', 'buildings', 'building_icon_strip.dds')).convert('RGBA')
    if strip.size != (STRIP_FRAMES * ICON, ICON):
        raise SystemExit(f'building_icon_strip.dds is {strip.size}, expected {STRIP_FRAMES} frames of {ICON} px - '
                         f'vanilla changed: check the frame numbers of PUSSR_science_buildings.txt')
    plate = background_of([strip.crop((i * ICON, 0, (i + 1) * ICON, ICON)) for i in range(STRIP_FRAMES)])
    out = Image.new('RGBA', ((STRIP_FRAMES + len(SCIENCE_FRAMES)) * ICON, ICON), (0, 0, 0, 0))
    out.paste(strip, (0, 0))
    for n, name in enumerate(SCIENCE_FRAMES):
        frame = plate.copy()
        icon = paint(glyph(name, ICON, ICON, (7, 7, 39, 39)), ORANGE_TOP, ORANGE_BOTTOM, outline=INK)
        frame.alpha_composite(icon)
        out.paste(frame, ((STRIP_FRAMES + n) * ICON, 0))
    save_dds(out, os.path.join(MOD, 'gfx', 'interface', 'buildings', 'PUSSR_building_icon_strip.dds'))
    return out


def specialization_icons(game):
    """The area itself: the large icon, the three frames of the facility on the map, the tag of technology cards."""
    src = os.path.join(game, 'gfx', 'interface', 'special_project')
    dst = os.path.join(MOD, 'gfx', 'interface', 'special_project')
    areas = ('nuclear', 'air', 'land', 'naval')
    load = lambda n: Image.open(os.path.join(src, n + '.dds')).convert('RGBA')  # noqa: E731

    big = load('specialization_nuclear')
    w, h = big.size
    icon = paint(glyph('facility', w, h, (w * .2, h * .2, w * .8, h * .8)), ORANGE_TOP, ORANGE_BOTTOM,
                 glow=((120, 120, 120), 1.6))
    save_dds(icon, os.path.join(dst, 'PUSSR_specialization_socioeconomic.dds'))

    pins = [load('mapicon_facility_specialization_' + a) for a in areas]
    pw, ph = pins[0].width // 3, pins[0].height
    out = Image.new('RGBA', pins[0].size, (0, 0, 0, 0))
    for f, colours in enumerate(((ORANGE_TOP, ORANGE_BOTTOM), ((255, 255, 255), (214, 214, 214)),
                                 (ORANGE_TOP, ORANGE_BOTTOM))):
        frames = [p.crop((f * pw, 0, (f + 1) * pw, ph)) for p in pins]
        stack = np.stack([np.array(x).astype(float) for x in frames])
        # the pin without a glyph: the darkest of the four inside the disc, the median outside it
        med = np.median(stack, axis=0)
        yy, xx = np.mgrid[0:ph, 0:pw]
        inside = (xx - (pw / 2 - .5)) ** 2 + (yy - 12.5) ** 2 < 9.2 ** 2
        dark = stack[stack[..., :3].sum(-1).argmin(axis=0), yy, xx]
        med[inside] = dark[inside]
        plate = Image.fromarray(med.round().astype('uint8'), 'RGBA')
        plate.alpha_composite(paint(glyph('facility', pw, ph, (7.5, 5.5, 22.5, 19.5)), *colours))
        out.paste(plate, (f * pw, 0))
    save_dds(out, os.path.join(dst, 'PUSSR_mapicon_facility_socioeconomic.dds'))

    tag = load('technology_specialization_nuclear')
    w, h = tag.size
    save_dds(paint(glyph('facility', w, h, (2, 2, w - 2, h - 2)), TAG_TOP, TAG_BOTTOM, outline=(10, 22, 22)),
             os.path.join(dst, 'PUSSR_technology_socioeconomic.dds'))


# ---- pictures of the projects: white drawings of the size of the vanilla ones
PICTURE = (161, 98)


class Sheet:
    def __init__(self):
        self.img, self.d = _canvas(*PICTURE)

    def _p(self, pts):
        return [(x * SS, y * SS) for x, y in pts]

    def line(self, *pts, w=1.0, fill=255):
        self.d.line(self._p(pts), fill=fill, width=max(1, round(w * SS)), joint='curve')

    def box(self, x0, y0, x1, y1, w=1.0, r=0):
        self.d.rounded_rectangle([x0 * SS, y0 * SS, x1 * SS, y1 * SS], radius=r * SS, outline=255,
                                 width=max(1, round(w * SS)))

    def block(self, x0, y0, x1, y1, fill=255):
        self.d.rectangle([x0 * SS, y0 * SS, x1 * SS, y1 * SS], fill=fill)

    def circle(self, cx, cy, r, w=1.0, fill=None):
        self.d.ellipse([(cx - r) * SS, (cy - r) * SS, (cx + r) * SS, (cy + r) * SS],
                       outline=None if fill is not None else 255, fill=fill, width=max(1, round(w * SS)))

    def poly(self, *pts, w=1.0):
        self.line(*(pts + (pts[0],)), w=w)

    def grid(self, x0, y0, x1, y1, nx, ny, w=.6, gap=.35):
        """nx x ny small windows inside a box."""
        sx, sy = (x1 - x0) / nx, (y1 - y0) / ny
        for i in range(nx):
            for j in range(ny):
                self.box(x0 + i * sx + sx * gap / 2, y0 + j * sy + sy * gap / 2,
                         x0 + (i + 1) * sx - sx * gap / 2, y0 + (j + 1) * sy - sy * gap / 2, w=w)

    def picture(self):
        a = self.img.resize(PICTURE, Image.LANCZOS).point(lambda v: v * 232 // 255)
        out = Image.new('RGBA', PICTURE, (232, 232, 232, 0))
        out.putalpha(a)
        return out


def draw_steam(s):
    """Supercritical steam: boiler with its tubes, steam line, turbine, generator."""
    s.line((6, 90), (155, 90))
    s.box(10, 18, 46, 86, r=3)
    s.circle(28, 28, 8)
    s.line((16, 44), (40, 44), (40, 50), (16, 50), (16, 56), (40, 56), (40, 62), (16, 62), (16, 68), (40, 68), w=.7)
    for x in (15, 23, 31):
        s.line((x, 84), (x + 3, 76), (x + 5, 80), (x + 8, 73), (x + 11, 84), w=.7)
    s.box(17, 6, 24, 18)
    s.line((28, 20), (28, 12), (58, 12), (58, 40), (66, 40), w=1.3)
    s.poly((66, 38), (104, 24), (104, 76), (66, 62))
    for k, x in enumerate(range(72, 103, 6)):
        half = 14 + k * 4.2
        s.line((x, 50 - half), (x, 50 + half), w=.7)
    s.line((60, 50), (112, 50), w=1.3)
    s.box(112, 34, 146, 66, r=5)
    for x in range(117, 143, 5):
        s.line((x, 37), (x, 63), w=.6)
    s.line((146, 50), (153, 50), (153, 30), w=.9)
    s.line((149, 30), (157, 30))
    s.line((151, 26), (155, 26))
    for x in (74, 96, 119, 139):
        s.line((x, 72 if x < 110 else 66), (x, 90), w=.7)
    s.line((46, 80), (58, 80), (58, 62), (66, 58), w=.7)


def draw_ntk_park(s):
    """The park of scientific and technical cooperation: a main building, a workshop, a laboratory, trees."""
    s.line((4, 88), (157, 88))
    s.poly((60, 36), (82, 22), (104, 36))
    s.box(60, 36, 104, 41)
    for x in range(63, 103, 8):
        s.box(x, 41, x + 4, 82, w=.7)
    s.box(58, 82, 106, 88)
    s.circle(82, 31, 3, w=.7)
    # workshop with a saw-tooth roof
    s.line((20, 88), (20, 56), (30, 46), (30, 56), (40, 46), (40, 56), (50, 46), (50, 88))
    s.grid(23, 62, 47, 78, 4, 2)
    # laboratory with a dome
    s.box(112, 54, 140, 88)
    s.d.arc([115 * SS, 42 * SS, 137 * SS, 66 * SS], 180, 360, fill=255, width=SS)
    s.line((126, 43), (133, 35), w=.8)
    s.grid(115, 60, 137, 80, 3, 2)
    for x, y, r in ((10, 70, 6), (149, 68, 7), (55, 76, 3.5), (108, 76, 3.5)):
        s.circle(x, y, r, w=.8)
        s.line((x, y + r), (x, 88), w=.8)
    s.line((70, 94), (82, 89), (94, 94), w=.7)
    s.line((20, 16), (34, 16), w=.5)
    s.circle(41, 16, 6, w=.7)
    s.circle(41, 16, 2, w=.7)
    s.line((48, 16), (60, 16), (70, 24), w=.5)


def draw_programming(s):
    """Scientific programming: a punched card and a flow chart."""
    s.poly((8, 30), (18, 20), (86, 20), (86, 78), (8, 78))
    for i in range(14):
        s.line((16 + i * 5, 24), (19 + i * 5, 24), w=.5)
    holes = {(0, 1), (1, 4), (2, 0), (2, 5), (3, 2), (4, 3), (5, 1), (6, 6), (7, 0), (7, 4), (8, 2), (9, 5),
             (10, 3), (11, 1), (11, 6), (12, 4), (13, 2)}
    for i in range(14):
        for j in range(7):
            x, y = 13 + i * 5.1, 30 + j * 6.6
            if (i, j) in holes:
                s.block(x, y, x + 2.6, y + 4.2)
            else:
                s.line((x + 1.3, y + 1.4), (x + 1.3, y + 2.8), w=.5)
    s.box(106, 8, 140, 22, r=6)
    s.line((123, 22), (123, 30))
    s.box(104, 30, 142, 42)
    s.line((123, 42), (123, 50))
    s.poly((123, 50), (141, 62), (123, 74), (105, 62))
    s.line((123, 74), (123, 80))
    s.box(106, 80, 140, 93, r=6)
    s.line((141, 62), (152, 62), (152, 36), (142, 36))
    s.line((145, 33), (142, 36), (145, 39), w=.8)
    for y in (13, 17, 35, 38, 61, 85, 88):
        s.line((115, y), (131, y), w=.5)
    s.line((86, 49), (96, 49), (96, 15), (106, 15), w=.7)


def draw_computing(s):
    """The computing centre: cabinets with tape reels and the operator's console."""
    s.line((4, 92), (157, 92))
    for x in (10, 42, 106, 138):
        s.box(x, 12, x + 24 if x < 130 else x + 17, 92, r=1.5)
    for x in (22, 54):
        for y in (26, 46):
            s.circle(x, y, 8)
            s.circle(x, y, 2.2, w=.8)
            s.line((x, y - 7), (x, y - 3), w=.6)
            s.line((x - 6, y + 4), (x - 3, y + 2), w=.6)
            s.line((x + 6, y + 4), (x + 3, y + 2), w=.6)
        s.grid(x - 9, 62, x + 9, 86, 3, 5)
    s.grid(109, 18, 127, 56, 4, 7)
    for y in range(64, 86, 5):
        s.line((110, y), (126, y), w=.7)
    for y in range(20, 84, 8):
        s.circle(147, y, 1.7, w=.7)
    # console
    s.poly((70, 66), (102, 66), (104, 74), (68, 74))
    s.line((72, 74), (72, 92))
    s.line((100, 74), (100, 92))
    s.box(76, 48, 96, 66, r=2)
    s.d.line(s._p([(79, 57), (82, 53), (85, 61), (88, 55), (93, 57)]), fill=255, width=round(.7 * SS))
    for x in range(74, 101, 5):
        s.line((x, 70), (x + 2.5, 70), w=.8)
    s.line((34, 12), (34, 5), (118, 5), (118, 12), w=.6)
    s.line((86, 5), (86, 48), w=.6)


def draw_urban(s):
    """The urban infrastructure complex: high-rise blocks, a crane, a raised railway."""
    s.line((4, 92), (157, 92))
    for x0, y0, x1, nx, ny in ((12, 46, 34, 3, 5), (38, 24, 60, 3, 8), (92, 34, 112, 3, 7), (116, 52, 140, 3, 4)):
        s.box(x0, y0, x1, 74)
        s.grid(x0 + 2, y0 + 3, x1 - 2, 72, nx, ny)
    s.box(66, 14, 86, 74)
    s.grid(68, 24, 84, 72, 3, 8)
    s.poly((68, 14), (76, 5), (84, 14))
    s.line((76, 5), (76, 1), w=.7)
    # raised railway with a train
    s.line((4, 76), (157, 76), w=1.3)
    for x in range(12, 156, 22):
        s.line((x, 76), (x - 4, 92), w=.7)
        s.line((x, 76), (x + 4, 92), w=.7)
    for x in (20, 41, 62):
        s.box(x, 79, x + 19, 87, r=2, w=.8)
        s.grid(x + 2, 80, x + 17, 84.5, 4, 1)
    # crane
    s.line((148, 76), (148, 10))
    s.line((153, 76), (153, 10), w=.8)
    for y in range(14, 74, 7):
        s.line((148, y), (153, y + 7), w=.5)
    s.line((153, 10), (104, 10))
    s.line((150, 3), (108, 10), w=.6)
    s.line((150, 3), (150, 10), w=.6)
    s.line((120, 10), (120, 26), w=.6)
    s.box(115, 26, 125, 31, w=.7)


def draw_health(s):
    """The health cluster: a hospital with two wings and the line of a pulse."""
    s.line((4, 72), (157, 72))
    s.box(60, 14, 100, 72)
    s.box(58, 9, 102, 14)
    s.circle(80, 27, 9)
    s.poly((78, 21), (82, 21), (82, 25), (86, 25), (86, 29), (82, 29), (82, 33), (78, 33), (78, 29), (74, 29),
           (74, 25), (78, 25), w=.8)
    s.grid(63, 40, 97, 58, 4, 2)
    s.box(73, 60, 87, 72)
    s.line((80, 60), (80, 72), w=.6)
    for x0, x1 in ((18, 60), (100, 142)):
        s.box(x0, 34, x1, 72)
        s.box(x0 - 2, 30, x1 + 2, 34, w=.8)
        s.grid(x0 + 3, 38, x1 - 3, 68, 5, 3)
    for x in (8, 152):
        s.circle(x, 58, 5.5, w=.8)
        s.line((x, 63.5), (x, 72), w=.8)
    s.line((4, 86), (46, 86), (52, 80), (58, 92), (66, 76), (73, 96), (79, 86), (100, 86), (105, 82), (110, 86),
           (157, 86), w=1.1)


PICTURES = {'supercritical_steam': draw_steam, 'ntk_park': draw_ntk_park, 'scientific_programming': draw_programming,
            'computing_centre': draw_computing, 'urban_complex': draw_urban, 'health_cluster': draw_health}


def project_pictures():
    out = {}
    for name, draw in PICTURES.items():
        sheet = Sheet()
        draw(sheet)
        out[name] = sheet.picture()
        save_dds(out[name], os.path.join(MOD, 'gfx', 'interface', 'special_project', 'project_icons',
                                         f'PUSSR_sp_{name}.dds'))
    return out


def science_icons(game):
    building_strip(game)
    specialization_icons(game)
    project_pictures()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--game', default=DEFAULT_GAME)
    game = ap.parse_args().game

    speaker_icon(game)
    science_icons(game)

    for state in ('deselected', 'selected'):
        strip = Image.open(os.path.join(game, 'gfx', 'interface', 'mapmode', f'mapmode_buttons_{state}_small.dds'))
        icon = strip.convert('RGBA').crop((FRAME * W, 0, FRAME * W + W, H))
        save_dds(icon, os.path.join(MOD, 'gfx', 'interface', 'mapmode', f'PUSSR_mapmode_{state}_small.dds'))

    out = os.path.join(MOD, 'gfx', 'interface')
    btn = Image.open(os.path.join(game, 'gfx', 'interface', 'button_123x34.dds')).convert('RGBA')
    half = KEY_W // 2
    key = Image.new('RGBA', (KEY_W, btn.height), (0, 0, 0, 0))
    key.paste(btn.crop((0, 0, half, btn.height)), (0, 0))
    key.paste(btn.crop((btn.width - (KEY_W - half), 0, btn.width, btn.height)), (half, 0))
    save_dds(key, os.path.join(out, 'PUSSR_key.dds'))

    for name, edge in (('PUSSR_field', (96, 92, 80, 255)), ('PUSSR_field_active', GOLD)):
        box = Image.new('RGBA', FIELD, (0, 0, 0, 0))
        d = ImageDraw.Draw(box)
        d.rectangle((0, 0, FIELD[0] - 1, FIELD[1] - 1), fill=(18, 20, 18, 235), outline=edge)
        if edge == GOLD:
            d.rectangle((1, 1, FIELD[0] - 2, FIELD[1] - 2), outline=edge)
        save_dds(box, os.path.join(out, name + '.dds'))

    frame = Image.new('RGBA', (LOOK[0] + 12, LOOK[1] + 12), (0, 0, 0, 0))
    d = ImageDraw.Draw(frame)
    for i in range(4):
        d.rectangle((i, i, frame.width - 1 - i, frame.height - 1 - i), outline=GOLD)
    save_dds(frame, os.path.join(out, 'PUSSR_look_frame.dds'))
    print('map mode icons, identity window pieces and science icons written')


if __name__ == '__main__':
    main()
