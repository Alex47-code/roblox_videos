# Scenes for N3 (Santa Skips Our House, snowy red/green, warm) and D2 (Everybody Went Except Me, sunny town, deadpan).
# Only original blocky characters, a generic folklore Santa, and generic backgrounds. No brand imagery.
import math, random
from PIL import Image, ImageDraw, ImageFilter
from gfx import *
from zscenes import BASE, SKIES, sky, big_text, overlay, digital, stars, moon, classroom
from scenes2 import card, popcorn
from scenes3 import frac, pop, sparkle, dog, cinema_bg, seats

SKIES.update({
    "xmas": ((8, 14, 40), (40, 60, 110)),
    "sunny": ((110, 190, 250), (220, 240, 255)),
})

def at(L, i, f):
    s, e = L[i]
    return s + (e - s) * f

# ============================================================ N3  SANTA SKIPS OUR HOUSE
NARR = dict(shirt=(40, 140, 90), pants=(60, 50, 80), hair=(120, 70, 40), hairstyle="pony")
LIL = dict(shirt=(220, 50, 60), pants=(250, 250, 250), hair=(200, 150, 70), hairstyle="pigtails")
SANTA = dict(shirt=(205, 30, 40), pants=(205, 30, 40), hair=(250, 250, 250), hairstyle="short")
DADN = dict(shirt=(40, 60, 120), pants=(50, 50, 60), hair=(70, 50, 35), hairstyle="short")
RED, GREEN, GOLD = (210, 40, 50), (40, 150, 80), (250, 210, 80)

def snow(img, t, n=90, seed=3, a=230, speed=1.0):
    d = ImageDraw.Draw(img)
    rnd = random.Random(seed)
    for _ in range(n):
        x0 = rnd.uniform(0, W); y0 = rnd.uniform(0, H); sp = rnd.uniform(60, 160) * speed; r = rnd.uniform(4, 10)
        y = (y0 + t * sp) % H; x = x0 + math.sin(t * 1.3 + y0) * 25
        d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 255, 255, a))

def snow_ground(img, base=BASE):
    d = ImageDraw.Draw(img)
    d.rectangle([0, base, W, H], fill=(235, 240, 250))
    for x in range(-40, W + 80, 120):
        d.ellipse([x, base - 30, x + 160, base + 40], fill=(245, 248, 255))

def snow_roof(img, x0, base, w, h):
    d = ImageDraw.Draw(img)
    top = base - h - w * 0.45
    d.polygon([(x0 + w / 2, top - 6), (x0 + w * 0.15, base - h - w * 0.45 * 0.7 + 10), (x0 + w * 0.85, base - h - w * 0.45 * 0.7 + 10)],
              fill=(250, 252, 255))

def fairy_lights(img, x0, base, w, h, t, seed=0):
    d = ImageDraw.Draw(img)
    cols = [RED, GREEN, GOLD, (80, 160, 255)]
    y = base - h + 8
    for i in range(int(w / 34)):
        x = x0 + 14 + i * 34
        on = (int(t * 3) + i + seed) % 3 != 0
        c = cols[(i + seed) % 4]
        if on:
            d.ellipse([x - 13, y - 13 + 6 * math.sin(i), x + 13, y + 13 + 6 * math.sin(i)], fill=c + (90,))
        d.ellipse([x - 7, y - 7 + 6 * math.sin(i), x + 7, y + 7 + 6 * math.sin(i)], fill=c if on else shade(c, 0.4))

def present(img, x, y, s=1.0, col=RED, rib=GOLD):
    d = ImageDraw.Draw(img)
    block(d, x - 50 * s, y - 90 * s, x + 50 * s, y, col, 4)
    d.rectangle([x - 9 * s, y - 90 * s, x + 9 * s, y], fill=rib)
    d.rectangle([x - 50 * s, y - 55 * s, x + 50 * s, y - 38 * s], fill=rib)
    d.ellipse([x - 34 * s, y - 118 * s, x - 2 * s, y - 88 * s], outline=rib, width=int(8 * s))
    d.ellipse([x + 2 * s, y - 118 * s, x + 34 * s, y - 88 * s], outline=rib, width=int(8 * s))

def santa(img, x, y, s=1.0, face="smile", arms="down", look=0.0, alpha=1.0):
    character(img, "npc1", x, y, s, colors=SANTA, face=face, arms=arms, look=look, alpha=alpha)
    u = 12.5 * s
    d = ImageDraw.Draw(img)
    hy = y - 17 * u - 6.6 * u  # top of head
    hx = x + look * 0.8 * u
    # beard
    d.polygon([(hx - 3.6 * u, hy + 4.0 * u), (hx + 3.6 * u, hy + 4.0 * u), (hx + 2.6 * u, hy + 8.8 * u), (hx, hy + 9.8 * u), (hx - 2.6 * u, hy + 8.8 * u)],
              fill=(250, 250, 250), outline=OUT)
    # hat
    d.polygon([(hx - 3.8 * u, hy + 0.6 * u), (hx + 3.8 * u, hy + 0.6 * u), (hx + 5.5 * u, hy - 4.5 * u)], fill=RED, outline=OUT)
    d.rectangle([hx - 4.0 * u, hy - 0.2 * u, hx + 4.0 * u, hy + 1.6 * u], fill=(250, 250, 250), outline=OUT)
    d.ellipse([hx + 4.6 * u, hy - 5.6 * u, hx + 6.8 * u, hy - 3.4 * u], fill=(250, 250, 250), outline=OUT)
    # belt
    by = y - 8.5 * u - 2.0 * u
    d.rectangle([x - 4.0 * u, by, x + 4.0 * u, by + 1.4 * u], fill=(30, 25, 25))
    d.rectangle([x - 1.0 * u, by - 0.2 * u, x + 1.0 * u, by + 1.6 * u], outline=GOLD, width=max(2, int(0.4 * u)))

def sleigh(img, x, y, s=1.0, trail_t=None):
    d = ImageDraw.Draw(img)
    if trail_t is not None:
        sparkle(img, x - 200 * s, y + 20 * s, trail_t, 16, GOLD, seed=7, r=150 * s)
    # reindeer (generic blocky deer)
    for k in range(2):
        rx = x + (170 + k * 120) * s; ry = y - 10 * s
        c = (150, 100, 60)
        block(d, rx - 50 * s, ry - 50 * s, rx + 40 * s, ry, c, 3)
        for lx in (-45, -15, 10, 30):
            d.rectangle([rx + lx * s, ry, rx + (lx + 9) * s, ry + 40 * s], fill=shade(c, 0.8))
        block(d, rx + 25 * s, ry - 95 * s, rx + 65 * s, ry - 45 * s, c, 3)
        d.line([rx + 35 * s, ry - 95 * s, rx + 25 * s, ry - 125 * s, rx + 10 * s, ry - 135 * s], fill=(90, 60, 30), width=int(6 * s))
        d.line([rx + 55 * s, ry - 95 * s, rx + 65 * s, ry - 125 * s, rx + 80 * s, ry - 135 * s], fill=(90, 60, 30), width=int(6 * s))
        if k == 1:
            d.ellipse([rx + 58 * s, ry - 72 * s, rx + 74 * s, ry - 56 * s], fill=(255, 60, 60))
    d.line([x + 40 * s, y - 30 * s, x + 170 * s, y - 30 * s], fill=(90, 60, 30), width=int(4 * s))
    # sleigh body
    poly(d, [(x - 110 * s, y - 70 * s), (x + 60 * s, y - 70 * s), (x + 80 * s, y - 10 * s), (x - 90 * s, y - 10 * s)], RED, 4)
    d.line([x - 120 * s, y + 10 * s, x + 90 * s, y + 10 * s], fill=GOLD, width=int(8 * s))
    d.arc([x + 60 * s, y - 20 * s, x + 110 * s, y + 30 * s], 270, 90, fill=GOLD, width=int(8 * s))
    present(img, x - 60 * s, y - 70 * s, 0.6 * s, GREEN)

STREET = [(-60, (200, 120, 110), (120, 50, 50)), (250, (150, 170, 200), (60, 70, 110)), (560, (210, 190, 140), (110, 70, 50)), (840, (120, 140, 120), (60, 70, 60))]

def xmas_street(img, t, gifts=4, ours_dark=True, sleigh_x=None):
    sky(img, "xmas"); stars(img, t, seed=31, n=60, ymax=600); moon(img, 860, 230, 70)
    if sleigh_x is not None:
        sleigh(img, sleigh_x, 420, 0.7, trail_t=t)
    for i, (x, wc, rc) in enumerate(STREET):
        ours = i == 3
        dark = ours and ours_dark
        house(img, x, BASE - 20, 260, 280, shade(wc, 0.45 if dark else 0.6), shade(rc, 0.5 if dark else 0.7), lit=not dark, night=True)
        snow_roof(img, x, BASE - 20, 260, 280)
        if not dark:
            fairy_lights(img, x, BASE - 20, 260, 280, t, seed=i)
    snow_ground(img, BASE - 20)
    for i in range(min(gifts, 3)):
        x = STREET[i][0] + 130
        present(img, x - 30, BASE + 40, 0.65, [RED, GREEN, (80, 140, 230)][i])
        present(img, x + 45, BASE + 40, 0.5, GOLD, RED)

def n_hook(img, t, T, L):
    t1 = L[1][0]
    sx = lerp(-300, 1300, clamp(t / max(0.1, t1)))
    xmas_street(img, t, gifts=min(3, int(t / max(0.1, t1) * 3.5)), sleigh_x=sx if t < t1 else None)
    character(img, "npc1", 870, BASE + 420, 1.25, colors=NARR, face="sad" if t > t1 else "flat", look=-0.5)
    character(img, "npc1", 720, BASE + 420, 0.9, colors=LIL, face="sad" if t > t1 else "o", look=-0.5, arms="hold")
    snow(img, t)
    if t > t1:
        d = ImageDraw.Draw(img)
        x0 = STREET[3][0]
        k = pop(t, t1, 0.3)
        d.line([x0 + 20, BASE - 360, x0 + 240, BASE - 40], fill=(255, 40, 40), width=int(26 * k) + 1)
        d.line([x0 + 240, BASE - 360, x0 + 20, BASE - 40], fill=(255, 40, 40), width=int(26 * k) + 1)
        big_text(img, "EXCEPT OURS.", 1290, 95, (255, 80, 80), a=k)
    z = 1.0 if t < t1 else 1.0 + 0.15 * ease(clamp((t - t1) / 0.8))
    return dict(zoom=z, fx=700, fy=1050)

def cozy_room(img, t, tree=True, night=True):
    d = ImageDraw.Draw(img)
    wall = (120, 60, 60) if night else (170, 90, 80)
    d.rectangle([0, 0, W, BASE], fill=wall)
    for x in range(0, W, 90):
        d.line([x, 0, x, BASE], fill=shade(wall, 0.92), width=8)
    # window with snow
    block(d, 640, 300, 980, 700, (20, 30, 70), 6)
    g = gradient(320, 380, SKIES["xmas"][0], SKIES["xmas"][1]); img.alpha_composite(g, (650, 310))
    d = ImageDraw.Draw(img)
    rnd = random.Random(2)
    for _ in range(18):
        x = rnd.uniform(660, 960); y = 310 + (rnd.uniform(0, 380) + t * 80) % 380
        d.ellipse([x - 5, y - 5, x + 5, y + 5], fill=(255, 255, 255))
    d.line([810, 300, 810, 700], fill=OUT, width=8); d.line([640, 500, 980, 500], fill=OUT, width=8)
    ground(img, BASE, (110, 75, 55))
    if tree:
        for i, (w, y) in enumerate(((300, 1150), (240, 1000), (170, 860), (100, 740))):
            poly(d, [(200 - w / 2, y), (200 + w / 2, y), (200, y - 170)], shade(GREEN, 0.8 + i * 0.07), 4)
        d.rectangle([180, 1150, 220, BASE], fill=(110, 70, 40))
        fairy_lights(img, 80, 1150, 240, 330, t, seed=1)
        d.polygon([(200, 545), (215, 585), (255, 585), (222, 610), (235, 650), (200, 625), (165, 650), (178, 610), (145, 585), (185, 585)], fill=GOLD, outline=OUT)

def n_letters(img, t, T, L):
    cozy_room(img, t)
    d = ImageDraw.Draw(img)
    block(d, 330, BASE - 30, 900, BASE + 40, (150, 100, 60), 5)  # table
    character(img, "npc1", 620, BASE + 300, 1.0, colors=LIL, face="smile" if t < at(L, 0, 0.6) else "sad", arms="hold")
    years = ["2023", "2024", "2025", "2026"]
    for i, yr in enumerate(years):
        t0 = at(L, 0, 0.1 + i * 0.15)
        if t > t0:
            k = pop(t, t0)
            card(img, 300 + i * 160, 420 - i * 30 + (1 - k) * 60, 170, 130, "DEAR\nSANTA", (245, 240, 225), 34, a=k, ang=8 - i * 5)
            ImageDraw.Draw(img).text((240 + i * 160, 495 - i * 30), yr, font=font(32), fill=RED)
    if t > at(L, 0, 0.72):
        big_text(img, "NOTHING.", 760, 120, (255, 255, 255), a=pop(t, at(L, 0, 0.72)))
    return dict(zoom=1.0 + 0.08 * ease(t / T), fx=540, fy=900)

def n_stayup(img, t, T, L):
    cozy_room(img, t, tree=True)
    tb = at(L, 0, 0.62)
    character(img, "npc1", 560, BASE + 300, 1.25, colors=NARR, face="o" if t > tb else "flat", arms="wide" if t > tb else "down", look=0.5)
    digital(img, "11:59" if t < tb else "12:00", 540, 330, 150, (255, 230, 120))
    if t > tb:
        d = ImageDraw.Draw(img)
        k = pop(t, tb)
        for i, (bx, by) in enumerate(((300, 180), (760, 150))):
            jig = math.sin(t * 25 + i) * 10
            card(img, bx, by + jig, 330, 110, "JINGLE", (200, 40, 50), 60, a=k, ang=(-8 if i == 0 else 8))
        sparkle(img, 540, 120, t, 14, GOLD, seed=5, r=300)
    return dict(zoom=1.0 + 0.15 * ease(clamp((t - tb) / 0.8)) if t > tb else 1.0, fx=540, fy=700, shake=5 if tb < t < tb + 0.6 else 0)

def rooftop(img, t):
    sky(img, "xmas"); stars(img, t, seed=41, n=80, ymax=900); moon(img, 220, 260, 90)
    d = ImageDraw.Draw(img)
    poly(d, [(-100, 1500), (540, 950), (1180, 1500)], (90, 50, 50), 6)
    d.polygon([(540, 940), (-60, 1450), (-60, 1400), (540, 900), (1140, 1400), (1140, 1450)], fill=(250, 252, 255))
    block(d, 640, 760, 780, 1080, (150, 70, 60), 6)  # chimney
    for y in range(790, 1080, 50):
        d.line([640, y, 780, y], fill=shade((150, 70, 60), 0.75), width=4)
    d.rectangle([625, 740, 795, 790], fill=(250, 252, 255), outline=OUT, width=4)
    d.rectangle([0, 1500, W, H], fill=(40, 30, 50))
    block(d, 120, 1560, 520, 1880, (255, 220, 130), 6)  # our lit window below

def n_chimney(img, t, T, L):
    rooftop(img, t)
    t_fly = L[1][0]
    snow(img, t, 50, seed=9)
    if t < t_fly:
        look = -0.3 if t < at(L, 0, 0.55) else 0.6
        santa(img, 540, 1060, 1.4, face="smile" if t > at(L, 0, 0.75) else "flat", look=look, arms="down")
    else:
        tt = t - t_fly
        sleigh(img, 540 + tt * 380, 900 - tt * 420, 1.0, trail_t=t)
        sparkle(img, 540, 900, t, 20, GOLD, seed=3, r=220)
    character(img, "npc1", 320, 1900, 1.2, colors=NARR, face="o", arms="reach", look=0.6)
    if at(L, 0, 0.75) < t < t_fly:
        big_text(img, "HE SMILED", 330, 100, GOLD, a=pop(t, at(L, 0, 0.75)))
    return dict(zoom=1.0 + 0.06 * ease(t / T), fx=540, fy=1000)

def envelope(img, x, y, s=1.0, ang=0, a=1.0):
    layer = Image.new("RGBA", (int(420 * s), int(300 * s)), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    block(d, 10, 10, 400 * s, 280 * s, (245, 235, 210), 5)
    d.line([10, 10, 205 * s, 160 * s, 400 * s, 10], fill=OUT, width=5)
    d.ellipse([175 * s, 130 * s, 235 * s, 190 * s], fill=RED, outline=OUT, width=4)
    d.text((140 * s, 200 * s), "FOR YOU", font=font(int(40 * s)), fill=RED)
    if ang:
        layer = layer.rotate(ang, resample=Image.BICUBIC, expand=True)
    if a < 1:
        layer.putalpha(layer.split()[3].point(lambda v: int(v * a)))
    img.alpha_composite(layer, (int(x - layer.size[0] / 2), int(y - layer.size[1] / 2)))

def n_letter(img, t, T, L):
    rooftop(img, t)
    snow(img, t, 50, seed=9)
    sparkle(img, 700, 800, t, 10, GOLD, seed=12, r=140)
    envelope(img, 700, 1050, 1.0, ang=-12 + 6 * ease(clamp(t / T)))
    character(img, "npc1", 330, 1500, 1.3, colors=NARR, face="o", arms="reach", look=0.7)
    return dict(zoom=1.0 + 0.3 * ease(t / T), fx=700, fy=1050)

def n_note(img, t, T, L):
    sky(img, "xmas"); snow(img, t, 40, seed=4, a=150)
    d = ImageDraw.Draw(img)
    block(d, 110, 260, 970, 1250, (250, 243, 225), 8)
    for y in range(380, 1230, 90):
        d.line([150, y, 930, y], fill=(200, 210, 230), width=3)
    lines = ["Your dad asked me", "to skip your house", "this year.", "", "He wanted to bring", "your presents himself.", "", "- S."]
    t1 = L[1][0]
    shown = 3 if t < t1 else 8
    f = font(62)
    for i, ln in enumerate(lines[:shown]):
        tt0 = at(L, 0, i * 0.3) if i < 3 else t1 + (i - 3) * 0.6
        if t > tt0:
            d.text((170, 300 + i * 105), ln, font=f, fill=(40, 40, 90) if not ln.startswith("-") else RED)
    if t > t1 + 1.5:
        present(img, 860, 1220, 0.9, GREEN)
    return dict(zoom=1.04 - 0.04 * ease(t / T), fx=540, fy=760)

def waves(img, t, y0=1150, col=(20, 50, 110)):
    d = ImageDraw.Draw(img)
    d.rectangle([0, y0, W, H], fill=col)
    for k in range(6):
        yy = y0 + 20 + k * 120
        pts = [(x, yy + 18 * math.sin(x / 70 + t * 2 + k)) for x in range(0, W + 40, 40)]
        d.line(pts, fill=shade(col, 1.35), width=8)

def n_dad(img, t, T, L):
    sky(img, "night"); stars(img, t, seed=51, n=90, ymax=1000); moon(img, 820, 260, 80)
    d = ImageDraw.Draw(img)
    bob = 12 * math.sin(t * 1.6)
    sx = 140
    poly(d, [(sx, 1050 + bob), (sx + 800, 1050 + bob), (sx + 720, 1250 + bob), (sx + 60, 1250 + bob)], (170, 40, 40), 6)
    block(d, sx + 430, 820 + bob, sx + 690, 1050 + bob, (235, 235, 240), 5)
    for wx in (sx + 460, sx + 540, sx + 620):
        d.rectangle([wx, 870 + bob, wx + 45, 915 + bob], fill=(255, 220, 120), outline=OUT, width=3)
    for i, c in enumerate((RED, (40, 120, 200), GOLD)):
        block(d, sx + 70 + i * 110, 940 + bob, sx + 170 + i * 110, 1050 + bob, c, 4)
    character(img, "npc1", sx + 360, 1050 + bob, 0.85, colors=DADN, face="sad", look=-0.4)
    waves(img, t)
    k = pop(t, at(L, 0, 0.75))
    if t > at(L, 0, 0.75):
        card(img, 540, 360, 520, 150, "2 YEARS", (40, 60, 120), 96, a=k, ang=-3)
    if t > at(L, 0, 0.35):
        card(img, 280, 560, 380, 100, "FAR AWAY", (60, 120, 160), 58, a=pop(t, at(L, 0, 0.35)), ang=4)
    return dict(zoom=1.0 + 0.08 * ease(t / T), fx=540, fy=1000)

def n_door(img, t, T, L):
    d = ImageDraw.Draw(img)
    wall = (120, 60, 60)
    d.rectangle([0, 0, W, BASE], fill=wall)
    for x in range(0, W, 90):
        d.line([x, 0, x, BASE], fill=shade(wall, 0.92), width=8)
    ground(img, BASE, (110, 75, 55))
    t_ring = at(L, 0, 0.55)
    t_open = L[1][0] + 0.2
    op = ease(clamp((t - t_open) / 0.6))
    dx0, dx1, dy0 = 520, 940, 380
    d.rectangle([dx0 - 20, dy0 - 20, dx1 + 20, BASE], fill=(70, 45, 35), outline=OUT, width=5)
    g = gradient(dx1 - dx0, BASE - dy0, SKIES["xmas"][0], SKIES["xmas"][1]); img.alpha_composite(g, (dx0, dy0))
    d = ImageDraw.Draw(img)
    if op > 0.05:
        glow = Image.new("RGBA", img.size, (0, 0, 0, 0))
        ImageDraw.Draw(glow).rectangle([dx0, dy0, dx1, BASE], fill=(255, 220, 140, int(90 * op)))
        img.alpha_composite(glow.filter(ImageFilter.GaussianBlur(30)))
        snow(img, t, 25, seed=6)
        character(img, "npc1", 730, BASE + 10, 1.25, colors=DADN, face="smile", arms="wide")
        present(img, 620, BASE + 20, 0.8, RED)
        present(img, 850, BASE + 20, 0.7, GREEN, GOLD)
    dw = (dx1 - dx0) * (1 - op)
    if dw > 8:
        block(d, dx0, dy0, dx0 + dw, BASE, (40, 110, 70), 5)
        # wreath
        cx, cy = dx0 + dw / 2, dy0 + 160
        if dw > 160:
            d.ellipse([cx - 70, cy - 70, cx + 70, cy + 70], outline=GREEN, width=26)
            d.ellipse([cx - 14, cy + 50, cx + 14, cy + 78], fill=RED)
    shake = 0
    if t_ring < t < t_ring + 1.2:
        big_text(img, "DING", 220, 120, GOLD, a=pop(t, t_ring))
        if t > t_ring + 0.5:
            big_text(img, "DONG", 360, 120, GOLD, a=pop(t, t_ring + 0.5))
        shake = 4
    jump = abs(math.sin(t * 9)) * 60 if t > L[1][0] else 0
    character(img, "npc1", 260, BASE + 300 - jump, 1.0, colors=LIL, face="o" if t > L[1][0] else "flat",
              arms="up" if t > L[1][0] else "down", look=0.6)
    character(img, "npc1", 120, BASE + 330, 1.15, colors=NARR, face="o" if op > 0.3 else "flat", look=0.6)
    if op > 0.4:
        sparkle(img, 730, 700, t, 22, GOLD, seed=8, r=300)
        big_text(img, "DAD!", 150, 150, (255, 230, 120), a=pop(t, t_open + 0.3))
    z = 1.0 + 0.12 * ease(clamp((t - t_open) / 1.0))
    return dict(zoom=z, fx=640, fy=900, shake=shake)

# ============================================================ D2  EVERYBODY WENT EXCEPT ME
MEZ = dict(shirt=(250, 250, 250), pants=(70, 70, 90), hair=(40, 30, 25), hairstyle="short")
MOMZ = dict(shirt=(230, 110, 150), pants=(60, 60, 90), hair=(120, 60, 40), hairstyle="bun")
DADZ = dict(shirt=(80, 130, 200), pants=(50, 50, 70), hair=(60, 45, 35), hairstyle="short")
GMA = dict(shirt=(170, 120, 200), pants=(80, 70, 100), hair=(225, 225, 230), hairstyle="bun")
TOWNS = [dict(shirt=c, pants=(60, 60, 80), hair=h, hairstyle=hs) for c, h, hs in
         (((240, 160, 60), (40, 30, 25), "short"), ((90, 190, 140), (150, 90, 40), "long"), ((200, 80, 80), (30, 25, 25), "pony"),
          ((120, 120, 220), (200, 170, 90), "short"), ((240, 210, 80), (60, 40, 30), "bun"), ((90, 160, 220), (30, 25, 25), "long"))]

def sunny_street(img, t, cinema=True):
    sky(img, "sunny")
    d = ImageDraw.Draw(img)
    for i, (cx, cy) in enumerate(((180, 220), (700, 160))):
        x = (cx + t * 20) % (W + 300) - 150
        for dx, dy, r in ((0, 0, 60), (60, -20, 70), (120, 0, 55)):
            d.ellipse([x + dx - r, cy + dy - r, x + dx + r, cy + dy + r], fill=(255, 255, 255))
    house(img, -60, BASE - 20, 280, 300, (230, 200, 150), (180, 80, 60), lit=False, night=False)
    if cinema:
        block(d, 520, 560, 1120, BASE - 20, (200, 60, 70), 6)
        block(d, 560, 600, 1080, 760, (40, 30, 40), 5)
        f = font(76); tw = d.textlength("CINEMA", font=f)
        d.text((820 - tw / 2, 620), "CINEMA", font=f, fill=(255, 230, 120))
        for i in range(12):
            on = (int(t * 6) + i) % 2
            d.ellipse([570 + i * 43, 740, 586 + i * 43, 756], fill=(255, 240, 150) if on else (120, 100, 60))
        d.rectangle([700, 960, 940, BASE - 20], fill=(30, 20, 30), outline=OUT, width=5)
    ground(img, BASE - 20, (130, 180, 100))
    d.rectangle([0, BASE + 70, W, BASE + 230], fill=(150, 150, 160))

def sold_out(img, x, y, a=1.0, ang=-10):
    card(img, x, y, 440, 130, "SOLD OUT", (220, 30, 40), 80, a=a, ang=ang)

def q_hook(img, t, T, L):
    sunny_street(img, t)
    t1 = L[1][0]
    for i, c in enumerate(TOWNS):
        ph = (t * 0.25 + i / len(TOWNS)) % 1.0
        x = lerp(-60, 820, ph); y = BASE + 140 + (i % 2) * 70
        if t < t1:
            character(img, "npc1", x, y, 0.75, colors=c, walk=t * 9 + i, arms="walk", face="smile", look=0.7)
    character(img, "npc1", 330, BASE + 380, 1.4, colors=MEZ, face="flat", look=0.0 if t < t1 else 0.3)
    if t > t1:
        big_text(img, "EXCEPT ME.", 760, 120, (255, 255, 255), a=pop(t, t1 + 0.1))
    z = 1.0 if t < t1 else 1.0 + 0.35 * ease(clamp((t - t1) / 0.6))
    return dict(zoom=z, fx=540, fy=1150)

def tag(img, x, y, txt, col, t0, t, ang=0):
    if t > t0:
        card(img, x, y, 90 + 38 * len(txt), 100, txt, col, 56, a=pop(t, t0), ang=ang)

def q_family(img, t, T, L):
    sky(img, "sunny")
    d = ImageDraw.Draw(img)
    cinema_door = (980, 600)
    ground(img, BASE - 20, (130, 180, 100))
    d.rectangle([0, BASE + 70, W, BASE + 230], fill=(150, 150, 160))
    who = [(MOMZ, at(L, 0, 0.05), "MOM"), (DADZ, at(L, 0, 0.35), "DAD"), (GMA, at(L, 0, 0.62), "GRANDMA")]
    for i, (c, t0, lab) in enumerate(who):
        if t > t0:
            x = 200 + i * 300
            character(img, "npc1", x, BASE + 260, 1.05, colors=c, face="smile", arms="hold")
            popcorn(img, x + 70, BASE + 70, 0.6)
            tag(img, x, 560 + (i % 2) * 140, lab, (60, 60, 80), t0, t, ang=(-4 if i % 2 else 4))
    tx = at(L, 0, 0.85)
    if t > tx:
        k = pop(t, tx)
        f = font(int(160 * k) + 1)
        d = ImageDraw.Draw(img)
        d.text((790, 300), "x2", font=f, fill=(255, 220, 40), stroke_width=10, stroke_fill=(0, 0, 0))
    return dict(zoom=1.0 + 0.06 * ease(t / T), fx=540, fy=900)

def q_dog(img, t, T, L):
    cinema_bg(img, t, screen=(60, 80, 140))
    seats(img, 1120)
    dog(img, 560, 1150, 1.6, t)
    d = ImageDraw.Draw(img)
    # tiny 3D-style glasses on the dog
    d.rectangle([600, 860, 760, 900], fill=(30, 30, 30))
    d.rectangle([610, 866, 670, 894], fill=(220, 50, 60)); d.rectangle([690, 866, 750, 894], fill=(60, 120, 230))
    popcorn(img, 360, 1150, 0.9)
    tag(img, 540, 460, "TICKET: 1 DOG", (60, 60, 80), 0.3, t, ang=-5)
    if t > at(L, 0, 0.45):
        for i, (qx, qy) in enumerate(((180, 620), (880, 560), (840, 760))):
            if t > at(L, 0, 0.45) + i * 0.15:
                d.text((qx, qy), "?", font=font(130), fill=(255, 230, 80), stroke_width=8, stroke_fill=(0, 0, 0))
    return dict(zoom=1.0 + 0.12 * ease(t / T), fx=620, fy=950)

def q_cinema(img, t, T, L):
    t1 = L[1][0]
    sunny_street(img, t)
    d = ImageDraw.Draw(img)
    sold_out(img, 820, 470, a=pop(t, 0.2), ang=8)
    # parking lot with lines and folding chairs
    d.rectangle([0, BASE + 70, W, H], fill=(110, 110, 120))
    for x in range(40, W, 200):
        d.line([x, BASE + 90, x - 60, H], fill=(240, 240, 240), width=8)
    if t > at(L, 0, 0.6):
        card(img, 320, 580, 470, 190, "PARKING LOT\nTICKETS", (40, 110, 60), 60, a=pop(t, at(L, 0, 0.6)), ang=-4)
    for i, c in enumerate(TOWNS[:5]):
        x = 110 + i * 200; y = BASE + 400 + (i % 2) * 60
        block(d, x - 50, y - 120, x + 50, y - 30, (60, 120, 200), 3)
        character(img, "npc1", x, y, 0.85, colors=c, face="o" if t > t1 else "smile", look=0.5, arms="up" if t > t1 and i % 2 else "down")
    if t > t1:
        g = Image.new("RGBA", img.size, (0, 0, 0, 0))
        ImageDraw.Draw(g).rectangle([620, 820, 1020, 940], fill=(140, 200, 255, 200))
        img.alpha_composite(g)
        for i in range(4):
            character(img, "npc1", 660 + i * 100, 1060, 0.6, colors=TOWNS[i + 1], face="o", arms="push")
    z = 1.0 + (0.12 * ease(clamp((t - t1) / 0.6)) if t > t1 else 0.03 * t / T)
    return dict(zoom=z, fx=600, fy=950)

def q_mayor(img, t, T, L):
    sky(img, "sunny")
    d = ImageDraw.Draw(img)
    ground(img, BASE - 20, (130, 180, 100))
    block(d, 140, 540, 940, BASE - 20, (235, 225, 200), 6)
    poly(d, [(100, 540), (540, 320), (980, 540)], (170, 160, 150), 6)
    f = font(70); tw = d.textlength("CITY HALL", font=f)
    d.text((540 - tw / 2, 420), "CITY HALL", font=f, fill=(60, 50, 50))
    for x in range(200, 900, 140):
        block(d, x, 580, x + 50, BASE - 20, (250, 245, 230), 4)
    d.rectangle([450, 900, 630, BASE - 20], fill=(90, 60, 40), outline=OUT, width=5)
    character(img, "npc1", 780, BASE + 250, 1.2, colors=dict(shirt=(40, 40, 50), pants=(30, 30, 40), hair=(180, 180, 180), hairstyle="short"),
              face="smile", arms="hold")
    popcorn(img, 860, BASE + 60, 0.6)
    t0 = at(L, 0, 0.35)
    card(img, 540, 1000, 520, 200, "CLOSED\n2 DAYS", (200, 40, 50), 76, a=pop(t, t0), ang=-6 * pop(t, t0))
    return dict(zoom=1.0 + 0.08 * ease(t / T), fx=540, fy=850)

def q_teacher(img, t, T, L):
    sky(img, "inD")
    classroom(img, night=False, board="")
    d = ImageDraw.Draw(img)
    t0 = at(L, 0, 0.3)
    if t > t0:
        f = font(90); txt = "NO HOMEWORK"
        tw = d.textlength(txt, font=f)
        d.text((540 - tw / 2, 460), txt, font=f, fill=(235, 235, 225))
    character(img, "npc1", 540, BASE + 300, 1.3, colors=dict(shirt=(120, 90, 60), pants=(50, 50, 60), hair=(60, 40, 30), hairstyle="bun"),
              face="sad", tears=1.0 if t > at(L, 0, 0.6) else 0.0, arms="hold")
    if t > at(L, 0, 0.6):
        bubble(img, 540, 860, "I NEED TIME TO PROCESS", 50)
    for i, x in enumerate((120, 960)):
        character(img, "npc1", x, BASE + 330, 0.9, colors=TOWNS[i + 2], face="o" if t > t0 else "smile", arms="up" if t > t0 else "down")
    return dict(zoom=1.0 + 0.08 * ease(t / T), fx=540, fy=900)

SOCKS = [(220, 50, 60), (240, 140, 40), (250, 220, 60), (70, 180, 90), (60, 130, 230), (150, 80, 200)]

def sock(img, x, y, col, s=1.0, mood=None):
    d = ImageDraw.Draw(img)
    poly(d, [(x - 30 * s, y - 120 * s), (x + 30 * s, y - 120 * s), (x + 30 * s, y - 20 * s), (x + 80 * s, y - 20 * s), (x + 80 * s, y + 30 * s),
             (x - 30 * s, y + 30 * s)], col, 4)
    d.rectangle([x - 30 * s, y - 120 * s, x + 30 * s, y - 100 * s], fill=(250, 250, 250), outline=OUT, width=3)
    if mood:
        ex, ey = x + 5 * s, y - 60 * s
        d.rectangle([ex - 14 * s, ey - 10 * s, ex - 6 * s, ey], fill=OUT); d.rectangle([ex + 6 * s, ey - 10 * s, ex + 14 * s, ey], fill=OUT)
        if mood == "happy":
            d.arc([ex - 14 * s, ey + 2 * s, ex + 14 * s, ey + 22 * s], 0, 180, fill=OUT, width=4)
        elif mood == "sad":
            d.arc([ex - 14 * s, ey + 10 * s, ex + 14 * s, ey + 30 * s], 180, 360, fill=OUT, width=4)
        else:
            d.line([ex - 12 * s, ey + 16 * s, ex + 12 * s, ey + 16 * s], fill=OUT, width=4)

def q_socks(img, t, T, L):
    d = ImageDraw.Draw(img)
    wall = (150, 200, 210)
    d.rectangle([0, 0, W, BASE], fill=wall)
    for x in range(0, W, 100):
        d.line([x, 0, x, BASE], fill=shade(wall, 0.94), width=6)
    ground(img, BASE, (180, 140, 100))
    t_col = at(L, 0, 0.55); t_mood = at(L, 0, 0.8)
    for i, c in enumerate(SOCKS):
        if t < t_col:
            rnd = random.Random(i)
            x = 200 + rnd.uniform(0, 700); y = BASE + 80 + rnd.uniform(0, 120)
            sock(img, x, y, c, 0.9)
        else:
            row = i // 3 if t < t_mood else 0
            x = 180 + (i % 3) * 360 if t < t_mood else 120 + i * 168
            y = 520 + row * 280 if t < t_mood else 600
            mood = None if t < t_mood else ("happy", "sad", "meh")[i % 3]
            sock(img, x, y, c, 1.0 if t < t_mood else 0.85, mood)
    if t > t_mood:
        for j, lab in enumerate(("HAPPY", "SAD", "MEH")):
            tag(img, 230 + j * 310, 380, lab, (60, 60, 80), t_mood + j * 0.1, t, ang=(j - 1) * 4)
    elif t > t_col:
        tag(img, 540, 330, "BY COLOR", (60, 60, 80), t_col, t)
    character(img, "npc1", 540, BASE + 420, 1.3, colors=MEZ, face="flat", arms="hold")
    return dict(zoom=1.0 + 0.05 * ease(t / T), fx=540, fy=900)

def q_whisper(img, t, T, L):
    sunny_street(img, t, cinema=False)
    t_stop = at(L, 0, 0.35); t_look = at(L, 0, 0.55); t_w = L[1][0]
    for i, c in enumerate(TOWNS[:5]):
        x = 120 + i * 210 if i < 2 else 560 + (i - 2) * 200
        y = BASE + 160 + (i % 2) * 50
        walking = t < t_stop
        character(img, "npc1", x + (t * 40 if walking else t_stop * 40) * (1 if i % 2 else -1), y, 0.85, colors=c,
                  walk=t * 8 + i if walking else None, arms="walk" if walking else ("hold" if t > t_w else "down"),
                  face="o" if t > t_look else "smile", look=(0.6 if i < 2 else -0.6) if t > t_look else 0.0)
    character(img, "npc1", 430, BASE + 420, 1.35, colors=MEZ, face="flat" if t < t_w else "o", look=0.0)
    if t > t_w:
        bubble(img, 230, 760, "he doesn't know...", 44)
        bubble(img, 770, 700, "he doesn't know...", 44)
    z = 1.0 + (0.25 * ease(clamp((t - t_w) / 0.5)) if t > t_w else 0.0)
    return dict(zoom=z, fx=430, fy=1250)

def q_know(img, t, T, L):
    sky(img, "sunny")
    d = ImageDraw.Draw(img)
    rnd = random.Random(3)
    for i in range(10):
        x = rnd.uniform(60, 980); y = rnd.uniform(200, 1000)
        if t > i * 0.18 and t < L[1][0]:
            d.text((x, y), "?", font=font(int(rnd.uniform(90, 160))), fill=(255, 230, 80), stroke_width=8, stroke_fill=(0, 0, 0))
    t1 = L[1][0]
    character(img, "npc1", 540, BASE + 450, 2.0, colors=MEZ, face="o" if t < t1 else "flat", arms="wide" if t < t1 else "up",
              mouth_open=int(t * 7) % 2 == 0 and t < t1)
    if t > t1 + 0.4:
        card(img, 540, 420, 520, 180, "DON'T.", (200, 40, 50), 110, a=pop(t, t1 + 0.4), ang=-4)
    z = 1.0 + 0.1 * ease(t / T)
    return dict(zoom=z, fx=540, fy=1000)

SCENE_FN5 = {
    "n3": dict(hook=n_hook, letters=n_letters, stayup=n_stayup, chimney=n_chimney, letter=n_letter, note=n_note, dad=n_dad, door=n_door),
    "d2": dict(hook=q_hook, family=q_family, dog=q_dog, cinema=q_cinema, mayor=q_mayor, teacher=q_teacher, socks=q_socks,
               whisper=q_whisper, know=q_know),
}

from scenes6 import SCENE_FN6
SCENE_FN5.update(SCENE_FN6)
