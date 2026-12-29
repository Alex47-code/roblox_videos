# Scenes for N7 Grade Powers (bright yellow/blue school, talking furniture) and
# N9 The Lie Counter (warm morning kitchen, floating lie numbers). Original blocky characters only.
import math, random
from PIL import Image, ImageDraw, ImageFilter
from gfx import *
from zscenes import BASE, SKIES, sky, overlay
from scenes2 import card
from scenes3 import frac, pop, sparkle
from scenes6 import phone
from scenes8 import glow, at

SKIES.update({
    "school": ((255, 236, 150), (255, 214, 90)),
    "bluesky": ((70, 150, 245), (190, 225, 255)),
    "sunrise": ((255, 214, 160), (255, 240, 215)),
    "kitchen9": ((250, 220, 170), (240, 195, 140)),
    "evening9": ((120, 110, 160), (240, 180, 140)),
})

YEL = (255, 205, 60)
BLU = (50, 110, 210)
ME7 = dict(shirt=(60, 120, 220), pants=(40, 50, 80), hair=(170, 90, 40), hairstyle="short")
AKID = dict(shirt=(250, 90, 90), pants=(50, 50, 80), hair=(30, 25, 25), hairstyle="pony")
BKID = dict(shirt=(80, 200, 120), pants=(50, 60, 90), hair=(110, 70, 40), hairstyle="short")
CKID = dict(shirt=(190, 120, 230), pants=(60, 50, 90), hair=(230, 200, 120), hairstyle="pigtails")
WOOD = (196, 140, 80)

# ------------------------------------------------------------------ N7 helpers
def school_room(img, t, board="", wall=(255, 228, 120)):
    sky(img, "school")
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, W, BASE], fill=wall)
    for y in range(0, BASE, 160):
        d.line([0, y, W, y], fill=shade(wall, 0.95), width=3)
    block(d, 160, 300, 920, 690, (40, 90, 70), 7)         # chalkboard
    d.rectangle([150, 690, 930, 715], fill=(170, 120, 70), outline=OUT, width=3)
    if board:
        f = font(96 if len(board) < 12 else 74)
        for i, ln in enumerate(board.split("\n")):
            tw = d.textlength(ln, font=f)
            d.text((540 - tw / 2, 420 + i * 110 - 50 * (board.count("\n"))), ln, font=f, fill=(240, 240, 230))
    # clock
    d.ellipse([920, 120, 1040, 240], fill=(255, 255, 255), outline=OUT, width=5)
    a = t * 0.8
    d.line([980, 180, 980 + 40 * math.sin(a), 180 - 40 * math.cos(a)], fill=OUT, width=5)
    ground(img, BASE, (205, 160, 110))

def eyes(d, x, y, s, look=0, closed=False):
    for side in (-1, 1):
        ex = x + side * 18 * s + look * 6 * s
        if closed:
            d.line([ex - 9 * s, y, ex + 9 * s, y], fill=OUT, width=max(2, int(5 * s)))
        else:
            d.rounded_rectangle([ex - 6 * s, y - 10 * s, ex + 6 * s, y + 8 * s], radius=4 * s, fill=OUT)

def mouth(d, x, y, s, kind="smile", talk=0.0):
    if talk > 0:
        h = 6 + 12 * abs(math.sin(talk * 14))
        d.ellipse([x - 12 * s, y - 2 * s, x + 12 * s, y + h * s], fill=(90, 20, 30), outline=OUT, width=3)
    elif kind == "smile":
        d.arc([x - 20 * s, y - 16 * s, x + 20 * s, y + 8 * s], 20, 160, fill=OUT, width=max(2, int(5 * s)))
    elif kind == "sad":
        d.arc([x - 18 * s, y, x + 18 * s, y + 20 * s], 200, 340, fill=OUT, width=max(2, int(5 * s)))
    else:
        d.line([x - 14 * s, y, x + 14 * s, y], fill=OUT, width=max(2, int(5 * s)))

def chair(img, x, y, s=1.0, face="smile", talk=0.0, tag=True, hop=0.0, look=0):
    """blocky red school chair with a friendly face on the backrest, feet at (x, y)."""
    d = ImageDraw.Draw(img)
    y = y - hop
    col = (220, 70, 60)
    for lx in (-70, 50):
        block(d, x + lx * s, y - 150 * s, x + (lx + 20) * s, y, (80, 80, 90), 3)
    block(d, x - 85 * s, y - 175 * s, x + 85 * s, y - 145 * s, col, 4)      # seat
    block(d, x - 80 * s, y - 360 * s, x + 80 * s, y - 210 * s, col, 4)      # backrest
    d.rectangle([x - 60 * s, y - 210 * s, x - 45 * s, y - 175 * s], fill=(80, 80, 90), outline=OUT, width=3)
    d.rectangle([x + 45 * s, y - 210 * s, x + 60 * s, y - 175 * s], fill=(80, 80, 90), outline=OUT, width=3)
    eyes(d, x, y - 305 * s, s, look)
    mouth(d, x, y - 260 * s, s, face, talk)
    if tag:
        f = font(int(30 * s))
        tw = d.textlength("GARY", font=f)
        d.rounded_rectangle([x - tw / 2 - 10 * s, y - 140 * s, x + tw / 2 + 10 * s, y - 100 * s], radius=8 * s, fill=(255, 255, 255), outline=OUT, width=3)
        d.text((x - tw / 2, y - 141 * s), "GARY", font=f, fill=OUT)

def desk(img, x, y, s=1.0, face="smile", talk=0.0, closed=False, paper=True, look=0):
    """school desk with a face on its front panel, feet at (x, y)."""
    d = ImageDraw.Draw(img)
    for lx in (-150, 120):
        block(d, x + lx * s, y - 170 * s, x + (lx + 30) * s, y, (90, 90, 100), 3)
    block(d, x - 170 * s, y - 220 * s, x + 170 * s, y - 180 * s, WOOD, 5)
    block(d, x - 140 * s, y - 180 * s, x + 140 * s, y - 70 * s, shade(WOOD, 0.85), 4)
    eyes(d, x, y - 145 * s, s, look, closed)
    mouth(d, x, y - 105 * s, s, face, talk)
    if paper:
        d.polygon([(x - 60 * s, y - 222 * s), (x + 50 * s, y - 230 * s), (x + 60 * s, y - 220 * s), (x - 50 * s, y - 214 * s)], fill=(255, 255, 255), outline=OUT)

def sharpener(img, x, y, s=1.0, talk=0.0):
    d = ImageDraw.Draw(img)
    block(d, x - 70 * s, y - 120 * s, x + 70 * s, y, (150, 160, 175), 4)
    d.ellipse([x + 30 * s, y - 80 * s, x + 60 * s, y - 50 * s], fill=OUT)            # hole
    d.line([x - 70 * s, y - 60 * s, x - 120 * s, y - 100 * s], fill=OUT, width=int(8 * s))  # crank
    d.ellipse([x - 132 * s, y - 112 * s, x - 108 * s, y - 88 * s], fill=(220, 60, 60), outline=OUT, width=3)
    eyes(d, x - 10 * s, y - 85 * s, s * 0.8)
    mouth(d, x - 10 * s, y - 45 * s, s * 0.8, "flat", talk)

def test_paper(img, x, y, s, grade, col, ang=0, a=1.0):
    layer = Image.new("RGBA", (int(340 * s), int(430 * s)), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    d.rectangle([10 * s, 10 * s, 330 * s, 420 * s], fill=(255, 255, 250), outline=OUT, width=5)
    for i in range(7):
        d.line([40 * s, (70 + i * 45) * s, 300 * s, (70 + i * 45) * s], fill=(170, 190, 220), width=4)
    f = font(int(170 * s if len(grade) < 3 else 110 * s))
    tw = d.textlength(grade, font=f)
    d.ellipse([170 * s - 130 * s, 120 * s, 170 * s + 130 * s, 380 * s], outline=col, width=int(10 * s))
    d.text((170 * s - tw / 2, 130 * s if len(grade) < 3 else 180 * s), grade, font=f, fill=col)
    if ang:
        layer = layer.rotate(ang, resample=Image.BICUBIC, expand=True)
    if a < 1:
        layer.putalpha(layer.split()[3].point(lambda v: int(v * a)))
    img.alpha_composite(layer, (int(x - layer.size[0] / 2), int(y - layer.size[1] / 2)))

def speed_lines(img, y0, y1, t, col=(255, 255, 255), n=14):
    d = ImageDraw.Draw(img)
    rnd = random.Random(5)
    for i in range(n):
        yy = rnd.uniform(y0, y1)
        x = (rnd.uniform(0, W) + t * 2600) % (W + 400) - 400
        d.line([x, yy, x + rnd.uniform(120, 300), yy], fill=col, width=6)

def clouds(img, t, seed=2, n=6, speed=60):
    d = ImageDraw.Draw(img)
    rnd = random.Random(seed)
    for i in range(n):
        x = (rnd.uniform(0, W + 400) + t * speed * rnd.uniform(0.6, 1.4)) % (W + 400) - 200
        y = rnd.uniform(150, 1100)
        s = rnd.uniform(0.7, 1.4)
        for dx, dy, r in ((0, 0, 70), (70, -20, 85), (150, 0, 65)):
            d.ellipse([x + (dx - r) * s, y + (dy - r * 0.7) * s, x + (dx + r) * s, y + (dy + r * 0.7) * s], fill=(255, 255, 255))

def hallway7(img, t):
    sky(img, "school")
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, W, BASE], fill=(170, 210, 250))
    for i, x in enumerate(range(-40, W, 150)):
        block(d, x, 420, x + 130, BASE - 10, [BLU, YEL, (240, 120, 80)][i % 3], 5)   # lockers
        d.rectangle([x + 95, 760, x + 110, 840], fill=OUT)
        for j in range(3):
            d.line([x + 30, 460 + j * 25, x + 100, 460 + j * 25], fill=OUT, width=3)
    ground(img, BASE, (210, 200, 180))

def school_ext(img, t, base=1500):
    d = ImageDraw.Draw(img)
    block(d, 200, base - 380, 880, base, (230, 110, 80), 6)
    block(d, 420, base - 520, 660, base - 380, (230, 110, 80), 6)
    poly(d, [(400, base - 520), (540, base - 640), (680, base - 520)], (60, 90, 170), 5)
    for x in (260, 380, 620, 740):
        for y in (base - 330, base - 200):
            block(d, x, y, x + 80, y + 80, (180, 220, 250), 4)
    block(d, 500, base - 150, 580, base, (120, 70, 40), 4)
    f = font(46)
    tw = d.textlength("SCHOOL", font=f)
    d.text((540 - tw / 2, base - 470), "SCHOOL", font=f, fill=(255, 255, 255), stroke_width=3, stroke_fill=OUT)
    d.rectangle([0, base, W, H], fill=(110, 190, 90))
    d.line([0, base, W, base], fill=OUT, width=4)

# ------------------------------------------------------------------ N7 scenes
def g7_hook(img, t, T, L):
    school_room(img, t, "" if t < 3.5 else "SCORE =\nSUPERPOWER")
    grades = [("A", (40, 170, 80), 210), ("B", BLU, 420), ("C", (150, 90, 200), 660), ("F", (220, 40, 40), 870)]
    for i, (g, c, x) in enumerate(grades):
        k = 1.0 if i == 0 else pop(t, 0.2 + i * 0.35)
        if k > 0:
            card(img, x, 900 - 20 * math.sin(t * 4 + i), 170, 170, g, c, 120, a=k, ang=(-6, 4, -3, 7)[i])
    character(img, "npc1", 540, BASE + 140, 1.5, colors=ME7, arms="hold", face="o" if t > 2.2 else "smile")
    test_paper(img, 540, BASE - 130, 0.55, "?", (220, 40, 40))
    return dict(zoom=1.0 + 0.07 * ease(t / T), fx=540, fy=950)

def g7_powers(img, t, T, L):
    s1 = L[1][0]
    if t < s1:
        sky(img, "bluesky")
        clouds(img, t)
        d = ImageDraw.Draw(img)
        ground(img, BASE + 150, (110, 190, 90))
        k = frac(t, L, 0)
        if k < 0.5:   # A = flying
            kk = k / 0.5
            character(img, "npc1", lerp(-150, 1250, kk), 900 - 200 * math.sin(kk * math.pi), 1.2, colors=AKID, arms="up", face="smile")
            card(img, 540, 330, 380, 130, "A = FLY", (40, 170, 80), 80, a=pop(t, L[0][0]), ang=-4)
        else:          # B = super speed
            kk = (k - 0.5) / 0.5
            speed_lines(img, BASE - 200, BASE + 100, t, (255, 255, 255))
            x = lerp(-200, 1300, ease(kk))
            for j in range(4):
                character(img, "npc1", x - j * 90, BASE + 120, 1.2, colors=BKID, walk=t * 30, arms="walk", alpha=1.0 if j == 0 else 0.22)
            card(img, 540, 330, 460, 130, "B = SPEED", BLU, 80, a=pop(t, at(L, 0, 0.5)), ang=3)
        return dict(zoom=1.04, fx=540, fy=900)
    # C = invisible only when nobody looks
    school_room(img, t, "")
    k = frac(t, L, 1)
    watching = 0.25 < k < 0.7
    character(img, "npc1", 300, BASE + 120, 1.3, colors=CKID, face="flat", alpha=1.0 if watching else 0.15)
    character(img, "npc1", 800, BASE + 120, 1.3, colors=ME7, face="o" if watching else "smile", look=-0.8 if watching else 0.8)
    if watching:
        d = ImageDraw.Draw(img)
        d.line([720, 790, 380, 880], fill=(255, 255, 255), width=5)
    card(img, 540, 330, 420, 130, "C = ???", (150, 90, 200), 80, a=pop(t, s1 + 0.1), ang=-3)
    if t > at(L, 1, 0.78):
        card(img, 540, 560, 500, 130, "USELESS", (120, 120, 130), 86, a=pop(t, at(L, 1, 0.78)), ang=5)
    return dict(zoom=1.05, fx=540, fy=950)

def g7_f(img, t, T, L):
    school_room(img, t, "")
    k = frac(t, L, 0)
    character(img, "npc1", 330, BASE + 140, 1.5, colors=ME7, arms="hold", face="sad" if k < 0.55 else "o")
    test_paper(img, 330, BASE - 230, 0.75 + 0.15 * pop(t, 0.2), "F", (220, 40, 40), ang=-5)
    if k > 0.5:
        chair(img, 800, BASE + 250, 1.3, talk=t if k < 0.85 else 0.0, tag=False, hop=20 * abs(math.sin(t * 6)))
        from gfx import bubble
        bubble(img, 790, 680, "hi!", 80)
    card(img, 540, 330, 620, 130, "F = TALK TO FURNITURE", (220, 40, 40), 54, a=pop(t, at(L, 0, 0.45)), ang=-3)
    return dict(zoom=1.0 + 0.06 * k, fx=540, fy=950)

def g7_laugh(img, t, T, L):
    s1 = L[1][0]
    if t < s1:
        school_room(img, t, "HA HA HA")
        k = frac(t, L, 0)
        for i, (x, c) in enumerate(((180, AKID), (400, BKID), (680, CKID), (900, AKID))):
            up = 0 if k < 0.45 or c is not AKID else ease((k - 0.45) / 0.55) * 900
            character(img, "npc1", x, BASE + 120 - up, 1.05, colors=c, face="smile", mouth_open=int(t * 6 + i) % 2 == 0,
                      arms="up" if up > 0 else "down")
        if k > 0.45:
            card(img, 540, 1460, 440, 120, "LUNCH →", (40, 170, 80), 70, a=pop(t, at(L, 0, 0.5)), ang=3)
        return dict(zoom=1.03, fx=540, fy=900)
    hallway7(img, t)
    k = frac(t, L, 1)
    x = lerp(180, 640, k)
    character(img, "npc1", x, BASE + 120, 1.35, colors=ME7, walk=t * 9, arms="walk", face="flat")
    chair(img, x + 260, BASE + 120, 1.0, face="smile", hop=25 * abs(math.sin(t * 9)), look=-1)
    card(img, 540, 330, 520, 130, "MEET GARY", (220, 70, 60), 80, a=pop(t, at(L, 1, 0.45)), ang=-4)
    return dict(zoom=1.03, fx=540, fy=1000)

def g7_exams(img, t, T, L):
    s1 = L[1][0]
    school_room(img, t, "EXAM WEEK" if t < s1 else "40 YEARS")
    k = frac(t, L, 0) if t < s1 else 1.0
    for row, (y, s) in enumerate(((BASE - 20, 0.8), (BASE + 170, 1.05))):
        for i, x in enumerate((200, 540, 880) if row == 0 else (260, 820)):
            awake = t > at(L, 0, 0.6)
            desk(img, x, y, s, face="smile" if awake else "flat", closed=not awake, look=(1 if x < 540 else -1) if awake else 0)
    if t > s1:
        # paper stack grows: forty years of tests
        d = ImageDraw.Draw(img)
        n = int(1 + 24 * frac(t, L, 1))
        for i in range(n):
            yy = 1680 - i * 12
            d.rectangle([420 + (i % 3) * 6, yy, 660 + (i % 3) * 6, yy + 10], fill=(255, 255, 250), outline=OUT, width=2)
        card(img, 540, 1060, 460, 120, f"{1985 + int(40 * frac(t, L, 1))}", BLU, 80, ang=4)
    return dict(zoom=1.0 + 0.05 * ease(t / T), fx=540, fy=1050)

def g7_help(img, t, T, L):
    s1 = L[1][0]
    school_room(img, t, "Q12 = ?")
    character(img, "npc1", 430, BASE + 20, 1.25, colors=ME7, arms="hold", face="flat" if t < s1 else "o")
    desk(img, 430, BASE + 160, 1.05, talk=t if t < at(L, 0, 0.5) else 0.0, look=-1)
    chair(img, 820, BASE + 160, 0.9, talk=t if at(L, 0, 0.5) < t < s1 else 0.0, look=-1)
    from gfx import bubble
    if t < at(L, 0, 0.5):
        bubble(img, 470, 820, "B... then C...", 56)
    elif t < s1:
        bubble(img, 760, 760, "breathe in...", 56)
        r = 40 + 25 * math.sin(t * 3)
        d = ImageDraw.Draw(img)
        d.ellipse([430 - r, 560 - r, 430 + r, 560 + r], outline=(255, 255, 255), width=5)
    else:
        sharpener(img, 230, BASE + 0, 1.1, talk=t)
        bubble(img, 330, 760, "Q12 = TRICK!", 64, col=(255, 230, 120))
    return dict(zoom=1.04, fx=540, fy=1000)

def g7_score(img, t, T, L):
    school_room(img, t, "SCHOOL RECORD")
    k = pop(t, 0.3, 0.4)
    test_paper(img, 540, 900, 0.6 + 0.7 * k, "A+", (40, 170, 80), ang=-4 * k)
    if t > 1.0:
        sparkle(img, 540, 900, t, n=22, seed=3, r=420)
        card(img, 540, 1250, 380, 130, "100%", (40, 170, 80), 96, a=pop(t, 1.0), ang=4)
    for i, x in enumerate((150, 930)):
        character(img, "npc1", x, BASE + 150, 1.0, colors=(AKID, BKID)[i], face="o", look=0.7 if i == 0 else -0.7)
    return dict(zoom=1.0 + 0.05 * ease(t / T), fx=540, fy=950, shake=3 if 0.3 < t < 0.7 else 0)

def g7_fly(img, t, T, L):
    s1 = L[1][0]
    sky(img, "bluesky")
    clouds(img, t, seed=4, speed=120)
    if t < s1:
        school_ext(img, t, 1700)
        k = frac(t, L, 0)
        character(img, "npc1", 540, lerp(1500, 850, ease(k)) + 20 * math.sin(t * 3), 1.4, colors=ME7, arms="up", face="smile")
        card(img, 540, 330, 460, 130, "POWER: FLY", (40, 170, 80), 76, a=pop(t, at(L, 0, 0.5)), ang=-3)
        return dict(zoom=1.02, fx=540, fy=1000)
    school_ext(img, t, 1750)
    character(img, "npc1", 560, 760 + 20 * math.sin(t * 3), 1.3, colors=ME7, arms="up", face="sad", look=0.4)
    chair(img, 760, 1760, 0.55, face="sad")
    from gfx import bubble
    bubble(img, 760, 1420, "bye...", 50)
    return dict(zoom=1.0 + 0.06 * frac(t, L, 1), fx=600, fy=1100)

# ------------------------------------------------------------------ N9 helpers
MOM9 = dict(shirt=(110, 160, 200), pants=(70, 70, 90), hair=(120, 75, 45), hairstyle="bun")
ME9 = dict(shirt=(240, 170, 80), pants=(70, 80, 120), hair=(90, 55, 35), hairstyle="long")
BRO9 = dict(shirt=(90, 190, 120), pants=(60, 70, 110), hair=(90, 55, 35), hairstyle="short")
AVA9 = dict(shirt=(230, 110, 150), pants=(60, 60, 100), hair=(40, 30, 30), hairstyle="pigtails")

def lie_tag(img, x, y, n, s=1.0, col=None, a=1.0, flip=0.0):
    """floating glowing number badge above someone's head."""
    txt = str(n)
    col = col or ((90, 210, 120) if n == 0 else ((240, 190, 60) if n < 10 else (240, 80, 70)))
    glow(img, x, y, 70 * s, col, 110 * a, 22)
    layer = Image.new("RGBA", (int(240 * s), int(150 * s)), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    f = font(int(84 * s))
    tw = d.textlength(txt, font=f)
    bw = tw + 50 * s
    d.rounded_rectangle([120 * s - bw / 2, 15 * s, 120 * s + bw / 2, 130 * s], radius=26 * s, fill=(255, 255, 255, 230), outline=col, width=int(7 * s))
    d.text((120 * s - tw / 2, 18 * s), txt, font=f, fill=col)
    if flip:
        sq = max(0.05, abs(math.cos(flip * math.pi)))
        layer = layer.resize((layer.size[0], max(1, int(layer.size[1] * sq))))
    if a < 1:
        layer.putalpha(layer.split()[3].point(lambda v: int(v * a)))
    img.alpha_composite(layer, (int(x - layer.size[0] / 2), int(y - layer.size[1] / 2)))

def head_y(y, s):
    return y - 380 * s

def kitchen9(img, t, light=1.0):
    sky(img, "kitchen9")
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, W, BASE], fill=(250, 225, 180))
    for x in range(0, W, 90):
        d.line([x, 760, x, BASE - 200], fill=(240, 210, 165), width=3)
    # window with morning sun beam
    block(d, 600, 260, 980, 640, (255, 255, 250), 6)
    d.rectangle([625, 285, 955, 615], fill=(255, 225, 150))
    d.ellipse([720, 360, 860, 500], fill=(255, 245, 200))
    d.line([790, 285, 790, 615], fill=(255, 255, 250), width=10)
    d.line([625, 450, 955, 450], fill=(255, 255, 250), width=10)
    beam = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ImageDraw.Draw(beam).polygon([(625, 615), (955, 615), (700, BASE + 250), (150, BASE + 250)], fill=(255, 240, 190, int(70 * light)))
    img.alpha_composite(beam.filter(ImageFilter.GaussianBlur(20)))
    d = ImageDraw.Draw(img)
    # counter and fridge
    block(d, 0, BASE - 260, 520, BASE - 30, (120, 170, 160), 5)
    block(d, 0, BASE - 290, 540, BASE - 255, (240, 240, 235), 4)
    block(d, 60, 300, 300, BASE - 300, (230, 235, 240), 5)
    d.line([80, 640, 280, 640], fill=OUT, width=4)
    d.rectangle([260, 500, 272, 600], fill=(150, 150, 160))
    # mug and plant
    block(d, 380, BASE - 360, 440, BASE - 290, (230, 110, 90), 4)
    block(d, 860, 640, 960, 700, (200, 120, 70), 4)
    for i in range(5):
        d.ellipse([870 + i * 15, 570 - (i % 2) * 30, 920 + i * 15, 650 - (i % 2) * 30], fill=(90, 170, 90), outline=OUT, width=3)
    ground(img, BASE, (200, 165, 125))

def street9(img, t):
    sky(img, "sunrise")
    d = ImageDraw.Draw(img)
    for i, (x, w, h, c) in enumerate(((-20, 300, 700, (240, 170, 140)), (300, 260, 820, (170, 200, 230)), (580, 280, 640, (250, 210, 130)), (880, 260, 760, (190, 170, 220)))):
        block(d, x, BASE - h, x + w, BASE, c, 5)
        for wy in range(BASE - h + 60, BASE - 120, 140):
            for wx in range(x + 40, x + w - 60, 100):
                block(d, wx, wy, wx + 60, wy + 80, (255, 245, 210), 3)
    ground(img, BASE, (170, 170, 175))

# ------------------------------------------------------------------ N9 scenes
def l9_hook(img, t, T, L):
    street9(img, t)
    people = [(160, AVA9, 3, 0.95), (420, BRO9, 12, 1.0), (680, MOM9, 0, 1.05), (920, dict(shirt=(150, 150, 160), pants=(60, 60, 70), hair=(30, 30, 30), hairstyle="short"), 27, 1.0)]
    for i, (x, c, n, s) in enumerate(people):
        y = BASE + 130
        character(img, "npc1", x, y, s, colors=c, walk=t * 6 + i if i % 2 else None, arms="walk" if i % 2 else "down", face="smile")
        k = 1.0 if i == 0 else pop(t, 0.15 + i * 0.3)
        if k > 0:
            lie_tag(img, x, head_y(y, s) + 20 * math.sin(t * 2 + i), n, 1.0, a=k)
    if t > L[1][0]:
        card(img, 540, 1720, 560, 130, "= LIES TODAY", (200, 90, 70), 78, a=pop(t, L[1][0] + 0.2), ang=-3)
    return dict(zoom=1.0 + 0.06 * ease(t / T), fx=540, fy=950)

def l9_friends(img, t, T, L):
    s1 = L[1][0]
    if t < s1:
        street9(img, t)
        character(img, "npc1", 540, BASE + 150, 1.6, colors=AVA9, face="smile", arms="wave", walk=t * 3)
        lie_tag(img, 540, head_y(BASE + 150, 1.6) + 15 * math.sin(t * 2), 0, 1.2)
        card(img, 540, 330, 360, 120, "AVA", (230, 110, 150), 84, a=pop(t, 0.2), ang=-4)
        card(img, 540, 1720, 480, 110, "ALWAYS ZERO", (60, 160, 90), 66, a=pop(t, at(L, 0, 0.6)), ang=3)
        return dict(zoom=1.03, fx=540, fy=950)
    kitchen9(img, t)
    k = frac(t, L, 1)
    n = min(50, int(37 + 14 * k))
    character(img, "npc1", 540, BASE + 150, 1.4, colors=BRO9, face="smile", mouth_open=int(t * 7) % 2 == 0, arms="hold")
    d = ImageDraw.Draw(img)
    block(d, 420, BASE - 160, 660, BASE - 90, (240, 240, 235), 5)          # cereal bowl
    lie_tag(img, 540, head_y(BASE + 150, 1.4) + 10 * math.sin(t * 9), n, 1.2, flip=(t * 7) % 1 * 0.3)
    card(img, 540, 330, 520, 120, "LITTLE BROTHER", (80, 160, 110), 66, a=pop(t, s1 + 0.1), ang=4)
    card(img, 540, 1720, 520, 110, "BEFORE BREAKFAST", (220, 120, 60), 60, a=pop(t, at(L, 1, 0.6)), ang=-3)
    return dict(zoom=1.03, fx=540, fy=950)

def l9_mom(img, t, T, L):
    kitchen9(img, t)
    character(img, "npc1", 540, BASE + 150, 1.6, colors=MOM9, face="smile", arms="hold")
    lie_tag(img, 540, head_y(BASE + 150, 1.6) + 10 * math.sin(t * 2), 1, 1.3, col=(240, 190, 60))
    k = frac(t, L, 0)
    if k > 0.35:
        days = int(1 + 364 * ease((k - 0.35) / 0.6))
        card(img, 540, 1720, 520, 130, f"DAY {days}: 1", (110, 160, 200), 80, ang=-3)
    return dict(zoom=1.0 + 0.08 * ease(t / T), fx=540, fy=800)

def l9_wonder(img, t, T, L):
    sky(img, "evening9")
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, W, BASE], fill=(170, 150, 190))
    block(d, 600, 300, 960, 640, (60, 60, 110), 6)
    from gfx import stars
    ground(img, BASE, (140, 110, 120))
    block(d, 80, BASE - 220, 760, BASE - 60, (240, 200, 210), 5)   # bed
    character(img, "npc1", 360, BASE + 100, 1.4, colors=ME9, face="flat", look=0.6)
    from gfx import bubble
    bubble(img, 600, 520, "what's the 1?", 66)
    lie_tag(img, 760, 760 + 12 * math.sin(t * 2), 1, 1.0, col=(240, 190, 60), a=0.85)
    return dict(zoom=1.0 + 0.05 * ease(t / T), fx=500, fy=900)

def l9_phone(img, t, T, L):
    kitchen9(img, t, light=0.6)
    s1 = L[1][0]
    # mom at the window, back half-turned, on the phone
    character(img, "npc1", 720, BASE + 140, 1.45, colors=MOM9, face="flat" if t < s1 else "sad", arms="hold", look=0.9)
    phone(img, 790, BASE - 230, 0.9, glow=0.5)
    lie_tag(img, 720, head_y(BASE + 140, 1.45) + 10 * math.sin(t * 2), 0, 1.0)
    # me peeking from the doorway on the left
    d = ImageDraw.Draw(img)
    d.rectangle([0, 300, 170, BASE], fill=(150, 120, 90), outline=OUT, width=5)
    character(img, "npc1", 140, BASE + 130, 1.2, colors=ME9, face="o", look=0.9)
    if t > s1:
        from gfx import bubble
        words = ["okay.", "okay.", "I understand."]
        n = min(3, int(frac(t, L, 1) * 3.2) + 1)
        bubble(img, 720, 600, " ".join(words[:n]), 56)
    return dict(zoom=1.0 + 0.08 * ease(t / T), fx=600, fy=1000)

def l9_ask(img, t, T, L):
    kitchen9(img, t, light=0.7)
    character(img, "npc1", 720, BASE + 140, 1.45, colors=MOM9, face="flat", arms="down", look=-0.8)
    lie_tag(img, 720, head_y(BASE + 140, 1.45) + 10 * math.sin(t * 2), 0, 1.0)
    character(img, "npc1", 330, BASE + 140, 1.25, colors=ME9, face="sad", look=0.8)
    if t > at(L, 0, 0.45):
        from gfx import bubble
        bubble(img, 360, 700, "Mom, are you okay?", 56)
    return dict(zoom=1.04, fx=540, fy=1000)

def l9_fine(img, t, T, L):
    kitchen9(img, t, light=0.8)
    k = frac(t, L, 0)
    character(img, "npc1", 540, BASE + 170, 1.9, colors=MOM9, face="smile", arms="down")
    lie_tag(img, 540, head_y(BASE + 170, 1.9) + 10 * math.sin(t * 2), 0, 1.3)
    return dict(zoom=1.0 + 0.1 * ease(t / T), fx=540, fy=700)

def l9_number(img, t, T, L):
    kitchen9(img, t, light=0.5)
    flip_t = at(L, 0, 0.72)
    character(img, "npc1", 540, BASE + 380, 2.4, colors=MOM9, face="smile", arms="down")
    if t < flip_t - 0.3:
        lie_tag(img, 540, 380, 0, 2.6)
    elif t < flip_t + 0.3:
        f = (t - (flip_t - 0.3)) / 0.6
        lie_tag(img, 540, 380, 0 if f < 0.5 else 1, 2.6, col=(90, 210, 120) if f < 0.5 else (240, 190, 60), flip=f)
    else:
        lie_tag(img, 540, 380, 1, 2.6 + 0.15 * pop(t, flip_t + 0.3), col=(240, 190, 60))
        overlay(img, (40, 20, 60, int(60 * pop(t, flip_t + 0.3, 0.6))))
    return dict(zoom=1.0 + 0.12 * ease(t / T), fx=540, fy=700, shake=3 if abs(t - flip_t) < 0.2 else 0)

def l9_hug(img, t, T, L):
    kitchen9(img, t, light=1.0)
    k = frac(t, L, 0)
    close = ease(clamp(k / 0.6))
    character(img, "npc1", lerp(760, 610, close), BASE + 150, 1.9, colors=MOM9, face="smile" if close > 0.9 else "flat", arms="reach" if close > 0.5 else "down", look=-0.8)
    character(img, "npc1", lerp(300, 470, close), BASE + 150, 1.6, colors=ME9, face="sad" if close < 0.9 else "smile", arms="reach" if close > 0.5 else "down", look=0.8)
    lie_tag(img, lerp(760, 610, close), head_y(BASE + 150, 1.9) + 10 * math.sin(t * 2), 1, 0.9, col=(240, 190, 60), a=0.8)
    if k > 0.6:
        glow(img, 540, 900, 300, (255, 220, 160), 90 * pop(t, at(L, 0, 0.6), 1.0), 60)
    return dict(zoom=1.0 + 0.1 * ease(t / T), fx=540, fy=950)

SCENE_FN10 = {
    "n7": dict(hook=g7_hook, powers=g7_powers, f=g7_f, laugh=g7_laugh, exams=g7_exams, help=g7_help, score=g7_score, fly=g7_fly),
    "n9": dict(hook=l9_hook, friends=l9_friends, mom=l9_mom, wonder=l9_wonder, phone=l9_phone, ask=l9_ask, fine=l9_fine,
               number=l9_number, hug=l9_hug),
}

from scenes11 import SCENE_FN11
SCENE_FN10.update(SCENE_FN11)
