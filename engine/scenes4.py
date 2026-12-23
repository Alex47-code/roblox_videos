# Scenes for D5 (Every Version of Me Moved In, purple cracked sky) and D1-P2 (Spoil It, You Vanish Part 2).
# Only original blocky characters and generic backgrounds.
import math, random
from PIL import Image, ImageDraw, ImageFilter
from gfx import *
from zscenes import BASE, SKIES, sky, big_text, overlay, digital, stars, moon, fog, classroom, ruins, particles
from scenes2 import card, portal
from scenes3 import (frac, pop, sparkle, town, school, cafeteria, table, street_view, mouth_tape, LEO, MAX, KIDS, ME)

SKIES.update({
    "crack": ((18, 6, 38), (120, 50, 150)),
    "morning": ((150, 190, 240), (250, 215, 170)),
})

def at(L, i, f):
    s, e = L[i]
    return s + (e - s) * f

# ============================================================ D5  EVERY VERSION OF ME MOVED IN
ZED = dict(shirt=(150, 90, 220), pants=(50, 50, 75), hair=(45, 30, 25), hairstyle="short")
OLDZ = dict(shirt=(95, 70, 120), pants=(45, 45, 55), hair=(175, 175, 180), hairstyle="short")
RICH = dict(shirt=(240, 200, 60), pants=(30, 30, 40), hair=(45, 30, 25), hairstyle="short")
COWB = dict(shirt=(190, 80, 60), pants=(70, 90, 140), hair=(45, 30, 25), hairstyle="short")
COPY = [dict(ZED, shirt=c) for c in ((90, 170, 120), (220, 120, 90), (80, 150, 220), (230, 90, 150), (120, 120, 200), (200, 180, 90), (100, 200, 200))]

CRACKS = []
_r = random.Random(4)
for k in range(7):
    pts = [(540 + _r.uniform(-40, 40), 420 + _r.uniform(-30, 30))]
    ang = k / 7 * 6.28 + _r.uniform(-0.3, 0.3)
    for j in range(7):
        ang += _r.uniform(-0.5, 0.5)
        x, y = pts[-1]
        ln = _r.uniform(60, 120)
        pts.append((x + math.cos(ang) * ln, y + math.sin(ang) * ln * 0.75))
    CRACKS.append(pts)

def cracked_sky(img, t, grow=1.0, y_off=0):
    sky(img, "crack"); stars(img, t, seed=21, n=90)
    g = Image.new("RGBA", img.size, (0, 0, 0, 0))
    gd = ImageDraw.Draw(g)
    n = max(2, int(8 * grow))
    for pts in CRACKS:
        P = [(x, y + y_off) for x, y in pts[:n]]
        gd.line(P, fill=(230, 180, 255, 200), width=34)
    img.alpha_composite(g.filter(ImageFilter.GaussianBlur(16)))
    d = ImageDraw.Draw(img)
    for pts in CRACKS:
        P = [(x, y + y_off) for x, y in pts[:n]]
        d.line(P, fill=(255, 245, 255), width=7)

def shadow(img, x, y, s=1.0, a=110):
    g = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ImageDraw.Draw(g).ellipse([x - 60 * s, y - 14 * s, x + 60 * s, y + 14 * s], fill=(0, 0, 0, a))
    img.alpha_composite(g)

def robot_arm(img, x, y, s):
    u = 12.5 * s
    d = ImageDraw.Draw(img)
    block(d, x + 3.9 * u, y - 16.2 * u, x + 7.3 * u, y - 8.0 * u, (150, 160, 175), max(2, int(0.35 * u)))
    for yy in (y - 14 * u, y - 11 * u):
        d.ellipse([x + 5.1 * u, yy - 0.5 * u, x + 6.1 * u, yy + 0.5 * u], fill=(90, 220, 255))
    d.line([x + 4.0 * u, y - 12.4 * u, x + 7.2 * u, y - 12.4 * u], fill=OUT, width=max(2, int(0.3 * u)))

def scar(img, x, y, s):
    u = 12.5 * s
    d = ImageDraw.Draw(img)
    d.line([x - 2.6 * u, y - 22.6 * u, x - 1.0 * u, y - 19.6 * u], fill=(190, 40, 50), width=max(3, int(0.45 * u)))
    for k in (0.3, 0.6):
        cx = lerp(x - 2.6 * u, x - 1.0 * u, k); cy = lerp(y - 22.6 * u, y - 19.6 * u, k)
        d.line([cx - 0.6 * u, cy + 0.3 * u, cx + 0.6 * u, cy - 0.3 * u], fill=(190, 40, 50), width=max(2, int(0.25 * u)))

def old_me(img, x, y, s, face="flat", arms="down", look=0.0, mouth_open=False):
    character(img, "npc1", x, y, s, colors=OLDZ, face=face, arms=arms, look=look, mouth_open=mouth_open)
    if arms == "down":
        robot_arm(img, x, y, s)
    scar(img, x + look * 12.5 * s, y, s)

def top_hat(img, x, y, s):
    u = 12.5 * s
    d = ImageDraw.Draw(img)
    block(d, x - 2.6 * u, y - 31 * u, x + 2.6 * u, y - 24.6 * u, (25, 25, 30), max(2, int(0.35 * u)))
    d.rectangle([x - 2.6 * u, y - 26.2 * u, x + 2.6 * u, y - 25.2 * u], fill=(200, 40, 50))
    block(d, x - 4.2 * u, y - 25 * u, x + 4.2 * u, y - 24 * u, (25, 25, 30), max(2, int(0.35 * u)))

def cowboy_hat(img, x, y, s):
    u = 12.5 * s
    d = ImageDraw.Draw(img)
    poly(d, [(x - 5.6 * u, y - 24.4 * u), (x + 5.6 * u, y - 24.4 * u), (x + 4.6 * u, y - 25.6 * u), (x - 4.6 * u, y - 25.6 * u)], (150, 100, 55), max(2, int(0.35 * u)))
    poly(d, [(x - 2.8 * u, y - 25.4 * u), (x + 2.8 * u, y - 25.4 * u), (x + 2.4 * u, y - 29 * u), (x, y - 28 * u), (x - 2.4 * u, y - 29 * u)], (150, 100, 55), max(2, int(0.35 * u)))
    d.rectangle([x - 2.7 * u, y - 26.4 * u, x + 2.7 * u, y - 25.6 * u], fill=(70, 40, 25))

def shades(img, x, y, s):
    u = 12.5 * s
    d = ImageDraw.Draw(img)
    d.rectangle([x - 2.8 * u, y - 21.4 * u, x + 2.8 * u, y - 20.2 * u], fill=(15, 15, 20))

def version(img, kind, x, y, s, t=0.0, face="smile", look=0.0, arms="down"):
    if kind == "old":
        old_me(img, x, y, s, face=face if face != "smile" else "flat", look=look, arms=arms)
    elif kind == "rich":
        character(img, "npc1", x, y, s, colors=RICH, face="smile", look=look, arms=arms); top_hat(img, x + look * 12.5 * s, y, s); shades(img, x + look * 12.5 * s, y, s)
    elif kind == "cowboy":
        character(img, "npc1", x, y, s, colors=COWB, face="smile", look=look, arms=arms); cowboy_hat(img, x + look * 12.5 * s, y, s)
    elif kind == "cat":
        cat(img, x - 20 * s, y, 1.6 * s, t)
    elif kind == "me":
        character(img, "npc1", x, y, s, colors=ZED, face=face, look=look, arms=arms)
    else:
        character(img, "npc1", x, y, s, colors=COPY[kind % len(COPY)], face=face, look=look, arms=arms)

def suitcase(img, x, y, s=1.0):
    d = ImageDraw.Draw(img)
    block(d, x - 50 * s, y - 80 * s, x + 50 * s, y, (120, 70, 50), 4)
    d.rectangle([x - 20 * s, y - 100 * s, x + 20 * s, y - 80 * s], outline=OUT, width=5)

def g_hook(img, t, T, L):
    cracked_sky(img, t, 0.75 + 0.25 * ease(clamp(t / 1.2)))
    house(img, 300, BASE + 40, 480, 420, (150, 120, 170), (80, 50, 90), lit=True, night=True)
    ground(img, BASE + 40, (60, 45, 80))
    t1 = at(L, 0, 0.0) - 0.2
    if t > t1:
        k = pop(t, t1, 0.4)
        portal(img, 820, BASE - 120, (200, 130, 255), t, r=int(150 * k) + 1)
        if t > t1 + 0.4:
            kk = ease(clamp((t - t1 - 0.4) / 0.8))
            shadow(img, lerp(820, 700, kk), BASE + 300, 1.2)
            character(img, "npc1", lerp(820, 700, kk), BASE + 300, 1.2, colors=COPY[0], face="smile", walk=t * 8 if kk < 1 else None, arms="down", look=-0.5)
            suitcase(img, lerp(820, 700, kk) + 95, BASE + 300, 1.0)
            if kk >= 1:
                card(img, 700, 820, 420, 110, "ANOTHER ME", (120, 60, 170), 60, a=pop(t, t1 + 1.2), ang=4)
    shadow(img, 330, BASE + 300, 1.2)
    character(img, "npc1", 330, BASE + 300, 1.2, colors=ZED, face="o" if t > t1 else "smile", look=0.5)
    return dict(zoom=1.04 + 0.08 * ease(t / T), fx=540, fy=1000)

def g_sky(img, t, T, L):
    g = ease(clamp((t - 0.1) / (L[0][1] * 0.8)))
    cracked_sky(img, t, 0.15 + 0.85 * g, y_off=80)
    town(img, t, night=True) if False else None
    d = ImageDraw.Draw(img)
    for i, (x, wc, rc) in enumerate(((-40, (120, 100, 150), (70, 40, 80)), (330, (100, 110, 150), (50, 50, 90)), (700, (140, 110, 130), (80, 40, 60)))):
        house(img, x, BASE - 20, 300, 300, wc, rc, lit=True, night=True)
    ground(img, BASE - 20, (50, 40, 70))
    rnd = random.Random(3)
    for i in range(16):  # falling glass shards
        x0 = rnd.uniform(80, 1000); sp = rnd.uniform(200, 380); ph = rnd.random()
        y = 300 + ((t * sp + ph * 900) % 900)
        s = rnd.uniform(10, 22)
        d.polygon([(x0, y - s), (x0 + s * 0.6, y), (x0, y + s * 0.7), (x0 - s * 0.5, y - s * 0.2)], fill=(235, 210, 255), outline=(255, 255, 255))
    for i, x in enumerate((180, 540, 900)):
        character(img, "npc1", x, BASE + 300, 0.9, colors=KIDS[i] if i != 1 else ZED, face="o", look=0)
    if t > at(L, 0, 0.55):
        big_text(img, "THE SKY CRACKED", 1080, 100, (230, 190, 255), a=pop(t, at(L, 0, 0.55)))
    return dict(zoom=1.12 - 0.1 * ease(t / T), fx=540, fy=600, shake=8 if at(L, 0, 0.55) < t < at(L, 0, 0.55) + 0.35 else 0)

def hallway(img, door_open=0.0, outside=True, t=0.0):
    d = ImageDraw.Draw(img)
    wall = (120, 95, 130)
    d.rectangle([0, 0, W, BASE], fill=wall)
    for y in range(140, BASE, 140):
        d.line([0, y, W, y], fill=shade(wall, 0.93), width=5)
    ground(img, BASE, (95, 70, 60))
    dx0, dx1, dy0 = 560, 960, 380
    d.rectangle([dx0 - 20, dy0 - 20, dx1 + 20, BASE], fill=(80, 55, 45), outline=OUT, width=5)
    if outside:
        g = gradient(dx1 - dx0, BASE - dy0, SKIES["crack"][0], SKIES["crack"][1])
        img.alpha_composite(g, (dx0, dy0))
        d.line([(dx0 + 60, dy0 + 40), (dx0 + 150, dy0 + 120), (dx0 + 120, dy0 + 220), (dx0 + 260, dy0 + 300)], fill=(255, 240, 255), width=6)
    dw = (dx1 - dx0) * (1 - door_open)
    if dw > 8:
        block(d, dx0, dy0, dx0 + dw, BASE, (150, 90, 60), 5)
        if dw > 40:
            d.ellipse([dx0 + dw - 50, (dy0 + BASE) / 2 - 12, dx0 + dw - 26, (dy0 + BASE) / 2 + 12], fill=(240, 200, 60), outline=OUT, width=3)
    return (dx0 + dx1) / 2

def g_knock(img, t, T, L):
    t_open = at(L, 0, 0.3)
    op = ease(clamp((t - t_open) / 0.5))
    cx = hallway(img, op, t=t)
    if op > 0.2:
        old_me(img, cx, BASE + 20, 1.25, face="flat", look=-0.4)
    character(img, "npc1", 230, BASE + 320, 1.45, colors=ZED, face="o" if op > 0.5 else "smile", look=0.6)
    if t < t_open + 0.2:
        a = pop(t, 0.1)
        big_text(img, "KNOCK", 300, 120, (255, 255, 255), a=a)
        if t > 0.5:
            big_text(img, "KNOCK", 440, 120, (255, 255, 255), a=pop(t, 0.5))
    labels = [(at(L, 0, 0.45), "IT WAS ME", (120, 60, 170)), (at(L, 0, 0.6), "OLDER", (90, 90, 110)),
              (at(L, 0, 0.7), "SCAR", (180, 40, 50)), (at(L, 0, 0.8), "ROBOT ARM", (40, 120, 170))]
    pos = [(760, 250), (420, 520), (420, 700), (430, 880)]
    for (t0, txt, col), (px, py) in zip(labels, pos):
        if t > t0:
            card(img, px, py, 60 + 36 * len(txt), 100, txt, col, 56, a=pop(t, t0), ang=-4)
    z = 1.0 + 0.25 * ease(clamp((t - at(L, 0, 0.55)) / 1.2))
    return dict(zoom=z, fx=760, fy=900)

def g_warning(img, t, T, L):
    sky(img, "doom")
    ruins(img, t, seed=7, col=(50, 30, 40), fire=True)
    particles(img, t, "ash", 40, seed=4)
    overlay(img, (40, 0, 20, 80))
    old_me(img, 540, BASE + 300, 2.0, face="sad" if t > at(L, 0, 0.5) else "flat", mouth_open=int(t * 7) % 2 == 0)
    if t < at(L, 0, 0.5):
        big_text(img, "A WORLD WHERE WE LOST", 300, 76, (255, 150, 120), a=pop(t, 0.15))
    else:
        bubble(img, 540, 300, "DON'T MAKE MY MISTAKES", 58)
    return dict(zoom=1.0 + 0.1 * ease(t / T), fx=540, fy=700)

def living_room(img):
    d = ImageDraw.Draw(img)
    wall = (110, 90, 140)
    d.rectangle([0, 0, W, BASE], fill=wall)
    for x in range(0, W, 110):
        d.line([x, 0, x, BASE], fill=shade(wall, 0.93), width=6)
    block(d, 120, 360, 520, 680, (30, 15, 50), 6)
    for pts in CRACKS[:3]:
        d.line([(120 + (x - 540) * 0.4 + 200, 360 + (y - 420) * 0.4 + 160) for x, y in pts[:5]], fill=(230, 200, 255), width=4)
    ground(img, BASE, (120, 85, 60))
    block(d, 600, BASE - 230, 1020, BASE - 60, (170, 60, 70), 5)  # sofa
    block(d, 600, BASE - 300, 1020, BASE - 200, (150, 50, 60), 5)

def g_more(img, t, T, L):
    living_room(img)
    arrivals = [(at(L, 0, 0.12), 0, 140), (at(L, 0, 0.38), 1, 340), (at(L, 0, 0.62), "rich", 560), (at(L, 0, 0.85), "cowboy", 800)]
    tags = {0: "ME #2", 1: "ME #3", "rich": "RICH ME", "cowboy": "COWBOY ME"}
    for t0, kind, x in arrivals:
        if t > t0:
            k = pop(t, t0, 0.3)
            y = BASE + 300 - 260 * (1 - k)
            portal(img, x, BASE - 100, (200, 130, 255), t, r=int(110 * (1 - k)) + 1) if k < 1 else None
            version(img, kind, x, y, 1.0, t, look=0.3)
            card(img, x, 380 if kind in (0, "rich") else 520, 70 + 34 * len(tags[kind]), 90, tags[kind], (120, 60, 170), 48, a=k, ang=-5 if x % 2 else 5)
    if t > L[1][0] - 0.1:
        k = pop(t, L[1][0])
        cat(img, 540, BASE + 380, 2.4 * k + 0.01, t)
        big_text(img, "ME?!", 720, 150, (255, 210, 80), a=k)
        z = 1.0 + 0.12 * ease(clamp((t - L[1][0]) / 0.6))
        return dict(zoom=z, fx=560, fy=900)
    return dict(zoom=1.0 + 0.04 * ease(t / T), fx=540, fy=900)

def g_bathroom(img, t, T, L):
    d = ImageDraw.Draw(img)
    wall = (90, 140, 150)
    d.rectangle([0, 0, W, BASE], fill=wall)
    for y in range(0, BASE, 80):
        for x in range((y // 80 % 2) * 40, W, 80):
            d.rectangle([x, y, x + 78, y + 78], outline=shade(wall, 0.9), width=2)
    ground(img, BASE, (200, 200, 205))
    block(d, 380, 380, 700, BASE, (230, 230, 235), 6)
    card(img, 540, 330, 380, 90, "BATHROOM", (40, 90, 160), 50)
    order = ["old", 0, "rich", 2, "cowboy", 3, 4, 5, 6, 1, "cat"]
    pos = [(110, 0.85), (260, 0.85), (820, 0.85), (970, 0.85), (180, 1.05), (400, 1.05), (680, 1.05), (900, 1.05), (300, 1.25), (560, 1.25), (800, 1.25)]
    shown = int(clamp((t - 0.1) / (L[0][1] * 0.7)) * 11 + 0.999)
    for i, ((x, s), kind) in enumerate(zip(pos, order)):
        if i < shown:
            jx = math.sin(t * 9 + i) * 10
            yy = BASE + 120 + (s - 0.85) * 900
            version(img, kind, x + jx, yy, s, t, face="o" if i % 2 else "flat", look=0.3 if x < 540 else -0.3, arms="reach" if i % 3 == 0 and kind not in ("old",) else "down")
    digital(img, f"x{max(1, shown)}", 880, 220, 150, (255, 230, 80))
    return dict(zoom=1.0 + 0.06 * ease(t / T), fx=540, fy=900, shake=4)

def g_whisper(img, t, T, L):
    living_room(img)
    overlay(img, (5, 0, 20, 170))
    g = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ImageDraw.Draw(g).ellipse([140, 600, 940, 1500], fill=(255, 200, 140, 60))
    img.alpha_composite(g.filter(ImageFilter.GaussianBlur(60)))
    lean = ease(clamp((t - 0.2) / 0.8))
    old_me(img, lerp(760, 680, lean), BASE + 340, 1.5, face="flat", look=-0.8)
    character(img, "npc1", 360, BASE + 340, 1.5, colors=ZED, face="o" if t > at(L, 0, 0.7) else "flat", look=0.6)
    if t > at(L, 0, 0.68):
        bubble(img, 620, 520, "count again...", 66)
    z = 1.0 + 0.3 * ease(clamp((t - at(L, 0, 0.55)) / 1.0))
    return dict(zoom=z, fx=540, fy=BASE - 80)

def g_count(img, t, T, L):
    d = ImageDraw.Draw(img)
    wall = (150, 120, 100)
    d.rectangle([0, 0, W, BASE], fill=wall)
    ground(img, BASE, (110, 80, 60))
    second = t > L[1][0]
    flick = second and int(t * 12) % 5 == 0
    lx = 540
    d.line([lx, 0, lx, 230], fill=OUT, width=5)
    poly(d, [(lx - 80, 300), (lx + 80, 300), (lx + 40, 230), (lx - 40, 230)], (240, 210, 120) if not flick else (90, 80, 60))
    kinds = ["old", 0, "rich", 1, 2, "me", 3, "cowboy", 4, 5, 6, "cat"]
    xs = [90 + i * 82 for i in range(12)]
    # wall shadows (only 11)
    if second:
        for i, x in enumerate(xs):
            if i == 5:
                continue
            g = Image.new("RGBA", img.size, (0, 0, 0, 0))
            ImageDraw.Draw(g).rounded_rectangle([x - 28, 640, x + 28, 940], radius=26, fill=(30, 15, 20, 120 if not flick else 40))
            img.alpha_composite(g.filter(ImageFilter.GaussianBlur(6)))
        k = pop(t, L[1][0] + 0.3)
        d = ImageDraw.Draw(img)
        x = xs[5]
        d.ellipse([x - 70, 650, x + 70, 930], outline=(255, 50, 50), width=int(10 * k) + 1)
        big_text(img, "?", 700, 140, (255, 60, 60), a=k)
    for i, (x, kind) in enumerate(zip(xs, kinds)):
        s = 0.72
        if kind == "cat":
            cat(img, x, BASE + 70, 0.9, t)
        else:
            version(img, kind, x, BASE + 170, s, t, face="flat" if second else "smile")
    block(d, 30, BASE + 40, 1050, BASE + 140, (130, 80, 50), 6)
    for i, x in enumerate(xs):
        n = int(clamp((t - at(L, 0, 0.15)) / max(0.1, at(L, 0, 0.95) - at(L, 0, 0.15))) * 12 + 0.999) if not second else 12
        if i < n:
            dd = ImageDraw.Draw(img)
            f = font(54); s = str(i + 1); tw = dd.textlength(s, font=f)
            dd.text((x - tw / 2, 1010 - (40 if i % 2 else 0)), s, font=f, fill=(255, 255, 255), stroke_width=5, stroke_fill=(0, 0, 0))
    if not second:
        if t > at(L, 0, 0.65):
            big_text(img, "12 CHAIRS", 380, 110, (255, 230, 80), a=pop(t, at(L, 0, 0.65)))
    else:
        big_text(img, "11 SHADOWS", 380, 120, (255, 70, 70), a=pop(t, L[1][0] + 0.2))
    z = 1.0 + (0.18 * ease(clamp((t - L[1][0] - 0.3) / 0.8)) if second else 0.03 * ease(t / T))
    return dict(zoom=z, fx=xs[5] if second else 540, fy=800 if second else 900, shake=6 if second and t < L[1][0] + 0.3 else 0)

# ============================================================ D1-P2  SPOIL IT, YOU VANISH — PART 2
def doorstep(img, t, sign_up=0.0):
    sky(img, "morning")
    d = ImageDraw.Draw(img)
    wall = (210, 190, 160)
    d.rectangle([0, 0, W, BASE], fill=wall)
    for y in range(60, BASE, 60):
        d.line([0, y, W, y], fill=shade(wall, 0.92), width=3)
    block(d, 330, 260, 750, BASE, (140, 80, 50), 6)
    d.ellipse([680, 740, 710, 770], fill=(240, 200, 60), outline=OUT, width=3)
    ground(img, BASE, (150, 150, 155))
    block(d, 280, BASE + 30, 800, BASE + 150, (170, 60, 60), 5)
    f = font(52); tw = d.textlength("WELCOME", font=f)
    d.text((540 - tw / 2, BASE + 55), "WELCOME", font=f, fill=(230, 200, 180))
    # the sign, lying face down
    sx, sy = 560, BASE + 60
    block(d, sx - 190, sy - 70 - sign_up * 40, sx + 190, sy + 30, (230, 220, 200), 6)
    d.rectangle([sx - 14, sy - 70, sx + 14, sy + 170], fill=(120, 85, 50), outline=OUT, width=4)

def h_hook(img, t, T, L):
    if t < L[1][0] - 0.1:
        tv = at(L, 0, 0.55)
        if t < tv:
            street_view(img, t)
        else:
            tt = t - tv
            street_view(img, t, leo_alpha=0.0, flash=clamp(1 - tt / 0.5))
            sparkle(img, 320, BASE - 50, t, 20, (200, 230, 255), seed=9, r=200)
            digital(img, "12:00", 540, 930, 150, (255, 60, 60))
        return dict(zoom=1.05 + 0.05 * ease(t / L[0][1]), fx=420, fy=1000, shake=10 if tv < t < tv + 0.35 else 0)
    doorstep(img, t)
    tt = t - L[1][0]
    if tt > 0.6:
        big_text(img, "ON MY DOORSTEP", 720, 96, (255, 230, 80), a=pop(t, L[1][0] + 0.6))
    return dict(zoom=1.0 + 0.2 * ease(clamp(tt / 1.6)), fx=560, fy=BASE + 40)

def h_sign(img, t, T, L):
    sky(img, "morning")
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, W, H], fill=(205, 185, 155))
    block(d, 90, 520, 990, 1180, (245, 240, 225), 10)
    for x in (90, 990):  # hands
        block(d, x - 60, 800, x + 60, 920, SKIN, 6)
    t0 = at(L, 0, 0.55)
    word = "BEHIND"
    n = int(clamp((t - t0) / 0.6) * len(word) + 0.999) if t > t0 else 0
    f = font(210)
    full = d.textlength(word, font=f)
    x = 540 - full / 2
    for i, ch in enumerate(word[:n]):
        d.text((x + math.sin(i * 2.1) * 6, 720 + math.cos(i * 1.3) * 10), ch, font=f, fill=(40, 35, 40))
        x += d.textlength(ch, font=f)
    if t < t0:
        big_text(img, "ONE WORD", 300, 120, (255, 255, 255), a=pop(t, 0.15))
    z = 1.0 + 0.12 * ease(clamp((t - t0) / 1.0))
    return dict(zoom=z, fx=540, fy=850, shake=6 if t0 + 0.6 < t < t0 + 0.9 else 0)

def h_school(img, t, T, L):
    school(img, "ROLL CALL")
    d = ImageDraw.Draw(img)
    names = ["MAX", "MIA", "ME", "LEO"]
    for i, nm in enumerate(names):
        f = font(54)
        a = 1.0
        if nm == "LEO":
            a = 1 - clamp((t - at(L, 0, 0.75)) / 0.6)
        col = tuple(int(lerp(40, 235, a)) for _ in range(3)) if nm == "LEO" else (235, 235, 225)
        d.text((260 + i * 150, 580), nm, font=f, fill=(int(lerp(40, 235, a)), int(lerp(70, 235, a)), int(lerp(55, 225, a))) if nm == "LEO" else (235, 235, 225))
    kids = [(120, KIDS[0]), (330, MAX), (750, KIDS[1]), (960, KIDS[2])]
    for x, c in kids:
        block(d, x - 90, BASE + 140, x + 90, BASE + 200, (190, 130, 70), 4)
        character(img, "npc1", x, BASE + 150, 0.9, colors=c, face="smile" if c is not MAX else "o", look=0.0)
    # Leo's empty spot
    k = clamp((t - at(L, 0, 0.45)) / 0.4)
    gx = 540
    for yy in range(BASE - 100, BASE + 200, 40):
        d.line([gx - 100, yy, gx - 100, yy + 20], fill=(255, 255, 255), width=5)
        d.line([gx + 100, yy, gx + 100, yy + 20], fill=(255, 255, 255), width=5)
    if t > at(L, 0, 0.45):
        big_text(img, "DESK: GONE", 960, 90, (255, 230, 80), a=pop(t, at(L, 0, 0.45)))
    if t > 0.3 and t < at(L, 0, 0.45):
        bubble(img, 760, 880, "WHO'S LEO?", 56)
    if t > at(L, 0, 0.78):
        big_text(img, "NAME: GONE", 1080, 90, (255, 90, 90), a=pop(t, at(L, 0, 0.78)))
    return dict(zoom=1.0 + 0.06 * ease(t / T), fx=540, fy=850)

def h_max(img, t, T, L):
    school(img, "")
    overlay(img, (20, 10, 30, 150))
    jit = math.sin(t * 40) * 6
    character(img, "npc1", 540 + jit, BASE + 300, 2.0, colors=MAX, face="o", tears=t * 0.8 if t > at(L, 0, 0.45) else 0.0)
    if t < at(L, 0, 0.45):
        big_text(img, "ONLY MAX REMEMBERED", 330, 84, (255, 255, 255), a=pop(t, 0.1))
    else:
        big_text(img, "TERRIFIED", 330, 130, (255, 80, 80), a=pop(t, at(L, 0, 0.45)))
    return dict(zoom=1.0 + 0.12 * ease(t / T), fx=540, fy=700)

def h_confess(img, t, T, L):
    tf = at(L, 0, 0.62)
    if t < tf:
        school(img, "")
        overlay(img, (20, 10, 30, 110))
        character(img, "npc1", 330, BASE + 360, 1.5, colors=MAX, face="sad", mouth_open=int(t * 7) % 2 == 0, look=0.5)
        character(img, "npc1", 800, BASE + 360, 1.5, colors=ME, face="o", look=-0.5)
        if t > at(L, 0, 0.05):
            bubble(img, 420, 420, "LEO DIDN'T SPOIL IT", 54)
        if t > at(L, 0, 0.42):
            big_text(img, "I DID.", 700, 140, (255, 80, 80), a=pop(t, at(L, 0, 0.42)))
        return dict(zoom=1.0 + 0.05 * ease(t / T), fx=540, fy=900)
    cafeteria(img)
    character(img, "npc1", 380, BASE + 300, 1.3, colors=LEO, face="flat", look=0.5)
    mouth_tape(img, 380, BASE + 300, 1.3)
    character(img, "npc1", 720, BASE + 300, 1.3, colors=MAX, face="smile", look=-0.8, arms="reach")
    table(img)
    bubble(img, 760, 620, "does everyone make it?", 52)
    big_text(img, "HIS QUESTION", 1560, 100, (255, 230, 80), a=pop(t, tf + 0.2))
    return dict(zoom=1.05 + 0.1 * ease(clamp((t - tf) / 1.2)), fx=640, fy=900, sepia=True)

def h_behind(img, t, T, L):
    school(img, "")
    second = t > L[1][0] - 0.05
    dark = clamp((t - at(L, 0, 0.5)) / 1.0)
    overlay(img, (10, 0, 20, int(80 + 120 * dark)))
    if t > at(L, 0, 0.5):  # the figure rising behind me
        rise = ease(clamp((t - at(L, 0, 0.5)) / 1.4))
        lay = Image.new("RGBA", img.size, (0, 0, 0, 0))
        character(lay, "npc1", 420, BASE + 420 + (1 - rise) * 500, 2.1, colors=dict(shirt=(15, 10, 20), pants=(10, 8, 15), hair=(10, 8, 15), hairstyle="short"), face="flat", arms="down")
        al = lay.split()[3].point(lambda v: int(v * 0.95))
        lay = Image.new("RGBA", img.size, (12, 6, 18, 255)); lay.putalpha(al)
        img.alpha_composite(lay)
        g = Image.new("RGBA", img.size, (0, 0, 0, 0))
        gd = ImageDraw.Draw(g)
        u = 12.5 * 2.1
        ey = BASE + 420 + (1 - rise) * 500 - 21 * u
        for ex in (420 - 1.5 * u, 420 + 1.5 * u):
            gd.ellipse([ex - 18, ey - 10, ex + 18, ey + 10], fill=(255, 255, 255, int(255 * rise)))
        img.alpha_composite(g.filter(ImageFilter.GaussianBlur(3)))
        img.alpha_composite(g)
    character(img, "npc1", 440, BASE + 420, 1.6, colors=ME, face="flat" if not second else "o", look=0.0)
    character(img, "npc1", 900, BASE + 420, 1.4, colors=MAX, face="o", arms="reach", look=-0.8, tint=(235, 235, 240))
    if second:
        big_text(img, "BEHIND.", 330, 150, (255, 60, 60), a=pop(t, L[1][0]))
        z = 1.0 + 0.4 * ease(clamp((t - L[1][0]) / 0.9))
        return dict(zoom=z, fx=420, fy=BASE - 120, shake=8 if t < L[1][0] + 0.3 else 0)
    return dict(zoom=1.0 + 0.05 * ease(t / T), fx=540, fy=900)

SCENE_FN4 = {
    "d5": dict(hook=g_hook, sky=g_sky, knock=g_knock, warning=g_warning, more=g_more, bathroom=g_bathroom, whisper=g_whisper, count=g_count),
    "d1p2": dict(hook=h_hook, sign=h_sign, school=h_school, max=h_max, confess=h_confess, behind=h_behind),
}

from scenes5 import SCENE_FN5
SCENE_FN4.update(SCENE_FN5)
