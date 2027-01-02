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
    "floor_13": dict(title=["FLOOR 13"], top=(30, 45, 30), bottom=(80, 110, 70), accent=(120, 220, 110),
                     hero=dict(who="npc1", colors=dict(shirt=(70, 110, 190), pants=(45, 45, 65), hair=(60, 40, 30), hairstyle="short"),
                               zombie=0.0, arms="down", face="o"), extra="button13"),
    "everybody": dict(title=["EVERYBODY", "EXCEPT ME"], top=(110, 180, 240), bottom=(250, 220, 150), accent=(255, 200, 60),
                      hero=dict(who="npc1", colors=dict(shirt=(250, 250, 250), pants=(70, 70, 90), hair=(40, 30, 25), hairstyle="short"),
                                zombie=0.0, arms="hold", face="flat"), extra="socks"),
    "santa_skips": dict(title=["SANTA SKIPS", "OUR HOUSE"], top=(15, 25, 60), bottom=(60, 80, 130), accent=(230, 50, 60),
                        hero=dict(who="npc1", colors=dict(shirt=(40, 140, 90), pants=(60, 50, 80), hair=(120, 70, 40), hairstyle="pony"),
                                  zombie=0.0, arms="down", face="sad"), extra="snow"),
    "four_wishes": dict(title=["FOUR", "WISHES"], top=(34, 16, 52), bottom=(110, 66, 70), accent=(255, 200, 80),
                        hero=dict(who="npc1", colors=dict(shirt=(240, 140, 50), pants=(50, 60, 90), hair=(70, 45, 30), hairstyle="short"),
                                  zombie=0.0, arms="down", face="o"), extra="lamp"),
    "biscuit": dict(title=["9 YEARS AT", "THE BUS STOP"], top=(255, 190, 100), bottom=(255, 235, 175), accent=(200, 70, 50),
                    hero=None, extra="biscuit"),
    "every_version": dict(title=["EVERY VERSION", "OF ME"], top=(20, 10, 45), bottom=(90, 50, 120), accent=(200, 130, 255),
                          hero=dict(who="npc1", colors=dict(shirt=(150, 90, 220), pants=(50, 50, 75), hair=(45, 30, 25), hairstyle="short"),
                                    zombie=0.0, arms="wide", face="o"), extra="portals"),
    "doom_theory": dict(title=["THE DOOMSDAY", "THEORY"], top=(20, 10, 30), bottom=(70, 30, 60), accent=(120, 255, 140),
                        hero=dict(who="npc1", colors=dict(shirt=(60, 70, 90), pants=(40, 40, 55), hair=(30, 25, 25), hairstyle="short"),
                                  zombie=0.0, arms="wide", face="o"), extra="bubble:Theory or truth?"),
    "doomsday_60": dict(title=["DOOMSDAY", "IN 60 SECONDS"], top=(30, 20, 50), bottom=(150, 40, 50), accent=(255, 200, 60),
                        hero=dict(who="npc1", colors=dict(shirt=(230, 160, 50), pants=(50, 50, 80), hair=(60, 40, 30), hairstyle="short"),
                                  zombie=0.0, arms="hold", face="smile"), extra="timer"),
    "cinema_rules": dict(title=["CINEMA", "RULES"], top=(40, 10, 20), bottom=(130, 30, 50), accent=(255, 220, 90),
                         hero=dict(who="npc1", colors=dict(shirt=(80, 150, 220), pants=(40, 40, 60), hair=(120, 70, 40), hairstyle="pony"),
                                   zombie=0.0, arms="hold", face="o"), extra="popcorn"),
    "grade_powers": dict(title=["GRADE", "SUPERPOWERS"], top=(255, 230, 130), bottom=(255, 200, 70), accent=(50, 110, 210),
                         hero=dict(who="npc1", colors=dict(shirt=(60, 120, 220), pants=(40, 50, 80), hair=(170, 90, 40), hairstyle="short"),
                                   zombie=0.0, arms="up", face="smile"), extra="grades"),
    "lie_counter": dict(title=["THE LIE", "COUNTER"], top=(250, 215, 160), bottom=(240, 180, 130), accent=(240, 190, 60),
                        hero=dict(who="npc1", colors=dict(shirt=(110, 160, 200), pants=(70, 70, 90), hair=(120, 75, 45), hairstyle="bun"),
                                  zombie=0.0, arms="down", face="smile"), extra="lietag", hero_y=1760, hero_s=2.2),
    "new_years_forgetting": dict(title=["NEW YEAR'S", "FORGETTING"], top=(8, 14, 48), bottom=(40, 40, 100), accent=(255, 200, 70),
                                 hero=dict(who="npc1", colors=dict(shirt=(90, 170, 190), pants=(60, 60, 85), hair=(150, 90, 50), hairstyle="bun"),
                                           zombie=0.0, arms="down", face="o"), extra="nyfireworks", hero_y=1440, hero_s=2.0),

    "soulmate_timer": dict(title=["SOULMATE", "TIMER"], top=(255, 150, 190), bottom=(60, 190, 195), accent=(255, 70, 150),
                           hero=dict(who="npc1", colors=dict(shirt=(245, 120, 175), pants=(60, 70, 110), hair=(70, 40, 30), hairstyle="long"),
                                     zombie=0.0, arms="down", face="o"), extra="soulwrist", hero_y=1500, hero_s=2.2),
    "every_word": dict(title=["EVERY WORD", "COSTS A DAY"], top=(120, 95, 80), bottom=(235, 205, 160), accent=(190, 70, 50),
                       hero=None, extra="everyword"),
    "prediction_wall": dict(title=["THE PREDICTION", "WALL"], top=(40, 50, 85), bottom=(150, 175, 215), accent=(230, 80, 70),
                            hero=dict(who="npc1", colors=dict(shirt=(90, 170, 200), pants=(50, 60, 90), hair=(150, 95, 45), hairstyle="short"),
                                      zombie=0.0, arms="down", face="o"), extra="predwall", hero_y=1700, hero_s=2.3),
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
    if ex == "snow":
        from scenes5 import snow
        snow(img, 1.3, n=120, seed=4)
    if ex == "button13":
        from scenes8 import glow
        bx, by = 830, 640
        glow(img, bx, by, 190, (170, 255, 150), 200, 40)
        dd = ImageDraw.Draw(img)
        dd.ellipse([bx - 130, by - 130, bx + 130, by + 130], fill=(90, 95, 98), outline=(25, 22, 30), width=8)
        dd.ellipse([bx - 104, by - 104, bx + 104, by + 104], fill=(170, 255, 150), outline=(25, 22, 30), width=6)
        ff = gfx.font(140)
        tw = dd.textlength("13", font=ff)
        dd.text((bx - tw / 2, by - 98), "13", font=ff, fill=(20, 40, 20))
    if ex == "portals":
        from scenes2 import portal
        for x, y, c in ((200, 700, (60, 220, 255)), (880, 640, (255, 120, 40)), (180, 1080, (140, 255, 120)), (900, 1060, (255, 70, 200))):
            portal(img, x, y, c, 0.5, r=130)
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
    if ex == "timer":
        digital(img, "0:60", W / 2, 1680, 200, col=(255, 200, 60))
    if ex == "grades":
        from scenes2 import card
        for i, (g, c) in enumerate((("A", (40, 170, 80)), ("B", (50, 110, 210)), ("C", (150, 90, 200)), ("F", (220, 40, 40)))):
            card(img, 170 + i * 247, 1640 + (i % 2) * 60, 190, 190, g, c, 130, ang=(-6, 4, -3, 7)[i])
    if s.get("hero"):
        h = dict(s["hero"])
        who = h.pop("who")
        gfx.character(img, who, W / 2, s.get("hero_y", 1460), s.get("hero_s", 2.6), **h)
    if ex == "biscuit":
        from scenes9 import biscuit, bus_stop, clock_sign, trees_autumn, leaves
        trees_autumn(img, 0.0, 1400)
        bus_stop(img, 230, 1460)
        clock_sign(img, 820, 720, 3, 0, 120)
        biscuit(img, 500, 1470, 3.0, 0.3, wag=1.0)
    if ex == "socks":
        from scenes5 import sock, SOCKS
        for i, (x, y) in enumerate(((170, 1500), (330, 1580), (760, 1580), (910, 1500), (250, 760), (840, 760))):
            sock(img, x, y, SOCKS[i % len(SOCKS)], 1.4)
    if ex == "lamp":
        from scenes7 import oil_lamp
        oil_lamp(img, W / 2 + 230, 1560, 1.2, shine=1.0)
    if ex == "popcorn":
        from scenes2 import popcorn
        popcorn(img, 230, 1560, 2.2); popcorn(img, 850, 1560, 2.2)
    if ex == "nyfireworks":
        from scenes11 import firework, sticky, clock11, FW
        for i, (x, y, r) in enumerate(((210, 700, 200), (870, 680, 200), (540, 560, 140))):
            firework(img, x, y, 0.0, 0.5, FW[i], r, seed=i)
        clock11(img, W / 2, 1780, "12:00", 0.9, col=(255, 90, 110))
    if ex == "lietag":
        from scenes10 import lie_tag
        lie_tag(img, W / 2, 700, 1, 2.4, col=(240, 190, 60))
    if ex == "nyfireworks":
        from scenes11 import sticky
        sticky(img, 860, 1080, "you have a SON. remember him.", 0.8, ang=8, col=(255, 250, 235), sz=44)
    if ex == "soulwrist":
        from scenes12 import wrist, heart_icon
        wrist(img, W / 2 + 60, 655, 0.72, "00:00:00", col=(255, 70, 150), sleeve=(30, 160, 165))
        heart_icon(img, 860, 1080, 60, (255, 70, 150))
    if ex == "everyword":
        from scenes13 import bigface, day_tag, bubble13, GRAN13
        bigface(img, W / 2, 1020, 1.15, hair=GRAN13["hair"], eyes="wide", mouth="flat", wrinkles=True)
        bubble13(img, 290, 1790, "HELLO", sz=80)
        day_tag(img, 800, 1810, 1, col=(190, 70, 50))
    if ex == "predwall":
        from scenes14 import wall_text, door14
        wall_text(img, W / 2, 560, ["DON'T LET", "YOUR SISTER", "OPEN THE DOOR"], col=(255, 130, 95), sz=110, glow_a=220)
        card_ = __import__("scenes2").card
        card_(img, 870, 1120, 250, 96, "JAN 3", (200, 60, 60), 62, ang=6)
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


# ---- Landscape covers for long-form compilations (1280x720) ----
def make_doomsday_week(out):
    from zscenes import digital
    from scenes2 import popcorn
    from scenes5 import sock, SOCKS
    LW, LH = 1280, 720
    img = gfx.gradient(LW, LH, (30, 12, 30), (120, 35, 55))
    stars(img, 0.0, seed=7, n=50, ymax=400)
    g = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ImageDraw.Draw(g).ellipse([180, 560, 1100, 780], fill=(255, 200, 60, 80))
    img.alpha_composite(g.filter(ImageFilter.GaussianBlur(40)))
    # three heroes from the week's stories (our own characters only)
    gfx.character(img, "npc1", 250, 760, 1.45, arms="hold", face="o",
                  colors=dict(shirt=(80, 150, 220), pants=(40, 40, 60), hair=(120, 70, 40), hairstyle="pony"))
    gfx.character(img, "npc1", 640, 790, 1.65, arms="down", face="flat",
                  colors=dict(shirt=(230, 120, 60), pants=(50, 50, 80), hair=(40, 30, 25), hairstyle="short"))
    gfx.character(img, "npc1", 1030, 760, 1.45, arms="hold", face="flat",
                  colors=dict(shirt=(250, 250, 250), pants=(70, 70, 90), hair=(40, 30, 25), hairstyle="short"))
    popcorn(img, 120, 690, 1.3)
    sock(img, 1170, 660, SOCKS[4], 0.9)
    d = ImageDraw.Draw(img)
    f1, f2 = gfx.font(112), gfx.font(62)
    for txt, f, y, col in (("6 DOOMSDAY STORIES", f1, 40, (255, 255, 255)), ("THEORIES · RULES · TWISTS", f2, 178, (255, 200, 60))):
        tw = d.textlength(txt, font=f)
        d.text((LW / 2 - tw / 2, y), txt, font=f, fill=col, stroke_width=10 if f is f1 else 7, stroke_fill=(0, 0, 0))
    img.convert("RGB").save(out, quality=90)
