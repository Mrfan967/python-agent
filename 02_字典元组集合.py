"""
字典、元组、集合示例

学习内容：
1. 字典的增删改查与遍历
2. 元组的基本使用
3. 集合的去重特性

知识介绍：
1. 字典（dict）
   字典是一种“键值对”数据类型，也就是用一个键（key）去对应一个值（value）。
   例如：姓名对应张三，年龄对应 20，成绩对应 95。
   它的特点是查找方便、结构清晰，适合保存一条对象信息。
   常见用途：
   - 保存学生信息、用户信息、商品信息
   - 统计数据
   - 根据名字查内容、根据编号查对象

2. 元组（tuple）
   元组和列表很像，也可以保存多个数据。
   不同点是：元组创建后一般不修改，所以它更适合保存“固定不变”的数据。
   常见用途：
   - 表示坐标，如 (10, 20)
   - 表示固定配置
   - 函数一次返回多个值

3. 集合（set）
   集合的特点是：元素不能重复，而且不讲顺序。
   它最常见的作用就是“去重”。
   常见用途：
   - 列表去重
   - 判断某个元素是否存在
   - 做交集、并集、差集运算
"""

print("=== 1. 字典 ===")
student = {"name": "李四", "age": 19, "score": 92}
print(f"原字典：{student}")

student["age"] = 20
student["class_name"] = "Python 1 班"
print(f"修改和新增后：{student}")

print("遍历字典：")
for key, value in student.items():
    print(f"{key} -> {value}")

removed_score = student.pop("score")
print(f"删除的成绩：{removed_score}")
print(f"删除后的字典：{student}")

print("\n=== 2. 元组 ===")
point = (10, 20)
print(f"坐标元组：{point}")
print(f"x = {point[0]}，y = {point[1]}")

print("\n=== 3. 集合 ===")
numbers = [1, 2, 2, 3, 4, 4, 5]
unique_numbers = set(numbers)
print(f"原列表：{numbers}")
print(f"去重后的集合：{unique_numbers}")
