#!/bin/bash

echo "========================================"
echo "   用户管理系统 - 启动脚本"
echo "========================================"
echo

# 检查Python版本
if ! command -v python3 &> /dev/null; then
    echo "错误: 未找到Python3，请安装Python 3.8或更高版本"
    exit 1
fi

PYTHON_VERSION=$(python3 --version 2>&1 | awk '{print $2}')
echo "检测到Python版本: $PYTHON_VERSION"

# 启动后端服务器
echo
echo "[1/2] 启动后端服务器..."
echo "服务器将运行在: http://localhost:8000"
echo "按 Ctrl+C 停止服务器"
echo

cd backend
python3 server.py &
SERVER_PID=$!

# 等待服务器启动
sleep 3

echo
echo "[2/2] 启动完成！"
echo
echo "请按以下方式访问系统："
echo "1. 打开浏览器访问: http://localhost:8000"
echo "2. 或者打开前端文件: frontend/index.html"
echo
echo "========================================"
echo "后端进程ID: $SERVER_PID"
echo "停止服务器命令: kill $SERVER_PID"
echo "========================================"
echo

# 等待用户输入
read -p "按回车键停止服务器..." -n1 -s
echo
kill $SERVER_PID
echo "服务器已停止"