# -*- coding: utf-8 -*-
import glob
import os

from PIL import Image

src = r"C:\Users\17919\Desktop\新建文件夹\kitchen_tmp\frames"
out = r"F:\hellohuawei\SeasonalKitchen\docs\demo.gif"
os.makedirs(os.path.dirname(out), exist_ok=True)

files = sorted(glob.glob(os.path.join(src, "*.jpeg")))
frames = []
for f in files:
    im = Image.open(f).convert("RGB")
    w = 420
    h = int(im.size[1] * w / im.size[0])
    frames.append(im.resize((w, h), Image.LANCZOS).quantize(colors=128, method=Image.MEDIANCUT))

durations = [900] * len(frames)
durations[0] = 1600
durations[-1] = 2600
frames[0].save(out, save_all=True, append_images=frames[1:], duration=durations, loop=0, optimize=True)
print("saved", out, round(os.path.getsize(out) / 1024 / 1024, 2), "MB,", len(frames), "frames")
