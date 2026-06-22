"""
网络编程：进程池、进程间通信、多线程、进程和线程区别、协程、socket、UDP、TCP、HTTP

学习内容：
1. 进程池的基本使用
2. 进程间通信
3. 多线程基础
4. 进程和线程的区别
5. 协程的基本概念
6. socket 网络通信基础
7. UDP、TCP、HTTP 的区别和应用

知识介绍：
1. 什么是进程
   进程就是正在运行的程序。
   每个进程有独立的内存空间，彼此隔离性比较好。

2. 什么是线程
   线程是进程中的执行单元。
   一个进程里可以有多个线程，
   它们共享同一块内存空间。

3. 什么是进程池
   进程池就是提前准备好一组进程，
   需要执行任务时直接分配过去，
   可以减少频繁创建和销毁进程的开销。

4. 什么是进程间通信
   因为进程之间内存独立，
   所以它们传递数据时需要借助 Queue、Pipe 等工具。

5. 什么是协程
   协程是一种更轻量的并发方式，
   常用于高并发、等待时间多的任务，
   比如网络请求、爬虫、接口调用。

6. 什么是 socket
   socket 可以理解成网络通信的“插座”接口。
   两台主机上的程序通过 socket 来发送和接收数据。

7. UDP、TCP、HTTP 的区别
   UDP：无连接，速度快，但不保证一定送达
   TCP：有连接，可靠传输，适合重要数据
   HTTP：建立在 TCP 之上的应用层协议，浏览网页常用

应用场景：
1. 进程池
   - 批量处理多个独立任务
   - 图片处理、数据分析、日志处理

2. 多线程
   - 下载任务
   - 界面程序后台处理
   - I/O 密集型任务

3. 协程
   - 高并发接口请求
   - 异步 Web 服务
   - 爬虫程序

4. socket / TCP / UDP
   - 聊天室
   - 文件传输
   - 局域网通信
   - 游戏服务端

5. HTTP
   - 网站开发
   - 前后端接口调用
   - Web API 服务
"""

import asyncio
import queue
import socket
import threading
from multiprocessing import Process, Queue
from multiprocessing.pool import Pool


def task(name: str) -> None:
    """进程池任务。"""
    print(f"任务 {name} 正在执行")


def demo_pool() -> None:
    """演示进程池。"""
    print("=== 进程池 ===")
    pool = Pool(2)
    for index in range(3):
        pool.apply_async(task, args=(f"任务{index + 1}",))
    pool.close()
    pool.join()


def producer(shared_queue: Queue) -> None:
    """进程间通信：生产者。"""
    shared_queue.put("来自子进程的数据")


def consumer(shared_queue: Queue) -> None:
    """进程间通信：消费者。"""
    print(f"主进程收到：{shared_queue.get()}")


def demo_process_communication() -> None:
    """演示进程通信。"""
    print("\n=== 进程间通信 ===")
    shared_queue = Queue()
    process = Process(target=producer, args=(shared_queue,))
    process.start()
    process.join()
    consumer(shared_queue)


def thread_worker(name: str, work_queue: queue.Queue) -> None:
    """线程任务。"""
    while not work_queue.empty():
        item = work_queue.get()
        print(f"{name} 处理任务：{item}")
        work_queue.task_done()


def demo_threads() -> None:
    """演示多线程。"""
    print("\n=== 多线程 ===")
    work_queue: queue.Queue[str] = queue.Queue()
    for item in ["下载图片", "写入日志", "发送邮件"]:
        work_queue.put(item)

    t1 = threading.Thread(target=thread_worker, args=("线程1", work_queue))
    t2 = threading.Thread(target=thread_worker, args=("线程2", work_queue))
    t1.start()
    t2.start()
    t1.join()
    t2.join()


async def async_job(name: str, seconds: int) -> None:
    """协程任务。"""
    print(f"{name} 开始")
    await asyncio.sleep(seconds)
    print(f"{name} 结束")


async def demo_asyncio() -> None:
    """演示协程。"""
    print("\n=== 协程 ===")
    await asyncio.gather(async_job("协程A", 1), async_job("协程B", 1))


def demo_socket_notes() -> None:
    """输出 socket、UDP、TCP、HTTP 的基础说明。"""
    print(
        f"""
=== 网络编程补充说明 ===
1. 本机主机名：{socket.gethostname()}
2. socket 是网络通信的编程接口。
3. UDP 速度快、无连接，适合直播、语音等场景。
4. TCP 可靠、有连接，适合聊天、文件传输、网页访问。
5. HTTP 是建立在 TCP 之上的应用层协议，浏览器访问网站时常用。
6. 进程适合隔离性强的任务，线程适合共享内存的并发任务。
"""
    )


if __name__ == "__main__":
    demo_pool()
    demo_process_communication()
    demo_threads()
    asyncio.run(demo_asyncio())
    demo_socket_notes()
