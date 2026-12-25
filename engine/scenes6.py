# Scenes for D7 (How to Survive a Packed Doomsday Screening: dark cinema, blue/purple screen glow, comedy)
# and P2-C (Immune Part 2: grey snow, cold blue, campfire night). Original blocky characters only, no brand imagery.
import math, random
from PIL import Image, ImageDraw, ImageFilter
from gfx import *
from zscenes import BASE, SKIES, sky, big_text, overlay, digital, horde, particles, zcolors
from scenes2 import card, popcorn
from scenes3 import frac, pop, sparkle, mouth_tape

SKIES.update({
    "cine": ((6, 6, 18), (28, 16, 40)),
    "grey": ((120, 128, 140), (196, 200, 208)),
    "coldnight": ((6, 10, 24), (30, 40, 70)),
})

def at(L, i, f):
    s, e = L[i]
    return s + (e - s) * f

# ============================================================ D7  CINEMA RULES
ME7 = dict(shirt=(250, 120, 60), pants=(45, 50, 80), hair=(60, 35, 20), hairstyle="long")
EXPL = dict(shirt=(90, 170, 90), pants=(60, 60, 70), hair=(200, 160, 60), hairstyle="short")
BIG = dict(shirt=(70, 80, 160), pants=(40, 40, 55), hair=(90, 60, 40), hairstyle="short")
FR1 = dict(shirt=(200, 60, 140), pants=(50, 50, 70), hair=(25, 20, 20), hairstyle="bun")
FR2 = dict(shirt=(60, 170, 200), pants=(60, 50, 50), hair=(150, 90, 40), hairstyle="short")
CROWD = [dict(shirt=c, pants=(45, 45, 60), hair=h, hairstyle=hs) for c, h, hs in (
    ((150, 60, 60), (30, 25, 20), "short"), ((80, 120, 170), (120, 80, 40), "long"), ((170, 150, 70), (20, 20, 20), "bun"),
    ((100, 160, 110), (200, 170, 90), "short"), ((140, 90, 170), (60, 40, 30), "pony"), ((200, 110, 80), (40, 30, 30), "short"),
    ((90, 90, 110), (150, 120, 70), "long"), ((60, 140, 140), (30, 30, 30), "short"))]

def screen_fx(img, t, x0=110, y0=230, x1=970, y1=740, mode="battle", k=0.0):
    """Abstract screen content: two glowing orbs clashing (no film imagery)."""
    d = ImageDraw.Draw(img)
    hue = 0.5 + 0.5 * math.sin(t * 1.7)
    base = (int(lerp(30, 80, hue)), int(lerp(40, 20, hue)), int(lerp(120, 160, hue)))
    g = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ImageDraw.Draw(g).rectangle([x0 - 40, y0 - 40, x1 + 40, y1 + 120], fill=base + (150,))
    img.alpha_composite(g.filter(ImageFilter.GaussianBlur(60)))
    d.rectangle([x0, y0, x1, y1], fill=base, outline=(10, 10, 20), width=8)
    if mode == "battle":
        cx = (x0 + x1) / 2; cy = (y0 + y1) / 2
        off = 160 + 90 * math.sin(t * 2.3)
        for side, col in ((-1, (90, 200, 255)), (1, (255, 90, 60))):
            ox = cx + side * off
            for r, a in ((110, 60), (70, 120), (40, 255)):
                d.ellipse([ox - r, cy - r, ox + r, cy + r], fill=col + (a,) if a < 255 else (255, 255, 255))
        if math.sin(t * 2.3) < -0.6:
            d.polygon([(cx - 40, cy), (cx, cy - 120), (cx + 40, cy), (cx, cy + 120)], fill=(255, 255, 230))
    elif mode == "credits":
        for i in range(9):
            yy = y1 - ((t * 90 + i * 60) % (y1 - y0 - 20)) - 10
            w = 180 + (i * 97) % 260
            d.rectangle([(x0 + x1) / 2 - w / 2, yy, (x0 + x1) / 2 + w / 2, yy + 16], fill=(200, 200, 210))
    elif mode == "flash":
        d.rectangle([x0, y0, x1, y1], fill=(int(lerp(40, 255, k)), int(lerp(30, 245, k)), int(lerp(80, 200, k))))
        if k > 0.5:
            big_text(img, "?!", (y0 + y1) / 2 - 110, 180, (40, 30, 60))

def cine_room(img, t, mode="battle", k=0.0):
    sky(img, "cine")
    screen_fx(img, t, mode=mode, k=k)
    d = ImageDraw.Draw(img)
    for x in (0, W - 70):
        d.rectangle([x, 0, x + 70, BASE], fill=(70, 10, 25))

def seat_back(img, x, y, s=1.0, col=(120, 25, 45)):
    d = ImageDraw.Draw(img)
    block(d, x - 85 * s, y - 330 * s, x + 85 * s, y - 60 * s, col, 4)

def seat_front(img, x, y, s=1.0, col=(120, 25, 45)):
    d = ImageDraw.Draw(img)
    block(d, x - 95 * s, y - 120 * s, x + 95 * s, y + 10 * s, shade(col, 0.8), 4)

def seated(img, x, y, s, colors, **kw):
    seat_back(img, x, y, s)
    character(img, "npc1", x, y, s, colors=colors, **kw)
    seat_front(img, x, y, s)

def back_row(img, t, y=BASE - 40, s=0.75, faces=None, skip=()):
    for i, c in enumerate(CROWD):
        x = 80 + i * 132
        if i in skip:
            seat_back(img, x, y, s); seat_front(img, x, y, s); continue
        f = (faces or {}).get(i, "smile")
        seated(img, x, y + 4 * math.sin(t * 3 + i), s, c, face=f, look=0.1 * math.sin(i))

def rule_card(img, n, t, t0=0.0):
    card(img, 230, 330, 330, 130, f"RULE {n}", (230, 60, 60), 84, a=pop(t, t0, 0.25), ang=-6)

def tissues(img, x, y, s=1.0):
    d = ImageDraw.Draw(img)
    block(d, x - 70 * s, y - 70 * s, x + 70 * s, y, (120, 200, 230), 4)
    d.polygon([(x - 30 * s, y - 70 * s), (x, y - 130 * s), (x + 35 * s, y - 70 * s)], fill=(250, 250, 250), outline=OUT)

def phone(img, x, y, s=1.0, glow=1.0, txt=None):
    g = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ImageDraw.Draw(g).ellipse([x - 120 * s, y - 160 * s, x + 120 * s, y + 160 * s], fill=(180, 220, 255, int(110 * glow)))
    img.alpha_composite(g.filter(ImageFilter.GaussianBlur(30)))
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([x - 50 * s, y - 95 * s, x + 50 * s, y + 95 * s], radius=14 * s, fill=(20, 20, 25), outline=OUT, width=4)
    d.rectangle([x - 42 * s, y - 80 * s, x + 42 * s, y + 80 * s], fill=(200, 230, 255))
    if txt:
        f = font(int(19 * s))
        for i, ln in enumerate(txt.split("\n")):
            tw = d.textlength(ln, font=f)
            d.text((x - tw / 2, y - 60 * s + i * 30 * s), ln, font=f, fill=(200, 30, 30))

def bucket(img, x, y, s=1.0, fill=1.0):
    d = ImageDraw.Draw(img)
    w, h = 110 * s, 140 * s
    n = int(round(9 * fill))
    for i in range(n):
        px = x - w / 2 + (i % 5) * w / 4.5; py = y - h - 20 * s - (i // 5) * 24 * s
        d.ellipse([px - 18 * s, py - 18 * s, px + 18 * s, py + 18 * s], fill=(255, 245, 210), outline=OUT, width=3)
    poly(d, [(x - w / 2, y - h), (x + w / 2, y - h), (x + w * 0.4, y), (x - w * 0.4, y)], (230, 50, 50), 4)
    for k in (-0.2, 0.15):
        d.polygon([(x + k * w, y - h), (x + k * w + w * 0.15, y - h), (x + k * w * 0.8 + w * 0.12, y), (x + k * w * 0.8, y)], fill=(250, 250, 250))

def c_hook(img, t, T, L):
    cine_room(img, t)
    back_row(img, t, faces={2: "o", 5: "o"})
    for i, (x, c) in enumerate(((150, CROWD[3]), (930, CROWD[6]))):
        seated(img, x, BASE + 330, 1.15, c, face="smile")
    seated(img, 540, BASE + 360, 1.35, ME7, face="o" if t < 1.5 else "flat", arms="hold")
    popcorn(img, 650, BASE + 70, 1.1)
    if t > 1.3:
        card(img, 800, 860, 420, 130, "SOLD OUT", (210, 40, 50), 80, a=pop(t, 1.3), ang=8)
    return dict(zoom=1.02 + 0.08 * ease(t / T), fx=540, fy=1000)

def c_rule1(img, t, T, L):
    cine_room(img, t)
    back_row(img, t, s=0.7, y=BASE - 80)
    s0, e0 = L[0]
    talk = t > at(L, 0, 0.35)
    seated(img, 330, BASE + 360, 1.3, ME7, face="flat" if t < at(L, 0, 0.75) else "sad", look=0.4)
    seated(img, 760, BASE + 360, 1.3, EXPL, face="smile", arms="wide" if talk else "down", mouth_open=talk and int(t * 6) % 2 == 0, look=-0.4)
    rule_card(img, 1, t, s0)
    bubbles = [("THAT'S A CAMEO!", 0.35, 850, 760), ("HE WAS IN THE\nOLD ONE!", 0.6, 700, 590), ("AND HIM! AND HER!", 0.85, 820, 430)]
    for txt, f0, bx, by in bubbles:
        if t > at(L, 0, f0):
            lines = txt.split("\n")
            for j, ln in enumerate(lines):
                pass
            card(img, bx, by, 470, 80 + 60 * (len(lines) - 1), txt, (70, 70, 90), 48, a=pop(t, at(L, 0, f0)), ang=3)
    return dict(zoom=1.0 + 0.1 * ease(t / T), fx=600, fy=1000)

def c_rule2(img, t, T, L):
    cine_room(img, t)
    back_row(img, t, s=0.7, y=BASE - 80)
    s0, e0 = L[0]
    tm = at(L, 0, 0.55)
    seated(img, 300, BASE + 360, 1.2, ME7, face="flat", arms="reach" if t > tm + 0.4 else "hold", look=0.5)
    tissues(img, 420 if t > tm + 0.4 else 360, BASE + 10, 1.0)
    cry = t > tm
    seated(img, 760, BASE + 380, 1.6, BIG, face="sad" if cry else "smile", tears=t if cry else 0, mouth_open=cry and int(t * 4) % 2 == 0, look=-0.2)
    rule_card(img, 2, t, s0)
    if t > tm:
        card(img, 760, 520, 560, 120, "NOT FOR YOU.", (60, 120, 200), 70, a=pop(t, tm), ang=-3)
    z = 1.0 if t < tm else 1.0 + 0.1 * ease(clamp((t - tm) / 1.0))
    return dict(zoom=z, fx=540, fy=1000)

def c_rule3(img, t, T, L):
    s1 = L[1][0]
    gasp = at(L, 0, 0.45)
    if t < s1:
        cine_room(img, t)
        faces = {3: "o"} if t > gasp else {}
        back_row(img, t, s=0.8, y=BASE - 20, faces=faces)
        if t > gasp:
            phone(img, 80 + 3 * 132 + 55, BASE - 150, 0.7, glow=0.6 + 0.4 * math.sin(t * 9))
            card(img, 560, 640, 280, 100, "GASP!", (255, 255, 255), 64, a=pop(t, gasp), ang=-8)
        seated(img, 540, BASE + 380, 1.4, ME7, face="o" if t > gasp else "smile", look=0.0)
        rule_card(img, 3, t, L[0][0])
        if t > at(L, 0, 0.7):
            big_text(img, "DON'T TURN AROUND", 1080, 82, (255, 70, 70), a=pop(t, at(L, 0, 0.7)))
        return dict(zoom=1.0 + 0.06 * ease(t / s1), fx=540, fy=1000)
    # she turned: big phone with the spoiler
    sky(img, "cine")
    k = ease(clamp((t - s1) / 0.5))
    character(img, "npc1", 540, BASE + 520, 2.0, colors=CROWD[3], face="o", look=0.0)
    phone(img, 540, lerp(1150, 900, k), lerp(1.4, 3.6, k), glow=1.0, txt="SPOILER:\nTHE END\nIS...")
    if t > at(L, 1, 0.6):
        overlay(img, (180, 0, 0, int(90 * clamp((t - at(L, 1, 0.6)) / 0.3))))
        card(img, 540, 380, 560, 140, "TOO LATE.", (200, 30, 40), 90, a=pop(t, at(L, 1, 0.6)), ang=-4)
    return dict(zoom=1.0, shake=6 if t > at(L, 1, 0.6) else 0)

def c_rule4(img, t, T, L):
    cine_room(img, t)
    back_row(img, t, s=0.7, y=BASE - 80)
    s0, e0 = L[0]
    t2 = at(L, 0, 0.55)
    fill = 1.0 if t < t2 else max(0.0, 1.0 - (t - t2) / 1.4)
    seated(img, 200, BASE + 380, 1.15, FR1, face="smile", arms="reach" if t > t2 else "down", look=0.6)
    seated(img, 880, BASE + 380, 1.15, FR2, face="smile", arms="reach" if t > t2 else "down", look=-0.6)
    seated(img, 540, BASE + 400, 1.3, ME7, face="smile" if fill > 0.5 else ("flat" if fill > 0 else "sad"), arms="hold")
    bucket(img, 440, BASE + 120, 1.15, fill)
    bucket(img, 640, BASE + 120, 1.15, fill)
    rule_card(img, 4, t, s0)
    if t > t2:
        card(img, 200, 760, 340, 90, "JUST ONE!", (200, 60, 140), 52, a=pop(t, t2), ang=-5)
        if t > t2 + 0.5:
            card(img, 880, 680, 340, 90, "JUST ONE!", (60, 150, 190), 52, a=pop(t, t2 + 0.5), ang=5)
    if fill == 0:
        big_text(img, "0 LEFT", 1000, 110, (255, 220, 60))
    return dict(zoom=1.04 + 0.06 * ease(t / T), fx=540, fy=1050)

def c_rule5(img, t, T, L):
    s0, e0 = L[0]
    tf = s0 + 4.2
    k = clamp((t - tf) / 0.4) if t > tf else 0.0
    cine_room(img, t, mode="flash" if t > tf else "credits", k=k)
    # people leaving (walk right), seats emptying
    leave = clamp((t - s0 - 0.8) / 2.5)
    gone = int(leave * 8)
    back_row(img, t, s=0.75, y=BASE - 40, skip=tuple(range(0, gone)) if t < tf else tuple(range(0, 8)), faces={})
    if t < tf:
        for i in range(gone):
            x = lerp(80 + i * 132, W + 150, clamp((leave * 8 - i) / 3))
            character(img, "npc1", x, BASE + 120, 0.8, colors=CROWD[i], walk=t * 8 + i, arms="walk", look=0.6)
    cheer = t > tf
    seated(img, 300, BASE + 380, 1.15, FR1, face="o" if cheer else "flat", arms="up" if cheer else "down")
    seated(img, 540, BASE + 400, 1.3, ME7, face="smile" if cheer else "flat", arms="up" if cheer else "down")
    seated(img, 780, BASE + 380, 1.15, FR2, face="o" if cheer else "flat", arms="up" if cheer else "down")
    rule_card(img, 5, t, s0)
    if at(L, 0, 0.35) < t < tf:
        card(img, 760, 330, 420, 110, "STAY.", (60, 120, 200), 80, a=pop(t, at(L, 0, 0.35)), ang=4)
    if cheer:
        sparkle(img, 540, 500, t, 18, (255, 240, 150), seed=4, r=380)
        big_text(img, "JUST IN CASE", 1040, 96, (255, 225, 70), a=k)
    return dict(zoom=1.02 + 0.06 * ease(t / T), fx=540, fy=1000, shake=4 if 0 < k < 1 else 0)

def lobby(img, t):
    sky(img, "cine")
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, W, BASE], fill=(40, 22, 50))
    for x in range(0, W, 180):
        d.rectangle([x, 0, x + 12, BASE], fill=(60, 35, 70))
    ground(img, BASE, (90, 30, 45))
    # sign: generic "NEXT SHOWING"
    block(d, 240, 520, 840, 690, (20, 20, 30), 6)
    f = font(70); txt = "NEXT SHOWING"
    on = int(t * 4) % 2 == 0
    d.text((540 - d.textlength(txt, font=f) / 2, 555), txt, font=f, fill=(255, 210, 80) if on else (200, 150, 60))
    # rope line
    for x in range(120, 1000, 220):
        d.rectangle([x - 8, BASE - 10, x + 8, BASE + 120], fill=(210, 180, 80), outline=OUT, width=3)
    for x in range(120, 800, 220):
        d.arc([x, BASE - 20, x + 220, BASE + 60], 0, 180, fill=(200, 30, 40), width=10)

def c_rule6(img, t, T, L):
    lobby(img, t)
    s1 = L[1][0]
    q = [(130, CROWD[0]), (290, CROWD[4]), (450, CROWD[1]), (610, CROWD[7]), (770, GIRL6)]
    for i, (x, c) in enumerate(q):
        character(img, "npc1", x, BASE + 80 + (i % 2) * 20, 0.95 if c is not GIRL6 else 0.8, colors=c,
                  face="o" if (c is GIRL6 and t > s1) else "smile", look=-0.6)
    k = clamp((t - L[0][0]) / max(0.1, s1 - L[0][0]))
    mx = lerp(1150, 400, ease(k)) if t < s1 else 400
    character(img, "npc1", mx, BASE + 380, 1.35, colors=ME7, walk=t * 7 if t < s1 else None, arms="walk" if t < s1 else "down",
              face="flat", look=-0.6)
    if t > at(L, 0, 0.55):
        mouth_tape(img, mx, BASE + 380, 1.35)
    rule_card(img, 6, t, L[0][0])
    if t > s1:
        d = ImageDraw.Draw(img)
        d.polygon([(770, BASE - 230), (740, BASE - 300), (800, BASE - 300)], fill=(255, 220, 60), outline=OUT)
        card(img, 770, BASE - 380, 380, 100, "HASN'T SEEN IT", (60, 150, 80), 48, a=pop(t, s1 + 0.3), ang=-4)
    z = 1.0 if t < s1 else 1.0 + 0.25 * ease(clamp((t - s1) / 1.0))
    return dict(zoom=z, fx=lerp(540, 770, clamp((t - s1) / 0.8)) if t > s1 else 540, fy=BASE - 150 if t > s1 else 1000)

GIRL6 = dict(shirt=(250, 200, 80), pants=(80, 70, 140), hair=(120, 70, 40), hairstyle="pigtails")

# ============================================================ P2-C  IMMUNE PART 2
HOOD = dict(shirt=(110, 110, 120), pants=(40, 45, 60), hair=(30, 25, 20), hairstyle="short")
MIA = dict(shirt=(250, 160, 190), pants=(90, 80, 150), hair=(200, 160, 80), hairstyle="pigtails")

def pine(img, x, base, s=1.0, col=(40, 70, 60), snowy=True):
    d = ImageDraw.Draw(img)
    d.rectangle([x - 14 * s, base - 60 * s, x + 14 * s, base], fill=(70, 50, 40), outline=OUT, width=3)
    for i in range(3):
        w = (150 - i * 38) * s; y0 = base - 60 * s - i * 85 * s
        d.polygon([(x - w, y0), (x + w, y0), (x, y0 - 150 * s)], fill=shade(col, 1 - i * 0.08), outline=OUT)
        if snowy:
            d.polygon([(x - w * 0.35, y0 - 100 * s), (x + w * 0.35, y0 - 100 * s), (x, y0 - 150 * s)], fill=(240, 244, 250))

def snowfield(img, base=BASE, col=(225, 230, 238)):
    d = ImageDraw.Draw(img)
    d.rectangle([0, base, W, H], fill=col)
    for x in range(-60, W + 100, 150):
        d.ellipse([x, base - 25, x + 190, base + 35], fill=shade(col, 1.04))

def grey_town(img, t, x0=-40, base=BASE - 140, s=0.6):
    d = ImageDraw.Draw(img)
    for i in range(6):
        x = x0 + i * 190 * s * 1.6
        h = (200 + (i * 73) % 160) * s * 1.4
        block(d, x, base - h, x + 150 * s * 1.6, base, (90, 95, 110), 3)
        for wy in range(int(base - h + 30), int(base - 30), 60):
            on = (i + wy // 60 + int(t * 1.5)) % 4 == 0
            d.rectangle([x + 30, wy, x + 60, wy + 30], fill=(255, 210, 120) if on else (50, 55, 70))

def radio(img, x, y, s=1.0, talk=0.0, t=0.0):
    d = ImageDraw.Draw(img)
    d.line([x + 60 * s, y - 80 * s, x + 130 * s, y - 220 * s], fill=(60, 60, 60), width=int(8 * s))
    block(d, x - 120 * s, y - 90 * s, x + 120 * s, y + 70 * s, (110, 80, 50), 5)
    d.ellipse([x - 100 * s, y - 70 * s, x - 10 * s, y + 20 * s], fill=(50, 40, 35), outline=OUT, width=3)
    for i in range(4):
        d.line([x - 95 * s, y - 55 * s + i * 22 * s, x - 15 * s, y - 55 * s + i * 22 * s], fill=(90, 75, 60), width=int(4 * s))
    d.rectangle([x + 10 * s, y - 60 * s, x + 100 * s, y - 20 * s], fill=(230, 200, 110), outline=OUT, width=3)
    d.ellipse([x + 30 * s, y + 5 * s, x + 70 * s, y + 45 * s], fill=(70, 70, 70), outline=OUT, width=3)
    if talk > 0:
        for i in range(3):
            r = (60 + ((t * 2 + i / 3) % 1) * 160) * s
            a = int(220 * (1 - ((t * 2 + i / 3) % 1)) * talk)
            g = Image.new("RGBA", img.size, (0, 0, 0, 0))
            ImageDraw.Draw(g).arc([x - r, y - r - 20 * s, x + r, y + r - 20 * s], 200, 340, fill=(180, 230, 255, a), width=int(7 * s))
            img.alpha_composite(g)

def campfire(img, x, y, t, s=1.0):
    g = Image.new("RGBA", img.size, (0, 0, 0, 0))
    r = (380 + 25 * math.sin(t * 8)) * s
    ImageDraw.Draw(g).ellipse([x - r, y - r, x + r, y + r * 0.7], fill=(255, 150, 60, 80))
    img.alpha_composite(g.filter(ImageFilter.GaussianBlur(50)))
    d = ImageDraw.Draw(img)
    for a in (-20, 20):
        d.line([x - 90 * s, y + (10 if a > 0 else -10) * s, x + 90 * s, y - (10 if a > 0 else -10) * s], fill=(90, 60, 40), width=int(24 * s))
    for i in range(5):
        fx = x + (i - 2) * 26 * s; fh = (90 + 40 * math.sin(t * 9 + i * 1.7)) * s
        d.polygon([(fx - 26 * s, y - 5 * s), (fx + 26 * s, y - 5 * s), (fx + 5 * math.sin(t * 7 + i) * s, y - fh)],
                  fill=(255, 140 + i * 15, 40))

def dam(img, x, y, s=1.0, light=True, t=0.0):
    d = ImageDraw.Draw(img)
    poly(d, [(x - 300 * s, y), (x + 300 * s, y), (x + 240 * s, y - 220 * s), (x - 240 * s, y - 220 * s)], (70, 75, 90), 4)
    for i in range(5):
        xx = x - 200 * s + i * 100 * s
        d.rectangle([xx - 14 * s, y - 210 * s, xx + 14 * s, y - 10 * s], fill=(55, 60, 72))
    if light and int(t * 2) % 2 == 0:
        g = Image.new("RGBA", img.size, (0, 0, 0, 0))
        ImageDraw.Draw(g).ellipse([x - 60 * s, y - 300 * s, x + 60 * s, y - 180 * s], fill=(255, 230, 140, 160))
        img.alpha_composite(g.filter(ImageFilter.GaussianBlur(12)))

def i_hook(img, t, T, L):
    sky(img, "grey")
    grey_town(img, t, base=BASE - 60, s=0.75)
    snowfield(img, BASE - 60)
    s1 = L[1][0]
    horde(img, t, 9, seed=71, speed=55, y0=BASE - 10, y1=BASE + 130, s0=0.6, s1=0.85)
    character(img, "npc1", 380, BASE + 230, 1.25, colors=HOOD, face="flat", look=0.4)
    character(img, "npc1", 700, BASE + 230, 1.05, colors=MIA, face="flat" if t < s1 else "smile", look=-0.4, arms="wave" if t > s1 else "down")
    particles(img, t, "snow", 90)
    if t > s1:
        card(img, 700, BASE - 330, 260, 110, "MIA", (230, 110, 150), 84, a=pop(t, s1), ang=-5)
    z = 1.0 + 0.05 * ease(t / s1) if t < s1 else 1.05 + 0.2 * ease(clamp((t - s1) / 0.8))
    return dict(zoom=z, fx=540 if t < s1 else 700, fy=1050)

def i_walk(img, t, T, L):
    s1 = L[1][0]
    if t < s1:
        sky(img, "grey")
        grey_town(img, t, x0=560, base=BASE - 250, s=0.4)
        snowfield(img, BASE - 250)
        d = ImageDraw.Draw(img)
        # little survivors near the town, far away
        for i in range(4):
            character(img, "npc1", 720 + i * 70, BASE - 240, 0.3, colors=zcolors(random.Random(i + 20)), face="smile")
        # distance arrow
        d.line([260, BASE - 120, 680, BASE - 120], fill=(200, 40, 40), width=8)
        d.polygon([(680, BASE - 140), (720, BASE - 120), (680, BASE - 100)], fill=(200, 40, 40))
        d.polygon([(260, BASE - 140), (220, BASE - 120), (260, BASE - 100)], fill=(200, 40, 40))
        character(img, "npc1", 200, BASE + 200, 1.15, colors=HOOD, face="sad", look=0.5)
        character(img, "npc1", 390, BASE + 200, 1.0, colors=MIA, face="sad", look=0.5)
        if t > at(L, 0, 0.45):
            card(img, 470, BASE - 330, 560, 110, "STAY AWAY", (90, 110, 140), 72, a=pop(t, at(L, 0, 0.45)), ang=-3)
        particles(img, t, "snow", 70)
        return dict(zoom=1.0 + 0.05 * ease(t / s1), fx=540, fy=1000)
    tt = t - s1
    sky(img, "grey")
    d = ImageDraw.Draw(img)
    snowfield(img, BASE - 120)
    off = (tt * 140) % 400
    for i in range(5):
        pine(img, (i * 400 - off) % (W + 400) - 200, BASE - 120, 0.9)
    # sign post
    sx = 900 - tt * 140
    d.rectangle([sx - 10, BASE - 340, sx + 10, BASE - 60], fill=(110, 80, 50), outline=OUT, width=3)
    poly(d, [(sx - 10, BASE - 340), (sx + 170, BASE - 340), (sx + 210, BASE - 290), (sx + 170, BASE - 240), (sx - 10, BASE - 240)], (230, 220, 190), 4)
    d.text((sx + 10, BASE - 330), "NORTH", font=font(52), fill=(40, 30, 30))
    # footprints
    for i in range(10):
        fx = 300 - i * 70 - (tt * 140) % 70
        d.ellipse([fx, BASE + 380 + (i % 2) * 30, fx + 30, BASE + 400 + (i % 2) * 30], fill=(195, 200, 212))
    character(img, "npc1", 430, BASE + 220, 1.1, colors=HOOD, walk=tt * 7, arms="walk", face="flat", look=0.6)
    character(img, "npc1", 620, BASE + 240, 0.95, colors=MIA, walk=tt * 7 + 1.5, arms="walk", face="flat", look=0.6)
    particles(img, t, "snow", 110)
    if t > at(L, 1, 0.55):
        card(img, 540, 420, 620, 110, "NOBODY LIVES HERE", (60, 70, 90), 62, a=pop(t, at(L, 1, 0.55)), ang=3)
    return dict(zoom=1.04, fx=540, fy=1050)

def night_camp(img, t):
    sky(img, "coldnight")
    d = ImageDraw.Draw(img)
    rnd = random.Random(5)
    for i in range(50):
        x, y = rnd.uniform(0, W), rnd.uniform(0, 700)
        r = rnd.uniform(1.5, 3.5) * (0.7 + 0.3 * math.sin(t * 3 + i))
        d.ellipse([x - r, y - r, x + r, y + r], fill=(220, 225, 255))
    for i, x in enumerate((-40, 180, 900, 1100)):
        pine(img, x, BASE - 60, 1.2, col=(20, 40, 40))
    snowfield(img, BASE - 60, col=(120, 125, 150))

def i_radio(img, t, T, L):
    night_camp(img, t)
    campfire(img, 540, BASE + 160, t)
    s1 = L[1][0]
    digital(img, "DAY 10", 540, 330, 150, (170, 220, 255))
    character(img, "npc1", 260, BASE + 300, 1.15, colors=HOOD, face="o" if t > s1 else "flat", look=0.5)
    character(img, "npc1", 820, BASE + 300, 1.0, colors=MIA, face="o" if t > s1 else "smile", look=-0.5, arms="hold")
    radio(img, 810, BASE - 20, 0.75, talk=1.0 if t > s1 else 0.0, t=t)
    particles(img, t, "snow", 50)
    if t > s1:
        card(img, 540, 620, 820, 110, "CARRIERS, COME TO THE DAM.", (40, 70, 120), 50, a=pop(t, s1), ang=-2)
    if t > at(L, 1, 0.6):
        card(img, 540, 770, 560, 110, "WE HAVE A CURE.", (40, 140, 90), 62, a=pop(t, at(L, 1, 0.6)), ang=2)
    return dict(zoom=1.0 + 0.08 * ease(t / T), fx=700 if t > s1 else 540, fy=1000)

def i_smile(img, t, T, L):
    night_camp(img, t)
    campfire(img, 360, BASE + 320, t, 1.2)
    character(img, "npc1", 600, BASE + 520, 2.1, colors=MIA, face="smile", look=-0.3)
    sparkle(img, 600, 650, t, 12, (255, 220, 150), seed=9, r=320)
    particles(img, t, "snow", 40)
    return dict(zoom=1.0 + 0.1 * ease(t / T), fx=600, fy=900)

def i_doubt(img, t, T, L):
    s1 = L[1][0]
    night_camp(img, t)
    overlay(img, (0, 0, 20, 90))
    dam(img, 540, 760, 0.9, t=t)
    radio(img, 540, BASE + 220, 1.6, talk=0.7, t=t)
    d = ImageDraw.Draw(img)
    # waveform: steady "reading" voice, then a small cough spike
    pts = []
    for i in range(90):
        x = 120 + i * 9.5
        a = 30 * math.sin(i * 0.9 + t * 14) * (0.6 + 0.4 * math.sin(i * 0.21))
        if t > at(L, 1, 0.6) and 52 < i < 62:
            a += 70 * math.sin(i * 2.3 + t * 30)
        pts.append((x, 1000 + a))
    d.line(pts, fill=(255, 90, 90) if t > at(L, 1, 0.6) else (150, 220, 255), width=6)
    if t < s1 and t > at(L, 0, 0.5):
        card(img, 540, 380, 520, 110, "...READING?", (60, 60, 80), 70, a=pop(t, at(L, 0, 0.5)), ang=-3)
    if t > at(L, 1, 0.6):
        card(img, 740, 880, 300, 90, "*cough*", (150, 30, 40), 56, a=pop(t, at(L, 1, 0.6)), ang=6)
    z = 1.0 + 0.15 * ease(t / T)
    return dict(zoom=z, fx=540, fy=1000)

SCENE_FN6 = {
    "d7": dict(hook=c_hook, rule1=c_rule1, rule2=c_rule2, rule3=c_rule3, rule4=c_rule4, rule5=c_rule5, rule6=c_rule6),
    "p2c": dict(hook=i_hook, walk=i_walk, radio=i_radio, smile=i_smile, doubt=i_doubt),
}

from scenes7 import SCENE_FN7
SCENE_FN6.update(SCENE_FN7)
