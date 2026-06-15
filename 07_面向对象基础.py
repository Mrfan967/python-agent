"""
面向对象基础示例

学习内容：
1. 定义类
2. __init__() 方法
3. 创建对象
4. 理解 self

知识介绍：
1. 面向对象是什么
   面向对象是一种组织代码的思想。
   它会把“数据”和“功能”放在一起管理，
   让程序更接近现实世界中的事物。

2. 类和对象是什么
   类可以理解成“图纸”或“模板”。
   对象可以理解成“按照图纸创建出来的具体实例”。
   比如 Student 是类，张三、李四就是对象。

3. __init__() 方法是什么
   __init__() 是对象创建时自动执行的方法，
   常用于给对象初始化属性。
   例如创建学生对象时，顺便设置姓名、年龄、成绩。

4. self 是什么
   self 代表“当前对象自己”。
   它让每个对象都能访问自己的属性和方法。

5. 为什么要学面向对象
   当程序变大后，单纯依靠函数会不够直观。
   面向对象更适合管理复杂数据和多个相关功能。
"""


class Student:
    """学生类。"""

    def __init__(self, name: str, age: int, score: float) -> None:
        self.name = name
        self.age = age
        self.score = score

    def introduce(self) -> None:
        print(f"我是 {self.name}，今年 {self.age} 岁，成绩是 {self.score}。")


student = Student("赵六", 18, 90)

print("=== 面向对象基础 ===")
student.introduce()
