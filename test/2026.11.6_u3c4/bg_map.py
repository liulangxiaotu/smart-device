# -*- coding: utf-8 -*-
"""生成 turtle 用的「漂浮绿岛」地图背景，输出 bg.gif（900x650，和 12_18_1714.py 的 setup(900, 650, 0, 0) 配套）。

只依赖 Pillow：
    pip install pillow
    python3 bg_map.py

画面：蓝色海面上漂着 5 座带橙色岩石、紫色水晶和米色鹅卵石的绿岛，
中间散布棕色踏脚石、白色水纹和波光，可以直接当 turtle.bgpic('bg.gif') 用。
随机种子固定（SEED = 20261218），重跑结果一致。
"""

import math
import random
from pathlib import Path

from PIL import Image, ImageChops, ImageDraw, ImageFilter

# ---------------------------------------------------------------- 画布参数
W, H = 900, 650          # 输出尺寸：和 turtle.setup(900, 650, 0, 0) 配套
DW, DH = 800, 600        # 设计稿坐标：下面的坐标都按 800x600 写，绘制时按比例放大
SX, SY = W / DW, H / DH
SS = 2                   # 2 倍超采样，最后缩回 1 倍，边缘更干净
CW, CH = W * SS, H * SS
SEED = 20261218

OUT = Path(__file__).with_name("bg.gif")


# ---------------------------------------------------------------- 基础工具
def sc(v):
    """设计稿上的长度 -> 超采样画布上的像素。"""
    return v * SS * SX


def spp(pts):
    return [(x * SX * SS, y * SY * SS) for x, y in pts]


def blank():
    return Image.new("RGBA", (CW, CH), (0, 0, 0, 0))


def add(base, layer, blur=0):
    """把 layer 叠到 base 上；blur 为 1x 像素半径。"""
    if blur:
        layer = layer.filter(ImageFilter.GaussianBlur(sc(blur)))
    base.alpha_composite(layer)


def mask_for_poly(pts, blur=0):
    m = Image.new("L", (CW, CH), 0)
    ImageDraw.Draw(m).polygon(spp(pts), fill=255)
    if blur:
        m = m.filter(ImageFilter.GaussianBlur(sc(blur)))
    return m


def mask_layer(layer, mask):
    alpha = layer.getchannel("A")
    layer.putalpha(ImageChops.multiply(alpha, mask))
    return layer


def rgb(c, a=255):
    return (c[0], c[1], c[2], a)


def gradient_image(w, h, c1, c2, angle=45):
    """线性渐变图；先在低分辨率算，再放大，快且足够平滑。"""
    lw = 96
    lh = max(2, round(lw * h / max(1, w)))
    ang = math.radians(angle)
    dx, dy = math.cos(ang), math.sin(ang)
    projs = [x * dx + y * dy for x in (0, lw - 1) for y in (0, lh - 1)]
    pmin, pmax = min(projs), max(projs)
    span = (pmax - pmin) or 1.0
    low = Image.new("RGB", (lw, lh))
    px = low.load()
    for y in range(lh):
        for x in range(lw):
            t = ((x * dx + y * dy) - pmin) / span
            px[x, y] = (
                round(c1[0] + (c2[0] - c1[0]) * t),
                round(c1[1] + (c2[1] - c1[1]) * t),
                round(c1[2] + (c2[2] - c1[2]) * t),
            )
    return low.resize((w, h), Image.Resampling.BICUBIC)


# ---------------------------------------------------------------- 形状
def _radial(a, seed, rough=0.09):
    rnd = random.Random(seed)
    phases = [rnd.uniform(0, 2 * math.pi) for _ in range(4)]
    amps = (0.052, 0.030, 0.017, 0.009)
    wobble = sum(amps[k] * math.sin((k + 2) * a + phases[k]) for k in range(4))
    return 1.0 + wobble * (rough / 0.09)


def shape_pts(cx, cy, rx, ry, seed, rot=0.0, rough=0.115, extra=0.0,
              wave=0.0, wave_k=3, wave_phase=0.0, n=150, arc=None):
    """有机椭圆轮廓；extra 让轮廓整体外扩/内缩，wave 叠加水波纹起伏。"""
    r = math.radians(rot)
    cr, sr = math.cos(r), math.sin(r)
    pts = []
    if arc is None:
        angles = [2 * math.pi * i / n for i in range(n)]
    else:
        a0, a1 = arc
        angles = [a0 + (a1 - a0) * i / n for i in range(n + 1)]
    for a in angles:
        rad = _radial(a, seed, rough)
        if wave:
            rad *= 1.0 + wave * math.sin(wave_k * a + wave_phase)
        x = (rx * rad + extra) * math.cos(a)
        y = (ry * rad + extra) * math.sin(a)
        pts.append((cx + x * cr - y * sr, cy + x * sr + y * cr))
    return pts


def ellipse_pts(cx, cy, rx, ry, rot=0.0, n=44):
    r = math.radians(rot)
    cr, sr = math.cos(r), math.sin(r)
    pts = []
    for i in range(n):
        a = 2 * math.pi * i / n
        x, y = rx * math.cos(a), ry * math.sin(a)
        pts.append((cx + x * cr - y * sr, cy + x * sr + y * cr))
    return pts


def local_to_world(spec, lx, ly):
    """岛屿局部坐标（-1~1，按 rx/ry 归一化）-> 画布坐标。"""
    r = math.radians(spec["rot"])
    cr, sr = math.cos(r), math.sin(r)
    dx, dy = lx * spec["rx"], ly * spec["ry"]
    return (spec["cx"] + dx * cr - dy * sr, spec["cy"] + dx * sr + dy * cr)


def fill_blob_gradient(base, pts, c1, c2, angle=45, alpha=255):
    xs = [p[0] for p in pts]
    ys = [p[1] for p in pts]
    x0, y0 = max(0, int(min(xs) * SX * SS) - 2), max(0, int(min(ys) * SY * SS) - 2)
    x1, y1 = min(CW, int(max(xs) * SX * SS) + 3), min(CH, int(max(ys) * SY * SS) + 3)
    w, h = max(1, x1 - x0), max(1, y1 - y0)
    mask = Image.new("L", (w, h), 0)
    ImageDraw.Draw(mask).polygon([(x * SX * SS - x0, y * SY * SS - y0) for x, y in pts], fill=255)
    grad = gradient_image(w, h, c1, c2, angle).convert("RGBA")
    if alpha < 255:
        grad.putalpha(alpha)
    layer = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    layer.paste(grad, (0, 0), mask)
    base.alpha_composite(layer, (x0, y0))


# ---------------------------------------------------------------- 海水
def draw_water():
    base = gradient_image(CW, CH, (86, 180, 243), (42, 136, 220), 78).convert("RGBA")

    # 大块柔和亮斑/暗斑，让水面有深浅
    soft = blank()
    d = ImageDraw.Draw(soft)
    light = (150, 220, 252, 62)
    for cx, cy, rx, ry, rot, a in [
        (133, 89, 267, 86, -10, 70),
        (622, 80, 213, 66, 8, 58),
        (418, 342, 276, 69, -6, 62),
        (684, 469, 204, 60, 14, 55),
        (204, 506, 222, 68, -8, 60),
        (462, 581, 204, 58, 4, 52),
        (373, 202, 160, 43, 0, 46),
    ]:
        d.polygon(spp(ellipse_pts(cx, cy, rx, ry, rot)), fill=rgb(light, a))
    dark = (26, 112, 204, 62)
    for cx, cy, rx, ry, rot, a in [
        (462, 233, 178, 54, 8, 64),
        (80, 403, 138, 52, -10, 58),
        (756, 295, 160, 54, 6, 56),
        (329, 511, 156, 45, 2, 54),
        (293, 61, 169, 49, -6, 48),
        (524, 394, 142, 43, 10, 44),
    ]:
        d.polygon(spp(ellipse_pts(cx, cy, rx, ry, rot)), fill=rgb(dark, a))
    add(base, soft, blur=18)

    # 几道较清晰的波浪带
    bands = blank()
    bd = ImageDraw.Draw(bands)
    for cx, cy, rx, ry, rot, col, a in [
        (222, 262, 230, 30, 8, (162, 226, 253), 64),
        (675, 215, 195, 26, -8, (162, 226, 253), 58),
        (780, 553, 210, 32, 5, (162, 226, 253), 54),
        (160, 169, 185, 24, -12, (150, 221, 252), 50),
        (382, 234, 170, 24, 8, (150, 221, 252), 48),
        (613, 197, 178, 26, -8, (162, 226, 253), 50),
        (462, 394, 178, 28, 4, (150, 221, 252), 46),
        (533, 562, 186, 24, -6, (162, 226, 253), 46),
        (71, 572, 178, 28, 0, (162, 226, 253), 44),
        (124, 366, 178, 26, -6, (30, 120, 212), 52),
        (444, 431, 213, 28, 4, (30, 120, 212), 50),
        (578, 131, 151, 22, 6, (30, 120, 212), 44),
        (311, 66, 169, 24, -6, (30, 120, 212), 40),
        (755, 338, 151, 26, 8, (30, 120, 212), 44),
        (267, 525, 169, 24, 2, (30, 120, 212), 42),
    ]:
        bd.polygon(spp(ellipse_pts(cx, cy, rx, ry, rot)), fill=rgb(col, a))
    add(base, bands, blur=7)

    # 细碎水纹弧线
    arcs = blank()
    ad = ImageDraw.Draw(arcs)
    rnd = random.Random(SEED + 21)
    for _ in range(34):
        x, y = rnd.uniform(20, W - 150), rnd.uniform(20, H - 80)
        w = rnd.uniform(60, 180)
        h = w * rnd.uniform(0.30, 0.48)
        a0 = rnd.choice((195, 200, 205, 210, 330, 335, 340))
        ad.arc([sc(x), sc(y), sc(x + w), sc(y + h)], a0, a0 + rnd.uniform(95, 150),
               fill=(228, 250, 255, rnd.randint(58, 104)), width=max(1, round(sc(1.9))))
    add(base, arcs, blur=1.2)

    # 左上角的水光亮点
    sparks = blank()
    sd = ImageDraw.Draw(sparks)
    for x, y, r, a in [
        (36, 32, 6.2, 240), (68, 15, 3.3, 220), (100, 48, 7.0, 240),
        (146, 23, 3.1, 215), (186, 64, 3.9, 225), (31, 88, 2.7, 200),
        (116, 94, 2.3, 190), (86, 128, 4.0, 215), (224, 40, 2.7, 200),
        (270, 21, 2.1, 175), (492, 39, 2.7, 185), (752, 110, 2.9, 195),
        (634, 438, 2.3, 170), (31, 526, 2.5, 180), (380, 340, 1.9, 160),
        (622, 82, 2.5, 185), (350, 82, 2.3, 180),
    ]:
        sd.polygon(spp(ellipse_pts(x, y, r, r * 0.86, 0)), fill=(244, 252, 255, a))
    add(base, sparks, blur=0.7)
    return base


# ---------------------------------------------------------------- 小物件
def draw_pebble(layer, x, y, r, rot, seed, tone=0):
    """米色鹅卵石：小阴影 + 主体 + 高光。"""
    d = ImageDraw.Draw(layer)
    d.polygon(spp(ellipse_pts(x + r * 0.18, y + r * 0.34, r * 1.15, r * 0.62, rot)),
              fill=(48, 86, 36, 105))
    body = [(226, 206, 168), (214, 192, 152), (201, 177, 137)][tone % 3]
    d.polygon(spp(ellipse_pts(x, y, r * 1.28, r * 0.88, rot)), fill=rgb(body))
    d.polygon(spp(ellipse_pts(x - r * 0.28, y - r * 0.24, r * 0.52, r * 0.30, rot)),
              fill=(243, 230, 204, 180))
    d.polygon(spp(ellipse_pts(x + r * 0.32, y + r * 0.36, r * 0.62, r * 0.28, rot)),
              fill=(178, 152, 114, 170))


def draw_rock(layer, x, y, size, rot, seed):
    """橙红色岩石：深色底 + 顶面 + 高光面 + 暗面。"""
    rnd = random.Random(seed)
    d = ImageDraw.Draw(layer)
    n = 6
    angles = sorted(rnd.uniform(0, 2 * math.pi) for _ in range(n))
    radii = [rnd.uniform(0.78, 1.08) * size for _ in range(n)]
    r = math.radians(rot)
    cr, sr = math.cos(r), math.sin(r)

    def poly(scale, dx, dy):
        pts = []
        for a, rad in zip(angles, radii):
            px, py = rad * scale * math.cos(a), rad * scale * 0.86 * math.sin(a)
            pts.append((x + dx + px * cr - py * sr, y + dy + px * sr + py * cr))
        return pts

    d.polygon(spp(ellipse_pts(x + size * 0.28, y + size * 0.62, size * 1.02, size * 0.42, rot)),
              fill=(38, 76, 32, 100))                       # 落在岛上的影子
    d.polygon(spp(poly(1.0, 0, size * 0.22)), fill=(118, 50, 28))     # 深色侧面
    d.polygon(spp(poly(0.90, -size * 0.04, -size * 0.06)), fill=(198, 96, 48))  # 主体
    d.polygon(spp(poly(0.74, -size * 0.18, -size * 0.28)), fill=(234, 134, 68))  # 顶面
    d.polygon(spp(poly(0.46, -size * 0.32, -size * 0.40)), fill=(250, 176, 106))  # 高光面
    d.polygon(spp(poly(0.58, size * 0.26, size * 0.08)), fill=(164, 70, 34, 195))  # 暗面


def draw_shard(layer, x, y, width, height, tilt, front=1.0):
    """一块紫色水晶：多切面。"""
    r = math.radians(tilt)
    cr, sr = math.cos(r), math.sin(r)

    def tf(pts):
        return [(x + px * cr - py * sr, y + px * sr + py * cr) for px, py in pts]

    w, h = width, height
    A = (0, -h)
    B = (0.56 * w, -0.34 * h)
    C = (0.46 * w, 0.56 * h)
    D = (0.04 * w, 0.92 * h)
    E = (-0.52 * w, 0.58 * h)
    F = (-0.58 * w, -0.30 * h)
    G = (0.02 * w, -0.06 * h)
    d = ImageDraw.Draw(layer)
    d.polygon(spp(tf([A, B, C, D, E, F])), fill=(82, 34, 178))          # 暗底
    d.polygon(spp(tf([A, F, E, D, G])), fill=(196, 128, 255))           # 左亮面
    d.polygon(spp(tf([A, B, C, D, G])), fill=(132, 62, 232))            # 右主面
    d.polygon(spp(tf([A, B, G])), fill=(232, 202, 255))                 # 顶部高光
    d.polygon(spp(tf([G, C, D])), fill=(94, 40, 194, 235))              # 底部暗面
    gl = 0.5 + 0.5 * front
    d.polygon(spp(tf([(0.05 * w, -0.72 * h), (0.34 * w, -0.38 * h),
                      (0.28 * w, 0.0), (0.08 * w, -0.2 * h)])),
              fill=(245, 238, 255, round(170 * gl)))


def draw_crystal_cluster(layer, x, y, size, seed, facing=1):
    """紫色水晶簇：几块大小不一的晶体凑在一起。"""
    rnd = random.Random(seed)
    d = ImageDraw.Draw(layer)
    d.polygon(spp(ellipse_pts(x + size * 0.12, y + size * 0.42, size * 1.25, size * 0.5, 0)),
              fill=(38, 74, 34, 115))
    back = [(-0.56, 0.18, 0.72, -22), (0.54, 0.20, 0.66, 24), (0.02, 0.34, 0.56, 3)]
    for lx, ly, k, tilt in back:
        draw_shard(layer, x + lx * size * facing, y + ly * size,
                   width=size * 0.76 * k, height=size * 0.86 * k,
                   tilt=tilt + rnd.uniform(-5, 5), front=0.55)
    front_shards = [(-0.14, 0.12, 1.0, -6 + rnd.uniform(-4, 4)),
                    (0.32, 0.18, 0.82, 18 + rnd.uniform(-4, 4))]
    for lx, ly, k, tilt in front_shards:
        draw_shard(layer, x + lx * size * facing, y + ly * size,
                   width=size * 0.90 * k, height=size * 1.02 * k,
                   tilt=tilt, front=1.0)


def draw_stone(base, x, y, size, rot, seed):
    """海水里的棕色踏脚石，带白色水花和倒影。"""
    rnd = random.Random(seed)
    n = 7
    angles = sorted(rnd.uniform(0, 2 * math.pi) for _ in range(n))
    radii = [rnd.uniform(0.80, 1.12) * size for _ in range(n)]
    r = math.radians(rot)
    cr, sr = math.cos(r), math.sin(r)

    def poly(scale, dx, dy, sq=1.0):
        pts = []
        for a, rad in zip(angles, radii):
            px, py = rad * scale * math.cos(a), rad * scale * sq * math.sin(a)
            pts.append((x + dx + px * cr - py * sr, y + dy + px * sr + py * cr))
        return pts

    # 贴着石头轮廓的白色水花
    foam = blank()
    fd = ImageDraw.Draw(foam)
    fd.polygon(spp(poly(1.44, 0, size * 0.15, 0.84)), fill=(204, 242, 255, 130))
    fd.polygon(spp(poly(1.24, 0, size * 0.10, 0.80)), fill=(246, 253, 255, 200))
    add(base, foam, blur=2)

    # 水里的一圈暗影
    sh = blank()
    ImageDraw.Draw(sh).polygon(spp(ellipse_pts(x + size * 0.14, y + size * 0.36, size * 1.0, size * 0.42, rot)),
                               fill=(22, 96, 176, 105))
    add(base, sh, blur=3)

    hard = blank()
    d = ImageDraw.Draw(hard)
    d.polygon(spp(poly(1.0, 0, size * 0.20, 0.74)), fill=(68, 43, 33))        # 侧面
    d.polygon(spp(poly(0.90, -size * 0.04, -size * 0.04, 0.74)), fill=(126, 86, 66))  # 顶面
    d.polygon(spp(poly(0.72, -size * 0.16, -size * 0.24, 0.74)), fill=(158, 111, 88))  # 受光面
    d.polygon(spp(poly(0.44, -size * 0.26, -size * 0.34, 0.74)), fill=(190, 139, 113))  # 高光
    d.polygon(spp(poly(0.55, size * 0.24, size * 0.04, 0.74)), fill=(92, 60, 47, 200))  # 暗面
    # 底部被水打湿的亮边
    d.arc([sc(x - size * 1.02), sc(y - size * 0.42), sc(x + size * 1.02), sc(y + size * 0.48)],
          20, 160, fill=(226, 246, 255, 170), width=max(1, round(sc(2.0))))
    add(base, hard)


# ---------------------------------------------------------------- 岛屿
ISLANDS = [
    {
        "cx": 400, "cy": 114, "rx": 140, "ry": 90, "rot": -10, "seed": 11,
        "patches": [(0.02, 0.16, 0.46, 0.18, -8), (0.36, -0.40, 0.23, 0.09, 12),
                    (-0.38, 0.34, 0.20, 0.08, 2)],
        "rocks": [(-0.56, 0.15, 25, 12), (0.56, -0.18, 26, -22), (0.71, 0.22, 17, 32)],
        "crystals": [],
        "pebbles": 15,
    },
    {
        "cx": 147, "cy": 314, "rx": 135, "ry": 97, "rot": 4, "seed": 23,
        "patches": [(0.06, -0.02, 0.42, 0.17, 8), (0.34, 0.36, 0.22, 0.08, -12),
                    (-0.38, -0.46, 0.18, 0.07, 0)],
        "rocks": [(-0.64, 0.28, 20, 14), (-0.42, 0.54, 16, -12), (0.30, 0.58, 14, 28)],
        "crystals": [(-0.53, -0.26, 19, 3)],
        "pebbles": 16,
    },
    {
        "cx": 668, "cy": 323, "rx": 148, "ry": 101, "rot": -4, "seed": 37,
        "patches": [(-0.14, 0.06, 0.45, 0.18, -6), (0.31, -0.42, 0.23, 0.09, 12),
                    (-0.44, 0.42, 0.18, 0.08, 0)],
        "rocks": [(0.58, -0.38, 26, 20), (0.74, 0.10, 17, 42)],
        "crystals": [(0.53, 0.38, 20, 7)],
        "pebbles": 15,
    },
    {
        "cx": 147, "cy": 548, "rx": 148, "ry": 92, "rot": -6, "seed": 41,
        "patches": [(0.20, -0.02, 0.43, 0.17, 8), (-0.36, -0.26, 0.20, 0.08, 0),
                    (0.34, 0.50, 0.22, 0.08, 0)],
        "rocks": [(-0.50, -0.34, 24, 14), (-0.24, -0.52, 18, -24), (0.44, 0.16, 16, 25)],
        "crystals": [(-0.54, 0.02, 19, 5)],
        "pebbles": 16,
    },
    {
        "cx": 668, "cy": 561, "rx": 162, "ry": 90, "rot": 6, "seed": 53,
        "patches": [(0.14, -0.10, 0.47, 0.19, -5), (-0.36, 0.14, 0.23, 0.09, 10),
                    (0.44, 0.36, 0.18, 0.08, 0)],
        "rocks": [(0.34, -0.46, 37, 18), (0.62, -0.22, 24, 40), (-0.56, 0.02, 20, 10)],
        "crystals": [(-0.34, -0.02, 20, 9), (0.36, -0.04, 14, 15)],
        "pebbles": 16,
    },
]


def draw_island(base, spec):
    cx, cy, rx, ry, rot, seed = (spec[k] for k in ("cx", "cy", "rx", "ry", "rot", "seed"))
    top_pts = shape_pts(cx, cy - 2, rx * 0.985, ry * 0.985, seed, rot, rough=0.115)

    # 1) 外围水光 / 暗影
    halo = blank()
    hd = ImageDraw.Draw(halo)
    hd.polygon(spp(shape_pts(cx, cy + 8, rx, ry, seed, rot, rough=0.115, extra=34)),
               fill=(176, 230, 255, 46))
    add(base, halo, blur=18)

    shadow = blank()
    ImageDraw.Draw(shadow).polygon(
        spp(shape_pts(cx + 10, cy + 18, rx, ry, seed, rot, rough=0.115, extra=8)),
        fill=(20, 104, 190, 92))
    add(base, shadow, blur=13)

    # 2) 白色浪花圈（里圈 + 下方外圈）
    foam = blank()
    fd = ImageDraw.Draw(foam)
    ring1 = shape_pts(cx, cy + 5, rx, ry, seed, rot, rough=0.115, extra=12,
                      wave=0.034, wave_k=4, wave_phase=0.8)
    fd.line(spp(ring1 + [ring1[0]]), fill=(240, 252, 255, 190),
            width=max(2, round(sc(4.0))), joint="curve")
    ring2 = shape_pts(cx, cy + 8, rx, ry, seed, rot, rough=0.115, extra=24,
                      wave=0.042, wave_k=3, wave_phase=2.1, arc=(0.18, 2.82))
    fd.line(spp(ring2), fill=(232, 249, 255, 155),
            width=max(2, round(sc(3.2))), joint="curve")
    add(base, foam, blur=2.2)

    # 3) 岛体厚度：深色底 -> 中间层 -> 顶面渐变
    under = shape_pts(cx, cy + 11, rx * 1.005, ry * 1.005, seed, rot, rough=0.115)
    fill_blob_gradient(base, under, (52, 94, 36), (38, 76, 30), 90)
    mid = shape_pts(cx, cy + 5, rx, ry, seed, rot, rough=0.115)
    fill_blob_gradient(base, mid, (96, 148, 52), (62, 106, 40), 90)
    fill_blob_gradient(base, top_pts, (186, 224, 88), (106, 172, 54), 48)

    top_mask = mask_for_poly(top_pts)

    # 4) 顶面软细节：亮斑、暗斑、投影
    soft = blank()
    sd = ImageDraw.Draw(soft)
    for lx, ly, pw, ph, ang in spec["patches"]:
        px, py = local_to_world(spec, lx, ly)
        sd.polygon(spp(ellipse_pts(px, py - 2, pw * rx, ph * ry, ang)),
                   fill=(202, 238, 108, 205))
    # 左上受光、右下略暗
    hx, hy = local_to_world(spec, -0.26, -0.38)
    sd.polygon(spp(ellipse_pts(hx, hy, rx * 0.54, ry * 0.32, rot - 12)),
               fill=(238, 250, 168, 80))
    dx0, dy0 = local_to_world(spec, 0.05, 0.56)
    sd.polygon(spp(ellipse_pts(dx0, dy0, rx * 0.76, ry * 0.27, rot)),
               fill=(64, 118, 42, 92))
    # 岩石 / 水晶的落影
    for lx, ly, size, _rot in spec["rocks"]:
        px, py = local_to_world(spec, lx, ly)
        sd.polygon(spp(ellipse_pts(px + size * 0.28, py + size * 0.58, size * 1.02, size * 0.42, rot)),
                   fill=(42, 82, 36, 110))
    for lx, ly, size, _sd in spec["crystals"]:
        px, py = local_to_world(spec, lx, ly)
        sd.polygon(spp(ellipse_pts(px + size * 0.14, py + size * 0.44, size * 1.25, size * 0.5, 0)),
                   fill=(42, 82, 36, 120))
    soft = mask_layer(soft, top_mask)
    add(base, soft, blur=4.5)

    # 5) 顶面硬细节：小坐标点、鹅卵石、岩石、水晶
    hard = blank()
    hd2 = ImageDraw.Draw(hard)
    rnd = random.Random(seed * 7 + 3)

    # 草点 / 亮色碎点
    for _ in range(46):
        a = rnd.uniform(0, 2 * math.pi)
        rad = rnd.uniform(0.08, 0.78)
        lx, ly = rad * math.cos(a), rad * math.sin(a) * 0.9 + 0.06
        px, py = local_to_world(spec, lx, ly)
        r = rnd.uniform(0.9, 2.6)
        col = rnd.choice([(214, 242, 140), (198, 232, 118), (166, 208, 84),
                          (232, 246, 176), (146, 194, 72)])
        hd2.polygon(spp(ellipse_pts(px, py, r * 1.25, r * 0.9, rnd.uniform(0, 180))),
                    fill=rgb(col, rnd.randint(200, 245)))

    # 鹅卵石（尽量避开岩石和水晶）
    avoid = []
    for lx, ly, size, _ in spec["rocks"]:
        avoid.append((lx, ly, 0.9 * size / rx + 0.05))
    for lx, ly, size, _ in spec["crystals"]:
        avoid.append((lx, ly, 0.9 * size / rx + 0.05))
    placed = 0
    tries = 0
    while placed < spec["pebbles"] and tries < 400:
        tries += 1
        a = rnd.uniform(0, 2 * math.pi)
        rad = rnd.uniform(0.40, 0.88)
        lx, ly = rad * math.cos(a), rad * math.sin(a) * 0.95 + 0.14
        ok = True
        for ax, ay, ar in avoid:
            if math.hypot(lx - ax, ly - ay) < ar:
                ok = False
                break
        if not ok:
            continue
        r = rnd.choice([3.1, 3.7, 4.3, 5.0, 5.8, 6.6])
        px, py = local_to_world(spec, lx, ly)
        draw_pebble(hard, px, py, r, rnd.uniform(-25, 25), seed + placed, tone=placed)
        placed += 1

    for lx, ly, size, rrot in spec["rocks"]:
        px, py = local_to_world(spec, lx, ly)
        draw_rock(hard, px, py, size, rrot, seed * 31 + int(size))
    for lx, ly, size, face in spec["crystals"]:
        px, py = local_to_world(spec, lx, ly)
        draw_crystal_cluster(hard, px, py, size, seed * 17 + int(size), facing=face)

    hard = mask_layer(hard, top_mask)
    add(base, hard)


# ---------------------------------------------------------------- 踏脚石与装饰
STONES = [
    (544, 165, 22, 14, 1), (580, 186, 12, -10, 2),
    (281, 201, 16, -6, 3), (308, 225, 11, 20, 4),
    (286, 377, 14, 10, 5), (306, 429, 17, -8, 6), (350, 450, 12, 15, 7),
    (405, 289, 20, -12, 8), (452, 303, 13, 8, 9), (487, 276, 11, 20, 10),
    (416, 476, 23, 5, 11), (466, 514, 13, -15, 12), (495, 528, 16, 10, 13),
    (565, 459, 17, -5, 14), (613, 457, 11, 18, 15),
    (354, 559, 14, 12, 16), (398, 583, 10, -8, 17),
    (108, 446, 13, 5, 18), (242, 439, 10, 15, 19),
    (761, 452, 11, 10, 20), (69, 214, 12, -8, 21),
]


def draw_stones(base):
    for x, y, size, rot, num in STONES:
        draw_stone(base, x, y, size, rot, SEED + 100 + num)


def draw_sparkles(base):
    sp = blank()
    d = ImageDraw.Draw(sp)
    for x, y, r, a in [
        (342, 60, 2.4, 190), (613, 330, 2.2, 170), (756, 146, 2.5, 180),
        (521, 531, 2.0, 165), (32, 328, 2.0, 160), (210, 244, 2.0, 150),
    ]:
        d.polygon(spp(ellipse_pts(x, y, r, r * 0.86, 0)), fill=(244, 252, 255, a))
    add(base, sp, blur=0.8)


# ---------------------------------------------------------------- 主流程
def main():
    img = draw_water()
    draw_stones(img)
    for spec in ISLANDS:
        draw_island(img, spec)
    draw_sparkles(img)

    rgb_img = img.convert("RGB").resize((W, H), Image.Resampling.LANCZOS)
    gif = rgb_img.quantize(colors=256, method=Image.Quantize.MEDIANCUT,
                           dither=Image.Dither.FLOYDSTEINBERG)
    gif.save(OUT, "GIF", optimize=True)
    print(f"已生成 {OUT.name}: {gif.size[0]}x{gif.size[1]}, {OUT.stat().st_size} 字节")


if __name__ == "__main__":
    main()
