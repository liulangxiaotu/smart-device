# hl.py：Python 基础练习草稿（输入输出、类型转换、print 输出格式、turtle 绘图）。

# ---------- 美元价格换算人民币 ----------
usd = float(input('请输入商品价格：'))
rate = float(input('请输入美元兑人民币汇率：'))

rmb = usd * rate


def fmt(x):
    """去掉多余的小数位，让 61.20 显示成 61.2。"""
    return f'{x:.2f}'.rstrip('0').rstrip('.')


print(f'{fmt(usd)} 美元相当于 {fmt(rmb)} 元人民币。')

# ---------- 输入与 print 输出 ----------
er = input('请输入美元兑人民币汇率')
print(er)
usd = input('请输入商品的美元价格')
print(usd)

# ---------- 类型与类型转换 ----------
a = 10
b = '20'
c = input('请输入温度')
d = int(input('请输入年龄'))
e = 8.8
print(type(a))
print(type(b))
print(type(c))
print(type(d))
print(type(e))
print(int(5.99))
print(int('10'))
print(int(9.5))
print(float(6))
print(float('7.2'))
print(float('10'))
print(float('6.66'))
print(float('5'))
print(float(3.2))
print(float(5))

# ---------- 美元与人民币的换算练习 ----------
usd = input('请输入美元的价格')
er = input('请输入美元兑人民币的汇率')
usd = float(usd)
er = float(er)
print(usd)
print(er)
rmb = er / usd
rmb = usd / er
usd = rmb * er
rmb = usd * er
print(rmb)
usd = float(input('请输入美元价格'))
er = float(input('请输入美元兑人民币汇率'))
print(usd)
print(er)
rmb = usd * er
print(rmb)

# ---------- 四种 print 输出写法：都是“多少美元相当于多少元人民币” ----------
# 这里重新给一组示例值，免得受上面 input 的影响。
usd = 10
rmb = 71.5

# 1. 逗号分隔：一次 print 输出多个值，Python 自动用空格把它们隔开
print(usd, '美元相当于', rmb, '元人民币')

# 2. 顺序写反：数值和单位对不上，会输出“71.5 美元相当于 10 元人民币”
print(rmb, '美元相当于', usd, '元人民币')

# 3. 用 + 拼接：+ 只能连接字符串，数字要先 str() 转换，否则 TypeError
# print(usd + '美元相当于' + rmb + '元人民币')   # ← 原题写法，会直接报错
print(str(usd) + '美元相当于' + str(rmb) + '元人民币')

# 4. 分四次 print：每个值各占一行，和上面三种挤在一行的效果不一样
print(usd)
print('美元相当于')
print(rmb)
print('元人民币')

# 5. 课本上的完整写法（照抄幻灯片）：最后一行用逗号把数值和单位串成一句话
usd = float(input('请输入美元价格'))
er = float(input('请输入美元兑人民币汇率'))
print(usd)
print(er)
rmb = usd * er
print(usd, '美元相当于', rmb, '人民币')

# ---------- 汉堡大胃王：算热量，再算要跑多少公里 ----------
# 每个汉堡 500 大卡，跑步每公里消耗 600 大卡。
# 这一段不依赖文件里别的函数（比如 fmt），单独交到判题平台也能跑。
n = int(input('请输入你吃了多少个汉堡?'))
total = n * 500          # 总热量（大卡）
km = total / 600         # 需要跑的公里数

print(f'{n} 个汉堡相当于 {total} 大卡热量')
print(f'你需要跑步 {round(km, 2)} 公里消耗这些热量')

# ---------- 字符串与类型转换练习 ----------
a = '123'
print(a)
print(int(3.9999))
a = 5
print(a)
a = input('请输入一个整数')
print(int(a))
a = 2 + float('2.5')
print(a)
a = 2 + int('2')
print(a)
print(int(100.5))
print(a, b)
print(int(3.9999))

# ---------- 输入、算术与比较运算 ----------
a = input()
b = input()
print(a + b)
a = int(input())
b = int(input())
print(a + b)
a = 6
b = 3
print(a % b)
print(12 // 5)
print(15 >= 8)
print(3 <= 5 and 7 >= 9)
print(2 + 16 / (2 + 2) ** 2)

# ---------- turtle 绘图 ----------
import turtle

turtle.setup(0.5, 0.6)
turtle.circle(-100)
turtle.goto(0, -300)
turtle.goto(0, 300)
turtle.goto(-300, 0)
turtle.goto(300, 0)
turtle.forward(100)
turtle.left(90)
turtle.forward(100)
turtle.left(90)
turtle.forward(100)
turtle.left(90)
turtle.forward(100)
turtle.left(90)
turtle.right(90)
turtle.circle(50)
turtle.backward(100)
turtle.forward(100)
turtle.goto(0, -100)
turtle.penup()
turtle.forward(100)
turtle.done()
