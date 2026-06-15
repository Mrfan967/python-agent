"""
分支和循环示例

学习内容：
1. if / elif / else 条件判断
2. while 循环
3. for 循环
4. break 和 continue 的作用

知识介绍：
1. 分支语句是什么
   分支语句就是“根据不同条件，执行不同代码”。
   生活里也很常见，比如：
   - 如果下雨，就带伞
   - 如果成绩大于等于 60，就显示及格
   Python 中最常见的分支语句是 if、elif、else。

2. 循环语句是什么
   循环语句就是“把一段代码重复执行很多次”。
   当我们需要重复做同样的事情时，循环会非常有用。
   比如：
   - 连续打印 1 到 100
   - 遍历一个列表中的每个元素
   - 重复输入，直到用户输入正确

3. while 和 for 的区别
   while 更适合“次数不确定”的情况，
   例如：一直输入，直到输入正确为止。
   for 更适合“遍历”或者“次数明确”的情况，
   例如：循环 5 次，或者遍历一个列表。

4. break 和 continue 的作用
   break：立刻结束整个循环。
   continue：跳过本次循环，直接进入下一次循环。
"""

print("=== 1. if-elif-else 成绩判断 ===")
score = 85

if score >= 90:
    print("成绩优秀")
elif score >= 60:
    print("成绩及格")
else:
    print("成绩不及格")

print("\n=== 2. while 循环 ===")
count = 1
while count <= 3:
    print(f"第 {count} 次执行 while 循环")
    count += 1

print("\n=== 3. for 循环 ===")
for number in range(1, 6):
    print(f"当前数字：{number}")

print("\n=== 4. break 和 continue ===")
for number in range(1, 6):
    if number == 2:
        print("遇到 2，跳过本次循环")
        continue
    if number == 5:
        print("遇到 5，结束循环")
        break
    print(f"保留下来的数字：{number}")
