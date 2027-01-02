import json, sys, numpy as np, soundfile as sf
from zstories import STORIES, ORDER

SR = 24000
rng = np.random.default_rng(7)

def lowpass(x, n):
    return np.convolve(x, np.ones(n) / n, mode="same")

def add(buf, y, t0, vol=1.0):
    j = int(t0 * SR)
    if j >= len(buf) or j < 0:
        return
    y = y[:len(buf) - j]
    buf[j:j + len(y)] += y * vol

def tt(dur):
    return np.arange(int(dur * SR)) / SR

def groan(dur=2.2):
    t = tt(dur)
    f = 85 + 25 * np.sin(2 * np.pi * 0.8 * t) + 10 * np.sin(2 * np.pi * 5.3 * t)
    ph = 2 * np.pi * np.cumsum(f) / SR
    y = np.sign(np.sin(ph)) * 0.5 + np.sin(ph * 2) * 0.3 + rng.standard_normal(len(t)) * 0.15
    y = lowpass(y, 14)
    env = np.sin(np.pi * t / dur) ** 0.7 * (0.7 + 0.3 * np.sin(2 * np.pi * 3 * t))
    return y * env

def crack():
    t = tt(0.5)
    y = rng.standard_normal(len(t)) * np.exp(-t / 0.05)
    y += np.sin(2 * np.pi * 120 * t) * np.exp(-t / 0.12) * 0.8
    return lowpass(y, 3)

def heartbeat(n=6, gap=0.75):
    out = np.zeros(int((n * gap + 0.5) * SR))
    for i in range(n):
        for k, off in enumerate((0, 0.18)):
            t = tt(0.25)
            y = np.sin(2 * np.pi * 52 * t) * np.exp(-t / 0.06) * (1.0 if k == 0 else 0.7)
            add(out, y, i * gap + off)
    return out

def sting():
    t = tt(3.0)
    y = np.zeros(len(t))
    for f in (110, 116.5, 155.6, 233, 246.9):
        y += np.sin(2 * np.pi * f * t + np.sin(2 * np.pi * 4 * t) * 0.5)
    y += lowpass(rng.standard_normal(len(t)), 6) * 1.2
    env = np.minimum(t / 0.03, 1) * np.exp(-t / 1.1)
    hit = np.sin(2 * np.pi * 45 * t) * np.exp(-t / 0.35) * 3
    return (y * env + hit) / 3

def knock(n=3):
    out = np.zeros(int(1.6 * SR))
    for i in range(n):
        t = tt(0.2)
        y = np.sin(2 * np.pi * 180 * t) * np.exp(-t / 0.03) + rng.standard_normal(len(t)) * np.exp(-t / 0.01) * 0.6
        add(out, y, i * 0.32)
    return out

def cough():
    out = np.zeros(int(1.2 * SR))
    for i in range(3):
        t = tt(0.22)
        y = lowpass(rng.standard_normal(len(t)), 5) * np.exp(-t / 0.07) * np.minimum(t / 0.01, 1)
        add(out, y, i * 0.28, 0.8)
    return out

def creak():
    t = tt(1.4)
    fr = 300 + 120 * np.sin(2 * np.pi * 2.1 * t) + 60 * np.sin(2 * np.pi * 9 * t)
    ph = 2 * np.cumsum(fr) * np.pi / SR
    y = np.sign(np.sin(ph)) * 0.3 + np.sin(ph * 2) * 0.3
    return lowpass(y * np.sin(np.pi * t / 1.4), 6)

def hiss():
    t = tt(3.0)
    y = rng.standard_normal(len(t)) * 0.6
    y = y - lowpass(y, 8)
    return y * np.minimum(t / 0.1, 1) * np.exp(-t / 2)

def steps(n=14, gap=0.22):
    out = np.zeros(int((n * gap + 0.3) * SR))
    for i in range(n):
        m = int(0.06 * SR)
        add(out, rng.standard_normal(m) * np.exp(-np.arange(m) / (0.012 * SR)), i * gap, 0.7)
    return out

def birds():
    out = np.zeros(int(4 * SR))
    for i in range(7):
        t = tt(0.18)
        f = 2800 + 900 * np.sin(2 * np.pi * 14 * t)
        y = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.sin(np.pi * t / 0.18)
        add(out, y, 0.2 + i * 0.5 + rng.uniform(0, 0.2), 0.25)
    return out

def tick(n=6):
    out = np.zeros(int((n + 0.5) * SR))
    for i in range(n):
        t = tt(0.05)
        add(out, np.sin(2 * np.pi * 2000 * t) * np.exp(-t / 0.008), i * 0.5)
    return out

def bells(n=10, gap=0.16):
    out = np.zeros(int((n * gap + 1.2) * SR))
    for i in range(n):
        t = tt(0.9)
        f = 2350 * (1.0 if i % 2 == 0 else 1.122)
        y = (np.sin(2 * np.pi * f * t) + 0.5 * np.sin(2 * np.pi * f * 2.76 * t)) * np.exp(-t / 0.18)
        y += rng.standard_normal(len(t)) * np.exp(-t / 0.02) * 0.3
        add(out, y, i * gap + rng.uniform(0, 0.03), 0.5)
    return out

def paper():
    t = tt(0.7)
    y = rng.standard_normal(len(t)); y = y - lowpass(y, 4)
    return y * (0.5 + 0.5 * np.abs(np.sin(2 * np.pi * 7 * t))) * np.sin(np.pi * t / 0.7)

def doorbell():
    out = np.zeros(int(2.4 * SR))
    for i, f in enumerate((659.25, 523.25)):
        t = tt(1.6)
        add(out, (np.sin(2 * np.pi * f * t) + 0.3 * np.sin(2 * np.pi * f * 3 * t)) * np.exp(-t / 0.6), i * 0.55)
    return out

def cheer():
    t = tt(2.2)
    y = lowpass(rng.standard_normal(len(t)), 3) * 0.6
    f = 900 + 300 * np.sin(2 * np.pi * 1.5 * t)
    y += 0.35 * np.sin(2 * np.pi * np.cumsum(f) / SR)
    return y * np.minimum(t / 0.05, 1) * np.exp(-t / 1.0)

def ding():
    t = tt(2.0)
    return (np.sin(2 * np.pi * 880 * t) + 0.5 * np.sin(2 * np.pi * 1760 * t) + 0.2 * np.sin(2 * np.pi * 2640 * t)) * np.exp(-t / 0.7) * np.minimum(t / 0.005, 1)

def hum(dur=3.0):
    t = tt(dur)
    y = np.sign(np.sin(2 * np.pi * 100 * t)) * 0.3 + np.sin(2 * np.pi * 200 * t) * 0.4
    flick = (np.sin(2 * np.pi * 7 * t) > -0.6).astype(float) * 0.7 + 0.3
    return lowpass(y, 6) * flick * np.sin(np.pi * t / dur) ** 0.5

SFX = dict(ding=(ding, 0.35), hum=(hum, 0.18), groan=(groan, 0.35), crack=(crack, 0.6), heartbeat=(heartbeat, 0.7), sting=(sting, 0.55), knock=(knock, 0.6),
           cough=(cough, 0.5), creak=(creak, 0.25), hiss=(hiss, 0.2), steps=(steps, 0.3), birds=(birds, 1.0), tick=(tick, 0.25),
           bells=(bells, 0.35), paper=(paper, 0.3), doorbell=(doorbell, 0.5), cheer=(cheer, 0.3))

def note(freq, dur=2.5):
    t = tt(dur)
    y = (np.sin(2 * np.pi * freq * t) * np.exp(-t / 0.9) + 0.4 * np.sin(2 * np.pi * freq * 2.0 * t) * np.exp(-t / 0.4)
         + 0.15 * np.sin(2 * np.pi * freq * 5.4 * t) * np.exp(-t / 0.12))
    return y * np.minimum(t / 0.003, 1)

def build(sid):
    st = STORIES[sid]
    tl = json.load(open(f"timeline_{sid}.json"))
    total = sum(s["T"] for s in tl)
    N = int(total * SR) + SR
    vo = np.zeros(N); mus = np.zeros(N); sfx = np.zeros(N)
    starts = {}; acc = 0.0; S = {}
    for s in tl:
        starts[s["sid"]] = acc; S[s["sid"]] = s
        for (a, b), f in zip(s["L"], s["files"]):
            x, _ = sf.read(f)
            add(vo, x, acc + a)
        acc += s["T"]
    t = np.arange(N) / SR
    # dark drone + wind for all
    pad = np.zeros(N)
    root = 55 if st["music"] in ("sad", "warm", "piano") else 49
    for mult, amp in ((1, 1.0), (1.5, 0.5), (2, 0.5), (2.38 if st["music"] == "sad" else (2.52 if st["music"] == "warm" else 2.12), 0.3)):
        f = root * mult
        pad += amp * np.sin(2 * np.pi * f * t + np.sin(2 * np.pi * 0.07 * t) * 2) * (0.75 + 0.25 * np.sin(2 * np.pi * 0.11 * t + f))
    wind = lowpass(rng.standard_normal(N), 400) * 6 * (0.6 + 0.4 * np.sin(2 * np.pi * 0.05 * t))
    mus += pad * 0.04 + wind * 0.05
    if st["music"] == "sad":
        mel = [0, 3, 7, 12, 10, 7, 3, 5, 3, 0, -2, 0, None, 3, 7, 8, 7, 5, 3, 2, 0, None, None, None]
        tt0 = 0.4; i = 0
        while tt0 < total - 3:
            m = mel[i % len(mel)]
            if m is not None:
                add(mus, note(440 * 2 ** (m / 12)), tt0, 0.06)
            tt0 += 0.62; i += 1
    elif st["music"] == "mystery":
        # slow music-box arpeggio in minor, bell-like, with a soft low pulse
        mel = [0, 7, 12, 15, 14, 12, 7, 3, 2, 7, 11, 14, 12, 7, 3, None]
        tt0 = 0.4; i = 0
        while tt0 < total - 3:
            m = mel[i % len(mel)]
            if m is not None:
                y = note(659.25 * 2 ** (m / 12) / 2, 1.4)
                add(mus, y * np.exp(-tt(1.4)[:len(y)] / 0.5), tt0, 0.05)
            if i % 8 == 0:
                d = tt(1.2)
                add(mus, np.sin(2 * np.pi * 55 * d) * np.exp(-d / 0.5) * np.minimum(d / 0.02, 1), tt0, 0.12)
            tt0 += 0.38; i += 1
    elif st["music"] == "eerie":
        # detuned slow music box in a whole-tone scale (elevator music gone wrong) + low throb
        mel = [0, 4, 8, 6, 2, None, 10, 6, 4, 8, 2, None, 0, 6, 10, 8, None, None]
        tt0 = 0.4; i = 0
        while tt0 < total - 3:
            m = mel[i % len(mel)]
            if m is not None:
                f0 = 587.33 * 2 ** (m / 12) / 2
                y = note(f0, 1.6) + 0.6 * note(f0 * 1.012, 1.6)
                add(mus, y * np.exp(-tt(1.6)[:len(y)] / 0.6), tt0, 0.035)
            if i % 6 == 0:
                d = tt(1.6)
                add(mus, np.sin(2 * np.pi * 46 * d) * np.exp(-d / 0.7) * np.minimum(d / 0.05, 1), tt0, 0.13)
            tt0 += 0.46; i += 1
    elif st["music"] == "warm":
        # gentle major celesta waltz (original), soft sleigh shaker, warm low pad
        mel = [7, 4, 0, 4, 7, 12, 11, 7, 9, 5, 2, 5, 9, 14, 12, None, 7, 4, 0, 4, 7, 12, 14, 12, 11, 7, 2, 5, 4, 0, None, None]
        bass = [0, None, None, 5, None, None, 7, None, None, 0, None, None]
        tt0 = 0.35; i = 0
        while tt0 < total - 3:
            m = mel[i % len(mel)]
            if m is not None:
                y = note(523.25 * 2 ** (m / 12), 1.0)
                add(mus, y * np.exp(-tt(1.0)[:len(y)] / 0.35), tt0, 0.045)
            b = bass[i % len(bass)]
            if b is not None:
                d = tt(1.2); f = 130.81 * 2 ** (b / 12) / 2
                add(mus, np.sin(2 * np.pi * f * d) * np.exp(-d / 0.5) * np.minimum(d / 0.02, 1), tt0, 0.10)
            if i % 3 != 0:
                m2 = int(0.05 * SR)
                y2 = rng.standard_normal(m2); y2 = y2 - lowpass(y2, 3)
                add(mus, y2 * np.exp(-np.arange(m2) / (0.01 * SR)), tt0, 0.03)
            tt0 += 0.34; i += 1
    elif st["music"] == "mystic":
        # original shimmering arpeggio in a phrygian-dominant scale, soft frame-drum pulse
        mel = [0, 4, 7, 8, 7, 4, 1, 0, None, 4, 5, 7, 10, 8, 7, None, 12, 10, 8, 7, 5, 4, 1, None]
        drum = [1, None, 0, None, 0, 1, 0, None]
        tt0 = 0.35; i = 0
        while tt0 < total - 3:
            m = mel[i % len(mel)]
            if m is not None:
                y = note(293.66 * 2 ** (m / 12), 1.2)
                add(mus, y * np.exp(-tt(1.2)[:len(y)] / 0.45), tt0, 0.05)
                y2 = note(293.66 * 2 * 2 ** (m / 12), 0.5)
                add(mus, y2 * np.exp(-tt(0.5)[:len(y2)] / 0.15), tt0 + 0.02, 0.015)
            dr = drum[i % len(drum)]
            if dr is not None:
                d = tt(0.35); f = 90 if dr else 140
                add(mus, np.sin(2 * np.pi * f * d * (1 - 0.3 * d)) * np.exp(-d / 0.09) * np.minimum(d / 0.004, 1), tt0, 0.10 if dr else 0.05)
            tt0 += 0.31; i += 1
    elif st["music"] == "bouncy":
        # original upbeat school jingle: major-key marimba hops, light kick on beats, offbeat clap
        mel = [0, 4, 7, 4, 9, 7, 4, None, 2, 5, 9, 5, 7, None, 4, 2, 0, 4, 7, 12, 11, 7, 9, None, 7, 5, 4, 2, 0, None, None, None]
        tt0 = 0.3; i = 0
        while tt0 < total - 3:
            m = mel[i % len(mel)]
            if m is not None:
                y = note(523.25 * 2 ** (m / 12), 0.5)
                add(mus, y * np.exp(-tt(0.5)[:len(y)] / 0.1), tt0, 0.05)
            if i % 2 == 0:
                d = tt(0.25)
                add(mus, np.sin(2 * np.pi * 70 * d * (1 - 0.5 * d)) * np.exp(-d / 0.06) * np.minimum(d / 0.003, 1), tt0, 0.14)
            else:
                m2 = int(0.04 * SR)
                y2 = rng.standard_normal(m2); y2 = y2 - lowpass(y2, 4)
                add(mus, y2 * np.exp(-np.arange(m2) / (0.008 * SR)), tt0, 0.035)
            tt0 += 0.24; i += 1
    elif st["music"] == "soft":
        # original tender music box over a warm sustained pad (F major, slow), for bittersweet stories
        mel = [0, None, 4, None, 7, None, 9, 7, 4, None, None, None, 5, None, 9, None, 12, None, 11, 9, 7, None, None, None]
        chords = [(0, 4, 7), (5, 9, 12), (-3, 0, 4), (-5, -1, 2)]
        tt0 = 0.4; i = 0
        while tt0 < total - 3:
            m = mel[i % len(mel)]
            if m is not None:
                y = note(698.46 * 2 ** (m / 12), 1.8)
                add(mus, y * np.exp(-tt(1.8)[:len(y)] / 0.7), tt0, 0.035)
            if i % 12 == 0:
                ch = chords[(i // 12) % 4]
                d = tt(5.0)
                env = np.minimum(d / 1.0, 1) * np.exp(-d / 3.0)
                y = sum(np.sin(2 * np.pi * 174.61 * 2 ** (c / 12) * d) for c in ch) / 3
                add(mus, y * env, tt0, 0.06)
            tt0 += 0.4; i += 1
    elif st["music"] == "sparkle":
        # original eerie-sparkle: glassy celesta arpeggio in D minor with a bright major-7 shimmer, slow tick pulse (countdown feel)
        mel = [0, 7, 12, 15, 19, 15, 12, 7, 2, 9, 14, 17, 21, 17, 14, None, -2, 5, 10, 14, 17, 14, 10, 5, 0, 7, 11, 14, 19, None, None, None]
        tt0 = 0.35; i = 0
        while tt0 < total - 3:
            m = mel[i % len(mel)]
            if m is not None:
                y = note(587.33 * 2 ** (m / 12) / 2, 1.1)
                add(mus, y * np.exp(-tt(1.1)[:len(y)] / 0.3), tt0, 0.04)
                y2 = note(587.33 * 2 ** ((m + 12) / 12) / 2 * 1.006, 0.6)
                add(mus, y2 * np.exp(-tt(0.6)[:len(y2)] / 0.12), tt0 + 0.03, 0.012)
            if i % 4 == 0:
                m2 = int(0.03 * SR)
                y3 = rng.standard_normal(m2); y3 = y3 - lowpass(y3, 3)
                add(mus, y3 * np.exp(-np.arange(m2) / (0.004 * SR)), tt0, 0.05)
            if i % 16 == 0:
                d = tt(2.0)
                add(mus, np.sin(2 * np.pi * 73.4 * d) * np.exp(-d / 0.9) * np.minimum(d / 0.05, 1), tt0, 0.12)
            tt0 += 0.29; i += 1
    elif st["music"] == "hush":
        # original hushed folk: slow plucked dulcimer-like melody in E minor (dorian colour) over a soft clock-tick pulse
        mel = [0, None, 3, 5, 7, None, 5, 3, 2, None, None, None, 0, None, 3, 5, 9, None, 7, 5, 3, None, None, None]
        tt0 = 0.4; i = 0
        while tt0 < total - 3:
            m = mel[i % len(mel)]
            if m is not None:
                f0 = 329.63 * 2 ** (m / 12)
                y = note(f0, 1.6) + 0.35 * note(f0 * 2.003, 1.6)
                add(mus, y * np.exp(-tt(1.6)[:len(y)] / 0.55), tt0, 0.04)
            if i % 2 == 0:
                m2 = int(0.02 * SR)
                y3 = rng.standard_normal(m2); y3 = y3 - lowpass(y3, 3)
                add(mus, y3 * np.exp(-np.arange(m2) / (0.003 * SR)), tt0, 0.035)
            if i % 12 == 0:
                d = tt(3.0)
                add(mus, np.sin(2 * np.pi * 82.41 * d) * np.exp(-d / 1.2) * np.minimum(d / 0.2, 1), tt0, 0.09)
            tt0 += 0.42; i += 1
    elif st["music"] == "frost":
        # original frosty music box: high celesta-like melody in D minor, sparse glassy chimes, soft low bell every bar
        mel = [12, None, 15, 14, 12, None, 10, None, 9, None, 7, None, 9, 10, 12, None, 14, None, 12, 10, 9, None, None, None]
        tt0 = 0.4; i = 0
        while tt0 < total - 3:
            m = mel[i % len(mel)]
            if m is not None:
                f0 = 293.66 * 2 ** (m / 12)
                y = note(f0, 1.8)
                add(mus, y * np.exp(-tt(1.8)[:len(y)] / 0.7), tt0, 0.035)
            if i % 8 == 4:
                d = tt(1.2)
                add(mus, np.sin(2 * np.pi * 2349.3 * d) * np.exp(-d / 0.25) * np.minimum(d / 0.002, 1), tt0, 0.012)
            if i % 12 == 0:
                d = tt(3.5)
                add(mus, (np.sin(2 * np.pi * 73.42 * d) + 0.3 * np.sin(2 * np.pi * 146.8 * d)) * np.exp(-d / 1.4) * np.minimum(d / 0.05, 1), tt0, 0.1)
            tt0 += 0.38; i += 1
    elif st["music"] == "romance":
        # original romantic-tense: plucked harp-like arpeggio (A minor -> F -> C -> E7) over a soft heartbeat pulse
        prog = [(0, 3, 7), (-4, 0, 3), (3, 7, 10), (-1, 3, 6)]
        tt0 = 0.35; i = 0
        while tt0 < total - 3:
            ch = prog[(i // 6) % 4]
            j = i % 6
            m = ch[[0, 1, 2, 1, 2, 1][j]] + (12 if j in (2, 4) else 0)
            y = note(440.0 * 2 ** (m / 12) / 2, 1.4)
            add(mus, y * np.exp(-tt(1.4)[:len(y)] / 0.35), tt0, 0.045)
            if j == 0:
                for k_, off in ((0, 0.0), (1, 0.22)):   # heartbeat lub-dub
                    d = tt(0.35)
                    add(mus, np.sin(2 * np.pi * (58 if k_ == 0 else 52) * d) * np.exp(-d / 0.08), tt0 + off, 0.16 if k_ == 0 else 0.11)
            tt0 += 0.33; i += 1
    elif st["music"] == "piano":
        # soft original piano: slow major arpeggios (I-vi-IV-V in G), gentle and warm, no drums
        prog = [(0, 4, 7), (-3, 0, 4), (-7, -3, 0), (-5, -1, 2)]
        tt0 = 0.4; i = 0
        while tt0 < total - 3:
            ch = prog[(i // 8) % 4]
            j = i % 8
            pat = [0, 1, 2, 1, 2, 1, 0, 1]
            m = ch[pat[j]] + (12 if j in (2, 4) else 0)
            y = note(392.0 * 2 ** (m / 12) / 2, 2.2)
            add(mus, y * np.exp(-tt(2.2)[:len(y)] / 0.9), tt0, 0.05)
            if j == 0:
                d = tt(2.4); f = 98.0 * 2 ** (ch[0] / 12)
                add(mus, np.sin(2 * np.pi * f * d) * np.exp(-d / 1.0) * np.minimum(d / 0.02, 1), tt0, 0.09)
            tt0 += 0.42; i += 1
    elif st["music"] in ("light", "sneaky"):
        # plucked melody: "light" = bright major pentatonic, "sneaky" = minor pizzicato tiptoe
        if st["music"] == "light":
            mel = [0, 4, 7, 9, 12, 9, 7, 4, 2, 4, 7, None, 0, 4, 7, 12, 14, 12, 9, 7, None, 4, 2, None]
            step, base, vol, bass = 0.27, 523.25, 0.05, [0, None, 7, None, 5, None, 7, None]
        else:
            mel = [0, None, 3, None, 0, None, 7, 6, 0, None, 3, None, 10, None, 7, None]
            step, base, vol, bass = 0.3, 392.0, 0.055, [0, None, None, None, -2, None, None, None]
        tt0 = 0.35; i = 0
        while tt0 < total - 3:
            m = mel[i % len(mel)]
            if m is not None:
                y = note(base * 2 ** (m / 12), 0.6)
                add(mus, y * np.exp(-tt(0.6)[:len(y)] / 0.18), tt0, vol)
            b = bass[i % len(bass)]
            if b is not None:
                d = tt(0.5); f = 110 * 2 ** (b / 12) / 2
                add(mus, np.sin(2 * np.pi * f * d) * np.exp(-d / 0.2) * np.minimum(d / 0.01, 1), tt0, 0.12)
            tt0 += step; i += 1
    else:
        # low pulsing synth bass, horror style
        tt0 = 0.4; i = 0
        pat = [0, None, 0, None, 1, None, 0, None]
        while tt0 < total - 3:
            p = pat[i % len(pat)]
            if p is not None:
                d = tt(0.6)
                f = 55 * (2 ** ((p * 1) / 12))
                y = (np.sin(2 * np.pi * f * d) + 0.4 * np.sign(np.sin(2 * np.pi * f * d))) * np.exp(-d / 0.25) * np.minimum(d / 0.01, 1)
                add(mus, lowpass(y, 10), tt0, 0.14)
            tt0 += 0.4; i += 1
        # high eerie tone
        mus += np.sin(2 * np.pi * 880 * t + 3 * np.sin(2 * np.pi * 0.3 * t)) * 0.006
    for name, scn, li, off in st["sfx"]:
        fn, vol = SFX[name]
        add(sfx, fn(), starts[scn] + S[scn]["L"][li][0] + off, vol)
    envv = lowpass(np.abs(vo), 2400)
    duck = 1 - 0.45 * np.clip(envv / 0.03, 0, 1)
    mix = vo + mus * duck + sfx * (1 - 0.3 * np.clip(envv / 0.03, 0, 1))
    end = int(total * SR)
    mix = mix[:end]
    fo = int(1.5 * SR)
    mix[-fo:] *= np.linspace(1, 0, fo)
    mix /= max(1e-6, np.abs(mix).max()) / 0.89
    sf.write(f"audio_{sid}.wav", mix, SR)
    # report levels
    vrms = np.sqrt((vo[:end] ** 2).mean());
    print(sid, round(total, 1), "peak-normalised")

if __name__ == "__main__":
    for sid in (sys.argv[1:] or ORDER):
        build(sid)
