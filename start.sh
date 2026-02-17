#!/bin/bash
# 金融数据分析平台 - 一键启动脚本

PROJECT_DIR="$(cd "$(dirname "$0")" && pwd)"

echo "========================================="
echo "  金融数据分析平台 启动中..."
echo "========================================="

# 启动后端
echo "[1/2] 启动后端 (FastAPI)..."
cd "$PROJECT_DIR"
if [ ! -d "backend/venv" ]; then
    echo "  创建虚拟环境..."
    python3 -m venv backend/venv
    source backend/venv/bin/activate
    pip install -r backend/requirements.txt -q
else
    source backend/venv/bin/activate
fi

uvicorn backend.main:app --reload --port 8000 &
BACKEND_PID=$!
echo "  后端已启动 (PID: $BACKEND_PID)"
echo "  API 文档: http://localhost:8000/docs"

# 启动前端
echo "[2/2] 启动前端 (Vite + React)..."
cd "$PROJECT_DIR/frontend"
if [ ! -d "node_modules" ]; then
    echo "  安装前端依赖..."
    npm install -q
fi

npm run dev &
FRONTEND_PID=$!
echo "  前端已启动 (PID: $FRONTEND_PID)"
echo "  访问地址: http://localhost:5173"

echo ""
echo "========================================="
echo "  启动完成!"
echo "  前端: http://localhost:5173"
echo "  后端: http://localhost:8000/docs"
echo "  按 Ctrl+C 停止所有服务"
echo "========================================="

# 捕获退出信号，关闭所有子进程
trap "echo '正在停止服务...'; kill $BACKEND_PID $FRONTEND_PID 2>/dev/null; exit 0" SIGINT SIGTERM

wait
