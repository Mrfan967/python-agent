"""
生成器、迭代器、闭包、装饰器、元类、垃圾回收、内建函数

学习内容：
1. 生成器和 yield 的基本用法
2. 迭代器协议：__iter__() 和 __next__()
3. 闭包的概念和使用方式
4. 装饰器的写法和作用
5. 元类的入门理解
6. 垃圾回收机制
7. 常见内建函数的使用

知识介绍：
1. 什么是生成器
   生成器是一种“边生成、边取值”的特殊对象。
   它不会一次性把所有数据都放进内存，
   特别适合处理大量数据，比如读取大文件、分页数据等场景。

2. 什么是迭代器
   迭代器是可以被 next() 不断取值的对象。
   for 循环本质上就是在帮我们不断调用 next()。
   常见的列表、元组、字符串都可以被迭代。

3. 什么是闭包
   闭包就是“函数里面再定义函数”，
   并且内部函数还能记住外部函数的变量。
   它常用于保存状态、延迟执行、封装逻辑。

4. 什么是装饰器
   装饰器本质上是一个函数，
   用来在“不修改原函数核心代码”的前提下，
   给函数额外增加新功能。
   比如：日志打印、权限校验、统计运行时间。

5. 什么是元类
   元类可以理解成“创建类的类”。
   普通类用来创建对象，元类用来创建类。
   这个知识点偏进阶，常见于框架源码中。

6. 什么是垃圾回收
   Python 会自动管理内存。
   当一个对象没有任何变量再引用它时，
   Python 会在合适的时候把它回收掉。
   这样可以减少手动管理内存的负担。

7. 什么是内建函数
   内建函数就是 Python 解释器自带的函数，
   比如 sum()、max()、min()、sorted()、len()。
   熟练使用内建函数，可以让代码更简洁。

应用场景：
1. 生成器
   - 逐行读取大文件
   - 批量处理日志
   - 分页返回数据

2. 迭代器
   - 自定义可遍历对象
   - 实现自己的 for 循环数据源

3. 闭包
   - 记录函数运行时状态
   - 动态生成不同功能的函数

4. 装饰器
   - 接口权限验证
   - 登录校验
   - 日志记录
   - 性能统计

5. 元类
   - ORM 框架
   - Web 框架
   - 自动生成类属性或校验规则

6. 垃圾回收
   - 自动释放不再使用的对象
   - 减少内存泄漏风险

7. 内建函数
   - 快速统计、排序、求最大值最小值
   - 提高开发效率
"""


class CountDown:
    """自定义迭代器。"""

    def __init__(self, start: int) -> None:
        self.current = start

    def __iter__(self) -> "CountDown":
        return self

    def __next__(self) -> int:
        if self.current <= 0:
            raise StopIteration
        value = self.current
        self.current -= 1
        return value


def fibonacci(limit: int):
    """生成器函数。"""
    a, b = 0, 1
    for _ in range(limit):
        yield a
        a, b = b, a + b


def outer(message: str):
    """闭包示例。"""

    def inner() -> None:
        print(f"闭包保存的消息：{message}")

    return inner


def log_call(func):
    """装饰器示例。"""

    def wrapper(*args, **kwargs):
        print(f"正在调用函数：{func.__name__}")
        return func(*args, **kwargs)

    return wrapper


@log_call
def greet(name: str) -> None:
    print(f"你好，{name}")


class UpperAttrMeta(type):
    """把类属性名转成大写的元类。"""

    def __new__(mcls, name, bases, attrs):
        upper_attrs = {}
        for key, value in attrs.items():
            if key.startswith("__"):
                upper_attrs[key] = value
            else:
                upper_attrs[key.upper()] = value
        return super().__new__(mcls, name, bases, upper_attrs)


class DemoClass(metaclass=UpperAttrMeta):
    language = "python"


def demo_builtin_functions() -> None:
    """演示部分内建函数。"""
    numbers = [1, 2, 3, 4, 5]
    print("\n=== 内建函数 ===")
    print(f"sum(numbers) = {sum(numbers)}")
    print(f"max(numbers) = {max(numbers)}")
    print(f"min(numbers) = {min(numbers)}")
    print(f"sorted(numbers, reverse=True) = {sorted(numbers, reverse=True)}")


if __name__ == "__main__":
    print("=== 迭代器 ===")
    for item in CountDown(3):
        print(item)

    print("\n=== 生成器 ===")
    for item in fibonacci(6):
        print(item)

    print("\n=== 闭包 ===")
    printer = outer("Python 很有趣")
    printer()

    print("\n=== 装饰器 ===")
    greet("小红")

    print("\n=== 元类 ===")
    demo = DemoClass()
    print(f"是否存在大写属性 LANGUAGE：{hasattr(demo, 'LANGUAGE')}")
    print(f"类属性值：{demo.LANGUAGE}")

    print("\n=== 垃圾回收 ===")
    print("Python 主要通过引用计数和垃圾回收机制管理内存。")

    demo_builtin_functions()
