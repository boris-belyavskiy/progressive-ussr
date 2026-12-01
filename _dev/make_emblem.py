"""The emblem poster that was the thumbnail of the mod up to v0.7 (kept as the source of the emblem):
wheat wreath, rising sun, globe and red star around a torch of freedom and an open book.

    python -I -X utf8 make_emblem.py <out.png> [size]

Everything is drawn with Pillow (no source images); fonts: Bahnschrift, Segoe UI Symbol.
"""
import math
import sys

from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageFont

OUT = sys.argv[1]
S = int(sys.argv[2]) if len(sys.argv) > 2 else 1024
SS = 3 if S <= 1024 else 2  # supersampling
W = S * SS

RED = (178, 24, 28)
RED_DARK = (146, 14, 20)
RED_BRIGHT = (200, 34, 34)
CREAM = (240, 226, 196)
BLACK = (22, 17, 15)
GOLD = (218, 172, 72)
GOLD_LIGHT = (240, 206, 120)
GOLD_DARK = (120, 82, 26)
BLUE = (58, 96, 128)
BLUE_LIGHT = (150, 182, 198)
FLAME_OUT = (206, 52, 24)
FLAME_MID = (240, 150, 40)
FLAME_IN = (252, 224, 140)
PAGE = (250, 242, 222)
LW = max(2, int(W * 0.0028))  # outline width


def font(size, variation=None, name='bahnschrift.ttf'):
    f = ImageFont.truetype('C:/Windows/Fonts/' + name, size)
    if variation:
        try:
            f.set_variation_by_name(variation)
        except Exception:
            pass
    return f


def star(draw, cx, cy, r, fill, rot=-90):
    pts = []
    for i in range(10):
        a = math.radians(rot + i * 36)
        rr = r if i % 2 == 0 else r * 0.382
        pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
    draw.polygon(pts, fill=fill)


def spaced(draw, xy, text, fnt, fill, spacing):
    widths = [draw.textlength(ch, font=fnt) for ch in text]
    total = sum(widths) + spacing * (len(text) - 1)
    x = xy[0] - total / 2
    for ch, w in zip(text, widths):
        draw.text((x, xy[1]), ch, font=fnt, fill=fill)
        x += w + spacing
    return total


def rot_ellipse(cx, cy, a, b, ang, n=28):
    """Polygon of an ellipse with half-axes a, b rotated by ang (radians)."""
    ca, sa = math.cos(ang), math.sin(ang)
    return [(cx + a * math.cos(t) * ca - b * math.sin(t) * sa, cy + a * math.cos(t) * sa + b * math.sin(t) * ca)
            for t in (2 * math.pi * i / n for i in range(n))]


def bezier(p0, p1, p2, p3, n=24):
    out = []
    for i in range(n + 1):
        t = i / n
        u = 1 - t
        out.append((u ** 3 * p0[0] + 3 * u * u * t * p1[0] + 3 * u * t * t * p2[0] + t ** 3 * p3[0],
                    u ** 3 * p0[1] + 3 * u * u * t * p1[1] + 3 * u * t * t * p2[1] + t ** 3 * p3[1]))
    return out


def poly(draw, pts, fill, outline=BLACK, width=None):
    draw.polygon(pts, fill=fill)
    if outline:
        draw.line(list(pts) + [pts[0]], fill=outline, width=width or LW, joint='curve')


# ================================================================= background
img = Image.new('RGB', (W, W), RED)
d = ImageDraw.Draw(img)
cx, cy = W // 2, int(W * 0.418)
n = 28
for i in range(0, n, 2):
    a0 = math.radians(i * 360 / n - 90 - 360 / n / 2)
    a1 = math.radians((i + 1) * 360 / n - 90 - 360 / n / 2)
    R = W * 1.6
    d.polygon([(cx, cy), (cx + R * math.cos(a0), cy + R * math.sin(a0)),
               (cx + R * math.cos(a1), cy + R * math.sin(a1))], fill=RED_DARK)
vig = Image.new('L', (W, W), 0)
ImageDraw.Draw(vig).ellipse((-W * 0.15, -W * 0.25, W * 1.15, W * 1.05), fill=255)
vig = vig.filter(ImageFilter.GaussianBlur(W * 0.12))
img = Image.composite(img, Image.new('RGB', (W, W), (96, 8, 14)), vig)
d = ImageDraw.Draw(img)

# ================================================================= medallion
r = int(W * 0.305)
ring = int(W * 0.016)
d.ellipse((cx - r - ring * 2, cy - r - ring * 2, cx + r + ring * 2, cy + r + ring * 2), fill=BLACK)
d.ellipse((cx - r - ring, cy - r - ring, cx + r + ring, cy + r + ring), fill=GOLD)
d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=CREAM, outline=BLACK, width=LW)

# the emblem is drawn on its own layer and clipped to the medallion
em = Image.new('RGBA', (W, W), (0, 0, 0, 0))
e = ImageDraw.Draw(em)

# --- rising sun with rays
sx, sy = cx, cy + 0.66 * r
for i in range(21):
    a = math.radians(-172 + i * (164 / 20))
    half = math.radians(1.5)
    L = 1.75 * r
    e.polygon([(sx, sy), (sx + L * math.cos(a - half), sy + L * math.sin(a - half)),
               (sx + L * math.cos(a + half), sy + L * math.sin(a + half))], fill=(236, 204, 138, 255))
e.ellipse((sx - 0.50 * r, sy - 0.50 * r, sx + 0.50 * r, sy + 0.50 * r), fill=GOLD_LIGHT, outline=GOLD_DARK, width=LW)

# --- globe
gx, gy, gr = cx, cy - 0.10 * r, 0.40 * r
e.ellipse((gx - gr, gy - gr, gx + gr, gy + gr), fill=BLUE, outline=BLACK, width=LW)
for k in (0.34, 0.68):  # meridians
    e.ellipse((gx - gr * k, gy - gr, gx + gr * k, gy + gr), outline=BLUE_LIGHT, width=max(1, LW // 2))
e.line((gx, gy - gr, gx, gy + gr), fill=BLUE_LIGHT, width=max(1, LW // 2))
for k in (-0.55, 0.0, 0.55):  # parallels
    hw = gr * math.sqrt(1 - k * k)
    e.line((gx - hw, gy + gr * k, gx + hw, gy + gr * k), fill=BLUE_LIGHT, width=max(1, LW // 2))
e.ellipse((gx - gr, gy - gr, gx + gr, gy + gr), outline=BLACK, width=LW)

# --- wheat wreath (two arcs of ears) with red ribbons
wr = 0.80 * r


def wreath(side):
    # side = -1 left, +1 right; angles in screen coordinates (90 = bottom, 270 = top)
    angs = [104 + i * 6.4 for i in range(24)]
    for th in angs:
        t = math.radians(th if side < 0 else 180 - th)
        px, py = cx + wr * math.cos(t), cy + wr * math.sin(t)
        tang = t + (math.pi / 2 if side < 0 else -math.pi / 2)  # direction of growth (towards the top)
        for off, tilt in ((-0.075 * r, -0.55), (0.075 * r, 0.55)):
            ox, oy = px + off * math.cos(t), py + off * math.sin(t)
            ang = tang + tilt * (1 if side < 0 else -1)
            poly(e, rot_ellipse(ox, oy, 0.085 * r, 0.036 * r, ang), GOLD, GOLD_DARK, max(1, LW * 2 // 3))
        poly(e, rot_ellipse(px, py, 0.075 * r, 0.030 * r, tang), GOLD_LIGHT, GOLD_DARK, max(1, LW * 2 // 3))
    for th in (118, 143, 168, 193, 218, 243):  # ribbon bands
        t = math.radians(th if side < 0 else 180 - th)
        px, py = cx + wr * math.cos(t), cy + wr * math.sin(t)
        rx, ry = math.cos(t), math.sin(t)          # radial
        tx, ty = -math.sin(t), math.cos(t)         # tangential
        hl, hw = 0.128 * r, 0.030 * r
        skew = 0.045 * r * (1 if side < 0 else -1)
        pts = [(px - rx * hl - tx * hw + tx * skew, py - ry * hl - ty * hw + ty * skew),
               (px + rx * hl - tx * hw - tx * skew, py + ry * hl - ty * hw - ty * skew),
               (px + rx * hl + tx * hw - tx * skew, py + ry * hl + ty * hw - ty * skew),
               (px - rx * hl + tx * hw + tx * skew, py - ry * hl + ty * hw + ty * skew)]
        poly(e, pts, RED_BRIGHT, BLACK)


wreath(-1)
wreath(1)

# --- open book
by = cy + 0.60 * r          # spine, top of the pages
pw, ph, lift = 0.56 * r, 0.27 * r, 0.11 * r


def page(side, grow=0.0, drop=0.0):
    top = bezier((cx, by + drop), (cx + side * pw * 0.35, by - lift * 1.5 + drop),
                 (cx + side * pw * 0.75, by - lift * 1.2 + drop), (cx + side * (pw + grow), by - lift + drop))
    bot = bezier((cx + side * (pw + grow), by - lift + ph + drop), (cx + side * pw * 0.75, by - lift * 1.2 + ph + drop),
                 (cx + side * pw * 0.35, by - lift * 1.5 + ph + drop), (cx, by + ph + drop))
    return top + bot


for side in (-1, 1):  # cover, then the block of pages, then the top page
    poly(e, page(side, 0.045 * r, 0.050 * r), RED_DARK, BLACK)
    poly(e, page(side, 0.020 * r, 0.026 * r), (226, 212, 180), BLACK)
    poly(e, page(side), PAGE, BLACK)
e.line((cx, by, cx, by + ph + 0.05 * r), fill=BLACK, width=LW)
# right page: lines of text following the curve of the page
for i in range(5):
    f = 0.20 + i * 0.15
    ln = bezier((cx + 0.07 * r, by + ph * f - 0.012 * r), (cx + pw * 0.35, by - lift * 1.5 + ph * f),
                (cx + pw * 0.72, by - lift * 1.2 + ph * f), (cx + pw * 0.90, by - lift * 1.02 + ph * f), 16)
    e.line(ln, fill=(120, 104, 86), width=max(1, LW * 2 // 3))
# left page: hammer and sickle
hs = font(int(0.30 * r), name='seguisym.ttf')
glyph = chr(0x262D)
gb = e.textbbox((0, 0), glyph, font=hs)
e.text((cx - pw * 0.52 - (gb[0] + gb[2]) / 2, by - lift * 0.95 + ph * 0.52 - (gb[1] + gb[3]) / 2), glyph, font=hs, fill=RED)

# --- torch
t_bot, t_top = by + 0.02 * r, cy + 0.08 * r
poly(e, [(cx - 0.030 * r, t_bot), (cx + 0.030 * r, t_bot), (cx + 0.058 * r, t_top), (cx - 0.058 * r, t_top)], GOLD, BLACK)
for k in (0.30, 0.55, 0.80):  # rings on the handle
    yy = t_bot + (t_top - t_bot) * k
    hw = 0.030 * r + (0.058 - 0.030) * r * k
    e.line((cx - hw, yy, cx + hw, yy), fill=GOLD_DARK, width=LW)
c_bot, c_top = t_top, cy - 0.07 * r
poly(e, [(cx - 0.075 * r, c_bot), (cx + 0.075 * r, c_bot), (cx + 0.185 * r, c_top), (cx - 0.185 * r, c_top)], GOLD_LIGHT, BLACK)
poly(e, [(cx - 0.205 * r, c_top - 0.045 * r), (cx + 0.205 * r, c_top - 0.045 * r),
         (cx + 0.205 * r, c_top), (cx - 0.205 * r, c_top)], GOLD, BLACK)


def flame(scale, fill, outline=None):
    fy = c_top - 0.045 * r
    w, h = 0.215 * r * scale, 0.68 * r * scale
    left = bezier((cx, fy), (cx - w * 1.55, fy - h * 0.10), (cx - w * 1.05, fy - h * 0.60), (cx + w * 0.10, fy - h))
    right = bezier((cx + w * 0.10, fy - h), (cx + w * 0.05, fy - h * 0.70), (cx + w * 1.60, fy - h * 0.45), (cx, fy))
    poly(e, left + right, fill, outline)


flame(1.0, FLAME_OUT, BLACK)
flame(0.70, FLAME_MID)
flame(0.40, FLAME_IN)

# clip the emblem to the medallion and paste it
clip = Image.new('L', (W, W), 0)
ImageDraw.Draw(clip).ellipse((cx - r + LW, cy - r + LW, cx + r - LW, cy + r - LW), fill=255)
em.putalpha(ImageChops.multiply(em.getchannel('A'), clip))
img.paste(em, (0, 0), em)
d = ImageDraw.Draw(img)
d.ellipse((cx - r, cy - r, cx + r, cy + r), outline=BLACK, width=LW)

# --- red star on top of the medallion
sy0 = cy - r - ring * 0.2
star(d, cx, sy0, W * 0.058, BLACK)
star(d, cx, sy0, W * 0.047, GOLD)
star(d, cx, sy0, W * 0.033, RED)

# ================================================================= texts
band_top = int(W * 0.752)
d.rectangle((0, band_top, W, W), fill=BLACK)
d.rectangle((0, band_top, W, band_top + int(W * 0.012)), fill=CREAM)
d.rectangle((0, band_top + int(W * 0.012), W, band_top + int(W * 0.018)), fill=RED)

title = 'PROGRESSIVE USSR'
size = int(W * 0.2)
while True:
    ft = font(size, 'Bold Condensed')
    if d.textlength(title, font=ft) <= W * 0.90:
        break
    size -= 4
bbox = d.textbbox((0, 0), title, font=ft)
ty = band_top + int(W * 0.040) - bbox[1]
d.text(((W - (bbox[2] - bbox[0])) / 2 - bbox[0], ty), title, font=ft, fill=CREAM)
title_bottom = ty + bbox[3]

tag = 'KNOWLEDGE · FREEDOM · PEACE'
fg = font(int(W * 0.047), 'SemiBold Condensed')
tb = d.textbbox((0, 0), tag, font=fg)
tag_y = title_bottom + int(W * 0.022) - tb[1]
tw = spaced(d, (W / 2, tag_y), tag, fg, GOLD, int(W * 0.008))
ly = tag_y + (tb[1] + tb[3]) / 2
gap = int(W * 0.03)
d.rectangle((W * 0.05, ly - W * 0.002, W / 2 - tw / 2 - gap, ly + W * 0.002), fill=RED)
d.rectangle((W / 2 + tw / 2 + gap, ly - W * 0.002, W * 0.95, ly + W * 0.002), fill=RED)

top_text = 'USSR · 1936 · AN ALTERNATIVE PATH'
fs = font(int(W * 0.034), 'SemiBold Condensed')
sb = d.textbbox((0, 0), top_text, font=fs)
spaced(d, (W / 2, int(W * 0.024) - sb[1]), top_text, fs, CREAM, int(W * 0.006))

# ================================================================= finish
noise = Image.effect_noise((W // 2, W // 2), 22).resize((W, W), Image.BILINEAR).convert('L')
grain = Image.merge('RGB', (noise, noise, noise))
img = ImageChops.overlay(img, Image.blend(Image.new('RGB', (W, W), (128, 128, 128)), grain, 0.35))
d = ImageDraw.Draw(img)
m = int(W * 0.012)
d.rectangle((m, m, W - m, W - m), outline=CREAM, width=int(W * 0.003))

img = img.resize((S, S), Image.LANCZOS)
img.save(OUT, optimize=True)
print('saved', OUT, img.size)
