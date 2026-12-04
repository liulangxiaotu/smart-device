"""第 3 个 turtle 练习：转向 + 折线。

题目原文：
    turtle.left(90180)
    turtle.right(90270)
    turtle.forward(200)
    turtle.left(90)
    turtle.forward(150)

说明：
    - turtle 的角度会自动按 360 取余，left(90180) 等价于 left(180)，
      right(90270) 等价于 right(270)；
    - 单独放一个文件，因为一个 Python 进程只能有一个 turtle 窗口。
"""

import os
import turtle


def main():
    # 背景图（地图.png）不在这个目录时，只提示、不中断。
    bgpic_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), '地图.png')

    turtle.shape('turtle')
    if os.path.exists(bgpic_path):
        turtle.bgpic(bgpic_path)
    else:
        print('提示：找不到背景图', bgpic_path, '，已跳过 bgpic，继续画图。')

    turtle.setup(900, 640, 20, 100)
    # ——————————————————————————————
    #【你需要在这里编写代码】
    turtle.left(90180)
    turtle.right(90270)
    turtle.forward(200)
    turtle.left(90)
    turtle.forward(150)
    # ------------------------------
    turtle.done()


if __name__ == '__main__':
    try:
        main()
    except KeyboardInterrupt:
        pass
    finally:
        try:
            turtle.bye()
        except Exception:
            pass
