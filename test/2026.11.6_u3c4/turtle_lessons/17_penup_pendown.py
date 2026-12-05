# 知识点：penup() 抬笔不出线，pendown() 落笔恢复；程序启动时默认是落笔
import turtle

turtle.penup()          # 抬笔
turtle.forward(100)     # 空走 100，不留线
turtle.pendown()        # 落笔

turtle.left(90)         # 左转 90 度
turtle.forward(100)     # 这段才会画出线
turtle.done()

print('探索完成')
