"""
异常示例

学习内容：
1. try / except / else / finally
2. 常见异常处理方式

知识介绍：
1. 异常是什么
   异常就是程序运行时出现的错误。
   比如把文字转成整数、除数写成 0、文件不存在，
   这些都会导致程序报错。

2. 为什么要处理异常
   如果不处理异常，程序一出错就会直接中断。
   学会异常处理后，我们可以给用户更友好的提示，
   也可以让程序在出错时更稳定。

3. try / except / else / finally 的作用
   try：放可能出错的代码
   except：捕获错误并处理
   else：没有出错时执行
   finally：不管是否出错，最后都会执行

4. 异常的常见用途
   - 输入校验
   - 文件读取失败处理
   - 网络请求失败处理
   - 防止程序因为小错误直接崩溃
"""

print("=== 异常处理示例 ===")

try:
    num1 = int(input("请输入第一个整数："))
    num2 = int(input("请输入第二个整数："))
    result = num1 / num2
except ValueError:
    print("输入错误：必须输入整数。")
except ZeroDivisionError:
    print("计算错误：除数不能为 0。")
else:
    print(f"计算结果：{result}")
finally:
    print("本次计算结束。")
