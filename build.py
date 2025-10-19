import os
import subprocess
import sys

def build_app():
    """使用Nuitka打包应用程序"""

    # 确保当前目录是项目目录
    project_dir = os.path.dirname(os.path.abspath(__file__))
    os.chdir(project_dir)

    # Nuitka打包命令
    cmd = [
        'nuitka',
        '--standalone',
        '--onefile',
        '--windows-console-mode=disable',
        '--include-package-data=src/backend',
        '--include-data-dir=./web=web',
        '--output-filename=CalculatorApp',
        '--output-dir=dist',
        '--windows-icon-from-ico=assets/icon.ico',  # 可选：添加图标
        'src/gui.py'
    ]

    try:
        print("开始打包应用程序...")
        subprocess.run(cmd, check=True)
        print("打包完成！")
    except subprocess.CalledProcessError as e:
        print(f"打包失败: {e}")
        sys.exit(1)
    except FileNotFoundError:
        print("未找到Nuitka，请先安装: pip install nuitka")
        sys.exit(1)

if __name__ == '__main__':
    build_app()