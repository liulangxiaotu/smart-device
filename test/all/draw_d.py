# 绘制 D 形图形：先画坐标轴，再用一条红色竖线和一个蓝色半圆拼出字母 D。
import turtle


def draw_axes():
    """用独立画笔绘制坐标轴，交点就是 (0, 0)。"""
    axes = turtle.Turtle(visible=False)
    axes.speed(0)
    axes.pensize(1)
    axes.pencolor("black")
    # 依次画横轴和纵轴，再在正方向末端盖一个三角形箭头。
    for start, end, heading in [
        ((-280, 0), (280, 0), 0),
        ((0, -280), (0, 280), 90),
    ]:
        axes.penup()
        axes.goto(start)
        axes.pendown()
        axes.goto(end)
        # 用三角形印章在正方向末端添加箭头。
        axes.penup()
        axes.shape("triangle")
        axes.shapesize(0.5, 0.5)
        axes.setheading(heading)
        axes.stamp()


def main():
    screen = turtle.Screen()
    screen.title("D 形图形")
    screen.setup(640, 640)
    draw_axes()

    pen = turtle.Turtle(shape="turtle", visible=False)
    pen.pensize(10)  # 画笔宽度为 10。

    # 抬笔移动到顶部交汇点，避免画出多余的线。
    pen.penup()
    pen.goto(-50, 100)
    pen.setheading(270)  # 朝下。
    pen.showturtle()
    pen.pendown()

    # 从顶部向下画长度为 200 的红色直线。
    pen.pencolor("red")
    pen.forward(200)

    # 在底部朝右，逆时针画半径为 100 的半圆。
    # 半圆位于红线右侧，终点回到 (-50, 100)。
    pen.setheading(0)
    pen.pencolor("blue")
    pen.circle(100, 180)

    # 完成半圆后回到了起点，保留黑色小海龟，朝向右边。
    pen.penup()
    pen.goto(-50, 100)
    pen.setheading(0)
    pen.color("black")
    screen.mainloop()  # 保持窗口打开。


if __name__ == "__main__":
    main()
