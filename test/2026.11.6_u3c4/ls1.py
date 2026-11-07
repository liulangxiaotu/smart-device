x = int(input("请输入一个三位数："))
a = x // 100
b = x % 100 // 10
c = x % 10
print('百：',a,'十：',b,'个：',c)

import turtle

turtle.setup(width=800, height=600)
turtle.shape('turtle')
turtle.pensize(10)
turtle.speed(1)

for i in range(4):
    turtle.forward(200)
    turtle.left(90)

turtle.circle(100)

for i in range(3):
    turtle.forward(100)
    turtle.left(120)

turtle.done()

print(100)
a = 100
b = '分'
print(a,b)
print(100 + 60 + 30)
print('I\'m Niko')
print(1, end = ' ')
print(2)
n = input()
print(n)
h1 = h2 = h3 = 1.5, 1.3, 1.4
print(h1, h2, h3)
num1 = 100
num2 = -2
num3 = 0
num1 = 1.5
num2 = 3.0
num3 = 3.1415
print(eval('3') + 1)
print(eval('2 + 1'))
print(not True)
print(1 or 55)
