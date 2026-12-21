import math, random
from PIL import Image, ImageDraw, ImageFilter
from gfx import *
from zscenes import (BASE, SKIES, sky, horde, ruins, street, wall, particles, room, big_text, overlay, digital,
                     stars, moon, fog, zcolors, BRO, SAM, trees)

SKIES.update({
    "coldnight": ((6, 12, 32), (40, 70, 120)),
    "coldin": ((45, 60, 85), (75, 95, 125)),
    "purple": ((22, 6, 40), (105, 40, 125)),
    "doom": ((15, 4, 8), (85, 18, 35)),
    "cinema": ((10, 6, 14), (40, 20, 30)),
    "bluegrey": ((70, 90, 120), (150, 165, 185)),
})

def head_box(x, y, s):
    u = 12.5 * s
    return (x - 3.3 * u, y - 24.4 * u, x + 3.3 * u, y - 17.4 * u), u

def crown(img, x, y, s=1.0, a=1.0):
    d = ImageDraw.Draw(img)
    w = 70 * s; h = 45 * s
    pts = [(x - w / 2, y), (x - w / 2, y - h), (x - w / 4, y - h * 0.5), (x, y - h * 1.1), (x + w / 4, y - h * 0.5),
           (x + w / 2, y - h), (x + w / 2, y)]
    poly(d, pts, (int(240 * a), int(200 * a), int(60 * a)), 4)

# ============================================================ P2-A  RED BRACELET PART 2 (cold blue night)
def a_hook(img, t, T, L):
    sky(img, "coldin")
    room(img, night=True, wall=(70, 85, 115))
    d = ImageDraw.Draw(img)
    x, y = 640, BASE + 300
    laugh = t > L[1][0] and int(t * 6) % 2 == 0
    character(img, "npc1", 250, BASE + 330, 1.25, colors=BRO, face="sad", look=0.7)
    character(img, "npc1", x, y, 1.5, colors=SAM, face="smile", mouth_open=laugh, bite=True, bracelet=True, arms="down")
    if L[0][0] + 1.5 < t < L[1][0]:
        k = clamp((t - L[0][0] - 1.5) / 0.4)
        d.ellipse([x - 113 - 75, y - 210 - 75, x - 113 + 75, y - 210 + 75], outline=(255, 60, 60), width=int(10 * k) + 1)
        d.text((x - 330, y - 380), "DAYS OLD", font=font(56), fill=(255, 90, 90), stroke_width=5, stroke_fill=(0, 0, 0))
    if t > L[1][0]:
        for i, (hx, hy) in enumerate(((760, 820), (860, 700), (700, 640))):
            if t > L[1][0] + i * 0.25:
                d.text((hx, hy), "HA", font=font(70), fill=(255, 240, 150), stroke_width=5, stroke_fill=(0, 0, 0))
    z = 1.0 + 0.18 * ease(clamp((t - L[0][0] - 1.2) / 1.2)) if t < L[1][0] else 1.08
    return dict(zoom=z, fx=x - 60 if t < L[1][0] else 600, fy=y - 300)

def a_sleeve(img, t, T, L):
    sky(img, "coldin")
    room(img, night=False, wall=(120, 135, 160))
    d = ImageDraw.Draw(img)
    # close-up of an arm across the screen
    y0, y1 = 760, 960
    block(d, -20, y0, 860, y1, SKIN, 6)
    d.rounded_rectangle([820, y0 - 20, 1000, y1 + 20], radius=40, fill=SKIN, outline=OUT, width=6)
    bx, by = 520, 860
    d.ellipse([bx - 70, by - 45, bx + 70, by + 45], fill=(120, 30, 60), outline=(70, 10, 30), width=6)
    for k_ in range(5):
        tx = bx - 50 + k_ * 25
        d.line([tx, by - 25, tx, by + 25], fill=(60, 0, 20), width=5)
    k = ease(clamp((t - 0.6) / 1.6))
    sx = lerp(-40, 860, k)
    if sx > -20:
        block(d, -40, y0 - 30, sx, y1 + 30, SAM["shirt"], 6)
        for yy in range(int(y0), int(y1), 40):
            d.line([-40, yy, sx - 10, yy + 10], fill=shade(SAM["shirt"], 0.85), width=4)
    n = 1 + int(max(0, t - 0.4) / 0.35)
    big_text(img, f"DAY {n}", 330, 140, (255, 255, 255))
    if t > L[0][0] + 0.3:
        d.text((300, 1080), "TELL NO ONE", font=font(72), fill=(255, 90, 90), stroke_width=6, stroke_fill=(0, 0, 0))
    return dict(zoom=1.0 + 0.06 * ease(t / T), fx=540, fy=860)

def a_gate(img, t, T, L):
    sky(img, "bluegrey")
    top = 700
    wall(img, top, t, gate=0.15, lights=False, col=(110, 115, 125))
    d = ImageDraw.Draw(img)
    block(d, 330, top + 60, 750, top + 190, (240, 230, 200))
    d.text((365, top + 85), "SLEEVES UP", font=font(64), fill=(200, 30, 40))
    ground(img, BASE + 20, (90, 95, 100))
    character(img, "npc1", 960, BASE + 300, 1.2, colors=dict(shirt=(50, 70, 60), pants=(40, 45, 40), hair=(30, 30, 30), hairstyle="short"), arms="hold", face="flat", look=-0.8)
    rnd = random.Random(3)
    q = ease(clamp(t / T)) * 120
    for i in range(4):
        cx = 820 - i * 150 + q * 0.2
        character(img, "npc1", cx, BASE + 300, 1.05, colors=zcolors(rnd) | dict(hair=(60, 45, 30)), arms="up", face="flat", look=0.6)
    character(img, "npc1", 160 + q * 0.2, BASE + 330, 1.15, colors=BRO, face="o", look=0.5)
    character(img, "npc1", 260 + q * 0.2, BASE + 330, 0.85, colors=SAM, face="o", arms="down")
    return dict(zoom=1.0 + 0.12 * ease(t / T), fx=lerp(540, 300, ease(t / T)), fy=1080)

def a_swap(img, t, T, L):
    sky(img, "bluegrey")
    top = 640
    wall(img, top, t, gate=0.0, lights=False, col=(110, 115, 125))
    ground(img, BASE + 20, (90, 95, 100))
    m = L[0][0] + (L[0][1] - L[0][0]) * 0.55
    done = t > m
    character(img, "npc1", 320, BASE + 520, 1.9, colors=BRO, face="o" if t < L[1][0] else "sad", bracelet=done, arms="reach")
    character(img, "npc1", 760, BASE + 520, 1.4, colors=SAM, face="smile" if t < L[1][0] else "sad",
              bracelet=not done and t < m - 0.5, arms="reach", tears=t if t > L[1][0] else 0)
    if m - 0.5 < t < m:
        k = (t - (m - 0.5)) / 0.5
        d = ImageDraw.Draw(img)
        bx = lerp(720, 420, k); by = BASE + 140 - 80 * math.sin(math.pi * k)
        d.ellipse([bx - 40, by - 18, bx + 40, by + 18], outline=(230, 30, 40), width=14)
    if t > L[1][0]:
        bubble(img, 700, BASE - 330, "They'll let you in.", 50)
        if t > L[1][0] + 1.0:
            bubble(img, 760, BASE - 170, "Not me.", 54, col=(255, 220, 220))
    return dict(zoom=1.05 + 0.1 * ease(t / T), fx=560, fy=1150)

def a_walk(img, t, T, L):
    sky(img, "dusk")
    ruins(img, t, seed=14, col=(50, 55, 75), fire=False)
    street(img, (65, 68, 80))
    k = ease(clamp((t - 0.3) / (T - 0.6)))
    sx = lerp(330, 760, k)
    part = ease(clamp((t - L[1][0]) / 1.2)) if t > L[1][0] else 0.0
    rnd = random.Random(77)
    zs = []
    for i in range(16):
        y = BASE + 40 + rnd.random() * 300
        zs.append((y, lerp(380, 1180, rnd.random()), zcolors(rnd), rnd.uniform(0, 6)))
    zs.sort()
    drew_sam = False
    for y, x, c, ph in zs:
        if not drew_sam and y > BASE + 250:
            character(img, "npc1", sx, BASE + 250, 1.0, colors=SAM, walk=t * 6, arms="walk", face="flat", bite=True)
            if part > 0.3:
                crown(img, sx + 4, BASE + 250 - 315, 1.0, clamp((part - 0.3) / 0.4))
            drew_sam = True
        dx = x - sx
        if abs(dx) < 300:
            x = x + math.copysign(1, dx if dx != 0 else 1) * (300 - abs(dx)) * part
        s = lerp(0.65, 1.1, (y - BASE - 40) / 300)
        character(img, "npc1", x, y, s, walk=t * 4 + ph, arms="zombie", face="zombie", zombie=1.0, colors=c, look=-0.7 if part > 0 else 0)
    if not drew_sam:
        character(img, "npc1", sx, BASE + 250, 1.0, colors=SAM, walk=t * 6, arms="walk", face="flat", bite=True)
    character(img, "npc1", 120, BASE + 380, 1.25, colors=BRO, arms="reach", face="o", bracelet=True)
    return dict(zoom=1.0 + 0.1 * ease(t / T), fx=sx, fy=1080)

def a_wait(img, t, T, L):
    sky(img, "coldnight"); stars(img, t, seed=4)
    moon(img, 820, 240, 60)
    top = 880
    wall(img, top, t, gate=0, lights=True, col=(90, 100, 120))
    character(img, "npc1", 540, top - 70, 0.85, colors=BRO, face="o", bracelet=True)
    ground(img, BASE + 20, (35, 40, 55))
    horde(img, t, 26, seed=91, frozen=True, y0=BASE + 80, y1=BASE + 330, s0=0.6, s1=1.15, x0=-80, x1=1160)
    if t > L[1][0]:
        a = clamp((t - L[1][0]) / 0.8)
        character(img, "npc1", 540, BASE + 400, 1.2, colors=SAM, face="smile", alpha=a, zombie=0.4, bite=True)
    if t > L[0][0] + 2.0:
        big_text(img, "SILENT", 330, 130, (200, 220, 255))
    z = 1.0 + 0.05 * ease(t / T) + (0.12 * ease(clamp((t - L[1][0]) / 1.5)) if t > L[1][0] else 0)
    return dict(zoom=z, fx=540, fy=1150 if t > L[1][0] else 1000)

# ============================================================ D8  DOOM / THOUSANDS OF STARKS (explainer)
NAR = dict(shirt=(60, 180, 200), pants=(40, 40, 60), hair=(35, 25, 20), hairstyle="short")
GREY = dict(shirt=(105, 108, 118), pants=(70, 72, 82), hair=(90, 92, 100), hairstyle="short")

def block_head(img, x, y, s, glow=1.0, crack=0.0, split=0.0):
    (x0, y0, x1, y1), u = head_box(x, y, s)
    d = ImageDraw.Draw(img)
    pad = 0.8 * u
    if split > 0:
        g = Image.new("RGBA", img.size, (0, 0, 0, 0))
        ImageDraw.Draw(g).ellipse([x0 - 4 * u, y0 - 4 * u, x1 + 4 * u, y1 + 4 * u], fill=(255, 250, 220, int(200 * split)))
        img.alpha_composite(g.filter(ImageFilter.GaussianBlur(3 * u)))
        off = split * 6 * u
        block(d, x0 - pad - off, y0 - pad, (x0 + x1) / 2 - off, y1 + pad, (120, 122, 132), max(3, int(0.4 * u)))
        block(d, (x0 + x1) / 2 + off, y0 - pad, x1 + pad + off, y1 + pad, (120, 122, 132), max(3, int(0.4 * u)))
        f = font(int(9 * u))
        tw = d.textlength("?", font=f)
        d.text(((x0 + x1) / 2 - tw / 2, y0 - 2 * u), "?", font=f, fill=(40, 30, 50, int(255 * split)), stroke_width=4, stroke_fill=(255, 255, 255))
        return
    block(d, x0 - pad, y0 - pad, x1 + pad, y1 + pad, (120, 122, 132), max(3, int(0.4 * u)))
    for yy in (y0 + 2.2 * u, y0 + 4.6 * u):
        d.line([x0 - pad, yy, x1 + pad, yy], fill=(95, 97, 106), width=max(2, int(0.3 * u)))
    ey = y0 + 2.6 * u
    g = Image.new("RGBA", img.size, (0, 0, 0, 0))
    gd = ImageDraw.Draw(g)
    for ex in (x0 + 1.3 * u, x1 - 2.6 * u):
        gd.rectangle([ex - 0.5 * u, ey - 0.6 * u, ex + 1.8 * u, ey + 0.9 * u], fill=(190, 90, 255, int(220 * glow)))
    img.alpha_composite(g.filter(ImageFilter.GaussianBlur(u)))
    for ex in (x0 + 1.3 * u, x1 - 2.6 * u):
        d.rectangle([ex, ey - 0.3 * u, ex + 1.3 * u, ey + 0.6 * u], fill=(240, 210, 255))
    if crack > 0:
        cx = (x0 + x1) / 2
        pts = [(cx, y0 - pad), (cx - 0.8 * u, y0 + 1.5 * u), (cx + 0.6 * u, y0 + 3 * u), (cx - 0.5 * u, y0 + 4.5 * u), (cx + 0.4 * u, y1 + pad)]
        n = max(2, int(len(pts) * crack))
        d.line(pts[:n], fill=(255, 250, 220), width=max(3, int(0.5 * u)))

def villain(img, x, y, s, glow=1.0, arms="down"):
    character(img, "npc1", x, y, s, colors=GREY, arms=arms, face="flat")
    block_head(img, x, y, s, glow)

def hazard(img, y0, h, t):
    d = ImageDraw.Draw(img)
    d.rectangle([0, y0, W, y0 + h], fill=(250, 200, 30))
    off = (t * 120) % 120
    for x in range(-240, W + 240, 120):
        d.polygon([(x + off, y0), (x + 60 + off, y0), (x + 60 + off - h, y0 + h), (x + off - h, y0 + h)], fill=(20, 20, 20))
    d.rectangle([0, y0, W, y0 + h], outline=OUT, width=5)

def popcorn(img, x, y, s=1.0):
    d = ImageDraw.Draw(img)
    w, h = 110 * s, 140 * s
    for i in range(9):
        px = x - w / 2 + (i % 5) * w / 4.5; py = y - h - 20 * s - (i // 5) * 24 * s
        d.ellipse([px - 18 * s, py - 18 * s, px + 18 * s, py + 18 * s], fill=(255, 245, 210), outline=OUT, width=3)
    poly(d, [(x - w / 2, y - h), (x + w / 2, y - h), (x + w * 0.4, y), (x - w * 0.4, y)], (230, 50, 50), 4)
    for k in (-0.2, 0.15):
        d.polygon([(x + k * w, y - h), (x + k * w + w * 0.15, y - h), (x + k * w * 0.8 + w * 0.12, y), (x + k * w * 0.8, y)], fill=(250, 250, 250))

def d_warning(img, t, T, L):
    sky(img, "cinema")
    d = ImageDraw.Draw(img)
    # cinema screen glow
    g = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ImageDraw.Draw(g).rectangle([80, 560, 1000, 980], fill=(230, 60, 60, 120 + int(60 * math.sin(t * 10))))
    img.alpha_composite(g.filter(ImageFilter.GaussianBlur(30)))
    d.rectangle([110, 590, 970, 950], fill=(150, 20, 30), outline=OUT, width=6)
    f = font(150)
    for i, w_ in enumerate(("SPOILER", "ALERT")):
        tw = d.textlength(w_, font=f)
        d.text((W / 2 - tw / 2, 600 + i * 160), w_, font=f, fill=(255, 230, 60) if int(t * 4) % 2 == 0 else (255, 255, 255), stroke_width=8, stroke_fill=(0, 0, 0))
    for row in range(2):
        for i in range(7):
            sx = i * 170 - 30 + row * 60
            block(d, sx, 1230 + row * 140, sx + 140, 1330 + row * 140, (110, 30, 45))
    character(img, "npc1", 540, BASE + 300, 1.4, colors=NAR, face="o", arms="hold")
    popcorn(img, 640, BASE + 60, 1.0)
    hazard(img, 1630, 60, t); hazard(img, 1790, 60, -t)
    return dict(zoom=1.0 + 0.05 * ease(t / T), fx=540, fy=980, shake=4 if t < 0.6 else 0)

def d_unmask(img, t, T, L):
    sky(img, "doom")
    d = ImageDraw.Draw(img)
    if int(t * 3) % 5 == 0:
        overlay(img, (255, 255, 255, 40))
    ruins(img, t, seed=21, col=(40, 30, 45), fire=True)
    ground(img, BASE, (45, 35, 45))
    crack = clamp((t - L[0][0] - 1.2) / 0.8)
    split = clamp((t - L[1][0] - 0.2) / 0.8) if t > L[1][0] else 0.0
    s = 3.0
    x, y = 540, BASE + 820
    character(img, "npc1", x, y, s, colors=GREY, face="flat")
    block_head(img, x, y, s, 1.0, crack=crack, split=split)
    if t > L[1][0] + 1.0:
        f = font(66)
        txt = "TONY STARK'S FACE?"
        tw = d.textlength(txt, font=f)
        d.text((W / 2 - tw / 2, 300), txt, font=f, fill=(255, 230, 80), stroke_width=6, stroke_fill=(0, 0, 0))
    return dict(zoom=1.0 + 0.1 * ease(t / T), fx=540, fy=700, shake=10 if L[0][0] + 1.2 < t < L[0][0] + 1.7 else 0)

def d_line(img, t, T, L):
    sky(img, "black")
    d = ImageDraw.Draw(img)
    if t < L[1][0]:
        for i in range(24):
            h = 40 + 260 * abs(math.sin(t * 9 + i * 0.7)) * (0.5 + 0.5 * math.sin(i * 1.3))
            x = 120 + i * 36
            d.rectangle([x, 900 - h / 2, x + 22, 900 + h / 2], fill=(220, 40, 60))
        big_text(img, "THE LINE", 450, 120, (255, 255, 255))
    else:
        tt = t - L[1][0]
        n = int(clamp(tt / (L[1][1] - L[1][0])) * 220) + 1
        for i in range(n):
            cx = 70 + (i % 16) * 60; cy = 420 + (i // 16) * 72
            c = (150, 150, 160)
            d.ellipse([cx - 13, cy - 13, cx + 13, cy + 13], fill=c)
            d.rectangle([cx - 15, cy + 15, cx + 15, cy + 50], fill=c)
        overlay(img, (0, 0, 0, 110))
        num = min(1000, int(10 ** (1 + 2 * clamp(tt / 1.6))))
        digital(img, f"{num:,}" + ("+" if num >= 1000 else ""), 540, 720, 200, (255, 50, 70))
        f = font(76)
        txt = "\"I'VE KILLED THOUSANDS\""
        tw = d.textlength(txt, font=f)
        d.text((W / 2 - tw / 2, 1000), txt, font=f, fill=(255, 255, 255), stroke_width=7, stroke_fill=(120, 0, 20))
    return dict(zoom=1.0 + 0.08 * ease(t / T), fx=540, fy=800)

def card(img, x, y, w, h, txt, col, sz=70, a=1.0, ang=0):
    layer = Image.new("RGBA", (int(w + 40), int(h + 40)), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    block(d, 20, 20, 20 + w, 20 + h, col, 6)
    f = font(sz)
    lines = txt.split("\n")
    for i, ln in enumerate(lines):
        tw = d.textlength(ln, font=f)
        d.text((20 + w / 2 - tw / 2, 20 + h / 2 - len(lines) * sz * 0.6 + i * sz * 1.15), ln, font=f, fill=(255, 255, 255), stroke_width=5, stroke_fill=(0, 0, 0))
    if ang:
        layer = layer.rotate(ang, resample=Image.BICUBIC, expand=True)
    if a < 1:
        layer.putalpha(layer.split()[3].point(lambda v: int(v * a)))
    img.alpha_composite(layer, (int(x - layer.size[0] / 2), int(y - layer.size[1] / 2)))

def d_who(img, t, T, L):
    sky(img, "purple"); stars(img, t, seed=8)
    ground(img, BASE, (60, 40, 80))
    character(img, "npc1", 540, BASE + 300, 1.4, colors=NAR, arms="wide", face="flat")
    mid = L[0][0] + (L[0][1] - L[0][0]) * 0.55
    k = ease(clamp((t - 0.1) / 0.4))
    if t < L[1][0]:
        card(img, lerp(-300, 540, k), 520, 640, 200, "EVIL TONY?", (170, 40, 60), 90)
        if t > mid:
            d = ImageDraw.Draw(img)
            kk = clamp((t - mid) / 0.25)
            r = 170 * (2 - kk)
            d.line([540 - r, 520 - r * 0.7, 540 + r, 520 + r * 0.7], fill=(255, 40, 40), width=34)
            d.line([540 - r, 520 + r * 0.7, 540 + r, 520 - r * 0.7], fill=(255, 40, 40), width=34)
            big_text(img, "FEIGE: NO", 780, 90, (255, 230, 80))
    else:
        k2 = ease(clamp((t - L[1][0]) / 0.4))
        card(img, lerp(1400, 540, k2), 560, 820, 260, "VICTOR\nVON DOOM", (70, 90, 80), 96)
    return dict(zoom=1.0 + 0.06 * ease(t / T), fx=540, fy=900)

PORTALS = [(220, 560, (60, 220, 255)), (800, 480, (255, 120, 40)), (540, 820, (140, 255, 120)), (200, 1080, (255, 70, 200)), (860, 1040, (255, 230, 70))]

def portal(img, x, y, col, t, r=150, dead=False):
    g = Image.new("RGBA", img.size, (0, 0, 0, 0))
    gd = ImageDraw.Draw(g)
    c = (90, 90, 90) if dead else col
    gd.ellipse([x - r * 1.3, y - r * 1.6, x + r * 1.3, y + r * 1.6], fill=c + (90,))
    img.alpha_composite(g.filter(ImageFilter.GaussianBlur(25)))
    d = ImageDraw.Draw(img)
    for i in range(4):
        rr = r * (1 - i * 0.2)
        a = t * 3 + i
        d.ellipse([x - rr, y - rr * 1.3, x + rr, y + rr * 1.3], outline=shade(c, 1 - i * 0.15), width=10)
    d.ellipse([x - r * 0.35, y - r * 0.45, x + r * 0.35, y + r * 0.45], fill=(15, 10, 25))

def d_theory(img, t, T, L):
    sky(img, "purple"); stars(img, t, seed=5, n=110, ymax=1900)
    rnd = random.Random(12)
    hunt = t > L[1][0]
    step = (t - L[1][0]) / max(0.5, (L[1][1] - L[1][0]) / len(PORTALS)) if hunt else -1
    for i, (x, y, c) in enumerate(PORTALS):
        dead = hunt and i < int(step)
        portal(img, x, y, c, t, 130, dead)
        if not dead:
            character(img, "npc1", x, y + 120, 0.6, colors=dict(shirt=c, pants=(50, 50, 70), hair=(60, 40, 30), hairstyle="short"),
                      face="smile" if not hunt else "o", arms="wave", walk=t * 4 + i)
        else:
            d = ImageDraw.Draw(img)
            d.line([x - 70, y - 70, x + 70, y + 70], fill=(255, 40, 40), width=18)
            d.line([x - 70, y + 70, x + 70, y - 70], fill=(255, 40, 40), width=18)
    if hunt:
        j = min(len(PORTALS) - 1, max(0, int(step)))
        x, y, _ = PORTALS[j]
        villain(img, x + 110, y + 160, 0.8)
    card(img, 540, 260, 560, 130, "FAN THEORY", (230, 170, 20), 78, ang=-6)
    return dict(zoom=1.0 + 0.05 * ease(t / T), fx=540, fy=900)

def d_graveyard(img, t, T, L):
    sky(img, "night"); stars(img, t, seed=3)
    moon(img, 860, 260, 55)
    d = ImageDraw.Draw(img)
    pan = t * 160
    nums = [1, 2, 7, 19, 57, 112, 340, 801, 1200, 2048, 3333, 4000, 5121, 6789, 8000, 9999]
    for row, (yb, sc) in enumerate(((900, 0.45), (1080, 0.7), (1350, 1.0))):
        d.rectangle([0, yb - 10, W, H], fill=shade((30, 45, 40), 0.7 + row * 0.15))
        spacing = 330 * sc
        k0 = int((pan * sc) // spacing)
        for k in range(k0 - 1, k0 + int(W / spacing) + 3):
            x = k * spacing - pan * sc + (row * 70)
            w, h = 220 * sc, 300 * sc
            d.rounded_rectangle([x, yb - h, x + w, yb], radius=int(90 * sc), fill=(140, 140, 150), outline=OUT, width=4)
            n = nums[(k * 3 + row * 5) % len(nums)] + (row * 1000 if row == 0 else 0)
            f = font(int(36 * sc))
            for i, ln in enumerate(("VARIANT", f"#{n:,}")):
                tw = d.textlength(ln, font=f)
                d.text((x + w / 2 - tw / 2, yb - h * 0.72 + i * 46 * sc), ln, font=f, fill=(50, 50, 60))
    fog(img, t, 900, 1500, 70)
    big_text(img, "NEVER ENDS", 330, 120, (210, 230, 255), a=clamp(t / 0.5))
    return dict(zoom=1.0 + 0.08 * ease(t / T), fx=540, fy=1000)

def d_pod(img, t, T, L):
    sky(img, "night"); stars(img, t, seed=9)
    ground(img, BASE, (55, 50, 60))
    d = ImageDraw.Draw(img)
    hit = L[0][0] + 2.2
    if t < hit:
        k = clamp((t - 0.2) / (hit - 0.2))
        px, py = lerp(1150, 520, k), lerp(-100, BASE - 60, k)
        g = Image.new("RGBA", img.size, (0, 0, 0, 0))
        gd = ImageDraw.Draw(g)
        for i in range(10):
            tx, ty = px + i * 50, py - i * 130 * (1 - 0.2)
            gd.ellipse([tx - 40 + i * 4, ty - 40, tx + 40 - i * 4, ty + 40], fill=(255, 150 - i * 10, 40, 200 - i * 18))
        img.alpha_composite(g.filter(ImageFilter.GaussianBlur(14)))
        d.rounded_rectangle([px - 90, py - 55, px + 90, py + 55], radius=50, fill=(180, 185, 195), outline=OUT, width=5)
    else:
        tt = t - hit
        if tt < 0.25:
            overlay(img, (255, 255, 230, int(255 * (1 - tt / 0.25))))
        d.ellipse([240, BASE - 30, 840, BASE + 110], fill=(30, 25, 30))
        for i in range(6):
            sy = BASE - 120 - i * 110 - (tt * 60) % 110
            g = Image.new("RGBA", img.size, (0, 0, 0, 0))
            ImageDraw.Draw(g).ellipse([440 - 80 - i * 20, sy - 60, 640 + 80 + i * 20, sy + 60], fill=(90, 85, 95, 70))
            img.alpha_composite(g.filter(ImageFilter.GaussianBlur(20)))
        d.rounded_rectangle([330, BASE - 150, 750, BASE + 40], radius=90, fill=(180, 185, 195), outline=OUT, width=6)
        f = font(40)
        d.text((365, BASE - 80), "STARK SOLUTIONS", font=f, fill=(60, 60, 70))
        on = int(t * 3) % 2 == 0
        g = Image.new("RGBA", img.size, (0, 0, 0, 0))
        ImageDraw.Draw(g).ellipse([520, BASE - 230, 600, BASE - 150], fill=(255, 60, 60, 230 if on else 40))
        img.alpha_composite(g.filter(ImageFilter.GaussianBlur(10)))
        d.ellipse([545, BASE - 205, 575, BASE - 175], fill=(255, 90, 90) if on else (90, 40, 40))
        if t > L[1][0]:
            big_text(img, "THE ONE", 330, 120, (255, 230, 80))
            big_text(img, "DOOM MISSED", 470, 120, (255, 230, 80))
    return dict(zoom=1.0 + 0.1 * ease(t / T), fx=540, fy=1050, shake=14 if hit < t < hit + 0.6 else 0)

def d_end(img, t, T, L):
    a = Image.new("RGBA", img.size, (0, 0, 0, 0))
    img.alpha_composite(Image.new("RGBA", img.size, (90, 15, 25, 255)))
    d = ImageDraw.Draw(img)
    d.polygon([(620, 0), (W, 0), (W, H), (460, H)], fill=(25, 60, 130))
    stars(img, t, seed=2, n=60, ymax=1900)
    villain(img, 280, BASE + 380, 1.6, glow=0.8 + 0.2 * math.sin(t * 5))
    character(img, "npc1", 820, BASE + 380, 1.1, colors=dict(shirt=(200, 60, 50), pants=(60, 60, 80), hair=(40, 30, 25), hairstyle="short"), face="flat", arms="hold")
    k = clamp((t - 0.3) / 0.4)
    f = font(int(200 * (1.6 - 0.6 * k)))
    tw = d.textlength("VS", font=f)
    d.text((W / 2 - tw / 2, 680), "VS", font=f, fill=(255, 230, 60), stroke_width=10, stroke_fill=(0, 0, 0))
    big_text(img, "SECRET WARS?", 330, 110, (255, 255, 255))
    return dict(zoom=1.0 + 0.06 * ease(t / T), fx=540, fy=1000)

SCENE_FN2 = {
    "p2a": dict(hook=a_hook, sleeve=a_sleeve, gate=a_gate, swap=a_swap, walk=a_walk, wait=a_wait),
    "d8": dict(warning=d_warning, unmask=d_unmask, line=d_line, who=d_who, theory=d_theory, graveyard=d_graveyard, pod=d_pod, end=d_end),
}

# ============================================================ P2-B  WHAT THEY THINK PART 2 (warm dusk orange)
from zscenes import GIRL, DAD

def b_hook(img, t, T, L):
    sky(img, "dusk")
    top = 980
    wall(img, top, t, gate=0, lights=False, col=(130, 100, 90))
    ground(img, BASE + 20, (70, 50, 45))
    character(img, "npc1", 540, top - 70, 1.0, colors=GIRL, face="smile" if t < L[1][0] else "o", look=0.3)
    horde(img, t, 7, seed=33, speed=12, y0=BASE + 120, y1=BASE + 260, s0=0.7, s1=0.9)
    if L[0][0] + 1.6 < t < L[1][0]:
        bubble(img, 300, 640, "Goodnight, kiddo.", 48, col=(255, 230, 170))
    if t > L[1][0] + 0.6:
        bubble(img, 330, 640, "...", 80, col=(255, 190, 150))
    return dict(zoom=1.0 + 0.1 * ease(t / T), fx=540, fy=1000)

def b_message(img, t, T, L):
    sky(img, "black")
    d = ImageDraw.Draw(img)
    for i in range(30):
        x = (i * 97 + t * 40) % W; y = 300 + (i * 211) % 1300
        d.ellipse([x - 3, y - 3, x + 3, y + 3], fill=(255, 160, 90))
    g = Image.new("RGBA", img.size, (0, 0, 0, 0))
    gd = ImageDraw.Draw(g)
    gd.ellipse([140, 520, 940, 1220], fill=(255, 140, 60, 70))
    img.alpha_composite(g.filter(ImageFilter.GaussianBlur(60)))
    lines = [("OPEN", 0.0), ("THE GATE,", 0.35), ("KIDDO.", 0.7), ("I'M NOT", 1.3), ("ALONE.", 1.7)]
    for i, (w_, dt) in enumerate(lines):
        if t > L[0][0] + dt:
            a = clamp((t - L[0][0] - dt) / 0.25)
            wob = 6 * math.sin(t * 5 + i)
            big_text(img, w_, 520 + i * 150 + wob, 130, (255, 200, 140) if i < 3 else (255, 90, 80), a=a)
    return dict(zoom=1.0 + 0.08 * ease(t / T), fx=540, fy=900, shake=3 if t > L[0][0] + 1.3 else 0)

def b_wall(img, t, T, L):
    sky(img, "dusk"); stars(img, t, seed=6, n=40, ymax=500)
    top = 760
    wall(img, top, t, gate=0, lights=False, col=(130, 100, 90))
    character(img, "npc1", 540, top - 70, 0.75, colors=GIRL, face="o")
    ground(img, BASE + 20, (60, 45, 45))
    horde(img, t, 30, seed=71, frozen=True, y0=BASE + 60, y1=BASE + 250, s0=0.5, s1=0.85, x0=-80, x1=1160)
    character(img, "npc1", 540, BASE + 420, 1.3, colors=DAD, face="zombie", zombie=1.0, arms="down", look=0.0)
    if t > L[1][0]:
        big_text(img, "STILL", 430, 140, (255, 220, 180), a=clamp((t - L[1][0]) / 0.3))
    return dict(zoom=1.0 + 0.12 * ease(t / T), fx=540, fy=1150 if t > L[0][0] + 1.5 else 900)

def b_thoughts(img, t, T, L):
    sky(img, "dusk"); ruins(img, t, seed=17, col=(70, 50, 55), fire=False)
    ground(img, BASE, (60, 45, 45))
    home = t > L[1][0] + 1.4
    horde(img, t, 16, seed=44, frozen=True, y0=BASE + 40, y1=BASE + 330, s0=0.6, s1=1.15,
          bubble_txt=("HOME" if home else ("..." if t > L[0][0] + 0.8 else None)), bubble_from=0.0)
    character(img, "npc1", 540, BASE + 420, 1.3, colors=DAD, face="zombie", zombie=1.0)
    if t > L[1][0] and not home:
        d = ImageDraw.Draw(img)
        f = font(100)
        txt = "HUNGRY"
        tw = d.textlength(txt, font=f)
        d.text((W / 2 - tw / 2, 520), txt, font=f, fill=(150, 150, 150), stroke_width=6, stroke_fill=(0, 0, 0))
        d.line([W / 2 - tw / 2 - 20, 590, W / 2 + tw / 2 + 20, 590], fill=(255, 50, 50), width=16)
    if home:
        k = clamp((t - L[1][0] - 1.4) / 0.3)
        big_text(img, "HOME", 340, int(170 * (0.7 + 0.3 * k)), (255, 210, 120))
    return dict(zoom=1.0 + 0.1 * ease(t / T), fx=540, fy=1050)

def b_families(img, t, T, L):
    sky(img, "dusk")
    ground(img, BASE, (110, 140, 80))
    hs = [(40, (220, 190, 160), (150, 70, 60)), (390, (200, 200, 220), (80, 90, 130)), (740, (230, 210, 150), (120, 80, 60))]
    for x0, wc, rc in hs:
        house(img, x0, BASE - 40, 300, 300, wc, rc, lit=True, night=True)
    rnd = random.Random(8)
    fams = [("mom", 190), ("kid", 540), ("momO", 890)]
    for who, x in fams:
        character(img, who, x, BASE + 120, 0.75, face="sad" if t < L[1][0] else "smile", arms="down" if t < L[1][0] else "wave", walk=t * 3)
    if t > L[1][0]:
        a = clamp((t - L[1][0]) / 0.8)
        for i, (who, x) in enumerate(fams):
            c = zcolors(random.Random(i + 3))
            character(img, "npc1", x, BASE + 380, 1.0, colors=c, zombie=1.0, face="zombie", alpha=a, look=0.0)
    else:
        d = ImageDraw.Draw(img)
        f = font(64)
        txt = "NOT AN ATTACK"
        tw = d.textlength(txt, font=f)
        d.text((W / 2 - tw / 2, 420), txt, font=f, fill=(255, 255, 255), stroke_width=6, stroke_fill=(0, 0, 0))
    return dict(zoom=1.0 + 0.06 * ease(t / T), fx=540, fy=1000, sepia=t > L[1][0])

def b_guns(img, t, T, L):
    sky(img, "dusk")
    top = 900
    wall(img, top, t, gate=0, lights=True, col=(130, 100, 90))
    d = ImageDraw.Draw(img)
    GUARD = dict(shirt=(60, 75, 60), pants=(40, 45, 40), hair=(30, 30, 30), hairstyle="short")
    raise_k = ease(clamp((t - L[0][0] - 0.6) / 0.6))
    for gx in (200, 880):
        character(img, "npc1", gx, top - 70, 0.75, colors=GUARD, face="flat", arms="push" if raise_k > 0.5 else "down")
        if raise_k > 0.5:
            d.rectangle([gx - 10, top - 255, gx + 110, top - 235] if gx < 540 else [gx - 110, top - 255, gx + 10, top - 235], fill=(30, 30, 30))
    character(img, "npc1", 540, top - 70, 0.8, colors=GIRL, face="o")
    ground(img, BASE + 20, (60, 45, 45))
    horde(img, t, 18, seed=72, frozen=True, y0=BASE + 80, y1=BASE + 260, s0=0.55, s1=0.85)
    character(img, "npc1", 540, BASE + 400, 1.2, colors=DAD, face="zombie", zombie=1.0)
    if raise_k > 0.8:
        g = Image.new("RGBA", img.size, (0, 0, 0, 0))
        gd = ImageDraw.Draw(g)
        for gx, tx in ((300, 520), (780, 560)):
            gd.line([gx, top - 245, tx + 30 * math.sin(t * 3), BASE + 200], fill=(255, 30, 30, 200), width=6)
        img.alpha_composite(g)
    if t > L[1][0] + 0.4:
        n = max(1, 3 - int((t - L[1][0] - 0.4) / 0.7))
        digital(img, str(n), 540, 400, 300, (255, 60, 60))
    return dict(zoom=1.0 + 0.1 * ease(t / T), fx=540, fy=1000)

SCENE_FN2["p2b"] = dict(hook=b_hook, message=b_message, wall=b_wall, thoughts=b_thoughts, families=b_families, guns=b_guns)

from scenes3 import SCENE_FN3
SCENE_FN2.update(SCENE_FN3)
