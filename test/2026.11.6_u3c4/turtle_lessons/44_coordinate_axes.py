# 知识点：turtle 坐标系 —— 原点是画布中心，向右 x 增大，向上 y 增大
# 这个文件把坐标轴和刻度画出来，方便对照
import turtle

turtle.speed(0)
turtle.pensize(2)

# 画 x 轴（-300 → 300）和 y 轴（0 → 250）
turtle.pencolor('green')
turtle.goto(-300, 0)
turtle.goto(300, 0)
turtle.goto(0, 0)
turtle.goto(0, 250)
turtle.goto(0, 0)

# 标刻度
turtle.pencolor('black')
for x in (-300, -200, -100, 100, 200, 300):
    turtle.penup()
    turtle.goto(x, 10)
    turtle.write(x, align='center', font=('Arial', 12, 'normal'))
for y in (-200, -100, 100, 200):
    turtle.penup()
    turtle.goto(10, y)
    turtle.write(y, align='left', font=('Arial', 12, 'normal'))

turtle.hideturtle()
turtle.done()

print('探索完成')
