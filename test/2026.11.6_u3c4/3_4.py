# 3_4：比较运算符、逻辑表达式与 turtle 基础操作练习。

# ---------- 1. 比较运算 ----------
print(23 > 7 * 2)
print(12 + 2 < 3 * 5)
print(6 / 2 > 9 / 3)
print(12 >= 4 + 8)
print(14 <= 11 * 7)
print(3 * 5 <= 15)
print(2 != 4)
print(7 != 7)
print(1 != 3)
print(12 - 5 != 3 + 4)
print(0 == 5)
print(2 * 6 == 3 * 4)
print(3 ** 4 != 4 ** 3)
a = 145
b = 90
c = a > b
print(c)
print(15 >= 15)

# ---------- 2. 逻辑表达式 ----------
x = 3
y = 7
print((x < y and not x == 3) or (y > 5 and x != 2))

# ---------- 3. turtle 绘图 ----------
import turtle
turtle.goto(0, 100)
turtle.home()
print(7 >= 5 and 'card' == 'car')
import turtle
turtle.pendown()
turtle.goto(0, 100)
turtle.goto(100, 100)
turtle.home()

# ---------- 4. 类型转换与字符串 ----------
print(int(7.65))
print("哪吒：'你好，敖丙！'")
