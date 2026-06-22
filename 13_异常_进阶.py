"""
异常：捕获异常、异常的传递

学习内容：
1. 捕获单个异常
2. 捕获多个异常
3. 使用 else 和 finally
4. 使用 raise 主动抛出异常
5. 理解异常的传递过程

知识介绍：
1. 什么是异常
   异常就是程序运行时出现的错误。
   比如输入格式错误、除数为 0、文件不存在，
   都会导致程序报错。

2. 为什么要处理异常
   如果不处理异常，程序一出错就会中断。
   学会异常处理后，可以让程序更稳定，
   也可以给用户更清晰的提示信息。

3. try / except / else / finally 的作用
   try：放可能出错的代码
   except：捕获错误并处理
   else：没有发生异常时执行
   finally：无论是否异常，最后都会执行

4. 什么是异常传递
   当一个函数内部发生异常但没有处理时，
   异常会继续向调用它的上一级函数传递。
   如果一直没有处理，程序最终就会报错退出。

5. raise 的作用
   raise 用来主动抛出异常。
   它常用于参数校验、业务规则判断等场景。

应用场景：
1. 表单输入校验
   - 判断年龄、成绩、手机号格式是否正确

2. 文件处理
   - 读取文件失败时给出友好提示

3. 网络请求
   - 请求失败时捕获异常并提醒用户稍后重试

4. 业务规则控制
   - 当数据不满足要求时，主动抛出异常阻止程序继续执行
"""


def divide(a: float, b: float) -> float:
    """演示主动抛出异常。"""
    if b == 0:
        raise ZeroDivisionError("除数不能为 0")
    return a / b


def input_score(text: str) -> int:
    """读取成绩，并检查范围。"""
    score = int(input(text))
    if score < 0 or score > 100:
        raise ValueError("成绩必须在 0 到 100 之间")
    return score


def level_three() -> None:
    """第三层函数，制造异常。"""
    print("进入 level_three()")
    result = divide(10, 0)
    print(result)


def level_two() -> None:
    """第二层函数，不处理异常，继续向上抛。"""
    print("进入 level_two()")
    level_three()


def level_one() -> None:
    """第一层函数，统一处理异常。"""
    print("进入 level_one()")
    try:
        level_two()
    except ZeroDivisionError as error:
        print(f"捕获到异常：{error}")


def demo_multiple_exceptions() -> None:
    """演示多个异常分支。"""
    try:
        chinese = input_score("请输入语文成绩：")
        math = input_score("请输入数学成绩：")
        average = (chinese + math) / 2
    except ValueError as error:
        print(f"输入有误：{error}")
    else:
        print(f"平均分是：{average}")
    finally:
        print("成绩录入结束。")


if __name__ == "__main__":
    print("=== 异常的传递 ===")
    level_one()

    print("\n=== 多异常捕获 ===")
    demo_multiple_exceptions()
