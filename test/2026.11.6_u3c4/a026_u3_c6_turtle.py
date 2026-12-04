"""青少年编程等级考试·阅读题目：绘制左边黄色、右边红色的圆。

题目要求：
    1. 圆心在坐标原点 (0, 0)，半径 100；
    2. 右半圆为红色 (red)，左半圆为黄色 (yellow)；
    3. 画笔粗细为 5，画笔黑色，速度设置为 5；
    4. 画笔最后回到坐标原点并隐藏。
"""

import turtle

# ---------- 1. 画笔设置：粗细 5、黑色、速度 5 ----------
turtle.pensize(5)
turtle.pencolor("black")
turtle.speed(5)

# ---------- 2. 右半圆（红色）：从圆的底部 (0, -100) 出发向右，逆时针画 180° ----------
turtle.penup()
turtle.goto(0, -100)
turtle.setheading(0)
turtle.pendown()
turtle.fillcolor("red")
turtle.begin_fill()
turtle.circle(100, 180)
turtle.goto(0, -100)        # 沿中间的竖直直径回到起点，把红色半圆封口
turtle.end_fill()

# ---------- 3. 左半圆（黄色）：同样从底部出发，顺时针画 180°，正好经过圆的左半边 ----------
turtle.penup()
turtle.goto(0, -100)
turtle.setheading(0)
turtle.pendown()
turtle.fillcolor("yellow")
turtle.begin_fill()
turtle.circle(100, -180)
turtle.goto(0, -100)        # 竖直直径回到起点，把黄色半圆封口
turtle.end_fill()

# ---------- 4. 画笔回到坐标原点并隐藏 ----------
turtle.penup()
turtle.goto(0, 0)
turtle.hideturtle()

turtle.done()
