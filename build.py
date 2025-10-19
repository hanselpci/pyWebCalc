import os
import subprocess
import sys

# TODO: Fix error “Nuitka not found, please install it first: pip install nuitka”

def build_app():
    """use Nuitka to build the application"""

    # ensure the current directory is the project directory
    project_dir = os.path.dirname(os.path.abspath(__file__))
    os.chdir(project_dir)

    env = os.environ.copy()

    # Nuitka build command
    cmd = [
        'workon',
        'webapp',
        '&&',
        'python',
        '-m',
        'nuitka',
        '--standalone',
        '--onefile',
        '--windows-console-mode=disable',
        '--include-data-dir=./web=web',
        '--output-filename=WebCalc',
        '--output-dir=output',
        '--windows-icon-from-ico=assets/icon.ico',  # optional: add icon
        '--show-progress',
        'src/webcalc.py'
    ]

    try:
        print(f"Start building the application... {' '.join(cmd)}")
        subprocess.run(cmd, check=True, env=env)
        print("Build completed!")
    except subprocess.CalledProcessError as e:
        print(f"Build failed: {e}")
        sys.exit(1)
    except FileNotFoundError:
        print("Nuitka not found, please install it first: pip install nuitka")
        sys.exit(1)

if __name__ == '__main__':
    build_app()
