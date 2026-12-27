# Scenes for N6 (Floor 13: sickly green hallway, elevator panel, a dinner with a sister who shouldn't exist).
# Original blocky characters only.
import math, random
from PIL import Image, ImageDraw, ImageFilter
from gfx import *
from zscenes import BASE, SKIES, sky, big_text, overlay, digital
from scenes2 import card
from scenes3 import frac, pop

SKIES.update({
    "steel": ((70, 78, 82), (40, 46, 50)),
    "sickgreen": ((70, 95, 60), (40, 58, 36)),
    "morning": ((255, 232, 170), (250, 205, 140)),
})

def at(L, i, f):
    s, e = L[i]
    return s + (e - s) * f

def glow(img, x, y, r, col, a=150, blur=30):
    g = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ImageDraw.Draw(g).ellipse([x - r, y - r, x + r, y + r], fill=col + (int(a),))
    img.alpha_composite(g.filter(ImageFilter.GaussianBlur(blur)))

NAR13 = dict(shirt=(70, 110, 190), pants=(45, 45, 65), hair=(60, 40, 30), hairstyle="short")
GIRL13 = dict(shirt=(70, 110, 190), pants=(45, 45, 65), hair=(60, 40, 30), hairstyle="long")  # same colours as me
MOM13 = dict(shirt=(170, 90, 120), pants=(60, 60, 80), hair=(90, 55, 35), hairstyle="bun")
DAD13 = dict(shirt=(90, 130, 95), pants=(50, 50, 65), hair=(55, 40, 30), hairstyle="short")
GREEN = (170, 255, 150)

def flicker(t, seed=0):
    """fluorescent flicker: mostly on, brief drops."""
    v = math.sin(t * 23 + seed) + math.sin(t * 7.3 + seed * 2) * 0.8
    return 0.35 if v > 1.45 else 1.0

# ------------------------------------------------------------------ elevator panel
BTN = {}
for n in range(1, 13):
    r, c = (n - 1) // 2, (n - 1) % 2
    BTN[n] = (440 + c * 200, 1290 - r * 118)
BTN[13] = (540, 590)

def panel(img, t, lit=None, show13=1.0, glow13=1.0, press=0.0):
    sky(img, "steel")
    d = ImageDraw.Draw(img)
    for x in range(0, W, 14):
        d.line([x, 0, x, H], fill=(80, 88, 92) if (x // 14) % 3 else (62, 70, 74), width=2)
    block(d, 300, 470, 780, 1380, (150, 158, 162), 6)
    d.rectangle([330, 500, 750, 1350], outline=(110, 116, 120), width=4)
    f = font(58)
    for n in range(1, 13):
        x, y = BTN[n]
        on = lit == n
        col = (255, 230, 140) if on else (205, 210, 212)
        if on:
            glow(img, x, y, 70, (255, 220, 120), 160, 20)
            d = ImageDraw.Draw(img)
        d.ellipse([x - 46, y - 46, x + 46, y + 46], fill=(120, 125, 128), outline=OUT, width=4)
        d.ellipse([x - 36, y - 36, x + 36, y + 36], fill=col, outline=OUT, width=3)
        tw = d.textlength(str(n), font=f)
        d.text((x - tw / 2, y - 40), str(n), font=f, fill=OUT)
    if show13 > 0:
        x, y = BTN[13]
        g = glow13 * flicker(t, 3)
        if g > 0:
            glow(img, x, y, 120 + 40 * press, GREEN, 170 * g * show13, 30)
        d = ImageDraw.Draw(img)
        sq = 1 - 0.12 * press
        R = 62 * sq
        d.ellipse([x - R - 12, y - R - 12, x + R + 12, y + R + 12], fill=(90, 95, 98), outline=OUT, width=5)
        c = tuple(int(lerp(90, GREEN[i], g)) for i in range(3))
        d.ellipse([x - R, y - R, x + R, y + R], fill=c, outline=OUT, width=4)
        f2 = font(78)
        tw = d.textlength("13", font=f2)
        d.text((x - tw / 2, y - 54), "13", font=f2, fill=(20, 40, 20))
    return d

def hand(img, x, y, s=1.0):
    """blocky hand + sleeve pointing up-left, fingertip at (x, y)."""
    d = ImageDraw.Draw(img)
    poly(d, [(x + 40 * s, y + 70 * s), (x + 120 * s, y + 40 * s), (x + 420 * s, y + 600 * s), (x + 300 * s, y + 680 * s)], NAR13["shirt"], 6)
    poly(d, [(x - 10 * s, y + 10 * s), (x + 30 * s, y - 10 * s), (x + 150 * s, y + 150 * s), (x + 80 * s, y + 200 * s)], SKIN, 5)
    block(d, x + 40 * s, y + 90 * s, x + 170 * s, y + 230 * s, SKIN, 5)

def n6_hook(img, t, T, L):
    s1 = L[1][0]
    k = clamp((t - s1) / 0.6)
    panel(img, t, show13=1.0, glow13=0.5 + 0.5 * k)
    if L[0][0] - 0.1 < t < s1:
        card(img, 540, 1450, 470, 110, "12 FLOORS", (60, 70, 80), 70, a=pop(t, L[0][0]), ang=-3)
    if t > s1 + 0.4:
        card(img, 800, 470, 260, 100, "13?!", (40, 120, 50), 76, a=pop(t, s1 + 0.4), ang=6)
    z = 1.0 + 0.45 * ease(k)
    return dict(zoom=z, fx=540, fy=650, shake=3 if s1 + 0.3 < t < s1 + 0.7 else 0)

def n6_press(img, t, T, L):
    tp = at(L, 0, 0.55)
    pk = ease(clamp((t - tp + 0.25) / 0.25)) if t < tp + 0.25 else 1.0
    panel(img, t, show13=1.0, glow13=1.0 if t > tp else 0.7, press=pk)
    x, y = BTN[13]
    reach = ease(clamp(t / tp))
    hand(img, lerp(x + 400, x + 12, reach), lerp(y + 600, y + 8, reach), 1.0)
    if t > tp:
        big_text(img, "DING", 1450, 150, GREEN, a=pop(t, tp))
    return dict(zoom=1.55, fx=x + 60, fy=y + 200, shake=6 if tp < t < tp + 0.3 else 0)

# ------------------------------------------------------------------ hallway in perspective
def corridor(img, t, light=1.0):
    VX0, VY0, VX1, VY1 = 390, 560, 690, 900
    d = ImageDraw.Draw(img)
    fl = flicker(t, 1) * light
    wallc = tuple(int(c * (0.55 + 0.45 * fl)) for c in (120, 150, 95))
    d.rectangle([0, 0, W, H], fill=shade(wallc, 0.85))
    poly(d, [(0, 0), (VX0, VY0), (VX0, VY1), (0, H)], shade(wallc, 0.9), 4)
    poly(d, [(W, 0), (VX1, VY0), (VX1, VY1), (W, H)], shade(wallc, 0.8), 4)
    poly(d, [(0, 0), (W, 0), (VX1, VY0), (VX0, VY0)], shade(wallc, 0.65), 4)
    d.rectangle([VX0, VY0, VX1, VY1], fill=shade(wallc, 0.6), outline=OUT, width=4)
    carpet = tuple(int(c * (0.55 + 0.45 * fl)) for c in (120, 40, 50))
    poly(d, [(0, H), (W, H), (VX1, VY1), (VX0, VY1)], carpet, 4)
    # carpet pattern: diamonds receding
    for i in range(1, 9):
        k = (i / 9) ** 1.8
        y = lerp(VY1, H, k); half = lerp((VX1 - VX0) / 2, W / 2, k) * 0.5
        sz = lerp(8, 60, k)
        for dx in (-half, 0, half):
            cx = 540 + dx
            d.polygon([(cx, y - sz), (cx + sz, y), (cx, y + sz), (cx - sz, y)], fill=shade(carpet, 1.35))
    # doors on both walls
    for j, k in enumerate((0.18, 0.45, 0.68)):
        for side in (-1, 1):
            xa = lerp(0 if side < 0 else W, VX0 if side < 0 else VX1, k)
            xb = lerp(0 if side < 0 else W, VX0 if side < 0 else VX1, k + 0.12)
            ta, tb = lerp(0, VY0, k) + lerp(H, VY1, k) * 0, None
            top_a = lerp(0, VY0, k) + (lerp(H, VY1, k) - lerp(0, VY0, k)) * 0.28
            bot_a = lerp(H, VY1, k)
            top_b = lerp(0, VY0, k + 0.12) + (lerp(H, VY1, k + 0.12) - lerp(0, VY0, k + 0.12)) * 0.28
            bot_b = lerp(H, VY1, k + 0.12)
            poly(d, [(xa, top_a), (xb, top_b), (xb, bot_b), (xa, bot_a)], (90, 70, 55), 4)
    # ceiling light
    lx0, lx1, ly = 420, 660, 250
    on = fl > 0.6
    if on:
        glow(img, 540, ly + 20, 240, (220, 255, 190), 120, 45)
    d = ImageDraw.Draw(img)
    block(d, lx0, ly, lx1, ly + 40, (235, 255, 220) if on else (120, 130, 110), 4)
    if fl < 0.6:
        overlay(img, (10, 30, 10, 90))

def elevator_doors(img, k):
    d = ImageDraw.Draw(img)
    gap = 540 * k
    if gap < 540:
        block(d, -10, 0, 540 - gap, H, (150, 158, 162), 6)
        block(d, 540 + gap, 0, W + 10, H, (140, 148, 152), 6)

def n6_hallway(img, t, T, L):
    corridor(img, t)
    op = ease(clamp((t - 0.15) / 1.0))
    character(img, "npc1", 230, BASE + 560, 1.9, colors=NAR13, face="o", look=0.6)
    elevator_doors(img, op)
    for f0, txt, x, y, ang in ((0.5, "SAME CARPET", 640, 1150, -4), (0.75, "SAME LIGHT", 540, 420, 4)):
        if t > at(L, 0, f0):
            card(img, x, y, 60 + 34 * len(txt), 105, txt, (60, 110, 60), 60, a=pop(t, at(L, 0, f0)), ang=ang)
    return dict(zoom=1.0 + 0.12 * ease(clamp((t - 1.0) / (T - 1.0))), fx=540, fy=760)

# ------------------------------------------------------------------ apartment door
def door13(img, t, open_k=0.0, inside_light=1.0):
    d = ImageDraw.Draw(img)
    fl = flicker(t, 5)
    wallc = tuple(int(c * (0.6 + 0.4 * fl)) for c in (125, 155, 100))
    d.rectangle([0, 0, W, BASE + 80], fill=wallc)
    for y in range(120, BASE, 150):
        d.line([0, y, W, y], fill=shade(wallc, 0.92), width=5)
    ground(img, BASE + 80, (120, 40, 50))
    x0, x1, y0 = 330, 750, 420
    d.rectangle([x0 - 24, y0 - 24, x1 + 24, BASE + 80], fill=(70, 50, 40), outline=OUT, width=5)
    if open_k > 0:
        d.rectangle([x0, y0, x1, BASE + 80], fill=(255, 220, 150))
        glow(img, 540, 850, 260, (255, 210, 140), 120 * open_k, 40)
        d = ImageDraw.Draw(img)
    dw = (x1 - x0) * (1 - 0.75 * open_k)
    block(d, x0, y0, x0 + dw, BASE + 80, (150, 95, 60), 5)
    if dw > 200:
        d.rounded_rectangle([x0 + dw / 2 - 90, y0 + 70, x0 + dw / 2 + 90, y0 + 170], radius=14, fill=(230, 200, 90), outline=OUT, width=4)
        f = font(70)
        tw = d.textlength("13B", font=f)
        d.text((x0 + dw / 2 - tw / 2, y0 + 72), "13B", font=f, fill=OUT)
        d.ellipse([x0 + dw - 70, 860, x0 + dw - 36, 894], fill=(240, 200, 60), outline=OUT, width=3)
    # welcome mat (the one I have: green with a little yellow star)
    MY = -40
    poly(d, [(330, BASE + 150 + MY), (750, BASE + 150 + MY), (800, BASE + 260 + MY), (280, BASE + 260 + MY)], (60, 120, 70), 5)
    f = font(56)
    tw = d.textlength("WELCOME", font=f)
    d.text((540 - tw / 2, BASE + 165 + MY), "WELCOME", font=f, fill=(240, 230, 200))
    d.polygon([(x, y + MY - 20) for x, y in ((700, BASE + 190), (712, BASE + 215), (738, BASE + 218), (718, BASE + 234), (724, BASE + 260), (700, BASE + 246),
               (676, BASE + 260), (682, BASE + 234), (662, BASE + 218), (688, BASE + 215))], fill=(255, 220, 60))

def key(img, x, y, s=1.0, ang=0):
    layer = Image.new("RGBA", (int(260 * s), int(120 * s)), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    d.ellipse([5 * s, 15 * s, 95 * s, 105 * s], fill=(240, 200, 60), outline=OUT, width=4)
    d.ellipse([35 * s, 45 * s, 65 * s, 75 * s], fill=(0, 0, 0, 0), outline=OUT, width=3)
    d.rectangle([90 * s, 50 * s, 240 * s, 70 * s], fill=(240, 200, 60), outline=OUT, width=3)
    d.rectangle([190 * s, 70 * s, 205 * s, 95 * s], fill=(240, 200, 60), outline=OUT, width=3)
    d.rectangle([220 * s, 70 * s, 235 * s, 90 * s], fill=(240, 200, 60), outline=OUT, width=3)
    layer = layer.rotate(ang, resample=Image.BICUBIC, expand=True)
    img.alpha_composite(layer, (int(x - layer.size[0] / 2), int(y - layer.size[1] / 2)))

def n6_door(img, t, T, L):
    tk = at(L, 0, 0.6)
    op = ease(clamp((t - at(L, 0, 0.92)) / 0.6))
    door13(img, t, op)
    walk_in = ease(clamp(t / 1.0))
    character(img, "npc1", lerp(-100, 180, walk_in), BASE + 330, 1.5, colors=NAR13, walk=t * 9 if walk_in < 1 else None,
              arms="reach" if t > tk - 0.4 else "walk", face="o" if t > at(L, 0, 0.3) else "flat", look=0.5)
    if t > at(L, 0, 0.32):
        card(img, 800, BASE - 60, 320, 100, "MY MAT?!", (60, 120, 70), 62, a=pop(t, at(L, 0, 0.32)), ang=5)
    if t > tk - 0.4:
        a = ease(clamp((t - tk + 0.4) / 0.4))
        key(img, lerp(330, 640, a), 880, 1.0, ang=-90 * clamp((t - tk) / 0.3) if t > tk else 0)
    if t > tk:
        card(img, 540, 330, 520, 110, "MY KEY WORKED", (150, 95, 60), 64, a=pop(t, tk), ang=-3)
    z = 1.0 + 0.2 * ease(clamp((t - at(L, 0, 0.25)) / 1.0)) - 0.1 * op
    return dict(zoom=z, fx=560, fy=950)

# ------------------------------------------------------------------ dinner in 13B
def dining(img, t, sick=0.25):
    d = ImageDraw.Draw(img)
    wallc = (200, 170, 120)
    d.rectangle([0, 0, W, BASE], fill=wallc)
    for x in range(0, W, 120):
        d.line([x, 0, x, BASE], fill=shade(wallc, 0.93), width=6)
    ground(img, BASE, (120, 85, 60))
    # hanging lamp
    d.line([540, 0, 540, 300], fill=OUT, width=6)
    poly(d, [(440, 380), (640, 380), (590, 300), (490, 300)], (230, 190, 90), 5)
    glow(img, 540, 420, 260, (255, 220, 150), 90, 40)
    # picture frame: a family of three (me, mom, dad) — no girl
    d = ImageDraw.Draw(img)
    block(d, 760, 330, 980, 520, (150, 110, 70), 5)
    d.rectangle([785, 355, 955, 495], fill=(170, 200, 230))
    for i, (c, hx) in enumerate(((MOM13, 820), (NAR13, 870), (DAD13, 920))):
        d.rectangle([hx - 16, 430, hx + 16, 495], fill=c["shirt"])
        d.rectangle([hx - 14, 400, hx + 14, 430], fill=SKIN)
    if sick:
        overlay(img, (60, 120, 50, int(255 * sick * 0.35)))

def table_front(img, plates=4, chair=True):
    d = ImageDraw.Draw(img)
    block(d, 80, BASE - 20, 1000, BASE + 80, (150, 95, 55), 6)
    d.rectangle([110, BASE + 80, 150, BASE + 330], fill=(120, 75, 45), outline=OUT, width=4)
    d.rectangle([930, BASE + 80, 970, BASE + 330], fill=(120, 75, 45), outline=OUT, width=4)
    for i in range(plates):
        x = 200 + i * 230
        d.ellipse([x - 70, BASE - 40, x + 70, BASE], fill=(245, 245, 240), outline=OUT, width=4)

def n6_dinner(img, t, T, L):
    s1 = L[1][0]
    dining(img, t)
    k = ease(clamp((t - s1) / 0.6))
    seats = ((200, MOM13, "smile"), (430, GIRL13, "flat"), (660, DAD13, "smile"))
    for x, c, fc in seats:
        character(img, "npc1", x, BASE + 120, 1.25, colors=c, face=fc, look=0.0 if c is GIRL13 else 0.4)
    # empty chair at the right
    d = ImageDraw.Draw(img)
    block(d, 820, BASE - 260, 960, BASE - 20, (130, 80, 50), 5)
    table_front(img)
    if t > at(L, 0, 0.6):
        card(img, 200, 760, 190, 90, "MOM", (170, 90, 120), 56, a=pop(t, at(L, 0, 0.6)), ang=-5)
    if t > at(L, 0, 0.85):
        card(img, 660, 760, 190, 90, "DAD", (90, 130, 95), 56, a=pop(t, at(L, 0, 0.85)), ang=5)
    if t > at(L, 1, 0.45):
        card(img, 430, 640, 420, 110, "WHO IS SHE?", (170, 30, 40), 66, a=pop(t, at(L, 1, 0.45)), ang=-3)
    return dict(zoom=1.0 + 0.6 * k, fx=430, fy=lerp(1000, 960, k), shake=2 if k > 0 and t < s1 + 0.4 else 0)

def n6_sit(img, t, T, L):
    tsis = at(L, 0, 0.52)
    dining(img, t, sick=0.35)
    character(img, "npc1", 330, BASE + 380, 2.1, colors=MOM13, face="smile", mouth_open=int(t * 7) % 2 == 0, look=0.5, arms="wave")
    d = ImageDraw.Draw(img)
    hi = ease(clamp((t - tsis) / 0.4))
    if hi > 0:
        glow(img, 820, BASE - 80, 190, (255, 230, 150), 140 * hi, 30)
        d = ImageDraw.Draw(img)
    block(d, 730, BASE - 330, 910, BASE + 60, (130, 80, 50), 5)
    block(d, 700, BASE + 40, 940, BASE + 120, (150, 95, 55), 5)
    if t < tsis:
        bubble(img, 540, 430, "SIT DOWN, YOU'RE LATE.", 56)
    else:
        bubble(img, 540, 430, "YOUR SISTER SAVED", 56)
        bubble(img, 600, 600, "YOU A SEAT.", 56)
    if t > at(L, 0, 0.9):
        card(img, 820, 820, 310, 110, "SISTER?", (170, 30, 40), 72, a=pop(t, at(L, 0, 0.9)), ang=6)
    return dict(zoom=1.0 + 0.08 * ease(t / T), fx=540, fy=950)

def n6_run(img, t, T, L):
    s1 = L[1][0]
    if t < s1 - 0.1:
        dining(img, t, sick=0.6)
        overlay(img, (0, 0, 0, 90))
        tr = at(L, 0, 0.72)
        character(img, "npc1", 540, BASE + 700, 3.2, colors=GIRL13, face="o" if t > tr else "flat",
                  mouth_open=tr < t < tr + 0.5)
        if t > tr:
            big_text(img, "RUN.", 380, 260, (235, 40, 50), a=pop(t, tr, 0.15))
        return dict(zoom=1.0 + 0.15 * ease(t / s1), fx=540, fy=760, shake=7 if tr < t < tr + 0.3 else 0)
    tc = at(L, 1, 0.62)
    if t < tc:
        corridor(img, t * 1.7)
        k = clamp((t - s1) / (tc - s1))
        character(img, "npc1", 540 + 60 * math.sin(t * 6), lerp(980, BASE + 650, ease(k)), lerp(0.7, 2.4, k), colors=NAR13,
                  walk=t * 14, arms="walk", face="o")
        return dict(zoom=1.0, fx=540, fy=900, shake=4)
    panel(img, t, lit=12, show13=0.0)
    if t > tc + 0.15:
        card(img, 540, 1450, 470, 110, "BACK TO 12", (60, 70, 80), 70, a=pop(t, tc + 0.15), ang=-3)
    return dict(zoom=1.25, fx=640, fy=700)

# ------------------------------------------------------------------ morning kitchen
def kitchen(img, t, shadow=0.0):
    sky(img, "morning")
    d = ImageDraw.Draw(img)
    for x in range(0, W, 130):
        d.line([x, 0, x, BASE], fill=(240, 210, 150), width=6)
    ground(img, BASE, (190, 150, 110))
    # window with sun
    block(d, 90, 330, 470, 700, (250, 250, 245), 6)
    d.rectangle([115, 355, 445, 675], fill=(170, 220, 250))
    d.ellipse([300, 390, 400, 490], fill=(255, 230, 120))
    d.line([280, 355, 280, 675], fill=(250, 250, 245), width=10)
    # stairs on the right going up
    for i in range(7):
        y = BASE - i * 95
        block(d, 760 + i * 30, y - 95, 1080, y, (170, 120, 80), 4)
    if shadow > 0:
        character(img, "npc1", 990, BASE - 7 * 95 + 10, 1.0, colors=GIRL13, tint=(15, 15, 25), face="flat", alpha=shadow)

def n6_breakfast(img, t, T, L):
    s1 = L[1][0]
    sh = ease(clamp((t - at(L, 1, 0.75)) / 0.5))
    kitchen(img, t, shadow=sh)
    d = ImageDraw.Draw(img)
    block(d, 60, BASE - 10, 700, BASE + 70, (230, 230, 225), 6)
    d.rectangle([90, BASE + 70, 130, BASE + 330], fill=(200, 200, 195), outline=OUT, width=4)
    d.rectangle([630, BASE + 70, 670, BASE + 330], fill=(200, 200, 195), outline=OUT, width=4)
    character(img, "npc1", 380, BASE - 10, 1.3, colors=MOM13, face="smile", arms="hold", look=0.3)
    d = ImageDraw.Draw(img)
    for i in range(4):
        tp = at(L, 0, 0.35 + i * 0.13)
        if t > tp:
            x = 140 + i * 150
            k = pop(t, tp, 0.2)
            d.ellipse([x - 60 * k, BASE - 30, x + 60 * k, BASE + 6], fill=(255, 255, 255), outline=OUT, width=4)
    if t > at(L, 0, 0.9):
        card(img, 590, 1080, 150, 110, "4", (170, 30, 40), 90, a=pop(t, at(L, 0, 0.9)), ang=6)
    if s1 < t < at(L, 1, 0.72):
        bubble(img, 520, 520, "YOUR SISTER WILL BE", 54)
        bubble(img, 560, 690, "DOWN IN A MINUTE.", 54)
    if t > s1:
        k = ease(clamp((t - at(L, 1, 0.72)) / 0.8))
        return dict(zoom=1.0 + 0.55 * k, fx=lerp(540, 930, k), fy=lerp(950, 650, k))
    return dict(zoom=1.0 + 0.06 * ease(t / max(0.1, s1)), fx=420, fy=1000)

SCENE_FN8 = {
    "n6": dict(hook=n6_hook, press=n6_press, hallway=n6_hallway, door=n6_door, dinner=n6_dinner, sit=n6_sit, run=n6_run,
               breakfast=n6_breakfast),
}

from scenes9 import SCENE_FN9
SCENE_FN8.update(SCENE_FN9)
