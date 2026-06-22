"""
深拷贝、浅拷贝、私有化、进制、位运算、作用域、property

学习内容：
1. 浅拷贝和深拷贝
2. 常见进制表示方式
3. 位运算基础
4. 全局作用域和局部作用域
5. 私有属性和私有化思想
6. property 的使用

知识介绍：
1. 浅拷贝和深拷贝的区别
   浅拷贝只复制最外层对象，
   如果里面还有列表、字典等可变对象，内部数据仍然共用。
   深拷贝会把里面的对象也一起复制，互不影响。

2. 什么是进制
   常见的有二进制、八进制、十进制、十六进制。
   编程中经常会遇到不同进制之间的表示和转换。

3. 什么是位运算
   位运算是对二进制位进行操作，
   常见的有左移、右移、按位与、按位或。
   它常用于底层开发、权限控制、性能优化等场景。

4. 什么是作用域
   作用域表示变量可以生效的范围。
   局部变量一般只在函数内部有效，
   全局变量可以在更大范围内访问。

5. 什么是私有化
   私有化的目的是保护对象内部数据，
   不希望外部直接随意修改。
   Python 中通常通过双下划线属性来表示私有属性。

6. 什么是 property
   property 可以让我们像访问普通属性一样调用方法。
   这样既能保持写法简洁，
   又能在赋值或取值时加入校验逻辑。

应用场景：
1. 拷贝对象
   - 复制学生信息、订单数据、配置对象时避免互相影响

2. 位运算
   - 权限标记
   - 状态位控制
   - 性能要求较高的底层场景

3. 作用域
   - 理解变量在函数中的生命周期
   - 避免命名冲突

4. 私有化和 property
   - 银行账户余额控制
   - 用户年龄校验
   - 商品价格合法性检查
"""

import copy


def demo_copy() -> None:
    """演示浅拷贝和深拷贝。"""
    original = {"name": "张三", "scores": [90, 95]}
    shallow = copy.copy(original)
    deep = copy.deepcopy(original)

    original["scores"][0] = 60

    print("=== 拷贝演示 ===")
    print(f"原对象：{original}")
    print(f"浅拷贝：{shallow}")
    print(f"深拷贝：{deep}")


def demo_number_system() -> None:
    """演示进制和位运算。"""
    number = 18
    print("\n=== 进制与位运算 ===")
    print(f"十进制：{number}")
    print(f"二进制：{bin(number)}")
    print(f"八进制：{oct(number)}")
    print(f"十六进制：{hex(number)}")
    print(f"18 << 1 = {18 << 1}")
    print(f"18 >> 1 = {18 >> 1}")
    print(f"18 & 7 = {18 & 7}")
    print(f"18 | 7 = {18 | 7}")


global_message = "我是全局变量"


def demo_scope() -> None:
    """演示作用域。"""
    local_message = "我是局部变量"
    print("\n=== 作用域 ===")
    print(global_message)
    print(local_message)


class BankAccount:
    """演示私有属性和 property。"""

    def __init__(self, owner: str, balance: float) -> None:
        self.owner = owner
        self.__balance = balance

    @property
    def balance(self) -> float:
        return self.__balance

    @balance.setter
    def balance(self, value: float) -> None:
        if value < 0:
            raise ValueError("余额不能为负数")
        self.__balance = value

    def show_info(self) -> None:
        print(f"{self.owner} 的余额是 {self.__balance}")


if __name__ == "__main__":
    demo_copy()
    demo_number_system()
    demo_scope()

    print("\n=== 私有化与 property ===")
    account = BankAccount("小明", 1000)
    account.show_info()
    account.balance = 1500
    print(f"通过 property 读取余额：{account.balance}")
