# -*- coding: utf-8 -*-
"""Small uitest driver: tap:<text> / btn:<text> / shot:<name> / sleep:<n> / back / scroll."""
import json
import os
import re
import subprocess
import sys
import time

HDC = r"E:\huawei\DevEco Studio\sdk\default\openharmony\toolchains\hdc.exe"
LAYOUT = r"C:\Users\17919\Desktop\新建文件夹\kitchen_tmp\layout.json"
SHOTS = r"C:\Users\17919\Desktop\新建文件夹\kitchen_tmp\shots"
os.makedirs(SHOTS, exist_ok=True)
os.makedirs(os.path.dirname(LAYOUT), exist_ok=True)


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
    if len(m) < 4:
        return None
    x1, y1, x2, y2 = map(int, m[:4])
    return ((x1 + x2) // 2, (y1 + y2) // 2)


def shot(name):
    sh(["shell", "snapshot_display -f /data/local/tmp/%s.jpeg" % name])
    sh(["file", "recv", "/data/local/tmp/%s.jpeg" % name, os.path.join(SHOTS, name + ".jpeg")])


def find(text, button=False, scroll_tries=2):
    nodes = dump_nodes()
    hits = [n for n in nodes if text in n[1] and (n[0] == "Button" if button else True)]
    if not hits:
        hits = [n for n in nodes if text in n[1]]
    tries = 0
    while not hits and tries < scroll_tries:
        sh(["shell", "uitest uiInput swipe 630 2100 630 1000"])
        time.sleep(0.9)
        nodes = dump_nodes()
        hits = [n for n in nodes if text in n[1]]
        tries += 1
    return hits, nodes


def main():
    for step in sys.argv[1:]:
        kind, _, arg = step.partition(":")
        if kind == "sleep":
            time.sleep(float(arg))
        elif kind == "shot":
            shot(arg)
            print("shot", arg)
        elif kind in ("tap", "btn"):
            hits, nodes = find(arg, button=(kind == "btn"))
            if not hits:
                print("NOT FOUND:", arg, "|", [n[1][:14] for n in nodes][:12])
                continue
            c = center(hits[0][2])
            sh(["shell", "uitest uiInput click %d %d" % (c[0], c[1])])
            print(kind, arg, "->", hits[0][1][:24], c)
            time.sleep(1.4)
        elif kind == "back":
            sh(["shell", "uitest uiInput keyEvent Back"])
            time.sleep(1.4)
            print("back")
        elif kind == "scroll":
            sh(["shell", "uitest uiInput swipe 630 2100 630 900"])
            time.sleep(1.0)
            print("scroll")


main()
