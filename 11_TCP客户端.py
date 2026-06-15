"""
网络编程基础示例：TCP 客户端

运行前请先启动 10_TCP服务端.py。

知识介绍：
1. 客户端是什么
   客户端是主动发起连接的一方。
   例如浏览器访问网站、聊天程序连接服务器，
   这些都属于客户端行为。

2. 客户端通常做什么
   - 连接服务端
   - 发送请求
   - 接收返回结果

3. 学习这个文件时要注意什么
   客户端本身不能单独工作，
   它需要先连接一个正在运行的服务端。
   所以学习时要先启动服务端，再运行客户端。

4. 这个升级版能做什么
   - 反复输入多条消息
   - 持续接收服务端回复
   - 输入 exit 主动结束通信
"""

import socket

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect(("127.0.0.1", 9000))

print("已连接到服务端，输入消息开始聊天。输入 exit 结束。")

while True:
    message = input("请输入要发送的内容：").strip()
    if not message:
        print("输入不能为空，请重新输入。")
        continue

    client.send(message.encode("utf-8"))
    reply = client.recv(1024)
    print(f"收到服务端回复：{reply.decode('utf-8')}")

    if message.lower() == "exit":
        print("聊天已结束。")
        break

client.close()
