"""Join rendered scene parts + soundtrack into the final Short, with the series cover as the first 2 frames
(so Buffer's thumbnailOffset=0 shows the cover on Instagram/TikTok). Audio is delayed by the same 2 frames.
Usage: python3 assemble.py STORY_ID COVER.jpg OUT.mp4
"""
import json, os, subprocess, sys
sid, cover, out = sys.argv[1:4]
tl = json.load(open(f"timeline_{sid}.json"))
d = f"parts_{sid}"
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-loop", "1", "-i", cover, "-frames:v", "2", "-r", "30",
                "-vf", "scale=1080:1920,format=yuv420p", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", f"{d}/_cover.mp4"], check=True)
with open(f"{d}/_list.txt", "w") as f:
    f.write(f"file '_cover.mp4'\n")
    for s in tl:
        f.write(f"file '{s['sid']}.mp4'\n")
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", f"{d}/_list.txt", "-c", "copy", f"{d}/_video.mp4"], check=True)
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", f"{d}/_video.mp4", "-i", f"audio_{sid}.wav",
                "-filter_complex", "[1:a]adelay=67|67,apad[a]", "-map", "0:v", "-map", "[a]", "-shortest",
                "-c:v", "copy", "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", out], check=True)
print(out, subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration,size", "-of", "csv=p=0", out], capture_output=True, text=True).stdout.strip())
