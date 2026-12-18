import turtle
turtle.pencolor('blue')
turtle.fillcolor('pink')
turtle.begin_fill()
turtle.end_fill()
turtle.color('blue','pink')
turtle.bgpic('bg.gif')
turtle.setup(900,650,0,0)
turtle.screensize(900,650)
turtle.speed(1)
t = turtle.Turtle()
t.pensize(5)
t.forward(100)
t.left(90)
t.forward(100)
t.left(90)
t.forward(100)
t.left(90)
t.forward(100)
t.left(90)
t.left(90)
t.fd(100)
t.left(90)
t.forward(200)
t.left(90)
t.forward(400)
turtle.hideturtle()
turtle.goto(-200,50)
turtle.write("Hello World",font=("Arial",30,"normal"))
turtle.goto(-200,200)
turtle.setup(700, 600, 100, 100)  # 设置窗口大小
turtle.pencolor('yellow')  # 设置画笔颜色
turtle.pensize(5)  # 设置画笔粗细
# 移到第一个小球
turtle.left(90)
turtle.forward(200)
# 移到第二个小球
turtle.goto(-200, -200)
# —————————————————————————————————————————
# 【你需要在这里编写代码，根据定位仪显示的坐标移动】
t.goto(200, 50)
# -----------------------------------------
turtle.done()