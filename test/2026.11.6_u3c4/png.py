# 生成“输入 → 计算 → 输出”三步法表格 PNG
from PIL import Image, ImageDraw, ImageFont

W, H = 2800, 1440          # 参考图 1380×696 的 2 倍，字更清楚
M = 20                      # 四周白边
TEAL = (106, 180, 171)
WHITE = (255, 255, 255)
CODE_PAD = 90               # 示例列的左边距

PING = "/System/Library/Fonts/PingFang.ttc"
MENLO = "/System/Library/Fonts/Menlo.ttc"

XS = [M, M + 443, M + 443 + 645, W - M]
YS = [M]
for h in (469, 294, 296, 341):
    YS.append(YS[-1] + h)

_fc = {}


def F(path, size, index=0):
    key = (path, size, index)
    if key not in _fc:
        _fc[key] = ImageFont.truetype(path, size, index=index)
    return _fc[key]


def is_cjk(ch):
    return ord(ch) > 127


def line_w(s, msize, csize):
    w = 0.0
    for ch in s:
        f = F(PING, csize, 2) if is_cjk(ch) else F(MENLO, msize, 0)
        w += f.getlength(ch)
    return w


def block_w(lines, msize, csize):
    return max(line_w(s, msize, csize) for s in lines)


def fit(lines, maxw, maxh, msize, csize, ratio=1.32):
    """按宽/高限制逐步缩小字号，返回 (msize, csize)。"""
    while True:
        lh = round(msize * ratio)
        if block_w(lines, msize, csize) <= maxw and lh * len(lines) <= maxh:
            return msize, csize, lh
        msize = int(msize * 0.97)
        csize = int(csize * 0.97)


def draw_block(d, lines, msize, csize, lh, x, y0, align="left", color=WHITE):
    fm, fc = F(MENLO, msize, 0), F(PING, csize, 2)
    a = max(fm.getmetrics()[0], fc.getmetrics()[0])
    desc = max(fm.getmetrics()[1], fc.getmetrics()[1])
    for i, s in enumerate(lines):
        w = line_w(s, msize, csize)
        px = x if align == "left" else x - w / 2
        baseline = y0 + i * lh + (lh + a - desc) / 2
        for ch in s:
            f = fc if is_cjk(ch) else fm
            d.text((px, baseline), ch, font=f, fill=color, anchor="ls")
            px += f.getlength(ch)


img = Image.new("RGB", (W, H), WHITE)
d = ImageDraw.Draw(img)

# 表格底色
d.rectangle([M, M, W - M, H - M], fill=TEAL)

# 白色网格线（3px @1x → 6px @2x）
LW = 6
for x in XS[1:3]:
    d.rectangle([x - LW / 2, M, x + LW / 2, H - M], fill=WHITE)
for y in YS[1:4]:
    d.rectangle([M, y - LW / 2, W - M, y + LW / 2], fill=WHITE)

# 表头
headers = ["步骤", "知识", "示例"]
for i, t in enumerate(headers):
    cx = (XS[i] + XS[i + 1]) / 2
    cy = (YS[0] + YS[1]) / 2
    size = 92
    while line_w(t, size, size) > (XS[i + 1] - XS[i]) - 60:
        size -= 2
    d.text((cx, cy), t, font=F(PING, size, 5), fill=WHITE, anchor="mm")

rows = [
    ("输入", ["input()", "int()", "float()"],
     ["usd = float(input('请输入美元价格'))",
      "er = float(input('请输入美元兑人民币汇率'))"]),
    ("计算", ["+ - * / % // **"], ["rmb = usd * er"]),
    ("输出", ["print()"], ["print(usd, '美元相当于', rmb, '元人民币')"]),
]

fits = []
for r, (label, know, ex) in enumerate(rows):
    top, bot = YS[r + 1], YS[r + 2]
    fits.append(fit(know, (XS[2] - XS[1]) - 60, (bot - top) - 56, 72, 72))
    fits.append(fit(ex, (XS[3] - XS[2]) - CODE_PAD * 2, (bot - top) - 56, 70, 66))
know_size = min(f[0] for f in fits[0::2])
code_size, cjk_size = min(f[0] for f in fits[1::2]), min(f[1] for f in fits[1::2])
print('统一字号 知识', know_size, '示例', code_size, cjk_size)
lh_know = round(know_size * 1.32)
lh_code = round(code_size * 1.32)

for r, (label, know, ex) in enumerate(rows):
    top, bot = YS[r + 1], YS[r + 2]
    cy = (top + bot) / 2

    # 第一列：步骤名
    size = 84
    while line_w(label, size, size) > (XS[1] - XS[0]) - 60 or size + 20 > (bot - top):
        size -= 2
    d.text(((XS[0] + XS[1]) / 2, cy), label, font=F(PING, size, 2), fill=WHITE, anchor="mm")

    # 第二列：知识点，居中
    maxw = (XS[2] - XS[1]) - 60
    maxh = (bot - top) - 56
    draw_block(d, know, know_size, know_size, lh_know, (XS[1] + XS[2]) / 2,
               cy - lh_know * len(know) / 2, align="center")

    # 第三列：示例，左对齐
    maxw = (XS[3] - XS[2]) - CODE_PAD * 2
    maxh = (bot - top) - 56
    draw_block(d, ex, code_size, cjk_size, lh_code, XS[2] + CODE_PAD,
               cy - lh_code * len(ex) / 2)
    print(f"第{r+1}行 示例宽度 {block_w(ex, code_size, cjk_size):.0f}/{maxw}")

img.save("/Users/warzhou/projects/smart-device/test/2026.11.6_u3c4/输入计算输出_三步法.png")
print("saved", img.size)