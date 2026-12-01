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

Every picture with the hero (portraits, advisor cards, focus icon, map icons) is made by make_portraits.py.
"""
import argparse
import os
import sys

from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__))
MOD = os.path.dirname(HERE)
sys.path.insert(0, HERE)
from make_portraits import DEFAULT_GAME, save_dds  # noqa: E402

FRAME, W, H = 10, 20, 18
KEY_W = 38
FIELD = (230, 30)
LOOK = (156, 210)
GOLD = (232, 190, 96, 255)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--game', default=DEFAULT_GAME)
    game = ap.parse_args().game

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
