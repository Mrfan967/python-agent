"""
企业级 Web 框架 Starlette 介绍及使用

运行前可先安装：
pip install starlette uvicorn

启动命令：
uvicorn 18_网络编程综合案例_starlette:app --reload
"""

try:
    from starlette.applications import Starlette
    from starlette.responses import HTMLResponse, JSONResponse
    from starlette.routing import Route
except ImportError:
    Starlette = None


async def homepage(request):
    """首页。"""
    return HTMLResponse("<h1>欢迎学习 Starlette</h1><p>这是一个轻量级 ASGI 框架。</p>")


async def api_users(request):
    """示例接口。"""
    data = [
        {"id": 1, "name": "张三"},
        {"id": 2, "name": "李四"},
    ]
    return JSONResponse({"message": "查询成功", "data": data})


if Starlette is not None:
    routes = [
        Route("/", homepage),
        Route("/users", api_users),
    ]
    app = Starlette(debug=True, routes=routes)
else:
    app = None


if __name__ == "__main__":
    print("=== Starlette 学习说明 ===")
    if app is None:
        print("当前环境未安装 starlette。")
        print("请先执行：pip install starlette uvicorn")
    else:
        print("应用已定义完成。")
        print("启动命令：uvicorn 18_网络编程综合案例_starlette:app --reload")
