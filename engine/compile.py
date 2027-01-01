"""Long-form horizontal compilation (1920x1080) of approved Shorts.

Each Short is centred on a blurred, zoomed copy of itself; a chapter card goes before each story and an
outro card at the end. Usage: python3 compile.py zombie_world OUT.mp4
"""
import os, subprocess, sys
from PIL import Image, ImageDraw, ImageFilter
import gfx

VID = os.path.join(os.path.dirname(__file__), "..", "videos")
SETS = {
    "zombie_world": dict(
        name="ZOMBIE WORLD", accent=(120, 230, 110), top=(10, 14, 30), bottom=(40, 30, 55),
        items=[("01_the_red_bracelet.mp4", "The Red Bracelet"), ("02_what_they_think.mp4", "What They Think"),
               ("03_immune.mp4", "Immune"), ("04_the_lottery.mp4", "The Lottery"), ("05_333.mp4", "3:33")],
        outro=["Which story was your favourite?", "Part 2s are on the channel"]),
    "doomsday_week": dict(
        name="DOOMSDAY WEEK", accent=(255, 200, 60), top=(30, 12, 30), bottom=(120, 35, 55),
        items=[("09_doomsday_in_60_seconds.mp4", "Doomsday in 60 Seconds", "no spoilers"),
               ("15_cinema_rules.mp4", "Cinema Rules", None),
               ("14_everybody_went_except_me.mp4", "Everybody Except Me", None),
               ("10_spoil_it_you_vanish.mp4", "Spoil It, You Vanish", "Part 1"),
               ("12_spoil_it_part2.mp4", "Spoil It, You Vanish", "Part 2"),
               ("07_doom_thousands_of_starks.mp4", "The Doom Theory", "SPOILER WARNING: skip if you haven't seen it")],
        outro=["Which story was your favourite?", "New stories every day on the channel"]),
}

def card(path, top, bottom, accent, big, small, sub=None):
    img = gfx.gradient(1920, 1080, top, bottom)
    d = ImageDraw.Draw(img)
    f1, f2, f3 = gfx.font(120), gfx.font(64), gfx.font(48)
    tw = d.textlength(small, font=f2)
    d.rounded_rectangle([960 - tw / 2 - 40, 300, 960 + tw / 2 + 40, 400], radius=26, fill=accent, outline=gfx.OUT, width=6)
    d.text((960 - tw / 2, 310), small, font=f2, fill=(255, 255, 255), stroke_width=5, stroke_fill=(0, 0, 0))
    tw = d.textlength(big, font=f1)
    while tw > 1760:
        f1 = gfx.font(f1.size - 6)
        tw = d.textlength(big, font=f1)
    d.text((960 - tw / 2, 470), big, font=f1, fill=(255, 255, 255), stroke_width=10, stroke_fill=(0, 0, 0))
    if sub:
        tw = d.textlength(sub, font=f3)
        d.text((960 - tw / 2, 680), sub, font=f3, fill=(230, 230, 230), stroke_width=4, stroke_fill=(0, 0, 0))
    img.convert("RGB").save(path)

def run(cmd):
    subprocess.run(cmd, check=True)

def build(key, out):
    S = SETS[key]
    tmp = f"comp_{key}"
    os.makedirs(tmp, exist_ok=True)
    segs = []
    enc = ["-c:v", "libx264", "-preset", "veryfast", "-crf", "21", "-pix_fmt", "yuv420p", "-r", "30",
           "-c:a", "aac", "-b:a", "160k", "-ar", "48000", "-ac", "2"]
    for i, it in enumerate(S["items"]):
        fn, title = it[0], it[1]
        sub = it[2] if len(it) > 2 else None
        cp = f"{tmp}/card{i}.png"
        card(cp, S["top"], S["bottom"], S["accent"], title.upper(), f"{S['name']} · STORY {i + 1} OF {len(S['items'])}", sub)
        cs = f"{tmp}/card{i}.mp4"
        run(["ffmpeg", "-y", "-loglevel", "error", "-loop", "1", "-t", "2.2", "-i", cp, "-f", "lavfi", "-t", "2.2",
             "-i", "anullsrc=r=48000:cl=stereo", "-vf", "fade=in:0:8,fade=out:st=1.9:d=0.3", *enc, "-shortest", cs])
        segs.append(cs)
        vs = f"{tmp}/story{i}.mp4"
        flt = ("[0:v]split[a][b];[a]scale=1920:-2,crop=1920:1080,boxblur=30:3,eq=brightness=-0.18[bg];"
               "[b]scale=-2:1080[fg];[bg][fg]overlay=(W-w)/2:0,setsar=1[v]")
        run(["ffmpeg", "-y", "-loglevel", "error", "-i", os.path.join(VID, fn), "-filter_complex", flt, "-map", "[v]",
             "-map", "0:a", *enc, vs])
        segs.append(vs)
    op = f"{tmp}/outro.png"
    card(op, S["top"], S["bottom"], S["accent"], S["outro"][0], "THANKS FOR WATCHING", S["outro"][1])
    os_ = f"{tmp}/outro.mp4"
    run(["ffmpeg", "-y", "-loglevel", "error", "-loop", "1", "-t", "4", "-i", op, "-f", "lavfi", "-t", "4",
         "-i", "anullsrc=r=48000:cl=stereo", "-vf", "fade=in:0:8,fade=out:st=3.4:d=0.6", *enc, "-shortest", os_])
    segs.append(os_)
    lst = f"concat_{key}.txt"
    open(lst, "w").write("".join(f"file '{s}'\n" for s in segs))
    run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", "-movflags", "+faststart", out])

if __name__ == "__main__":
    build(sys.argv[1], sys.argv[2])
