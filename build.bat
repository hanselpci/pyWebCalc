python -m nuitka --standalone --onefile --windows-console-mode=disable ^
    --include-data-dir=./web=web --output-filename=WebCalc --output-dir=output ^
    --windows-icon-from-ico=assets/icon.ico src/webcalc.py
@pause