"""
封装、继承、多态示例

学习内容：
1. 封装：使用属性保护数据
2. 继承：子类复用父类能力
3. 多态：同一接口，不同表现

知识介绍：
1. 封装是什么
   封装就是把数据和操作数据的方法放在一起，
   并且尽量不要让外部随意乱改内部细节。
   这样可以提高安全性，也能降低出错概率。

2. 继承是什么
   继承就是“子类拥有父类的能力”。
   如果多个类有相同部分，就可以把公共内容写到父类中，
   子类直接复用，减少重复代码。

3. 多态是什么
   多态就是“同样的方法调用，不同对象有不同表现”。
   例如同样是 speak()，小狗和小猫发出的声音就不同。

4. 为什么这一组知识重要
   这三个概念是面向对象编程里最核心的内容，
   学会后才能更好地理解大型项目里的类设计。
"""


class Animal:
    """动物父类。"""

    def __init__(self, name: str) -> None:
        self._name = name

    def speak(self) -> None:
        print(f"{self._name} 发出了声音。")


class Dog(Animal):
    def speak(self) -> None:
        print(f"{self._name}：汪汪汪")


class Cat(Animal):
    def speak(self) -> None:
        print(f"{self._name}：喵喵喵")


def make_animal_speak(animal: Animal) -> None:
    animal.speak()


print("=== 封装、继承、多态 ===")
dog = Dog("小黑")
cat = Cat("小白")

make_animal_speak(dog)
make_animal_speak(cat)
