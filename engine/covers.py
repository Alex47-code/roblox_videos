"""Series cover / thumbnail generator (1080x1920 JPEG).

Every part of a series shares the same cover design; only the PART badge changes.
Usage: python3 covers.py SERIES PART OUT.jpg     (PART 0 = standalone, no badge)
Add new series to SERIES below.
"""
import sys, random
from PIL import Image, ImageDraw, ImageFilter
import gfx
from zscenes import moon, stars, zcolors, digital

W, H = 1080, 1920

SERIES = {
    "red_bracelet": dict(title=["THE RED", "BRACELET"], top=(15, 25, 60), bottom=(60, 20, 40), accent=(235, 40, 50),
                         hero=dict(who="npc1", colors=dict(shirt=(80, 150, 230), pants=(60, 60, 90), hair=(140, 90, 40), hairstyle="short"),
                                   zombie=0.6, bracelet=True, arms="reach", face="zombie"), extra="moon"),
    "what_they_think": dict(title=["WHAT THEY", "THINK"], top=(40, 25, 60), bottom=(200, 100, 60), accent=(255, 220, 120),
                            hero=dict(who="npc1", colors=dict(shirt=(170, 45, 45), pants=(60, 60, 80), hair=(70, 50, 35), hairstyle="short"),
                                      zombie=1.0, arms="wide", face="zombie"), extra="bubble:Don't hurt her."),
    "immune": dict(title=["IMMUNE"], top=(60, 70, 95), bottom=(150, 160, 175), accent=(120, 255, 140),
                   hero=dict(who="npc1", colors=dict(shirt=(110, 110, 120), pants=(40, 45, 60), hair=(30, 25, 20), hairstyle="short"),
                             zombie=0.0, arms="down", face="flat"), extra="horde"),
    "lottery": dict(title=["THE", "LOTTERY"], top=(10, 12, 40), bottom=(55, 45, 95), accent=(255, 210, 120),
                    hero=dict(who="npc1", colors=dict(shirt=(130, 80, 170), pants=(50, 50, 70), hair=(110, 70, 40), hairstyle="pony"),
                              zombie=0.0, arms="reach", face="o", hold_flare=True), extra="moon"),
    "333": dict(title=["EVERY NIGHT", "AT 3:33"], top=(5, 5, 15), bottom=(30, 20, 50), accent=(255, 50, 50),
                hero=dict(who="npc1", colors=dict(shirt=(60, 110, 200), pants=(40, 40, 60), hair=(35, 30, 25), hairstyle="short"),
                          zombie=0.0, arms="down", face="o"), extra="clock"),
    "spoil_it": dict(title=["SPOIL IT,", "YOU VANISH"], top=(20, 20, 45), bottom=(80, 50, 90), accent=(255, 230, 90),
                     hero=dict(who="npc1", colors=dict(shirt=(230, 120, 60), pants=(50, 50, 80), hair=(40, 30, 25), hairstyle="short"),
                               zombie=0.0, arms="down", face="flat"), extra="moon"),
}

def badge(d, text, accent):
    f = gfx.font(120)
    tw = d.textlength(text, font=f)
    x0, y0 = W / 2 - tw / 2 - 50, 1480
    d.rounded_rectangle([x0, y0, x0 + tw + 100, y0 + 170], radius=40, fill=accent, outline=(0, 0, 0), width=10)
    d.text((W / 2 - tw / 2, y0 + 10), text, font=f, fill=(255, 255, 255), stroke_width=8, stroke_fill=(0, 0, 0))

def make(series, part, out):
    s = SERIES[series]
    img = gfx.gradient(W, H, s["top"], s["bottom"])
    stars(img, 0.0, seed=hash(series) % 100, n=60, ymax=900)
    ex = s.get("extra", "")
    if ex == "moon":
        moon(img, 760, 760, 170)
    if ex == "clock":
        digital(img, "3:33", W / 2, 560, 200)
    d = ImageDraw.Draw(img)
    # ground glow
    g = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ImageDraw.Draw(g).ellipse([140, 1250, 940, 1500], fill=s["accent"] + (70,))
    img.alpha_composite(g.filter(ImageFilter.GaussianBlur(40)))
    if ex == "horde":
        rnd = random.Random(3)
        for i, x in enumerate((160, 920, 300, 780)):
            gfx.character(img, "npc1", x, 1400 - (i // 2) * 60, 1.4 - (i // 2) * 0.2, arms="zombie", face="zombie", zombie=1.0,
                          colors=zcolors(rnd), look=0.8 if x > 540 else -0.8)
    h = dict(s["hero"])
    who = h.pop("who")
    gfx.character(img, who, W / 2, 1460, 2.6, **h)
    if ex.startswith("bubble:"):
        gfx.bubble(img, W / 2, 560, ex.split(":", 1)[1], 64, col=(255, 240, 160))
    d = ImageDraw.Draw(img)
    f = gfx.font(150 if max(len(t) for t in s["title"]) <= 9 else 120)
    y = 170
    for t in s["title"]:
        tw = d.textlength(t, font=f)
        d.text((W / 2 - tw / 2, y), t, font=f, fill=(255, 255, 255), stroke_width=14, stroke_fill=(0, 0, 0))
        y += f.size + 20
    if part:
        badge(d, f"PART {part}", s["accent"])
    img.convert("RGB").save(out, quality=88)

if __name__ == "__main__":
    make(sys.argv[1], int(sys.argv[2]), sys.argv[3])
