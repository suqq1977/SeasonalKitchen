# -*- coding: utf-8 -*-
"""Drive the app through all five endings while a capture thread records frames."""
import json
import os
import re
import subprocess
import threading
import time

HDC = r"E:\huawei\DevEco Studio\sdk\default\openharmony\toolchains\hdc.exe"
TMP = r"C:\Users\17919\Desktop\新建文件夹\rec_tmp"
FRAMES = os.path.join(TMP, "frames")
LAYOUT = os.path.join(TMP, "layout.json")
LOG = os.path.join(TMP, "drive_log.txt")
EVENTS = os.path.join(TMP, "events.json")
os.makedirs(FRAMES, exist_ok=True)

T0 = time.time()
stop_event = threading.Event()
frame_times = []
frame_paths = []
lock = threading.Lock()
logf = open(LOG, "w", encoding="utf-8")


def log(msg):
    line = "[%.1fs] %s" % (time.time() - T0, msg)
    print(line, flush=True)
    logf.write(line + "\n")
    logf.flush()


def sh(args):
    return subprocess.run([HDC] + args, capture_output=True, text=True, encoding="utf-8", errors="ignore")


def capture_loop():
    idx = 0
    while not stop_event.is_set():
        t = time.time() - T0
        remote = "/data/local/tmp/rec.jpeg"
        local = os.path.join(FRAMES, "f_%05d.jpg" % idx)
        r = sh(["shell", "snapshot_display -f " + remote])
        sh(["file", "recv", remote, local])
        if os.path.exists(local) and os.path.getsize(local) > 5000:
            with lock:
                frame_paths.append(local)
                frame_times.append(t)
            idx += 1
        else:
            log("capture retry %d" % idx)
        time.sleep(0.1)


def dump_nodes():
    sh(["shell", "uitest dumpLayout -p /data/local/tmp/layout.json"])
    sh(["file", "recv", "/data/local/tmp/layout.json", LAYOUT])
    with open(LAYOUT, encoding="utf-8") as f:
        root = json.load(f)
    out = []

    def walk(node):
        a = node.get("attributes", {})
        tx = a.get("text", "")
        if tx:
            out.append((a.get("type", ""), tx, a.get("bounds", "")))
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


events = {}


def tap(text, wait=1.2, button=False):
    hits, nodes = find(text, button=button)
    if not hits:
        log("NOT FOUND: " + text + " | " + str([n[1][:12] for n in nodes][:10]))
        return False
    c = center(hits[0][2])
    sh(["shell", "uitest uiInput click %d %d" % (c[0], c[1])])
    log("tap " + text + " -> " + hits[0][1][:24] + " " + str(c))
    time.sleep(wait)
    return True


TRUE_STEPS = [
    '先翻奶奶的食记本', '去看看老灶', '回店里准备开张',
    '和奶奶一起做青团', '把蒸笼端上柜台', '按食记做一次春饼', '回到店里',
    '决定后厨的灶台留不留', '留下老灶', '去和父亲谈谈租店的事', '答应他',
    '入夏', '学做夏至凉面', '回到店里', '接待来探店的美食博主', '婉拒',
    '和外卖平台经理谈谈', '不接外卖', '入秋', '跟奶奶学做月饼',
    '把木模擦干净收好', '见一位想加盟的投资人', '直接拒绝',
    '陪奶奶去医院复查', '留下来陪她把检查做完', '入冬', '熬一锅腊八粥',
    '把粥分给街坊', '包冬至的饺子', '把饺子下锅', '大寒到了', '写下《四时食记》'
]

SHORT_STEPS = [
    '先翻奶奶的食记本', '回店里准备开张',
    '和奶奶一起做青团', '把蒸笼端上柜台', '按食记做一次春饼', '回到店里',
    '入夏', '学做夏至凉面', '回到店里',
    '入秋', '跟奶奶学做月饼', '把木模擦干净收好',
    '入冬', '熬一锅腊八粥', '把粥分给街坊', '包冬至的饺子', '把饺子下锅',
    '大寒到了'
]


def run():
    time.sleep(2.0)
    tap('重新开张', 2.0)
    for i, t in enumerate(TRUE_STEPS):
        tap(t, 1.1)
    events['END_true'] = time.time() - T0
    log("=== ending true shown ===")
    time.sleep(4.0)
    tap('再开一家', 2.2)

    for name, ending_text in [('shop', '写下《四时食记》'), ('famous', '接受投资'),
                              ('away', '去大城市学厨'), ('close', '把店盘出去')]:
        for t in SHORT_STEPS:
            tap(t, 1.1)
        tap(ending_text, 1.5)
        events['END_' + name] = time.time() - T0
        log("=== ending " + name + " shown ===")
        time.sleep(4.0)
        if name != 'close':
            tap('再开一家', 2.2)

    tap('返回封面', 2.2)
    tap('结局图鉴', 2.5)
    time.sleep(2.0)
    events['GALLERY'] = time.time() - T0
    log("=== gallery shown ===")
    time.sleep(2.0)


threading.Thread(target=capture_loop, daemon=True).start()
try:
    run()
finally:
    stop_event.set()
    time.sleep(2.0)
    with open(EVENTS, "w", encoding="utf-8") as f:
        json.dump({"T0": T0, "events": events,
                   "frames": [{"path": p, "t": t} for p, t in zip(frame_paths, frame_times)]},
                  f, ensure_ascii=False)
    log("captured %d frames" % len(frame_paths))
    logf.close()
