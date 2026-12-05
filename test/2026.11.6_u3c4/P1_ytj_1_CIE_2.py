# ============ 第 1 部分：表达式的值 ============
print((6 % 12 + 2) / 2)
x = 10.0
y = 10
print(x == y)
print(not 20 >= 20)
print(2 > 3 and 3 > 2)
print(3 ** 2 < 8 or 3 + 2 < 5)
print(4 != 0 and 3 + 2 >= 5)
print(2 * 3 + 8 // 4 ** 2)
print((12 * 6 + 18) // 3 - 12)
print(int(8 / 3))
a, b = 1, 2
print(b)
a = 12
b = 8
print(str(a + b))
print(str(a) + str(b))
print('str' + '5' * 2)

# ============ 第 2 部分：turtle 练习 ============
import os
import turtle


def main():
    # 背景图用「脚本所在目录 + 文件名」拼成绝对路径，
    # 这样不管从哪个目录运行脚本，都能找到 地图.png。
    bgpic_path = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                              '地图2.png')

    turtle.shape('turtle')
    if os.path.exists(bgpic_path):
        turtle.bgpic(bgpic_path)
    else:
        print('提示：找不到背景图', bgpic_path, '，已跳过 bgpic，继续画图。')
    turtle.setup(900, 640)        # 只改窗口大小
    turtle.screensize(900, 640)   # 绘图区也要改成一样大，背景图才会正好铺满
    turtle.forward(10)            # 前进 10 个像素，方向固定
    turtle.right(120)             # 让小海龟顺时针旋转 120 度
    turtle.forward(100)           # 可以让小海龟向前走
    turtle.backward(100)          # 让小海龟向后走，头不会转向
    turtle.left(200)              # 让小海龟左转 200 度，而不是向左走 200 像素
    turtle.right(90)              # 向右（顺时针）转 90 度
    turtle.left(90)               # 向左（逆时针）转 90 度，正好把上面的右转抵消掉
    turtle.goto(0, 90)            # 直接跳到坐标 (0, 90)，走的是直线
    turtle.goto(90, 0)            # 再直接跳到坐标 (90, 0)
    # 四个基本动作：括号里要填数字，空着会报错
    turtle.forward(100)           # 前进 100 像素
    turtle.backward(100)          # 后退 100 像素
    turtle.left(90)               # 左转 90 度
    turtle.right(90)              # 右转 90 度
    # 画一个等边三角形：每条边 100 像素，每次右转 120 度
    turtle.forward(100)
    turtle.right(120)
    turtle.forward(100)
    turtle.right(120)
    turtle.forward(100)
    # 填空题第 3 行：向右走完左转 90 度，海龟改朝上，再向前走 100
    turtle.forward(100)
    turtle.left(90)
    turtle.forward(100)
    
    # ——————————————————————————————
    #【你需要在这里编写代码】
    turtle.forward(150)
    turtle.right(90)
    turtle.forward(150)
    turtle.right(90)
    turtle.forward(150)
    # 上面 5 行用循环写，跑出来的路线一样
    for _ in range(3):
        turtle.forward(150)
        turtle.right(90)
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

print('探索完成')
