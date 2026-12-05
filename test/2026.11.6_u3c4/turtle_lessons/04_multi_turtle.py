# 知识点：Turtle() —— 一次创建多只海龟，各画各的
import turtle

t1 = turtle.Turtle()    # 创建海龟对象
t2 = turtle.Turtle()    # 再创建一只

t1.pencolor('blue')     # t1 的画笔设为蓝色
t1.goto(0, 100)         # t1 移到 (0, 100)
t1.forward(100)         # t1 前进 100

t2.pencolor('red')      # t2 的画笔设为红色
t2.goto(0, -100)        # t2 移到 (0, -100)
t2.forward(100)         # t2 前进 100

turtle.done()

print('探索完成')
