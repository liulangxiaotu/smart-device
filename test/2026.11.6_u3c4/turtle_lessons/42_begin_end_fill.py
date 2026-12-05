# 知识点：begin_fill() 和 end_fill() 必须成对使用，夹在中间的图形才会被填充
import turtle

turtle.fillcolor('red')
turtle.begin_fill()     # 开始填色
for i in range(4):
    turtle.forward(100)
    turtle.left(90)
turtle.end_fill()       # 结束填色
turtle.done()

print('探索完成')
