"""第 5 个 turtle 练习：在「地图.png」背景上走折线。

对应课堂代码：
    turtle.forward(200)
    turtle.left(90)
    turtle.forward(50)

说明：
    - 背景图 地图.png 是课程素材（900×640），和 setup(900, 640) 同尺寸，
      铺满整块画布；
    - left(90) 后海龟朝上，再走 50，所以轨迹是一个「横 200、竖 50」的直角；
    - 单独放一个文件：一个 Python 进程只能有一个 turtle 窗口。
"""

import os
import turtle


def main():
    # 背景图用脚本所在目录拼绝对路径，从任何目录运行都能找到。
    bgpic_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), '地图.png')

    turtle.shape('turtle')
    if os.path.exists(bgpic_path):
        turtle.bgpic(bgpic_path)
    else:
        print('提示：找不到背景图', bgpic_path, '，已跳过 bgpic，继续画图。')

    turtle.setup(900, 640, 20, 100)
    # ——————————————————————————————
    #【你需要在这里编写代码】
    turtle.forward(200)     # 横着走 200
    turtle.left(90)         # 左转 90°（朝上）
    turtle.forward(50)      # 再往上走 50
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
