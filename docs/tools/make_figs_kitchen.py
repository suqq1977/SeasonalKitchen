# -*- coding: utf-8 -*-
"""Report figures for 四时食记."""
import os

from PIL import Image, ImageDraw, ImageFont

OUT = r"C:\Users\17919\Desktop\新建文件夹\kitchen_tmp\report_figs"
SHOTS = r"F:\hellohuawei\SeasonalKitchen\docs\screenshots"
os.makedirs(OUT, exist_ok=True)

FONT = r"C:\Windows\Fonts\msyh.ttc"
f_title = ImageFont.truetype(FONT, 34)
f_big = ImageFont.truetype(FONT, 26)
f_mid = ImageFont.truetype(FONT, 22)
f_small = ImageFont.truetype(FONT, 18)
f_tiny = ImageFont.truetype(FONT, 15)

BG = (20, 16, 12)
CARD = (36, 28, 20)
CARD2 = (46, 36, 24)
LINE = (74, 58, 40)
ACCENT = (232, 162, 74)
TEXT = (243, 234, 219)
MUTED = (183, 164, 142)


def rounded(d, rect, fill, outline=None, r=16, width=2):
    d.rounded_rectangle(rect, radius=r, fill=fill, outline=outline, width=width)


W, H = 1640, 1180
img = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(img)
d.text((40, 26), "图2.1  系统架构图（独立完成，全部模块由本人负责）", font=f_title, fill=TEXT)
d.text((40, 78), "分层：表现层 → 组件层 → 会话层 → 规则引擎层 → 数据层 → 持久层", font=f_small, fill=MUTED)

layers = [
    ("表现层（ArkUI 页面）", ["Index 封面", "StoryPage 剧情", "EndingPage 结局", "EndingsPage 图鉴", "CluesPage 食记本"],
     "aboutToAppear / onPageShow 读取会话 + @State 驱动刷新 + router 页面跳转 + bindSheet 食记面板"),
    ("组件层", ["ChoiceCard 选项卡", "ClueCard 食记卡", "StatCard 数据卡", "Theme.Palette", "Art 资源映射"],
     "@Prop 单向同步 + 锁定态与原因展示 + 暖木色配色 + $r 场景资源映射"),
    ("会话层", ["GameSession", "AppSession"],
     "boot() 读取存档/图鉴/最佳分；choose() 推进并即时存档；startNew()/clearSave()；结局解锁与最佳口碑分刷新"),
    ("规则引擎层", ["GameEngine"],
     "conditionMet() 七类条件；choiceViews() 锁定与原因；choose() 克隆状态并推进；resolveEnding() 五结局；压力检查；computeScore()"),
    ("数据层", ["GameTypes", "Story", "GameStorage（接口）"],
     "GameState / Scene / Choice / Effect / Condition 等模型；26 个场景（21 个可交互节点 + 5 个结局）、58 条选项、6 道食记、5 个结局；序列化"),
    ("持久层", ["PreferencesStorage", "@kit.ArkData preferences"],
     "store: seasonal_kitchen_store；food_save_v1 存档 JSON；food_endings_v1 图鉴；food_best_v1 最佳分；put + flush"),
]

y = 130
for title, boxes, note in layers:
    h = 150
    rounded(d, (40, y, W - 40, y + h), CARD, LINE, 18)
    d.text((62, y + 12), title, font=f_big, fill=ACCENT)
    n = len(boxes)
    bw = (W - 40 - 60 - 20 * (n - 1)) / n
    x = 62
    for i in range(n):
        rounded(d, (x, y + 58, x + bw, y + 112), CARD2, LINE, 12, 1)
        w = d.textlength(boxes[i], font=f_mid)
        d.text((x + (bw - w) / 2, y + 70), boxes[i], font=f_mid, fill=TEXT)
        x += bw + 20
    d.text((62, y + 122), note, font=f_tiny, fill=MUTED)
    y += h + 20

img.save(os.path.join(OUT, "fig2_arch.png"))
print("arch", img.size)

W2, H2 = 1320, 1660
img2 = Image.new("RGB", (W2, H2), "white")
d2 = ImageDraw.Draw(img2)


def node(rect, text, fill=(250, 240, 226), font=f_mid, outline=(150, 120, 90)):
    d2.rounded_rectangle(rect, radius=14, fill=fill, outline=outline, width=2)
    lines = text.split("\n")
    th = 32
    ty = rect[1] + (rect[3] - rect[1] - th * len(lines)) / 2 + 2
    for ln in lines:
        w = d2.textlength(ln, font=font)
        d2.text((rect[0] + (rect[2] - rect[0] - w) / 2, ty), ln, font=font, fill=(52, 38, 26))
        ty += th


def arrow2(x, y1, y2, color=(140, 110, 80)):
    d2.line([x, y1, x, y2], fill=color, width=4)
    d2.polygon([(x, y2), (x - 11, y2 - 16), (x + 11, y2 - 16)], fill=color)


d2.text((40, 24), "图3.1  “四时食记”模块业务流程图", font=f_title, fill=(52, 38, 26))
x0, x1 = 300, 1020
cx = (x0 + x1) // 2
flow = [
    ("EntryAbility 启动 → 加载 pages/Index", (x0, 90, x1, 160), (250, 240, 226)),
    ("封面：boot() 读取存档 / 结局图鉴 / 最佳口碑分\n显示“继续营业”或“重新开张”", (x0, 190, x1, 280), (236, 246, 228)),
    ("重新开张：GameSession.startNew()\n继续营业：恢复上次状态（今年结束则进结局页）", (x0, 310, x1, 400), (250, 240, 226)),
    ("StoryPage 展示当前 Scene：\n插画 / 标题 / 正文 / 状态附加段落 variants", (x0, 430, x1, 530), (255, 248, 232)),
    ("choiceViews()：对每个 Choice 的 require 数组\n调用 conditionMet()；不满足→显示未解锁原因且不可点击", (x0, 560, x1, 660), (250, 232, 226)),
    ("用户点击合法选项 → GameEngine.choose()\n克隆状态 → 应用 effects（clue / flag / trust / suspicion / time）\n→ 进入 target 场景并触发首次访问 onEnter", (x0, 690, x1, 800), (250, 240, 226)),
    ("GameSession 立即把新 GameState\n写入 preferences（food_save_v1）", (x0, 830, x1, 920), (236, 246, 228)),
    ("是否触发结局（choice.action 非空）？", (x0, 950, x1, 1030), (255, 240, 200)),
    ("resolveEnding(state, action) → true / shop / famous / away / close\n留在老街还需 6 道食记 + old_stove + 亲情 ≥ 20 + 压力 ≤ 70", (x0, 1060, x1, 1150), (236, 246, 228)),
    ("压力检查：压力值 ≥ 100？\n是 → 直接进入 close（打烊）", (x0, 1180, x1, 1270), (255, 228, 220)),
    ("EndingPage：展示结局与这一年的记录\n解锁图鉴、刷新最佳口碑分", (x0, 1300, x1, 1390), (255, 248, 232)),
    ("结束：再开一家 / 返回封面", (x0, 1420, x1, 1490), (240, 236, 228)),
]
for text, rect, color in flow:
    node(rect, text, fill=color)
for i in range(len(flow) - 1):
    arrow2(cx, flow[i][1][3] + 2, flow[i + 1][1][1] - 2)

loop_x = x1 + 60
d2.line([x1, 760, loop_x, 760], fill=(150, 130, 110), width=3)
d2.line([loop_x, 760, loop_x, 480], fill=(150, 130, 110), width=3)
d2.line([loop_x, 480, x1, 480], fill=(150, 130, 110), width=3)
d2.polygon([(x1, 480), (x1 + 16, 472), (x1 + 16, 488)], fill=(150, 130, 110))
d2.text((x1 + 16, 560), "否：进入下一场景\n（回到展示）", font=f_small, fill=(120, 100, 80))
d2.text((cx + 20, 1024), "是", font=f_small, fill=(170, 100, 50))

img2.save(os.path.join(OUT, "fig3_flow.png"))
print("flow", img2.size)


def montage(items, out_name, cols, panel_w=330, label_h=44, gap=16, bg=(255, 255, 255)):
    pad = 20
    panels = []
    for fname, label in items:
        im = Image.open(os.path.join(SHOTS, fname)).convert("RGB")
        ph = int(im.size[1] * panel_w / im.size[0])
        panels.append((im.resize((panel_w, ph), Image.LANCZOS), label, ph))
    rows = (len(panels) + cols - 1) // cols
    ph = panels[0][2]
    w = pad * 2 + cols * panel_w + (cols - 1) * gap
    h = pad * 2 + rows * (ph + label_h) + (rows - 1) * gap
    canvas = Image.new("RGB", (w, h), bg)
    dd = ImageDraw.Draw(canvas)
    for idx, (im, label, ph2) in enumerate(panels):
        r, c = divmod(idx, cols)
        x = pad + c * (panel_w + gap)
        y = pad + r * (ph2 + label_h + gap)
        canvas.paste(im, (x, y))
        lw = dd.textlength(label, font=f_small)
        dd.text((x + (panel_w - lw) / 2, y + ph2 + 10), label, font=f_small, fill=(40, 50, 70))
    canvas.save(os.path.join(OUT, out_name))
    print(out_name, canvas.size)


montage([
    ("24_home.jpg", "封面（今年营业结束）"),
    ("04_spring_stove.jpg", "一口老灶"),
    ("05_options_locked.jpg", "条件未满足的选项被锁定"),
    ("19_clue_sheet.jpg", "四季食记面板（bindSheet）"),
    ("20_finale.jpg", "终章：大寒 · 年夜"),
    ("21_ending_true.jpg", "圆满结局与这一年的记录"),
], "fig6_run.png", cols=3, panel_w=300)

montage([
    ("24_home.jpg", "强制结束后重启：继续营业与营业结果"),
    ("22_endings.jpg", "结局图鉴：1/5 已解锁"),
], "fig6_restore.png", cols=2, panel_w=330)
