"""
正则表达式：表示字符、表示数量、原始字符串、表示边界、匹配分组
"""

import re


def demo_character_rules() -> None:
    """演示字符匹配。"""
    text = "a1 b2 c3 hello_123"
    print("=== 表示字符 ===")
    print(re.findall(r"\w+", text))
    print(re.findall(r"[a-z]+", text))


def demo_quantity_rules() -> None:
    """演示数量匹配。"""
    mobile = "我的手机号是 13812345678"
    print("\n=== 表示数量 ===")
    print(re.findall(r"1\d{10}", mobile))


def demo_boundary_rules() -> None:
    """演示边界匹配。"""
    print("\n=== 表示边界 ===")
    print(re.findall(r"^hello", "hello python"))
    print(re.findall(r"python$", "I love python"))


def demo_group_rules() -> None:
    """演示分组提取。"""
    date_text = "今天是 2026-06-16"
    match = re.search(r"(\d{4})-(\d{2})-(\d{2})", date_text)
    if match:
        print("\n=== 匹配分组 ===")
        print(f"完整匹配：{match.group(0)}")
        print(f"年：{match.group(1)}")
        print(f"月：{match.group(2)}")
        print(f"日：{match.group(3)}")


if __name__ == "__main__":
    demo_character_rules()
    demo_quantity_rules()
    demo_boundary_rules()
    demo_group_rules()
