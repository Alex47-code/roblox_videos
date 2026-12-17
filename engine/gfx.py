import math, random
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H = 1080, 1920
FONT = "/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf"
OUT = (25, 22, 30)

def font(sz):
    return ImageFont.truetype(FONT, sz)

def shade(c, f):
    return tuple(max(0, min(255, int(v * f))) for v in c[:3])

def lerp(a, b, t):
    return a + (b - a) * t

def clamp(x, a=0.0, b=1.0):
    return max(a, min(b, x))

def ease(t):
    t = clamp(t)
    return t * t * (3 - 2 * t)

def gradient(w, h, top, bottom):
    t = np.linspace(0, 1, h)[:, None]
    top = np.array(top, float); bottom = np.array(bottom, float)
    rows = top * (1 - t) + bottom * t
    arr = np.repeat(rows[:, None, :], w, axis=1).astype(np.uint8)
    img = Image.fromarray(arr, "RGB").convert("RGBA")
    return img

def rot_rect(px, py, w, h, ang):
    """rectangle hanging from pivot (px,py) at top-center, rotated by ang degrees."""
    a = math.radians(ang)
    ca, sa = math.cos(a), math.sin(a)
    pts = [(-w / 2, 0), (w / 2, 0), (w / 2, h), (-w / 2, h)]
    return [(px + x * ca - y * sa, py + x * sa + y * ca) for x, y in pts]

def block(d, x0, y0, x1, y1, col, ow=4, depth=0.0):
    """flat front rectangle with toon 3D shading strips."""
    d.rectangle([x0, y0, x1, y1], fill=col)
    wpx = x1 - x0; hpx = y1 - y0
    d.rectangle([x1 - wpx * 0.16, y0, x1, y1], fill=shade(col, 0.82))
    d.rectangle([x0, y0, x1, y0 + max(3, hpx * 0.08)], fill=shade(col, 1.15))
    d.rectangle([x0, y0, x1, y1], outline=OUT, width=ow)

def poly(d, pts, col, ow=4):
    d.polygon(pts, fill=col)
    d.line(pts + [pts[0]], fill=OUT, width=ow, joint="curve")

# ---------------------------------------------------------------- characters
SKIN = (250, 205, 120)

CHARS = {
    "me":    dict(shirt=(70, 120, 210), pants=(45, 45, 70), hair=(40, 30, 30), hairstyle="long"),
    "lily":  dict(shirt=(240, 110, 160), pants=(90, 70, 160), hair=(120, 70, 35), hairstyle="pigtails"),
    "lilyA": dict(shirt=(240, 110, 160), pants=(90, 70, 160), hair=(120, 70, 35), hairstyle="pony"),
    "mom":   dict(shirt=(120, 180, 110), pants=(60, 70, 90), hair=(170, 60, 40), hairstyle="bun"),
    "momO":  dict(shirt=(120, 180, 110), pants=(60, 70, 90), hair=(170, 165, 165), hairstyle="bun"),
    "dad":   dict(shirt=(200, 160, 70), pants=(50, 60, 80), hair=(60, 45, 30), hairstyle="short"),
    "kid":   dict(shirt=(255, 200, 70), pants=(80, 120, 200), hair=(120, 70, 35), hairstyle="pigtails"),
    "npc1":  dict(shirt=(150, 150, 160), pants=(70, 70, 80), hair=(30, 30, 30), hairstyle="short"),
    "npc2":  dict(shirt=(180, 90, 80), pants=(60, 60, 70), hair=(200, 170, 90), hairstyle="bun"),
    "npc3":  dict(shirt=(80, 150, 150), pants=(40, 50, 60), hair=(90, 60, 40), hairstyle="short"),
}

def character(img, who, x, y, s=1.0, walk=None, arms="down", face="smile",
              alpha=1.0, tint=None, tears=0.0, look=0.0, mouth_open=False,
              zombie=0.0, bracelet=False, bite=False, hold_flare=False, colors=None):
    """Blocky toy figure, feet at (x,y). s=1 -> ~300px tall adult."""
    c = dict(CHARS[who])
    if colors:
        c.update(colors)
    if zombie > 0:
        for k in ("shirt", "pants"):
            c[k] = shade(c[k], 1 - 0.3 * zombie)
    if tint is not None:
        for k in ("shirt", "pants", "hair"):
            c[k] = tuple(int(lerp(c[k][i], tint[i], 0.55)) for i in range(3))
        skin = tuple(int(lerp(SKIN[i], tint[i], 0.55)) for i in range(3))
    else:
        skin = SKIN
    if zombie > 0:
        skin = tuple(int(lerp(skin[i], (125, 172, 100)[i], zombie)) for i in range(3))
    u = 12.5 * s
    pad = int(30 * u)
    layer = Image.new("RGBA", (pad * 2, pad * 2), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    cx, fy = pad, pad + int(10 * u)
    ow = max(2, int(0.35 * u))
    leg_h, torso_h, torso_w, head = 8.5 * u, 8.5 * u, 8 * u, 6.6 * u
    hip = fy - leg_h
    sh = hip - torso_h
    ph = 0 if walk is None else walk
    la = 28 * math.sin(ph) if walk is not None else 0
    # legs
    for side, ang in ((-1, la), (1, -la)):
        pts = rot_rect(cx + side * 2 * u, hip, 3.9 * u, leg_h, ang)
        poly(d, pts, c["pants"] if side < 0 else shade(c["pants"], 0.85), ow)
    # arms behind torso when swinging
    if arms == "down":
        aa = (6, -6)
    elif arms == "walk":
        aa = (-la * 1.1, la * 1.1)
    elif arms == "up":
        aa = (150, -150)
    elif arms == "reach":
        aa = (-75, -40)
    elif arms == "hold":
        aa = (-35, 35)
    elif arms == "wave":
        aa = (8, -150 + 20 * math.sin(ph * 2))
    elif arms == "push":
        aa = (-85, -85)
    elif arms == "zombie":
        wob = 8 * math.sin(ph * 0.7) if walk is not None else 0
        aa = (-100 + wob, -100 - wob)
    elif arms == "wide":
        aa = (-120, -120)
    else:
        aa = (6, -6)
    # torso
    block(d, cx - torso_w / 2, sh, cx + torso_w / 2, hip, c["shirt"], ow)
    if zombie > 0.5:
        d.polygon([(cx - torso_w / 2 + ow, hip - ow), (cx - torso_w / 2 + 2.5 * u, hip - ow), (cx - torso_w / 2 + 1.2 * u, hip - 2.5 * u), (cx - torso_w / 2 + ow, hip - 1.5 * u)], fill=shade(c["shirt"], 0.55))
        d.polygon([(cx + 0.5 * u, sh + 3 * u), (cx + 2.2 * u, sh + 3.6 * u), (cx + 1.0 * u, sh + 4.8 * u)], fill=shade(c["shirt"], 0.55))
        d.ellipse([cx - 2.5 * u, sh + 2 * u, cx - 1.2 * u, sh + 3 * u], fill=(110, 40, 40))
    for side, ang in ((-1, aa[0]), (1, aa[1])):
        px = cx + side * (torso_w / 2 + 1.5 * u)
        A = -ang * side if arms in ("reach", "push", "zombie", "wide") else ang
        pts = rot_rect(px, sh + 0.8 * u, 3.2 * u, 8 * u, A)
        poly(d, pts, skin if side > 0 else shade(skin, 0.95), ow)
        # sleeve
        sp = rot_rect(px, sh + 0.8 * u, 3.3 * u, 3.2 * u, A)
        poly(d, sp, c["shirt"], ow)
        a_ = math.radians(A); ca, sa = math.cos(a_), math.sin(a_)
        def P(xx, yy):
            return (px + xx * ca - yy * sa, sh + 0.8 * u + xx * sa + yy * ca)
        if side > 0 and bracelet:
            band = [P(-1.9 * u, 5.7 * u), P(1.9 * u, 5.7 * u), P(1.9 * u, 6.9 * u), P(-1.9 * u, 6.9 * u)]
            poly(d, band, (230, 30, 40), max(2, ow - 1))
        if side < 0 and bite:
            bx, by = P(0, 5.0 * u)
            d.ellipse([bx - 1.2 * u, by - 0.8 * u, bx + 1.2 * u, by + 0.8 * u], fill=(120, 30, 60), outline=(70, 10, 30), width=max(2, ow - 1))
            for k_ in range(4):
                tx = bx - 0.9 * u + k_ * 0.6 * u
                d.line([tx, by - 0.5 * u, tx, by + 0.5 * u], fill=(60, 0, 20), width=max(1, ow - 2))
        if side > 0 and hold_flare:
            fx_, fy_ = P(0, 8.2 * u)
            g = Image.new("RGBA", layer.size, (0, 0, 0, 0))
            gd = ImageDraw.Draw(g)
            gd.ellipse([fx_ - 9 * u, fy_ - 9 * u, fx_ + 9 * u, fy_ + 9 * u], fill=(255, 60, 40, 90))
            g = g.filter(ImageFilter.GaussianBlur(4 * u))
            layer.alpha_composite(g)
            d.rectangle([fx_ - 0.7 * u, fy_ - 2.5 * u, fx_ + 0.7 * u, fy_ + 1 * u], fill=(200, 40, 40), outline=OUT)
            d.ellipse([fx_ - 1.3 * u, fy_ - 3.8 * u, fx_ + 1.3 * u, fy_ - 1.6 * u], fill=(255, 230, 150))
    # head
    hx0, hy0 = cx - head / 2 + look * u, sh - head - 0.4 * u
    hx1, hy1 = hx0 + head, sh - 0.4 * u
    # neck
    d.rectangle([cx - 1.4 * u, sh - 0.8 * u, cx + 1.4 * u, sh + 0.4 * u], fill=shade(skin, 0.85))
    hs = c["hairstyle"]; hc = c["hair"]
    if hs == "long":
        poly(d, [(hx0 - 0.6 * u, hy0 + 1 * u), (hx1 + 0.6 * u, hy0 + 1 * u), (hx1 + 0.8 * u, hy1 + 2.5 * u), (hx0 - 0.8 * u, hy1 + 2.5 * u)], shade(hc, 0.85), ow)
    if hs == "pony":
        poly(d, [(hx1 - 0.5 * u, hy0 + 1 * u), (hx1 + 1.8 * u, hy0 + 1.5 * u), (hx1 + 1.4 * u, hy1 + 2 * u), (hx1, hy1)], shade(hc, 0.85), ow)
    d.rounded_rectangle([hx0, hy0, hx1, hy1], radius=1.4 * u, fill=skin, outline=OUT, width=ow)
    d.rectangle([hx1 - head * 0.14, hy0 + 1.2 * u, hx1 - ow, hy1 - 1.2 * u], fill=shade(skin, 0.88))
    # hair top
    poly(d, [(hx0 - 0.4 * u, hy0 + 2.2 * u), (hx0 - 0.4 * u, hy0 - 0.6 * u), (hx1 + 0.4 * u, hy0 - 0.6 * u),
             (hx1 + 0.4 * u, hy0 + 2.2 * u), (hx1 - 1.5 * u, hy0 + 1.4 * u), (hx0 + 2.5 * u, hy0 + 1.6 * u)], hc, ow)
    if hs == "pigtails":
        for side in (-1, 1):
            bx = hx0 - 1.6 * u if side < 0 else hx1 + 0.2 * u
            d.rounded_rectangle([bx, hy0 + 1.2 * u, bx + 1.6 * u, hy0 + 4.5 * u], radius=0.6 * u, fill=hc, outline=OUT, width=ow)
    if hs == "bun":
        d.ellipse([cx - 1.8 * u + look * u, hy0 - 2.8 * u, cx + 1.8 * u + look * u, hy0 + 0.2 * u], fill=hc, outline=OUT, width=ow)
    # face
    ex = (hx0 + hx1) / 2
    ey = hy0 + head * 0.52
    for side in (-1, 1):
        if zombie > 0.5:
            d.ellipse([ex + side * 1.5 * u - 0.75 * u, ey - 0.8 * u, ex + side * 1.5 * u + 0.75 * u, ey + 0.5 * u], fill=(240, 235, 200), outline=OUT, width=max(2, ow - 1))
            d.ellipse([ex + side * 1.5 * u - 0.3 * u, ey - 0.4 * u, ex + side * 1.5 * u + 0.3 * u, ey + 0.2 * u], fill=(200, 20, 20))
        else:
            d.rounded_rectangle([ex + side * 1.5 * u - 0.45 * u, ey - 0.9 * u, ex + side * 1.5 * u + 0.45 * u, ey + 0.5 * u], radius=0.4 * u, fill=OUT)
    my = ey + 1.6 * u
    if face == "zombie":
        zz = [(ex - 1.4 * u + i * 0.35 * u, my + (0.35 * u if i % 2 else -0.15 * u)) for i in range(9)]
        d.line(zz, fill=OUT, width=ow)
    elif mouth_open:
        d.ellipse([ex - 0.8 * u, my - 0.5 * u, ex + 0.8 * u, my + 1.1 * u], fill=(90, 20, 30), outline=OUT, width=ow)
    elif face == "smile":
        d.arc([ex - 1.5 * u, my - 1.2 * u, ex + 1.5 * u, my + 0.6 * u], 20, 160, fill=OUT, width=ow)
    elif face == "sad":
        d.arc([ex - 1.3 * u, my - 0.1 * u, ex + 1.3 * u, my + 1.4 * u], 200, 340, fill=OUT, width=ow)
    elif face == "o":
        d.ellipse([ex - 0.6 * u, my - 0.5 * u, ex + 0.6 * u, my + 0.7 * u], fill=OUT)
    else:
        d.line([ex - 1 * u, my, ex + 1 * u, my], fill=OUT, width=ow)
    if face in ("sad",) or tears > 0:
        for side in (-1, 1):
            d.line([ex + side * 1.5 * u - 0.7 * u, ey - 1.6 * u, ex + side * 1.5 * u + 0.7 * u, ey - 1.2 * u + (0 if side < 0 else -0.4 * u)], fill=OUT, width=max(2, ow - 1))
    if tears > 0:
        for side in (-1, 1):
            k = (tears * 1.3 + (0.5 if side > 0 else 0)) % 1.0
            tx = ex + side * 1.6 * u
            ty = ey + 0.8 * u + k * 3 * u
            d.ellipse([tx - 0.4 * u, ty - 0.5 * u, tx + 0.4 * u, ty + 0.5 * u], fill=(110, 190, 255))
    if alpha < 1.0:
        a = layer.split()[3].point(lambda v: int(v * alpha))
        layer.putalpha(a)
    img.alpha_composite(layer, (int(x - pad), int(y - fy)))

def cat(img, x, y, s=1.0, t=0.0, run=False):
    u = 10 * s
    d = ImageDraw.Draw(img)
    col = (240, 150, 50)
    ow = max(2, int(0.35 * u))
    ph = math.sin(t * 18) if run else 0
    # legs
    for i, lx in enumerate((-3, -1.5, 2, 3.5)):
        off = (ph if i % 2 else -ph) * 0.9 * u
        d.rectangle([x + lx * u + off, y - 2 * u, x + lx * u + 1.1 * u + off, y], fill=shade(col, 0.8), outline=OUT, width=ow)
    # tail
    ta = math.sin(t * 6) * 0.6
    tx, ty = x - 4.5 * u, y - 4.5 * u
    d.line([tx, ty, tx - 3 * u * math.cos(ta), ty - 3 * u * (1 + math.sin(ta) * 0.4)], fill=OUT, width=int(1.6 * u))
    d.line([tx, ty, tx - 3 * u * math.cos(ta), ty - 3 * u * (1 + math.sin(ta) * 0.4)], fill=col, width=int(1.0 * u))
    block(d, x - 5 * u, y - 6 * u, x + 4.5 * u, y - 1.8 * u, col, ow)
    # stripes
    for sx in (-2.5, 0, 2.5):
        d.line([x + sx * u, y - 6 * u, x + sx * u, y - 4.5 * u], fill=shade(col, 0.7), width=ow)
    # head
    hx, hy = x + 3.5 * u, y - 7.5 * u
    poly(d, [(hx - 0.2 * u, hy - 1 * u), (hx + 0.8 * u, hy - 3 * u), (hx + 1.8 * u, hy - 1 * u)], col, ow)
    poly(d, [(hx + 2.4 * u, hy - 1 * u), (hx + 3.4 * u, hy - 3 * u), (hx + 4.4 * u, hy - 1 * u)], col, ow)
    d.rounded_rectangle([hx - 0.5 * u, hy - 1.2 * u, hx + 4.8 * u, hy + 3.6 * u], radius=u, fill=col, outline=OUT, width=ow)
    for ex in (hx + 1.2 * u, hx + 3.2 * u):
        d.ellipse([ex - 0.4 * u, hy + 0.6 * u, ex + 0.4 * u, hy + 1.6 * u], fill=OUT)
    d.polygon([(hx + 2 * u, hy + 2 * u), (hx + 2.5 * u, hy + 2 * u), (hx + 2.25 * u, hy + 2.4 * u)], fill=(230, 100, 120))

# ---------------------------------------------------------------- props
def clock_face(d, cx, cy, r, hh, mm, ow=5):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(245, 240, 220), outline=OUT, width=ow)
    for i in range(12):
        a = math.radians(i * 30)
        d.line([cx + math.sin(a) * r * 0.78, cy - math.cos(a) * r * 0.78, cx + math.sin(a) * r * 0.9, cy - math.cos(a) * r * 0.9], fill=OUT, width=max(2, ow - 1))
    am = math.radians(mm * 6)
    ah = math.radians((hh % 12) * 30 + mm * 0.5)
    d.line([cx, cy, cx + math.sin(ah) * r * 0.5, cy - math.cos(ah) * r * 0.5], fill=OUT, width=ow + 3)
    d.line([cx, cy, cx + math.sin(am) * r * 0.78, cy - math.cos(am) * r * 0.78], fill=(180, 30, 30), width=ow)
    d.ellipse([cx - ow, cy - ow, cx + ow, cy + ow], fill=OUT)

def house(img, x0, base, w, h, wall, roof, lit=True, door_open=0.0, night=True, door_col=(120, 70, 40), glow_door=False):
    d = ImageDraw.Draw(img)
    dep = w * 0.18
    # side face
    poly(d, [(x0 + w, base - h), (x0 + w + dep, base - h - dep * 0.5), (x0 + w + dep, base - dep * 0.5), (x0 + w, base)], shade(wall, 0.7))
    # roof
    poly(d, [(x0 - 15, base - h), (x0 + w / 2, base - h - w * 0.45), (x0 + w + 15, base - h)], roof)
    poly(d, [(x0 + w / 2, base - h - w * 0.45), (x0 + w / 2 + dep, base - h - w * 0.45 - dep * 0.5), (x0 + w + 15 + dep, base - h - dep * 0.5), (x0 + w + 15, base - h)], shade(roof, 0.75))
    block(d, x0, base - h, x0 + w, base, wall)
    wc = (255, 215, 110) if lit else ((60, 70, 100) if night else (150, 200, 235))
    ww = w * 0.22
    for wx in (x0 + w * 0.12, x0 + w * 0.66):
        wy = base - h * 0.78
        if lit and night:
            glow = Image.new("RGBA", img.size, (0, 0, 0, 0))
        d.rectangle([wx, wy, wx + ww, wy + ww], fill=wc, outline=OUT, width=4)
        d.line([wx + ww / 2, wy, wx + ww / 2, wy + ww], fill=OUT, width=4)
        d.line([wx, wy + ww / 2, wx + ww, wy + ww / 2], fill=OUT, width=4)
    # door
    dw, dh = w * 0.24, h * 0.42
    dx = x0 + w / 2 - dw / 2
    inner = (255, 220, 130) if (glow_door or (lit and night)) else (40, 30, 30)
    d.rectangle([dx, base - dh, dx + dw, base], fill=inner, outline=OUT, width=4)
    if door_open < 1.0:
        dw2 = dw * (1 - door_open)
        block(d, dx, base - dh, dx + dw2, base, door_col)
        if dw2 > 14:
            d.ellipse([dx + dw2 - 16, base - dh / 2 - 5, dx + dw2 - 6, base - dh / 2 + 5], fill=(240, 200, 60))
    return dict(door_x=dx + dw / 2, door_w=dw, door_h=dh)

def tower(img, cx, base, w, h, hh, mm, bell_ang=0.0, night=True):
    d = ImageDraw.Draw(img)
    col = (150, 140, 155) if night else (200, 190, 175)
    dep = w * 0.2
    poly(d, [(cx + w / 2, base - h), (cx + w / 2 + dep, base - h - dep * 0.5), (cx + w / 2 + dep, base - dep * 0.5), (cx + w / 2, base)], shade(col, 0.7))
    block(d, cx - w / 2, base - h, cx + w / 2, base, col)
    # bricks
    for yy in range(int(base - h + 60), int(base), 70):
        d.line([cx - w / 2 + 4, yy, cx + w / 2 - 4, yy], fill=shade(col, 0.85), width=3)
    # belfry
    by = base - h
    bh = w * 0.75
    block(d, cx - w / 2 - 10, by - bh, cx + w / 2 + 10, by, shade(col, 0.95))
    d.rectangle([cx - w * 0.32, by - bh * 0.85, cx + w * 0.32, by - bh * 0.08], fill=(20, 18, 30), outline=OUT, width=4)
    # bell
    pivx, pivy = cx, by - bh * 0.82
    a = math.radians(bell_ang)
    bw, bhh = w * 0.42, w * 0.42
    pts = [(-bw * 0.25, 0), (bw * 0.25, 0), (bw * 0.5, bhh), (-bw * 0.5, bhh)]
    ca, sa = math.cos(a), math.sin(a)
    P = [(pivx + x * ca - y * sa, pivy + x * sa + y * ca) for x, y in pts]
    poly(d, P, (225, 175, 60))
    # roof
    poly(d, [(cx - w / 2 - 30, by - bh), (cx, by - bh - w * 0.8), (cx + w / 2 + 30, by - bh)], (110, 60, 70))
    clock_face(d, cx, base - h + w * 0.55, w * 0.36, hh, mm)

def moon(img, x, y, r):
    glow = Image.new("RGBA", img.size, (0, 0, 0, 0))
    gd = ImageDraw.Draw(glow)
    gd.ellipse([x - r * 2.2, y - r * 2.2, x + r * 2.2, y + r * 2.2], fill=(230, 230, 255, 40))
    glow = glow.filter(ImageFilter.GaussianBlur(r * 0.6))
    img.alpha_composite(glow)
    d = ImageDraw.Draw(img)
    d.ellipse([x - r, y - r, x + r, y + r], fill=(245, 245, 225))
    d.ellipse([x - r * 0.4, y - r * 0.3, x - r * 0.1, y], fill=(225, 225, 205))
    d.ellipse([x + r * 0.2, y + r * 0.2, x + r * 0.55, y + r * 0.55], fill=(225, 225, 205))

def stars(img, t, seed=1, n=70, ymax=900):
    rnd = random.Random(seed)
    d = ImageDraw.Draw(img)
    for i in range(n):
        x = rnd.uniform(0, img.size[0]); y = rnd.uniform(0, ymax)
        r = rnd.uniform(1.5, 4)
        tw = 0.5 + 0.5 * math.sin(t * rnd.uniform(1, 3) + i)
        c = int(150 + 105 * tw)
        d.ellipse([x - r, y - r, x + r, y + r], fill=(c, c, 255))

def lamp(img, x, base, on=1.0):
    d = ImageDraw.Draw(img)
    if on > 0:
        g = Image.new("RGBA", img.size, (0, 0, 0, 0))
        gd = ImageDraw.Draw(g)
        gd.polygon([(x - 20, base - 470), (x + 20, base - 470), (x + 200, base), (x - 200, base)], fill=(255, 220, 140, int(70 * on)))
        gd.ellipse([x - 90, base - 560, x + 90, base - 380], fill=(255, 220, 140, int(90 * on)))
        g = g.filter(ImageFilter.GaussianBlur(25))
        img.alpha_composite(g)
    d.rectangle([x - 9, base - 480, x + 9, base], fill=(50, 50, 60), outline=OUT, width=3)
    block(d, x - 30, base - 520, x + 30, base - 470, (255, 225, 150) if on > 0.3 else (90, 90, 90))

def fog(img, t, y0, y1, alpha=60, seed=3):
    rnd = random.Random(seed)
    g = Image.new("RGBA", img.size, (0, 0, 0, 0))
    gd = ImageDraw.Draw(g)
    for i in range(14):
        cx = (rnd.uniform(0, img.size[0] + 600) + t * rnd.uniform(20, 60)) % (img.size[0] + 600) - 300
        cy = rnd.uniform(y0, y1)
        rx, ry = rnd.uniform(200, 420), rnd.uniform(40, 90)
        gd.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=(200, 205, 230, alpha))
    g = g.filter(ImageFilter.GaussianBlur(30))
    img.alpha_composite(g)

def ground(img, base, col):
    d = ImageDraw.Draw(img)
    d.rectangle([0, base, img.size[0], img.size[1]], fill=col)
    d.rectangle([0, base, img.size[0], base + 40], fill=shade(col, 1.2))
    d.line([0, base, img.size[0], base], fill=OUT, width=4)
    for i in range(0, img.size[0], 160):
        d.rectangle([i + 30, base + 170, i + 120, base + 190], fill=shade(col, 1.35))

def bubble(img, x, y, text, sz=58, col=(255, 255, 255)):
    d = ImageDraw.Draw(img)
    f = font(sz)
    bb = d.textbbox((0, 0), text, font=f)
    tw, th = bb[2] - bb[0], bb[3] - bb[1]
    px, py = 36, 26
    r = [x - tw / 2 - px, y - th / 2 - py, x + tw / 2 + px, y + th / 2 + py]
    d.polygon([(x - 30, r[3] - 6), (x + 10, r[3] - 6), (x - 40, r[3] + 50)], fill=col, outline=OUT)
    d.rounded_rectangle(r, radius=30, fill=col, outline=OUT, width=5)
    d.rectangle([x - 26, r[3] - 10, x + 6, r[3] - 2], fill=col)
    d.text((x - tw / 2 - bb[0], y - th / 2 - bb[1]), text, font=f, fill=OUT)

def vignette(strength=0.55):
    yy, xx = np.mgrid[0:H, 0:W]
    dx = (xx - W / 2) / (W / 2); dy = (yy - H / 2) / (H / 2)
    r = np.sqrt(dx ** 2 * 1.0 + dy ** 2 * 0.8)
    a = np.clip((r - 0.65) / 0.75, 0, 1) ** 1.6 * 255 * strength
    arr = np.zeros((H, W, 4), np.uint8); arr[..., 3] = a.astype(np.uint8)
    return Image.fromarray(arr, "RGBA")

def caption(img, text, y=1330, sz=82, hl=None):
    d = ImageDraw.Draw(img)
    f = font(sz)
    words = text.split()
    lines, cur = [], ""
    for w_ in words:
        test = (cur + " " + w_).strip()
        if d.textlength(test, font=f) > 900 and cur:
            lines.append(cur); cur = w_
        else:
            cur = test
    if cur: lines.append(cur)
    lh = sz * 1.15
    y0 = y - lh * len(lines) / 2
    for i, ln in enumerate(lines):
        tw = d.textlength(ln, font=f)
        d.text((W / 2 - tw / 2, y0 + i * lh), ln, font=f, fill=(255, 255, 255) if hl is None else hl,
               stroke_width=10, stroke_fill=(0, 0, 0))
