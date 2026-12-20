import math, random
from PIL import Image, ImageDraw, ImageFilter, ImageOps
from gfx import *

BASE = 1250
_grad = {}
SKIES = {
    "night": ((10, 12, 40), (55, 45, 95)),
    "dusk": ((40, 25, 60), (190, 90, 60)),
    "toxic": ((20, 30, 25), (90, 110, 80)),
    "fire": ((30, 10, 15), (150, 50, 30)),
    "red": ((40, 5, 15), (120, 30, 40)),
    "dawn": ((120, 150, 220), (255, 190, 140)),
    "day": ((120, 185, 240), (210, 230, 250)),
    "black": ((5, 5, 10), (15, 12, 25)),
    "inN": ((60, 55, 75), (95, 85, 100)),
    "inD": ((170, 150, 130), (200, 180, 150)),
    "snow": ((60, 70, 95), (140, 150, 170)),
}

def sky(img, kind):
    if kind not in _grad:
        a, b = SKIES[kind]
        _grad[kind] = gradient(W, H, a, b)
    img.alpha_composite(_grad[kind])

ZPAL = [(110, 90, 80), (80, 90, 120), (120, 60, 60), (90, 110, 90), (130, 120, 90), (70, 70, 80), (140, 100, 130)]

def zcolors(rnd):
    return dict(shirt=rnd.choice(ZPAL), pants=shade(rnd.choice(ZPAL), 0.6),
                hair=rnd.choice([(40, 30, 30), (90, 70, 50), (120, 120, 120), (60, 50, 40)]),
                hairstyle=rnd.choice(["short", "short", "long", "bun"]))

def horde(img, t, n, seed=1, x0=-100, x1=1180, y0=BASE + 40, y1=BASE + 300, s0=0.55, s1=1.0,
          speed=0.0, frozen=False, look=0.0, bubble_txt=None, bubble_from=0.0, wrap=True, walk_speed=5,
          special=None):
    rnd = random.Random(seed)
    zs = []
    for i in range(n):
        y = rnd.uniform(y0, y1)
        k = (y - y0) / max(1, (y1 - y0))
        zs.append(dict(x=rnd.uniform(x0, x1), y=y, s=lerp(s0, s1, k), c=zcolors(rnd), ph=rnd.uniform(0, 6),
                       sp=speed * rnd.uniform(0.7, 1.3), bt=rnd.uniform(0, 1.5)))
    zs.sort(key=lambda z: z["y"])
    for i, z in enumerate(zs):
        x = z["x"] + z["sp"] * t
        if wrap and speed != 0:
            span = (x1 - x0) + 400
            x = (x - x0 + 200) % span + x0 - 200
        if special and i in special:
            continue
        character(img, "npc1", x, z["y"], z["s"], walk=None if frozen else (t * walk_speed + z["ph"]),
                  arms="zombie", face="zombie", zombie=1.0, colors=z["c"], look=look)
        if bubble_txt and t > bubble_from + z["bt"] and z["s"] > 0.6:
            bubble(img, x + 20, z["y"] - 300 * z["s"] - 70, bubble_txt, int(30 + 10 * z["s"]), col=(215, 240, 205))
    return zs

def ruins(img, t, seed=3, col=(45, 40, 55), fire=True):
    rnd = random.Random(seed)
    d = ImageDraw.Draw(img)
    x = -60
    while x < W + 60:
        w = rnd.uniform(160, 260); h = rnd.uniform(300, 650)
        top = BASE - h
        pts = [(x, BASE), (x, top)]
        for j in range(5):
            pts.append((x + w * (j + 1) / 6, top + rnd.uniform(-30, 70)))
        pts += [(x + w, top + rnd.uniform(0, 120)), (x + w, BASE)]
        c = shade(col, rnd.uniform(0.85, 1.2))
        d.polygon(pts, fill=c)
        d.line(pts, fill=OUT, width=3)
        for wy in range(int(top + 70), BASE - 60, 95):
            for wx in (x + 30, x + w - 80):
                r_ = rnd.random()
                if r_ < 0.2:
                    d.rectangle([wx, wy, wx + 50, wy + 55], fill=(230, 160, 70))
                elif r_ < 0.6:
                    d.rectangle([wx, wy, wx + 50, wy + 55], fill=(20, 18, 28))
                else:
                    d.rectangle([wx, wy, wx + 50, wy + 55], fill=(20, 18, 28))
                    d.line([wx - 5, wy + 15, wx + 55, wy + 30], fill=(120, 90, 60), width=9)
                    d.line([wx - 5, wy + 40, wx + 55, wy + 28], fill=(120, 90, 60), width=9)
        x += w + rnd.uniform(-10, 30)
    if fire:
        g = Image.new("RGBA", img.size, (0, 0, 0, 0))
        gd = ImageDraw.Draw(g)
        for k in range(3):
            fx = 150 + k * 380 + 30 * math.sin(t + k)
            fl = 1 + 0.15 * math.sin(t * 9 + k * 2)
            gd.ellipse([fx - 120 * fl, BASE - 260 * fl, fx + 120 * fl, BASE + 40], fill=(255, 120, 40, 70))
            # smoke column
            for j in range(6):
                sy = BASE - 300 - j * 120 - (t * 40) % 120
                gd.ellipse([fx - 60 - j * 15 + 20 * math.sin(t * 0.5 + j), sy - 60, fx + 60 + j * 15 + 20 * math.sin(t * 0.5 + j), sy + 60], fill=(30, 25, 30, 60))
        g = g.filter(ImageFilter.GaussianBlur(25))
        img.alpha_composite(g)

def street(img, col=(60, 58, 70)):
    ground(img, BASE, col)
    d = ImageDraw.Draw(img)
    # wrecked car
    block(d, 760, BASE - 20, 1010, BASE + 70, (120, 40, 40))
    block(d, 800, BASE - 80, 960, BASE - 20, shade((120, 40, 40), 0.9))
    d.rectangle([815, BASE - 70, 945, BASE - 30], fill=(40, 50, 70), outline=OUT, width=3)
    for wx in (800, 960):
        d.ellipse([wx - 30, BASE + 40, wx + 30, BASE + 100], fill=(30, 30, 30), outline=OUT, width=3)

def particles(img, t, kind="ash", n=50, seed=9):
    rnd = random.Random(seed)
    d = ImageDraw.Draw(img)
    for i in range(n):
        x0 = rnd.uniform(0, W); sp = rnd.uniform(30, 90); y0 = rnd.uniform(0, H)
        y = (y0 + sp * t) % H
        x = x0 + 30 * math.sin(t * 0.8 + i)
        r = rnd.uniform(2, 5)
        c = (200, 200, 210) if kind == "snow" else (120, 110, 110)
        if kind == "ember":
            y = (y0 - sp * t) % H; c = (255, 150, 60)
        d.ellipse([x - r, y - r, x + r, y + r], fill=c)

def lying(img, who, x, y, s=1.0, ang=90, **kw):
    tmp = Image.new("RGBA", (800, 800), (0, 0, 0, 0))
    character(tmp, who, 400, 620, s, **kw)
    tmp = tmp.rotate(ang, resample=Image.BICUBIC, center=(400, 500))
    img.alpha_composite(tmp, (int(x - 400), int(y - 500)))

def room(img, night=True, planks=1.0, shake=0.0, t=0.0, broken=False, wall=(110, 90, 95)):
    d = ImageDraw.Draw(img)
    if not night:
        wall = (175, 150, 135)
    d.rectangle([0, 0, W, BASE], fill=wall)
    for x in range(0, W, 90):
        d.line([x, 0, x, BASE], fill=shade(wall, 0.92), width=6)
    d.rectangle([0, BASE - 60, W, BASE], fill=shade(wall, 0.75))
    ground(img, BASE, (100, 75, 55))
    # window with planks
    wx, wy = 300, 380
    d.rectangle([wx - 15, wy - 15, wx + 395, wy + 335], fill=(200, 190, 170), outline=OUT, width=4)
    d.rectangle([wx, wy, wx + 380, wy + 320], fill=(15, 18, 35) if night else (180, 210, 235), outline=OUT, width=4)
    return (wx, wy)

def planks_draw(img, wx, wy, t, state=0.0, shake=0.0):
    """state 0 intact .. 1 torn off"""
    d = ImageDraw.Draw(img)
    rnd = random.Random(4)
    for i, (yy, ang) in enumerate(((60, 6), (150, -5), (240, 4))):
        k = clamp(state * 3 - i * 0.6)
        jx = rnd.uniform(-1, 1) * shake * math.sin(t * 40 + i)
        if k >= 1:
            continue
        cx = wx + 190 + jx + k * (200 if i % 2 else -220)
        cy = wy + yy + k * 300
        a = ang + k * (80 if i % 2 else -70)
        pts = rot_rect(cx, cy - 25, 440, 50, 0)
        # rotate around center
        ca, sa = math.cos(math.radians(a)), math.sin(math.radians(a))
        P = [((px - cx) * ca - (py - cy) * sa + cx, (px - cx) * sa + (py - cy) * ca + cy) for px, py in [(cx - 220, cy - 25), (cx + 220, cy - 25), (cx + 220, cy + 25), (cx - 220, cy + 25)]]
        poly(d, P, (150, 110, 70))
        for nx in (-180, 180):
            px = cx + nx * ca; py = cy + nx * sa
            d.ellipse([px - 6, py - 6, px + 6, py + 6], fill=(90, 90, 90))

def bed(img, x, y, w=420):
    d = ImageDraw.Draw(img)
    block(d, x, y - 120, x + 40, y, (110, 70, 45))
    block(d, x, y - 60, x + w, y, (110, 70, 45))
    block(d, x + 40, y - 95, x + w, y - 60, (230, 230, 240))
    block(d, x + 40, y - 130, x + 140, y - 95, (250, 250, 250))

def zzz(img, x, y, t):
    d = ImageDraw.Draw(img)
    for i in range(3):
        k = (t * 0.6 + i / 3) % 1
        f = font(int(30 + 25 * k))
        d.text((x + k * 60, y - k * 120), "z", font=f, fill=(230, 230, 255), stroke_width=3, stroke_fill=(0, 0, 0))

def big_text(img, txt, y, sz=120, col=(255, 255, 255), a=1.0):
    d = ImageDraw.Draw(img)
    f = font(sz)
    tw = d.textlength(txt, font=f)
    d.text((W / 2 - tw / 2, y), txt, font=f, fill=tuple(int(c * a) for c in col), stroke_width=8, stroke_fill=(0, 0, 0))

def digital(img, txt, cx, cy, sz=230, col=(255, 50, 50), on=True):
    g = Image.new("RGBA", img.size, (0, 0, 0, 0))
    gd = ImageDraw.Draw(g)
    f = font(sz)
    tw = gd.textlength(txt, font=f)
    gd.text((cx - tw / 2, cy - sz * 0.6), txt, font=f, fill=col + (255 if on else 90,))
    gl = g.filter(ImageFilter.GaussianBlur(18))
    img.alpha_composite(gl); img.alpha_composite(gl); img.alpha_composite(g)

def overlay(img, rgba):
    img.alpha_composite(Image.new("RGBA", img.size, rgba))

def wall(img, top, t, gate=0.0, lights=True, col=(105, 100, 110)):
    d = ImageDraw.Draw(img)
    d.rectangle([0, top, W, BASE + 20], fill=col)
    for yy in range(int(top) + 50, BASE, 60):
        off = 0 if (yy // 60) % 2 else 60
        for xx in range(-off, W, 120):
            d.rectangle([xx, yy - 50, xx + 120, yy], outline=shade(col, 0.8), width=3)
    d.rectangle([0, top - 30, W, top], fill=shade(col, 1.15), outline=OUT, width=4)
    for xx in range(0, W, 90):
        d.rectangle([xx, top - 70, xx + 50, top - 30], fill=shade(col, 1.1), outline=OUT, width=3)
    # gate
    gw, gh = 360, 420
    gx = W / 2 - gw / 2
    d.rectangle([gx, BASE - gh, gx + gw, BASE + 20], fill=(20, 18, 25), outline=OUT, width=5)
    op = gate * gw / 2
    for side in (0, 1):
        if side == 0:
            x0_, x1_ = gx, gx + gw / 2 - op
        else:
            x0_, x1_ = gx + gw / 2 + op, gx + gw
        if x1_ - x0_ > 4:
            block(d, x0_, BASE - gh, x1_, BASE + 20, (95, 70, 50))
            for yy in range(int(BASE - gh + 40), BASE, 80):
                d.line([x0_, yy, x1_, yy], fill=(60, 45, 35), width=8)
    # guard towers
    for tx in (90, W - 90):
        block(d, tx - 60, top - 260, tx + 60, top - 60, (85, 80, 90))
        d.rectangle([tx - 45, top - 230, tx + 45, top - 170], fill=(20, 20, 30), outline=OUT, width=3)
        poly(d, [(tx - 80, top - 260), (tx, top - 330), (tx + 80, top - 260)], (70, 50, 55))
    if lights:
        g = Image.new("RGBA", img.size, (0, 0, 0, 0))
        gd = ImageDraw.Draw(g)
        for i, tx in enumerate((90, W - 90)):
            a = math.sin(t * 0.7 + i * 2) * 0.6
            ex = tx + math.sin(a) * 1600; ey = top + math.cos(a) * 1600
            gd.polygon([(tx, top - 200), (ex - 200, ey), (ex + 200, ey)], fill=(255, 250, 200, 45))
        g = g.filter(ImageFilter.GaussianBlur(10))
        img.alpha_composite(g)

def trees(img, t, offset=0.0, seed=2, col=(25, 45, 35), base=BASE, scale=1.0):
    rnd = random.Random(seed)
    d = ImageDraw.Draw(img)
    for i in range(14):
        x = (rnd.uniform(0, 1600) - offset * scale) % 1600 - 260
        h = rnd.uniform(500, 900) * scale
        c = shade(col, rnd.uniform(0.8, 1.2))
        d.rectangle([x + 70 * scale, base - h * 0.35, x + 110 * scale, base], fill=(50, 35, 30), outline=OUT, width=3)
        for j in range(3):
            w_ = (180 - j * 40) * scale
            ty = base - h * 0.3 - j * h * 0.22
            d.polygon([(x + 90 * scale - w_, ty), (x + 90 * scale, ty - h * 0.38), (x + 90 * scale + w_, ty)], fill=c, outline=OUT)

# ===================================================================== BRACELET
BRO = dict(shirt=(70, 140, 90), pants=(50, 50, 70), hair=(50, 35, 25), hairstyle="short")
SAM = dict(shirt=(80, 150, 230), pants=(60, 60, 90), hair=(140, 90, 40), hairstyle="short")
MOM = dict(shirt=(170, 90, 120), pants=(60, 60, 80), hair=(60, 40, 30), hairstyle="bun")

def br_hook(img, t, T, L):
    sky(img, "dusk"); ruins(img, t); street(img)
    horde(img, t, 9, seed=11, speed=25, y0=BASE + 20, y1=BASE + 120, s0=0.55, s1=0.75, look=-0.6)
    x = lerp(300, 620, t / T)
    character(img, "npc3", x, BASE + 260, 1.15, walk=t * 7, arms="walk", face="flat", bracelet=True)
    pulse = 0.5 + 0.5 * math.sin(t * 6)
    g = Image.new("RGBA", img.size, (0, 0, 0, 0))
    gx, gy = x + 80, BASE + 120
    ImageDraw.Draw(g).ellipse([gx - 70, gy - 70, gx + 70, gy + 70], fill=(255, 40, 40, int(70 + 80 * pulse)))
    img.alpha_composite(g.filter(ImageFilter.GaussianBlur(18)))
    horde(img, t, 3, seed=12, speed=0, x0=-120, x1=120, y0=BASE + 290, y1=BASE + 380, s0=1.05, s1=1.2, look=0.8)
    horde(img, t, 2, seed=13, speed=0, x0=930, x1=1100, y0=BASE + 290, y1=BASE + 380, s0=1.05, s1=1.2, look=-0.8)
    particles(img, t, "ember", 30)
    if t > L[1][0]:
        d = ImageDraw.Draw(img)
        k = clamp((t - L[1][0]) / 0.4)
        d.rounded_rectangle([340, 280, 740, 480], radius=30, fill=(20, 20, 20), outline=(230, 30, 40), width=6)
        d.text((380, 300), "1 PER", font=font(70), fill=(255, 255, 255))
        d.text((380, 380), "FAMILY", font=font(70), fill=(230, 40, 50))
    return dict(zoom=1.0 + 0.08 * ease(t / T), fx=x, fy=1050)

def br_family(img, t, T, L):
    sky(img, "inN")
    wx, wy = room(img, night=True)
    k = ease(clamp((t - 0.5) / (T * 0.7)))
    planks_draw(img, wx, wy, t, state=0.0)
    bed(img, 620, BASE + 150)
    lying(img, "npc1", 790, BASE + 60, 0.75, ang=90, face="flat", colors=SAM, bracelet=True)
    zzz(img, 700, BASE - 30, t)
    character(img, "mom", 220, BASE + 180, 1.15, colors=MOM, arms="wave", walk=t * 5, face="flat")
    character(img, "npc1", 480, BASE + 220, 1.0, colors=BRO, arms="reach", face="flat")
    # hammer sparks
    if int(t * 2.5) % 2 == 0 and t > 0.8:
        d = ImageDraw.Draw(img)
        d.text((300, 460), "BANG", font=font(46), fill=(255, 230, 120), stroke_width=4, stroke_fill=(0, 0, 0))
    return dict(zoom=1.0 + 0.07 * k, fx=600, fy=1000)

def br_break(img, t, T, L):
    sky(img, "inN")
    wx, wy = room(img, night=True)
    st = ease(clamp((t - L[0][0]) / 1.6))
    d = ImageDraw.Draw(img)
    # zombies outside window
    if st > 0.2:
        for i, zx in enumerate((wx + 90, wx + 220, wx + 330)):
            tmp = Image.new("RGBA", img.size, (0, 0, 0, 0))
            character(tmp, "npc1", zx, wy + 520 - 40 * st, 0.95, arms="zombie", face="zombie", zombie=1.0, walk=t * 4 + i,
                      colors=zcolors(random.Random(i)))
            m = Image.new("L", img.size, 0)
            ImageDraw.Draw(m).rectangle([wx, wy, wx + 380, wy + 320], fill=255)
            img.paste(tmp, (0, 0), Image.composite(tmp.split()[3], Image.new("L", img.size, 0), m))
    planks_draw(img, wx, wy, t, state=st * 0.8, shake=12)
    bed(img, 620, BASE + 150)
    lying(img, "npc1", 790, BASE + 60, 0.75, ang=90, face="flat", colors=SAM, bracelet=True)
    # closet on the right
    block(d, 900, BASE - 560, 1080, BASE + 10, (120, 85, 55))
    s2 = L[1][0]
    k = ease(clamp((t - s2) / 1.0))
    character(img, "mom", lerp(220, 760, k), BASE + 180, 1.15, colors=MOM, arms="push" if t > s2 else "down", face="o",
              walk=t * 12 if 0 < k < 1 else None)
    character(img, "npc1", lerp(480, 1000, k), BASE + 220 - k * 30, 1.0, colors=BRO, arms="reach", face="o",
              walk=t * 12 if 0 < k < 1 else None, alpha=1 - clamp((k - 0.8) / 0.2))
    flash = 0.25 * max(0, math.sin(t * 9)) if t > L[0][0] else 0
    overlay(img, (180, 0, 0, int(255 * flash)))
    return dict(zoom=1.04, fx=600, fy=980, shake=6 if t < L[0][1] + 0.6 else 0)

def br_closet(img, t, T, L):
    sky(img, "inN")
    wx, wy = room(img, night=True)
    planks_draw(img, wx, wy, t, state=1.0)
    bed(img, 340, BASE + 150)
    lying(img, "npc1", 510, BASE + 60, 0.75, ang=90, face="flat", colors=SAM, bracelet=True)
    s2 = L[1][0]
    rnd = random.Random(21)
    for i in range(5):
        x = 0 + (t * 110 + i * 230) % 1300 - 150
        character(img, "npc1", x, BASE + 230 + (i % 2) * 40, 1.05, walk=t * 5 + i, arms="zombie", face="zombie",
                  zombie=1.0, colors=zcolors(rnd), look=1.0 if t > s2 else 0)
    # closet door: darkness with a vertical crack
    mask = Image.new("L", img.size, 255)
    md = ImageDraw.Draw(mask)
    md.rectangle([450, 0, 640, H], fill=0)
    mask = mask.filter(ImageFilter.GaussianBlur(8))
    dark = Image.new("RGBA", img.size, (22, 14, 10, 255))
    dd = ImageDraw.Draw(dark)
    for x in range(0, W, 70):
        dd.line([x, 0, x, H], fill=(32, 22, 16), width=5)
    img.paste(dark, (0, 0), mask)
    if t > s2 + 0.8:
        overlay(img, (0, 0, 0, int(255 * clamp((t - s2 - 0.8) / 1.0))))
    return dict(zoom=1.0 + 0.1 * ease(t / T), fx=540, fy=1000)

def br_morning(img, t, T, L):
    sky(img, "inD")
    wx, wy = room(img, night=False)
    planks_draw(img, wx, wy, t, state=1.0)
    g = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ImageDraw.Draw(g).polygon([(wx, wy), (wx + 380, wy), (wx + 700, BASE + 200), (wx - 200, BASE + 200)], fill=(255, 240, 200, 40))
    img.alpha_composite(g.filter(ImageFilter.GaussianBlur(20)))
    bed(img, 560, BASE + 150)
    character(img, "npc1", 760, BASE + 120, 0.75, colors=SAM, arms="reach", face="sad", bracelet=True)
    character(img, "npc1", 330, BASE + 230, 1.15, colors=BRO, face="sad", look=0.8)
    if t > L[1][0]:
        bubble(img, 720, BASE - 180, "I don't want it...", 40)
    return dict(zoom=1.0 + 0.1 * ease(t / T), fx=600, fy=1050)

def br_reveal(img, t, T, L):
    sky(img, "inD")
    room(img, night=False)
    z = 0.0
    if t > L[1][0]:
        z = 0.35 * ease(clamp((t - L[1][0]) / 2))
    if t > L[2][0]:
        z = 0.35 + 0.6 * ease(clamp((t - L[2][0]) / 1.2))
    character(img, "npc1", 560, BASE + 380, 2.3, colors=SAM, arms="reach", face="sad" if z < 0.5 else "zombie", bracelet=True,
              bite=True, zombie=z)
    if t > L[0][0] + 0.8 and t < L[1][0]:
        d = ImageDraw.Draw(img)
        d.ellipse([541 - 120, 1201 - 120, 541 + 120, 1201 + 120], outline=(255, 60, 60), width=10)
    if t > L[2][0]:
        overlay(img, (60, 0, 0, int(90 * clamp((t - L[2][0]) / 1))))
    return dict(zoom=1.0 + 0.12 * ease(t / T), fx=540, fy=1000)

# ===================================================================== WHAT THEY THINK
GIRL = dict(shirt=(230, 200, 80), pants=(60, 70, 110), hair=(30, 25, 25), hairstyle="long")
DAD = dict(shirt=(170, 45, 45), pants=(60, 60, 80), hair=(70, 50, 35), hairstyle="short")

def th_hook(img, t, T, L):
    sky(img, "toxic"); ruins(img, t, seed=5, col=(50, 55, 50), fire=False); street(img, (60, 64, 60))
    horde(img, t, 12, seed=31, speed=18, y0=BASE + 30, y1=BASE + 330, s0=0.6, s1=1.15,
          bubble_txt="HUNGRY" if t > L[1][0] else None, bubble_from=L[1][0])
    particles(img, t, "ash", 40)
    if t > L[2][0]:
        k = clamp((t - L[2][0]) / 0.3)
        big_text(img, "HUNGRY", 420, int(150 * (0.7 + 0.3 * k)), (190, 255, 170))
    return dict(zoom=1.0 + 0.06 * ease(t / T), fx=540, fy=1000)

def pharmacy(img):
    d = ImageDraw.Draw(img)
    block(d, 520, BASE - 820, 1120, BASE, (150, 150, 140))
    for yy in range(BASE - 780, BASE, 70):
        d.line([520, yy, 1080, yy], fill=(130, 130, 120), width=3)
    block(d, 600, BASE - 760, 1040, BASE - 650, (240, 240, 240))
    d.text((630, BASE - 750), "PHARMACY", font=font(64), fill=(40, 140, 70))
    d.rectangle([880, BASE - 560, 940, BASE - 380], fill=(40, 170, 80))
    d.rectangle([820, BASE - 500, 1000, BASE - 440], fill=(40, 170, 80))
    # dumpster
    block(d, 600, BASE - 120, 820, BASE + 30, (40, 90, 70))

def th_corner(img, t, T, L):
    sky(img, "dusk"); ruins(img, t, seed=6, fire=True); street(img)
    pharmacy(img)
    character(img, "npc1", 900, BASE + 200, 1.1, colors=GIRL, face="o", arms="down")
    k = ease(clamp(t / T))
    horde(img, t, 14, seed=41, x0=-500, x1=300, speed=0, y0=BASE + 60, y1=BASE + 330, s0=0.7, s1=1.15)
    for i in range(1):
        pass
    if t > L[1][0]:
        d = ImageDraw.Draw(img)
        d.text((90, 300), "20", font=font(170), fill=(255, 80, 80), stroke_width=8, stroke_fill=(0, 0, 0))
        d.text((640, 300), "1", font=font(170), fill=(255, 255, 255), stroke_width=8, stroke_fill=(0, 0, 0))
        d.text((420, 360), "vs", font=font(90), fill=(255, 255, 255), stroke_width=6, stroke_fill=(0, 0, 0))
    return dict(zoom=1.0 + 0.1 * k, fx=600, fy=1050)

def _shield_scene(img, t, dad_x, dad_arms, push):
    sky(img, "dusk"); ruins(img, t, seed=6, fire=True); street(img)
    pharmacy(img)
    character(img, "npc1", 920, BASE + 200, 1.1, colors=GIRL, face="o")
    rnd = random.Random(41)
    for i in range(9):
        x = lerp(-200, 380, rnd.random()) + push * 40 * math.sin(t * 3 + i)
        y = BASE + 60 + rnd.random() * 270
        character(img, "npc1", x, y, lerp(0.75, 1.1, (y - BASE - 60) / 270), walk=t * 5 + i, arms="zombie", face="zombie", zombie=1.0, colors=zcolors(rnd))
    character(img, "npc1", dad_x, BASE + 260, 1.2, colors=DAD, arms=dad_arms, face="zombie", zombie=1.0)

def th_voice(img, t, T, L):
    _shield_scene(img, t, 560, "zombie", 1)
    if t > L[1][0]:
        bubble(img, 560, BASE - 210, "Don't hurt her.", 52, col=(255, 240, 160))
    return dict(zoom=1.05 + 0.12 * ease(t / T), fx=560, fy=1050)

def th_shield(img, t, T, L):
    _shield_scene(img, t, 560, "wide", 1.5)
    if t > L[1][0]:
        d = ImageDraw.Draw(img)
        k = clamp((t - L[1][0]) / 0.5)
        d.ellipse([400, BASE - 70, 720, BASE + 200], outline=(255, 230, 120), width=int(10 * k) + 1)
    return dict(zoom=1.05 + 0.15 * ease(t / T), fx=560, fy=1050 if t < L[1][0] else 1120)

def th_flash(img, t, T, L):
    sky(img, "day")
    d = ImageDraw.Draw(img)
    ground(img, BASE, (110, 160, 90))
    h = house(img, 200, BASE, 680, 520, (220, 190, 160), (120, 80, 70), lit=False, night=False, door_open=1.0, glow_door=True)
    k = ease(clamp((t - L[0][0] - 0.8) / 2.5))
    character(img, "npc1", lerp(h["door_x"], 800, k), BASE + lerp(0, 220, k), lerp(0.95, 1.2, k), colors=DAD, arms="wave",
              walk=t * 8 if 0 < k < 1 else None, face="smile")
    character(img, "npc1", 300, BASE + 220, 0.85, colors=GIRL, arms="wave", walk=t * 3, face="smile")
    if t > L[1][0]:
        bubble(img, 780, BASE - 180, "Be right back!", 46)
    return dict(zoom=1.0 + 0.06 * ease(t / T), fx=560, fy=1000, sepia=True)

def th_wall(img, t, T, L):
    sky(img, "night"); stars(img, t)
    moon(img, 830, 230, 60)
    top = 880
    wall(img, top, t, gate=0, lights=True)
    character(img, "npc1", 560, top - 70, 0.9, colors=GIRL, face="sad" if t < L[2][0] else "smile")
    ground(img, BASE + 20, (45, 45, 55))
    rnd = random.Random(7)
    if t < L[1][0]:
        horde(img, t, 8, seed=55, speed=10, y0=BASE + 100, y1=BASE + 200, s0=0.75, s1=0.9)
    character(img, "npc1", 260, BASE + 300, 1.15, colors=DAD, face="zombie", zombie=1.0, arms="down", look=0.6)
    if t > L[2][0]:
        bubble(img, 300, BASE - 70, "Goodnight, kiddo.", 46, col=(255, 240, 160))
    return dict(zoom=1.0 + 0.08 * ease(t / T), fx=500, fy=1050)

# ===================================================================== IMMUNE
HOOD = dict(shirt=(110, 110, 120), pants=(40, 45, 60), hair=(30, 25, 20), hairstyle="short")
JONAH = dict(shirt=(200, 130, 60), pants=(60, 60, 70), hair=(30, 20, 15), hairstyle="short")
PRIYA = dict(shirt=(120, 80, 170), pants=(50, 50, 70), hair=(25, 20, 20), hairstyle="long")
EXTRA = [dict(shirt=(60, 140, 140), pants=(50, 50, 60), hair=(150, 110, 60), hairstyle="bun"),
         dict(shirt=(180, 70, 70), pants=(40, 40, 50), hair=(90, 60, 30), hairstyle="short")]
GIRL2 = dict(shirt=(250, 160, 190), pants=(90, 80, 150), hair=(200, 160, 80), hairstyle="pigtails")

def im_hook(img, t, T, L):
    sky(img, "fire"); ruins(img, t, seed=8); street(img)
    horde(img, t, 8, seed=61, speed=-20, y0=BASE + 30, y1=BASE + 150, s0=0.6, s1=0.8)
    character(img, "npc1", 540, BASE + 240, 1.15, colors=HOOD, walk=t * 7, arms="walk", face="flat" if t < L[2][0] else "sad")
    horde(img, t, 4, seed=62, speed=30, y0=BASE + 300, y1=BASE + 380, s0=1.15, s1=1.3)
    particles(img, t, "ember", 30)
    if t > L[1][0] and t < L[2][0]:
        big_text(img, "SUPERPOWER?", 380, 110, (255, 230, 120))
    if t > L[2][0]:
        overlay(img, (120, 0, 0, int(100 * clamp((t - L[2][0]) / 0.5))))
    return dict(zoom=1.0 + 0.08 * ease(t / T), fx=540, fy=1050)

def classroom(img, night=True, board="DAY 312"):
    d = ImageDraw.Draw(img)
    wallc = (90, 100, 95) if night else (150, 160, 150)
    d.rectangle([0, 0, W, BASE], fill=wallc)
    ground(img, BASE, (90, 70, 55))
    block(d, 200, 330, 880, 700, (40, 70, 55))
    d.text((300, 440), board, font=font(110), fill=(235, 235, 225))
    for x in (60, 940):
        d.rectangle([x, 380, x + 100, 600], fill=(20, 20, 40), outline=OUT, width=4)

def lantern(img, x, y, t):
    g = Image.new("RGBA", img.size, (0, 0, 0, 0))
    gd = ImageDraw.Draw(g)
    r = 330 + 15 * math.sin(t * 7)
    gd.ellipse([x - r, y - r, x + r, y + r], fill=(255, 190, 90, 70))
    img.alpha_composite(g.filter(ImageFilter.GaussianBlur(40)))
    d = ImageDraw.Draw(img)
    block(d, x - 30, y - 50, x + 30, y + 30, (255, 220, 130))
    d.rectangle([x - 36, y + 30, x + 36, y + 45], fill=(60, 60, 60), outline=OUT, width=3)

def group(img, t, zom=(0, 0, 0, 0), cough=-1):
    people = [(220, JONAH, 1.05), (420, PRIYA, 1.0), (680, EXTRA[0], 1.0), (870, EXTRA[1], 1.05)]
    for i, (x, c, s) in enumerate(people):
        z = zom[i]
        character(img, "npc1", x, BASE + 170, s, colors=c, face="zombie" if z > 0.6 else ("sad" if z > 0.2 else "smile"),
                  zombie=z, arms="zombie" if z > 0.8 else "down")
        if i == cough:
            d = ImageDraw.Draw(img)
            k = (t * 2) % 1
            d.ellipse([x + 40 + k * 60, BASE - 170 - k * 30, x + 80 + k * 90, BASE - 130 - k * 30], fill=(200, 230, 190))

def im_school(img, t, T, L):
    if t < L[1][0]:
        sky(img, "snow")
        d = ImageDraw.Draw(img)
        ground(img, BASE, (200, 205, 215))
        block(d, 120, BASE - 620, 960, BASE, (170, 110, 90))
        block(d, 330, BASE - 760, 750, BASE - 640, (90, 60, 50))
        d.text((390, BASE - 745), "SCHOOL", font=font(80), fill=(240, 230, 210))
        for wx in range(170, 900, 160):
            for wy in (BASE - 560, BASE - 340):
                d.rectangle([wx, wy, wx + 100, wy + 120], fill=(255, 210, 120) if (wx // 160 + wy) % 3 == 0 else (40, 40, 60), outline=OUT, width=4)
        k = ease(clamp(t / (L[1][0] - 0.2)))
        character(img, "npc1", lerp(-100, 470, k), BASE + 260, 1.1, colors=HOOD, walk=t * 7 if k < 1 else None, arms="walk", face="flat")
        particles(img, t, "snow", 80)
        return dict(zoom=1.0 + 0.06 * k, fx=540, fy=1000)
    sky(img, "inN"); classroom(img)
    lantern(img, 540, BASE + 120, t)
    group(img, t)
    character(img, "npc1", 540, BASE + 330, 1.2, colors=HOOD, face="smile")
    return dict(zoom=1.03 + 0.05 * ease((t - L[1][0]) / (T - L[1][0])), fx=540, fy=1050)

def im_cough(img, t, T, L):
    sky(img, "inN"); classroom(img, board="DAY 318")
    lantern(img, 540, BASE + 120, t)
    s1 = L[1][0]
    zj = 0.35 * ease(clamp((t - L[0][0] - 0.5) / 2))
    zo = 0.35 * ease(clamp((t - s1) / 1.5))
    group(img, t, zom=(zj, zo, zo * 0.8, zo * 0.9), cough=0 if t < s1 else 1)
    character(img, "npc1", 540, BASE + 330, 1.2, colors=HOOD, face="o" if t > s1 else "flat")
    return dict(zoom=1.04, fx=540 if t < s1 else 600, fy=1050)

def im_turned(img, t, T, L):
    sky(img, "inN"); classroom(img, board="DAY 319")
    lantern(img, 540, BASE + 120, t * 0.3)
    group(img, t, zom=(1, 1, 1, 1))
    character(img, "npc1", 540, BASE + 330, 1.2, colors=HOOD, face="sad")
    overlay(img, (90, 0, 0, 70))
    if t > L[1][0] + 0.6:
        d = ImageDraw.Draw(img)
        d.polygon([(540, BASE - 120), (500, BASE - 220), (580, BASE - 220)], fill=(255, 60, 60), outline=OUT)
        big_text(img, "ME", BASE - 340, 100, (255, 80, 80))
    return dict(zoom=1.0 + 0.12 * ease(t / T), fx=540, fy=1000)

def im_road(img, t, T, L):
    sky(img, "dusk")
    d = ImageDraw.Draw(img)
    hz = 900
    d.rectangle([0, hz, W, H], fill=(80, 70, 60))
    d.polygon([(470, hz), (610, hz), (1100, H), (-20, H)], fill=(55, 55, 60))
    for i in range(8):
        k = ((i / 8) + t * 0.12) % 1
        y = hz + (H - hz) * k ** 2
        w = 4 + 30 * k ** 2
        d.rectangle([540 - w / 2, y, 540 + w / 2, y + 10 + 80 * k ** 2], fill=(220, 210, 150))
    # far zombie silhouettes following
    rnd = random.Random(3)
    for i in range(6):
        x = rnd.choice([rnd.uniform(60, 380), rnd.uniform(700, 1020)])
        character(img, "npc1", x, hz + 120 + i * 8, 0.35, walk=t * 4 + i, arms="zombie", face="zombie", zombie=1.0, colors=zcolors(rnd))
    character(img, "npc1", 540, BASE + 380, 1.4, colors=HOOD, walk=t * 6, arms="walk", face="flat")
    return dict(zoom=1.0 + 0.05 * ease(t / T), fx=540, fy=1050)

def im_knock(img, t, T, L):
    sky(img, "inN")
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, W, BASE], fill=(80, 60, 45))
    for y in range(0, BASE, 70):
        d.line([0, y, W, y], fill=(65, 48, 36), width=5)
    ground(img, BASE, (70, 55, 40))
    k0 = t - L[0][0]
    jit = 6 * math.sin(t * 50) if (0.3 < k0 < 1.6 and int(k0 * 3) % 2 == 0) else 0
    dx = 560 + jit
    block(d, dx - 180, BASE - 640, dx + 180, BASE + 10, (110, 75, 45))
    # slot window
    sx0, sy0, sx1, sy1 = dx - 110, BASE - 520, dx + 110, BASE - 380
    d.rectangle([sx0, sy0, sx1, sy1], fill=(15, 15, 30), outline=OUT, width=5)
    if t > L[0][0] + 1.2:
        tmp = Image.new("RGBA", img.size, (0, 0, 0, 0))
        if t > L[2][0]:
            for i, zx in enumerate((dx - 85, dx + 85)):
                character(tmp, "npc1", zx, sy1 + 110, 0.75, arms="zombie", face="zombie", zombie=1.0, colors=zcolors(random.Random(i)))
        character(tmp, "npc1", dx, sy1 + 210, 0.9, colors=GIRL2, face="sad", tears=t if t < L[2][0] else 0)
        m = Image.new("L", img.size, 0)
        ImageDraw.Draw(m).rectangle([sx0 + 5, sy0 + 5, sx1 - 5, sy1 - 5], fill=255)
        img.paste(tmp, (0, 0), Image.composite(tmp.split()[3], Image.new("L", img.size, 0), m))
    if 0.3 < k0 < 1.6:
        d.text((dx + 200, BASE - 420), "KNOCK", font=font(60), fill=(255, 255, 255), stroke_width=5, stroke_fill=(0, 0, 0))
    character(img, "npc1", 230, BASE + 240, 1.2, colors=HOOD, face="o" if t > L[2][0] else "flat", arms="push" if L[1][0] < t < L[2][0] else "down")
    z = 1.0 + (0.3 * ease(clamp((t - L[2][0]) / 1.5)) if t > L[2][0] else 0.05)
    return dict(zoom=z, fx=dx, fy=BASE - 450 if t > L[2][0] else 1000)

# ===================================================================== LOTTERY
SIS = dict(shirt=(250, 200, 90), pants=(90, 80, 150), hair=(110, 70, 40), hairstyle="pigtails")
ME4 = dict(shirt=(130, 80, 170), pants=(50, 50, 70), hair=(110, 70, 40), hairstyle="pony")
MAYOR = dict(shirt=(40, 40, 50), pants=(30, 30, 40), hair=(180, 180, 180), hairstyle="short")
ELDER = dict(shirt=(110, 160, 120), pants=(70, 70, 90), hair=(220, 220, 220), hairstyle="bun")

def lo_hook(img, t, T, L):
    sky(img, "night"); stars(img, t)
    moon(img, 540, 300, 120)
    wall(img, 700, t, gate=0)
    ground(img, BASE + 20, (40, 40, 50))
    horde(img, t, 16, seed=71, x0=-80, x1=1160, speed=0, y0=BASE + 60, y1=BASE + 380, s0=0.7, s1=1.2, walk_speed=3)
    if t > L[1][0]:
        k = ease(clamp((t - L[1][0]) / 1.5))
        character(img, "npc1", 540, 690, 0.7, colors=dict(shirt=(200, 200, 200), pants=(60, 60, 60), hair=(40, 40, 40), hairstyle="short"),
                  face="sad", alpha=1)
        bubble(img, 540, 380, "?", 70)
    return dict(zoom=1.0 + 0.08 * ease(t / T), fx=540, fy=900)

def square(img, t):
    sky(img, "night"); stars(img, t)
    d = ImageDraw.Draw(img)
    for i, x in enumerate((-40, 260, 560, 860)):
        house(img, x, BASE - 140, 230, 230, (150 + i * 10, 120, 110), (90, 60, 70))
    ground(img, BASE - 140, (80, 75, 70))
    # torches
    for tx in (120, 960):
        lamp(img, tx, BASE + 60, 0.8)
    # podium + jar
    block(d, 380, BASE - 60, 700, BASE + 80, (110, 70, 45))
    d.rounded_rectangle([600, BASE - 230, 700, BASE - 60], radius=20, fill=(200, 230, 240), outline=OUT, width=4)
    rnd = random.Random(1)
    for i in range(14):
        px, py = 615 + rnd.random() * 70, BASE - 180 + rnd.random() * 110
        d.rectangle([px, py, px + 18, py + 12], fill=(250, 250, 240))

def crowd(img, t, seed=5, n=7, y=BASE + 300, skip=None):
    rnd = random.Random(seed)
    for i in range(n):
        if skip and i in skip:
            continue
        c = dict(shirt=rnd.choice(ZPAL), pants=(50, 50, 60), hair=rnd.choice([(40, 30, 30), (120, 80, 40), (200, 170, 90)]),
                 hairstyle=rnd.choice(["short", "long", "bun"]))
        character(img, "npc1", 60 + i * 160, y + (i % 2) * 40, 1.0, colors=c, face="flat")

def lo_jar(img, t, T, L):
    square(img, t)
    character(img, "npc1", 490, BASE - 60, 1.0, colors=MAYOR, arms="wave" if t > 1 else "down", walk=t * 3, face="flat")
    crowd(img, t)
    if t > L[1][0]:
        big_text(img, "0 RETURNED", 380, 110, (255, 90, 90))
    return dict(zoom=1.0 + 0.06 * ease(t / T), fx=540, fy=1000)

def lo_name(img, t, T, L):
    square(img, t)
    s2 = L[1][0]
    character(img, "npc1", 490, BASE - 60, 1.0, colors=MAYOR, arms="reach", face="flat" if t < s2 else "o")
    crowd(img, t, skip=(2, 3, 4))
    character(img, "npc1", 520, BASE + 330, 0.75, colors=SIS, face="sad", tears=t)
    k = ease(clamp((t - s2) / 0.8))
    character(img, "npc1", lerp(720, 600, k), BASE + lerp(320, 80, k), lerp(1.1, 1.0, k), colors=ME4,
              arms="reach" if t > s2 else "down", face="o", walk=t * 12 if 0 < k < 1 else None)
    d = ImageDraw.Draw(img)
    if t < s2 + 0.4:
        d.rectangle([330, 640, 470, 720], fill=(250, 250, 240), outline=OUT, width=4)
        d.text((350, 650), "MIA", font=font(50), fill=(40, 40, 40))
    if t > s2 + 0.5:
        bubble(img, 640, BASE - 330, "IT'S MINE!", 56)
    return dict(zoom=1.0 + 0.1 * ease(t / T), fx=540, fy=1000)

def lo_run(img, t, T, L):
    s2 = L[1][0]
    if t < s2:
        sky(img, "night"); stars(img, t)
        moon(img, 540, 300, 120)
        k = ease(clamp((t - L[0][0]) / 1.2))
        wall(img, 700, t, gate=k)
        ground(img, BASE + 20, (40, 40, 50))
        rk = ease(clamp((t - L[0][0] - 1.4) / 2.0))
        character(img, "npc1", lerp(540, 980, rk), BASE + lerp(20, 330, rk), lerp(0.8, 1.2, rk), colors=ME4,
                  arms="reach", walk=t * 14 if rk > 0 else None, face="o", hold_flare=t > L[0][0] + 1.4)
        horde(img, t, 12, seed=72, x0=-80, x1=500, speed=0, y0=BASE + 60, y1=BASE + 380, s0=0.7, s1=1.2, look=1.0 if rk > 0.2 else 0)
        return dict(zoom=1.0, fx=540, fy=950)
    sky(img, "night"); stars(img, t)
    moon(img, 800, 260, 70)
    trees(img, t, offset=t * 120, seed=3, col=(25, 40, 40), base=BASE, scale=0.8)
    ground(img, BASE, (35, 45, 35))
    trees(img, t, offset=t * 300, seed=9, col=(30, 55, 40), base=BASE + 80, scale=1.1)
    character(img, "npc1", 760, BASE + 260, 1.2, colors=ME4, arms="reach", walk=t * 16, face="o", hold_flare=True)
    horde(img, t, 6, seed=73, x0=-150, x1=420, speed=0, y0=BASE + 200, y1=BASE + 320, s0=1.0, s1=1.15, walk_speed=12)
    return dict(zoom=1.0, fx=540, fy=1000, shake=3)

def lo_town(img, t, T, L):
    sky(img, "dawn")
    d = ImageDraw.Draw(img)
    d.ellipse([440, 640, 640, 840], fill=(255, 230, 150))
    ground(img, BASE - 100, (120, 180, 100))
    for i, x in enumerate((-30, 300, 640, 930)):
        house(img, x, BASE - 100, 220, 220, (230, 200 - i * 10, 170), (170, 90, 80), lit=False, night=False)
    rnd = random.Random(2)
    for x in range(40, W, 140):
        d.ellipse([x, BASE + 330, x + 30, BASE + 360], fill=rnd.choice([(255, 120, 140), (255, 230, 90), (240, 240, 255)]))
    if t > L[1][0]:
        crowd(img, t, seed=8, n=6, y=BASE + 170)
    character(img, "npc1", 540, BASE + 330, 1.2, colors=ME4, face="o", arms="down")
    if t > L[1][0] + 0.5:
        for x in (100, 400, 740):
            bubble(img, x + 60, BASE - 230, "Welcome!", 34)
    return dict(zoom=1.0 + 0.06 * ease(t / T), fx=540, fy=1000)

def lo_truth(img, t, T, L):
    sky(img, "dawn")
    ground(img, BASE - 100, (120, 180, 100))
    d = ImageDraw.Draw(img)
    if t > L[2][0]:
        # distant walled town on the horizon
        d.rectangle([600, BASE - 230, 1080, BASE - 100], fill=(90, 90, 100), outline=OUT, width=3)
        for xx in range(600, 1080, 40):
            d.rectangle([xx, BASE - 250, xx + 22, BASE - 230], fill=(90, 90, 100))
    character(img, "npc1", 380, BASE + 300, 1.35, colors=ELDER, face="smile", arms="down")
    character(img, "npc1", 830, BASE + 340, 1.15, colors=ME4, face="o")
    if t > L[1][0]:
        txt = "...to keep YOU in." if t > L[2][0] else "Not to keep them out..."
        bubble(img, 420, BASE - 210, txt, 44)
    if t > L[2][0]:
        overlay(img, (80, 0, 0, int(80 * clamp((t - L[2][0]) / 1))))
    return dict(zoom=1.0 + 0.1 * ease(t / T), fx=540, fy=1000)

# ===================================================================== 3:33
BOY = dict(shirt=(60, 110, 200), pants=(40, 40, 60), hair=(35, 30, 25), hairstyle="short")

def city(img, t, lit_window=False, seed=12):
    rnd = random.Random(seed)
    d = ImageDraw.Draw(img)
    x = -40; bi = 0
    target = None
    while x < W + 40:
        w = rnd.uniform(140, 220); h = rnd.uniform(380, 760)
        d.rectangle([x, BASE - h, x + w, BASE], fill=(30, 30, 50), outline=OUT, width=3)
        for wy in range(int(BASE - h + 40), BASE - 40, 70):
            for wx in range(int(x + 20), int(x + w - 40), 55):
                d.rectangle([wx, wy, wx + 30, wy + 40], fill=(20, 20, 32))
        if bi == 3:
            target = (x + w / 2, BASE - h + 140)
            if lit_window:
                g = Image.new("RGBA", img.size, (0, 0, 0, 0))
                ImageDraw.Draw(g).ellipse([target[0] - 90, target[1] - 90, target[0] + 90, target[1] + 90], fill=(255, 220, 140, 120))
                img.alpha_composite(g.filter(ImageFilter.GaussianBlur(30)))
                d.rectangle([target[0] - 20, target[1] - 25, target[0] + 20, target[1] + 25], fill=(255, 225, 140), outline=OUT, width=2)
        x += w + 10; bi += 1
    return target

def zz_hook(img, t, T, L):
    sky(img, "night"); stars(img, t)
    city(img, t)
    ground(img, BASE, (40, 40, 55))
    frozen = t > L[0][0] + 1.6
    horde(img, t, 14, seed=81, speed=0 if frozen else 20, y0=BASE + 40, y1=BASE + 360, s0=0.6, s1=1.2,
          frozen=frozen, look=1.0 if t > L[1][0] else 0)
    on = (int(t * 2) % 2 == 0)
    digital(img, "3:33", 540, 540, 260, on=on or frozen)
    return dict(zoom=1.0 + 0.06 * ease(t / T), fx=540, fy=1000)

def zz_roof(img, t, T, L):
    sky(img, "night"); stars(img, t)
    moon(img, 820, 240, 60)
    city(img, t, seed=13)
    d = ImageDraw.Draw(img)
    # street far below (small frozen zombies)
    horde(img, t, 18, seed=82, frozen=True, y0=BASE + 10, y1=BASE + 90, s0=0.25, s1=0.33, look=1.0)
    # rooftop in foreground
    d.rectangle([0, BASE + 160, W, H], fill=(70, 65, 75))
    d.rectangle([0, BASE + 140, W, BASE + 180], fill=(95, 90, 100), outline=OUT, width=4)
    character(img, "npc1", 380, BASE + 330, 1.2, colors=BOY, face="flat" if t < L[1][0] else "o", look=0.8)
    digital(img, "3:33", 540, 360, 140)
    return dict(zoom=1.0 + 0.07 * ease(t / T), fx=480, fy=1050)

def zz_walk(img, t, T, L):
    sky(img, "night"); stars(img, t)
    city(img, t, seed=14)
    ground(img, BASE, (40, 40, 55))
    rnd = random.Random(83)
    zs = []
    for i in range(16):
        zs.append((rnd.uniform(0, 1800), rnd.uniform(BASE + 30, BASE + 380), zcolors(rnd)))
    zs.sort(key=lambda z: z[1])
    me_y = BASE + 260
    drawn_me = False
    for x0, y, c in zs:
        if not drawn_me and y > me_y:
            character(img, "npc1", 540, me_y, 1.15, colors=BOY, walk=t * 6, arms="down", face="o", look=-0.4)
            drawn_me = True
        x = (x0 - t * 110) % 1800 - 360
        s = lerp(0.6, 1.25, (y - BASE - 30) / 350)
        character(img, "npc1", x, y, s, arms="zombie", face="zombie", zombie=1.0, colors=c, look=1.0)
    if not drawn_me:
        character(img, "npc1", 540, me_y, 1.15, colors=BOY, walk=t * 6, arms="down", face="o", look=-0.4)
    digital(img, "3:33", 540, 330, 120)
    return dict(zoom=1.04, fx=540, fy=1000)

def zz_building(img, t, T, L):
    sky(img, "night"); stars(img, t)
    tgt = city(img, t, lit_window=t > L[1][0] + 0.5, seed=15)
    ground(img, BASE, (40, 40, 55))
    horde(img, t, 20, seed=84, frozen=True, y0=BASE + 40, y1=BASE + 380, s0=0.5, s1=1.0, look=1.0)
    d = ImageDraw.Draw(img)
    if t > L[1][0] and tgt:
        k = clamp((t - L[1][0]) / 0.8)
        ax, ay = 200, BASE - 60
        d.line([ax, ay, lerp(ax, tgt[0], k), lerp(ay, tgt[1], k)], fill=(255, 60, 60), width=8)
    z = 1.0
    fx, fy = 540, 1000
    if t > L[2][0] and tgt:
        k = ease(clamp((t - L[2][0]) / 1.2))
        z = lerp(1.0, 2.6, k); fx = lerp(540, tgt[0], k); fy = lerp(1000, tgt[1], k)
    return dict(zoom=z, fx=fx, fy=fy)

def zz_window(img, t, T, L):
    sky(img, "black")
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, W, H], fill=(30, 30, 48))
    for yy in range(0, H, 90):
        d.line([0, yy, W, yy], fill=(26, 26, 42), width=4)
    # big window
    x0, y0, x1, y1 = 170, 380, 910, 1320
    g = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ImageDraw.Draw(g).rectangle([x0 - 60, y0 - 60, x1 + 60, y1 + 60], fill=(255, 210, 130, 80))
    img.alpha_composite(g.filter(ImageFilter.GaussianBlur(40)))
    d.rectangle([x0, y0, x1, y1], fill=(255, 215, 140), outline=OUT, width=10)
    k = ease(clamp((t - L[0][0] - 0.5) / 2))
    tmp = Image.new("RGBA", img.size, (0, 0, 0, 0))
    character(tmp, "npc1", 540, y1 + 260, 2.0, colors=BOY, face="flat", look=0, tint=(20, 15, 25) if t < L[1][0] else None)
    if t < L[1][0]:
        a = tmp.split()[3]
        sil = Image.new("RGBA", img.size, (25, 18, 22, 255)); sil.putalpha(a.point(lambda v: int(v * k)))
        tmp = sil
    else:
        a = tmp.split()[3]; tmp.putalpha(a.point(lambda v: int(v * k)))
    m = Image.new("L", img.size, 0)
    ImageDraw.Draw(m).rectangle([x0 + 8, y0 + 8, x1 - 8, y1 - 8], fill=255)
    img.paste(tmp, (0, 0), Image.composite(tmp.split()[3], Image.new("L", img.size, 0), m))
    d.line([540, y0, 540, y1], fill=OUT, width=10)
    d.line([x0, (y0 + y1) / 2, x1, (y0 + y1) / 2], fill=OUT, width=10)
    return dict(zoom=1.0 + 0.1 * ease(t / T), fx=540, fy=850)

def zz_turn(img, t, T, L):
    sky(img, "night"); stars(img, t)
    city(img, t, seed=16)
    ground(img, BASE, (40, 40, 55))
    k = ease(clamp((t - L[0][0] - 1.0) / 0.6))
    look = 1.0 - k
    rnd = random.Random(85)
    zs = sorted([(rnd.uniform(-60, 1140), rnd.uniform(BASE + 20, BASE + 420), zcolors(rnd)) for _ in range(18)], key=lambda z: z[1])
    for x, y, c in zs:
        s = lerp(0.55, 1.35, (y - BASE - 20) / 400)
        character(img, "npc1", x, y, s, arms="zombie" if k > 0.5 else "down", face="zombie", zombie=1.0, colors=c, look=look)
    digital(img, "3:34" if t > L[0][0] + 0.8 else "3:33", 540, 400, 230)
    if t > L[1][0]:
        overlay(img, (90, 0, 0, int(100 * clamp((t - L[1][0]) / 0.6))))
    z = 1.0 + (0.25 * ease(clamp((t - L[1][0]) / 1.5)) if t > L[1][0] else 0.03)
    return dict(zoom=z, fx=540, fy=1150, shake=4 if t > L[1][0] else 0)

SCENE_FN = {
    "bracelet": dict(hook=br_hook, family=br_family, **{"break": br_break}, closet=br_closet, morning=br_morning, reveal=br_reveal),
    "think": dict(hook=th_hook, corner=th_corner, voice=th_voice, shield=th_shield, flash=th_flash, wall=th_wall),
    "immune": dict(hook=im_hook, school=im_school, cough=im_cough, turned=im_turned, road=im_road, knock=im_knock),
    "lottery": dict(hook=lo_hook, jar=lo_jar, name=lo_name, run=lo_run, town=lo_town, truth=lo_truth),
    "333": dict(hook=zz_hook, roof=zz_roof, walk=zz_walk, building=zz_building, window=zz_window, turn=zz_turn),
}

from scenes2 import SCENE_FN2
SCENE_FN.update(SCENE_FN2)
