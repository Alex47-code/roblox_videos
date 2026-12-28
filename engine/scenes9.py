# Scenes for N5 Biscuit (autumn yellow bus stop, a golden blocky dog, gentle ending — no distress shown).
# Original blocky characters only.
import math, random
from PIL import Image, ImageDraw, ImageFilter
from gfx import *
from zscenes import BASE, SKIES, sky, big_text, overlay, stars, moon
from scenes2 import card
from scenes3 import frac, pop
from scenes5 import snow
from scenes6 import phone
from scenes8 import glow, at

SKIES.update({
    "autumn": ((255, 200, 110), (255, 235, 175)),
    "autdusk": ((70, 50, 90), (240, 140, 80)),
    "rainy": ((110, 120, 140), (160, 170, 185)),
    "wintry": ((150, 170, 200), (225, 232, 245)),
    "hot": ((255, 170, 60), (255, 225, 120)),
    "dorm": ((80, 85, 120), (120, 120, 150)),
    "warmroom": ((230, 170, 110), (250, 205, 150)),
})

GOLD = (222, 168, 82)
ME5 = dict(shirt=(60, 130, 200), pants=(50, 50, 70), hair=(90, 55, 30), hairstyle="short")
KID5 = dict(shirt=(250, 120, 60), pants=(60, 80, 140), hair=(90, 55, 30), hairstyle="short")
MOM5 = dict(shirt=(150, 90, 160), pants=(60, 60, 80), hair=(150, 140, 140), hairstyle="bun")
BLANKET = (200, 70, 70)

def biscuit(img, x, y, s=1.0, t=0.0, wag=1.0, old=0.0, head_down=0.0, walk=None, sit=True, look=1):
    """blocky golden dog, paws at (x, y). look=1 faces right, -1 left. old greys the muzzle."""
    d = ImageDraw.Draw(img)
    c = GOLD
    dk = shade(c, 0.8)
    fx = lambda v: x + v * s * look
    def bx(a0, b0, a1, b1, col, ow=4):
        xa, xb = sorted((fx(a0), fx(a1)))
        block(d, xa, y + b0 * s, xb, y + b1 * s, col, ow)
    # tail
    ang = math.sin(t * 13) * 0.7 * wag + 0.6
    tx, ty = fx(-95), y - 95 * s
    ex, ey = tx - math.cos(ang) * 70 * s * look, ty - math.sin(ang) * 70 * s
    d.line([tx, ty, ex, ey], fill=OUT, width=int(24 * s))
    d.line([tx, ty, ex, ey], fill=dk, width=int(15 * s))
    if sit:
        bx(-100, -120, 30, -10, c)            # haunch/body
        bx(-95, -40, -20, 0, dk, 3)            # back leg
        bx(5, -110, 40, 0, dk, 3)              # front legs
        bx(30, -110, 62, 0, dk, 3)
        hx, hy = 20, -230 + 70 * head_down
    else:
        ph = 0 if walk is None else walk
        bx(-110, -130, 70, -60, c)
        for i, lx in enumerate((-100, -60, 20, 50)):
            off = math.sin(ph + i * math.pi) * 14
            bx(lx + off, -62, lx + off + 22, 0, dk, 3)
        hx, hy = 50, -210 + 60 * head_down
    # head
    bx(hx, hy, hx + 100, hy + 90, c)
    bx(hx + 70, hy + 40, hx + 130, hy + 85, (240, 225, 200) if old < 0.5 else (225, 225, 225), 4)   # muzzle
    d.rectangle([min(fx(hx + 118), fx(hx + 132)), y + (hy + 42) * s, max(fx(hx + 118), fx(hx + 132)), y + (hy + 56) * s], fill=OUT)  # nose
    ex0 = fx(hx + 62)
    if head_down > 0.6:
        d.line([ex0 - 9 * s, y + (hy + 30) * s, ex0 + 9 * s, y + (hy + 30) * s], fill=OUT, width=int(5 * s))  # content closed eye
    else:
        d.rectangle([ex0 - 7 * s, y + (hy + 22) * s, ex0 + 7 * s, y + (hy + 36) * s], fill=OUT)
    bx(hx - 5, hy - 5, hx + 30, hy + 70, shade(c, 0.6), 3)   # floppy ear
    # red collar
    bx(hx + 5, hy + 86, hx + 95, hy + 100, (200, 40, 50), 3)

def bus_stop(img, x, base, sign=True, bench=True):
    d = ImageDraw.Draw(img)
    d.rectangle([x - 8, base - 520, x + 8, base], fill=(90, 95, 100), outline=OUT, width=3)
    if sign:
        block(d, x - 70, base - 560, x + 70, base - 440, (40, 120, 200), 5)
        f = font(56)
        tw = d.textlength("BUS", font=f)
        d.text((x - tw / 2, base - 540), "BUS", font=f, fill=(255, 255, 255))
    if bench:
        block(d, x + 40, base - 130, x + 380, base - 100, (150, 100, 60), 4)
        block(d, x + 40, base - 210, x + 380, base - 180, (150, 100, 60), 4)
        for lx in (x + 60, x + 340):
            d.rectangle([lx, base - 100, lx + 20, base], fill=(80, 80, 85), outline=OUT, width=3)

def trees_autumn(img, t, base, seed=4):
    d = ImageDraw.Draw(img)
    rnd = random.Random(seed)
    for x in (-40, 260, 820, 1060):
        h = rnd.uniform(380, 520)
        d.rectangle([x - 22, base - h, x + 22, base], fill=(110, 70, 40), outline=OUT, width=4)
        for k in range(3):
            r = rnd.uniform(110, 150)
            cx, cy = x + rnd.uniform(-80, 80), base - h - rnd.uniform(-20, 90)
            col = rnd.choice([(230, 120, 40), (240, 170, 50), (200, 80, 40)])
            d.ellipse([cx - r, cy - r * 0.8, cx + r, cy + r * 0.8], fill=col, outline=OUT, width=4)

def leaves(img, t, n=26, seed=7):
    d = ImageDraw.Draw(img)
    rnd = random.Random(seed)
    for _ in range(n):
        x0, y0, sp = rnd.uniform(0, W), rnd.uniform(0, H), rnd.uniform(70, 140)
        y = (y0 + t * sp) % H; x = x0 + math.sin(t * 1.6 + y0) * 40
        col = rnd.choice([(230, 120, 40), (240, 170, 50), (200, 80, 40)])
        d.rectangle([x - 10, y - 7, x + 10, y + 7], fill=col, outline=OUT, width=2)

def street5(img, t, kind="autumn", stop_x=300):
    sky(img, kind)
    if kind in ("autumn", "hot"):
        g = Image.new("RGBA", img.size, (0, 0, 0, 0))
        ImageDraw.Draw(g).ellipse([700, 180, 960, 440], fill=(255, 245, 190, 200))
        img.alpha_composite(g.filter(ImageFilter.GaussianBlur(25)))
    house(img, 520, BASE - 40, 300, 260, (240, 225, 190), (170, 80, 60), lit=False, night=False)
    trees_autumn(img, t, BASE - 20) if kind != "wintry" else None
    ground(img, BASE, (140, 150, 110) if kind != "wintry" else (235, 240, 250))
    d = ImageDraw.Draw(img)
    d.rectangle([0, BASE + 170, W, BASE + 330], fill=(80, 80, 88))
    for x in range(0, W, 200):
        d.rectangle([x + 40, BASE + 240, x + 140, BASE + 256], fill=(240, 220, 120))
    bus_stop(img, stop_x, BASE + 60)

def bus(img, x, y, s=1.0, door=0.0):
    d = ImageDraw.Draw(img)
    w, h = 760 * s, 330 * s
    block(d, x - w / 2, y - h, x + w / 2, y - 40 * s, (250, 200, 50), 6)
    for i in range(5):
        wx = x - w / 2 + 40 * s + i * 135 * s
        d.rectangle([wx, y - h + 40 * s, wx + 105 * s, y - h + 140 * s], fill=(170, 215, 240), outline=OUT, width=4)
    d.rectangle([x - w / 2, y - 150 * s, x + w / 2, y - 125 * s], fill=(60, 60, 70))
    dx = x + w / 2 - 150 * s
    d.rectangle([dx, y - h + 40 * s, dx + 100 * s, y - 50 * s], fill=(60, 60, 70) if door > 0.5 else (170, 215, 240), outline=OUT, width=4)
    for wx in (x - w / 2 + 130 * s, x + w / 2 - 230 * s):
        d.ellipse([wx - 55 * s, y - 95 * s, wx + 55 * s, y + 15 * s], fill=(40, 40, 45), outline=OUT, width=5)
        d.ellipse([wx - 22 * s, y - 62 * s, wx + 22 * s, y - 18 * s], fill=(170, 170, 175))

def clock_sign(img, x, y, hh=3, mm=0, r=90):
    d = ImageDraw.Draw(img)
    clock_face(d, x, y, r, hh, mm, 6)

def heart(img, x, y, r):
    if r <= 1:
        return
    d = ImageDraw.Draw(img)
    pts = []
    for i in range(40):
        a = i / 40 * 2 * math.pi
        hx = 16 * math.sin(a) ** 3
        hy = 13 * math.cos(a) - 5 * math.cos(2 * a) - 2 * math.cos(3 * a) - math.cos(4 * a)
        pts.append((x + hx * r / 16, y - hy * r / 16))
    d.polygon(pts, fill=(230, 60, 90), outline=OUT, width=4)

# ------------------------------------------------------------------ scenes
def b_hook(img, t, T, L):
    street5(img, t, "autumn")
    leaves(img, t)
    biscuit(img, 600, BASE + 165, 1.8, t, wag=1.0)
    clock_sign(img, 830, 560, 3, 0)
    if t > at(L, 0, 0.55):
        card(img, 830, 730, 300, 100, "3:00", (40, 120, 200), 72, a=pop(t, at(L, 0, 0.55)), ang=4)
    n = min(9, int(t / max(0.1, L[0][1]) * 9) + 1)
    card(img, 290, 610, 360, 110, f"YEAR {n}", (200, 70, 50), 66, ang=-4)
    return dict(zoom=1.0 + 0.08 * ease(t / max(0.1, T)), fx=480, fy=1050)

def b_weather(img, t, T, L):
    s, e = L[0]
    k = clamp((t - s) / max(0.1, e - s))
    kinds = ["rainy", "wintry", "hot"]
    idx = min(2, int(k * 3 / 0.4)) if t > s else 0
    kind = kinds[idx]
    street5(img, t, kind)
    d = ImageDraw.Draw(img)
    if kind == "rainy":
        rnd = random.Random(2)
        for _ in range(120):
            x0, y0 = rnd.uniform(0, W), rnd.uniform(0, H)
            y = (y0 + t * 1400) % H; x = x0 - (y - y0) * 0.1
            d.line([x, y, x - 8, y + 40], fill=(210, 225, 245), width=4)
    elif kind == "wintry":
        snow(img, t, 110, seed=5)
    else:
        for i in range(3):
            yy = 980 + i * 22 + 6 * math.sin(t * 8 + i)
            d.line([380, yy, 640, yy + 10 * math.sin(t * 5 + i)], fill=(255, 240, 200), width=3)
    biscuit(img, 600, BASE + 165, 1.8, t, wag=1.0)
    lab = ["RAIN", "SNOW", "HEAT"][idx]
    card(img, 540, 560, 360, 120, lab, [(70, 100, 160), (120, 150, 200), (230, 110, 40)][idx], 80, ang=[-4, 3, -2][idx])
    if t > at(L, 0, 0.85):
        card(img, 540, 760, 520, 110, "3:00. ALWAYS.", (40, 120, 200), 64, a=pop(t, at(L, 0, 0.85)))
    return dict(zoom=1.05, fx=500, fy=1000)

def b_college(img, t, T, L):
    s1 = L[1][0]
    if t < s1:
        street5(img, t, "autumn")
        leaves(img, t)
        k = frac(t, L, 0)
        character(img, "npc1", lerp(660, 1300, ease(clamp((k - 0.35) / 0.65))), BASE + 160, 1.3, colors=ME5, arms="wave", face="sad",
                  walk=t * 10 if k > 0.35 else None)
        d = ImageDraw.Draw(img)
        sx = lerp(760, 1400, ease(clamp((k - 0.35) / 0.65)))
        block(d, sx, BASE + 60, sx + 120, BASE + 160, (120, 70, 50), 4)  # suitcase
        biscuit(img, 560, BASE + 165, 1.8, t, wag=0.4)
        card(img, 540, 560, 460, 120, "COLLEGE", (90, 60, 150), 80, a=pop(t, L[0][0] + 0.3), ang=-3)
        return dict(zoom=1.0, fx=540, fy=960)
    k = frac(t, L, 1)
    sky(img, "autdusk")
    stars(img, t, seed=3, n=int(40 * k))
    ground(img, BASE, (110, 105, 90))
    d = ImageDraw.Draw(img)
    d.rectangle([0, BASE + 170, W, BASE + 330], fill=(60, 60, 70))
    bus_stop(img, 300, BASE + 60)
    overlay(img, (20, 10, 40, int(120 * k)))
    if k < 0.7:
        biscuit(img, 600, BASE + 165, 1.8, t, wag=0.1, head_down=0.3)
    else:
        kk = (k - 0.7) / 0.3
        biscuit(img, lerp(600, -160, ease(kk)), BASE + 165, 1.6, t, sit=False, walk=t * 12, look=-1, wag=0.2)
    card(img, 540, 560, 520, 110, "UNTIL DARK", (60, 50, 110), 70, a=pop(t, s1 + 0.2), ang=3)
    return dict(zoom=1.0 + 0.1 * k, fx=440, fy=1050)

def b_call(img, t, T, L):
    s1 = L[1][0]
    sky(img, "dorm")
    d = ImageDraw.Draw(img)
    block(d, 80, 340, 460, 720, (40, 40, 70), 6)    # window at night
    stars(img, t, seed=6, n=18, ymax=700)
    d = ImageDraw.Draw(img)
    for x in range(0, W, 140):
        d.line([x, 0, x, BASE], fill=(95, 100, 135), width=4)
    ground(img, BASE, (120, 90, 70))
    block(d, 560, BASE - 260, 1000, BASE - 60, (120, 120, 170), 5)  # bed
    character(img, "npc1", 420, BASE + 120, 1.6, colors=ME5, arms="hold", face="o" if t > s1 else "smile")
    ring = 1.0 if (t < s1 and int(t * 6) % 2 == 0) else 0.6
    phone(img, 560, 880, 2.0, glow=ring, txt="MOM\ncalling")
    if t > s1:
        k = pop(t, s1 + 0.2, 0.35)
        layer = Image.new("RGBA", (520, 460), (0, 0, 0, 0))
        ld = ImageDraw.Draw(layer)
        block(ld, 10, 10, 510, 450, (255, 225, 160), 8)
        ld.rectangle([20, 330, 500, 440], fill=(140, 150, 110))
        bus_stop(layer, 150, 380)
        f = font(54)
        ld.text((280, 40), "3:00", font=f, fill=OUT)
        ld.text((250, 110), "EMPTY", font=f, fill=(200, 40, 50))
        layer.putalpha(layer.split()[3].point(lambda v: int(v * k)))
        img.alpha_composite(layer, (60, int(lerp(560, 300, k))))
    return dict(zoom=1.08 if t > s1 else 1.0, fx=560, fy=820)

def b_bus(img, t, T, L):
    k = frac(t, L, 0)
    kind = "autdusk" if k < 0.5 else "autumn"
    sky(img, kind)
    if k < 0.5:
        stars(img, t, seed=2, n=40)
        moon(img, 820, 380, 70)
    d = ImageDraw.Draw(img)
    off = (t * 900) % 480
    for i in range(-1, 4):
        x = i * 480 - off
        d.polygon([(x, BASE), (x + 240, BASE - 260), (x + 480, BASE)], fill=(110, 90, 130) if k < 0.5 else (200, 150, 90), outline=OUT)
    ground(img, BASE, (120, 120, 100))
    d = ImageDraw.Draw(img)
    d.rectangle([0, BASE + 80, W, BASE + 260], fill=(70, 70, 78))
    for x in range(0, W + 200, 200):
        xx = x - (t * 1600) % 200
        d.rectangle([xx, BASE + 160, xx + 100, BASE + 176], fill=(240, 220, 120))
    bob = 6 * math.sin(t * 9)
    bus(img, 540, BASE + 230 + bob, 1.0)
    hrs = min(11, int(k * 11.5))
    card(img, 540, 560, 520, 130, f"{hrs} HOURS", (220, 150, 40), 84, ang=-2)
    return dict(zoom=1.0, fx=540, fy=960, shake=2)

def b_bench(img, t, T, L):
    s1 = L[1][0]
    street5(img, t, "autumn")
    leaves(img, t, n=14)
    d = ImageDraw.Draw(img)
    if t < s1:
        k = frac(t, L, 0)
        bx = lerp(1500, 760, ease(clamp(k / 0.5)))
        bus(img, bx, BASE + 300, 0.9, door=1.0 if k > 0.55 else 0.0)
        if k > 0.6:
            character(img, "npc1", 760 + 220, BASE + 300, 1.3, colors=ME5, arms="down", face="o")
        clock_sign(img, 160, 520, 3, 0, 70)
        # blanket bundle on the bench (seen from a distance)
        biscuit(img, 460, BASE - 50, 1.0, t, wag=0.0, head_down=0.2)
        block(d, 380, BASE - 90, 540, BASE - 40, BLANKET, 4)
        return dict(zoom=1.0, fx=560, fy=1000)
    k = frac(t, L, 1)
    character(img, "npc1", 860, BASE + 160, 1.4, colors=MOM5, arms="down", face="smile", look=-0.4)
    biscuit(img, 470, BASE - 40, 1.25, t, wag=0.0, old=1.0, head_down=0.3)
    d = ImageDraw.Draw(img)
    block(d, 360, BASE - 110, 600, BASE - 30, BLANKET, 5)
    for i in range(4):
        d.line([380 + i * 60, BASE - 105, 380 + i * 60, BASE - 35], fill=shade(BLANKET, 0.8), width=6)
    card(img, 540, 560, 600, 110, "MOM CARRIED HIM", (150, 90, 160), 64, a=pop(t, s1 + 0.3), ang=-3)
    return dict(zoom=1.0 + 0.2 * ease(k), fx=560, fy=1000)

def b_shoe(img, t, T, L):
    sky(img, "autumn")
    g = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ImageDraw.Draw(g).ellipse([140, 500, 940, 1300], fill=(255, 240, 190, 120))
    img.alpha_composite(g.filter(ImageFilter.GaussianBlur(60)))
    ground(img, BASE, (140, 150, 110))
    d = ImageDraw.Draw(img)
    s0, e0 = L[0]
    one_wag = 1.0 if at(L, 0, 0.35) < t < at(L, 0, 0.55) else 0.0
    hd = ease(clamp((t - at(L, 0, 0.75)) / 0.6))
    # my legs + shoe from the knees down
    for lx in (620, 760):
        block(d, lx, 520, lx + 110, BASE - 30, ME5["pants"], 5)
    block(d, 600, BASE - 70, 900, BASE + 10, (240, 240, 240), 5)   # shoe
    d.rectangle([600, BASE - 10, 900, BASE + 10], fill=(70, 70, 80))
    biscuit(img, lerp(300, 330, hd), BASE + 20, 2.1, t, wag=one_wag, old=1.0, head_down=hd * 1.4)
    if hd > 0.8:
        for i, (hx, hy) in enumerate(((520, 520), (620, 430), (430, 410))):
            a = pop(t, at(L, 0, 0.85) + i * 0.15)
            heart(img, hx, hy - 30 * a, 50 * a)
    return dict(zoom=1.0 + 0.12 * hd, fx=560, fy=1000)

def b_stay(img, t, T, L):
    s1 = L[1][0]
    sky(img, "warmroom")
    d = ImageDraw.Draw(img)
    block(d, 110, 380, 470, 760, (250, 250, 240), 6)
    d.rectangle([135, 405, 445, 735], fill=(255, 200, 120))
    for x in range(560, 1000, 120):
        d.rectangle([x, 420, x + 80, 700], fill=(240, 190, 140), outline=OUT, width=3)
    ground(img, BASE, (170, 120, 80))
    d = ImageDraw.Draw(img)
    block(d, 150, BASE - 40, 930, BASE + 120, (120, 90, 150), 6)   # rug
    character(img, "npc1", 720, BASE + 60, 1.4, colors=ME5, arms="hold", face="smile", look=-0.6)
    biscuit(img, 420, BASE + 60, 1.4, t, wag=0.3, old=1.0, head_down=0.5)
    d = ImageDraw.Draw(img)
    block(d, 300, BASE - 10, 560, BASE + 60, BLANKET, 5)
    if t < s1:
        card(img, 540, 560, 560, 120, "A FEW GOOD MONTHS", (220, 150, 40), 62, a=pop(t, L[0][0] + 0.3), ang=-2)
    else:
        card(img, 540, 560, 560, 120, "EVERY SINGLE ONE", (200, 70, 90), 66, a=pop(t, s1 + 0.2), ang=3)
        glow(img, 560, 1050, 300, (255, 220, 150), 90 * pop(t, s1), 60)
    return dict(zoom=1.0 + 0.1 * ease(t / max(0.1, T)), fx=560, fy=1050)

SCENE_FN9 = {
    "n5": dict(hook=b_hook, weather=b_weather, college=b_college, call=b_call, bus=b_bus, bench=b_bench, shoe=b_shoe, stay=b_stay),
}

from scenes10 import SCENE_FN10
SCENE_FN9.update(SCENE_FN10)
