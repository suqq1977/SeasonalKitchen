# -*- coding: utf-8 -*-
"""Encode captured frames into the full MP4 (all endings) and a GIF preview."""
import json
import os
import shutil
import subprocess
import sys

TMP = r"C:\Users\17919\Desktop\新建文件夹\rec_tmp"
DOCS = r"F:\hellohuawei\SeasonalKitchen\docs"
sys.path.insert(0, r"C:\Users\17919\Desktop\新建文件夹\rec_deps")
import imageio_ffmpeg  # noqa: E402

FFMPEG = imageio_ffmpeg.get_ffmpeg_exe()

with open(os.path.join(TMP, "events.json"), encoding="utf-8") as f:
    meta = json.load(f)
frames = meta["frames"]
events = meta["events"]
ts = [fr["t"] for fr in frames]
print("frames", len(frames), "first", ts[0], "last", ts[-1])
deltas = [b - a for a, b in zip(ts, ts[1:]) if 0.2 < b - a < 4]
deltas.sort()
median = deltas[len(deltas) // 2]
fps = max(0.5, min(4.0, round(1.0 / median, 2)))
print("median delta %.2f -> fps %s" % (median, fps))

# ---------- MP4: every frame, real-ish timing ----------
mp4_dir = os.path.join(TMP, "mp4frames")
shutil.rmtree(mp4_dir, ignore_errors=True)
os.makedirs(mp4_dir)
for i, fr in enumerate(frames):
    shutil.copyfile(fr["path"], os.path.join(mp4_dir, "frame_%05d.jpg" % i))
mp4 = os.path.join(DOCS, "demo_all_endings.mp4")
cmd = [FFMPEG, "-y", "-framerate", str(fps), "-i", os.path.join(mp4_dir, "frame_%05d.jpg"),
       "-vf", "scale=540:-2,format=yuv420p", "-c:v", "libx264", "-preset", "medium",
       "-crf", "24", "-r", "30", "-movflags", "+faststart", mp4]
subprocess.run(cmd, check=True, capture_output=True)
print("mp4", round(os.path.getsize(mp4) / 1024 / 1024, 2), "MB")

# ---------- GIF: sampled + all ending pages ----------
sel = []
end_windows = []
for k, v in events.items():
    end_windows.append((v, v + 2.6))
# evenly sample: ~90 frames
span = ts[-1] - ts[0]
step = span / 80.0
next_t = ts[0] + 1.0
for fr in frames:
    t = fr["t"]
    if t >= next_t:
        sel.append(fr)
        next_t += step
for a, b in end_windows:
    for fr in frames:
        if a - 0.3 <= fr["t"] <= b and fr not in sel:
            sel.append(fr)
sel = sorted(sel, key=lambda x: x["t"])
# cap length: drop evenly from the plain samples if too many
print("gif frames", len(sel))
gif_dir = os.path.join(TMP, "gifframes")
shutil.rmtree(gif_dir, ignore_errors=True)
os.makedirs(gif_dir)
for i, fr in enumerate(sel):
    shutil.copyfile(fr["path"], os.path.join(gif_dir, "g_%04d.jpg" % i))
pal = os.path.join(TMP, "palette.png")
subprocess.run([FFMPEG, "-y", "-framerate", "2", "-i", os.path.join(gif_dir, "g_%04d.jpg"),
                "-vf", "scale=360:-2,palettegen=max_colors=128", pal], check=True, capture_output=True)
gif = os.path.join(DOCS, "demo.gif")
subprocess.run([FFMPEG, "-y", "-framerate", "2", "-i", os.path.join(gif_dir, "g_%04d.jpg"),
                "-i", pal, "-lavfi", "scale=360:-2[x];[x][1:v]paletteuse=dither=bayer",
                "-loop", "0", gif], check=True, capture_output=True)
print("gif", round(os.path.getsize(gif) / 1024 / 1024, 2), "MB,", len(sel), "frames")
print("end windows", end_windows)
