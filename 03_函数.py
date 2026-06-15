"""
函数示例

学习内容：
1. 函数定义与调用
2. 参数与返回值
3. 局部变量与全局变量
4. 递归函数
5. 匿名函数 lambda

知识介绍：
1. 函数是什么
   函数就是“把一段可以重复使用的代码封装起来”。
   这样以后需要同样功能时，直接调用函数即可，
   不需要每次都重新写一遍代码。

2. 为什么要使用函数
   使用函数有几个明显好处：
   - 减少重复代码
   - 让程序结构更清晰
   - 更方便维护和修改
   - 更适合多人协作开发

3. 参数和返回值是什么
   参数：调用函数时传进去的数据。
   返回值：函数执行完成后返回出来的结果。
   例如加法函数中，两个数字就是参数，计算结果就是返回值。

4. 局部变量和全局变量
   局部变量：在函数内部定义，只能在函数内部使用。
   全局变量：在函数外部定义，整个文件中通常都可以访问。
   学会区分作用域，有助于理解变量为什么能用或不能用。

5. 递归函数是什么
   递归就是函数自己调用自己。
   它适合解决一些可以“拆成更小同类问题”的场景，
   比如阶乘、斐波那契数列、目录遍历等。

6. 匿名函数 lambda 是什么
   lambda 是一种简写函数的方式，
   适合写一些很短、只用一次的小函数。
"""

global_message = "我是全局变量"


def add(a: int, b: int) -> int:
    """返回两个整数的和。"""
    return a + b


def show_scope() -> None:
    """演示局部变量和全局变量。"""
    local_message = "我是局部变量"
    print(global_message)
    print(local_message)


def factorial(n: int) -> int:
    """使用递归计算阶乘。"""
    if n == 1:
        return 1
    return n * factorial(n - 1)


students = [("张三", 78), ("李四", 92), ("王五", 85)]
sorted_students = sorted(students, key=lambda item: item[1], reverse=True)

print("=== 1. 函数定义与返回值 ===")
print(f"3 + 5 = {add(3, 5)}")

print("\n=== 2. 变量作用域 ===")
show_scope()

print("\n=== 3. 递归函数 ===")
print(f"5 的阶乘是：{factorial(5)}")

print("\n=== 4. 匿名函数 lambda ===")
print(f"按成绩从高到低排序：{sorted_students}")
