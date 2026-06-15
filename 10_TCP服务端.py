"""
网络编程基础示例：TCP 服务端

运行顺序：
1. 先运行本文件
2. 再运行 11_TCP客户端.py

知识介绍：
1. 网络编程是什么
   网络编程就是让两台程序通过网络互相发送和接收数据。
   最常见的场景就是客户端和服务端通信。

2. 服务端是什么
   服务端负责“等待别人来连接”，
   收到消息后再进行处理和回复。
   比如网站服务器、聊天服务器，本质上都属于服务端。

3. TCP 是什么
   TCP 是一种常见的网络传输协议，
   它的特点是连接稳定、数据可靠、顺序不乱。
   所以很多需要可靠通信的程序都会使用 TCP。

4. 这个示例主要学习什么
   - 创建 socket
   - 绑定 IP 和端口
   - 监听客户端连接
   - 接收和发送消息
   - 使用循环持续通信
   - 使用 exit 结束连接
"""

import socket

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind(("127.0.0.1", 9000))
server.listen(1)

print("TCP 服务端已启动，等待客户端连接...")
conn, addr = server.accept()
print(f"客户端已连接：{addr}")

while True:
    data = conn.recv(1024)
    if not data:
        print("客户端已断开连接。")
        break

    message = data.decode("utf-8")
    print(f"收到客户端消息：{message}")

    if message.lower() == "e":
        conn.send("收到退出指令，服务端准备关闭连接。".encode("utf-8"))
        print("客户端发送了 e，服务端结束本次通信。")
        break

    reply = f"服务端收到：{message}"
    conn.send(reply.encode("utf-8"))

conn.close()
server.close()
print("服务端已关闭。")
