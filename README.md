# roblox_videos

Short vertical (9:16) animated story videos in a blocky style, narrated in English.

- `engine/` — Python renderer: `zstories.py` (scripts), `ztts.py` (voice), `zscenes.py` (scenes), `zrender.py` (video), `zaudio.py` (soundtrack).
- `videos/` — finished MP4s, served publicly for upload.
- `setup.sh` — installs the voice model.

Pipeline (run inside `engine/`): `python3 ztts.py ID` → `python3 zrender.py all ID` → `python3 zaudio.py ID` → concat parts + audio with ffmpeg.
