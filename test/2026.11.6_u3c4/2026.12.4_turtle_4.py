"""第 4 个 turtle 练习：前进、右转、再前进后退。

对应课堂代码：
    turtle.forward(200)
    turtle.right(90)
    turtle.forward(200)
    turtle.backward(200)

单独放一个文件：一个 Python 进程只能有一个 turtle 窗口，
多个练习叠在同一个文件里会在第二个 turtle.shape() 处抛 Terminator。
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
    turtle.forward(200)     # 先向前 200
    turtle.right(90)        # 右转 90°（朝下）
    turtle.forward(200)     # 再走 200
    turtle.backward(200)    # 原路退回 200，画笔回到转角处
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
