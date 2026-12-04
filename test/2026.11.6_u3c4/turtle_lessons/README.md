# turtle 知识点示例

课程里每个知识点一个小文件，**直接运行其中一个**就能看到效果。

> 注意：一个 Python 进程只能开一个 turtle 窗口，所以这里按知识点拆成 44 个文件，不要把它们合并到一个文件里跑（合并后第二次 `turtle.shape()` 会抛 `turtle.Terminator`）。

## 运行方式

```bash
cd 2026.11.6_u3c4/turtle_lessons
python3 05_circle_radius.py
```

在 VS Code 里也可以打开某个文件后按「运行 Python 文件」（`settings.json` 已配置成以文件所在目录为工作目录）。

## 目录

### 基础

| 文件 | 知识点 | 要点 |
|---|---|---|
| `01_import_turtle.py` | `import turtle` | 导入后必须写 `turtle.xxx()` |
| `02_from_import.py` | `from turtle import *` | 可以省掉前缀，直接写 `forward()` |
| `03_done.py` | `done()` | 保留窗口，否则窗口一闪而过 |
| `04_multi_turtle.py` | `Turtle()` | 创建多只海龟，各画各的 |

### 圆、点、窗口

| 文件 | 知识点 | 要点 |
|---|---|---|
| `05_circle_radius.py` | `circle(100)` | 第一个参数是**半径** |
| `06_circle_angle.py` | `circle(100, 180)` | 第二个参数是角度，默认 360 |
| `07_circle_negative.py` | `circle(100, -180)` | 角度为负 = 反方向画 |
| `08_circle_steps.py` | `circle(100, 360, 5)` | 第三个参数是边数（正多边形） |
| `09_circle_steps_kw.py` | `circle(100, steps=6)` | 省略角度，用 `steps=` 指定边数 |
| `10_circle_vs_polygon.py` | 圆 vs 多边形 | 多边形是圆的**内接**正多边形 |
| `11_dot.py` | `dot(50)` | 参数是**直径** |
| `12_dot_vs_circle.py` | `dot` vs `circle` | 同样数字，直径和半径差一倍 |
| `20_setup.py` | `setup(宽, 高, 横, 纵)` | 宽高整数=像素，小数=屏幕占比；边距 `None` 居中 |
| `23_bgpic.py` | `bgpic('地图.png')` | 背景图，支持 `.png` / `.gif`（本目录已放好 `地图.png`） |

### 画笔设置

| 文件 | 知识点 | 要点 |
|---|---|---|
| `13_speed.py` | `speed(0)` | 0 是**最快**，不是最慢 |
| `14_pensize.py` | `pensize(10)` | 画笔粗细 |
| `15_shape.py` | `shape('turtle')` | 六种：arrow/turtle/circle/square/triangle/classic |
| `16_hideturtle.py` | `hideturtle()` | 隐藏海龟，只留线 |
| `17_penup_pendown.py` | `penup()` / `pendown()` | 抬笔不出线；启动时默认落笔 |
| `38_pencolor.py` | `pencolor('red')` | 画笔颜色 |
| `39_fillcolor.py` | `fillcolor('red')` | 填充颜色（要配合 `begin_fill`/`end_fill`） |
| `40_bgcolor.py` | `bgcolor('red')` | 画布背景色 |
| `41_color.py` | `color('red', 'blue')` | 一次设置画笔色 + 填充色 |

### 运动与转向

| 文件 | 知识点 | 要点 |
|---|---|---|
| `25_forward.py` | `forward(100)` | 沿当前朝向前进 |
| `26_forward_negative.py` | `forward(-100)` | 参数为负 = 后退 |
| `27_fd.py` | `fd(100)` | `forward` 的简写 |
| `28_backward.py` | `backward(100)` | 后退，朝向不变 |
| `29_backward_negative.py` | `backward(-100)` | 参数为负 = 前进 |
| `30_left.py` | `left(90)` | 左转（只转向，不移动） |
| `31_left_negative.py` | `left(-90)` | 参数为负 = 右转 |
| `32_lt.py` | `lt(90)` | `left` 的简写 |
| `33_right.py` | `right(90)` | 右转 |
| `34_right_negative.py` | `right(-90)` | 参数为负 = 左转 |
| `35_rt.py` | `rt(90)` | `right` 的简写 |
| `18_setheading.py` | `setheading(225)` | 直接设定朝向：0 右、90 上、180 左、270 下 |
| `19_setheading_vs_left.py` | `setheading` vs `left` | `setheading` 是设定，不是转多少 |
| `36_goto.py` | `goto(200, 100)` | 直接前往坐标点，路上留痕 |
| `37_home.py` | `home()` | 回原点，朝向也回到朝右 |

### 填充、文字、坐标

| 文件 | 知识点 | 要点 |
|---|---|---|
| `21_clear.py` | `clear()` | 只清笔迹，位置和状态不变 |
| `22_reset.py` | `reset()` | 清画面 + 海龟回原点 + 状态恢复默认 |
| `24_write.py` | `write(...)` | 写字：内容 / `move` / `align` / `font` 三元组 |
| `42_begin_end_fill.py` | `begin_fill()` + `end_fill()` | 必须成对，夹在中间的图形才会填充 |
| `43_colormode.py` | `colormode(255)` | 之后颜色可用 RGB 整数元组 |
| `44_coordinate_axes.py` | 坐标系 | 原点在画布中心，右 x+、上 y+（画了刻度和坐标轴） |

## 容易混的几组

- `circle()` 收**半径**，`dot()` 收**直径**。
- `clear()` 只擦线，`reset()` 连海龟一起重置。
- `forward`/`backward` 控制**前后**（负数反向），`left`/`right` 控制**转向**（负数反向）。
- `pencolor` 画线，`fillcolor` 填内部，`bgcolor` 是整块画布。
