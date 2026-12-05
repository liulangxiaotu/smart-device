# 知识点：clear() 只清空笔迹，海龟位置和状态不变
import turtle

turtle.left(90)
turtle.forward(200)
turtle.clear()          # 线没了，海龟还在原处、还朝着上方
turtle.done()

print('探索完成')
