# 26_11_14_p1：turtle 绘图（圆、多边形、填充色）与算术、比较运算练习。

print(27 and 56)

# ---------- 1. turtle 绘图 ----------
import turtle

turtle.circle(150, steps=3)
turtle.circle(150, 3)
turtle.circle(3)
turtle.circle(150, 3, 3)
turtle.color('pink')
turtle.pensize(5)
turtle.circle(-50, 90)
turtle.circle(50, -90)
turtle.forward(100)
turtle.right(90)
turtle.forward(100)
turtle.right(45)
turtle.goto(0, 0)
turtle.color('red')
turtle.circle(100)
turtle.fillcolor('yellow')
turtle.begin_fill()
turtle.circle(100, steps = 6)
turtle.end_fill()
turtle.goto(90, 0)
turtle.left(90)
turtle.left(90)
turtle.goto(90, 0)
turtle.goto(90, 0)
turtle.right(90)
turtle.right(90)
turtle.goto(90, 0)
turtle.home()
turtle.fillcolor('black')
turtle.bgcolor('black')
turtle.pencolor('black')
turtle.color('blue')
turtle.fillcolor('yellow')
turtle.begin_fill()
turtle.circle(50)
turtle.end_fill()
turtle.forward(100)
turtle.color('red', 'aqua')
turtle.begin_fill()
turtle.circle(50)
turtle.end_fill()
turtle.hideturtle()
turtle.done()

# ---------- 2. 算术与比较运算 ----------
print((6 % 12 + 2) / 2)
print(int(4.5) == float(4))
print(3 * 8 / 4)
print(4 * (8 - 2) / 3)
print(3 != 3.0 or 8 // 4 and 2.0)
print(6 % 10 ** 2)
print(2 > 3 and 3 > 2)
print(4 != 0 and 3 + 2 >= 5)
print(3 ** 2 < 8 or 3 + 2 < 5)
print(not 20 >= 20)
abc = 5
a = b = c = 5
print(not (2 * 3 - 1) < 4)
c = '6' == 6 or 8 <= 8.0 and 3 > 2
print(c)
print(4 != 4.0)
print(1 >= True)
print(3 < 4 >= 5)
print(int(6.6) == 7)
a = 6
b = 2
a -= b + 3
b *= 3
print(a, b)
print(18 / 6 // 3)
print(88 - 8)
print(type('666'))

# ---------- 3. 输入身高 ----------
height = input('小西的身高为：')
print(height)
