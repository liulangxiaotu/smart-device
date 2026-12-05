# 知识点：正多边形是圆的「内接正多边形」
import turtle

turtle.circle(100)              # 先画一个圆
turtle.circle(100, steps=6)     # 再画它的内接正六边形
turtle.done()

print('探索完成')
