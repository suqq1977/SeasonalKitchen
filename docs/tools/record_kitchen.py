# -*- coding: utf-8 -*-
"""Record a full play-through of Deep Space Echo into frames for the README GIF."""
import json
import os
import re
import subprocess
import time

HDC = r"E:\huawei\DevEco Studio\sdk\default\openharmony\toolchains\hdc.exe"
HAP = r"F:\hellohuawei\SeasonalKitchen\entry\build\default\outputs\default\entry-default-unsigned.hap"
PKG = "com.example.seasonalkitchen"
LAYOUT = r"C:\Users\17919\Desktop\新建文件夹\kitchen_tmp\layout.json"
FRAMES = r"C:\Users\17919\Desktop\新建文件夹\kitchen_tmp\frames"
os.makedirs(FRAMES, exist_ok=True)


def sh(args):
    return subprocess.run([HDC] + args, capture_output=True, text=True, encoding="utf-8", errors="ignore")


def dump_nodes():
    sh(["shell", "uitest dumpLayout -p /data/local/tmp/layout.json"])
    sh(["file", "recv", "/data/local/tmp/layout.json", LAYOUT])
    with open(LAYOUT, encoding="utf-8") as f:
        root = json.load(f)
    out = []

    def walk(node):
        a = node.get("attributes", {})
        t = a.get("text", "")
        if t:
            out.append((a.get("type", ""), t, a.get("bounds", "")))
        for c in node.get("children", []):
            walk(c)

    walk(root)
    return out


def center(bounds):
    m = re.findall(r"-?\d+", bounds)
    x1, y1, x2, y2 = map(int, m[:4])
    return ((x1 + x2) // 2, (y1 + y2) // 2)


def tap(text):
    nodes = dump_nodes()
    hits = [n for n in nodes if text in n[1]]
    tries = 0
    while not hits and tries < 2:
        sh(["shell", "uitest uiInput swipe 630 2100 630 1000"])
        time.sleep(0.9)
        nodes = dump_nodes()
        hits = [n for n in nodes if text in n[1]]
        tries += 1
    if not hits:
        print("MISS", text)
        return False
    c = center(hits[0][2])
    sh(["shell", "uitest uiInput click %d %d" % (c[0], c[1])])
    time.sleep(1.3)
    return True


def frame(idx):
    sh(["shell", "snapshot_display -f /data/local/tmp/frame.jpeg"])
    sh(["file", "recv", "/data/local/tmp/frame.jpeg", os.path.join(FRAMES, "f%03d.jpeg" % idx)])


def main():
    sh(["shell", "aa force-stop " + PKG])
    sh(["uninstall", PKG])
    time.sleep(1)
    sh(["install", HAP])
    time.sleep(2)
    sh(["shell", "aa start -a EntryAbility -b " + PKG])
    time.sleep(6)

    idx = 0
    frame(idx)
    steps = [
        '重新开张', '先翻奶奶的食记本', '去看看老灶', '回店里准备开张',
        '和奶奶一起做青团', '把蒸笼端上柜台', '按食记做一次春饼', '回到店里',
        '决定后厨的灶台留不留', '留下老灶', '去和父亲谈谈租店的事', '答应他',
        '入夏', '学做夏至凉面', '回到店里', '接待来探店的美食博主', '婉拒',
        '和外卖平台经理谈谈', '不接外卖', '入秋', '跟奶奶学做月饼',
        '把木模擦干净收好', '见一位想加盟的投资人', '直接拒绝',
        '陪奶奶去医院复查', '留下来陪她把检查做完', '入冬', '熬一锅腊八粥',
        '把粥分给街坊', '包冬至的饺子', '把饺子下锅', '大寒到了', '写下《四时食记》'
    ]
    for text in steps:
        if tap(text):
            idx += 1
            frame(idx)
    print("frames", idx + 1)


main()
