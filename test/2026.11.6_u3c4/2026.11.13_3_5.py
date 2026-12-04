# 2026.11.13_3_5：逻辑运算符（and / or / not）与条件判断练习。

# ---------- 1. and 逻辑与 ----------
print(3 < 5 and 7 > 9)
age = int(input('请输入年龄:'))
height_cm = int(input('请输入身高（厘米）:'))

if age >= 12 and height_cm >= 140:
    print('满足所有条件，可以乘坐过山车')
elif age < 12 and height_cm < 140:
    print('两项都没有满足，不能乘坐过山车')
else:
    print('有一项没有满足，不能乘坐过山车')
print(3 < 5 and 7 > 9)

# 年龄
age = 0

# 身高
height = 0

# 计算结果
print(age > 12 and height > 140)
print(1 < 2 and 2 < 3)
print(2 == 6 and 9 > 7)
print(2 > 5 and 6 > 9)
print(3 > 2 or 4 < 5)

# ---------- 2. or 逻辑或 ----------
# 志愿先锋评选：实践次数超过 3 次，或者总实践时长超过 6 小时
practice_count = int(input('请输入实践次数:'))
total_practice_hours = float(input('请输入总实践时长（小时）:'))

if practice_count > 3 or total_practice_hours > 6:
    print('符合志愿先锋评选条件')
    if practice_count > 3:
        print('你的实践次数超过了三次')
    if total_practice_hours > 6:
        print('你的总实践时长超过了6小时')
else:
    print('两项都没有满足，不符合志愿先锋评选条件')
print(3 > 2 or 4 < 5)

# 时长
time = 0

# 次数
total = 0

# 计算结果
print(total > 3 or time > 6)
print(6 > 5 or 6 > 3)
print(3 == 4 or 8 > 3)
print(1 > 3 or 3 > 6)

# ---------- 3. not 逻辑非 ----------
print(not 2 > 3)

# 数字
num = 0

# 打印结果
print(not num > 2)

print(not 2 > 3)
print(not 4 > 3)
print(not 24 > 23)
print(not 20 < 18)
print(not 3 < 2 or 5 > 3 and 4 > 6)
print(not False or True and False)
print(not 1 < 2 and 3 == 3 or 6 > 3)

# ---------- 4. 布尔变量与综合练习 ----------
a = True
b = False
print(a and b)
print(3 > 2 or 4 < 5)
print(3 <= 5 and 7 >= 9)
c = True
print(not a and b or c)
print(1 < 2 and 2 < 3 or 4 > 5)
