# 知识点：fillcolor() 设置填充颜色，要配合 begin_fill() / end_fill() 才会填
import turtle

turtle.fillcolor('red')
turtle.begin_fill()
for i in range(4):
    turtle.forward(100)
    turtle.left(90)
turtle.end_fill()
turtle.done()

print('探索完成')
