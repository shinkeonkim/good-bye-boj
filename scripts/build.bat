@echo off
echo ===========================================
echo  GoodByeBOJ Local Builder (Windows)
echo ===========================================

echo [1/3] Adding PyInstaller to virtual environment...
uv add pyinstaller

echo [2/3] Building executable using PyInstaller...
uv run pyinstaller --onefile --name "GoodByeBOJ-Windows" main.py

echo [3/3] Build complete!
echo You can find your executable inside the 'dist' folder:
echo  -^> dist\GoodByeBOJ-Windows.exe
echo ===========================================
pause
