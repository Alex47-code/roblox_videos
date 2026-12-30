# Scenes for N4 New Year's Forgetting (navy night, fireworks, yellow sticky notes). Original blocky characters only.
import math, random
from PIL import Image, ImageDraw, ImageFilter
from gfx import *
from zscenes import BASE, SKIES, sky, overlay
from scenes2 import card
from scenes3 import frac, pop, sparkle
from scenes8 import glow, at

SKIES.update({
    "navy11": ((8, 14, 48), (40, 40, 100)),
    "dawn11": ((150, 175, 225), (250, 215, 190)),
    "room11": ((70, 80, 130), (110, 110, 160)),
})

ME11 = dict(shirt=(230, 80, 70), pants=(45, 50, 80), hair=(60, 40, 30), hairstyle="short")
MOM11 = dict(shirt=(90, 170, 190), pants=(60, 60, 85), hair=(150, 90, 50), hairstyle="bun")
LEO11 = dict(shirt=(250, 190, 60), pants=(60, 70, 110), hair=(30, 25, 25), hairstyle="short")
NOTE = (255, 225, 90)
FW = [(255, 90, 110), (255, 210, 80), (120, 220, 255), (190, 130, 255), (130, 255, 160)]


def firework(img, x, y, t0, t, col, r=230, n=26, seed=0):
    """one burst starting at t0: rocket trail, then expanding sparks that fall and fade."""
    k = t - t0
    if k < -0.45 or k > 2.2:
        return
    g = Image.new("RGBA", img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(g)
    if k < 0:   # rocket going up
        f = (k + 0.45) / 0.45
        ry = lerp(BASE, y, ease(f))
        d.line([x, ry, x, ry + 80], fill=(255, 240, 200, 200), width=6)
        img.alpha_composite(g)
        return
    rnd = random.Random(seed)
    a = clamp(1 - k / 2.2)
    rr = r * ease(clamp(k / 0.7))
    for i in range(n):
        ang = i / n * 6.283 + rnd.uniform(-0.08, 0.08)
        px = x + math.cos(ang) * rr
        py = y + math.sin(ang) * rr + 60 * k * k
        s = 9 * a + 3
        d.ellipse([px - s, py - s, px + s, py + s], fill=col + (int(255 * a),))
        px2 = x + math.cos(ang) * rr * 0.7; py2 = y + math.sin(ang) * rr * 0.7 + 50 * k * k
        d.line([px2, py2, px, py], fill=col + (int(140 * a),), width=4)
    if k < 0.3:
        d.ellipse([x - 60, y - 60, x + 60, y + 60], fill=(255, 255, 240, int(200 * (1 - k / 0.3))))
    img.alpha_composite(g.filter(ImageFilter.GaussianBlur(1.5)))
    glow(img, x, y, r * 0.8, col, 60 * a, 50)


def show(img, t, seeds, period=1.3, y0=250, y1=650):
    """repeating fireworks show over the navy sky."""
    for i in range(seeds):
        rnd = random.Random(i * 13 + 5)
        off = rnd.uniform(0, period * seeds)
        cyc = (t + off) % (period * seeds)
        firework(img, rnd.uniform(140, 940), rnd.uniform(y0, y1), 0.45, cyc, FW[i % len(FW)], rnd.uniform(160, 260), seed=i)


def skyline(img, t, lit=1.0):
    d = ImageDraw.Draw(img)
    for i, (x, w, h, c) in enumerate(((-20, 260, 520, (40, 45, 90)), (230, 220, 700, (55, 50, 110)), (440, 300, 460, (35, 40, 80)),
                                     (730, 200, 640, (60, 55, 120)), (920, 200, 540, (45, 45, 95)))):
        block(d, x, BASE - h, x + w, BASE, c, 4)
        rnd = random.Random(i)
        for wy in range(BASE - h + 50, BASE - 80, 110):
            for wx in range(x + 30, x + w - 50, 80):
                on = rnd.random() < 0.6 * lit
                block(d, wx, wy, wx + 44, wy + 60, (255, 220, 130) if on else (30, 30, 60), 2)


def clock11(img, x, y, txt, s=1.0, col=(255, 240, 200)):
    d = ImageDraw.Draw(img)
    w, h = 420 * s, 170 * s
    block(d, x - w / 2, y - h / 2, x + w / 2, y + h / 2, (20, 20, 40), 6)
    f = font(int(120 * s))
    tw = d.textlength(txt, font=f)
    d.text((x - tw / 2, y - h / 2 + 4 * s), txt, font=f, fill=col)


def sticky(img, x, y, text, s=1.0, ang=0, a=1.0, col=NOTE, sz=34):
    """yellow sticky note with handwritten-looking text (wrapped)."""
    w = int(300 * s)
    f = font(int(sz * s))
    dm = ImageDraw.Draw(Image.new("RGBA", (8, 8)))
    words = text.split(); lines = []; cur = ""
    for wd in words:
        tt = (cur + " " + wd).strip()
        if dm.textlength(tt, font=f) > w - 40 * s and cur:
            lines.append(cur); cur = wd
        else:
            cur = tt
    lines.append(cur)
    h = max(int(300 * s), int(60 * s + len(lines) * f.size * 1.2 + 30 * s))
    layer = Image.new("RGBA", (w + 40, h + 40), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    d.rectangle([24, 26, 20 + w + 4, 20 + h + 6], fill=(0, 0, 0, 60))
    d.rectangle([20, 20, 20 + w, 20 + h], fill=col, outline=OUT, width=4)
    d.rectangle([20, 20, 20 + w, 20 + int(40 * s)], fill=shade(col, 0.92))
    yy = 20 + int(60 * s)
    for ln in lines:
        d.text((40 * s, yy), ln, font=f, fill=(40, 40, 110))
        yy += f.size * 1.2
    if ang:
        layer = layer.rotate(ang, resample=Image.BICUBIC, expand=True)
    if a < 1:
        layer.putalpha(layer.split()[3].point(lambda v: int(v * a)))
    img.alpha_composite(layer, (int(x - layer.size[0] / 2), int(y - layer.size[1] / 2)))


def bedroom11(img, t, night=True):
    sky(img, "room11" if night else "dawn11")
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, W, BASE], fill=(60, 70, 120) if night else (200, 205, 235))
    # window
    block(d, 560, 240, 980, 700, (230, 230, 240), 6)
    d.rectangle([585, 265, 955, 675], fill=(14, 20, 60) if night else (180, 210, 250))
    d.line([770, 265, 770, 675], fill=(230, 230, 240), width=10)
    block(d, 60, BASE - 230, 600, BASE - 60, (230, 120, 110) if night else (240, 150, 140), 5)   # bed
    block(d, 60, BASE - 290, 200, BASE - 210, (245, 245, 250), 4)
    ground(img, BASE, (110, 90, 90) if night else (190, 150, 120))


def photo(img, x, y, s, who_colors, blank=False, ang=0):
    """framed photo of a person; blank=True draws a face that means nothing (grey, question mark)."""
    w, h = int(240 * s), int(300 * s)
    layer = Image.new("RGBA", (w + 60, h + 60), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    block(d, 20, 20, 20 + w, 20 + h, (150, 100, 60), 5)
    d.rectangle([20 + 18 * s, 20 + 18 * s, 20 + w - 18 * s, 20 + h - 18 * s], fill=(200, 225, 245))
    lw = Image.new("RGBA", (w + 60, h + 60), (0, 0, 0, 0))
    character(lw, "npc1", 20 + w / 2, 20 + h + 130 * s, 1.1 * s, colors=who_colors, face="smile")
    m = Image.new("L", lw.size, 0)
    ImageDraw.Draw(m).rectangle([20 + 18 * s, 20 + 18 * s, 20 + w - 18 * s, 20 + h - 18 * s], fill=255)
    lw.putalpha(Image.composite(lw.split()[3], Image.new("L", lw.size, 0), m))
    layer.alpha_composite(lw)
    if blank:
        d = ImageDraw.Draw(layer)
        d.rectangle([20 + 18 * s, 20 + 18 * s, 20 + w - 18 * s, 20 + h - 18 * s], fill=(160, 160, 170, 150))
        f = font(int(150 * s))
        tw = d.textlength("?", font=f)
        d.text((20 + w / 2 - tw / 2, 20 + h * 0.18), "?", font=f, fill=(255, 255, 255), stroke_width=6, stroke_fill=OUT)
    if ang:
        layer = layer.rotate(ang, resample=Image.BICUBIC, expand=True)
    img.alpha_composite(layer, (int(x - layer.size[0] / 2), int(y - layer.size[1] / 2)))


def kitchen11(img, t):
    sky(img, "dawn11")
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, W, BASE], fill=(215, 200, 170))
    for y in range(300, BASE - 250, 80):
        d.line([0, y, W, y], fill=(205, 188, 158), width=3)
    block(d, 80, 280, 420, 600, (240, 245, 255), 6)
    d.rectangle([105, 305, 395, 575], fill=(190, 210, 240))
    block(d, 700, 260, 980, BASE - 280, (225, 230, 235), 5)   # fridge
    for i, (x, y) in enumerate(((740, 360), (870, 420), (760, 560))):
        d.rectangle([x, y, x + 90, y + 90], fill=NOTE, outline=OUT, width=3)
    ground(img, BASE, (170, 130, 100))


def table11(img, y=BASE - 40):
    d = ImageDraw.Draw(img)
    block(d, 120, y - 120, 960, y - 60, (170, 110, 70), 5)
    block(d, 160, y - 60, 200, y + 160, (140, 90, 55), 4)
    block(d, 880, y - 60, 920, y + 160, (140, 90, 55), 4)


# ------------------------------------------------------------------ N4 scenes
def f4_hook(img, t, T, L):
    sky(img, "navy11")
    stars(img, t, seed=11, n=60, ymax=700)
    show(img, t, 4)
    skyline(img, t)
    ground(img, BASE, (40, 40, 70))
    clock11(img, 540, 760, "11:59" if t < 2.4 else "12:00", 1.0, col=(255, 240, 200) if t < 2.4 else (255, 90, 110))
    xs = [(170, LEO11), (380, MOM11), (620, dict(shirt=(130, 200, 120), pants=(50, 60, 80), hair=(200, 170, 90), hairstyle="pony")), (860, ME11)]
    fade = clamp((t - 2.6) / 1.2)
    for i, (x, c) in enumerate(xs):
        al = 1.0 - 0.75 * fade if i == 1 else 1.0
        character(img, "npc1", x, BASE + 150, 1.15, colors=c, arms="up" if t < 2.4 else "down", face="smile" if t < 2.6 or i == 1 else "o",
                  alpha=al, look=-0.6 if i > 1 and t > 2.6 else 0)
    if t > 2.8:
        card(img, 380, 1730, 340, 110, "FORGOTTEN", (120, 120, 150), 60, a=pop(t, 2.8), ang=-4)
    return dict(zoom=1.0 + 0.06 * ease(t / T), fx=540, fy=950, shake=4 if abs(t - 2.4) < 0.15 else 0)


def f4_forget(img, t, T, L):
    s1 = L[1][0]
    if t < s1:
        bedroom11(img, t, night=False)
        d = ImageDraw.Draw(img)
        block(d, 150, 330, 450, 640, (250, 250, 250), 5)       # calendar
        d.rectangle([150, 330, 450, 420], fill=(220, 60, 70), outline=OUT, width=5)
        f = font(64); tw = d.textlength("JAN", font=f); d.text((300 - tw / 2, 336), "JAN", font=f, fill=(255, 255, 255))
        f = font(150); tw = d.textlength("1", font=f); d.text((300 - tw / 2, 420), "1", font=f, fill=OUT)
        character(img, "npc1", 380, BASE + 140, 1.35, colors=ME11, face="o" if t > at(L, 0, 0.6) else "flat", look=0.4)
        if t > at(L, 0, 0.6):
            # an empty spot where someone used to be
            glow(img, 760, BASE - 200, 160, (200, 200, 255), 80 * pop(t, at(L, 0, 0.6), 0.6), 40)
            character(img, "npc1", 760, BASE + 140, 1.35, colors=dict(shirt=(200, 200, 220), pants=(170, 170, 190), hair=(200, 200, 210), hairstyle="bun"),
                      alpha=0.25, face="flat")
            card(img, 760, 1720, 380, 110, "GONE", (110, 110, 150), 70, a=pop(t, at(L, 0, 0.7)), ang=3)
        return dict(zoom=1.0 + 0.05 * ease(t / T), fx=540, fy=900)
    bedroom11(img, t, night=False)
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, W, BASE], fill=(225, 215, 200))
    k = frac(t, L, 1)
    photo(img, 300, 560, 1.0, ME11, ang=-4)
    photo(img, 760, 560, 1.0, MOM11, blank=k > 0.45, ang=5)
    photo(img, 540, 1000, 0.9, LEO11, ang=2)
    character(img, "npc1", 540, BASE + 420, 1.9, colors=ME11, face="o", look=0.5)
    if k > 0.45:
        card(img, 760, 230, 360, 100, "WHO IS SHE?", (120, 90, 160), 56, a=pop(t, at(L, 1, 0.45)), ang=-3)
    return dict(zoom=1.0 + 0.08 * ease((t - s1) / max(0.1, T - s1)), fx=700 if k > 0.45 else 540, fy=700)


def f4_notes(img, t, T, L):
    bedroom11(img, t)
    d = ImageDraw.Draw(img)
    block(d, 120, BASE - 330, 960, BASE - 270, (160, 110, 70), 5)   # desk
    block(d, 150, BASE - 270, 190, BASE + 80, (140, 90, 55), 4)
    block(d, 890, BASE - 270, 930, BASE + 80, (140, 90, 55), 4)
    character(img, "npc1", 300, BASE + 90, 1.2, colors=ME11, arms="hold", face="smile")
    # pencil scribbling
    px = 520 + 30 * math.sin(t * 14)
    d.line([px, BASE - 420, px + 60, BASE - 340], fill=(250, 200, 60), width=12)
    if t < L[1][0]:
        for i in range(3):
            k = pop(t, 0.3 + i * 0.5)
            if k > 0:
                sticky(img, 300 + i * 230, 520 + (i % 2) * 60, ["Mom = Ana.", "Dad hates jazz.", "Grandpa: Sundays!"][i], 0.75, ang=(-6, 4, -2)[i], a=k, sz=40)
    else:
        k = pop(t, L[1][0], 0.35)
        sticky(img, 540, 620, "Your best friend is LEO. You love him. FIND HIM.", 1.55 * (0.6 + 0.4 * k), ang=-3, a=k, sz=44)
        if t > at(L, 1, 0.3):
            photo(img, 880, 330, 0.7, LEO11, ang=8)
    return dict(zoom=1.0 + 0.07 * ease(t / T), fx=540, fy=800)


def f4_mom(img, t, T, L):
    bedroom11(img, t)
    k = frac(t, L, 0)
    n = min(20, int(1 + 20 * ease(clamp((k - 0.2) / 0.7))))
    rnd = random.Random(4)
    spots = [(rnd.uniform(110, 970), rnd.uniform(220, 1150), rnd.uniform(-14, 14)) for _ in range(20)]
    texts = ["MOM", "Mom loves you", "MOM = home", "Remember MOM", "Mom: pancakes", "MOM!!", "Her name is Ana", "Mom sings badly"]
    for i in range(n):
        x, y, a = spots[i]
        sticky(img, x, y, texts[i % len(texts)], 0.5, ang=a, a=pop(t, 0.0), sz=50)
    character(img, "npc1", 540, BASE + 160, 1.5, colors=ME11, arms="up" if int(t * 3) % 2 else "hold", face="smile")
    card(img, 540, 1730, 360, 120, f"{n} / 20", (230, 150, 40), 80, ang=-3)
    return dict(zoom=1.0 + 0.05 * ease(t / T), fx=540, fy=900)


def f4_fireworks(img, t, T, L):
    sky(img, "navy11")
    stars(img, t, seed=5, n=50, ymax=800)
    s1 = L[0][0]
    for i, c in enumerate(FW):
        firework(img, 180 + i * 180, 300 + (i % 2) * 180, s1 + 0.5 + i * 0.25, t, c, 220, seed=i + 20)
    skyline(img, t, lit=0.7)
    d = ImageDraw.Draw(img)
    # window frame we look through
    d.rectangle([0, 0, W, 120], fill=(60, 70, 120)); d.rectangle([0, BASE - 40, W, H], fill=(60, 70, 120))
    d.rectangle([0, 0, 70, H], fill=(60, 70, 120)); d.rectangle([W - 70, 0, W, H], fill=(60, 70, 120))
    d.line([W / 2, 120, W / 2, BASE - 40], fill=(230, 230, 240), width=14)
    character(img, "npc1", 540, BASE + 520, 2.2, colors=ME11, face="o" if t > at(L, 1, 0.3) else "flat")
    if t < s1 + 0.5:
        clock11(img, 540, 700, "0:01", 0.8, col=(255, 90, 110))
    if t > at(L, 1, 0.3):
        overlay(img, (0, 0, 0, int(50 * pop(t, at(L, 1, 0.3)))))
        card(img, 540, 1700, 460, 110, "HOLD YOUR BREATH", (60, 90, 170), 56, a=pop(t, at(L, 1, 0.3)), ang=2)
    return dict(zoom=1.0 + 0.08 * ease(t / T), fx=540, fy=800, shake=3 if 0 < t - (s1 + 0.5) < 0.2 else 0)


def f4_morning(img, t, T, L):
    bedroom11(img, t, night=False)
    rnd = random.Random(4)
    for i in range(12):
        x, y = rnd.uniform(120, 960), rnd.uniform(220, 900)
        sticky(img, x, y, ["MOM", "Remember MOM", "Mom: pancakes", "Her name is Ana"][i % 4], 0.45, ang=rnd.uniform(-12, 12), sz=50)
    k0 = frac(t, L, 0)
    character(img, "npc1", 540, BASE + 160, 1.5, colors=ME11, arms="hold", face="smile" if k0 > 0.5 else "flat")
    d = ImageDraw.Draw(img)
    if k0 > 0.35:
        for j in range(min(3, int((k0 - 0.35) * 8) + 1)):
            cx, cy = 270 + j * 270, 260
            glow(img, cx, cy, 70, (130, 255, 160), 120, 20)
            d = ImageDraw.Draw(img)
            d.line([cx - 40, cy, cx - 10, cy + 35, cx + 50, cy - 40], fill=(40, 170, 80), width=18)
    if len(L) > 1 and t > L[1][0]:
        sparkle(img, 540, 760, t, n=18, col=(255, 240, 150), seed=3, r=260)
        card(img, 540, 1720, 420, 130, "IT WORKED!", (40, 170, 80), 80, a=pop(t, L[1][0]), ang=-3)
    return dict(zoom=1.0 + 0.05 * ease(t / T), fx=540, fy=900)


def f4_kitchen(img, t, T, L):
    s1 = L[1][0]
    kitchen11(img, t)
    if t < s1:
        # walking in, mom at the table crying
        x = lerp(-80, 180, ease(clamp(t / 1.2)))
        table11(img)
        character(img, "npc1", 640, BASE + 60, 1.5, colors=MOM11, face="sad", tears=t, arms="hold", look=-0.2)
        table11(img)   # redraw the table top over her legs
        character(img, "npc1", x, BASE + 150, 1.35, colors=ME11, walk=t * 8 if t < 1.2 else None, arms="walk" if t < 1.2 else "down",
                  face="smile" if t < 1.6 else "o", look=0.8)
        return dict(zoom=1.0 + 0.05 * ease(t / max(0.1, s1)), fx=540, fy=950)
    # close-up of the note in her own handwriting
    kk = pop(t, s1, 0.35)
    overlay(img, (0, 0, 0, 120))
    sticky(img, 540, 820, "you have a SON. please remember him.", 2.2 * (0.7 + 0.3 * kk), ang=-2, a=kk, col=(255, 250, 235), sz=40)
    character(img, "npc1", 540, BASE + 900, 2.6, colors=MOM11, face="sad", tears=t, arms="hold")
    if t > at(L, 1, 0.5):
        card(img, 540, 1740, 520, 110, "HER HANDWRITING", (150, 90, 120), 56, a=pop(t, at(L, 1, 0.5)), ang=3)
    return dict(zoom=1.0 + 0.1 * ease((t - s1) / max(0.1, T - s1)), fx=540, fy=850)


def f4_who(img, t, T, L):
    kitchen11(img, t)
    overlay(img, (20, 10, 40, int(110 * clamp(t / 1.5))))
    character(img, "npc1", 540, BASE + 520, 2.6, colors=MOM11, face="o" if t > at(L, 0, 0.55) else "sad", tears=t * 0.5, look=0.0)
    if t > at(L, 0, 0.55):
        bubble(img, 540, 380, "who are you?", 84, col=(255, 255, 255))
    return dict(zoom=1.0 + 0.14 * ease(t / T), fx=540, fy=700, shake=3 if abs(t - at(L, 0, 0.6)) < 0.2 else 0)


SCENE_FN11 = {
    "n4": dict(hook=f4_hook, forget=f4_forget, notes=f4_notes, mom=f4_mom, fireworks=f4_fireworks, morning=f4_morning,
               kitchen=f4_kitchen, who=f4_who),
}

from scenes12 import SCENE_FN12
SCENE_FN11.update(SCENE_FN12)
