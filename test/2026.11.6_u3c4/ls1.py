# ls1.py：三位数拆分、turtle 画图、print 输出与简单计算练习。

# ---------- 三位数拆分 ----------
x = int(input('请输入一个三位数：'))
a = x // 100
b = x % 100 // 10
c = x % 10
print('百：', a, '十：', b, '个：', c)

# ---------- turtle 画正方形和圆 ----------
import turtle

turtle.setup(width=800, height=600)
turtle.shape('turtle')
turtle.pensize(10)
turtle.speed(1)

for i in range(4):
    turtle.forward(200)
    turtle.left(90)

turtle.circle(100)

for i in range(3):
    turtle.forward(100)
    turtle.left(120)

turtle.done()

# ---------- print 与变量小练习 ----------
print(100)
a = 100
b = '分'
print(a, b)
print(100 + 60 + 30)
print('I\'m Niko')
print(1, end=' ')
print(2)
n = input()
print(n)
h1 = h2 = h3 = 1.5, 1.3, 1.4
print(h1, h2, h3)
num1 = 100
num2 = -2
num3 = 0
num1 = 1.5
num2 = 3.0
num3 = 3.1415
print(eval('3') + 1)
print(eval('2 + 1'))
print(not True)
print(1 or 55)
a = 6
b = 3
print(a % b)

# ---------- 长方形周长 ----------
length = int(input('长方形的长是:'))
width = int(input('长方形的宽是:'))
perimeter = 2 * (length + width)
print('长方形的周长为:' + str(perimeter))

# ---------- turtle 图形练习 ----------
import turtle

turtle.setup(width=800, height=600)
turtle.pensize(5)
turtle.speed(0)

# 外圆和内部的两段半圆弧。
turtle.circle(120)
turtle.circle(60, -180)
turtle.circle(-60, -180)

# 下方小圆。
turtle.penup()
turtle.goto(0, 40)
turtle.pendown()
turtle.circle(20)

# 上方小圆。
turtle.penup()
turtle.goto(0, 160)
turtle.pendown()
turtle.circle(20)

turtle.hideturtle()
turtle.done()

# ---------- 取整练习 ----------
print(int(3.9999))
