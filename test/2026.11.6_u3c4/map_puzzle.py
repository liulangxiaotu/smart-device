# -*- coding: utf-8 -*-
"""生成一张「石板路 + 火把 + 宝箱」的格子地图，输出 地图2.png（900x640）。

只依赖 Pillow：
    pip install pillow
    python3 map_puzzle.py

布局用 GRID 里的字符描述（每行用空格分隔）：
    '#'  石板（可以走的路）
    'C'  宝箱（起点）
    'R'  黑鼠（终点）
    '.'  海水（空地；火把会自动摆在石板边上的水格里）
"""

import math
import random
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter

# ---------------------------------------------------------------- 画布参数
W, H = 900, 640          # 和 turtle_lessons/地图.png 一样大，可以直接当 bgpic 用
SS = 2                   # 2 倍超采样，最后缩回 1 倍，边缘更干净
CW, CH = W * SS, H * SS

TILE = 150 * SS          # 单个格子边长（和海龟 forward(150) 对齐）
COLS, ROWS = 7, 5
OX = (CW - COLS * TILE) // 2
OY = (CH - ROWS * TILE) // 2
SPR = TILE / (112 * SS)  # 贴图缩放系数（下面的尺寸都按 112 的格子写的）

# 地图布局：一条 S 形的路
GRID = [
    ". . . . . . .",
    ". . R # # . .",
    ". # # # # # .",
    ". . # C # . .",
    ". . . . . . .",
]
PATH, CHEST, RAT = set(), None, None
for _r, _row in enumerate(GRID):
    for _c, _ch in enumerate([c for c in _row.split(" ") if c]):
        if _ch in "#CR":
            PATH.add((_r, _c))
        if _ch == "C":
            CHEST = (_r, _c)
        if _ch == "R":
            RAT = (_r, _c)

SEED = 20261205


# ---------------------------------------------------------------- 小工具
def cell_box(r, c):
    x0, y0 = OX + c * TILE, OY + r * TILE
    return x0, y0, x0 + TILE - 1, y0 + TILE - 1


def cell_center(r, c):
    x0, y0, x1, y1 = cell_box(r, c)
    return (x0 + x1) / 2, (y0 + y1) / 2


def rounded_mask(size, radius):
    m = Image.new("L", (size, size), 0)
    ImageDraw.Draw(m).rounded_rectangle([0, 0, size - 1, size - 1],
                                        radius=radius, fill=255)
    return m


def vgrad(size, top, bottom):
    """竖直渐变的小方块。"""
    g = Image.new("RGB", (1, size))
    d = ImageDraw.Draw(g)
    for y in range(size):
        t = y / max(1, size - 1)
        d.point((0, y), tuple(round(a + (b - a) * t) for a, b in zip(top, bottom)))
    return g.resize((size, size))


def blank():
    return Image.new("RGBA", (CW, CH), (0, 0, 0, 0))


# ---------------------------------------------------------------- 海水背景
def draw_water():
    bg = vgrad(CH, (26, 178, 192), (48, 202, 210)).convert("RGBA").resize((CW, CH))

    glow = blank()
    gd = ImageDraw.Draw(glow)
    for _ in range(30):                       # 柔和亮斑
        x, y = random.randint(-200, CW + 200), random.randint(-200, CH + 200)
        rx, ry = random.randint(90, 250) * SS, random.randint(60, 170) * SS
        gd.ellipse([x - rx, y - ry, x + rx, y + ry], fill=(160, 240, 245, 28))
    for _ in range(18):                       # 深一点的水洼
        x, y = random.randint(-150, CW + 150), random.randint(-150, CH + 150)
        rx, ry = random.randint(80, 210) * SS, random.randint(50, 140) * SS
        gd.ellipse([x - rx, y - ry, x + rx, y + ry], fill=(8, 118, 134, 26))
    bg = Image.alpha_composite(bg, glow.filter(ImageFilter.GaussianBlur(44 * SS)))

    line = blank()                            # 细碎波纹
    ld = ImageDraw.Draw(line)
    for _ in range(46):
        x, y = random.randint(0, CW), random.randint(0, CH)
        w = random.randint(50, 140) * SS
        ld.arc([x, y, x + w, y + w * 0.45], 200, 340,
               fill=(225, 255, 255, 26), width=2 * SS)
    bg2 = Image.alpha_composite(bg, line.filter(ImageFilter.GaussianBlur(1.4 * SS)))

    caust = blank()                            # 水面上一道道亮光
    cd = ImageDraw.Draw(caust)
    for _ in range(14):
        x, y = random.randint(-100, CW), random.randint(-100, CH)
        w = random.randint(120, 320) * SS
        h = random.randint(30, 80) * SS
        cd.ellipse([x, y, x + w, y + h], fill=(190, 250, 255, 34))
    return Image.alpha_composite(bg2, caust.filter(ImageFilter.GaussianBlur(10 * SS)))


# ---------------------------------------------------------------- 石板
def draw_tile(img, r, c):
    x0, y0, x1, y1 = cell_box(r, c)
    size = x1 - x0 + 1
    tile = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    dv = random.randint(-5, 5)
    body = vgrad(size, (152 + dv, 164 + dv, 176 + dv),
                 (128 + dv, 141 + dv, 154 + dv)).convert("RGBA")
    tile.paste(body, (0, 0), rounded_mask(size, 8 * SS))

    d = ImageDraw.Draw(tile)
    d.rounded_rectangle([5 * SS, 3 * SS, size - 5 * SS, 13 * SS],
                        radius=5 * SS, fill=(255, 255, 255, 42))
    # 底边台阶
    d.rounded_rectangle([2 * SS, size - 16 * SS, size - 2 * SS, size - 3 * SS],
                        radius=6 * SS, fill=(104, 118, 132, 160))
    # 石板缝 / 外描边
    d.rounded_rectangle([1 * SS, 1 * SS, size - 2 * SS, size - 2 * SS],
                        radius=8 * SS, outline=(70, 84, 98, 250), width=3 * SS)
    # 内侧倒角高光
    d.rounded_rectangle([4 * SS, 4 * SS, size - 5 * SS, size - 6 * SS],
                        radius=6 * SS, outline=(200, 212, 222, 60), width=2 * SS)
    img.alpha_composite(tile, (x0, y0))


# ---------------------------------------------------------------- 火把
def draw_torch(img, r, c, scale=1.0):
    x0, y0, x1, y1 = cell_box(r, c)
    s = scale * SPR * SS
    cx = (x0 + x1) / 2
    base = y1 - 10 * s                  # 底座落地的高度

    img.alpha_composite(blank())        # 占位，保证后面 alpha_composite 正常
    # 地面投影
    sh = blank()
    ImageDraw.Draw(sh).ellipse([cx - 46 * s, base - 12 * s, cx + 46 * s, base + 12 * s],
                               fill=(6, 80, 92, 120))
    img.alpha_composite(sh.filter(ImageFilter.GaussianBlur(5 * s)))

    # 火光光晕
    glow = blank()
    gd = ImageDraw.Draw(glow)
    for i, a in ((1.00, 30), (0.66, 46), (0.40, 66)):
        rr = 62 * s * i
        gd.ellipse([cx - rr, base - 132 * s - rr, cx + rr, base - 132 * s + rr],
                   fill=(255, 168, 60, a))
    img.alpha_composite(glow.filter(ImageFilter.GaussianBlur(20 * s)))

    # 火盆：梯形 + 盆口
    ped = blank()
    pd = ImageDraw.Draw(ped)
    top_w, bot_w, hgt = 62 * s, 34 * s, 52 * s
    pd.polygon([(cx - top_w / 2, base - hgt), (cx + top_w / 2, base - hgt),
                (cx + bot_w / 2, base), (cx - bot_w / 2, base)],
               fill=(202, 148, 96, 255))
    pd.polygon([(cx - top_w * 0.36, base - hgt), (cx + top_w * 0.36, base - hgt),
                (cx + bot_w * 0.34, base), (cx - bot_w * 0.34, base)],
               fill=(176, 120, 70, 255))
    pd.ellipse([cx - bot_w / 2 - 10 * s, base - 5 * s,
                cx + bot_w / 2 + 10 * s, base + 9 * s],
               fill=(150, 100, 58, 255))
    pd.ellipse([cx - top_w / 2, base - hgt - 10 * s,
                cx + top_w / 2, base - hgt + 10 * s], fill=(242, 206, 158, 255))
    pd.ellipse([cx - top_w / 2 + 7 * s, base - hgt - 3 * s,
                cx + top_w / 2 - 7 * s, base - hgt + 8 * s], fill=(128, 80, 44, 255))
    img.alpha_composite(ped)

    # 火焰：水滴形 —— 底下圆鼓鼓，顶上收成尖，外橙内奶白
    def _bezier(p0, p1, p2, n=44):
        out = []
        for i in range(n + 1):
            t = i / n
            out.append(((1 - t) ** 2 * p0[0] + 2 * (1 - t) * t * p1[0] + t * t * p2[0],
                        (1 - t) ** 2 * p0[1] + 2 * (1 - t) * t * p1[1] + t * t * p2[1]))
        return out

    def flame(width, height, base_y, top_col, bot_col):
        """base_y 是火苗底边的高度；火苗从这里往上烧到 base_y - height。"""
        w, h = width, height
        tip = (cx, base_y - h)
        bl, br = (cx - w, base_y), (cx + w, base_y)
        cl = (cx - w * 1.22, base_y - h * 0.36)     # 左腰往外鼓
        cr = (cx + w * 1.22, base_y - h * 0.36)
        left = _bezier(bl, cl, tip)
        right = _bezier(br, cr, tip)
        pts = left + right[::-1]

        shape = blank()
        ImageDraw.Draw(shape).polygon(pts, fill=(255, 255, 255, 255))
        shape = shape.filter(ImageFilter.GaussianBlur(1.6 * s))   # 边缘柔一点

        grad = blank()
        gd = ImageDraw.Draw(grad)
        layers = 40
        for i in range(layers):
            t = i / layers                            # 0 = 底，1 = 尖
            y = base_y - h * t
            col = tuple(round(a + (b - a) * t) for a, b in zip(bot_col, top_col))
            gd.rectangle([cx - w * 1.6, y - h / layers - 1,
                          cx + w * 1.6, y + 2], fill=col + (255,))
        return Image.composite(grad, blank(), shape.split()[3])

    mouth = base - 30 * s
    img.alpha_composite(flame(42 * s, 86 * s, mouth, (255, 118, 14), (255, 208, 84)))
    img.alpha_composite(flame(26 * s, 60 * s, mouth + 1 * s, (255, 172, 40), (255, 244, 188)))
    img.alpha_composite(flame(13 * s, 33 * s, mouth + 2 * s, (255, 232, 150), (255, 255, 255)))


# ---------------------------------------------------------------- 宝箱
def draw_chest(img, r, c):
    cx, cy = cell_center(r, c)
    cy += 6 * SS
    s = SPR * SS

    # 背后的太阳光
    rays = blank()
    rd = ImageDraw.Draw(rays)
    n = 20
    for i in range(n):
        a0 = i * 360 / n
        a1 = a0 + 360 / n / 2
        for R, alpha in ((96 * s, 120), (58 * s, 150)):
            pts = [(cx, cy)]
            for a in (a0, a1):
                pts.append((cx + R * math.cos(math.radians(a)),
                            cy + R * math.sin(math.radians(a))))
            rd.polygon(pts, fill=(255, 209, 84, alpha))
    rd.ellipse([cx - 40 * s, cy - 40 * s, cx + 40 * s, cy + 40 * s],
               fill=(255, 236, 160, 165))
    img.alpha_composite(rays.filter(ImageFilter.GaussianBlur(2 * s)))

    w, h = 78 * s, 52 * s
    box = blank()
    bd = ImageDraw.Draw(box)
    bd.rounded_rectangle([cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2],
                         radius=9 * s, fill=(206, 136, 44, 255))
    bd.rounded_rectangle([cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2],
                         radius=9 * s, outline=(122, 74, 22, 255), width=int(round(3 * s)))
    bd.rounded_rectangle([cx - w / 2 - 2 * s, cy - h / 2 - 13 * s,
                          cx + w / 2 + 2 * s, cy - h / 2 + 10 * s],
                         radius=9 * s, fill=(236, 170, 72, 255))
    bd.rounded_rectangle([cx - w / 2 - 2 * s, cy - h / 2 - 13 * s,
                          cx + w / 2 + 2 * s, cy - h / 2 + 10 * s],
                         radius=9 * s, outline=(122, 74, 22, 255), width=int(round(3 * s)))
    for dx in (-w / 3, w / 3):
        bd.rounded_rectangle([cx + dx - 4.5 * s, cy - h / 2 - 11 * s,
                              cx + dx + 4.5 * s, cy + h / 2 - 1 * s],
                             radius=3 * s, fill=(252, 212, 118, 255))
    bd.rounded_rectangle([cx - 12 * s, cy - 11 * s, cx + 12 * s, cy + 7 * s],
                         radius=4 * s, fill=(255, 232, 140, 255))
    bd.rounded_rectangle([cx - 12 * s, cy - 11 * s, cx + 12 * s, cy + 7 * s],
                         radius=4 * s, outline=(150, 96, 24, 255), width=int(round(2 * s)))
    bd.ellipse([cx - 3.5 * s, cy - 5 * s, cx + 3.5 * s, cy + 2 * s], fill=(120, 72, 20, 255))
    bd.rectangle([cx - 1.6 * s, cy + 1 * s, cx + 1.6 * s, cy + 6 * s], fill=(120, 72, 20, 255))
    img.alpha_composite(box)

    # 箱子上飘的光点
    sparks = blank()
    sd = ImageDraw.Draw(sparks)
    for _ in range(18):
        a = random.uniform(0, math.pi * 2)
        d = random.uniform(45 * s, 92 * s)
        px, py = cx + math.cos(a) * d, cy + math.sin(a) * d * 0.85
        rr = random.uniform(1.6 * s, 3.4 * s)
        sd.ellipse([px - rr, py - rr, px + rr, py + rr], fill=(255, 248, 200, 200))
    img.alpha_composite(sparks.filter(ImageFilter.GaussianBlur(1.1 * s)))


# ---------------------------------------------------------------- 黑鼠
def draw_rat(img, r, c):
    """黑色小鼠剪影，朝右。"""
    cx, cy = cell_center(r, c)
    cx += 2 * SS
    cy += 10 * SS
    s = SPR * SS

    sh = blank()
    ImageDraw.Draw(sh).ellipse([cx - 50 * s, cy + 6 * s, cx + 50 * s, cy + 30 * s],
                               fill=(0, 0, 0, 90))
    img.alpha_composite(sh.filter(ImageFilter.GaussianBlur(6 * s)))

    body = blank()
    d = ImageDraw.Draw(body)
    black = (22, 24, 28, 255)

    # 尾巴从屁股后面甩出去
    pts = []
    for i in range(41):
        t = i / 40
        pts.append((cx - 38 * s - 56 * s * t,
                    cy + 4 * s - 44 * s * (t ** 1.7)))
    d.line(pts, fill=black, width=int(8 * s), joint="curve")
    lx, ly = pts[-1]
    d.ellipse([lx - 4 * s, ly - 4 * s, lx + 4 * s, ly + 4 * s], fill=black)

    d.ellipse([cx - 44 * s, cy - 26 * s, cx + 22 * s, cy + 22 * s], fill=black)
    d.ellipse([cx + 8 * s, cy - 28 * s, cx + 50 * s, cy + 10 * s], fill=black)
    d.polygon([(cx + 16 * s, cy - 24 * s), (cx + 23 * s, cy - 44 * s),
               (cx + 37 * s, cy - 22 * s)], fill=black)
    d.polygon([(cx + 34 * s, cy - 22 * s), (cx + 43 * s, cy - 41 * s),
               (cx + 50 * s, cy - 18 * s)], fill=black)
    d.ellipse([cx - 32 * s, cy + 12 * s, cx - 13 * s, cy + 25 * s], fill=black)
    d.ellipse([cx - 4 * s, cy + 12 * s, cx + 15 * s, cy + 25 * s], fill=black)
    d.ellipse([cx + 27 * s, cy - 15 * s, cx + 34 * s, cy - 8 * s],
              fill=(246, 246, 246, 235))
    img.alpha_composite(body)


# ---------------------------------------------------------------- 组装
def torch_cells():
    """火把摆在紧挨着石板（且只挨着一块）的水格上，围着路亮一圈。"""
    cells = []
    for r in range(-1, ROWS + 1):
        for c in range(-1, COLS + 1):
            if (r, c) in PATH:
                continue
            nb = [(r + dr, c + dc) for dr, dc in ((-1, 0), (1, 0), (0, -1), (0, 1))]
            if sum(1 for p in nb if p in PATH) == 1 and (r - 1, c) not in PATH:
                cells.append((r, c))
    return cells


def main():
    random.seed(SEED)
    img = draw_water()

    # 整条路先在海水上投一层影子，路才像浮着的石板
    shadow = blank()
    sd = ImageDraw.Draw(shadow)
    for (r, c) in PATH:
        x0, y0, x1, y1 = cell_box(r, c)
        sd.rounded_rectangle([x0 + 2 * SS, y0 + 8 * SS, x1 + 2 * SS, y1 + 8 * SS],
                             radius=10 * SS, fill=(4, 62, 76, 120))
    img.alpha_composite(shadow.filter(ImageFilter.GaussianBlur(8 * SS)))

    for rc in torch_cells():
        draw_torch(img, *rc, scale=random.uniform(0.68, 0.78))

    for rc in sorted(PATH):
        draw_tile(img, *rc)

    if CHEST:
        draw_chest(img, *CHEST)
    if RAT:
        draw_rat(img, *RAT)

    # 四周压暗一点，画面更聚光
    vig = blank()
    vd = ImageDraw.Draw(vig)
    vd.rectangle([0, 0, CW, CH], outline=(0, 46, 60, 120), width=int(70 * SS))
    vig = vig.filter(ImageFilter.GaussianBlur(55 * SS))
    img = Image.alpha_composite(img, vig)

    out = img.convert("RGB").resize((W, H), Image.LANCZOS)
    out.save(Path(__file__).resolve().parent / "地图2.png")
    print("已生成 地图2.png", out.size)


if __name__ == "__main__":
    main()
