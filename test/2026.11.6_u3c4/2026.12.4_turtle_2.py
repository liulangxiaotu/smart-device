"""第 2 个 turtle 练习：前进 300 再后退 300。

单独放一个文件，因为 turtle 一个进程只能有一个窗口 / 一个 turtle.done()；
把两个练习写进同一个文件，第二个 shape() 就会抛 turtle.Terminator。
"""

import os
import turtle


def main():
    # 背景图（地图.png）目前还没放到这个目录里，
    # 所以用绝对路径 + 存在性判断，图片缺失时只是跳过，不影响画图。
    bgpic_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), '地图.png')

    turtle.shape('turtle')
    if os.path.exists(bgpic_path):
        turtle.bgpic(bgpic_path)
    else:
        print('提示：找不到背景图', bgpic_path, '，已跳过 bgpic，继续画图。')

    turtle.setup(900, 640, 20, 100)
    # ——————————————————————————————
    #【你需要在这里编写代码】
    turtle.forward(300)
    turtle.backward(300)
    # ------------------------------
    turtle.done()          # 一个进程只保留这一个 done()


if __name__ == '__main__':
    # Ctrl+C 关窗口时，KeyboardInterrupt 会从 mainloop 里跑出来，
    # 在最外层统一接住，就不会再打印一大串吓人的 traceback 了。
    try:
        main()
    except KeyboardInterrupt:
        pass
    finally:
        try:
            turtle.bye()   # 把残留的窗口收干净
        except Exception:
            pass
