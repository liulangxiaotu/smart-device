# 输入鞋码，并按“（鞋码 + 10）/ 2”估算脚长，结果单位为厘米。
shoe_size = float(input("请输入你的鞋码："))

foot_length: float = (shoe_size + 10) / 2

print("你的脚长是(单位:厘米)：", foot_length)
