# 绘制一个等边三角形：每条边长 100，每个外角 120 度。
import turtle

# Turtle() 创建可以前进、转向的画笔；pen() 不传参数时返回画笔状态字典。
pen = turtle.Turtle()

# 每条边长 100，每次左转 120 度，画出等边三角形。
pen.forward(100)
pen.left(120)
pen.forward(100)  # 前进的方法是 forward，不是 fordard。
pen.left(120)
pen.forward(100)

# 保持绘图窗口打开，直到手动关闭。
turtle.done()
