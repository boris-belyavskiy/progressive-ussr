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

Every picture with the hero (portraits, advisor cards, focus icon, map icons) is made by make_portraits.py.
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


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--game', default=DEFAULT_GAME)
    game = ap.parse_args().game

    speaker_icon(game)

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
    print('map mode icons and identity window pieces written')


if __name__ == '__main__':
    main()
