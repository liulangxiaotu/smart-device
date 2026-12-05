# 知识点：color(画笔色, 填充色) 一次设置两个颜色
import turtle

turtle.pensize(5)
turtle.color('red', 'blue')     # 画笔红、填充蓝
turtle.begin_fill()
turtle.circle(100)
turtle.end_fill()
turtle.done()

print('探索完成')
