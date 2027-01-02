# Scenes for P27 The Prediction Wall (frosty winter morning town, glowing gold handwriting on bedroom walls,
# a fence, a goldfish, a lost sock, an empty room next door). Original blocky characters only.
import math, random
from PIL import Image, ImageDraw, ImageFilter
from gfx import *
from zscenes import BASE, SKIES, sky, overlay, stars
from scenes2 import card
from scenes3 import frac, pop, sparkle
from scenes5 import snow, snow_ground, sock
from scenes8 import glow, at

SKIES.update({
    "frost14": ((170, 205, 235), (235, 245, 252)),
    "dawn14": ((120, 140, 200), (250, 200, 170)),
    "dim14": ((30, 36, 60), (70, 80, 110)),
})

GOLD = (255, 205, 90)
INKR = (200, 60, 60)
ME14 = dict(shirt=(90, 170, 200), pants=(50, 60, 90), hair=(150, 95, 45), hairstyle="short")
DAD14 = dict(shirt=(170, 90, 60), pants=(60, 60, 80), hair=(80, 55, 35), hairstyle="short")
MOM14 = dict(shirt=(140, 110, 190), pants=(60, 65, 90), hair=(40, 30, 30), hairstyle="bun")
WALLC = (205, 222, 238)


def wall_text(img, x, y, lines, prog=1.0, col=GOLD, sz=72, a=1.0, glow_a=120):
    """handwritten-looking glowing words appearing letter by letter (prog 0..1 over all characters)."""
    if a <= 0:
        return
    tot = sum(len(l) for l in lines)
    n = int(tot * clamp(prog) + 0.999)
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    f = font(sz)
    yy = y
    for i, ln in enumerate(lines):
        show = ln[:max(0, n)]
        n -= len(ln)
        tw = d.textlength(ln, font=f)
        d.text((x - tw / 2, yy), show, font=f, fill=col + (int(255 * a),), stroke_width=3, stroke_fill=shade(col, 0.45) + (int(255 * a),))
        yy += sz * 1.22
    g = lay.filter(ImageFilter.GaussianBlur(14))
    g.putalpha(g.split()[3].point(lambda v: int(min(255, v * 2.2) * glow_a / 255)))
    img.alpha_composite(g)
    img.alpha_composite(lay)


def check(img, x, y, s=1.0, a=1.0):
    if a <= 0:
        return
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    d.ellipse([x - 90 * s, y - 90 * s, x + 90 * s, y + 90 * s], fill=(70, 185, 95), outline=OUT, width=7)
    d.line([x - 45 * s, y + 2 * s, x - 10 * s, y + 40 * s, x + 50 * s, y - 40 * s], fill=(255, 255, 255), width=int(22 * s), joint="curve")
    lay.putalpha(lay.split()[3].point(lambda v: int(v * a)))
    img.alpha_composite(lay)


def bedroom14(img, t, wall=WALLC, dim=False, window=True):
    sky(img, "dim14" if dim else "frost14")
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, W, BASE + 20], fill=shade(wall, 0.45) if dim else wall)
    # wallpaper dots
    for yy in range(80, BASE, 120):
        for xx in range(60 + (yy // 120 % 2) * 60, W, 120):
            d.ellipse([xx - 6, yy - 6, xx + 6, yy + 6], fill=shade(wall, 0.38 if dim else 0.9))
    if window:
        block(d, 770, 240, 1030, 560, (240, 240, 245), 6)
        d.rectangle([790, 260, 1010, 540], fill=(60, 70, 110) if dim else (190, 220, 245))
        d.line([900, 260, 900, 540], fill=OUT, width=6); d.line([790, 400, 1010, 400], fill=OUT, width=6)
        rnd = random.Random(7)
        for _ in range(14):
            px = rnd.uniform(795, 1005); py = (rnd.uniform(0, 280) + t * 60) % 280 + 260
            d.ellipse([px - 5, py - 5, px + 5, py + 5], fill=(255, 255, 255))
    d.rectangle([0, BASE + 20, W, H], fill=(120, 90, 70) if not dim else (60, 48, 45))
    for xx in range(0, W, 160):
        d.line([xx, BASE + 20, xx, H], fill=(100, 75, 58) if not dim else (50, 40, 38), width=4)


def bed14(img, x, y, w=460, blanket=(240, 190, 80)):
    d = ImageDraw.Draw(img)
    block(d, x, y - 170, x + 50, y, (130, 85, 55), 5)
    block(d, x, y - 70, x + w, y, (130, 85, 55), 5)
    block(d, x + 50, y - 120, x + w, y - 70, blanket, 5)
    block(d, x + 60, y - 160, x + 190, y - 118, (250, 250, 250), 4)


def town14(img, t):
    sky(img, "frost14")
    d = ImageDraw.Draw(img)
    d.polygon([(0, BASE - 300), (300, BASE - 420), (640, BASE - 330), (1080, BASE - 450), (1080, BASE), (0, BASE)], fill=(215, 228, 240))
    rnd = random.Random(27)
    for i, (x, w, h, wc) in enumerate(((-40, 330, 380, (200, 120, 100)), (300, 280, 320, (120, 150, 190)), (590, 260, 360, (150, 190, 140)),
                                       (850, 300, 340, (220, 180, 110)))):
        house(img, x, BASE, w, h, wc, (90, 70, 80), lit=True, night=False)
        # each window glows gold (a prediction inside)
        glow(img, x + w / 2, BASE - h * 0.55, 80, GOLD, 120 + 60 * math.sin(t * 3 + i), 25)
    snow_ground(img, BASE)
    snow(img, t, n=80, seed=27, a=230, speed=0.6)


def fence14(img, y, fixed=1.0, t=0.0):
    d = ImageDraw.Draw(img)
    for i, x in enumerate(range(40, W, 110)):
        broken = (i in (3, 4, 6)) and fixed < (0.35 if i == 3 else 0.6 if i == 4 else 0.85)
        ang = 18 if broken else 0
        col = (170, 120, 80) if not broken else (130, 95, 70)
        lay = Image.new("RGBA", (120, 360), (0, 0, 0, 0))
        dl = ImageDraw.Draw(lay)
        block(dl, 20, 30, 90, 330, col, 5)
        dl.polygon([(20, 30), (55, 0), (90, 30)], fill=col, outline=OUT)
        if ang:
            lay = lay.rotate(ang * (1 if i % 2 else -1), resample=Image.BICUBIC, expand=True)
        img.alpha_composite(lay, (int(x - lay.size[0] / 2 + 15), int(y - lay.size[1] + 20)))
    d = ImageDraw.Draw(img)
    for yy in (y - 250, y - 110):
        block(d, 0, yy, W, yy + 34, (185, 135, 90), 4)


def goldfish(img, x, y, s=1.0, t=0.0):
    d = ImageDraw.Draw(img)
    # bowl
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0))
    dl = ImageDraw.Draw(lay)
    dl.ellipse([x - 150 * s, y - 150 * s, x + 150 * s, y + 130 * s], fill=(170, 220, 250, 170), outline=OUT + (255,), width=6)
    dl.rectangle([x - 100 * s, y - 160 * s, x + 100 * s, y - 120 * s], fill=(0, 0, 0, 0))
    img.alpha_composite(lay)
    d = ImageDraw.Draw(img)
    fx = x + math.sin(t * 2) * 50 * s; fy = y + math.sin(t * 3) * 14 * s
    dirn = 1 if math.cos(t * 2) > 0 else -1
    d.ellipse([fx - 55 * s, fy - 32 * s, fx + 55 * s, fy + 32 * s], fill=(255, 140, 40), outline=OUT, width=4)
    d.polygon([(fx - dirn * 50 * s, fy), (fx - dirn * 100 * s, fy - 36 * s), (fx - dirn * 100 * s, fy + 36 * s)], fill=(255, 110, 30), outline=OUT)
    d.ellipse([fx + dirn * 25 * s - 8 * s, fy - 14 * s, fx + dirn * 25 * s + 8 * s, fy + 2 * s], fill=OUT)
    for k in range(3):
        ph = (t * 0.8 + k * 0.33) % 1
        bx = fx + dirn * 60 * s + k * 8; by = fy - 30 * s - ph * 110 * s
        d.ellipse([bx - 9 * s, by - 9 * s, bx + 9 * s, by + 9 * s], outline=(255, 255, 255), width=3)


def door14(img, x, y, w=300, h=560, col=(150, 110, 80), light=0.0, knob=0.0, t=0.0):
    d = ImageDraw.Draw(img)
    block(d, x - w / 2 - 20, y - h - 20, x + w / 2 + 20, y, (235, 230, 220), 5)
    block(d, x - w / 2, y - h, x + w / 2, y, col, 6)
    for (a0, b0) in ((0.08, 0.45), (0.55, 0.92)):
        d.rectangle([x - w / 2 + 40, y - h + h * a0, x + w / 2 - 40, y - h + h * b0], outline=shade(col, 0.7), width=5)
    if light > 0:
        glow(img, x, y + 5, w * 0.6, (255, 230, 170), 180 * light, 14)
        d = ImageDraw.Draw(img)
        d.rectangle([x - w / 2 + 6, y - 10, x + w / 2 - 6, y], fill=(255, 240, 200))
    kx, ky = x + w / 2 - 50, y - h * 0.48
    ang = knob * 60
    d.ellipse([kx - 24, ky - 24, kx + 24, ky + 24], fill=(230, 190, 80), outline=OUT, width=4)
    d.line([kx, ky, kx + math.cos(math.radians(ang)) * 34, ky + math.sin(math.radians(ang)) * 34], fill=OUT, width=8)


# ------------------------------------------------------------------ P27 scenes
def p_hook(img, t, T, L):
    s1 = L[1][0]
    sw = at(L, 0, 0.55)
    if t < sw:
        # frame 1: a kid sitting up in bed, the wall above glowing with a prediction being written
        k = clamp(t / sw)
        bedroom14(img, t)
        bed14(img, 60, BASE + 40)
        character(img, "npc1", 250, BASE - 40, 0.85, colors=ME14, face="o", arms="hold", look=0.6)
        wall_text(img, 560, 560, ["YOU WILL", "HAVE A", "GREAT YEAR"], prog=0.55 + k * 0.7, sz=100)
        card(img, 880, 960, 250, 96, "JAN 1", INKR, 60, a=pop(t, 0.5), ang=5)
        sparkle(img, 560, 650, t, n=10, col=GOLD, seed=3, r=230)
        return dict(zoom=1.03 + 0.05 * ease(k), fx=520, fy=800)
    if t < s1:
        k = clamp((t - sw) / (s1 - sw))
        town14(img, t)
        for i, x in enumerate((125, 440, 720, 1000)):
            card(img, x, 560 + (i % 2) * 60, 190, 80, "2027", GOLD, 50, a=pop(t, sw + 0.15 * i), ang=(-6, 5, -3, 6)[i])
        return dict(zoom=1.0 + 0.06 * ease(k), fx=540, fy=950)
    k = frac(t, L, 1)
    town14(img, t)
    overlay(img, (255, 255, 255, 60))
    card(img, 540, 760, 700, 180, "ALWAYS TRUE", (70, 160, 90), 110, a=pop(t, s1 + 0.05), ang=-4)
    check(img, 540, 1040, 1.2, a=pop(t, s1 + 0.35))
    return dict(zoom=1.02 + 0.05 * ease(k), fx=540, fy=900, shake=4 if 0 < t - s1 < 0.2 else 0)


def p_dad(img, t, T, L):
    s1 = L[1][0]
    if t < s1:
        k = frac(t, L, 0)
        bedroom14(img, t, wall=(220, 210, 190), window=False)
        character(img, "npc1", 540, BASE + 260, 1.55, colors=DAD14, face="o", arms="hold", look=0.0)
        card(img, 220, 260, 220, 90, "DAD", (170, 90, 60), 64, ang=-5)
        wall_text(img, 540, 380, ["YOU WILL FINALLY", "FIX THE FENCE."], prog=clamp(k * 1.5), sz=82)
        return dict(zoom=1.0 + 0.05 * ease(k), fx=540, fy=800)
    k = frac(t, L, 1)
    sky(img, "frost14")
    snow_ground(img, BASE + 80)
    fence14(img, BASE + 100, fixed=0.4 + k * 1.2, t=t)
    hit = abs(math.sin(t * 9))
    character(img, "npc1", 680, BASE + 300, 1.25, colors=DAD14, face="smile", arms="wave" if hit > 0.5 else "hold")
    snow(img, t, n=50, seed=4, speed=0.5)
    check(img, 870, 420, 1.0, a=pop(t, at(L, 1, 0.4)))
    card(img, 380, 420, 300, 100, "HE DID", (70, 160, 90), 70, a=pop(t, s1 + 0.05), ang=-4)
    return dict(zoom=1.02 + 0.04 * ease(k), fx=560, fy=900)


def p_mom(img, t, T, L):
    s1 = L[1][0]
    if t < s1:
        k = frac(t, L, 0)
        bedroom14(img, t, wall=(235, 205, 215), window=False)
        character(img, "npc1", 540, BASE + 260, 1.5, colors=MOM14, face="o", arms="hold", look=0.0)
        card(img, 220, 260, 220, 90, "MOM", (140, 110, 190), 64, ang=-5)
        wall_text(img, 540, 380, ["YOU WILL WIN", "A GOLDFISH."], prog=clamp(k * 1.5), sz=92)
        return dict(zoom=1.0 + 0.05 * ease(k), fx=540, fy=800)
    k = frac(t, L, 1)
    sky(img, "frost14")
    d = ImageDraw.Draw(img)
    # winter fair booth
    block(d, 80, 340, 1000, BASE + 60, (240, 235, 225), 6)
    for i in range(8):
        d.rectangle([80 + i * 115, 340, 80 + i * 115 + 57, 470], fill=(220, 60, 70))
    d.rectangle([80, 340, 1000, 470], outline=OUT, width=6)
    f = font(70); tw = d.textlength("RING TOSS", font=f)
    d.text((540 - tw / 2, 500), "RING TOSS", font=f, fill=INKR)
    character(img, "npc1", 330, BASE + 330, 1.35, colors=MOM14, face="smile", arms="up")
    goldfish(img, 730, BASE - 60, 1.15, t)
    rnd = random.Random(8)
    for i in range(40):
        ph = (t * 0.7 + rnd.random()) % 1
        cx = rnd.uniform(80, 1000); cy = 300 + ph * 1100
        d = ImageDraw.Draw(img)
        d.rectangle([cx - 9, cy - 5, cx + 9, cy + 5], fill=rnd.choice([GOLD, (230, 80, 90), (90, 170, 230), (120, 200, 110)]))
    check(img, 900, 700, 0.9, a=pop(t, at(L, 1, 0.4)))
    card(img, 250, 700, 320, 100, "SHE DID", (70, 160, 90), 70, a=pop(t, s1 + 0.05), ang=-3)
    return dict(zoom=1.02 + 0.04 * ease(k), fx=540, fy=900)


def p_mine(img, t, T, L):
    s1, s2 = L[1][0], L[2][0]
    if t < s1:
        k = frac(t, L, 0)
        bedroom14(img, t, window=False)
        # faded old predictions, crossed-out years
        for i, (yr, txt) in enumerate((("2024", "YOU WILL SNEEZE"), ("2025", "YOU WILL NAP"), ("2026", "YOU WILL YAWN"))):
            wall_text(img, 540, 300 + i * 190, [f"{yr}: {txt}"], sz=58, col=(200, 185, 150), a=0.55 + 0.45 * pop(t, 0.2 + i * 0.25), glow_a=40)
        character(img, "npc1", 540, BASE + 230, 1.3, colors=ME14, face="flat", arms="hold", look=-0.2)
        card(img, 540, 960, 420, 110, "BORING", (120, 120, 140), 80, a=pop(t, at(L, 0, 0.5)), ang=-3)
        return dict(zoom=1.0 + 0.05 * ease(k), fx=540, fy=800)
    if t < s2:
        k = frac(t, L, 1)
        bedroom14(img, t, window=False)
        d = ImageDraw.Draw(img)
        # height chart on the wall
        block(d, 640, 240, 760, BASE + 20, (250, 245, 230), 5)
        for j in range(0, 900, 45):
            d.line([640, 260 + j, 640 + (50 if j % 90 == 0 else 28), 260 + j], fill=OUT, width=4)
        grow = ease(clamp(k * 1.6))
        character(img, "npc1", 470, BASE + 20, 1.35 + 0.03 * grow, colors=ME14, face="flat", arms="down", look=0.5)
        top = BASE + 20 - 1.35 * 300 * (1 + 0.025 * grow) - 30
        d = ImageDraw.Draw(img)
        d.line([600, top, 800, top], fill=INKR, width=8)
        card(img, 880, top - 10, 200, 90, "+2 cm", INKR, 56, a=pop(t, s1 + 0.4), ang=4)
        wall_text(img, 540, 160, ["YOU WILL GROW TWO CM."], prog=clamp(k * 2), sz=60, a=1.0)
        return dict(zoom=1.02 + 0.03 * ease(k), fx=540, fy=800)
    k = frac(t, L, 2)
    bedroom14(img, t, window=False)
    d = ImageDraw.Draw(img)
    # drawer with socks, one lonely sock
    block(d, 160, 700, 920, BASE + 20, (170, 120, 85), 6)
    block(d, 200, 760, 880, 960, (190, 140, 100), 5)
    sock(img, 380, 880, (60, 130, 230), 1.6, mood="sad")
    if k < 0.45:
        sock(img, 680, 880, (60, 130, 230), 1.6, mood="happy")
    else:
        d = ImageDraw.Draw(img)
        f = font(220); d.text((620, 700), "?", font=f, fill=(255, 255, 255), stroke_width=10, stroke_fill=OUT)
    wall_text(img, 540, 300, ["YOU WILL LOSE ONE SOCK."], prog=clamp(k * 2), sz=60)
    return dict(zoom=1.03 + 0.05 * ease(k), fx=540, fy=800)


def p_wall(img, t, T, L):
    s1 = L[1][0]
    if t < s1:
        k = frac(t, L, 0)
        bedroom14(img, t)
        overlay(img, (255, 220, 190, 50))
        bed14(img, 60, BASE + 40)
        sit = ease(clamp(k * 2))
        character(img, "npc1", 250, BASE - 40, 0.85, colors=ME14, face="o" if sit > 0.5 else "flat", arms="hold", look=0.7)
        card(img, 860, 740, 250, 96, "JAN 1", INKR, 60, ang=5)
        glow(img, 600, 480, 300, GOLD, 90 * k, 60)
        return dict(zoom=1.0 + 0.05 * ease(k), fx=480, fy=850)
    k = frac(t, L, 1)
    bedroom14(img, t, dim=True, window=False)
    overlay(img, (40, 20, 30, 60))
    flick = 0.8 + 0.2 * math.sin(t * 23)
    wall_text(img, 540, 300, ["DON'T LET", "YOUR SISTER", "OPEN THE DOOR", "ON JANUARY 3RD."], prog=clamp(k * 1.25), col=(255, 120, 90), sz=100, glow_a=int(200 * flick))
    character(img, "npc1", 540, BASE + 420, 1.9, colors=ME14, face="o", arms="down", look=0.0)
    return dict(zoom=1.02 + 0.06 * ease(k), fx=540, fy=700, shake=3 if k > 0.9 else 0)


def p_sister(img, t, T, L):
    k = frac(t, L, 0)
    bedroom14(img, t)
    d = ImageDraw.Draw(img)
    # dresser with family photos: dad, mom, me. No sister anywhere.
    block(d, 120, 900, 960, BASE + 20, (160, 110, 80), 6)
    from scenes11 import photo
    for i, c in enumerate((DAD14, MOM14, ME14)):
        photo(img, 270 + i * 270, 760, 0.9, c, ang=(-5, 3, -2)[i])
    card(img, 540, 330, 620, 140, "NO SISTER", INKR, 100, a=pop(t, at(L, 0, 0.4)), ang=-3)
    f = font(60)
    d = ImageDraw.Draw(img)
    txt = "JUST ME"
    tw = d.textlength(txt, font=f)
    if k > 0.6:
        d.text((540 - tw / 2, 480), txt, font=f, fill=OUT)
    return dict(zoom=1.0 + 0.08 * ease(k), fx=540, fy=800)


def hallway14(img, t, dark=0.0):
    sky(img, "frost14")
    d = ImageDraw.Draw(img)
    wc = lerp_col((200, 190, 170), (70, 65, 75), dark)
    d.rectangle([0, 0, W, BASE + 40], fill=wc)
    d.rectangle([0, BASE + 40, W, H], fill=lerp_col((140, 100, 75), (55, 45, 45), dark))
    # runner carpet
    d.polygon([(380, BASE + 40), (700, BASE + 40), (820, H), (260, H)], fill=lerp_col((170, 60, 60), (70, 35, 40), dark))


def lerp_col(a, b, k):
    return tuple(int(a[i] + (b[i] - a[i]) * k) for i in range(3))


def p_voice(img, t, T, L):
    s1 = L[1][0]
    if t < s1:
        k = frac(t, L, 0)
        hallway14(img, t, dark=0.3)
        door14(img, 250, BASE + 40, 290, 560, (90, 150, 190))
        card(img, 250, BASE - 400, 160, 70, "ME", (90, 150, 190), 50, ang=-3)
        door14(img, 800, BASE + 40, 290, 560, (120, 100, 90), light=ease(clamp(k * 1.5)))
        character(img, "npc1", 520, BASE + 330, 1.2, colors=ME14, face="o", arms="down", look=0.9)
        if k > 0.45:
            bubble(img, 800, BASE - 650, "...", 70)
        return dict(zoom=1.0 + 0.08 * ease(k), fx=700, fy=900)
    k = frac(t, L, 1)
    # the empty room as it always was: bare walls, one bulb, cobweb
    sky(img, "dim14")
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, W, BASE + 40], fill=(95, 95, 110))
    d.rectangle([0, BASE + 40, W, H], fill=(70, 60, 60))
    sw = math.sin(t * 1.6) * 6
    d.line([540, 0, 540 + sw, 380], fill=OUT, width=5)
    glow(img, 540 + sw, 410, 200, (255, 240, 190), 90, 40)
    d = ImageDraw.Draw(img)
    d.ellipse([500 + sw, 380, 580 + sw, 460], fill=(255, 245, 200), outline=OUT, width=4)
    for r in (60, 120, 180):
        d.arc([-r, -r, r, r], 0, 90, fill=(210, 210, 220), width=3)
    for a in range(0, 91, 30):
        d.line([0, 0, math.cos(math.radians(a)) * 190, math.sin(math.radians(a)) * 190], fill=(210, 210, 220), width=3)
    card(img, 540, 900, 480, 140, "EMPTY", (110, 110, 130), 100, a=pop(t, s1 + 0.2), ang=-3)
    card(img, 540, 1080, 520, 90, "SINCE I WAS BORN", (80, 80, 100), 50, a=pop(t, at(L, 1, 0.5)), ang=2)
    return dict(zoom=1.0 + 0.05 * ease(k), fx=540, fy=800)


def p_hello(img, t, T, L):
    s1 = L[1][0]
    hallway14(img, t, dark=0.55)
    if t < s1:
        k = frac(t, L, 0)
        door14(img, 540, BASE + 40, 420, 760, (120, 100, 90), light=1.0, knob=0.0)
        # two little feet shadows in the light under the door
        d = ImageDraw.Draw(img)
        for dx in (-50, 30):
            d.rectangle([540 + dx, BASE + 28, 540 + dx + 34, BASE + 38], fill=(40, 30, 30))
        bubble(img, 540, 420, "Good morning, big brother.", 56, col=(255, 230, 235))
        return dict(zoom=1.05 + 0.08 * ease(k), fx=540, fy=900)
    k = frac(t, L, 1)
    door14(img, 540, BASE + 40, 420, 760, (120, 100, 90), light=1.0, knob=ease(clamp(k * 1.2)) * (0.6 + 0.4 * math.sin(t * 12)))
    # my hand reaching in from the bottom
    d = ImageDraw.Draw(img)
    hx = 760 - 60 * ease(k); hy = 1620 - 420 * ease(k)
    block(d, hx - 45, hy, hx + 45, H + 40, ME14["shirt"], 5)
    block(d, hx - 50, hy - 90, hx + 50, hy + 10, SKIN, 5)
    card(img, 540, 300, 300, 96, "JAN 1", INKR, 60, ang=-4)
    return dict(zoom=1.08 + 0.08 * ease(k), fx=600, fy=900, shake=2 if k > 0.7 else 0)


SCENE_FN14 = {
    "p27": dict(hook=p_hook, dad=p_dad, mom=p_mom, mine=p_mine, wall=p_wall, sister=p_sister, voice=p_voice, hello=p_hello),
}
