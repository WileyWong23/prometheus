#!/bin/bash

# Prometheus 项目开发环境启动脚本

echo "🚀 启动 Prometheus 开发环境..."

# 检查 Node.js 是否安装
if ! command -v node &> /dev/null; then
    echo "❌ Node.js 未安装，请先安装 Node.js"
    exit 1
fi

# 检查 Python 是否安装
if ! command -v python &> /dev/null && ! command -v python3 &> /dev/null; then
    echo "❌ Python 未安装，请先安装 Python"
    exit 1
fi

# 进入前端目录并安装依赖
echo "📦 安装前端依赖..."
cd frontend
if [ ! -d "node_modules" ]; then
    npm install
else
    echo "✅ 前端依赖已存在"
fi

# 启动前端开发服务器（后台运行）
echo "🌐 启动前端开发服务器..."
npm run dev &
FRONTEND_PID=$!

# 返回项目根目录
cd ..

# 进入后端目录并安装依赖
echo "🐍 安装后端依赖..."
cd backend

# 创建虚拟环境（如果不存在）
if [ ! -d "venv" ]; then
    echo "📝 创建 Python 虚拟环境..."
    python -m venv venv
fi

# 激活虚拟环境
if [ -f "venv/bin/activate" ]; then
    source venv/bin/activate
else
    source venv/Scripts/activate
fi

# 安装 Python 依赖
if [ ! -f "requirements_installed" ]; then
    echo "📦 安装 Python 依赖..."
    pip install -r requirements.txt
    touch requirements_installed
else
    echo "✅ Python 依赖已存在"
fi

# 启动后端开发服务器
echo "🔧 启动后端开发服务器..."
python app.py &
BACKEND_PID=$!

# 返回项目根目录
cd ..

echo ""
echo "🎉 开发环境启动完成！"
echo ""
echo "📊 服务访问地址："
echo "   前端: http://localhost:3000"
echo "   后端API: http://localhost:8000"
echo ""
echo "🔑 默认管理员账户："
echo "   用户名: admin"
echo "   密码: admin123"
echo ""
echo "💡 开发提示："
echo "   - 前端修改会自动热重载"
echo "   - 后端修改需要重启服务"
echo "   - 按 Ctrl+C 停止所有服务"
echo ""

# 等待用户中断
wait_for_interrupt() {
    echo "⏳ 按 Ctrl+C 停止服务..."
    while true; do
        sleep 1
    done
}

# 设置退出时的清理函数
cleanup() {
    echo ""
    echo "🛑 正在停止服务..."
    
    # 停止前端服务
    if [ ! -z "$FRONTEND_PID" ]; then
        kill $FRONTEND_PID 2>/dev/null
        echo "✅ 前端服务已停止"
    fi
    
    # 停止后端服务
    if [ ! -z "$BACKEND_PID" ]; then
        kill $BACKEND_PID 2>/dev/null
        echo "✅ 后端服务已停止"
    fi
    
    # 停用虚拟环境
    deactivate 2>/dev/null
    
    echo "👋 服务已完全停止"
    exit 0
}

# 设置信号处理
trap cleanup SIGINT SIGTERM

# 等待中断
wait_for_interrupt