# 知识点：colormode(255) 之后颜色可以用 RGB 整数值表示
import turtle

turtle.colormode(255)
turtle.color((255, 0, 0))       # 纯红
turtle.begin_fill()
turtle.circle(100)
turtle.end_fill()
turtle.done()

print('探索完成')
