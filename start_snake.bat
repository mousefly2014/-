@echo off
setlocal
cd /d "%~dp0"
echo Starting Snake game server...
python serve_snake.py 8000
endlocal
