# 知识点：home() 回到原点 (0, 0)，朝向也回到初始的朝右
import turtle

turtle.goto(200, 100)   # 先走到 (200, 100)
turtle.home()           # 回原点，朝向右边
turtle.done()

print('探索完成')
