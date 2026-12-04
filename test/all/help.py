# 本文件汇总 Python 基础练习：注释与函数、输入输出、数据类型、
# 字符串、算术、赋值、比较和条件判断；每个小节标题用 print() 输出。
# 文件较长，可以按 print() 输出的标题分段阅读。
# Python 基础练习：# 后面的文字是注释，不参与执行。
# 函数把一组操作放在一起，调用函数名就能执行；缩进表示代码所属的范围。
def read_int(prompt, minimum=None):
    """读取整数；可用 minimum 指定允许的最小值，输错时重新输入。"""
    # 持续尝试输入，直到读到符合要求的整数。
    while True:
        # try 中执行可能失败的转换；except 负责处理对应的错误。
        try:
            # prompt 是提示文字；input() 读取字符串，int() 将它转换为整数。
            number = int(input(prompt))
        except ValueError:
            print("输入有误，请输入整数，例如 18 或 -3。")
            # 跳过本轮剩余步骤，回到循环开头重新输入。
            continue
        # minimum=None 表示不限制下限；否则检查输入是否小于允许的最小值。
        if minimum is not None and number < minimum:
            print(f"请输入大于或等于 {minimum} 的整数。")
            # 跳过本轮剩余步骤，回到循环开头重新输入。
            continue
        # 返回有效整数，同时结束函数和循环。
        return number


# main() 集中放置练习；定义函数本身不会立即执行里面的代码。
def main():
    # ---------- 数据类型、字符串与输入 ----------
    # input() 返回字符串；需要计算时用 read_int() 转成整数。
    print("\n【数据类型、字符串与输入】")
    # print() 输出结果；type() 查看类型：float 浮点数、str 字符串、int 整数。
    print(type(1.1))
    print(type("23"))
    print(type(100))
    # 由内向外调用：先将 5.78 转成字符串，再查看它的类型。
    print(type(str(5.78)))
    print(type(input("请输入任意内容，然后按回车：")))
    # 数字用 + 做加法、用 * 做乘法；下面两行分别输出 3、2。
    print(1 + 2)
    print(1 * 2)
    # 字符串用 + 拼接、用 * 重复，分别得到“12”和“开心开心”。
    print("1" + "2")
    print("开心" * 2)
    # 带引号的数字是文字，需要先转成整数才能计算数值之和。
    first_number_text = "90"
    second_number_text = "80"
    converted_first_number = int(first_number_text)
    converted_second_number = int(second_number_text)
    # 两个转换后的整数相加，结果为 170。
    print(converted_first_number + converted_second_number)
    print("3" * 3)
    # first_text 和 second_text 保存两段输入，随后进行文字拼接。
    first_text = input("请输入第一段文字：")
    second_text = input("请输入第二段文字（将与第一段拼接）：")
    print(first_text + second_text)
    # 变量名不加引号才能取到保存的内容；拼接后 greeting 保存“吉祥如意”。
    greeting_start = "吉祥"
    greeting_end = "如意"
    greeting = greeting_start + greeting_end
    print(greeting)
    # minimum=0 限制年龄不能是负数；下一行把年龄更新为两年后的值。
    age = read_int("请输入你的年龄（非负整数）：", minimum=0)
    age = age + 2
    print("两年后的年龄：", age)
    # base_number 是固定加数，added_number 是用户输入的另一个加数。
    base_number = 7
    added_number = read_int("请输入一个整数，用来与 7 相加：")
    print(base_number + added_number)
    print(14 + 8)
    # 引号内是文字，不会计算，因此原样输出 16+2。
    print("16+2")
    # 使用整数输入函数，这里的 + 是数值相加，不是字符串拼接。
    first_number = read_int("请输入第一个整数：")
    second_number = read_int("请输入第二个整数：")
    print(first_number + second_number)
    # "int" 带引号，是字符串；float(20) 则把整数转换为 20.0。
    print(type("int"))
    print(float(20))
    toy = "足球"
    # 使用变量 toy，输出它保存的玩具名称。
    print("我的玩具是：", toy)
    print("Hello,world!")
    language_name = "python"
    print(language_name)
    # ---------- 算术、赋值与比较 ----------
    print("\n【算术、赋值与比较练习】")
    # 先乘除后加减；有括号时先算括号，所以这两行分别得到 14 和 20。
    print(2 + 3 * 4)
    print((2 + 3) * 4)
    # / 普通除法得到 5.0；// 向下取整得到 5；% 取余得到 0。
    print(15 / 3)
    print(15 // 3)
    # // 是向下取整的除法：取不大于商的最大整数，不是四舍五入。
    print(8 // 5)
    # 8 ÷ 5 = 1.6，向下取整得到 1。
    print(6 // 2)
    # 6 ÷ 2 = 3，恰好整除，得到 3。
    print(9 // 4)
    # 9 ÷ 4 = 2.25，向下取整得到 2。
    print(15 % 3)
    # % 是取余运算符：下面用正整数练习求除法的余数。
    print(8 % 5)
    # 8 = 5 * 1 + 3，余数是 3。
    print(6 % 2)
    # 6 = 2 * 3 + 0，恰好整除，余数是 0。
    print(9 % 4)
    # 9 = 4 * 2 + 1，余数是 1。
    print(8 % 3)
    # 8 = 3 * 2 + 2，余数是 2。
    print(2.0 + 3)
    print(100 / 2)
    print(2 * 2 * 2 * 2)
    # ** 表示乘方：2 ** 4 是 4 个 2 相乘，结果为 16。
    print(2 ** 4)
    # 先算 10 ** 2 = 100，再求 2023 除以 100 的余数，得到 23。
    print(2023 % 10 ** 2)
    # = 是赋值：把右边的值保存到左边变量；生命值依次为 100、150、250、200。
    health_points = 100
    health_points = health_points + 50
    # += 表示在原值上增加，等价于 health_points = health_points + 50 * 2。
    health_points += 50 * 2
    # -= 表示在原值上减少。
    health_points -= 50
    print(health_points)
    multiplication_value = 8
    subtracted_value = 7
    # *= 表示乘后赋值，等价于原值乘以整个右侧表达式：8 * (8 - 7) = 8。
    multiplication_value *= multiplication_value - subtracted_value
    # 从总数 5 中减去移除数量 3，剩下 2。
    remaining_count = 5
    removed_count = 3
    remaining_count -= removed_count
    print(remaining_count)
    # == 判断数值是否相等，结果为 True（真）或 False（假），它和赋值 = 不同。
    print(10 == 10.0)
    # 两边分别是 2.0 和 2.5，不相等，输出 False。
    print(8 / 4 == 10 / 4)
    # not 取反；非零数字通常视为真，所以 not 2 和 not 6 都是 False。
    print(not True)
    print(not 5 < 3)
    print(not 2)
    # 比较条件用 and 连接时，两个条件都为真，整体才为真。
    print(3 <= 5 and 7 >= 9)
    # 运算顺序（优先级）：
    # 运算优先级从高到低：
    # 括号 () → 乘方 **
    # → 乘除、整除、取余 * / // %
    # → 加减 + -
    # → 比较 > >= < <= == !=
    # → 逻辑非 not → 逻辑与 and → 逻辑或 or
    # =、+=、-= 等用于赋值，先计算右边的表达式，再更新变量。
    # 例如 x = 2 + 3 * 4，先算乘法，再算加法，最后赋值，x 得到 14。
    # 不确定运算顺序时，可以加括号。
    # 先 and 后 or；or 遇到左侧的真值 2 就直接返回 2，不一定返回布尔值。
    logical_result = 2 or False and 3
    print(logical_result)
    # 相当于 not ((5 * 2 + 6) > (8 + 3 * 5))：not (16 > 23)，得到 True。
    print(not (5 * 2 + 6) > 8 + 3 * 5)
    # 6 % 12 = 6，再加 2 得到 8，最后除以 2 得到 4.0。
    print((6 % 12 + 2) / 2)
    # and 左侧为真时返回右侧的值，所以这里输出 56。
    print(27 and 56)
    # True 参与数值运算时相当于 1，因此这里得到 1 + 2 = 3。
    comparison_plus_two = (5 > 4) + 2
    print(comparison_plus_two)
    # 加法比比较优先：先算 4 + 2，再判断 5 > 6，结果是 False。
    comparison_result = 5 > 4 + 2
    print(comparison_result)
    # 6 < 9 为真，and 返回右侧的 10。
    print(6 < 9 and 10)
    # int(4.5) 截去小数得到 4，float(4) 得到 4.0，数值相等，输出 True。
    print(int(4.5) == float(4))
    product_value = 8
    difference_value = 7
    # 先算右边的 8 - 7，再与原值 8 相乘，product_value 最终为 8。
    product_value *= product_value - difference_value
    print(3 * 8 / 4)
    print(not 6)
    # ---------- 平均速度 ----------
    print("\n【平均速度】")
    # 合并重复练习：路程单位是千米，时间单位是小时。
    # 时间必须大于 0，避免除零；这里按正整数小时输入。
    distance_km = 188
    hours = read_int("请输入行驶时间（正整数，单位：小时）：", minimum=1)
    # 普通除法 / 保留小数；// 是整除，会丢失小数部分。
    speed = distance_km / hours
    print("平均速度是：", speed, "km/h")
    print("你好")
    # ---------- 购买球拍后剩余的钱 ----------
    print("\n【购买球拍后剩余的钱】")
    # 金额按整数元输入；金额和价格都不能是负数。
    money = read_int("总共带了多少元：", minimum=0)
    racket_price = read_int("球拍的价格是多少元：", minimum=0)
    ball_price = read_int("乒乓球的单价是多少元：", minimum=0)
    print("乒乓球的单价：", ball_price, "元")
    # 负数表示钱不够，不应显示为“购买后剩余”。
    # 总金额减去球拍价格；ball_price 是球的单价，本步还没有购买球。
    remaining_money = money - racket_price
    # if/else 根据条件选择执行其中一个分支。
    if remaining_money < 0:
        print("钱不够购买球拍，还差：", -remaining_money, "元")
    else:
        print("购买球拍后剩余的钱：", remaining_money, "元")

# 直接运行本文件时执行 main()；作为模块被导入时，不自动开始练习。
if __name__ == "__main__":
    try:
        main()
    # Ctrl+C 中断或输入流结束时，显示提示并正常退出。
    except (KeyboardInterrupt, EOFError):
        print("\n输入已取消，程序结束。")
