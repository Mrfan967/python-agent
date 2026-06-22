"""
综合案例：客户信息管理系统

功能：
1. 添加客户
2. 查看客户
3. 搜索客户
4. 修改客户电话
5. 删除客户
"""

customers = []


def add_customer() -> None:
    """添加客户。"""
    customer_id = input("请输入客户编号：").strip()
    name = input("请输入客户姓名：").strip()
    phone = input("请输入客户电话：").strip()
    company = input("请输入所属公司：").strip()

    customers.append(
        {
            "id": customer_id,
            "name": name,
            "phone": phone,
            "company": company,
        }
    )
    print("客户添加成功。")


def show_customers() -> None:
    """显示所有客户。"""
    if not customers:
        print("当前没有客户信息。")
        return

    print("\n=== 客户列表 ===")
    for index, customer in enumerate(customers, start=1):
        print(
            f"{index}. 编号：{customer['id']}，姓名：{customer['name']}，"
            f"电话：{customer['phone']}，公司：{customer['company']}"
        )


def search_customer() -> dict | None:
    """按编号查询客户。"""
    customer_id = input("请输入要查找的客户编号：").strip()
    for customer in customers:
        if customer["id"] == customer_id:
            print("已找到客户信息：")
            print(customer)
            return customer
    print("没有找到该客户。")
    return None


def update_customer_phone() -> None:
    """修改客户电话。"""
    customer = search_customer()
    if customer is None:
        return

    new_phone = input("请输入新的电话号码：").strip()
    customer["phone"] = new_phone
    print("客户电话修改成功。")


def delete_customer() -> None:
    """删除客户。"""
    customer = search_customer()
    if customer is None:
        return

    customers.remove(customer)
    print("客户删除成功。")


def show_menu() -> None:
    """显示菜单。"""
    print(
        """
=== 客户信息管理系统 ===
1. 添加客户
2. 查看客户
3. 查询客户
4. 修改客户电话
5. 删除客户
0. 退出系统
"""
    )


def main() -> None:
    """程序入口。"""
    while True:
        show_menu()
        choice = input("请选择功能：").strip()

        if choice == "1":
            add_customer()
        elif choice == "2":
            show_customers()
        elif choice == "3":
            search_customer()
        elif choice == "4":
            update_customer_phone()
        elif choice == "5":
            delete_customer()
        elif choice == "0":
            print("欢迎下次使用。")
            break
        else:
            print("输入无效，请重新选择。")


if __name__ == "__main__":
    main()
