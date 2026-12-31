# Scenes for N8 Soulmate Timer (pink and teal palette, wrist timers, classroom + cafeteria). Original blocky characters only.
import math, random
from PIL import Image, ImageDraw, ImageFilter
from gfx import *
from zscenes import BASE, SKIES, sky, overlay, digital
from scenes2 import card
from scenes3 import frac, pop, sparkle
from scenes8 import glow, at

SKIES.update({
    "pink12": ((255, 170, 200), (120, 215, 210)),
    "room12": ((90, 190, 190), (150, 220, 215)),
    "caf12": ((255, 200, 215), (255, 225, 230)),
})

PINK = (255, 90, 160)
TEAL = (40, 200, 200)
ME12 = dict(shirt=(245, 120, 175), pants=(60, 70, 110), hair=(70, 40, 30), hairstyle="long")
TWIN12 = dict(shirt=(150, 110, 220), pants=(60, 70, 110), hair=(70, 40, 30), hairstyle="long")   # same face as me
BOY12 = dict(shirt=(30, 160, 165), pants=(45, 50, 70), hair=(30, 25, 25), hairstyle="short")
KIDS12 = [dict(shirt=(250, 200, 80), pants=(60, 60, 90), hair=(150, 90, 40), hairstyle="pony"),
          dict(shirt=(120, 200, 120), pants=(50, 60, 80), hair=(30, 25, 25), hairstyle="short"),
          dict(shirt=(200, 140, 230), pants=(70, 60, 90), hair=(200, 160, 80), hairstyle="bun"),
          dict(shirt=(250, 150, 90), pants=(50, 50, 70), hair=(60, 40, 30), hairstyle="short")]


def fmt(sec):
    sec = max(0, int(sec))
    d, r = divmod(sec, 86400)
    h, r = divmod(r, 3600)
    m, s = divmod(r, 60)
    return f"{d:03d}d {h:02d}:{m:02d}:{s:02d}" if d else f"{h:02d}:{m:02d}:{s:02d}"


def wrist(img, x, y, s, txt, col=TEAL, heart=True, shake=0.0, skin=SKIN, sleeve=(245, 120, 175)):
    """big close-up forearm (horizontal) with a glowing timer band."""
    d = ImageDraw.Draw(img)
    x += shake * math.sin(y + x)
    block(d, x - 560 * s, y - 95 * s, x + 380 * s, y + 95 * s, skin, 6)                 # forearm
    block(d, x + 330 * s, y - 120 * s, x + 520 * s, y + 120 * s, skin, 6)              # hand
    for i in range(4):
        block(d, x + 500 * s, y - 110 * s + i * 56 * s, x + 600 * s, y - 64 * s + i * 56 * s, skin, 4)  # fingers
    block(d, x - 700 * s, y - 120 * s, x - 520 * s, y + 120 * s, sleeve, 6)            # sleeve
    glow(img, x - 60 * s, y, 260 * s, col, 120, 40)
    d = ImageDraw.Draw(img)
    block(d, x - 330 * s, y - 115 * s, x + 210 * s, y + 115 * s, (30, 30, 45), 6)      # band
    d.rounded_rectangle([x - 300 * s, y - 80 * s, x + 180 * s, y + 80 * s], radius=14 * s, fill=(10, 20, 30))
    f = font(int((86 if len(txt) <= 8 else 62) * s))
    tw = d.textlength(txt, font=f)
    cx = x - 60 * s + (18 * s if heart else 0)
    g = Image.new("RGBA", img.size, (0, 0, 0, 0))
    gd = ImageDraw.Draw(g)
    gd.text((cx - tw / 2, y - f.size * 0.62), txt, font=f, fill=col + (255,))
    img.alpha_composite(g.filter(ImageFilter.GaussianBlur(8))); img.alpha_composite(g)
    if heart:
        heart_icon(img, x - 270 * s, y, 22 * s, col)


def heart_icon(img, x, y, r, col, a=255):
    d = ImageDraw.Draw(img)
    d.ellipse([x - r * 1.1, y - r, x, y], fill=col + (a,))
    d.ellipse([x, y - r, x + r * 1.1, y], fill=col + (a,))
    d.polygon([(x - r * 1.1, y - r * 0.4), (x + r * 1.1, y - r * 0.4), (x, y + r * 1.2)], fill=col + (a,))


def band(img, x, y, col=TEAL, a=1.0):
    """tiny glowing band drawn on a standing character's wrist area."""
    glow(img, x, y, 26, col, 160 * a, 10)
    d = ImageDraw.Draw(img)
    d.rectangle([x - 14, y - 7, x + 14, y + 7], fill=col + (int(255 * a),), outline=OUT, width=2)


def street12(img, t):
    sky(img, "pink12")
    d = ImageDraw.Draw(img)
    for i, (x, w, h, c) in enumerate(((-30, 280, 640, (250, 150, 185)), (240, 240, 820, (90, 190, 195)), (470, 300, 560, (255, 175, 200)),
                                     (760, 340, 740, (70, 170, 180)))):
        block(d, x, BASE - h, x + w, BASE, c, 5)
        for wy in range(BASE - h + 60, BASE - 120, 120):
            for wx in range(x + 30, x + w - 60, 90):
                block(d, wx, wy, wx + 50, wy + 70, (255, 245, 220), 3)
    ground(img, BASE, (200, 140, 160))


def classroom12(img, board="MATH TEST"):
    sky(img, "room12")
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, W, BASE], fill=(120, 205, 200))
    d.rectangle([0, BASE - 220, W, BASE], fill=(255, 190, 210))
    block(d, 170, 260, 910, 620, (30, 70, 70), 6)
    f = font(84); tw = d.textlength(board, font=f)
    d.text((540 - tw / 2, 330), board, font=f, fill=(240, 245, 235))
    f2 = font(52); s2 = "7 x 8 = ?    NO TALKING"
    tw = d.textlength(s2, font=f2)
    d.text((540 - tw / 2, 470), s2, font=f2, fill=(255, 200, 220))
    # wall clock
    d.ellipse([930, 120, 1050, 240], fill=(255, 255, 255), outline=OUT, width=5)
    d.line([990, 180, 990, 140], fill=OUT, width=5); d.line([990, 180, 1020, 190], fill=OUT, width=5)
    ground(img, BASE, (180, 120, 140))


def desk12(img, x, y, s=1.0):
    d = ImageDraw.Draw(img)
    block(d, x - 150 * s, y - 40 * s, x + 150 * s, y, (230, 170, 110), 4)
    block(d, x - 130 * s, y, x - 110 * s, y + 140 * s, (150, 110, 80), 3)
    block(d, x + 110 * s, y, x + 130 * s, y + 140 * s, (150, 110, 80), 3)
    d.rectangle([x - 60 * s, y - 52 * s, x + 50 * s, y - 40 * s], fill=(255, 255, 255), outline=OUT, width=2)


def door12(img, x, open_=0.0, light=0.0):
    d = ImageDraw.Draw(img)
    block(d, x - 150, BASE - 520, x + 150, BASE, (60, 120, 120), 6)
    if light > 0:
        glow(img, x, BASE - 260, 260, (255, 240, 210), 180 * light, 50)
        d = ImageDraw.Draw(img)
        d.rectangle([x - 130, BASE - 500, x + 130, BASE], fill=(255, 245, 225))
    w = 260 * (1 - open_)
    if w > 4:
        block(d, x - 130, BASE - 500, x - 130 + w, BASE, (250, 160, 190), 5)
        d.ellipse([x - 130 + w - 40, BASE - 270, x - 130 + w - 16, BASE - 246], fill=(255, 220, 90), outline=OUT, width=3)


def cafeteria12(img):
    sky(img, "caf12")
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, W, BASE], fill=(255, 215, 225))
    for x in range(0, W, 120):
        d.rectangle([x, BASE - 260, x + 60, BASE], fill=(150, 220, 215))
    block(d, 330, 220, 750, 330, (30, 160, 165), 5)
    f = font(58); tw = d.textlength("LUNCH", font=f)
    d.text((540 - tw / 2, 238), "LUNCH", font=f, fill=(255, 255, 255))
    for i, x in enumerate((140, 940)):
        block(d, x - 90, 420, x + 90, 600, (255, 255, 255), 5)
        d.rectangle([x - 70, 440, x + 70, 580], fill=(255, 190, 200) if i else (150, 220, 215))
    ground(img, BASE, (220, 150, 170))


def table12(img, y):
    d = ImageDraw.Draw(img)
    block(d, 60, y - 60, 1020, y, (255, 250, 245), 5)
    block(d, 200, y, 240, y + 200, (150, 200, 200), 4)
    block(d, 840, y, 880, y + 200, (150, 200, 200), 4)
    for x, c in ((300, (255, 200, 90)), (780, (255, 150, 150))):
        block(d, x - 80, y - 90, x + 80, y - 60, c, 3)


def phone12(img, x, y, s, a=1.0, twin=True):
    """big phone with a photo of a girl who looks exactly like me."""
    layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    w, h = 330 * s, 600 * s
    d.rounded_rectangle([x - w / 2, y - h / 2, x + w / 2, y + h / 2], radius=40 * s, fill=(20, 20, 28), outline=OUT, width=6)
    d.rectangle([x - w / 2 + 22 * s, y - h / 2 + 60 * s, x + w / 2 - 22 * s, y + h / 2 - 60 * s], fill=(190, 235, 255))
    d.rectangle([x - w / 2 + 22 * s, y + 40 * s, x + w / 2 - 22 * s, y + h / 2 - 60 * s], fill=(140, 200, 140))
    ph = Image.new("RGBA", img.size, (0, 0, 0, 0))
    if twin:
        character(ph, "npc1", x, y + h / 2 + 10 * s, 1.55 * s, colors=TWIN12, face="smile", arms="wave", walk=1.0)
    m = Image.new("L", img.size, 0)
    ImageDraw.Draw(m).rectangle([x - w / 2 + 22 * s, y - h / 2 + 60 * s, x + w / 2 - 22 * s, y + h / 2 - 60 * s], fill=255)
    ph.putalpha(Image.composite(ph.split()[3], Image.new("L", img.size, 0), m))
    layer.alpha_composite(ph)
    if a < 1:
        layer.putalpha(layer.split()[3].point(lambda v: int(v * a)))
    img.alpha_composite(layer)


# ------------------------------------------------------------------ N8 scenes
def s8_hook(img, t, T, L):
    street12(img, t)
    # people walking with glowing bands
    for i, c in enumerate(KIDS12):
        x = (140 + i * 260 + t * (40 if i % 2 else -40)) % 1200 - 60
        character(img, "npc1", x, BASE + 90, 0.95, colors=c, walk=t * 7 + i, arms="walk")
        band(img, x + 52, BASE - 125, TEAL if i % 2 else PINK, 0.9)
    # close-up wrist counting down fast (frame 1 already shows the timer)
    remain = 2 * 365 * 86400 + 114 * 86400 + 22000 - t * 97000
    s1 = L[1][0] if len(L) > 1 else 2.5
    yv = 980 if t < s1 else lerp(980, 1010, ease(clamp((t - s1) / 0.4)))
    wrist(img, 560, yv, 1.0, fmt(remain), col=TEAL)
    if t > s1:
        heart_icon(img, 540, 650, 70 * pop(t, s1, 0.3) * (1 + 0.08 * math.sin(t * 9)), PINK)
        card(img, 540, 1720, 520, 110, "YOUR SOULMATE", (220, 70, 140), 64, a=pop(t, s1 + 0.2), ang=-3)
    return dict(zoom=1.0 + 0.05 * ease(t / T), fx=540, fy=950)


def s8_zero(img, t, T, L):
    classroom12(img)
    xs = [(180, KIDS12[0]), (900, KIDS12[1])]
    for x, c in xs:
        character(img, "npc1", x, BASE + 120, 1.05, colors=c, arms="hold", face="flat")
        desk12(img, x, BASE - 60, 0.85)
    k = frac(t, L, 0)
    z = k > 0.42   # "Mine hit zero today."
    character(img, "npc1", 540, BASE + 170, 1.3, colors=ME12, arms="hold", face="o" if z else "flat")
    desk12(img, 540, BASE - 40, 1.05)
    # inset wrist counting the last seconds
    secs = max(0, 3 - int(k / 0.42 * 3)) if not z else 0
    wrist(img, 560, 820, 0.62, "00:00:00" if z else f"00:00:0{secs}", col=PINK if z else TEAL,
          shake=8 if z and int(t * 20) % 2 else 0)
    if z:
        glow(img, 540, 820, 300, PINK, 90 * (0.6 + 0.4 * math.sin(t * 12)), 50)
        card(img, 540, 1720, 420, 120, "ZERO.", (220, 60, 130), 80, a=pop(t, at(L, 0, 0.42)), ang=3)
    return dict(zoom=1.0 + 0.06 * ease(t / T), fx=540, fy=950, shake=5 if z and t - at(L, 0, 0.42) < 0.25 else 0)


def s8_door(img, t, T, L):
    classroom12(img)
    k = frac(t, L, 0)
    op = ease(clamp((k - 0.1) / 0.3))
    door12(img, 780, op, light=op)
    if k > 0.35:
        x = lerp(780, 700, ease(clamp((k - 0.35) / 0.5)))
        character(img, "npc1", x, BASE + 40, 1.25, colors=BOY12, walk=t * 7 if k < 0.85 else None, arms="walk" if k < 0.85 else "down", face="flat", look=-0.5)
        band(img, x + 70, BASE - 190, TEAL)
    # me in the foreground, from behind-ish, looking up
    character(img, "npc1", 250, BASE + 520, 2.0, colors=ME12, face="o", look=0.8)
    desk12(img, 250, BASE + 230, 1.4)
    if k > 0.6:
        card(img, 480, 180, 460, 110, "NEW STUDENT", (30, 150, 160), 62, a=pop(t, at(L, 0, 0.6)), ang=-3)
        sparkle(img, 700, BASE - 300, t, n=10, col=(255, 200, 230), seed=8, r=220)
    return dict(zoom=1.0 + 0.08 * ease(t / T), fx=620, fy=900)


def s8_pale(img, t, T, L):
    classroom12(img)
    k = frac(t, L, 0)
    # beats: wrist (0-0.35), me (0.35-0.6), pale (0.6-1)
    pale = ease(clamp((k - 0.62) / 0.3))
    look = -1.0 if k < 0.35 else 0.9
    tint = (235, 240, 245) if pale > 0 else None
    character(img, "npc1", 600, BASE + 330, 1.9, colors=BOY12, arms="hold" if k < 0.35 else "down",
              face="o" if pale > 0.3 else "flat", look=look, tint=tint if pale > 0.5 else None)
    if pale > 0:
        glow(img, 600, BASE - 500, 160, (230, 240, 255), 120 * pale, 30)
    if 0.35 < k < 0.62:
        character(img, "npc1", 150, BASE + 300, 1.4, colors=ME12, face="smile", look=0.9, alpha=0.95)
    if pale > 0.2:
        card(img, 540, 330, 300, 140, "?!", (90, 90, 120), 100, a=pop(t, at(L, 0, 0.7)), ang=4)
    return dict(zoom=1.0 + (0.12 * pale if pale else 0.04 * k), fx=600, fy=780, shake=3 if 0 < pale < 0.4 else 0)


def s8_wrist(img, t, T, L):
    s1 = L[1][0]
    sky(img, "room12")
    overlay(img, (10, 30, 40, 150))
    if t < s1:
        k = frac(t, L, 0)
        wrist(img, 560, 900, 1.05, "00:00:00", col=TEAL, sleeve=BOY12["shirt"])
        if k > 0.45:
            d = ImageDraw.Draw(img)
            a = pop(t, at(L, 0, 0.45))
            d.line([260, 790, 840, 1010], fill=(255, 60, 90), width=int(26 * a) + 1)
            d.line([260, 1010, 840, 790], fill=(255, 60, 90), width=int(26 * a) + 1)
        card(img, 540, 420, 420, 110, "HIS TIMER", (30, 150, 160), 64, ang=-2)
        return dict(zoom=1.0 + 0.05 * ease(t / T), fx=540, fy=900)
    k = frac(t, L, 1)
    wrist(img, 560, 900, 1.05, "MET", col=PINK, heart=True, sleeve=BOY12["shirt"])
    if k > 0.35:
        card(img, 540, 1300, 640, 140, "3 DAYS AGO", (220, 60, 130), 90, a=pop(t, at(L, 1, 0.35)), ang=3)
    return dict(zoom=1.0 + 0.1 * ease((t - s1) / max(0.1, T - s1)), fx=540, fy=1000, shake=4 if abs(t - s1) < 0.15 else 0)


def s8_lunch(img, t, T, L):
    cafeteria12(img)
    k = frac(t, L, 0)
    # him sitting down across from me
    x = lerp(1180, 720, ease(clamp(k / 0.4)))
    sit = k > 0.4
    character(img, "npc1", 300, BASE + 150, 1.3, colors=ME12, face="flat", look=0.8, arms="hold")
    character(img, "npc1", x, BASE + (150 if sit else 120), 1.3, colors=BOY12, walk=None if sit else t * 7,
              arms="reach" if k > 0.65 else ("walk" if not sit else "down"), face="flat", look=-0.8)
    table12(img, BASE + 10)
    if k > 0.65:
        phone12(img, 560, BASE - 380, 0.45, a=pop(t, at(L, 0, 0.65)))
    return dict(zoom=1.0 + 0.06 * ease(t / T), fx=540, fy=1000)


def s8_photo(img, t, T, L):
    s1 = L[1][0]
    cafeteria12(img)
    overlay(img, (0, 0, 0, 110))
    if t < s1:
        k = frac(t, L, 0)
        sc = 1.6 + 0.15 * ease(k)
        phone12(img, 540, 900, sc)
        # "my face / my eyes / my smile" markers
        labels = [("MY FACE", 0.05), ("MY EYES", 0.38), ("MY SMILE", 0.68)]
        for i, (lb, f0) in enumerate(labels):
            if k > f0:
                card(img, (270, 810, 270)[i], (420, 640, 1190)[i], 340, 100, lb, (220, 70, 140), 54, a=pop(t, at(L, 0, f0)), ang=(-5, 4, -3)[i])
        return dict(zoom=1.0 + 0.05 * ease(k), fx=540, fy=900)
    k = frac(t, L, 1)
    # split: me vs the girl in the photo
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, W / 2 - 6, H], fill=(120, 205, 200, 255))
    d.rectangle([W / 2 + 6, 0, W, H], fill=(255, 190, 210, 255))
    character(img, "npc1", 280, BASE + 300, 1.8, colors=ME12, face="o", look=0.6)
    character(img, "npc1", 800, BASE + 300, 1.8, colors=TWIN12, face="smile", look=-0.6)
    band(img, 380, BASE - 30, PINK)
    band(img, 900, BASE - 30, TEAL)
    if k > 0.45:
        card(img, 540, 380, 520, 140, "A TWIN?", (150, 80, 200), 90, a=pop(t, at(L, 1, 0.45)), ang=-3)
        heart_icon(img, 540, 760, 50, PINK)
    return dict(zoom=1.0 + 0.08 * ease(k), fx=540, fy=900, shake=3 if 0 < t - at(L, 1, 0.45) < 0.2 else 0)


SCENE_FN12 = {
    "n8": dict(hook=s8_hook, zero=s8_zero, door=s8_door, pale=s8_pale, wrist=s8_wrist, lunch=s8_lunch, photo=s8_photo),
}

from scenes13 import SCENE_FN13
SCENE_FN12.update(SCENE_FN13)
