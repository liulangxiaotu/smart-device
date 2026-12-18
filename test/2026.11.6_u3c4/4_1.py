import turtle  # 导入 turtle
turtle.pensize(5)  # 设置画笔粗细
# ——————————————————————
# 【设置画笔和填充颜色】
turtle.color('blue','cyan')
# 【添加开始填充语句】
turtle.begin_fill()
# 绘制正方形
for i in range(4):
    turtle.forward(100)
    turtle.left(90)
# 【添加结束填充语句】
turtle.end_fill()
# ----------------------
turtle.done()  # 让窗口保留