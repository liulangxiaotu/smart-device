# a026_u3_c6：逻辑与算术运算、输入输出、类型转换和 turtle 绘图综合练习。

# ---------- 1. 逻辑与算术运算 ----------
print(not 3 < 2 or 5 > 3 and 4 > 6)
print(6 > 5 and 4 == 3)
print(3 > 2 or 4 < 5)
print(not 6 != 8)
print(6 / 2)
print(7 % 3)
print(7 // 3)
print(2 ** 3)
print(6 + 3 * 4 / 2 - 5)
print(3 * 1 ** 2)
print((3 * 1) ** 2)
print(3 * (1 ** 2))
print(3 ** 2)
print(3 * 1)
print(3 ** 2 == 3 * 3)
print(3 ** 7 + 6 % (3 - 2 * 8))
print(3 * 4 > 6 and 5 > 2)
print(4 == 5 or 8 % 3 > 1)

# ---------- 2. 买书问题 ----------
# 买书：每本书 23 元，计算最多可以买几本，以及剩余的钱。
money = int(input("请输入压岁钱数："))
books = money // 23
remaining = money % 23
print(f"可以购买 {books} 本书，剩余 {remaining} 元。")
print(3 ** 2 > 2 * 3 and 6 < 5)
print(6 - 3 * 2)

# ---------- 3. 输入输出与类型转换 ----------
input()
print()
int(1 + 1 * 1)
float()
bool()
str(1 + 1 * 1)
a = input()
a = int(a)
a = int(input())
a = int(input("长方形的长是:"))
b = int(input("长方形的宽是:"))
c = 2 * (a + b)
print("长方形的周长为:", str(c))

# ---------- 4. turtle 绘图 ----------
import turtle
turtle.pensize(5)
turtle.pencolor("black")
turtle.speed(5)
# 右半圆（红色）：从底部 (0,-100) 出发向右，逆时针 180°
turtle.penup()
turtle.goto(0, -100)
turtle.setheading(0)
turtle.pendown()
turtle.fillcolor("red")
turtle.begin_fill()
turtle.circle(100, 180)
turtle.goto(0, -100)        # 沿竖直直径回到起点，封口
turtle.end_fill()
# 左半圆（黄色）：从底部出发，顺时针 180°，正好走左半边
turtle.penup()
turtle.goto(0, -100)
turtle.setheading(0)
turtle.pendown()
turtle.fillcolor("yellow")
turtle.begin_fill()
turtle.circle(100, -180)
turtle.goto(0, -100)
turtle.end_fill()
turtle.penup()
turtle.goto(0, 0)
turtle.circle(100, 360, 5)
turtle.hideturtle()
turtle.done()
