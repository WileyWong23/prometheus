#!/bin/bash

# Prometheus 项目部署脚本

echo "🚀 开始部署 Prometheus 项目..."

# 检查Docker是否安装
if ! command -v docker &> /dev/null; then
    echo "❌ Docker 未安装，请先安装 Docker"
    exit 1
fi

if ! command -v docker-compose &> /dev/null; then
    echo "❌ Docker Compose 未安装，请先安装 Docker Compose"
    exit 1
fi

# 创建必要的目录
echo "📁 创建项目目录..."
mkdir -p backend/uploads
mkdir -p ssl

# 生成SSL证书（开发环境使用自签名证书）
echo "🔐 生成SSL证书..."
if [ ! -f ssl/cert.pem ] || [ ! -f ssl/key.pem ]; then
    openssl req -x509 -nodes -days 365 -newkey rsa:2048 \
        -keyout ssl/key.pem \
        -out ssl/cert.pem \
        -subj "/C=CN/ST=Beijing/L=Beijing/O=Prometheus/CN=localhost"
    echo "✅ SSL证书生成完成"
else
    echo "✅ SSL证书已存在"
fi

# 构建和启动服务
echo "🐳 构建和启动Docker服务..."
docker-compose down
docker-compose build --no-cache
docker-compose up -d

# 等待服务启动
echo "⏳ 等待服务启动..."
sleep 30

# 检查服务状态
echo "🔍 检查服务状态..."

# 检查后端服务
if curl -f http://localhost:8000/api/health > /dev/null 2>&1; then
    echo "✅ 后端服务运行正常"
else
    echo "❌ 后端服务启动失败"
    docker-compose logs backend
    exit 1
fi

# 检查前端服务
if curl -f http://localhost:3000 > /dev/null 2>&1; then
    echo "✅ 前端服务运行正常"
else
    echo "❌ 前端服务启动失败"
    docker-compose logs frontend
    exit 1
fi

# 检查数据库连接
echo "🗄️ 检查数据库连接..."
docker-compose exec db pg_isready -U prometheus -d prometheus

if [ $? -eq 0 ]; then
    echo "✅ 数据库连接正常"
else
    echo "❌ 数据库连接失败"
    exit 1
fi

echo ""
echo "🎉 部署完成！"
echo ""
echo "📊 服务访问地址："
echo "   前端: https://localhost:3000"
echo "   后端API: http://localhost:8000"
echo "   数据库: localhost:5432"
echo "   Redis: localhost:6379"
echo ""
echo "🔑 默认管理员账户："
echo "   用户名: admin"
echo "   密码: admin123"
echo ""
echo "📋 常用命令："
echo "   查看日志: docker-compose logs -f"
echo "   停止服务: docker-compose down"
echo "   重启服务: docker-compose restart"
echo "   查看状态: docker-compose ps"
echo ""

# 显示服务日志
echo "📝 服务启动日志："
docker-compose logs --tail=10