"""
文件操作示例

学习内容：
1. 文件的打开与关闭
2. 文件的写入和读取
3. with open() 的常用写法

知识介绍：
1. 文件操作是什么
   文件操作就是让 Python 程序去读文件、写文件、修改文件内容。
   比如读取文本、保存成绩、记录日志，都是文件操作。

2. 为什么要学习文件操作
   前面学的很多变量、列表、字典，
   在程序关闭后，数据通常就会消失。
   如果想把数据长期保存下来，就需要写入文件。

3. 文件操作的常见用途
   - 保存学生成绩
   - 保存账号信息
   - 读取配置文件
   - 记录程序运行日志

4. with open() 为什么常用
   with open() 是 Python 中最推荐的文件操作写法。
   它的好处是：使用结束后会自动关闭文件，
   不容易忘记 close()，代码也更简洁安全。
"""

file_name = "student_scores.txt"

print("=== 1. 写入文件 ===")
with open(file_name, "w", encoding="utf-8") as file:
    file.write("张三,88\n")
    file.write("李四,92\n")
    file.write("王五,79\n")
print(f"已写入文件：{file_name}")

print("\n=== 2. 读取文件 ===")
with open(file_name, "r", encoding="utf-8") as file:
    for line in file:
        print(line.strip())
