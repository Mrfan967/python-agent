"""
分支和循环综合练习

这个文件把条件判断和循环组合在一起，
做成一个简单的命令行菜单，方便反复练习。

知识介绍：
1. 为什么要做综合练习
   单独学习 if、while、for 时，往往只是会写语法。
   真正做小练习时，需要把多个知识点组合起来使用。

2. 菜单程序是什么
   菜单程序就是先显示功能列表，
   然后让用户输入编号，再进入对应功能。
   它是很多管理系统、练习系统最基础的结构。

3. 这个文件适合练什么
   - 练习 while True 做主循环
   - 练习 if / elif / else 判断用户选择
   - 练习函数拆分功能
   - 练习异常处理
"""


def judge_score() -> None:
    """根据输入的成绩输出结果。"""
    score = float(input("请输入成绩："))

    if score >= 90:
        print("结果：优秀")
    elif score >= 60:
        print("结果：及格")
    else:
        print("结果：不及格")


def print_loop() -> None:
    """根据输入的次数执行 while 循环。"""
    loop_num = int(input("请输入循环次数："))

    count = 1
    while count <= loop_num:
        print(f"第 {count} 次打印")
        count += 1


while True:
    print("\n" + "=" * 30)
    print("欢迎使用综合练习系统")
    print("1. 成绩判断")
    print("2. 循环打印")
    print("0. 退出")
    print("=" * 30)

    choice = input("请选择功能：")

    if choice == "1":
        try:
            judge_score()
        except ValueError:
            print("输入格式错误，成绩必须是数字。")
    elif choice == "2":
        try:
            print_loop()
        except ValueError:
            print("输入格式错误，循环次数必须是整数。")
    elif choice == "0":
        print("程序已退出。")
        break
    else:
        print("无效选择，请重新输入。")
