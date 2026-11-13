#include <iostream>

int main() {
    std::cout << "Hello C++" << std::endl;

    int x = 5;
    std::cout << "请输入一个整数：";
    if (!(std::cin >> x)) {
        std::cout << "输入无效，请输入整数。" << std::endl;
        return 1;
    }
    std::cout << "你输入的整数是：" << x << std::endl;

    int a = 15, b = 7;
    int sum = a + b;
    int difference = a - b;
    bool isGreater = a > b;
    bool logicCheck = (a > 0) && (b > 0);

    std::cout << "a + b = " << sum << std::endl;
    std::cout << "a - b = " << difference << std::endl;
    std::cout << std::boolalpha;
    std::cout << "a > b：" << isGreater << std::endl;
    std::cout << "a 和 b 都大于 0：" << logicCheck << std::endl;

    // 条件判断：根据 a > b 的结果输出 Pass 或 Fail。
    if (isGreater) {
        std::cout << "Pass" << std::endl;
    } else {
        std::cout << "Fail" << std::endl;
    }

    // while 循环：输出 1 到 5，遇到 2 时跳过。
    std::cout << "while 循环（跳过 2）：" << std::endl;
    int j = 0;
    while (j < 5) {
        ++j;  // 在 continue 前递增，避免一直停在同一个数。
        if (j == 2) {
            continue;
        }
        std::cout << j << std::endl;
    }

    // for 循环：从 0 开始，遇到 3 时结束。
    std::cout << "for 循环（遇到 3 结束）：" << std::endl;
    for (int i = 0; i < 5; ++i) {
        if (i == 3) {
            break;
        }
        std::cout << i << std::endl;
    }

    return 0;
}
