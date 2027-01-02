# Scenes for N2 Every Word Costs a Day (pale sepia village, eye language, a silent grandpa, a mayor who never ages).
# Original blocky characters only.
import math, random
from PIL import Image, ImageDraw, ImageFilter
from gfx import *
from zscenes import BASE, SKIES, sky, overlay, stars, moon
from scenes2 import card
from scenes3 import frac, pop, sparkle
from scenes8 import glow, at

SKIES.update({
    "sepia13": ((235, 215, 175), (250, 238, 210)),
    "dusk13": ((120, 95, 80), (220, 175, 130)),
    "night13": ((25, 28, 45), (70, 62, 75)),
})

INK = (90, 60, 40)
RED13 = (190, 70, 50)
ME13 = dict(shirt=(110, 140, 120), pants=(80, 65, 55), hair=(95, 60, 35), hairstyle="short")
GRAN13 = dict(shirt=(160, 120, 90), pants=(80, 70, 60), hair=(235, 232, 225), hairstyle="short")
MAYOR13 = dict(shirt=(150, 40, 50), pants=(40, 35, 40), hair=(40, 30, 25), hairstyle="short")
VILL13 = [dict(shirt=(200, 170, 120), pants=(90, 75, 60), hair=(70, 50, 35), hairstyle="bun"),
          dict(shirt=(140, 160, 170), pants=(80, 70, 60), hair=(40, 30, 25), hairstyle="short"),
          dict(shirt=(190, 140, 120), pants=(85, 70, 55), hair=(150, 110, 60), hairstyle="long"),
          dict(shirt=(170, 175, 130), pants=(70, 60, 55), hair=(90, 70, 50), hairstyle="pony")]


def village13(img, t, night=False):
    sky(img, "night13" if night else "sepia13")
    if night:
        stars(img, t, seed=13, n=50, ymax=700)
    d = ImageDraw.Draw(img)
    # far hills + clock tower silhouette
    d.polygon([(0, BASE - 380), (260, BASE - 470), (560, BASE - 400), (820, BASE - 500), (1080, BASE - 420), (1080, BASE), (0, BASE)],
              fill=(80, 75, 95) if night else (215, 195, 160))
    block(d, 470, BASE - 820, 610, BASE - 300, (70, 60, 70) if night else (200, 170, 130), 5)
    d.polygon([(450, BASE - 820), (540, BASE - 940), (630, BASE - 820)], fill=(60, 45, 50) if night else (170, 90, 70), outline=OUT)
    d.ellipse([495, BASE - 790, 585, BASE - 700], fill=(250, 240, 210), outline=OUT, width=4)
    d.line([540, BASE - 745, 540, BASE - 778], fill=OUT, width=4); d.line([540, BASE - 745, 565, BASE - 735], fill=OUT, width=4)
    for x, w, h, wc, rc in ((-30, 300, 330, (230, 205, 165), (170, 95, 70)), (300, 230, 280, (215, 200, 175), (120, 100, 90)),
                            (720, 380, 360, (235, 215, 180), (160, 85, 60))):
        house(img, x, BASE - 10, w, h, shade(wc, 0.45) if night else wc, shade(rc, 0.55) if night else rc, lit=night, night=night,
              door_col=(110, 80, 55))
    ground(img, BASE - 10, (90, 80, 80) if night else (200, 175, 135))
    d.rectangle([0, BASE + 70, W, BASE + 230], fill=(70, 65, 70) if night else (185, 160, 125))


def day_tag(img, x, y, n, a=1.0, col=RED13):
    card(img, x, y, 250, 86, f"-{n} DAY" + ("S" if n != 1 else ""), col, 50, a=a, ang=-4)


def bigface(img, x, y, s, hair=(235, 232, 225), eyes="normal", lid=0.0, look=0.0, mouth="flat", wrinkles=True, skin=SKIN, tears=0.0):
    """big close-up blocky head, centre (x,y). eyes: normal / wide / away; lid 0 open .. 1 closed."""
    d = ImageDraw.Draw(img)
    w, h = 620 * s, 560 * s
    x0, y0 = x - w / 2, y - h / 2
    d.rectangle([x - 110 * s, y + h / 2 - 10, x + 110 * s, y + h / 2 + 140 * s], fill=shade(skin, 0.85), outline=OUT, width=5)
    d.rounded_rectangle([x0, y0, x0 + w, y0 + h], radius=60 * s, fill=skin, outline=OUT, width=int(8 * s) + 1)
    d.rectangle([x0 + w * 0.86, y0 + 90 * s, x0 + w - 8 * s, y0 + h - 90 * s], fill=shade(skin, 0.9))
    # hair band on top
    poly(d, [(x0 - 20 * s, y0 + 120 * s), (x0 - 20 * s, y0 - 30 * s), (x0 + w + 20 * s, y0 - 30 * s), (x0 + w + 20 * s, y0 + 120 * s),
             (x0 + w - 120 * s, y0 + 70 * s), (x0 + 180 * s, y0 + 85 * s)], hair, int(7 * s) + 1)
    ey = y - 10 * s
    wide = eyes == "wide"
    for side in (-1, 1):
        ex = x + side * 150 * s
        ew, eh = (95 * s, 105 * s) if wide else (70 * s, 62 * s)
        d.ellipse([ex - ew, ey - eh, ex + ew, ey + eh], fill=(255, 255, 250), outline=OUT, width=int(7 * s) + 1)
        px = ex + (look * ew * 0.55 if eyes == "away" or look else 0)
        pr = (34 if wide else 30) * s
        d.ellipse([px - pr, ey - pr, px + pr, ey + pr], fill=(70, 50, 35))
        d.ellipse([px - pr * 0.4 + 10 * s, ey - pr * 0.6, px + 10 * s, ey - pr * 0.2], fill=(255, 255, 255))
        if lid > 0:
            lh = (2 * eh + 10 * s) * lid
            d.rectangle([ex - ew - 6 * s, ey - eh - 6 * s, ex + ew + 6 * s, ey - eh + lh], fill=skin)
            d.line([ex - ew, ey - eh + lh, ex + ew, ey - eh + lh], fill=OUT, width=int(8 * s) + 1)
        # brows
        by = ey - eh - (34 if wide else 22) * s
        d.line([ex - ew * 0.9, by + (8 * s if side < 0 else 0), ex + ew * 0.9, by + (0 if side < 0 else 8 * s)], fill=shade(hair, 0.6), width=int(16 * s))
        if wrinkles:
            for k in range(2):
                d.arc([ex - ew - 10 * s, ey + eh - 10 * s + k * 18 * s, ex + ew + 10 * s, ey + eh + 50 * s + k * 18 * s], 200, 340, fill=shade(skin, 0.7), width=int(4 * s) + 1)
        if tears > 0:
            k = (tears + (0.5 if side > 0 else 0)) % 1.0
            d.ellipse([ex - 14 * s, ey + eh + k * 120 * s, ex + 14 * s, ey + eh + 36 * s + k * 120 * s], fill=(120, 190, 240))
    my = y + 170 * s
    if mouth == "open":
        d.ellipse([x - 60 * s, my - 40 * s, x + 60 * s, my + 50 * s], fill=(90, 30, 30), outline=OUT, width=int(6 * s) + 1)
    elif mouth == "smile":
        d.arc([x - 110 * s, my - 70 * s, x + 110 * s, my + 30 * s], 20, 160, fill=OUT, width=int(9 * s) + 1)
    else:
        d.line([x - 80 * s, my, x + 80 * s, my], fill=OUT, width=int(9 * s) + 1)


def bedroom13(img, t, lamp_on=0.0):
    sky(img, "night13")
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, W, BASE], fill=(60, 55, 70))
    # window with moon
    block(d, 90, 230, 420, 620, (40, 40, 60), 6)
    d.rectangle([110, 250, 400, 600], fill=(30, 35, 70))
    moon(img, 300, 360, 50)
    d = ImageDraw.Draw(img)
    d.line([255, 250, 255, 600], fill=OUT, width=6); d.line([110, 425, 400, 425], fill=OUT, width=6)
    # bed
    block(d, 40, BASE - 160, 600, BASE + 60, (120, 90, 80), 6)
    block(d, 60, BASE - 230, 600, BASE - 120, (200, 190, 170), 5)
    block(d, 40, BASE - 300, 110, BASE + 60, (100, 70, 60), 5)
    ground(img, BASE + 60, (70, 60, 60))
    if lamp_on:
        glow(img, 870, BASE - 520, 260, (255, 220, 150), 110 * lamp_on, 50)


def bubble13(img, x, y, txt, a=1.0, sz=50, col=(255, 250, 235)):
    if a <= 0:
        return
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    f = font(sz); tw = d.textlength(txt, font=f)
    w, h = tw + 60, sz + 46
    d.rounded_rectangle([x - w / 2, y - h / 2, x + w / 2, y + h / 2], radius=30, fill=col, outline=OUT, width=5)
    d.polygon([(x - 20, y + h / 2 - 3), (x + 10, y + h / 2 - 3), (x - 30, y + h / 2 + 34)], fill=col, outline=OUT)
    d.rectangle([x - 18, y + h / 2 - 8, x + 8, y + h / 2 - 1], fill=col)
    d.text((x - tw / 2, y - sz * 0.62), txt, font=f, fill=INK)
    if a < 1:
        lay.putalpha(lay.split()[3].point(lambda v: int(v * a)))
    img.alpha_composite(lay)


def calendar13(img, x, y, n, a=1.0, s=1.0):
    d = ImageDraw.Draw(img)
    block(d, x - 165 * s, y - 140 * s, x + 165 * s, y + 140 * s, (250, 245, 230), 5)
    d.rectangle([x - 165 * s, y - 140 * s, x + 165 * s, y - 70 * s], fill=RED13, outline=OUT, width=5)
    f = font(int(46 * s)); txt = "DAYS LEFT"; tw = d.textlength(txt, font=f)
    d.text((x - tw / 2, y - 133 * s), txt, font=f, fill=(255, 255, 255))
    f2 = font(int(88 * s)); txt = f"{n:,}"; tw = d.textlength(txt, font=f2)
    d.text((x - tw / 2, y - 60 * s), txt, font=f2, fill=INK)


# ------------------------------------------------------------------ N2 scenes
def s2_hook(img, t, T, L):
    village13(img, t)
    s1 = L[1][0] if len(L) > 1 else 3.0
    # frame 1: a villager speaks one word and loses a day (the rule is visible immediately)
    for i, c in enumerate(VILL13[1:]):
        character(img, "npc1", 150 + i * 390, BASE + 120, 0.95, colors=c, face="flat", look=0.4 if i else -0.4)
    character(img, "npc1", 540, BASE + 330, 1.6, colors=VILL13[0], face="o", look=0.3, arms="hold")
    if t < s1:
        bubble13(img, 690, BASE - 470, "HELLO", sz=64)
        day_tag(img, 760, BASE - 640, 1)
        # a little clock above her head losing a day
        k = (t * 1.3) % 1
        card(img, 290, BASE - 600, 150, 80, "-1", RED13, 54, a=1 - k, ang=6)
    else:
        k = frac(t, L, 1)
        for i in range(3):
            card(img, 200 + i * 340, 520 + (i % 2) * 70, 220, 100, "SHHH", (120, 100, 80), 54, a=pop(t, s1 + 0.15 * i), ang=(-6, 4, -3)[i])
    return dict(zoom=1.0 + 0.07 * ease(t / T), fx=540, fy=950)


def s2_eyes(img, t, T, L):
    s1 = L[1][0]
    sky(img, "sepia13")
    if t < s1:
        k = frac(t, L, 0)
        village13(img, t)
        overlay(img, (240, 225, 190, 120))
        bigface(img, 540, 860, 1.0, hair=ME13["hair"], eyes="normal", wrinkles=False, look=math.sin(t * 2) * 0.6)
        card(img, 540, 280, 640, 120, "EYE LANGUAGE", (120, 90, 60), 74, a=pop(t, 0.3), ang=-2)
        return dict(zoom=1.0 + 0.05 * ease(k), fx=540, fy=860)
    k = frac(t, L, 1)
    d = ImageDraw.Draw(img)
    # dictionary page: three rows of eyes
    d.rectangle([60, 140, 1020, 1400], fill=(250, 242, 220), outline=OUT, width=6)
    for yy in range(240, 1400, 70):
        d.line([90, yy, 990, yy], fill=(225, 210, 180), width=2)
    rows = [("wide", 0.0, 0.0, "HELP", RED13, 0.0), ("blink", 0.0, 0.0, "I LOVE YOU", (190, 100, 120), 0.33),
            ("away", 0.0, 1.0, "GOODBYE", (90, 90, 120), 0.7)]
    for i, (kind, _, lk, lab, col, f0) in enumerate(rows):
        if k < f0:
            continue
        a = pop(t, at(L, 1, f0))
        y = 360 + i * 390
        lid = 0.0
        if kind == "blink":
            ph = ((t - at(L, 1, f0)) * 0.7) % 1
            lid = clamp(math.sin(ph * math.pi) * 1.3)
        lay = Image.new("RGBA", img.size, (0, 0, 0, 0))
        bigface(lay, 300, y + 20, 0.5, hair=VILL13[i % 4]["hair"], eyes="wide" if kind == "wide" else "normal", lid=lid,
                look=1.0 if kind == "away" else 0.0, wrinkles=False)
        if a < 1:
            lay.putalpha(lay.split()[3].point(lambda v: int(v * a)))
        img.alpha_composite(lay)
        card(img, 760, y + 20, 380, 110, lab, col, 58 if len(lab) < 9 else 48, a=a, ang=(-3, 2, -2)[i])
    return dict(zoom=1.0 + 0.04 * ease(k), fx=540, fy=780)


def s2_grandpa(img, t, T, L):
    village13(img, t)
    s1 = L[1][0]
    d = ImageDraw.Draw(img)
    # porch + rocking chair
    block(d, 240, BASE - 30, 840, BASE + 40, (150, 110, 80), 5)
    rock = math.sin(t * 2.2) * 4
    if t < s1:
        k = frac(t, L, 0)
        block(d, 380, BASE - 420, 700, BASE - 380, (130, 90, 60), 4)
        character(img, "npc1", 540 + rock, BASE + 30, 1.35, colors=GRAN13, face="flat", arms="hold", look=0.3)
        block(d, 360, BASE - 240, 720, BASE - 200, (130, 90, 60), 4)
        d.arc([330, BASE - 60, 750, BASE + 60], 0, 180, fill=(110, 75, 50), width=12)
        if k > 0.35:
            # tally of 60 years (calendar)
            card(img, 540, 330, 600, 130, "60 YEARS", (120, 90, 60), 90, a=pop(t, at(L, 0, 0.35)), ang=-3)
            card(img, 540, 470, 520, 90, "NOT ONE WORD", RED13, 54, a=pop(t, at(L, 0, 0.6)), ang=2)
        return dict(zoom=1.0 + 0.06 * ease(k), fx=540, fy=900)
    k = frac(t, L, 1)
    # line-up of villagers, grandpa tallest/oldest at the end, height chart by age
    ages = [(VILL13[3], 12), (VILL13[1], 31), (VILL13[2], 48), (VILL13[0], 66), (GRAN13, 98)]
    for i, (c, age) in enumerate(ages):
        x = 130 + i * 205
        a = pop(t, s1 + i * 0.12)
        character(img, "npc1", x, BASE + 160, 0.95 if i < 4 else 1.08, colors=c, face="smile" if i == 4 else "flat", alpha=a)
        card(img, x, BASE - 340 - (40 if i == 4 else 0), 150, 76, str(age), RED13 if i == 4 else (120, 100, 80), 50, a=a)
    if k > 0.4:
        card(img, 540, 330, 680, 130, "OLDEST IN TOWN", (120, 90, 60), 74, a=pop(t, at(L, 1, 0.4)), ang=-2)
        sparkle(img, 950, BASE - 250, t, n=10, col=(255, 235, 170), seed=13, r=150)
    return dict(zoom=1.0 + 0.05 * ease(k), fx=640, fy=950)


def s2_night(img, t, T, L):
    s1 = L[1][0]
    if t < s1:
        k = frac(t, L, 0)
        op = ease(clamp(k / 0.35))
        bedroom13(img, t, lamp_on=0.0)
        d = ImageDraw.Draw(img)
        # door with light spilling in
        block(d, 720, BASE - 560, 1000, BASE + 60, (90, 70, 60), 6)
        glow(img, 860, BASE - 250, 240, (255, 225, 160), 150 * op, 40)
        d = ImageDraw.Draw(img)
        d.rectangle([740, BASE - 540, 740 + 240 * op, BASE + 60], fill=(255, 235, 190))
        if op > 0.5:
            character(img, "npc1", 860, BASE + 60, 1.25, colors=GRAN13, face="o", tint=(60, 50, 60), alpha=0.95, look=-0.8)
        character(img, "npc1", 330, BASE - 120, 0.9, colors=ME13, face="o", look=0.8)
        return dict(zoom=1.0 + 0.06 * ease(k), fx=640, fy=950)
    k = frac(t, L, 1)
    sky(img, "night13")
    overlay(img, (30, 25, 30, 120))
    glow(img, 540, 860, 420, (255, 215, 150), 70, 60)
    bigface(img, 540, 880, 1.15, hair=GRAN13["hair"], eyes="wide", mouth="flat", wrinkles=True)
    card(img, 540, 1640, 360, 140, "HELP", RED13, 100, a=pop(t, s1 + 0.1), ang=-3)
    return dict(zoom=1.04 + 0.1 * ease(k), fx=540, fy=860, shake=3 if 0 < t - s1 < 0.25 else 0)


def s2_talk(img, t, T, L):
    s1 = L[1][0]
    bedroom13(img, t, lamp_on=1.0)
    d = ImageDraw.Draw(img)
    character(img, "npc1", 330, BASE - 120, 0.9, colors=ME13, face="o", look=0.9)
    talk = int(t * 7) % 2 == 0
    character(img, "npc1", 780, BASE + 60, 1.35, colors=GRAN13, face="flat", mouth_open=talk and t > at(L, 0, 0.55), look=-0.7, arms="hold")
    if t < s1:
        k = frac(t, L, 0)
        if k > 0.55:
            card(img, 540, 330, 560, 130, "HE TALKED", RED13, 90, a=pop(t, at(L, 0, 0.55)), ang=-3)
        return dict(zoom=1.0 + 0.06 * ease(k), fx=620, fy=900)
    k = frac(t, L, 1)
    # stories and secrets pour out as bubbles; days fall off a calendar
    words = ["THE WAR", "YOUR GRANDMA", "THE RIVER", "MY FIRST LOVE", "THE OLD MILL", "A SECRET", "1966", "THE MAYOR", "SORRY", "THE KEY"]
    n = int(k * len(words)) + 1
    rnd = random.Random(21)
    for i in range(min(n, len(words))):
        bx = rnd.uniform(240, 860); by0 = rnd.uniform(500, 820)
        age = t - (s1 + i * (L[1][1] - s1) / len(words))
        bubble13(img, bx, by0 - age * 60, words[i], a=clamp(1 - age / 2.5) * pop(t, s1 + i * (L[1][1] - s1) / len(words)), sz=44)
    hours = int(k * 60)
    calendar13(img, 860, 330, max(0, 21000 - int(k * 9000)), s=0.9)
    card(img, 230, 300, 300, 100, f"{hours} MIN", (120, 90, 60), 60, ang=-4)
    return dict(zoom=1.0 + 0.05 * ease(k), fx=600, fy=850)


def balcony13(img, t):
    village13(img, t)
    d = ImageDraw.Draw(img)
    block(d, 220, 420, 860, BASE - 20, (215, 190, 150), 6)        # town hall
    d.polygon([(190, 430), (540, 250), (890, 430)], fill=(170, 90, 70), outline=OUT)
    f = font(58); tw = d.textlength("TOWN HALL", font=f)
    d.text((540 - tw / 2, 470), "TOWN HALL", font=f, fill=INK)
    block(d, 330, 820, 750, 870, (150, 110, 80), 5)                # balcony
    for x in range(350, 750, 50):
        d.line([x, 870, x, 960], fill=OUT, width=6)
    d.line([330, 960, 750, 960], fill=OUT, width=8)


def s2_mayor(img, t, T, L):
    s1 = L[1][0]
    if t < s1:
        k = frac(t, L, 0)
        sky(img, "night13")
        overlay(img, (30, 25, 30, 110))
        bigface(img, 540, 900, 1.0, hair=GRAN13["hair"], eyes="normal", mouth="open" if int(t * 6) % 2 else "flat", wrinkles=True, look=-0.3)
        card(img, 540, 320, 600, 120, "ONE LAST SENTENCE", (120, 90, 60), 60, a=pop(t, 0.3), ang=-2)
        return dict(zoom=1.0 + 0.05 * ease(k), fx=540, fy=900)
    k = frac(t, L, 1)
    balcony13(img, t)
    talk = int(t * 8) % 2 == 0
    character(img, "npc1", 540, 830, 1.15, colors=MAYOR13, face="smile", mouth_open=talk, arms="wave", walk=t * 3, look=0.2)
    rnd = random.Random(5)
    for i in range(5):
        ph = (t * 0.8 + i * 0.2) % 1
        bubble13(img, 300 + i * 120 + rnd.uniform(-40, 40), 600 - ph * 260, rnd.choice(["BLAH", "GOOD MORNING!", "VOTE ME", "HA HA", "SPEECH"]), a=1 - ph, sz=40)
    # villagers below, silent
    for i, c in enumerate(VILL13):
        character(img, "npc1", 140 + i * 270, BASE + 260, 1.0, colors=c, face="flat", look=0.0)
    if k > 0.4:
        card(img, 540, 1060, 600, 120, "NEVER GETS OLDER", RED13, 62, a=pop(t, at(L, 1, 0.4)), ang=3)
        sparkle(img, 540, 700, t, n=8, col=(255, 230, 160), seed=4, r=120)
    return dict(zoom=1.0 + 0.08 * ease(k), fx=540, fy=860, shake=3 if 0 < t - at(L, 1, 0.4) < 0.2 else 0)


def s2_blink(img, t, T, L):
    s1 = L[1][0]
    sky(img, "night13")
    overlay(img, (30, 25, 30, 100))
    glow(img, 540, 880, 420, (255, 215, 150), 60, 60)
    if t < s1:
        k = frac(t, L, 0)
        lid = clamp(math.sin(clamp((k - 0.2) / 0.7) * math.pi) * 1.2)
        bigface(img, 540, 880, 1.15, hair=GRAN13["hair"], eyes="normal", lid=lid, mouth="smile", wrinkles=True)
        if k > 0.5:
            card(img, 540, 1640, 520, 130, "I LOVE YOU", (190, 100, 120), 80, a=pop(t, at(L, 0, 0.5)), ang=-2)
        return dict(zoom=1.05 + 0.06 * ease(k), fx=540, fy=880)
    k = frac(t, L, 1)
    lid = ease(clamp(k / 0.6))
    bigface(img, 540, 880, 1.15, hair=GRAN13["hair"], eyes="normal", lid=lid, mouth="smile", wrinkles=True)
    overlay(img, (0, 0, 0, int(120 * ease(clamp((k - 0.5) / 0.5)))))
    return dict(zoom=1.11 + 0.05 * ease(k), fx=540, fy=880)


SCENE_FN13 = {
    "n2": dict(hook=s2_hook, eyes=s2_eyes, grandpa=s2_grandpa, night=s2_night, talk=s2_talk, mayor=s2_mayor, blink=s2_blink),
}

from scenes14 import SCENE_FN14
SCENE_FN13.update(SCENE_FN14)
