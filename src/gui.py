import threading
import time
import sys
import os
import webview
from backend import app
import uvicorn

def run_server():
    """在单独线程中运行FastAPI服务器"""
    uvicorn.run(app, host="127.0.0.1", port=8000, log_level="error")

def get_resource_path(relative_path):
    """获取资源文件的绝对路径，支持打包后和开发环境"""
    if hasattr(sys, '_MEIPASS'):
        return os.path.join(sys._MEIPASS, relative_path)
    return os.path.join(os.path.abspath("."), relative_path)

class Api:
    def __init__(self):
        self.window = None

    def set_window(self, window):
        self.window = window

def create_window():
    """创建并配置webview窗口"""

    # 确保后端服务器已启动
    time.sleep(1)

    # 获取HTML文件的路径
    html_file = get_resource_path("web/index.html")

    # 检查文件是否存在
    if not os.path.exists(html_file):
        print(f"警告: 找不到HTML文件: {html_file}")
        # 创建一个简单的备用HTML
        html_content = """
        <html>
            <body>
                <h1>Calculator App</h1>
                <p>HTML file not found. Please check the build process.</p>
            </body>
        </html>
        """
        with open(html_file, 'w', encoding='utf-8') as f:
            f.write(html_content)

    api = Api()

    window = webview.create_window(
        '数字加法计算器',
        url=html_file,
        js_api=api,
        width=500,
        height=700,
        resizable=False,
        background_color='#FFFFFF'
    )

    api.set_window(window)
    return window

if __name__ == '__main__':
    # 启动后端服务器线程
    server_thread = threading.Thread(target=run_server, daemon=True)
    server_thread.start()

    # 创建GUI窗口
    main_window = create_window()

    # 启动webview
    webview.start(debug=False)