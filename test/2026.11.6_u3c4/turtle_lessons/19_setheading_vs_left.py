# 知识点：setheading 是「设定」而不是「转多少」，先左转再设定，结果一样
import turtle

turtle.left(90)
turtle.setheading(225)  # 朝向仍是 225 度
turtle.done()

print('探索完成')
