"""Build interface textures from vanilla and approved project artwork.

    python -I -X utf8 _dev/make_icons.py [--game "<path to Hearts of Iron IV>"]

1. Map mode button: the vanilla strips gfx/interface/mapmode/mapmode_buttons_(de)selected_small.dds hold
   18 frames of 20x18 px; frame 10 is a star.
   -> gfx/interface/mapmode/PUSSR_mapmode_(de)selected_small.dds
2. Pieces of the "look" and "alias" windows of the hero (interface/PUSSR_identity.gui):
   -> gfx/interface/PUSSR_key.dds            a letter key: the two ends of the vanilla 123x34 button
   -> gfx/interface/PUSSR_field.dds          the box a name is typed into
   -> gfx/interface/PUSSR_field_active.dds   the same box with a gold edge (the field being typed into)
   -> gfx/interface/PUSSR_look_frame.dds     gold frame around the chosen portrait
3. Legacy speaker focus icon (speaker_icon)
   -> gfx/interface/goals/focus_PUSSR_denounce_personality_cult.dds

4. Science direction ("Socio-Economic Development"):
   -> gfx/interface/buildings/PUSSR_building_icon_strip.dds  the vanilla strip of building icons (31 frames
      of 46x46) with five frames of our buildings (32-36); interface/countrystateview.gfx points to it
      (build.py)
   -> gfx/interface/special_project/PUSSR_*_socioeconomic.dds  icons of the area: the large one, the facility
      on the map (3 frames) and the tag on technology cards; sizes and backgrounds as the vanilla ones
   -> gfx/interface/special_project/project_icons/PUSSR_sp_*.dds  pictures of the six projects, white
      drawings as the vanilla ones (161x98)

5. Social direction: the strips of the posters of the agitprop window with three frames for the campaigns of focus
   124 (IDs 27-29: the frame of a poster is the ID of its campaign):
   -> gfx/interface/propaganda/PUSSR_propaganda_strip.dds and PUSSR_propaganda_strip_aged_texture1..3.dds - the vanilla
      strips (26 frames of 160x205) and frames 27-29: the posters Boris approved (8 December 2026, G-109..111) in the
      paper box of a vanilla donor poster; the aged strips take the torn edges, the stains and the yellowing of the
      donor's aged frames (POSTERS); interface/PUSSR_social.gfx points to them, build.py shows them on our path

6. Photos of the events: the approved black-and-white pictures in the shape, tone and shadow of a vanilla report photo
   -> gfx/event_pictures/report_event_PUSSR_*.dds (210x176, EVENT_PHOTOS); interface/PUSSR_events.gfx points to them

Use --approved-only to export the approved scientist, focus icons, occupation law, national spirit, project
drawings and photos of the events.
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
from make_portraits import DEFAULT_GAME, crop_to_ratio, save_dds  # noqa: E402
from tools.project import find_file  # noqa: E402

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


# Approved artwork is stored with the design documents; only the game-sized DDS files ship.
APPROVED_ART = (
    ('Портрет учёного — Сергей Лебедев.png',
     'gfx/leaders/SOV/Portrait_PUSSR_sergey_lebedev.dds', (156, 210)),
    ('Фокус — Новый проект Конституции.png',
     'gfx/interface/goals/focus_PUSSR_new_constitution_draft.dds', (100, 88)),
    ('Фокус — Центральное развитие.png',
     'gfx/interface/goals/focus_PUSSR_central_development.dds', (100, 88)),
    ('Фокус — Южное развитие.png',
     'gfx/interface/goals/focus_PUSSR_southern_development.dds', (100, 88)),
    ('Фокус — Изучить британский опыт.png',
     'gfx/interface/goals/focus_PUSSR_study_british_experience.dds', (100, 88)),
    ('Фокус — Изучить американский опыт.png',
     'gfx/interface/goals/focus_PUSSR_study_american_experience.dds', (100, 88)),
    ('Фокус — Изучить германский опыт.png',
     'gfx/interface/goals/focus_PUSSR_study_german_experience.dds', (100, 88)),
    ('Фокус — Изучить японский опыт.png',
     'gfx/interface/goals/focus_PUSSR_study_japanese_experience.dds', (100, 88)),
    ('Фокус — Главк связи и снабжения.png',
     'gfx/interface/goals/focus_PUSSR_signals_supply_directorate.dds', (100, 88)),
    ('Фокус — Логистика Севера.png',
     'gfx/interface/goals/focus_PUSSR_northern_logistics.dds', (100, 88)),
    ('Фокус — Логистика Дальнего Востока.png',
     'gfx/interface/goals/focus_PUSSR_far_east_logistics.dds', (100, 88)),
    ('Фокус — Логистика Центральной Азии.png',
     'gfx/interface/goals/focus_PUSSR_central_asia_logistics.dds', (100, 88)),
    ('Блок решений — Коминтерн.png',
     'gfx/interface/decisions/PUSSR_decision_cat_picture_comintern.dds', (114, 101)),
    ('Эмблема КБ — ЦКБ-4.png',
     'gfx/interface/ideas/PUSSR_tskb4.dds', (64, 64), 0.85),  # 15% smaller than the cell (the author, 10 December)
    ('Гарнизон — Советская культурная интеграция.png',
     'gfx/interface/occupation/PUSSR_cultural_integration.dds', (30, 30)),
    ('Модификатор — План социалистического развития.png',
     'gfx/interface/ideas/PUSSR_development_plan.dds', (60, 68), 0.9),  # 10% smaller than the cell (the author, 9 December)
    ('Чертёж — Энергетика на сверхкритических параметрах пара.png',
     'gfx/interface/special_project/project_icons/PUSSR_sp_supercritical_steam.dds', (161, 98)),
    ('Чертёж — Парк научно-технической кооперации.png',
     'gfx/interface/special_project/project_icons/PUSSR_sp_ntk_park.dds', (161, 98)),
    ('Чертёж — Научное программирование.png',
     'gfx/interface/special_project/project_icons/PUSSR_sp_scientific_programming.dds', (161, 98)),
    ('Чертёж — Вычислительный центр.png',
     'gfx/interface/special_project/project_icons/PUSSR_sp_computing_centre.dds', (161, 98)),
    ('Чертёж — Комплекс городской инфраструктуры.png',
     'gfx/interface/special_project/project_icons/PUSSR_sp_urban_complex.dds', (161, 98)),
    ('Чертёж — Кластер здравоохранения.png',
     'gfx/interface/special_project/project_icons/PUSSR_sp_health_cluster.dds', (161, 98)),
    ('Портрет учёного — Николай Барыков.png',
     'gfx/leaders/SOV/Portrait_PUSSR_nikolay_barykov.dds', (156, 210)),
    ('Портрет учёного — Алексей Крылов.png',
     'gfx/leaders/SOV/Portrait_PUSSR_alexey_krylov.dds', (156, 210)),
    # square pictures in the cell of a vanilla spirit (60x68), at the size the author checked them
    ('Модификатор — Уроки войны (винтовки и Золотая Звезда).png',
     'gfx/interface/ideas/PUSSR_lessons_of_war.dds', (60, 68), (58, 58)),
    ('Модификатор — Экспансия на Тихом океане.png',
     'gfx/interface/ideas/PUSSR_pacific_expansion.dds', (60, 68), (58, 58)),
)


def comintern_category_icon(game):
    """The small icon in the corner of the block of decisions "Comintern" (the author, 9 December): the vanilla icon of
    the focus "Comintern" (goal_generic_support_communism, 94x77) fitted into the size of an icon of a category, 52x40."""
    with Image.open(os.path.join(game, 'gfx', 'interface', 'goals', 'goal_generic_support_communism.dds')) as src:
        icon = src.convert('RGBA')
    h = 40
    w = round(icon.width * h / icon.height)
    icon = icon.resize((w, h), Image.Resampling.LANCZOS)
    canvas = Image.new('RGBA', (52, 40), (0, 0, 0, 0))
    canvas.alpha_composite(icon, ((52 - w) // 2, 0))
    save_dds(canvas, os.path.join(MOD, 'gfx', 'interface', 'decisions', 'PUSSR_decision_category_comintern.dds'))


# The photos of the events (the author, 9 December, G-138..143): approved black-and-white pictures dressed as the vanilla
# report events - warm paper tone, a photo lying a little askew, a soft shadow. interface/PUSSR_events.gfx points to them.
EVENT_PHOTOS = (
    ('Событие — Выборы в Политбюро.png', 'report_event_PUSSR_politburo_elections.dds'),
    ('Событие — Конец эпохи Сталина (мирная передача власти).png', 'report_event_PUSSR_end_of_stalin_era.dds'),
    ('Событие — Советский Союз после Сталина (мирная передача власти).png', 'report_event_PUSSR_after_stalin.dds'),
    ('Событие — Вторая гражданская война.png', 'report_event_PUSSR_second_civil_war.dds'),
    ('Событие — Одна страна, один народ.png', 'report_event_PUSSR_one_country.dds'),
    ('Событие — Десталинизация.png', 'report_event_PUSSR_destalinization.dds'),
    # G-144, 10 December: the frames of the portraits stand at the very top, so the excess is cut off the table below
    ('Событие — Паранойя Сталина (совещание).png', 'report_event_PUSSR_paranoia_meeting.dds', 0.0),
    # G-148..161, 10 December: the third five-year plan, the Comintern, Mongolia and Tuva, the army
    ('Событие — Третья пятилетка сорвана.png', 'report_event_PUSSR_five_year_plan_canceled.dds'),
    ('Событие — Коминтерн встречает советскую колонну.png', 'report_event_PUSSR_soviet_column.dds'),
    ('Событие — Коминтерн готовит бомбардировщики к вылету.png', 'report_event_PUSSR_bombers_ready.dds'),
    ('Событие — Рукопожатие в Большом Кремлёвском дворце.png', 'report_event_PUSSR_kremlin_handshake.dds'),
    ('Событие — Демонстрация на главном проспекте.png', 'report_event_PUSSR_avenue_demonstration.dds'),
    ('Событие — Совещание об отказе в размещении военных баз.png', 'report_event_PUSSR_bases_refused.dds'),
    ('Событие — Шествие с портретами на проспекте столицы.png', 'report_event_PUSSR_portraits_march.dds'),
    ('Событие — Монголия приняла предложение.png', 'report_event_PUSSR_mongolia_accepts.dds'),
    ('Событие — Вступление Танну-Тувы в СССР.png', 'report_event_PUSSR_tuva_accepts.dds'),
    ('Событие — Учения по германской методике.png', 'report_event_PUSSR_exercise_german.dds'),
    ('Событие — Учения по американской методике.png', 'report_event_PUSSR_exercise_american.dds'),
    ('Событие — Учения по британской методике.png', 'report_event_PUSSR_exercise_british.dds'),
    ('Событие — Учения по японской методике.png', 'report_event_PUSSR_exercise_japanese.dds'),
    ('Событие — Новая армейская доктрина.png', 'report_event_PUSSR_new_army_doctrine.dds'),
)
EVENT_DONOR = 'report_event_stalin_01.dds'  # the sample the author named: its shape, shadow, tone and stains
EVENT_SIZE = (210, 176)
EVENT_PRINT, EVENT_CENTRE, EVENT_TILT = (191, 150), (104.5, 86.75), 4.25  # the photo inside the donor; degrees to the left
LUMA = np.array((0.299, 0.587, 0.114))


def event_paper(donor):
    """From a vanilla report photo: its alpha (the shape and the shadow), the tone of every grey level and the
    colour of its stains (what differs from that tone, blurred so that nothing of its drawing is left)."""
    a = np.asarray(donor).astype(float)
    rgb, alpha = a[..., :3], a[..., 3]
    grey = np.clip((rgb @ LUMA).round(), 0, 255).astype(int)
    solid = alpha > 250
    count = np.bincount(grey[solid], minlength=256)
    have = count > 20
    levels = np.arange(256)
    tone = np.stack([np.interp(levels, levels[have],
                               np.bincount(grey[solid], weights=rgb[..., c][solid], minlength=256)[have] / count[have])
                     for c in range(3)], axis=1)
    weight = ndimage.gaussian_filter(solid.astype(float), 4)
    stains = np.stack([ndimage.gaussian_filter((rgb[..., c] - tone[grey, c]) * solid, 4) for c in range(3)], axis=2)
    return alpha, tone, stains / np.maximum(weight, 1e-3)[..., None]


def event_photo(source, paper, top_bias=0.5):
    """top_bias: the part of the excess height cut off the top (the rest is cut off the bottom)."""
    alpha, tone, stains = paper
    k = 4  # drawn four times larger, then reduced
    ratio = EVENT_PRINT[0] / EVENT_PRINT[1]
    photo = crop_to_ratio(source.convert('RGBA'), ratio, top_bias=top_bias)
    photo = photo.resize((EVENT_PRINT[0] * k, EVENT_PRINT[1] * k), Image.Resampling.LANCZOS)
    photo = photo.rotate(EVENT_TILT, resample=Image.Resampling.BICUBIC, expand=True)
    table = Image.new('RGBA', (EVENT_SIZE[0] * k, EVENT_SIZE[1] * k), (0, 0, 0, 255))  # black: the shadow
    table.alpha_composite(photo, (round(EVENT_CENTRE[0] * k - photo.width / 2), round(EVENT_CENTRE[1] * k - photo.height / 2)))
    small = table.resize(EVENT_SIZE, Image.Resampling.LANCZOS).filter(ImageFilter.UnsharpMask(0.6, 60, 2))
    grey = np.clip((np.asarray(small)[..., :3] @ LUMA).round(), 0, 255).astype(int)
    rgb = tone[grey] + stains * np.clip(grey / 128, 0, 1)[..., None]
    rgb *= np.clip((alpha - 160) / 90, 0, 1)[..., None]  # the edge goes into the shadow, as in vanilla
    return Image.fromarray(np.dstack([np.clip(rgb, 0, 255), alpha]).round().astype('uint8'), 'RGBA')


def event_photos(game):
    with Image.open(os.path.join(game, 'gfx', 'event_pictures', EVENT_DONOR)) as src:
        donor = src.convert('RGBA')
    if donor.size != EVENT_SIZE:
        raise SystemExit(f'{EVENT_DONOR} is {donor.size}, expected {EVENT_SIZE} - vanilla changed?')
    paper = event_paper(donor)
    for filename, texture, *top_bias in EVENT_PHOTOS:
        with Image.open(find_file(filename)) as source:
            save_dds(event_photo(source, paper, *top_bias), os.path.join(MOD, 'gfx', 'event_pictures', texture))


def approved_art():
    pictures = []
    for filename, texture, size, *scale in APPROVED_ART:
        # an optional fourth value: the picture is that part of the cell (a number) or that many points of it (a pair),
        # centred on a transparent canvas
        k = scale[0] if scale else 1.0
        inner = k if isinstance(k, tuple) else (round(size[0] * k), round(size[1] * k))
        with Image.open(find_file(filename)) as source:
            picture = source.convert('RGBA').resize(inner, Image.Resampling.LANCZOS)
        if inner != tuple(size):
            canvas = Image.new('RGBA', size, (0, 0, 0, 0))
            canvas.paste(picture, ((size[0] - inner[0]) // 2, (size[1] - inner[1]) // 2))
            picture = canvas
        pictures.append((picture, os.path.join(MOD, texture)))
    for picture, destination in pictures:
        save_dds(picture, destination)
    achievement_icons()


# The indicator of achievements on the screen of the setup of a game (interface/frontendgamesetupview: the sprite
# GFX_enabled_achievement_icons, a strip of four frames of 84x86 - the cup with a tick, "!", a cross, tools). The
# author's star (G-165, 11 December) stands in all four: the file takes the place of the vanilla one by its path.
# It is as large as the vanilla cup with its wreath (about 60 points) and stands where the cup stands.
ACHIEVEMENT_STAR = 'Индикатор достижений — Золотая звезда на серебре.png'
ACHIEVEMENT_FRAMES, ACHIEVEMENT_CELL = 4, (84, 86)
ACHIEVEMENT_SIZE, ACHIEVEMENT_CENTRE = 62, (42, 46)  # the picture has a thin transparent edge: the disc is 60 points


def achievement_icons():
    with Image.open(find_file(ACHIEVEMENT_STAR)) as source:
        star = source.convert('RGBA').resize((ACHIEVEMENT_SIZE, ACHIEVEMENT_SIZE), Image.Resampling.LANCZOS)
    w, h = ACHIEVEMENT_CELL
    strip = Image.new('RGBA', (w * ACHIEVEMENT_FRAMES, h), (0, 0, 0, 0))
    for f in range(ACHIEVEMENT_FRAMES):
        strip.paste(star, (f * w + ACHIEVEMENT_CENTRE[0] - ACHIEVEMENT_SIZE // 2,
                           ACHIEVEMENT_CENTRE[1] - ACHIEVEMENT_SIZE // 2))
    save_dds(strip, os.path.join(MOD, 'gfx', 'interface', 'enabled_achievement_icons.dds'))


BAND_TOP, BAND_PITCH, BAND_ROWS = 46, 36, 4  # the vanilla picture sp_top_bg: header, four coloured bands, the rest
ROW = 37  # the height of a row of the list of the areas
GAP = 8  # the bottom window of the roster stands 8 points under the list


def _recolor(band, hue, sat_mul, val_mul=1.0):
    """A band of another colour: the hue of the coloured pixels is turned, the grey frame stays."""
    hsv = Image.fromarray(band[..., :3].astype('uint8'), 'RGB').convert('HSV')
    h, s, v = (np.array(c).astype(float) for c in hsv.split())
    coloured = s > 40
    h = np.where(coloured, hue / 360 * 255, h)
    s = np.where(coloured, np.clip(s * sat_mul, 0, 255), s)
    v = np.where(coloured, np.clip(v * val_mul, 0, 255), v)
    rgb = Image.merge('HSV', [Image.fromarray(x.round().astype('uint8')) for x in (h, s, v)]).convert('RGB')
    return np.dstack([np.array(rgb), band[..., 3]])


def roster_background(game):
    """The background of the list of the areas of experimental facilities. The vanilla one is a single picture with
    four coloured bands (physics yellow, naval blue, air red, land green) that does not scroll with the list; ours
    has five areas, ours first, so the picture gets a light blue band on top (the colour of our area), every band
    is as high as a row of the list (37, vanilla 36) and one more band, orange, is for the common row of the
    technology parks under the list."""
    src = np.array(Image.open(os.path.join(game, 'gfx', 'interface', 'special_project', 'sp_top_bg.dds'))
                   .convert('RGBA')).astype(int)
    if src.shape[:2] != (256, 525):
        raise SystemExit(f'sp_top_bg.dds is {src.shape[1]}x{src.shape[0]}, expected 525x256 - vanilla changed?')
    head = src[:BAND_TOP]
    bands = [src[BAND_TOP + BAND_PITCH * k: BAND_TOP + BAND_PITCH * (k + 1)] for k in range(BAND_ROWS)]
    tail = src[BAND_TOP + BAND_PITCH * BAND_ROWS:]

    def tall(band):  # 36 -> 37 rows: the middle row twice
        return np.concatenate([band[:BAND_PITCH // 2], band[BAND_PITCH // 2: BAND_PITCH // 2 + 1], band[BAND_PITCH // 2:]])

    yellow, blue, red, green = (tall(b) for b in bands)
    light_blue = _recolor(yellow, 197, 1.0, 1.2)
    orange = _recolor(yellow, 28, 1.55)
    # the row of the parks has no area icon column: the orange band runs the whole length, the dark slanted
    # start of the vanilla band is covered by the coloured part of the same band
    tile = orange[:, 260:320]
    for x in range(25, 260):
        orange[:, x] = tile[:, (x - 25) % tile.shape[1]]
    filler = np.repeat(src[200:201], GAP, axis=0)  # a plain dark row of the lower part, frame included
    out = np.concatenate([head, light_blue, yellow, blue, red, green, filler, orange, tail]).astype('uint8')
    path = os.path.join(MOD, 'gfx', 'interface', 'special_project', 'PUSSR_sp_top_bg.dds')
    save_dds(Image.fromarray(out, 'RGBA'), path)
    return out.shape


POSTER = (160, 205)  # a frame of the vanilla strips of posters (interface/propaganda.gfx: 26 frames)
POSTER_FRAMES = 26
# frames 27-29 (the campaigns of focus 124): copies of vanilla frames till our own posters are approved
# frame (= the ID of the campaign) -> the approved poster, the vanilla poster whose paper and aging it takes
POSTERS = (
    (27, 'Плакат — Политбюро отвечает на запросы в регионах.png', 26),  # donor "You will live happily"
    (28, 'Плакат — Политбюро делает смотр в войсках.png', 13),  # donor "Heroes, forward"
    (29, 'Плакат — Политбюро налаживает работу министерств.png', 24),  # donor "Rebuild to glory"
)
POSTER_STRIPS = (('SOV_propaganda_strip.dds', 'PUSSR_propaganda_strip.dds'),
                 ('SOV_propaganda_strip_aged_texture1.dds', 'PUSSR_propaganda_strip_aged_texture1.dds'),
                 ('SOV_propaganda_strip_aged_texture2.dds', 'PUSSR_propaganda_strip_aged_texture2.dds'),
                 ('SOV_propaganda_strip_aged_texture3.dds', 'PUSSR_propaganda_strip_aged_texture3.dds'))
AGE_BLUR, AGE_FLOOR = 2.5, 0.18  # the stains are the donor's darkening blurred; fainter traces of its drawing go


def _shift(a, dx, dy):
    return np.roll(np.roll(a, dy, axis=0), dx, axis=1)


def _blur_lum(a):
    lum = Image.fromarray(a[:, :, :3].mean(axis=2).astype('uint8'))
    return np.asarray(lum.filter(ImageFilter.GaussianBlur(AGE_BLUR))).astype(float)


def poster_states(picture, new, aged_frames):
    """The approved poster in the paper box of the donor's new frame, then in each aged state of the donor."""
    a0 = new[:, :, 3]
    ys, xs = np.where(a0 > 128)
    box = (xs.min(), ys.min(), xs.max() + 1, ys.max() + 1)
    pic = np.zeros_like(new)
    fit = picture.resize((box[2] - box[0], box[3] - box[1]), Image.Resampling.LANCZOS)
    pic[box[1]:box[3], box[0]:box[2]] = np.asarray(fit).astype(float)
    first = pic.copy()
    first[:, :, 3] = np.minimum(a0, pic[:, :, 3])
    states = [first]
    lum_new = new[:, :, :3].mean(axis=2)
    for aged in aged_frames:
        best = None  # the aged frames of vanilla are drawn by hand and may stand a point or two aside
        for dy in range(-4, 5):
            for dx in range(-4, 5):
                e = np.abs(lum_new[12:192, 18:142] - _shift(aged[:, :, :3].mean(axis=2), -dx, -dy)[12:192, 18:142]).mean()
                if best is None or e < best[0]:
                    best = (e, dx, dy)
        dx, dy = best[1], best[2]
        al = _shift(aged, -dx, -dy)
        dark = np.clip(1 - (_blur_lum(al) + 6) / (_blur_lum(new) + 6), 0, 0.85)
        dark = np.clip((dark - AGE_FLOOR) / (1 - AGE_FLOOR), 0, 0.85)
        inside = (a0 > 128) & (al[:, :, 3] > 128)
        tint = np.median((al[:, :, :3][inside] + 6) / (new[:, :, :3][inside] + 6), axis=0)
        tint = np.clip(tint / tint.mean(), 0.9, 1.1)
        rgb = pic[:, :, :3] * (1 - dark)[:, :, None] * tint
        rgb = np.where((a0 < 128)[:, :, None], al[:, :, :3], rgb)  # curled corners and torn paper outside the box
        out = np.zeros_like(pic)
        out[:, :, :3] = np.clip(rgb, 0, 255)
        out[:, :, 3] = al[:, :, 3]
        states.append(_shift(out, dx, dy))
    return [Image.fromarray(s.astype('uint8')) for s in states]


def propaganda_strips(game):
    """The four vanilla strips of posters (new and aged 1-3) with three frames appended (27-29)."""
    src = os.path.join(game, 'gfx', 'interface', 'propaganda', 'SOV')
    out = os.path.join(MOD, 'gfx', 'interface', 'propaganda')
    strips = []
    for vanilla, _ in POSTER_STRIPS:
        strip = Image.open(os.path.join(src, vanilla)).convert('RGBA')
        if strip.size != (POSTER_FRAMES * POSTER[0], POSTER[1]):
            raise SystemExit(f'{vanilla} is {strip.size}, expected {POSTER_FRAMES} frames of {POSTER} - vanilla changed: '
                             f'check the IDs of the campaigns in common/decisions/PUSSR_social_decisions.txt')
        strips.append(strip)
    if [f for f, _, _ in POSTERS] != list(range(POSTER_FRAMES + 1, POSTER_FRAMES + 1 + len(POSTERS))):
        raise SystemExit('POSTERS: the frames must follow the vanilla ones without a gap')
    news = [Image.new('RGBA', ((POSTER_FRAMES + len(POSTERS)) * POSTER[0], POSTER[1]), (0, 0, 0, 0)) for _ in strips]
    for new, strip in zip(news, strips):
        new.paste(strip, (0, 0))
    for frame, filename, donor in POSTERS:
        donor_frames = [np.asarray(s.crop(((donor - 1) * POSTER[0], 0, donor * POSTER[0], POSTER[1]))).astype(float)
                        for s in strips]
        with Image.open(find_file(filename)) as source:
            picture = source.convert('RGBA')
        for new, state in zip(news, poster_states(picture, donor_frames[0], donor_frames[1:])):
            new.paste(state, ((frame - 1) * POSTER[0], 0))
    for new, (_, ours) in zip(news, POSTER_STRIPS):
        save_dds(new, os.path.join(out, ours))


def science_icons(game):
    building_strip(game)
    specialization_icons(game)
    roster_background(game)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--game', default=DEFAULT_GAME)
    ap.add_argument('--approved-only', action='store_true', help='only export approved project artwork')
    args = ap.parse_args()
    approved_art()
    comintern_category_icon(args.game)
    event_photos(args.game)
    if args.approved_only:
        return
    game = args.game

    speaker_icon(game)
    science_icons(game)
    propaganda_strips(game)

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
