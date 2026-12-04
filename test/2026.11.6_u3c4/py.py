# py.py：Python 练习草稿（turtle 绘图、运算符、列表/字典、条件语句、字符串切片）。

# ---------- print 与幂运算 ----------
print("hallo world")
print(2 ** 100)

# ---------- turtle 绘图 ----------
import turtle

turtle.speed(3)
turtle.color("red", "blue")
turtle.circle(4, 360, 6)
turtle.goto(0, 300)
turtle.forward(100)
turtle.left(90)
turtle.forward(100)
turtle.left(90)
turtle.forward(100)
turtle.left(90)
turtle.forward(100)
turtle.left(90)
turtle.clear()
turtle.right(90)
turtle.hideturtle()
turtle.done()

# ---------- 运算符与表达式 ----------
print((6 % 12 + 2) / 2)
print(2024 % 3)
print(12 + 8 == 5 * 4)
print(not 5)
print(2 * 3 + 8 // 4 ** 2)

# ---------- 变量与类型 ----------
age = input("请输入年龄：")
a = 6
b = 2
class a: ...
class b: ...
a = 6
b = 2
print(a + b * 3)   # 12
# 3.8+，输出 12，a 也变成 12

# ---------- 列表基础操作 ----------
a = [1, 3, 5, 7]
a = [1, 3, 5, 7, 9]
a.append(9)
a.insert(4, 9)
a[4] = 9
print(a)
dance = ["街舞", "芭蕾舞", "民族舞", "现代舞"]
# 空缺处补全代码
dance.insert(3, "爵士舞")
dance.pop()
dance.append("爵士舞")
dance[3] = "爵士舞"
dance.append("现代舞")
dance.pop()
dance += ["爵士舞", "现代舞"]
print(dance)

# ---------- 字典 ----------
a = {"gj": "china", "nl": 12, "xb": "女"}
a["nl"] = 11
del a["gj"]
a["xm"] = "xxs"
print(a)

# ---------- 列表索引与字符串拼接 ----------
cat = ["fat", "black", "cloud"]
cat.index("black")
game = ["你", "我", "他", "早上", "中午", "晚上", "吃饭", "睡觉", "听歌"]
s1 = game[1]
s2 = game[-5]
s3 = game[len(game) - 2]
print(s1 + s2 + s3)

# ---------- 条件语句 if ----------
score = int(input("请输入学生的分数（0-100）："))
if score >= 90:
    print("成绩优秀")
elif score >= 75:
    print("成绩良好")
elif score >= 60:
    print("成绩及格")
else:
    print("成绩不及格")
a = 80
b = 70
if a > b:
    a, b = b, a
print(a, b)

# ---------- 列表排序与清空 ----------
a = [33, 55, 22, 77]
a.sort()
for j in a:
    print(j)
del a[:]
# 会报错：执行 del a[:] 后 a 已经是空列表，对空列表取下标会抛出 IndexError
# a[1]
print(a[1:])
print(a[:2])
# 会报错：此时 a 已被上面的 del a[:] 清空，列表中找不到 55，remove() 会抛出 ValueError
# a.remove(55)
print(a)
l = [1, 2, 3]
l.clear()
l = []
del l[:]
# 会报错：remove() 必须传入要删除的元素，缺少参数会抛出 TypeError
# l.remove()

# ---------- 字符串切片 ----------
str = "maixnm"
str1 = str[0] + str[2] + str[4]
str1 = str[0:-1:2]
str1 = str[::2]
str1 = str[0:4:2]
