"""
综合案例：学生管理系统

功能：
1. 添加学生
2. 显示学生
3. 查找学生
4. 退出系统

知识介绍：
1. 为什么要做综合案例
   学完前面的基础知识后，
   需要一个小项目把多个知识点串起来。
   综合案例可以帮助你把“会语法”变成“会写程序”。

2. 学生管理系统能练到什么
   这个案例会同时用到：
   - 列表保存多条数据
   - 字典保存一条学生信息
   - 函数拆分不同功能
   - while 循环实现菜单
   - if 判断用户选择
   - 异常处理输入错误

3. 管理系统类案例为什么常见
   因为它结构清晰、功能完整，
   非常适合入门阶段练习“增删改查”的基本思想。

4. 这个文件的学习目标
   不是追求复杂，而是让你学会：
   - 如何组织多个功能
   - 如何保存和查询数据
   - 如何写出一个完整的小程序
"""

students = []


def add_student() -> None:
    """添加学生信息。"""
    name = input("请输入姓名：")
    age = int(input("请输入年龄："))
    score = float(input("请输入成绩："))
    students.append({"name": name, "age": age, "score": score})
    print("添加成功。")


def show_students() -> None:
    """显示所有学生信息。"""
    if not students:
        print("当前没有学生信息。")
        return

    print("\n学生列表：")
    for index, student in enumerate(students, start=1):
        print(
            f"{index}. 姓名：{student['name']}，年龄：{student['age']}，成绩：{student['score']}"
        )


def search_student() -> None:
    """按姓名查找学生。"""
    name = input("请输入要查找的姓名：")
    for student in students:
        if student["name"] == name:
            print(
                f"找到学生：姓名：{student['name']}，年龄：{student['age']}，成绩：{student['score']}"
            )
            return
    print("未找到该学生。")


while True:
    print("\n=== 学生管理系统 ===")
    print("1. 添加学生")
    print("2. 显示学生")
    print("3. 查找学生")
    print("0. 退出")

    choice = input("请选择功能：")

    if choice == "1":
        try:
            add_student()
        except ValueError:
            print("输入格式错误，年龄必须是整数，成绩必须是数字。")
    elif choice == "2":
        show_students()
    elif choice == "3":
        search_student()
    elif choice == "0":
        print("感谢使用学生管理系统。")
        break
    else:
        print("无效选择，请重新输入。")
