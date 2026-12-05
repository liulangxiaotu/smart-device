# 知识点：reset() 清空画面并把海龟重置回原点、所有状态恢复默认
import turtle

turtle.forward(100)
turtle.right(90)
turtle.forward(100)
turtle.reset()          # 画面清空，海龟回到 (0, 0) 朝右
turtle.done()

print('探索完成')
