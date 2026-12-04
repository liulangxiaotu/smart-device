"""Python 基础练习：输出、变量、f-string、input。

优化点：
  1. 引号统一用双引号，风格一致；
  2. 提示语 "name: " 后面留一个空格，输入时不会和提示粘在一起；
  3. 用 strip() 去掉误输入的首尾空格，避免打印出 "Hello,   tutu"；
  4. 输入结果存到 user_name，不再覆盖上面的 name，两个变量各有各的用途；
  5. 问候语改用 f-string，和上面 print(f"{name},{age}") 保持同一种写法。
"""

# ---------- 1. 输出三种基本类型 ----------
print("Hello World!")
print(42)
print(3.14159)
print("Hello", "World", "!")   # 逗号分隔：print 会自动补空格

# ---------- 2. 变量与 f-string ----------
name = "tutu"
age = 12
print(f"{name},{age}")

# ---------- 3. 读入用户输入 ----------
user_name = input("name: ").strip()
print(f"Hello, {user_name}")
