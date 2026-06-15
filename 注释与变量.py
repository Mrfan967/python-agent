"""
Python 基础知识示例

学习内容：
1. 注释的作用
2. 变量与常见数据类型
3. input() 和 print() 的基本用法
4. 运算符与类型转换

知识介绍：
1. 注释是什么
   注释就是写给“人”看的说明文字，Python 解释器不会执行它。
   注释的作用是帮助自己和别人理解代码在做什么。
   当程序变复杂时，适当的注释会让代码更容易阅读。

2. 变量是什么
   变量可以理解成“用来保存数据的名字”。
   比如 name 保存姓名，age 保存年龄，height 保存身高。
   后面需要使用这些数据时，直接通过变量名就能拿到。

3. 数据类型是什么
   不同的数据有不同的类型。
   例如：
   - 字符串 str：保存文字
   - 整数 int：保存整数数字
   - 浮点数 float：保存带小数的数字
   学会区分数据类型，是后面学习判断、函数、列表的基础。

4. 输入和输出为什么重要
   input() 用来接收用户输入的数据。
   print() 用来把结果显示出来。
   它们是最基础的人机交互方式，几乎所有入门程序都会用到。

5. 类型转换是什么
   有时候数据的类型不符合我们的需求，
   例如 input() 得到的内容默认是字符串，
   如果要参与数学计算，就需要转换成 int 或 float。
"""

# 单行注释：下面定义了 3 个不同类型的变量
name = "张三"
age = 20
height = 1.75

print("=== 1. 变量与数据类型 ===")
print(f"name = {name}，类型是 {type(name).__name__}")
print(f"age = {age}，类型是 {type(age).__name__}")
print(f"height = {height}，类型是 {type(height).__name__}")

print("\n=== 2. 格式化输出 ===")
print(f"我的名字是 {name}，今年 {age} 岁，身高 {height:.2f} 米。")

print("\n=== 3. 运算符与类型转换 ===")
age_next_year = age + 1
height_cm = int(height * 100)
age_str = str(age)

print(f"明年年龄：{age_next_year}")
print(f"身高换算成厘米：{height_cm}")
print(f"年龄转换成字符串后的结果：{age_str}，类型是 {type(age_str).__name__}")

print("\n=== 4. 输入函数示例 ===")
print("下面的 input 示例默认注释掉了，需要练习时可以取消注释。")
# hobby = input("请输入你的爱好：")
# print(f"你的爱好是：{hobby}")
