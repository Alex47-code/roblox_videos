# Scenes for D3 (Doomsday in 60 seconds, cinema red/gold) and D1 (Spoil It, You Vanish, school day -> night street).
# Only original blocky characters, generic backgrounds and text cards. No film imagery, logos or costumes.
import math, random
from PIL import Image, ImageDraw, ImageFilter
from gfx import *
from zscenes import BASE, SKIES, sky, big_text, overlay, digital, stars, moon, fog, classroom, crowd
from scenes2 import card, popcorn, portal, villain, NAR

SKIES.update({
    "gold": ((40, 8, 12), (150, 40, 30)),
    "sand": ((240, 150, 70), (255, 215, 140)),
    "dayblue": ((90, 170, 245), (200, 230, 255)),
})

def frac(t, L, i=0):
    s, e = L[i]
    return clamp((t - s) / max(0.01, e - s))

def pop(t, t0, dur=0.25):
    return ease(clamp((t - t0) / dur))

def sparkle(img, x, y, t, n=14, col=(255, 240, 150), seed=1, r=160):
    d = ImageDraw.Draw(img)
    rnd = random.Random(seed)
    for i in range(n):
        a = rnd.uniform(0, 6.28); rr = rnd.uniform(0.3, 1.0) * r
        k = (t * 1.5 + rnd.random()) % 1.0
        px, py = x + math.cos(a) * rr * (0.5 + k), y + math.sin(a) * rr * (0.5 + k) - k * 60
        s = 10 * (1 - k) + 3
        d.polygon([(px, py - s * 2), (px + s * 0.6, py), (px, py + s * 2), (px - s * 0.6, py)], fill=col)
        d.polygon([(px - s * 2, py), (px, py + s * 0.6), (px + s * 2, py), (px, py - s * 0.6)], fill=col)

def cinema_bg(img, t, screen=(150, 20, 30)):
    sky(img, "gold")
    d = ImageDraw.Draw(img)
    for x in range(0, W, 70):  # curtains
        d.rectangle([x, 0, x + 70, 300], fill=(120 + (x // 70 % 2) * 25, 15, 25))
    g = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ImageDraw.Draw(g).rectangle([70, 330, 1010, 940], fill=screen + (110 + int(40 * math.sin(t * 6)),))
    img.alpha_composite(g.filter(ImageFilter.GaussianBlur(35)))
    d.rectangle([100, 360, 980, 910], fill=screen, outline=OUT, width=6)
    return d

def seats(img, y0=1120, col=(110, 25, 40)):
    d = ImageDraw.Draw(img)
    for row in range(3):
        for i in range(8):
            sx = i * 150 - 40 + (row % 2) * 70
            block(d, sx, y0 + row * 150, sx + 125, y0 + 105 + row * 150, shade(col, 1 - row * 0.1))

# ============================================================ D3  DOOMSDAY IN 60 SECONDS
def e_hook(img, t, T, L):
    d = cinema_bg(img, t)
    sec = max(0, 60 - int(t * 4))
    digital(img, f"0:{sec:02d}", 540, 640, 260, (255, 215, 60))
    if t > L[0][0] + 1.4:
        card(img, 540, 840, 620, 130, "NO SPOILERS", (40, 150, 70), 80, a=pop(t, L[0][0] + 1.4), ang=-5)
    seats(img)
    character(img, "npc1", 540, BASE + 330, 1.4, colors=NAR, face="smile", arms="hold")
    popcorn(img, 650, BASE + 80, 1.0)
    return dict(zoom=1.04 + 0.05 * ease(t / T), fx=540, fy=900)

def calendar(img, x, y, a=1.0):
    d = ImageDraw.Draw(img)
    block(d, x - 190, y - 200, x + 190, y + 200, (245, 245, 240), 6)
    d.rectangle([x - 190, y - 200, x + 190, y - 90], fill=(210, 40, 50), outline=OUT, width=6)
    f = font(80); tw = d.textlength("DEC", font=f)
    d.text((x - tw / 2, y - 195), "DEC", font=f, fill=(255, 255, 255))
    f = font(190); tw = d.textlength("18", font=f)
    d.text((x - tw / 2, y - 100), "18", font=f, fill=(30, 30, 40))

def megaphone(d, x, y, s=1.0):
    poly(d, [(x, y - 18 * s), (x + 70 * s, y - 40 * s), (x + 70 * s, y + 40 * s), (x, y + 18 * s)], (250, 250, 250), 4)

def e_release(img, t, T, L):
    d = cinema_bg(img, t, screen=(30, 30, 50))
    k = frac(t, L)
    if k < 0.42:
        kk = pop(t, L[0][0], 0.35)
        calendar(img, 540, lerp(-300, 630, kk))
        sparkle(img, 540, 630, t, 10, seed=3, r=260)
    else:
        card(img, 540, 450, 820, 130, "THE RUSSO BROTHERS", (200, 150, 30), 68, a=pop(t, L[0][0] + 0.42 * (L[0][1] - L[0][0])))
        dd = ImageDraw.Draw(img)
        for i, (x, c) in enumerate(((380, (70, 110, 200)), (700, (60, 150, 110)))):
            character(img, "npc1", x, 960, 1.0, colors=dict(shirt=c, pants=(40, 40, 60), hair=(40, 30, 25), hairstyle="short"), arms="hold", face="smile")
            megaphone(dd, x + 40, 800, 0.9)
        if k > 0.7:
            card(img, 300, 1030, 400, 100, "INFINITY WAR", (90, 60, 140), 50, a=pop(t, L[0][0] + 0.7 * (L[0][1] - L[0][0])), ang=4)
            card(img, 780, 1030, 360, 100, "ENDGAME", (90, 60, 140), 50, a=pop(t, L[0][0] + 0.78 * (L[0][1] - L[0][0])), ang=-4)
    seats(img, 1180)
    return dict(zoom=1.0 + 0.06 * ease(t / T), fx=540, fy=800)

def e_doom(img, t, T, L):
    k = frac(t, L)
    s, e = L[0]
    if k < 0.34:
        cinema_bg(img, t, screen=(30, 30, 50))
        card(img, 540, 560, 760, 170, "HE'S BACK!", (200, 150, 30), 110, a=pop(t, s))
        sparkle(img, 540, 560, t, 18, seed=5, r=380)
        seats(img)
        character(img, "npc1", 540, BASE + 330, 1.4, colors=NAR, face="o", arms="up")
    elif k < 0.6:
        sky(img, "black")
        card(img, 540, 620, 760, 170, "AS A HERO?", (60, 90, 160), 100)
        kk = clamp((t - s - 0.4 * (e - s)) / 0.2)
        if kk > 0:
            d = ImageDraw.Draw(img); r = 260 * (2 - kk)
            d.line([540 - r, 620 - r * 0.5, 540 + r, 620 + r * 0.5], fill=(255, 40, 40), width=36)
            d.line([540 - r, 620 + r * 0.5, 540 + r, 620 - r * 0.5], fill=(255, 40, 40), width=36)
    else:
        sky(img, "doom"); stars(img, t, seed=4)
        ground(img, BASE, (40, 25, 35))
        if t - s - 0.6 * (e - s) < 0.2:
            overlay(img, (255, 255, 255, 160))
        villain(img, 540, BASE + 200, 2.2, glow=0.8 + 0.2 * math.sin(t * 7))
        card(img, 540, 300, 640, 140, "THE VILLAIN", (170, 30, 40), 88, a=pop(t, s + 0.62 * (e - s)), ang=-4)
    return dict(zoom=1.0 + 0.08 * ease(t / T), fx=540, fy=850, shake=8 if 0.6 < k < 0.66 else 0)

TEAMS = [("AVENGERS", (50, 90, 180)), ("FANTASTIC\nFOUR", (40, 130, 190)), ("THUNDER-\nBOLTS", (60, 60, 70)), ("X-MEN", (200, 120, 30))]

def e_crossover(img, t, T, L):
    sky(img, "purple"); stars(img, t, seed=6, n=90)
    ground(img, BASE, (60, 40, 80))
    s, e = L[0]
    for i, (name, col) in enumerate(TEAMS):
        t0 = s + (e - s) * (0.12 + 0.2 * i)
        if t > t0:
            kk = pop(t, t0, 0.3)
            x = 290 + (i % 2) * 500; y = 430 + (i // 2) * 330
            card(img, x, lerp(-200, y, kk), 440, 230, name, col, 62, ang=(-4 if i % 2 else 4))
    rnd = random.Random(7)
    n = int(clamp((t - s) / (e - s)) * 12) + 2
    for j in range(n):
        x = 80 + (j * 83) % 920
        c = TEAMS[j % 4][1]
        character(img, "npc1", x, BASE + 200 + (j % 3) * 60, 0.8, colors=dict(shirt=c, pants=(40, 40, 60), hair=(rnd.randint(20, 200),) * 3, hairstyle="short"),
                  arms="up" if j % 2 else "wave", face="smile", walk=t * 5 + j)
    return dict(zoom=1.0 + 0.05 * ease(t / T), fx=540, fy=900)

def e_part(img, t, T, L):
    sky(img, "night"); stars(img, t, seed=7, n=100)
    s, e = L[0]
    k = frac(t, L)
    d = ImageDraw.Draw(img)
    card(img, 300, 560, 400, 200, "PART 1", (200, 150, 30), 100, a=pop(t, s))
    if k > 0.3:
        kk = pop(t, s + 0.3 * (e - s), 0.4)
        x1 = lerp(520, 640, kk)
        d.line([510, 560, x1, 560], fill=(255, 255, 255), width=18)
        d.polygon([(x1, 520), (x1 + 50, 560), (x1, 600)], fill=(255, 255, 255))
        portal(img, 850, 580, (120, 200, 255), t, 140)
    if k > 0.5:
        card(img, 540, 900, 760, 130, "SECRET WARS", (60, 60, 160), 84, a=pop(t, s + 0.5 * (e - s)))
    if k > 0.75:
        card(img, 540, 1080, 520, 110, "DEC 2027", (170, 30, 40), 72, a=pop(t, s + 0.75 * (e - s)), ang=-3)
    return dict(zoom=1.0 + 0.06 * ease(t / T), fx=540, fy=800)

def thumb(img, x, y, up=True, s=1.0, col=(60, 180, 80)):
    d = ImageDraw.Draw(img)
    sg = -1 if up else 1
    block(d, x - 70 * s, y - 50 * s, x + 70 * s, y + 60 * s, col, 5)
    if up:
        block(d, x - 60 * s, y - 150 * s, x - 10 * s, y - 50 * s, col, 5)
    else:
        block(d, x - 60 * s, y + 60 * s, x - 10 * s, y + 160 * s, col, 5)

def splat(img, x, y, r, a=1.0):
    d = ImageDraw.Draw(img)
    rnd = random.Random(4)
    for i in range(9):
        aa = i * 0.7; rr = r * rnd.uniform(0.35, 0.6)
        cx, cy = x + math.cos(aa) * r * 0.55, y + math.sin(aa) * r * 0.45
        d.ellipse([cx - rr, cy - rr, cx + rr, cy + rr], fill=(110, 150, 50))
    d.ellipse([x - r * 0.6, y - r * 0.5, x + r * 0.6, y + r * 0.5], fill=(130, 170, 60), outline=OUT, width=5)

def e_critics(img, t, T, L):
    s, e = L[0]
    k = frac(t, L)
    if k < 0.4:
        sky(img, "cinema")
        d = ImageDraw.Draw(img)
        ang = math.sin(t * 5) * 8
        d.line([540, 520, 540, 1000], fill=(200, 200, 210), width=16)
        y_l = 560 + ang * 6; y_r = 560 - ang * 6
        d.line([200, y_l, 880, y_r], fill=(200, 200, 210), width=14)
        card(img, 230, y_l - 90, 330, 140, "LOVED IT", (50, 160, 70), 62, ang=-ang)
        card(img, 850, y_r - 90, 330, 140, "HATED IT", (200, 50, 50), 62, ang=-ang)
        big_text(img, "CRITICS: SPLIT", 260, 100, (255, 230, 80))
    else:
        sky(img, "black")
        splat(img, 540, 640, 260)
        kk = pop(t, s + 0.4 * (e - s), 0.2)
        big_text(img, "FIRST \"ROTTEN\"", 240, 100, (255, 255, 255), a=kk)
        big_text(img, "AVENGERS EVER", 940, 100, (255, 120, 120), a=kk)
    return dict(zoom=1.0 + 0.07 * ease(t / T), fx=540, fy=760, shake=6 if 0.4 < k < 0.45 else 0)

def dunes(img, t):
    sky(img, "sand")
    d = ImageDraw.Draw(img)
    g = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ImageDraw.Draw(g).ellipse([700, 120, 960, 380], fill=(255, 250, 220, 200))
    img.alpha_composite(g.filter(ImageFilter.GaussianBlur(25)))
    for layer, (base, amp, col) in enumerate(((900, 60, (225, 150, 80)), (1050, 80, (205, 125, 60)), (1220, 90, (180, 100, 45)))):
        pts = [(x, base + amp * math.sin(x / 210 + layer * 1.7 + t * 0.2)) for x in range(-20, W + 40, 20)]
        d.polygon(pts + [(W + 40, H), (-20, H)], fill=col)

def e_dune(img, t, T, L):
    s, e = L[0]
    k = frac(t, L)
    dunes(img, t)
    if k < 0.62:
        card(img, 290, 560, 420, 260, "AVENGERS:\nDOOMSDAY", (170, 30, 40), 58, a=pop(t, s))
        card(img, 790, 560, 420, 260, "DUNE:\nPART THREE", (170, 110, 40), 58, a=pop(t, s + 0.25 * (e - s)))
        if k > 0.35:
            card(img, 540, 860, 640, 120, "SAME WEEKEND", (40, 40, 50), 70, a=pop(t, s + 0.35 * (e - s)), ang=-3)
    else:
        kk = pop(t, s + 0.62 * (e - s), 0.3)
        f = int(170 * (1.5 - 0.5 * kk))
        big_text(img, "DUNESDAY", 560, f, (255, 230, 80))
        sparkle(img, 540, 660, t, 20, seed=8, r=420)
    for j in range(4):
        character(img, "npc1", 160 + j * 250, BASE + 330, 0.9, colors=dict(shirt=[(200, 60, 60), (230, 160, 60), (60, 120, 200), (90, 160, 90)][j],
                  pants=(50, 40, 40), hair=(40, 30, 25), hairstyle="short"), arms="hold", face="smile", walk=t * 4 + j)
    return dict(zoom=1.0 + 0.06 * ease(t / T), fx=540, fy=850)

# ============================================================ D1  SPOIL IT, YOU VANISH
LEO = dict(shirt=(235, 125, 40), pants=(50, 50, 80), hair=(90, 55, 30), hairstyle="short")
MAX = dict(shirt=(110, 190, 90), pants=(60, 60, 90), hair=(230, 200, 110), hairstyle="short")
ME = dict(shirt=(70, 120, 210), pants=(45, 45, 70), hair=(40, 30, 30), hairstyle="short")
KIDS = [dict(shirt=(200, 80, 150), pants=(60, 60, 90), hair=(30, 25, 25), hairstyle="long"),
        dict(shirt=(80, 170, 200), pants=(50, 50, 70), hair=(150, 100, 50), hairstyle="pigtails"),
        dict(shirt=(230, 210, 80), pants=(60, 70, 110), hair=(60, 40, 30), hairstyle="short"),
        dict(shirt=(150, 90, 200), pants=(50, 50, 60), hair=(200, 170, 90), hairstyle="bun")]

def mouth_tape(img, x, y, s):
    u = 12.5 * s
    hy = y - 24.4 * u
    my = hy + 5.4 * u
    lay = Image.new("RGBA", (int(10 * u), int(4 * u)), (0, 0, 0, 0))
    ImageDraw.Draw(lay).rectangle([0, int(1.2 * u), int(10 * u) - 1, int(2.8 * u)], fill=(200, 200, 205), outline=OUT, width=3)
    for ang in (14, -14):
        r = lay.rotate(ang, expand=True, resample=Image.BICUBIC)
        img.alpha_composite(r, (int(x - r.size[0] / 2), int(my - r.size[1] / 2)))

def town_sign(img, x, y, a=1.0):
    d = ImageDraw.Draw(img)
    d.rectangle([x - 12, y, x + 12, BASE + 60], fill=(110, 80, 50), outline=OUT, width=4)
    block(d, x - 330, y - 230, x + 330, y + 30, (245, 235, 200), 6)
    d.rectangle([x - 330, y - 230, x + 330, y - 150], fill=(200, 40, 40), outline=OUT, width=6)
    for i, (ln, sz, col) in enumerate((("TOWN RULE", 62, (255, 255, 255)), ("SPOIL IT =", 58, (40, 30, 30)), ("VANISH AT 12:00", 58, (200, 30, 30)))):
        f = font(sz); tw = d.textlength(ln, font=f)
        d.text((x - tw / 2, y - 228 + i * 80), ln, font=f, fill=col)

def town(img, t, night=False):
    sky(img, "night" if night else "dayblue")
    if night:
        stars(img, t, seed=11)
    d = ImageDraw.Draw(img)
    for i, (x, wc, rc) in enumerate(((-40, (200, 170, 140), (150, 60, 50)), (330, (170, 190, 210), (70, 80, 120)), (700, (220, 200, 150), (120, 70, 50)))):
        house(img, x, BASE - 20, 300, 300, shade(wc, 0.5) if night else wc, shade(rc, 0.6) if night else rc, lit=night, night=night)
    ground(img, BASE - 20, (70, 70, 80) if night else (120, 170, 90))
    d.rectangle([0, BASE + 60, W, BASE + 220], fill=(50, 50, 60) if night else (110, 110, 120))

def f_hook(img, t, T, L):
    town(img, t)
    town_sign(img, 540, 900)
    s0, e0 = L[0]
    tv = s0 + 0.62 * (e0 - s0)
    if t < tv + 0.6:
        a = 1.0 if t < tv else 1 - clamp((t - tv) / 0.6)
        character(img, "npc1", 260, BASE + 330, 1.1, colors=KIDS[2], face="smile", mouth_open=int(t * 6) % 2 == 0 and t < tv, alpha=max(0.01, a))
        if t < tv:
            bubble(img, 330, 1060, "DOOM IS...", 50)
        else:
            sparkle(img, 260, BASE + 170, t, 18, (190, 230, 255), seed=2, r=150)
    else:
        sparkle(img, 260, BASE + 170, t, 6, (190, 230, 255), seed=2, r=150)
    sh = t > L[1][0]
    character(img, "npc1", 800, BASE + 330, 1.1, colors=ME, face="o" if not sh else "flat", arms="wide" if sh else "down", look=-0.6)
    if sh:
        d = ImageDraw.Draw(img)
        for i, (qx, qy) in enumerate(((720, 820), (880, 780), (800, 700))):
            if t > L[1][0] + i * 0.2:
                d.text((qx, qy), "?", font=font(90), fill=(255, 230, 80), stroke_width=6, stroke_fill=(0, 0, 0))
    return dict(zoom=1.0 + 0.05 * ease(t / T), fx=540, fy=900)

def school(img, board):
    sky(img, "inD")
    classroom(img, night=False, board="")
    d = ImageDraw.Draw(img)
    f = font(84); tw = d.textlength(board, font=f)
    d.text((540 - tw / 2, 460), board, font=f, fill=(235, 235, 225))

def f_leo(img, t, T, L):
    school(img, "NO SPOILERS!")
    second = t > L[1][0]
    for i, x in enumerate((140, 940)):
        character(img, "npc1", x, BASE + 280, 0.95, colors=KIDS[i], face="o" if second else "smile", look=0.6 if i == 0 else -0.6)
    character(img, "npc1", 540, BASE + 330, 1.35, colors=LEO, face="flat", arms="down")
    if second:
        mouth_tape(img, 540, BASE + 330, 1.35)
        k = pop(t, L[1][0] + 0.8)
        big_text(img, "TAPED SHUT", 240, 96, (255, 230, 80), a=k)
    else:
        card(img, 540, 260, 560, 120, "OPENING NIGHT", (170, 30, 40), 66, ang=-3)
    z = 1.0 + (0.3 * ease(clamp((t - L[1][0] - 0.2) / 0.9)) if second else 0.04)
    return dict(zoom=z, fx=540, fy=BASE - 120 if second else 900)

def dog(img, x, y, s=1.0, t=0.0):
    d = ImageDraw.Draw(img)
    c = (190, 140, 80)
    block(d, x - 90 * s, y - 120 * s, x + 70 * s, y - 50 * s, c, 4)
    for lx in (-80, -40, 20, 50):
        block(d, x + lx * s, y - 50 * s, x + (lx + 20) * s, y, shade(c, 0.85), 3)
    block(d, x + 40 * s, y - 190 * s, x + 130 * s, y - 100 * s, c, 4)
    block(d, x + 40 * s, y - 200 * s, x + 65 * s, y - 150 * s, shade(c, 0.6), 3)
    d.rectangle([x + 100 * s, y - 170 * s, x + 112 * s, y - 158 * s], fill=OUT)
    d.rectangle([x + 120 * s, y - 140 * s, x + 136 * s, y - 126 * s], fill=OUT)
    wag = math.sin(t * 14) * 20 * s
    d.line([x - 90 * s, y - 110 * s, x - 130 * s, y - 150 * s + wag], fill=shade(c, 0.85), width=int(14 * s))

def pizza(img, x, y, s=1.0):
    d = ImageDraw.Draw(img)
    poly(d, [(x - 80 * s, y - 60 * s), (x + 80 * s, y - 60 * s), (x, y + 90 * s)], (250, 200, 80), 4)
    d.rectangle([x - 85 * s, y - 75 * s, x + 85 * s, y - 55 * s], fill=(200, 130, 60), outline=OUT, width=3)
    for px, py in ((-30, -30), (25, -25), (0, 20)):
        d.ellipse([x + (px - 14) * s, y + (py - 14) * s, x + (px + 14) * s, y + (py + 14) * s], fill=(200, 50, 40))

def f_bribes(img, t, T, L):
    school(img, "PLEASE TELL US")
    s0, e0 = L[0]
    offers = [(220, 820, "money"), (860, 820, "pizza"), (540, 980, "homework")]
    for i, (x, y, kind) in enumerate(offers):
        t0 = s0 + (e0 - s0) * (0.25 + 0.22 * i)
        if t > t0:
            k = pop(t, t0)
            yy = lerp(y + 200, y, k)
            if kind == "money":
                card(img, x, yy, 280, 160, "$$$", (50, 150, 70), 90, ang=6)
            elif kind == "pizza":
                pizza(img, x, yy, 1.1)
            else:
                card(img, x, yy, 520, 120, "1 YEAR OF HOMEWORK", (60, 90, 170), 50, ang=-3)
    for i, x in enumerate((150, 930)):
        character(img, "npc1", x, BASE + 300, 1.0, colors=KIDS[i + 1], face="smile", arms="reach" if i == 0 else "reach")
    shake_head = math.sin(t * 9) * 0.9
    character(img, "npc1", 540, BASE + 330, 1.25, colors=LEO, face="flat", look=shake_head)
    mouth_tape(img, 540, BASE + 330, 1.25)
    if t > L[1][0]:
        dog(img, 820, BASE + 330, 1.3, t)
        k = pop(t, L[1][1] - 0.9)
        if t > L[1][1] - 0.9:
            big_text(img, "NOPE.", 160, 120, (255, 80, 80), a=k)
    return dict(zoom=1.0 + 0.06 * ease(t / T), fx=540, fy=900)

def cafeteria(img):
    sky(img, "inD")
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, W, BASE], fill=(200, 190, 160))
    for y in range(120, BASE, 120):
        d.line([0, y, W, y], fill=(185, 175, 145), width=4)
    block(d, 330, 250, 750, 360, (60, 100, 150), 5)
    f = font(60); tw = d.textlength("CAFETERIA", font=f)
    d.text((540 - tw / 2, 262), "CAFETERIA", font=f, fill=(255, 255, 255))
    ground(img, BASE, (160, 150, 140))

def table(img, y=BASE + 210):
    d = ImageDraw.Draw(img)
    block(d, 40, y - 40, 1040, y + 30, (200, 120, 70), 5)
    for x in (260, 560, 840):
        d.rectangle([x - 70, y - 60, x + 70, y - 40], fill=(150, 160, 170), outline=OUT, width=3)

def f_trick(img, t, T, L):
    cafeteria(img)
    first = t < L[1][0]
    nod = 0 if first else (8 if 0.3 < (t - L[1][0]) % 1.2 < 0.6 else 0)
    character(img, "npc1", 380, BASE + 300 + nod, 1.3, colors=LEO, face="flat", look=0.5)
    mouth_tape(img, 380, BASE + 300 + nod, 1.3)
    character(img, "npc1", 720, BASE + 300, 1.3, colors=MAX, face="smile", look=-0.8, arms="reach")
    table(img)
    if first:
        if t > L[0][0] + 0.25 * (L[0][1] - L[0][0]):
            bubble(img, 760, 620, "just nod...", 62)
    else:
        d = ImageDraw.Draw(img)
        k = pop(t, L[1][0] + 0.2)
        cx, cy = 380, BASE + 300 - 260
        d.ellipse([cx - 170, cy - 170, cx + 170, cy + 170], outline=(255, 50, 50), width=int(12 * k) + 1)
        big_text(img, "DID HE NOD?!", 380, 100, (255, 230, 80), a=k)
    z = 1.0 + (0.22 * ease(clamp((t - L[1][0]) / 0.7)) if not first else 0.04)
    return dict(zoom=z, fx=380 if not first else 540, fy=BASE - 50 if not first else 900)

def f_silence(img, t, T, L):
    cafeteria(img)
    d = ImageDraw.Draw(img)
    if t < L[1][0]:
        for i in range(6):
            x = 90 + i * 180
            character(img, "npc1", x, BASE + 290 - (i % 2) * 30, 0.95, colors=(KIDS + [LEO, MAX])[i], face="o", look=0.3 if i < 3 else -0.3)
        table(img)
        big_text(img, "SILENCE...", 420, 110, (255, 255, 255), a=pop(t, 0.2))
        if t > L[0][0] + 0.5 * (L[0][1] - L[0][0]):
            big_text(img, "DID THAT COUNT?", 560, 96, (255, 230, 80), a=pop(t, L[0][0] + 0.5 * (L[0][1] - L[0][0])))
    else:
        tt = t - L[1][0]
        hh = (14 + tt * 3) % 24; mm = (tt * 180) % 60
        block(d, 290, 380, 790, 880, (240, 240, 235), 8)
        clock_face(d, 540, 630, 220, int(hh) % 12, int(mm))
        night = clamp(tt / (L[1][1] - L[1][0]))
        overlay(img, (10, 10, 40, int(170 * night)))
        big_text(img, "WAITING FOR MIDNIGHT", 980, 70, (255, 255, 255))
    return dict(zoom=1.0 + 0.05 * ease(t / T), fx=540, fy=800)

def street_view(img, t, leo_alpha=1.0, sign=True, flash=0.0):
    sky(img, "night"); stars(img, t, seed=12)
    moon(img, 860, 230, 50)
    d = ImageDraw.Draw(img)
    for i, x in enumerate((-60, 720)):
        house(img, x, BASE - 20, 420, 380, (80, 80, 110), (60, 40, 60), lit=True, night=True)
    ground(img, BASE - 20, (40, 45, 55))
    d.rectangle([0, BASE + 60, W, BASE + 260], fill=(35, 35, 45))
    lamp(img, 540, BASE + 40, 1.0)
    if leo_alpha > 0.01:
        character(img, "npc1", 320, BASE + 230, 0.9, colors=LEO, face="flat", arms="up", alpha=leo_alpha)
        if sign:
            sx, sy = 320, BASE - 150
            lay = Image.new("RGBA", img.size, (0, 0, 0, 0))
            ld = ImageDraw.Draw(lay)
            block(ld, sx - 130, sy - 70, sx + 130, sy + 70, (245, 245, 235), 5)
            for k in range(3):
                pts = [(sx - 100 + j * 20, sy - 35 + k * 30 + 8 * math.sin(j * 1.7 + k)) for j in range(11)]
                ld.line(pts, fill=(60, 60, 70), width=6)
            if leo_alpha < 1:
                lay.putalpha(lay.split()[3].point(lambda v: int(v * leo_alpha)))
            img.alpha_composite(lay)
    if flash > 0:
        overlay(img, (230, 240, 255, int(255 * flash)))

def window_frame(img):
    d = ImageDraw.Draw(img)
    c = (120, 90, 70)
    d.rectangle([0, 0, W, 170], fill=c, outline=OUT, width=6)
    d.rectangle([0, 1500, W, H], fill=c, outline=OUT, width=6)
    d.rectangle([0, 0, 70, H], fill=c, outline=OUT, width=6)
    d.rectangle([W - 70, 0, W, H], fill=c, outline=OUT, width=6)
    d.rectangle([W / 2 - 18, 170, W / 2 + 18, 1500], fill=c, outline=OUT, width=4)

def f_window(img, t, T, L):
    street_view(img, t)
    window_frame(img)
    digital(img, "11:59", 540, 330, 170, (255, 60, 60))
    if t > L[1][0] + 0.4 * (L[1][1] - L[1][0]):
        big_text(img, "WHAT DOES IT SAY?", 520, 76, (255, 230, 80), a=pop(t, L[1][0] + 0.4 * (L[1][1] - L[1][0])))
    z = 1.0 + (0.12 * ease(clamp((t - L[1][0]) / 1.2)) if t > L[1][0] else 0.02)
    return dict(zoom=z, fx=480, fy=800)

def f_gone(img, t, T, L):
    tz = L[1][0] - 0.15
    if t < tz:
        street_view(img, t)
        window_frame(img)
        digital(img, "11:59", 540, 330, 170, (255, 60, 60))
        z = 1.12 + 0.03 * ease(t / tz)
    else:
        tt = t - tz
        street_view(img, t, leo_alpha=0.0, flash=clamp(1 - tt / 0.5))
        if tt < 1.0:
            sparkle(img, 320, BASE - 50, t, 20, (200, 230, 255), seed=9, r=200)
        window_frame(img)
        digital(img, "12:00", 540, 330, 170, (255, 60, 60))
        if tt > 0.9:
            big_text(img, "GONE.", 560, 130, (255, 255, 255), a=pop(t, tz + 0.9))
        z = 1.15 - 0.15 * ease(clamp(tt / 1.5))
    return dict(zoom=z, fx=480, fy=800, shake=10 if tz < t < tz + 0.4 else 0)

SCENE_FN3 = {
    "d3": dict(hook=e_hook, release=e_release, doom=e_doom, crossover=e_crossover, part=e_part, critics=e_critics, dune=e_dune),
    "d1": dict(hook=f_hook, leo=f_leo, bribes=f_bribes, trick=f_trick, silence=f_silence, window=f_window, gone=f_gone),
}

from scenes4 import SCENE_FN4
SCENE_FN3.update(SCENE_FN4)
