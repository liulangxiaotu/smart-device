print('hallo world')
print(2 ** 100)
import turtle
turtle.speed(3)
turtle.color("red","blue")
turtle.circle(4,360,6)
turtle.goto(0,300)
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
print((6%12+2)/2)
print(2024%3)
print(12 + 8 == 5 * 4)
print(not 5)
print(2 * 3 + 8 // 4 ** 2)
age = input("请输入年龄：")
a=6
b=2
class a: ...
class b: ...
a = 6
b = 2
print(a + b * 3)   # 12
# 3.8+，输出 12，a 也变成 12
a=[1,3,5,7]
a=[1,3,5,7,9]
a.append(9)
a.insert(4,9)
a[4]=9
print(a)
dance = ["街舞", "芭蕾舞", "民族舞", "现代舞"]
#空缺处补全代码
dance.insert(3, "爵士舞")
dance.pop()
dance.append("爵士舞")
dance[3] = "爵士舞"
dance.append("现代舞")
dance.pop()
dance+=["爵士舞","现代舞"]
print(dance)
a={'gj':'china','nl':12,'xb':'女'}
a['nl']=11
del a['gj']
a['xm']='xxs'
print(a)
cat=['fat','black','cloud']
cat.index('black')
game = ["你", "我", "他", "早上", "中午", "晚上", "吃饭", "睡觉", "听歌"]
s1 = game[1]
s2 = game[-5]
s3 = game[len(game)-2]
print(s1+s2+s3)
score = int(input("请输入学生的分数（0-100）："))
if score >= 90:
    print("成绩优秀")
elif score >= 75:
    print("成绩良好")
elif score >= 60:
    print("成绩及格")
else:
    print("成绩不及格")
a=80
b=70
if a>b:
    a,b=b,a
print(a,b)
a=[33,55,22,77]
a.sort()
for j in a:
    print(j)
del a[:]
a[1]
print(a[1:])
print(a[:2])
a.remove(55)
print(a)
l=[1,2,3]
l.clear()
l = []
del l[:]
l.remove()
str="maixnm"
str1=str[0]+str[2]+str[4]
str1=str[0:-1:2]
str1=str[::2]
str1=str[0:4:2]