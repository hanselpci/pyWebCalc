python -m nuitka --standalone --onefile --windows-console-mode=hide ^
    --include-data-dir=./web=web --output-filename=WebCalc --output-dir=output ^
    --windows-icon-from-ico=assets/icon.ico --show-progress --lto=no  --show-memory ^
    --plugin-enable=upx --onefile-no-compression src/webcalc.py
@pause