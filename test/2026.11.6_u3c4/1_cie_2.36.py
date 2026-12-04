# 1_cie_2.36：用 turtle 先画绿色半圆，再叠加一个红色半圆。

import turtle

# ---------- 1. 绿色半圆 ----------
turtle.color("black", "green")
turtle.setheading(270)
turtle.begin_fill()
turtle.circle(100, 180)
turtle.goto(0, 0)
turtle.end_fill()

# ---------- 2. 红色半圆 ----------
turtle.penup()
turtle.goto(10, 0)
turtle.setheading(270)
turtle.pendown()
turtle.color("black", "red")
turtle.begin_fill()
turtle.circle(90, 180)
turtle.goto(10, 0)
turtle.end_fill()

# 占位类 i：原代码把它作为参数传给了 hideturtle()
class i:
    ...

# 会报错：turtle.hideturtle() 不接收参数，传入 i 会抛 TypeError（takes 0 positional arguments but 1 was given）。
# turtle.hideturtle(i)
turtle.done()
