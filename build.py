import os
import subprocess
import sys

def build_app():
    """use Nuitka to build the application"""

    # ensure the current directory is the project directory
    project_dir = os.path.dirname(os.path.abspath(__file__))
    os.chdir(project_dir)

    # Nuitka build command
    cmd = [
        'nuitka',
        '--standalone',
        '--onefile',
        '--windows-console-mode=disable',
        '--include-package-data=src/backend',
        '--include-data-dir=./web=web',
        '--output-filename=CalculatorApp',
        '--output-dir=dist',
        '--windows-icon-from-ico=assets/icon.ico',  # optional: add icon
        'src/webcalc.py'
    ]

    try:
        print("Start building the application...")
        subprocess.run(cmd, check=True)
        print("Build completed!")
    except subprocess.CalledProcessError as e:
        print(f"Build failed: {e}")
        sys.exit(1)
    except FileNotFoundError:
        print("Nuitka not found, please install it first: pip install nuitka")
        sys.exit(1)

if __name__ == '__main__':
    build_app()