"""Python 基础练习：运算、字符串、用户输入和 turtle 绘图。"""

import turtle


def read_integer(prompt, minimum=None):
    """读取整数；输入不符合要求时，提示用户重新输入。"""
    while True:
        try:
            number = int(input(prompt))
        except ValueError:
            print("输入有误，请输入整数。")
            continue

        if minimum is not None and number < minimum:
            print(f"请输入大于或等于 {minimum} 的整数。")
            continue

        return number


def main():
    # 1. 数学运算：** 是乘方，// 是整除，% 是求余。
    print("\n—— 数学运算 ——")
    print("4 + 8 // 2 =", 4 + 8 // 2)
    print("9 // 2 =", 9 // 2)

    a, b, c = 23, 13, 3
    result = (a + b) - c ** c
    print("(23 + 13) - 3 ** 3 =", result)
    print("3 * 4 ** 2 =", 3 * 4 ** 2)
    print("7 % 20 =", 7 % 20)
    print("50 / 5 =", 50 / 5)
    print("2 ** 3 =", 2 ** 3)
    print("12 // 5 =", 12 // 5)

    # 2. 字符串、类型转换与输出。
    print("\n—— 字符串与类型转换 ——")
    greeting = "hello"
    print(greeting + "world")
    print("int('20') =", int("20"))
    print("str('20') =", str("20"))
    print("float('20') =", float("20"))
    print("你好")
    print("hello")
    print("第一行\n第二行")
    print("6+3")  # 带引号的是字符串，直接输出，不进行加法运算。
    print("hello!,2021年！")

    star_number1 = "star2"
    star_number2 = "star3"
    print(star_number1 + star_number2)
    name = "John"
    print(name)

    # 3. 输入一个整数，计算它与 7 的和。
    print("\n—— 输入与求和 ——")
    number = read_integer("请输入一个整数：")
    print(f"7 + {number} = {7 + number}")

    # 4. 装笔问题：题目要求两个输入都是正整数。
    print("\n—— 装笔问题 ——")
    pens_per_box = read_integer("请输入每个盒子可以装入的笔数量：", minimum=1)
    total_pens = read_integer("请输入计划购买的笔数量：", minimum=1)
    full_boxes = total_pens // pens_per_box
    remaining_pens = total_pens % pens_per_box
    print(f"可以装满{full_boxes}个盒子，没装满的盒子中有{remaining_pens}支笔。")

    # 5. 绘图放在最后：done() 保持画布显示，直到手动关闭窗口。
    print("\n—— turtle 绘图：关闭画布窗口后程序结束 ——")
    turtle.bgcolor("white")
    turtle.dot(100)
    turtle.circle(100)
    turtle.done()


if __name__ == "__main__":
    main()
