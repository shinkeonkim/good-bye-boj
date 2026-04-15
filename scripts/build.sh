#!/usr/bin/env bash

# GoodByeBOJ Local Build Script (MacOS / Linux)
# 이 스크립트는 PyInstaller를 사용하여 로컬 환경에서 main.py를 단일 실행 파일로 변환합니다.

echo "==========================================="
echo " GoodByeBOJ Local Builder (MacOS / Linux)"
echo "==========================================="

echo "[1/3] Adding PyInstaller to virtual environment..."
uv add pyinstaller

echo "[2/3] Building executable using PyInstaller..."
# Mac이나 Linux 환경에 맞추어 플랫폼 감지 (옵션)
if [ "$(uname)" == "Darwin" ]; then
    EXECUTABLE_NAME="GoodByeBOJ-MacOS"
else
    EXECUTABLE_NAME="GoodByeBOJ-Linux"
fi

uv run pyinstaller --onefile --name "$EXECUTABLE_NAME" main.py

echo "[3/3] Build complete!"
echo "You can find your executable inside the 'dist' folder:"
echo " -> dist/$EXECUTABLE_NAME"
echo "==========================================="
