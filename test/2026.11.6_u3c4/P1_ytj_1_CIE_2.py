print((6%12+2)/2)
x=10.0
y=10
print(x==y)
print(not 20>=20)
print(2>3 and 3>2)
print(3**2<8 or 3+2<5)
print(4!=0 and 3+2>=5)
print(2 * 3 + 8 // 4 ** 2)
print((12*6+18)//3-12)
print(int(8/3))
a,b=1,2
print(b)
a=12
b=8
print(str(a+b))
print(str(a)+str(b))
print('str'+'5'*2)

# ===== 第 1 个 turtle 练习 =====
import os
import turtle


def main():
    # 背景图用「脚本所在目录」拼成绝对路径，
    # 这样不管从哪个目录运行脚本都能找到图片。
    bgpic_path = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                              'a026_u3_c6_turtle_preview.png')

    turtle.shape('turtle')
    if os.path.exists(bgpic_path):
        turtle.bgpic(bgpic_path)
    else:
        print('提示：找不到背景图', bgpic_path, '，已跳过 bgpic，继续画图。')
    turtle.setup(900, 640, 20, 100)
    # ——————————————————————————————
    #【你需要在这里编写代码】
    turtle.forward(200)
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

import turtle


turtle.shape('turtle')
turtle.bgpic('地图.png') 
turtle.setup(900,640,20,100)
# ——————————————————————————————
#【你需要在这里编写代码】
turtle.forward(200)
turtle.right(90)
turtle.forward(200)
turtle.backward(200)
# ------------------------------
turtle.done()
