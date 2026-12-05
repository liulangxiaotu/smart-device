# 知识点：write(arg, move=False, align, font) 在画布上写字
# align 可选 'left' / 'center' / 'right'；font 是 (字体名, 字号, 字形) 三元组
import turtle

turtle.write('Hello World!',            # 文字内容
             move=False,                # 不移动海龟位置
             align='left',              # 左对齐
             font=('Arial', 36, 'normal'))  # 字体样式
turtle.done()

print('探索完成')
