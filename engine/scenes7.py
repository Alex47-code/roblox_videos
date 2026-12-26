# Scenes for N1 (Four Wishes: purple and gold attic, magic, original genie) and
# P2-D (The Lottery Part 2: moonlit green night, walled town). Original blocky characters only.
import math, random
from PIL import Image, ImageDraw, ImageFilter
from gfx import *
from zscenes import (BASE, SKIES, sky, big_text, overlay, digital, horde, particles, zcolors, wall, crowd,
                     MAYOR, SIS, ME4, ELDER)
from scenes2 import card
from scenes3 import frac, pop, sparkle, megaphone

SKIES.update({
    "attic": ((34, 16, 52), (110, 66, 70)),
    "goldglow": ((60, 30, 70), (190, 130, 70)),
    "mansion": ((14, 10, 30), (50, 34, 70)),
    "moongreen": ((6, 22, 18), (34, 78, 58)),
    "greendawn": ((90, 140, 120), (220, 220, 170)),
})

def at(L, i, f):
    s, e = L[i]
    return s + (e - s) * f

def glow(img, x, y, r, col, a=150, blur=30):
    g = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ImageDraw.Draw(g).ellipse([x - r, y - r, x + r, y + r], fill=col + (int(a),))
    img.alpha_composite(g.filter(ImageFilter.GaussianBlur(blur)))

# ============================================================ N1  FOUR WISHES
MEW = dict(shirt=(240, 140, 50), pants=(50, 60, 90), hair=(70, 45, 30), hairstyle="short")
GENIE_T = (80, 120, 255)
GEN = dict(shirt=(110, 50, 190), pants=(90, 40, 160), hair=(30, 20, 60), hairstyle="bun")
FRIENDS = [dict(shirt=c, pants=(50, 50, 65), hair=h, hairstyle=hs) for c, h, hs in (
    ((220, 80, 90), (30, 25, 20), "long"), ((80, 170, 120), (140, 90, 40), "short"), ((90, 120, 220), (20, 20, 20), "pony"),
    ((230, 190, 70), (90, 60, 30), "bun"), ((170, 90, 190), (200, 160, 80), "short"), ((70, 160, 180), (40, 30, 25), "pigtails"),
    ((200, 120, 70), (25, 25, 25), "short"))]

def oil_lamp(img, x, y, s=1.0, shine=1.0, t=0.0):
    """Original brass oil lamp, base centre at (x, y)."""
    if shine > 0:
        glow(img, x, y - 60 * s, 170 * s, (255, 210, 110), 120 * shine, 28)
    d = ImageDraw.Draw(img)
    gold, dark = (225, 175, 60), (160, 110, 30)
    d.ellipse([x - 60 * s, y - 18 * s, x + 60 * s, y + 8 * s], fill=dark, outline=OUT, width=4)
    d.ellipse([x - 110 * s, y - 120 * s, x + 110 * s, y - 10 * s], fill=gold, outline=OUT, width=5)
    poly(d, [(x + 90 * s, y - 85 * s), (x + 210 * s, y - 120 * s), (x + 220 * s, y - 105 * s), (x + 95 * s, y - 50 * s)], gold, 5)
    d.arc([x - 175 * s, y - 115 * s, x - 70 * s, y - 30 * s], 90, 270, fill=OUT, width=int(14 * s) + 2)
    d.arc([x - 172 * s, y - 112 * s, x - 73 * s, y - 33 * s], 90, 270, fill=gold, width=int(10 * s))
    d.ellipse([x - 45 * s, y - 150 * s, x + 45 * s, y - 105 * s], fill=dark, outline=OUT, width=4)
    d.ellipse([x - 14 * s, y - 175 * s, x + 14 * s, y - 145 * s], fill=gold, outline=OUT, width=3)
    d.line([x - 70 * s, y - 95 * s, x - 20 * s, y - 108 * s], fill=(255, 240, 180), width=int(8 * s))

def smoke(img, x, y, s, t, col=(150, 120, 255), n=9):
    d = ImageDraw.Draw(img)
    for i in range(n):
        k = i / (n - 1)
        px = x + math.sin(t * 3 + i * 0.9) * 40 * s * k + lerp(0, 120, k) * s * math.sin(i)
        py = y - 20 * s + k * 220 * s
        r = lerp(70, 22, k) * s
        d.ellipse([px - r, py - r, px + r, py + r], fill=col + (220,))

def genie(img, x, y, s=1.0, t=0.0, face="smile", arms="wide", tail_to=None, a=1.0):
    """Genie: blue-tinted blocky figure whose legs fade into a smoke tail."""
    layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
    bob = math.sin(t * 2.2) * 14 * s
    character(layer, "npc1", x, y + bob, s, colors=GEN, tint=GENIE_T, face=face, arms=arms)
    smoke(layer, x, y + bob - 40 * s, s, t)
    if tail_to:
        d = ImageDraw.Draw(layer)
        tx, ty = tail_to
        for i in range(12):
            k = i / 11
            px, py = lerp(x, tx, k) + math.sin(t * 4 + i) * 20, lerp(y + bob, ty, k)
            r = lerp(50, 16, k) * s
            d.ellipse([px - r, py - r, px + r, py + r], fill=(150, 120, 255, 210))
    if a < 1:
        layer.putalpha(layer.split()[3].point(lambda v: int(v * a)))
    img.alpha_composite(layer)

def attic(img, t, dark=0.0):
    sky(img, "attic")
    d = ImageDraw.Draw(img)
    # round window with moonlight
    d.ellipse([400, 230, 680, 510], fill=(170, 190, 235), outline=OUT, width=8)
    d.line([540, 230, 540, 510], fill=OUT, width=8); d.line([400, 370, 680, 370], fill=OUT, width=8)
    g = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ImageDraw.Draw(g).polygon([(420, 480), (660, 480), (900, BASE + 300), (180, BASE + 300)], fill=(200, 210, 255, 40))
    img.alpha_composite(g.filter(ImageFilter.GaussianBlur(20)))
    d = ImageDraw.Draw(img)
    # slanted roof beams
    poly(d, [(0, 0), (260, 0), (0, 700)], (70, 40, 40), 5)
    poly(d, [(W, 0), (W - 260, 0), (W, 700)], (70, 40, 40), 5)
    # floor boards
    d.rectangle([0, BASE - 40, W, H], fill=(95, 60, 45))
    for x in range(-60, W, 150):
        d.line([x, BASE - 40, x - 120, H], fill=(70, 45, 35), width=5)
    # boxes and an old trunk
    block(d, 40, BASE - 260, 300, BASE - 40, (150, 110, 70))
    block(d, 80, BASE - 420, 260, BASE - 260, (170, 125, 80))
    block(d, 780, BASE - 220, 1060, BASE - 40, (120, 60, 60))
    d.rectangle([780, BASE - 150, 1060, BASE - 130], fill=(200, 160, 60))
    # dust
    rnd = random.Random(4)
    for i in range(40):
        px = (rnd.uniform(200, 900) + t * rnd.uniform(-10, 10)) % W
        py = (rnd.uniform(400, BASE) - t * rnd.uniform(5, 25)) % BASE
        r = rnd.uniform(1.5, 3.5)
        d.ellipse([px - r, py - r, px + r, py + r], fill=(255, 230, 170))
    if dark:
        overlay(img, (0, 0, 0, int(200 * dark)))

def n_hook(img, t, T, L):
    attic(img, t)
    s1 = L[1][0]
    k = pop(t, 0.6, 0.6)
    character(img, "npc1", 300, BASE + 330, 1.35, colors=MEW, face="o" if t > 0.6 else "smile", arms="hold" if t < 0.6 else "down")
    oil_lamp(img, 650, BASE + 200, 0.8, shine=0.4 + 0.6 * k, t=t)
    if t > 0.6:
        genie(img, 700, BASE - 120 + 200 * (1 - k), lerp(0.3, 1.25, k), t, face="smile", arms="wide", tail_to=(760, BASE + 110))
        sparkle(img, 700, BASE - 400, t, 16, (255, 220, 120), seed=3, r=260)
    if t > s1:
        card(img, 540, 600, 520, 120, "4 WISHES", (120, 60, 200), 88, a=pop(t, s1), ang=-3)
    z = 1.0 + 0.12 * ease(clamp(t / 1.2))
    return dict(zoom=z, fx=620, fy=1000, shake=3 if 0.6 < t < 1.1 else 0)

def heart(d, x, y, r, col=(240, 70, 110)):
    d.ellipse([x - r, y - r * 0.9, x + 0.05 * r, y + 0.1 * r], fill=col)
    d.ellipse([x - 0.05 * r, y - r * 0.9, x + r, y + 0.1 * r], fill=col)
    d.polygon([(x - r * 0.95, y - r * 0.25), (x + r * 0.95, y - r * 0.25), (x, y + r)], fill=col)

def money_rain(img, t, n=40, seed=7):
    d = ImageDraw.Draw(img)
    rnd = random.Random(seed)
    for i in range(n):
        x = rnd.uniform(0, W); sp = rnd.uniform(160, 320); y = (rnd.uniform(-H, 0) + sp * t) % (H + 200) - 100
        ang = math.sin(t * 3 + i) * 30
        pts = rot_rect(x, y, 90, 46, ang)
        poly(d, pts, (110, 190, 110), 3)
        d.ellipse([x - 12, y - 12 - 23, x + 12, y + 12 - 23], fill=(70, 140, 70))

def wish_card(img, t, t0, n, txt, col):
    card(img, 540, 330, 760, 150, f"WISH {n}: {txt}", col, 84, a=pop(t, t0), ang=-2)

def mansion_bg(img, t, night=False):
    sky(img, "mansion" if night else "goldglow")
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, W, BASE], fill=(80, 50, 90) if night else (170, 120, 150))
    for x in (80, 420, 760):
        d.rectangle([x, 420, x + 240, 900], fill=(30, 30, 60) if night else (250, 230, 190), outline=OUT, width=6)
        d.line([x + 120, 420, x + 120, 900], fill=OUT, width=5)
    # chandelier
    d.line([540, 0, 540, 160], fill=OUT, width=5)
    d.ellipse([440, 150, 640, 230], fill=(230, 190, 80), outline=OUT, width=4)
    if not night:
        glow(img, 540, 200, 160, (255, 230, 150), 90, 30)
    d = ImageDraw.Draw(img)
    d.rectangle([0, BASE - 40, W, H], fill=(150, 40, 60) if not night else (70, 20, 40))
    d.rectangle([0, BASE - 40, W, BASE - 20], fill=(220, 180, 70))

def n_rich(img, t, T, L):
    s1 = L[1][0]
    if t < s1:
        attic(img, t)
        character(img, "npc1", 540, BASE + 330, 1.5, colors=MEW, face="smile", arms="up")
        if t > at(L, 0, 0.6):
            money_rain(img, t - at(L, 0, 0.6))
        wish_card(img, t, 0.0, 1, "RICH", (40, 150, 80))
        return dict(zoom=1.04, fx=540, fy=1000)
    mansion_bg(img, t)
    money_rain(img, t, 14, seed=8)
    for i, c in enumerate(FRIENDS):
        k = pop(t, s1 + 0.15 * i, 0.4)
        x = [110, 250, 830, 970, 160, 900, 540][i]; y = [BASE + 180, BASE + 120, BASE + 120, BASE + 180, BASE + 420, BASE + 420, BASE + 120][i]
        if i == 6:
            continue
        character(img, "npc1", x, y + (1 - k) * 400, 1.0, colors=c, face="smile", arms="wave", alpha=k)
    character(img, "npc1", 540, BASE + 380, 1.4, colors=MEW, face="o", arms="down")
    if t > at(L, 1, 0.55):
        for j, (bx, by, tx) in enumerate(((200, BASE - 160, "BFF!"), (880, BASE - 160, "BESTIE!"), (540, BASE - 330, "Hi friend!"))):
            if t > at(L, 1, 0.55) + 0.2 * j:
                bubble(img, bx, by, tx, 46)
    return dict(zoom=1.0 + 0.06 * ease(frac(t, L, 1)), fx=540, fy=1050)

def big_phone(img, x, y, s, followers, t):
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([x - 190 * s, y - 360 * s, x + 190 * s, y + 360 * s], radius=int(40 * s), fill=(25, 25, 35), outline=OUT, width=6)
    d.rounded_rectangle([x - 165 * s, y - 320 * s, x + 165 * s, y + 320 * s], radius=int(20 * s), fill=(245, 240, 250))
    d.ellipse([x - 70 * s, y - 280 * s, x + 70 * s, y - 140 * s], fill=MEW["shirt"], outline=OUT, width=4)
    f = font(int(64 * s)); txt = f"{followers:,}"
    tw = d.textlength(txt, font=f)
    d.text((x - tw / 2, y - 90 * s), txt, font=f, fill=(30, 30, 40))
    f2 = font(int(36 * s)); tw = d.textlength("FOLLOWERS", font=f2)
    d.text((x - tw / 2, y - 10 * s), "FOLLOWERS", font=f2, fill=(120, 120, 140))
    for i in range(5):
        yy = y + 70 * s + i * 50 * s
        heart(d, x - 125 * s, yy + 20 * s, 16 * s, (230, 60, 90))
        d.rectangle([x - 90 * s, yy + 10 * s, x + 130 * s - (i * 17 % 60) * s, yy + 30 * s], fill=(210, 205, 220))

def n_famous(img, t, T, L):
    s1 = L[1][0]
    sky(img, "goldglow")
    sparkle(img, 540, 800, t, 20, (255, 255, 255), seed=5, r=500)
    if t < s1:
        wish_card(img, t, 0.0, 2, "FAMOUS", (220, 60, 120))
        character(img, "npc1", 540, BASE + 330, 1.5, colors=MEW, face="smile", arms="up")
        for i in range(6):
            fx = 100 + i * 175; glow(img, fx, 560 + (i % 2) * 80, 50, (255, 255, 255), 200 * (0.5 + 0.5 * math.sin(t * 9 + i)), 10)
        return dict(zoom=1.03, fx=540, fy=1000)
    k = clamp((t - s1) / 1.6)
    n = int(1_000_000 * ease(k)) if k < 1 else 1_000_000
    big_phone(img, 540, 760, 1.15, n, t)
    if t > at(L, 1, 0.45):
        overlay(img, (20, 10, 30, 110))
        rnd = random.Random(3)
        for i in range(7):
            c = FRIENDS[i]
            character(img, "npc1", 80 + i * 155, BASE + 330 + (i % 2) * 60, 0.95, colors=c, face="smile", arms="hold")
        lies = ["Perfect!", "Genius!", "Love it!", "So true!"]
        for j, w_ in enumerate(lies):
            if t > at(L, 1, 0.5) + 0.25 * j:
                bubble(img, 160 + j * 250, BASE - 40 - (j % 2) * 110, w_, 42)
        card(img, 540, 330, 700, 120, "0 HONEST PEOPLE", (90, 40, 60), 70, a=pop(t, at(L, 1, 0.7)), ang=2)
    return dict(zoom=1.0 + 0.08 * ease(k), fx=540, fy=800)

def n_liked(img, t, T, L):
    s1 = L[1][0]
    mansion_bg(img, t)
    if t < s1:
        wish_card(img, t, 0.0, 3, "LIKED", (60, 120, 220))
        character(img, "npc1", 540, BASE + 330, 1.5, colors=MEW, face="smile", arms="up")
        d = ImageDraw.Draw(img)
        for i in range(8):
            a = t * 2 + i * 0.785
            hx, hy = 540 + math.cos(a) * 330, 900 + math.sin(a) * 200
            heart(d, hx, hy, 34)
        return dict(zoom=1.03, fx=540, fy=1000)
    for i, c in enumerate(FRIENDS[:6]):
        x = [100, 260, 820, 980, 180, 900][i]; y = [BASE + 160, BASE + 120, BASE + 120, BASE + 160, BASE + 420, BASE + 420][i]
        nod = math.sin(t * 10 + i) * 8
        character(img, "npc1", x, y + nod, 1.0, colors=c, face="smile")
    character(img, "npc1", 540, BASE + 380, 1.4, colors=MEW, face="flat", arms="push")
    bubble(img, 540, BASE - 330, "2 + 2 = 5", 60)
    if t > at(L, 1, 0.55):
        for j, (bx, by, tx) in enumerate(((170, BASE - 130, "TRUE!"), (900, BASE - 130, "AGREED!"), (230, BASE + 120, "SO SMART!"), (860, BASE + 120, "YES!"))):
            if t > at(L, 1, 0.55) + 0.18 * j:
                bubble(img, bx, by, tx, 44)
    return dict(zoom=1.0 + 0.06 * ease(frac(t, L, 1)), fx=540, fy=1050)

def n_lonely(img, t, T, L):
    mansion_bg(img, t, night=True)
    d = ImageDraw.Draw(img)
    rnd = random.Random(2)
    for i in range(60):
        x = rnd.uniform(80, 1000); y = (rnd.uniform(420, 900) + t * 400) % 480 + 420
        d.line([x, y, x - 6, y + 24], fill=(120, 140, 190), width=3)
    # huge empty table
    block(d, 120, BASE + 60, 960, BASE + 120, (110, 60, 40))
    for x in (160, 900):
        d.rectangle([x, BASE + 120, x + 30, BASE + 300], fill=(90, 50, 35), outline=OUT, width=3)
    character(img, "npc1", 540, BASE + 70, 0.85, colors=MEW, face="sad")
    days = ["MON", "TUE", "WED", "THU", "FRI", "SAT", "SUN"]
    k = frac(t, L)
    n = min(7, int(k * 8))
    for i in range(n):
        x = 110 + i * 125
        d.rounded_rectangle([x, 250, x + 105, 360], radius=14, fill=(60, 50, 90), outline=OUT, width=4)
        tw = d.textlength(days[i], font=font(36))
        d.text((x + 52 - tw / 2, 285), days[i], font=font(36), fill=(220, 220, 240))
        d.line([x + 10, 260, x + 95, 350], fill=(230, 70, 80), width=6)
    return dict(zoom=1.0 + 0.14 * ease(t / T), fx=540, fy=1150)

def n_fourth(img, t, T, L):
    attic(img, t)
    k = frac(t, L)
    character(img, "npc1", 420, BASE + 330, 1.45, colors=MEW, face="sad", arms="hold")
    oil_lamp(img, 560, BASE + 30, 0.55, shine=0.6 + 0.4 * math.sin(t * 6), t=t)
    wish_card(img, t, 0.0, 4, "GO BACK", (200, 140, 40))
    if k > 0.45:
        kk = clamp((k - 0.45) / 0.55)
        d = ImageDraw.Draw(img)
        cx, cy, r = 760, 760, 170
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(250, 245, 230), outline=OUT, width=8)
        a = -t * 12
        d.line([cx, cy, cx + math.cos(a) * r * 0.8, cy + math.sin(a) * r * 0.8], fill=OUT, width=10)
        d.line([cx, cy, cx + math.cos(a / 12) * r * 0.5, cy + math.sin(a / 12) * r * 0.5], fill=OUT, width=14)
        big_text(img, "REWIND...", 980, 90, (255, 230, 120), a=kk)
        overlay(img, (90, 60, 200, int(70 * kk)))
    return dict(zoom=1.0 + 0.08 * ease(k), fx=540, fy=1000, shake=2 if k > 0.6 else 0)

def n_smile(img, t, T, L):
    sky(img, "attic")
    overlay(img, (0, 0, 0, 120))
    sparkle(img, 540, 900, t, 24, (200, 170, 255), seed=11, r=520)
    genie(img, 540, BASE + 700, 3.0, t, face="smile", arms="down")
    if t > at(L, 0, 0.35):
        bubble(img, 540, 280, "Funny...", 72)
    if t > at(L, 0, 0.6):
        card(img, 540, 470, 840, 130, "THAT'S WHAT I WISHED TOO", (110, 50, 190), 60, a=pop(t, at(L, 0, 0.6)), ang=-2)
    return dict(zoom=1.0 + 0.1 * ease(t / T), fx=540, fy=800)

def n_lamp(img, t, T, L):
    s1 = L[1][0]
    if t < s1:
        k = frac(t, L)
        sky(img, "black")
        glow(img, 540, 900, int(lerp(500, 80, k)), (255, 200, 100), 160, 40)
        card(img, 540, 420, 560, 120, "INSIDE THE LAMP", (150, 100, 30), 70, a=pop(t, at(L, 0, 0.55)), ang=2)
        return dict(zoom=1.0 + 0.2 * ease(k), fx=540, fy=900, shake=4 if k < 0.2 else 0)
    tt = t - s1
    # view from inside the lamp: the attic seen through a round golden glass, me (genie-blue) inside
    attic(img, t)
    k = clamp(tt / 3.2)
    # stairs on the right; the "me" body walks to them
    d = ImageDraw.Draw(img)
    for i in range(5):
        block(d, 720 + i * 40, 1000 + i * 60, 1000, 1060 + i * 60, (120, 80, 55))
    wx = lerp(380, 820, ease(k)); wy = 1150 + 150 * ease(clamp((k - 0.6) / 0.4))
    character(img, "npc1", wx, wy, 0.85, colors=MEW, face="smile", walk=tt * 7 if k < 1 else None, arms="walk", look=0.6)
    # glass porthole mask: darken everything outside a circle, gold rim, glass glint
    mask = Image.new("L", img.size, 235)
    ImageDraw.Draw(mask).ellipse([90, 420, 990, 1320], fill=0)
    dark = Image.new("RGBA", img.size, (30, 18, 8, 255)); dark.putalpha(mask)
    img.alpha_composite(dark)
    d = ImageDraw.Draw(img)
    d.ellipse([90, 420, 990, 1320], outline=(225, 175, 60), width=30)
    d.ellipse([75, 405, 1005, 1335], outline=OUT, width=6)
    d.arc([170, 500, 910, 1240], 200, 250, fill=(255, 255, 255), width=10)
    if tt > 1.0:
        bubble(img, min(wx, 760), 700, "Grandma!", 54)
    # me, trapped inside (genie-blue), looking out
    genie(img, 540, 2080, 2.2, t, face="o", arms="reach")
    return dict(zoom=1.0 + 0.05 * ease(k), fx=540, fy=900)

# ============================================================ P2-D  THE LOTTERY PART 2
def green_town(img, t, dawn=False):
    sky(img, "greendawn" if dawn else "moongreen")
    if not dawn:
        stars(img, t, seed=4, n=60, ymax=700)
        moon(img, 820, 300, 90)
    ground(img, BASE - 100, (60, 110, 70) if dawn else (25, 55, 40))
    for i, x in enumerate((-30, 300, 640, 930)):
        house(img, x, BASE - 100, 220, 220, (210, 200, 160) if dawn else (90, 110, 90), (130, 80, 70), lit=not dawn, night=not dawn)
    d = ImageDraw.Draw(img)
    rnd = random.Random(2)
    for x in range(40, W, 140):
        d.ellipse([x, BASE + 330, x + 30, BASE + 360], fill=rnd.choice([(255, 120, 140), (255, 230, 90), (240, 240, 255)]))

def name_slip(img, x, y, txt, s=1.0, ang=0, a=1.0, face_icon=False):
    w, h = 300 * s, 150 * s
    if txt and not face_icon:
        _d = ImageDraw.Draw(Image.new("RGBA", (10, 10)))
        w = max(w, _d.textlength(txt, font=font(int(54 * s))) + 50 * s)
    layer = Image.new("RGBA", (int(w + 40), int(h + 40)), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    d.rectangle([20, 20, 20 + w, 20 + h], fill=(250, 248, 235), outline=OUT, width=5)
    if face_icon:
        character(layer, "npc1", 20 + w / 2, 20 + h * 1.85, 0.75 * s, colors=ME4, face="o")
        d.rectangle([0, 20 + h, w + 40, h + 40], fill=(0, 0, 0, 0))
        d.rectangle([20, 20, 20 + w, 20 + h], outline=OUT, width=5)
    else:
        f = font(int(54 * s))
        tw = d.textlength(txt, font=f)
        d.text((20 + w / 2 - tw / 2, 20 + h / 2 - 34 * s), txt, font=f, fill=(40, 40, 40))
    if ang:
        layer = layer.rotate(ang, resample=Image.BICUBIC, expand=True)
    if a < 1:
        layer.putalpha(layer.split()[3].point(lambda v: int(v * a)))
    img.alpha_composite(layer, (int(x - layer.size[0] / 2), int(y - layer.size[1] / 2)))

def jar(img, x, y, s=1.0, slips=12, t=0.0):
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([x - 90 * s, y - 240 * s, x + 90 * s, y], radius=int(28 * s), fill=(190, 225, 235), outline=OUT, width=5)
    d.rectangle([x - 70 * s, y - 270 * s, x + 70 * s, y - 238 * s], fill=(120, 90, 60), outline=OUT, width=4)
    rnd = random.Random(1)
    for i in range(slips):
        px, py = x - 70 * s + rnd.random() * 120 * s, y - 180 * s + rnd.random() * 160 * s
        d.rectangle([px, py, px + 26 * s, py + 16 * s], fill=(250, 250, 240), outline=(150, 150, 150))

def podium_square(img, t, dawn=False):
    sky(img, "greendawn" if dawn else "moongreen")
    if not dawn:
        stars(img, t, seed=6, n=50, ymax=600)
    d = ImageDraw.Draw(img)
    for i, x in enumerate((-40, 260, 560, 860)):
        house(img, x, BASE - 140, 230, 230, (150 + i * 10, 150, 120) if dawn else (80, 100, 80), (90, 60, 70), lit=not dawn, night=not dawn)
    ground(img, BASE - 140, (110, 120, 95) if dawn else (50, 70, 55))
    block(d, 380, BASE - 60, 700, BASE + 80, (110, 70, 45))
    jar(img, 650, BASE - 60, 0.7)

def p_hook(img, t, T, L):
    s1 = L[1][0]
    green_town(img, t)
    character(img, "npc1", 300, BASE + 300, 1.3, colors=ELDER, face="smile", arms="wave" if t < s1 else "down")
    character(img, "npc1", 760, BASE + 340, 1.15, colors=ME4, face="o")
    if t > s1:
        # one lonely zombie far away on the hill
        horde(img, t, 1, seed=81, x0=880, x1=900, y0=BASE - 110, y1=BASE - 100, s0=0.35, s1=0.36, speed=0)
        card(img, 540, 560, 760, 130, "ALMOST NO ZOMBIES", (40, 120, 80), 72, a=pop(t, s1), ang=-3)
    return dict(zoom=1.0 + 0.08 * ease(t / T), fx=540, fy=1000)

def p_mayor(img, t, T, L):
    s1 = L[1][0]
    podium_square(img, t)
    d = ImageDraw.Draw(img)
    character(img, "npc1", 500, BASE - 60, 1.0, colors=MAYOR, arms="up", face="smile" if t < s1 else "flat")
    megaphone(d, 560, BASE - 260, 1.2)
    crowd(img, t, seed=11, n=7)
    if t < s1:
        # poster on the wall: a scary horde drawing
        block(d, 90, 520, 400, 900, (230, 225, 200))
        horde(img, t, 5, seed=82, x0=110, x1=380, y0=860, y1=880, s0=0.35, s1=0.4, speed=0)
        d.text((120, 540), "STAY IN!", font=font(56), fill=(190, 30, 40))
        if t > at(L, 0, 0.4):
            bubble(img, 600, BASE - 420, "THE HORDE IS OUT THERE!", 44)
    else:
        for j, nm in enumerate(("WHY?", "WHO?", "HOW?")):
            if t > s1 + 0.3 * j:
                name_slip(img, 250 + j * 290, 560 + (j % 2) * 60, nm, 0.9, ang=(-8, 5, -4)[j], a=pop(t, s1 + 0.3 * j))
        card(img, 540, 380, 760, 120, "TOO MANY QUESTIONS", (150, 40, 50), 66, a=pop(t, at(L, 1, 0.5)), ang=2)
    return dict(zoom=1.0 + 0.07 * ease(t / T), fx=540, fy=1000)

def p_sister(img, t, T, L):
    sky(img, "moongreen")
    stars(img, t, seed=7, n=60)
    d = ImageDraw.Draw(img)
    # moon phases calendar
    for i in range(5):
        x = 150 + i * 195; r = 60
        d.ellipse([x - r, 380 - r, x + r, 380 + r], fill=(230, 240, 210), outline=OUT, width=4)
        cov = 1 - i / 4
        if cov > 0:
            d.ellipse([x - r + 2 * r * (1 - cov), 380 - r, x + r + 2 * r * (1 - cov) * 0.2, 380 + r], fill=(10, 30, 25))
    if frac(t, L) > 0.5:
        card(img, 540, 560, 620, 110, "NEXT FULL MOON", (40, 110, 80), 64, a=pop(t, at(L, 0, 0.5)), ang=-2)
    # memory bubble: sister at home, jar with her name
    glow(img, 540, 1050, 380, (180, 255, 210), 60, 40)
    character(img, "npc1", 380, BASE + 260, 1.3, colors=SIS, face="sad", tears=t)
    jar(img, 780, BASE + 160, 1.2)
    name_slip(img, 780, BASE - 260, "MIA", 1.0, ang=-6, a=pop(t, at(L, 0, 0.6)))
    return dict(zoom=1.0 + 0.1 * ease(t / T), fx=560, fy=1050)

def p_climb(img, t, T, L):
    s1 = L[1][0]
    if t < s1:
        sky(img, "moongreen"); stars(img, t, seed=8)
        moon(img, 300, 260, 80)
        wall(img, 600, t, gate=0, col=(80, 95, 85))
        ground(img, BASE + 20, (25, 50, 35))
        k = ease(frac(t, L))
        x = 860
        y = lerp(BASE + 300, 640, k)
        # rope
        d = ImageDraw.Draw(img)
        d.line([x + 20, 520, x + 20, BASE + 40], fill=(200, 170, 110), width=8)
        character(img, "npc1", x, y, 1.0, colors=ME4, arms="up", face="flat", walk=t * 6)
        return dict(zoom=1.0, fx=540, fy=950)
    tt = t - s1
    podium_square(img, t)
    k = ease(clamp(tt / 1.5))
    character(img, "npc1", 460, BASE + 120, 1.1, colors=ME4, arms="reach", face="flat")
    name_slip(img, lerp(520, 650, k), lerp(BASE - 160, BASE - 300 + 160 * k, k), "", 0.4, ang=tt * 90)
    if t > at(L, 1, 0.5):
        card(img, 540, 400, 820, 130, "THE FOREST IS SAFE", (40, 120, 80), 72, a=pop(t, at(L, 1, 0.5)), ang=-2)
    return dict(zoom=1.0 + 0.08 * ease(clamp(tt / 2)), fx=600, fy=1000)

def p_square(img, t, T, L):
    podium_square(img, t, dawn=True)
    k = frac(t, L)
    character(img, "npc1", 520, BASE - 60, 1.0, colors=dict(shirt=(200, 120, 60), pants=(60, 50, 50), hair=(60, 40, 30), hairstyle="bun"),
              arms="hold", face="o")
    name_slip(img, 560, BASE - 330, "FOREST SAFE", 0.8, a=1.0)
    rnd = random.Random(12)
    for i in range(7):
        c = FRIENDS[i]
        character(img, "npc1", 60 + i * 160, BASE + 300 + (i % 2) * 40, 1.0, colors=c, face="o" if k > 0.3 else "flat")
    if k > 0.35:
        for j, (bx, tx) in enumerate(((180, "SAFE?!"), (540, "THE FOREST?"), (900, "IS IT TRUE?"))):
            if k > 0.35 + 0.12 * j:
                bubble(img, bx, BASE - 40 - (j % 2) * 90, tx, 44)
    return dict(zoom=1.0 + 0.06 * ease(k), fx=540, fy=1000)

def p_name(img, t, T, L):
    s1 = L[1][0]
    podium_square(img, t, dawn=True)
    character(img, "npc1", 500, BASE - 60, 1.0, colors=MAYOR, arms="hold", face="smile")
    crowd(img, t, seed=13, n=7)
    if t < s1:
        name_slip(img, 560, BASE - 440, "", 0.8, face_icon=True, a=pop(t, at(L, 0, 0.5)))
        return dict(zoom=1.0 + 0.05 * ease(t / s1), fx=540, fy=1000)
    k = ease(clamp((t - s1) / 0.5))
    name_slip(img, 560, BASE - 440, "", 0.8, face_icon=True)
    overlay(img, (90, 0, 0, int(110 * k)))
    card(img, 540, 700, 360, 140, "MINE.", (170, 30, 40), 100, a=k, ang=-3)
    return dict(zoom=1.0 + 0.5 * k, fx=560, fy=BASE - 400, shake=3 * k)

SCENE_FN7 = {
    "n1": dict(hook=n_hook, rich=n_rich, famous=n_famous, liked=n_liked, lonely=n_lonely, fourth=n_fourth, smile=n_smile, lamp=n_lamp),
    "p2d": dict(hook=p_hook, mayor=p_mayor, sister=p_sister, climb=p_climb, square=p_square, name=p_name),
}

from scenes8 import SCENE_FN8
SCENE_FN7.update(SCENE_FN8)
