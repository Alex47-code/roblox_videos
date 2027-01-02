import json, os, sys, numpy as np, soundfile as sf
sys.path.insert(0, os.path.dirname(__file__))
from zstories import STORIES, ORDER
from kokoro_onnx import Kokoro
k = Kokoro("/home/claude/tts/kokoro.onnx", "/home/claude/tts/voices.bin")
for sid in (sys.argv[1:] or ORDER):
    st = STORIES[sid]
    os.makedirs(f"vo_{sid}", exist_ok=True)
    out = []
    for scn, lines in st["scenes"]:
        for i, l in enumerate(lines):
            lv = st.get("line_voice", {}).get(f"{scn}_{i}")
            s, sr = k.create(l, voice=lv[0] if lv else st["voice"], speed=lv[1] if lv else st.get("speed", 1.08), lang="en-us")
            a = np.abs(s); idx = np.where(a > 0.01)[0]
            s = s[max(0, idx[0] - 1200):min(len(s), idx[-1] + 2400)]
            fn = f"vo_{sid}/{scn}_{i}.wav"; sf.write(fn, s, sr)
            out.append(dict(scene=scn, i=i, text=l, file=fn, dur=len(s) / sr))
    json.dump(out, open(f"vo_{sid}.json", "w"), indent=1)
    print(sid, round(sum(o["dur"] for o in out), 1), flush=True)
