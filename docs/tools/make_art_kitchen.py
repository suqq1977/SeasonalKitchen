# -*- coding: utf-8 -*-
"""Generate warm illustrations for 四时食记 (SeasonalKitchen)."""
import math
import os
import random

from PIL import Image, ImageDraw, ImageFilter

OUT = r"F:\hellohuawei\SeasonalKitchen\entry\src\main\resources\base\media"
os.makedirs(OUT, exist_ok=True)
random.seed(24)

CREAM = (246, 233, 208)
WOOD = (86, 54, 32)
WOOD2 = (120, 76, 44)
WOOD3 = (160, 106, 62)
RED = (196, 62, 46)
GREEN = (78, 120, 66)
LEAF = (104, 150, 82)
GOLD = (232, 170, 96)
DARK = (36, 24, 16)


def vgrad(w, h, top, bottom):
    img = Image.new("RGB", (w, h))
    d = ImageDraw.Draw(img)
    for y in range(h):
        t = y / max(1, h - 1)
        c = tuple(int(top[i] + (bottom[i] - top[i]) * t) for i in range(3))
        d.line([(0, y), (w, y)], fill=c)
    return img


def glow(img, cx, cy, radius, color, strength=140):
    layer = Image.new("RGB", img.size, (0, 0, 0))
    d = ImageDraw.Draw(layer)
    steps = 20
    for i in range(steps, 0, -1):
        r = radius * i / steps
        a = int(strength * (1 - i / steps) ** 1.7)
        c = tuple(int(color[j] * a / 255) for j in range(3))
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=c)
    layer = layer.filter(ImageFilter.GaussianBlur(radius * 0.22))
    return Image.composite(layer, img, layer.convert("L"))


def lantern(d, cx, cy, r=40, lit=True):
    d.line([(cx, cy - r * 2.2), (cx, cy - r * 1.2)], fill=(60, 40, 28), width=3)
    d.rounded_rectangle([cx - r * 0.62, cy - r * 1.24, cx + r * 0.62, cy - r * 1.02], fill=(70, 46, 30))
    d.ellipse([cx - r, cy - r * 1.02, cx + r, cy + r * 0.98], fill=(206, 66, 48) if lit else (96, 50, 44))
    for dx in (-r * 0.45, 0, r * 0.45):
        d.arc([cx + dx - r * 0.2, cy - r, cx + dx + r * 0.2, cy + r], start=270, end=90,
              fill=(240, 150, 104), width=2)
    d.rounded_rectangle([cx - r * 0.34, cy + r * 0.94, cx + r * 0.34, cy + r * 1.16], fill=(70, 46, 30))
    d.line([(cx, cy + r * 1.16), (cx, cy + r * 1.9)], fill=(220, 150, 80), width=3)


def steam(d, cx, cy, n=5, spread=60, color=(255, 240, 220)):
    for i in range(n):
        x = cx + (i - n / 2) * spread / n + random.randint(-4, 4)
        y = cy - i * 8
        r = 28 + i * 6
        d.arc([x - r * 0.5, y, x + r * 0.5, y + r * 0.8], start=200, end=340, fill=color, width=5)


def storefront(img, cx, base, s=1.0, lit=True, night=False, shut=False):
    d = ImageDraw.Draw(img)
    w = 560 * s
    h = 300 * s
    # roof
    d.polygon([(cx - w * 0.62, base - h * 1.16), (cx + w * 0.62, base - h * 1.16),
               (cx + w * 0.5, base - h * 1.44), (cx - w * 0.5, base - h * 1.44)], fill=(64, 46, 34))
    for i in range(9):
        x = cx - w * 0.55 + i * w * 0.14
        d.line([(x, base - h * 1.44), (x - 8 * s, base - h * 1.16)], fill=(48, 34, 24), width=3)
    # wall
    d.rectangle([cx - w * 0.56, base - h * 1.16, cx + w * 0.56, base], fill=(112, 70, 42))
    for i in range(10):
        d.line([(cx - w * 0.56, base - h * 1.16 + i * h * 0.12), (cx + w * 0.56, base - h * 1.16 + i * h * 0.12)],
               fill=(96, 58, 34), width=2)
    # sign plaque
    d.rounded_rectangle([cx - w * 0.2, base - h * 1.1, cx + w * 0.2, base - h * 0.9], radius=8, fill=(40, 28, 20),
                        outline=(196, 150, 84), width=3)
    for i in range(2):
        d.rectangle([cx - w * 0.11 + i * w * 0.12, base - h * 1.06, cx - w * 0.04 + i * w * 0.12, base - h * 0.94],
                    fill=(226, 190, 128))
    # door
    if shut:
        for i in range(4):
            d.rectangle([cx - w * 0.36 + i * w * 0.115, base - h * 0.82, cx - w * 0.26 + i * w * 0.115, base - h * 0.02],
                        fill=(74, 48, 30), outline=(52, 34, 22), width=2)
    else:
        d.rectangle([cx - w * 0.36, base - h * 0.82, cx - w * 0.02, base], fill=(42, 28, 18) if not night else (24, 16, 12))
        d.rectangle([cx - w * 0.3, base - h * 0.76, cx - w * 0.08, base - h * 0.06],
                    fill=(250, 206, 130) if lit else (70, 50, 36))
    # window
    d.rectangle([cx + w * 0.06, base - h * 0.62, cx + w * 0.46, base - h * 0.2],
                fill=(250, 206, 130) if lit else (70, 50, 36), outline=(58, 38, 24), width=4)
    for i in range(1, 3):
        x = cx + w * 0.06 + i * w * 0.13
        d.line([(x, base - h * 0.62), (x, base - h * 0.2)], fill=(58, 38, 24), width=3)
    d.line([(cx + w * 0.06, base - h * 0.42), (cx + w * 0.46, base - h * 0.42)], fill=(58, 38, 24), width=3)
    # lanterns
    lantern(d, cx - w * 0.5, base - h * 0.96, 30 * s, lit=lit)
    lantern(d, cx + w * 0.5, base - h * 0.96, 30 * s, lit=lit)
    # step
    d.rectangle([cx - w * 0.66, base, cx + w * 0.66, base + 26 * s], fill=(92, 62, 40))


def table_scene(img, w, h, dishes=True, lamp=True):
    d = ImageDraw.Draw(img)
    d.rectangle([0, int(h * 0.74), w, h], fill=(58, 38, 26))
    d.rectangle([w * 0.18, h * 0.56, w * 0.82, h * 0.64], fill=(128, 84, 50))
    d.rectangle([w * 0.22, h * 0.64, w * 0.24, h * 0.8], fill=(92, 60, 38))
    d.rectangle([w * 0.76, h * 0.64, w * 0.78, h * 0.8], fill=(92, 60, 38))
    if lamp:
        d.line([(w * 0.5, 0), (w * 0.5, h * 0.24)], fill=(60, 40, 28), width=4)
        d.polygon([(w * 0.45, h * 0.36), (w * 0.55, h * 0.36), (w * 0.52, h * 0.25), (w * 0.48, h * 0.25)], fill=(236, 196, 130))
    if dishes:
        for i, (dx, col) in enumerate([(-0.16, (236, 230, 214)), (0.0, (226, 180, 120)), (0.16, (120, 150, 90))]):
            cx = w * (0.5 + dx)
            cy = h * 0.58
            d.ellipse([cx - 70, cy - 26, cx + 70, cy + 30], fill=(246, 238, 220))
            d.ellipse([cx - 52, cy - 18, cx + 52, cy + 20], fill=col)
            for k in range(4):
                d.ellipse([cx - 36 + k * 18, cy - 10, cx - 20 + k * 18, cy + 6], fill=(250, 230, 200) if i != 2 else (160, 200, 130))
        d.ellipse([w * 0.62, h * 0.46, w * 0.68, h * 0.54], fill=(196, 170, 130))
        d.arc([w * 0.66, h * 0.44, w * 0.74, h * 0.54], start=270, end=90, fill=(196, 170, 130), width=6)


def make_cover():
    w, h = 1080, 1920
    img = vgrad(w, h, (60, 42, 30), (26, 18, 14))
    d = ImageDraw.Draw(img)
    # distant hills / lights
    d.ellipse([-200, 1150, 1300, 1500], fill=(38, 26, 20))
    # tree branch with blossoms top-left (kept clear of the title area)
    for i in range(4):
        x = 80 + i * 82
        d.line([(0, 150 + i * 22), (x, 128 + i * 18)], fill=(40, 30, 22), width=7)
        for j in range(2):
            d.ellipse([x + j * 26, 118 + i * 18 + j * 16, x + j * 26 + 20, 118 + i * 18 + j * 16 + 20],
                      fill=(226, 170, 160))
    storefront(img, w // 2, 1420, 1.25, lit=True, night=True)
    img = glow(img, w // 2, 1300, 520, (255, 190, 110), 110)
    steam(ImageDraw.Draw(img), w // 2 + 150, 1180, 6, 90)
    d = ImageDraw.Draw(img)
    # ground
    d.rectangle([0, 1446, w, h], fill=(30, 20, 14))
    # vignette
    vig = Image.new("L", (w, h), 0)
    vd = ImageDraw.Draw(vig)
    for i in range(60):
        a = int(4 + i * 1.6)
        vd.rectangle([i * 9, i * 10, w - i * 9, h - i * 10], outline=a)
    img = Image.composite(Image.new("RGB", (w, h), (16, 10, 8)), img,
                          vig.filter(ImageFilter.GaussianBlur(80)).point(lambda p: int(p * 1.5)))
    img.save(os.path.join(OUT, "cover.png"))


def shop():
    w, h = 1200, 675
    img = vgrad(w, h, (206, 178, 140), (150, 120, 88))
    d = ImageDraw.Draw(img)
    d.rectangle([0, 560, w, h], fill=(120, 92, 66))
    d.rectangle([0, 548, w, 566], fill=(96, 72, 52))
    storefront(img, 600, 560, 1.1, lit=True)
    # hanging menu boards
    for i in range(3):
        d.rounded_rectangle([760 + i * 90, 300, 830 + i * 90, 420], radius=6, fill=(52, 36, 24), outline=(190, 150, 90), width=2)
        for j in range(4):
            d.line([(772 + i * 90, 320 + j * 22), (818 + i * 90, 320 + j * 22)], fill=(224, 196, 148), width=3)
    img = glow(img, 600, 400, 380, (255, 200, 130), 80)
    img.save(os.path.join(OUT, "img_shop.png"))


def kitchen():
    w, h = 1200, 675
    img = vgrad(w, h, (70, 46, 30), (40, 28, 18))
    d = ImageDraw.Draw(img)
    d.rectangle([0, 560, w, h], fill=(56, 38, 26))
    # brick stove
    d.rectangle([120, 360, 560, 620], fill=(126, 76, 52))
    for i in range(6):
        for j in range(4):
            d.rectangle([124 + i * 72, 366 + j * 66, 190 + i * 72, 426 + j * 66], outline=(96, 58, 38), width=3)
    d.rounded_rectangle([150, 330, 530, 410], radius=20, fill=(58, 42, 32))
    d.ellipse([190, 300, 490, 430], fill=(38, 30, 26))
    d.ellipse([210, 318, 470, 416], fill=(120, 80, 54))
    # wok
    d.ellipse([240, 300, 440, 380], fill=(40, 32, 28))
    d.ellipse([262, 312, 418, 368], fill=(160, 108, 66))
    # stove fire glow
    d.rounded_rectangle([250, 430, 430, 500], radius=10, fill=(70, 34, 20))
    for i in range(5):
        d.polygon([(270 + i * 32, 500), (286 + i * 32, 452 - (i % 2) * 12), (302 + i * 32, 500)], fill=(240, 150, 60))
    # shelves with jars
    d.rectangle([760, 140, 1120, 170], fill=(96, 62, 40))
    d.rectangle([760, 330, 1120, 360], fill=(96, 62, 40))
    for i in range(5):
        d.rounded_rectangle([790 + i * 64, 90, 830 + i * 64, 140], radius=8, fill=(150, 170, 140) if i % 2 else (188, 150, 96))
        d.rectangle([800 + i * 64, 76, 820 + i * 64, 92], fill=(90, 60, 40))
    for i in range(5):
        d.rounded_rectangle([790 + i * 64, 284, 836 + i * 64, 330], radius=8, fill=(200, 160, 100) if i % 2 else (150, 110, 80))
    # hanging dried goods
    for i in range(4):
        x = 900 + i * 52
        d.line([(x, 380), (x, 460)], fill=(110, 80, 50), width=4)
        d.ellipse([x - 16, 450, x + 16, 490], fill=(190, 60, 44) if i % 2 else (150, 110, 60))
    # steamer baskets
    for i in range(3):
        d.rounded_rectangle([150 + i * 4, 250 - i * 44, 430 - i * 4, 300 - i * 44], radius=10, fill=(210, 180, 130),
                            outline=(150, 116, 76), width=3)
    for i in range(3):
        d.arc([150, 240 - i * 44, 430, 320 - i * 44], start=180, end=360, fill=(160, 126, 84), width=4)
    img = glow(img, 340, 400, 320, (255, 170, 90), 130)
    steam(ImageDraw.Draw(img), 290, 210, 7, 130)
    img.save(os.path.join(OUT, "img_kitchen.png"))


def market():
    w, h = 1200, 675
    img = vgrad(w, h, (222, 208, 178), (176, 150, 112))
    d = ImageDraw.Draw(img)
    d.rectangle([0, 520, w, h], fill=(140, 112, 80))
    # awnings
    for k in range(2):
        x0 = 80 + k * 560
        d.polygon([(x0, 170), (x0 + 420, 170), (x0 + 460, 260), (x0 - 40, 260)], fill=(196, 84, 62) if k == 0 else (92, 128, 84))
        for i in range(6):
            d.line([(x0 + i * 70, 170), (x0 + i * 70 - 10, 260)], fill=(240, 220, 190), width=8)
        d.rectangle([x0 - 20, 260, x0 + 440, 280], fill=(90, 66, 44))
        d.line([(x0, 260), (x0 + 10, 520)], fill=(96, 70, 48), width=10)
        d.line([(x0 + 420, 260), (x0 + 410, 520)], fill=(96, 70, 48), width=10)
    # baskets with vegetables
    for k, (bx, col1, col2) in enumerate([(150, GREEN, LEAF), (360, (230, 140, 60), (240, 190, 90)),
                                          (700, (210, 70, 60), (230, 110, 90)), (930, (150, 190, 110), (200, 220, 150))]):
        d.ellipse([bx, 420, bx + 190, 520], fill=(150, 110, 66))
        d.ellipse([bx + 10, 400, bx + 180, 470], fill=col1)
        for i in range(7):
            d.ellipse([bx + 24 + i * 20, 388 + (i % 2) * 14, bx + 58 + i * 20, 424 + (i % 2) * 14], fill=col2)
    # price tags
    for i in range(4):
        d.rounded_rectangle([220 + i * 220, 330, 280 + i * 220, 358], radius=4, fill=(250, 240, 210))
        d.line([(232 + i * 220, 344), (266 + i * 220, 344)], fill=(120, 90, 60), width=4)
    # sun light
    img = glow(img, 980, 80, 420, (255, 236, 190), 100)
    img.save(os.path.join(OUT, "img_market.png"))


def table():
    w, h = 1200, 675
    img = vgrad(w, h, (70, 46, 32), (40, 28, 20))
    d = ImageDraw.Draw(img)
    # window
    d.rounded_rectangle([820, 70, 1130, 380], radius=10, fill=(238, 212, 164), outline=(84, 58, 38), width=6)
    d.line([(975, 70), (975, 380)], fill=(84, 58, 38), width=5)
    d.line([(820, 225), (1130, 225)], fill=(84, 58, 38), width=5)
    # shelf
    d.rectangle([80, 170, 420, 190], fill=(96, 62, 40))
    for i in range(4):
        d.rounded_rectangle([100 + i * 76, 100, 150 + i * 76, 170], radius=6, fill=(180, 140, 90) if i % 2 else (120, 150, 110))
    table_scene(img, w, h, dishes=True)
    img = glow(img, 600, 300, 360, (255, 200, 130), 120)
    img.save(os.path.join(OUT, "img_table.png"))


def home():
    w, h = 1200, 675
    img = vgrad(w, h, (92, 66, 48), (50, 36, 26))
    d = ImageDraw.Draw(img)
    d.rectangle([0, 540, w, h], fill=(64, 46, 34))
    # window with tree
    d.rounded_rectangle([80, 90, 430, 420], radius=10, fill=(212, 196, 160), outline=(70, 50, 34), width=6)
    d.line([(255, 90), (255, 420)], fill=(70, 50, 34), width=5)
    d.line([(80, 250), (430, 250)], fill=(70, 50, 34), width=5)
    d.rectangle([150, 330, 180, 420], fill=(90, 64, 44))
    for i in range(4):
        d.ellipse([130 + i * 40, 240 - i * 22, 210 + i * 40, 300 - i * 22], fill=(196, 120, 84))
    # calendar on wall
    d.rounded_rectangle([520, 100, 640, 210], radius=6, fill=(240, 232, 210))
    d.rectangle([520, 100, 640, 132], fill=(196, 70, 54))
    for i in range(3):
        for j in range(3):
            d.rectangle([538 + i * 30, 148 + j * 20, 552 + i * 30, 160 + j * 20], fill=(160, 140, 110))
    # chair with blanket
    d.rectangle([700, 420, 760, 560], fill=(96, 62, 40))
    d.rectangle([700, 300, 716, 560], fill=(96, 62, 40))
    d.rectangle([880, 300, 896, 560], fill=(96, 62, 40))
    d.rectangle([700, 300, 896, 330], fill=(110, 72, 46))
    d.rectangle([716, 420, 880, 470], fill=(150, 96, 60))
    # low table with tea
    d.rectangle([480, 480, 800, 510], fill=(126, 86, 54))
    d.rectangle([500, 510, 520, 600], fill=(96, 66, 44))
    d.rectangle([760, 510, 780, 600], fill=(96, 66, 44))
    d.ellipse([560, 436, 620, 486], fill=(200, 190, 170))
    d.arc([604, 436, 650, 486], start=270, end=90, fill=(200, 190, 170), width=8)
    img = glow(img, 800, 380, 300, (255, 200, 120), 90)
    img.save(os.path.join(OUT, "img_home.png"))


def street():
    w, h = 1200, 675
    img = vgrad(w, h, (58, 40, 32), (30, 22, 18))
    d = ImageDraw.Draw(img)
    d.polygon([(0, 675), (0, 420), (600, 360), (1200, 420), (1200, 675)], fill=(52, 36, 28))
    # far houses both sides
    for side in (-1, 1):
        for i in range(4):
            x = 600 + side * (140 + i * 200)
            d.rectangle([x - 90, 300 + i * 40, x + 90, 470], fill=(80, 56, 38) if i % 2 else (94, 66, 44))
            d.polygon([(x - 110, 300 + i * 40), (x + 110, 300 + i * 40), (x, 250 + i * 40)], fill=(54, 38, 28))
            d.rectangle([x - 40, 350 + i * 40, x - 6, 420 + i * 40], fill=(240, 196, 120))
            d.rectangle([x + 20, 350 + i * 40, x + 54, 420 + i * 40], fill=(200, 160, 100))
    # string lanterns
    for i in range(7):
        x = 120 + i * 160
        d.line([(0, 180), (x, 150 + (i % 3) * 30)], fill=(40, 30, 22), width=4)
        lantern(d, x, 150 + (i % 3) * 30 + 50, 26)
    # ground light reflections
    for i in range(5):
        d.ellipse([200 + i * 200, 560, 360 + i * 200, 600], fill=(92, 66, 44))
    img = glow(img, 600, 420, 420, (255, 170, 90), 80)
    img.save(os.path.join(OUT, "img_street.png"))


def lantern_scene():
    w, h = 1200, 675
    img = vgrad(w, h, (44, 32, 28), (26, 20, 18))
    d = ImageDraw.Draw(img)
    # snow ground
    d.rectangle([0, 560, w, h], fill=(228, 224, 214))
    for i in range(60):
        x = random.randint(0, w)
        y = random.randint(0, h)
        r = random.choice([2, 3, 4])
        d.ellipse([x, y, x + r, y + r], fill=(255, 252, 244))
    storefront(img, 600, 560, 1.05, lit=True, night=True)
    img = glow(img, 600, 430, 400, (255, 180, 100), 110)
    d = ImageDraw.Draw(img)
    # snow on roof
    d.line([(600 - 300, 560 - 300 * 1.16), (600 + 300, 560 - 300 * 1.16)], fill=(236, 232, 224), width=10)
    img.save(os.path.join(OUT, "img_lantern.png"))


def ending_true():
    w, h = 1200, 675
    img = vgrad(w, h, (222, 190, 140), (150, 110, 74))
    d = ImageDraw.Draw(img)
    d.rectangle([0, 560, w, h], fill=(110, 84, 60))
    storefront(img, 600, 560, 1.05, lit=True)
    # open book in foreground
    d.polygon([(360, 560), (600, 590), (840, 560), (860, 660), (600, 675), (340, 660)], fill=(244, 234, 212))
    d.line([(600, 590), (600, 675)], fill=(180, 150, 110), width=4)
    for i in range(3):
        d.line([(400 + i * 10, 600 + i * 18), (580 - i * 10, 610 + i * 18)], fill=(120, 96, 70), width=3)
        d.line([(620 + i * 10, 610 + i * 18), (800 - i * 10, 600 + i * 18)], fill=(120, 96, 70), width=3)
    img = glow(img, 600, 380, 380, (255, 200, 130), 110)
    steam(ImageDraw.Draw(img), 420, 470, 6, 90)
    img.save(os.path.join(OUT, "img_ending_true.png"))


def ending_shop():
    w, h = 1200, 675
    img = vgrad(w, h, (30, 24, 24), (18, 14, 14))
    d = ImageDraw.Draw(img)
    d.rectangle([0, 560, w, h], fill=(32, 24, 20))
    storefront(img, 600, 560, 1.0, lit=False, night=True)
    img = glow(img, 600, 420, 300, (120, 90, 70), 50)
    img.save(os.path.join(OUT, "img_ending_shop.png"))


def ending_famous():
    w, h = 1200, 675
    img = vgrad(w, h, (40, 44, 60), (24, 26, 36))
    d = ImageDraw.Draw(img)
    d.rectangle([0, 560, w, h], fill=(48, 46, 52))
    # mall facade
    d.rectangle([180, 120, 1020, 560], fill=(62, 64, 78))
    d.rounded_rectangle([260, 180, 940, 320], radius=16, fill=(196, 70, 54))
    for i in range(4):
        d.rounded_rectangle([320 + i * 140, 220, 420 + i * 140, 290], radius=8, fill=(250, 226, 190))
    d.rectangle([240, 360, 960, 560], fill=(240, 210, 160))
    for i in range(3):
        d.rectangle([280 + i * 240, 380, 460 + i * 240, 560], fill=(120, 110, 90))
    # bright light strips
    for i in range(6):
        d.rectangle([220 + i * 130, 330, 280 + i * 130, 344], fill=(250, 236, 180))
    img = glow(img, 600, 260, 420, (255, 190, 120), 100)
    # small text-like sign
    img.save(os.path.join(OUT, "img_ending_famous.png"))


def ending_away():
    w, h = 1200, 675
    img = vgrad(w, h, (232, 196, 152), (168, 132, 100))
    d = ImageDraw.Draw(img)
    d.rectangle([0, 500, w, h], fill=(96, 82, 70))
    # platform canopy
    d.rectangle([0, 100, w, 130], fill=(54, 44, 36))
    for i in range(7):
        d.rectangle([60 + i * 170, 130, 82 + i * 170, 520], fill=(70, 58, 48))
    # train
    d.rounded_rectangle([620, 200, 1060, 470], radius=24, fill=(74, 84, 96))
    for i in range(4):
        d.rounded_rectangle([650 + i * 100, 240, 720 + i * 100, 320], radius=6, fill=(250, 230, 190))
    d.rectangle([620, 400, 1060, 430], fill=(196, 60, 52))
    # person with suitcase
    d.ellipse([300, 300, 350, 350], fill=(40, 34, 30))
    d.rounded_rectangle([280, 350, 370, 470], radius=20, fill=(40, 34, 30))
    d.rectangle([260, 470, 300, 520], fill=(40, 34, 30))
    d.rectangle([350, 470, 390, 520], fill=(40, 34, 30))
    d.rounded_rectangle([400, 440, 470, 520], radius=8, fill=(120, 90, 60))
    d.line([(435, 440), (435, 420), (455, 420)], fill=(70, 50, 36), width=5)
    # sun
    img = glow(img, 1080, 170, 300, (255, 240, 200), 90)
    img.save(os.path.join(OUT, "img_ending_away.png"))


def ending_close():
    w, h = 1200, 675
    img = vgrad(w, h, (32, 26, 24), (18, 14, 14))
    d = ImageDraw.Draw(img)
    d.rectangle([0, 560, w, h], fill=(28, 22, 20))
    # snow
    for i in range(50):
        x = random.randint(0, w)
        y = random.randint(0, h)
        r = random.choice([2, 3])
        d.ellipse([x, y, x + r, y + r], fill=(220, 216, 208))
    storefront(img, 600, 560, 1.0, lit=False, night=True, shut=True)
    # turned sign
    d.rounded_rectangle([470, 470, 590, 520], radius=6, fill=(90, 66, 48), outline=(150, 110, 70), width=2)
    img = glow(img, 600, 420, 220, (80, 60, 50), 40)
    img.save(os.path.join(OUT, "img_ending_close.png"))


def icon():
    s = 512
    bg = Image.new("RGB", (s, s), (44, 30, 20))
    d = ImageDraw.Draw(bg)
    for r in range(250, 0, -4):
        d.ellipse([s / 2 - r, s / 2 - r, s / 2 + r, s / 2 + r],
                  outline=(int(48 + r * 0.09), int(34 + r * 0.06), int(24 + r * 0.04)), width=4)
    bg.save(os.path.join(OUT, "background.png"))

    fg = Image.new("RGBA", (s, s), (0, 0, 0, 0))
    d = ImageDraw.Draw(fg)
    # bowl
    d.pieslice([116, 200, 396, 420], start=0, end=180, fill=(238, 222, 190, 255))
    d.ellipse([116, 180, 396, 270], fill=(250, 238, 214, 255))
    d.ellipse([150, 196, 362, 252], fill=(196, 140, 80, 255))
    # steam
    for i in range(3):
        x = 200 + i * 56
        d.arc([x - 30, 70 + (i % 2) * 10, x + 30, 190 + (i % 2) * 10], start=250, end=450, fill=(250, 230, 200, 220), width=12)
    # chopsticks
    d.line([(330, 120), (420, 300)], fill=(226, 170, 96, 255), width=14)
    d.line([(300, 130), (400, 320)], fill=(226, 170, 96, 255), width=14)
    fg.save(os.path.join(OUT, "foreground.png"))


if __name__ == "__main__":
    make_cover()
    shop()
    kitchen()
    market()
    table()
    home()
    street()
    lantern_scene()
    ending_true()
    ending_shop()
    ending_famous()
    ending_away()
    ending_close()
    icon()
    print("art done")
