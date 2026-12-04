# 用海龟画图绘制 D 形图形：一条红色竖线加一个蓝色半圆。
import turtle


def main():
    screen = turtle.Screen()
    screen.title("绘制 D 形图形")

    # 创建小海龟画笔，设置线条宽度为 10。
    pen = turtle.Turtle(shape="turtle")
    pen.pensize(10)

    # 抬笔移到顶部起点，避免画出额外的线条。
    pen.penup()
    pen.goto(-50, 100)
    pen.pendown()

    # 向下画红色直线：从 y=100 到 y=-100，长度为 200。
    pen.pencolor("red")
    pen.goto(-50, -100)

    # 朝右画蓝色半圆：半径为 100，角度为 180 度。
    # 参数间用逗号分隔；100.180 是一个小数，不表示半径和角度。
    pen.setheading(0)
    pen.pencolor("blue")
    pen.circle(100, 180)

    pen.hideturtle()  # 完成后隐藏画笔。
    screen.mainloop()  # 保持窗口打开，直到手动关闭。


if __name__ == "__main__":
    main()
