@echo off
chcp 65001 >nul
echo ========================================
echo    视频剪辑工具 - 打包程序
echo ========================================
echo.

set "PYTHON_EXE="

echo [1/3] 查找Python安装路径...

for /f "delims=" %%i in ('where python 2^>nul') do (
    set "PYTHON_EXE=%%i"
    goto :found_python
)

for /f "delims=" %%i in ('where py 2^>nul') do (
    set "PYTHON_EXE=%%i"
    goto :found_python
)

:found_python
if not defined PYTHON_EXE (
    echo 警告: 未在系统PATH中找到Python
    echo.
    set /p PYTHON_EXE=请输入Python完整路径(例如 C:\Python314\python.exe): 
    if not exist "%PYTHON_EXE%" (
        echo 错误: 指定的Python路径不存在
        pause
        exit /b 1
    )
)

echo 找到Python: %PYTHON_EXE%
echo.

echo [2/3] 安装依赖包...
"%PYTHON_EXE%" -m pip install moviepy opencv-python pillow numpy pydub pyinstaller --quiet

echo.
echo [3/3] 开始打包...
echo 这可能需要几分钟，请耐心等待...
echo.

cd /d "%~dp0"
"%PYTHON_EXE%" -m PyInstaller video_editor.spec --clean

echo.
echo ========================================
echo    打包完成！
echo.
echo    可执行文件位于:
echo    dist\视频剪辑工具\视频剪辑工具.exe
echo ========================================
echo.
pause