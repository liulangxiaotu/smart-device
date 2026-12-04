# 演示输入、类型转换、字符串拼接与算术运算，并对输入异常做兜底处理。
def read_age():
    """读取非负整数年龄，输入有误时允许重试。"""
    while True:
        try:
            age = int(input("请输入你的年龄（非负整数）："))
        except ValueError:
            print("请输入整数，例如 18。")
            continue
        if age < 0:
            print("年龄不能是负数，请重新输入。")
            continue
        return age


def main():
    # input() 返回字符串；这里的 + 用于拼接两段文字。
    first_text = input("请输入第一段文字：")
    second_text = input("请输入第二段文字：")
    print("拼接结果：", first_text + second_text)

    # 年龄先转换成整数，才能与数字 2 相加。
    age = read_age()
    print("两年后的年龄：", age + 2)

    # 下面几行验证 Python 的运算规则。
    # 引号里的内容是文字，因此原样输出，不会计算 16 + 2。
    print("16+2")
    # and 左边的 27 为真，返回右边的值 56。
    print(27 and 56)
    # 先取余，再加法，最后除法：(6 + 2) / 2 = 4.0。
    print((6 % 12 + 2) / 2)


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\n输入已取消，程序结束。")
