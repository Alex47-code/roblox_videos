import json, os, subprocess, sys, random
import numpy as np
from PIL import Image, ImageDraw, ImageOps
from gfx import *
from zscenes import SCENE_FN
from zstories import STORIES, ORDER

FPS = 30
PRE, GAP, POST = 0.3, 0.3, 0.45
END_CARD = 2.6

def timeline(sid):
    vo = json.load(open(f"vo_{sid}.json"))
    out = []
    scenes = STORIES[sid]["scenes"]
    for j, (scn, lines) in enumerate(scenes):
        items = [v for v in vo if v["scene"] == scn]
        t = PRE; L = []
        for v in items:
            L.append((t, t + v["dur"])); t += v["dur"] + GAP
        T = t - GAP + POST
        if j == len(scenes) - 1:
            T += END_CARD
        n = int(round(T * FPS))
        out.append(dict(story=sid, sid=scn, L=L, T=n / FPS, n=n, items=items, last=j == len(scenes) - 1, first=j == 0))
    return out

def chunks(text, start, end, maxw=4):
    words = text.split()
    groups, cur = [], []
    for w_ in words:
        cur.append(w_)
        if len(cur) >= maxw or (w_.endswith((".", ",", "?", "!")) and len(cur) >= 2):
            groups.append(" ".join(cur)); cur = []
    if cur:
        if groups and len(cur) == 1:
            groups[-1] += " " + cur[0]
        else:
            groups.append(" ".join(cur))
    tot = sum(len(g) for g in groups)
    t = start; res = []
    for g in groups:
        dd = (end - start) * len(g) / tot
        res.append((t, t + dd, g)); t += dd
    return res

VIG = None

def hook_banner(img, text, a):
    d = ImageDraw.Draw(img)
    f = font(60)
    words = text.split(); lines = []; cur = ""
    for w_ in words:
        tt = (cur + " " + w_).strip()
        if d.textlength(tt, font=f) > 900 and cur:
            lines.append(cur); cur = w_
        else:
            cur = tt
    lines.append(cur)
    for i, ln in enumerate(lines):
        tw = d.textlength(ln, font=f)
        d.text((W / 2 - tw / 2, 150 + i * 76), ln, font=f, fill=(255, 255, 255, int(255 * a)), stroke_width=7, stroke_fill=(0, 0, 0, int(255 * a)))

def wrap(d, text, f, maxw=920):
    words = text.split(); lines = []; cur = ""
    for w_ in words:
        tt = (cur + " " + w_).strip()
        if d.textlength(tt, font=f) > maxw and cur:
            lines.append(cur); cur = w_
        else:
            cur = tt
    lines.append(cur)
    return lines

def end_card2(img, st, k):
    img.alpha_composite(Image.new("RGBA", (W, H), (8, 6, 12, 255)))
    d = ImageDraw.Draw(img)
    f = font(112)
    lines = wrap(d, st["end_q"], f, 920)
    y = 860 - len(lines) * 68
    col = st.get("banner_col", (140, 230, 110))
    for ln in lines:
        tw = d.textlength(ln, font=f)
        d.text((W / 2 - tw / 2, y), ln, font=f, fill=tuple(int(c * k) for c in col), stroke_width=6, stroke_fill=(0, 0, 0))
        y += 136
    k2 = clamp((k - 0.5) * 2)
    if st.get("end_sub"):
        f2 = font(64)
        for ln in wrap(d, st["end_sub"], f2, 900):
            tw = d.textlength(ln, font=f2)
            d.text((W / 2 - tw / 2, y + 70), ln, font=f2, fill=(int(255 * k2),) * 3, stroke_width=5, stroke_fill=(0, 0, 0))
            y += 80
    if st.get("part1"):
        f3 = font(78)
        txt = "PART 2 ON YOUTUBE"
        tw = d.textlength(txt, font=f3)
        d.rounded_rectangle([W / 2 - tw / 2 - 40, y + 150, W / 2 + tw / 2 + 40, y + 270], radius=30, fill=(int(220 * k2), 30, 40))
        d.text((W / 2 - tw / 2, y + 160), txt, font=f3, fill=(255, 255, 255), stroke_width=4, stroke_fill=(0, 0, 0))

def hook_banner2(img, st, a):
    d = ImageDraw.Draw(img)
    f = font(64 if st.get("caps") != "word" else 104)
    col = st.get("banner_col", (255, 255, 255))
    y = 150
    if st.get("hook_sub"):
        f2 = font(44)
        tw = d.textlength(st["hook_sub"], font=f2)
        d.rounded_rectangle([W / 2 - tw / 2 - 24, y - 6, W / 2 + tw / 2 + 24, y + 66], radius=18, fill=(200, 30, 40, int(235 * a)))
        d.text((W / 2 - tw / 2, y), st["hook_sub"], font=f2, fill=(255, 255, 255, int(255 * a)))
        y += 100
    for ln in wrap(d, st["hook"], f, 940):
        tw = d.textlength(ln, font=f)
        d.text((W / 2 - tw / 2, y), ln, font=f, fill=col + (int(255 * a),), stroke_width=8, stroke_fill=(0, 0, 0, int(255 * a)))
        y += f.size * 1.2

def word_caption(img, text, start, end, t):
    words = text.split()
    tot = sum(len(w_) + 2 for w_ in words)
    tt = start; cur = words[-1]; idx = len(words) - 1
    for i, w_ in enumerate(words):
        dd = (end - start) * (len(w_) + 2) / tot
        if tt <= t < tt + dd:
            cur = w_; idx = i; break
        tt += dd
    d = ImageDraw.Draw(img)
    sz = 150 if len(cur) < 8 else (120 if len(cur) < 11 else 100)
    f = font(sz)
    w0 = cur.upper()
    tw = d.textlength(w0, font=f)
    col = (255, 220, 40) if idx % 3 == 0 else (255, 255, 255)
    d.text((W / 2 - tw / 2, 1420 - sz * 0.6), w0, font=f, fill=col, stroke_width=12, stroke_fill=(0, 0, 0))

def end_card(img, title, k):
    img.alpha_composite(Image.new("RGBA", (W, H), (8, 6, 12, 255)))
    d = ImageDraw.Draw(img)
    f = font(120 if len(title) < 10 else 100)
    words = title.split() if len(title) > 9 else [title]
    y = 720
    for wd in words:
        tw = d.textlength(wd, font=f)
        d.text((W / 2 - tw / 2, y), wd, font=f, fill=(int(140 * k), int(230 * k), int(110 * k)), stroke_width=6, stroke_fill=(0, 0, 0))
        y += 140
    f2 = font(80)
    k2 = clamp((k - 0.5) * 2)
    tw = d.textlength("PART 2?", font=f2)
    d.text((W / 2 - tw / 2, y + 60), "PART 2?", font=f2, fill=(int(255 * k2), int(255 * k2), int(255 * k2)), stroke_width=5, stroke_fill=(0, 0, 0))

def frame(sc, i):
    global VIG
    if VIG is None:
        VIG = vignette(0.65)
    t = i / FPS
    random.seed(i * 7919 + sum(map(ord, sc["sid"])))
    img = Image.new("RGBA", (W, H), (0, 0, 0, 255))
    end_t = sc["L"][-1][1] + 0.4 if sc["last"] else 1e9
    cam = SCENE_FN[sc["story"]][sc["sid"]](img, min(t, end_t), sc["T"], sc["L"]) or {}
    z = cam.get("zoom", 1.0); fx = cam.get("fx", W / 2); fy = cam.get("fy", H / 2)
    sh = cam.get("shake", 0)
    if sh:
        fx += random.uniform(-sh, sh); fy += random.uniform(-sh, sh)
    if z != 1.0 or sh:
        cw, ch = W / z, H / z
        x0 = clamp(fx - cw / 2, 0, W - cw); y0 = clamp(fy - ch / 2, 0, H - ch)
        img = img.resize((W, H), Image.BILINEAR, box=(x0, y0, x0 + cw, y0 + ch))
    if cam.get("sepia"):
        g = ImageOps.grayscale(img.convert("RGB"))
        img = ImageOps.colorize(g, (40, 25, 15), (250, 225, 180)).convert("RGBA")
    img.alpha_composite(VIG)
    ST = STORIES[sc["story"]]
    if sc["first"] and t < 3.6:
        if "end_q" in ST:
            hook_banner2(img, ST, 1 - clamp((t - 3.2) / 0.4))
        else:
            hook_banner(img, ST["hook"], 1 - clamp((t - 3.2) / 0.4))
    for li, (s, e) in enumerate(sc["L"]):
        if ST.get("caps") == "word" and s - 0.05 <= t < e + 0.15:
            word_caption(img, sc["items"][li]["text"], s, e, t)
            break
        if ST.get("caps") != "word" and s - 0.05 <= t < e + 0.25:
            ch = chunks(sc["items"][li]["text"], s, e)
            g = ch[-1][2]
            for cs, ce, gg in ch:
                if cs <= t < ce:
                    g = gg; break
            caption(img, g, y=1500)
            break
    if sc["last"] and t > end_t:
        k = clamp((t - end_t) / 0.5)
        if k < 1:
            img.alpha_composite(Image.new("RGBA", (W, H), (0, 0, 0, int(255 * k))))
        else:
            if "end_q" in ST:
                end_card2(img, ST, clamp((t - end_t - 0.5) / 0.7))
            else:
                end_card(img, ST["title"], clamp((t - end_t - 0.5) / 0.7))
    fin = clamp(t / 0.2); fout = clamp((sc["T"] - t) / 0.15)
    a = min(fin, fout)
    if a < 1:
        img.alpha_composite(Image.new("RGBA", (W, H), (0, 0, 0, int(255 * (1 - a)))))
    return img.convert("RGB")

def render_scene(sc):
    d = f"parts_{sc['story']}"
    os.makedirs(d, exist_ok=True)
    tmp = f"{d}/{sc['sid']}.tmp.mp4"; out = f"{d}/{sc['sid']}.mp4"
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                          "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20",
                          "-pix_fmt", "yuv420p", "-r", str(FPS), tmp], stdin=subprocess.PIPE)
    for i in range(sc["n"]):
        p.stdin.write(frame(sc, i).tobytes())
    p.stdin.close()
    if p.wait() == 0:
        os.replace(tmp, out)
    return f"{sc['story']}/{sc['sid']}"

if __name__ == "__main__":
    mode = sys.argv[1]
    if mode == "test":
        os.makedirs("test", exist_ok=True)
        tls = {}
        for arg in sys.argv[2:]:
            st, rest = arg.split("/")
            sid, tt = rest.split("@")
            if st not in tls:
                tls[st] = timeline(st)
            sc = [s for s in tls[st] if s["sid"] == sid][0]
            if tt.startswith("L"):
                li, frac = tt[1:].split(":")
                s, e = sc["L"][int(li)]
                tt = s + (e - s) * float(frac)
            frame(sc, int(float(tt) * FPS)).save(f"test/{st}_{sid}_{float(tt):.2f}.png")
    elif mode == "all":
        from multiprocessing import Pool
        stories = sys.argv[2:] or ORDER
        todo = []
        for st in stories:
            tl = timeline(st)
            json.dump([dict(sid=s["sid"], T=s["T"], L=s["L"], files=[v["file"] for v in s["items"]]) for s in tl],
                      open(f"timeline_{st}.json", "w"), indent=1)
            todo += tl
        todo.sort(key=lambda s: -s["n"])
        with Pool(int(os.environ.get("NPROC", 2))) as pool:
            for r in pool.imap_unordered(render_scene, todo):
                print("done", r, flush=True)
