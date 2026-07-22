#!/bin/bash
# 一键启动整个多Agent开发团队

echo "🚀 启动多Agent开发团队系统..."

# 创建必要的目录
mkdir -p data/knowledge_base
mkdir -p logs

# 启动Docker容器
docker-compose up -d --build

# 等待系统启动
echo "⏳ 等待系统初始化..."
sleep 5

# 检查服务状态
echo "🔍 检查服务状态..."
docker-compose ps

echo "✅ 系统启动成功！"
echo "🌐 访问上帝视角: http://localhost:8080"
echo "📊 API文档: http://localhost:8900/docs"