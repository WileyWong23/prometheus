@echo off
chcp 65001 >nul

echo 🚀 启动 Prometheus 开发环境...
echo.

:: 检查 Node.js 是否安装
node --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ❌ Node.js 未安装，请先安装 Node.js
    pause
    exit /b 1
)

echo ✅ Node.js 已安装

:: 检查 Python 是否安装
python --version >nul 2>&1
if %errorlevel% neq 0 (
    python3 --version >nul 2>&1
    if %errorlevel% neq 0 (
        echo ❌ Python 未安装，请先安装 Python
        pause
        exit /b 1
    ) else (
        set PYTHON_CMD=python3
    )
) else (
    set PYTHON_CMD=python
)

echo ✅ Python 已安装

:: 进入前端目录并安装依赖
echo 📦 安装前端依赖...
cd frontend

if not exist "node_modules" (
    npm install
    if %errorlevel% neq 0 (
        echo ❌ 前端依赖安装失败
        pause
        exit /b 1
    )
) else (
    echo ✅ 前端依赖已存在
)

:: 启动前端开发服务器（后台运行）
echo 🌐 启动前端开发服务器...
start "Frontend Server" npm run dev

:: 返回项目根目录
cd ..

:: 进入后端目录
echo 🐍 安装后端依赖...
cd backend

:: 创建虚拟环境（如果不存在）
if not exist "venv" (
    echo 📝 创建 Python 虚拟环境...
    %PYTHON_CMD% -m venv venv
)

:: 激活虚拟环境
call venv\Scripts\activate.bat

:: 安装 Python 依赖
if not exist "requirements_installed" (
    echo 📦 安装 Python 依赖...
    pip install -r requirements.txt
    if %errorlevel% neq 0 (
        echo ❌ Python 依赖安装失败
        pause
        exit /b 1
    )
    echo. > requirements_installed
) else (
    echo ✅ Python 依赖已存在
)

:: 启动后端开发服务器
echo 🔧 启动后端开发服务器...
start "Backend Server" %PYTHON_CMD% app.py

:: 返回项目根目录
cd ..

echo.
echo 🎉 开发环境启动完成！
echo.
echo 📊 服务访问地址：
echo    前端: http://localhost:3000
echo    后端API: http://localhost:8000
echo.
echo 🔑 默认管理员账户：
echo    用户名: admin
echo    密码: admin123
echo.
echo 💡 开发提示：
echo    - 前端修改会自动热重载
echo    - 后端修改需要重启服务
echo    - 按任意键停止服务
echo.

pause