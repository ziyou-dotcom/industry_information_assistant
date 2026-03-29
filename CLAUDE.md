# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## 项目概述

**行业信息助手** - 基于 AI 的深度研究助手，支持多智能体协作、知识图谱、数据可视化等功能。

## 技术栈

- **前端**: React 19 + Vite + Ant Design 5 + TypeScript + ECharts + Valtio (状态管理)
- **后端**: FastAPI (Python 3.10+) + SQLAlchemy
- **基础设施**: PostgreSQL、Redis、Milvus (向量数据库)、Elasticsearch、MinIO
- **AI 能力**: 阿里云百炼 API (LLM + Embedding) + LangGraph 多智能体框架

## 常用命令

### 基础设施 (Docker)
```bash
# 启动所有中间件服务 (PostgreSQL、Redis、Milvus、Elasticsearch、MinIO)
docker compose up -d

# 或使用启动脚本
./start-services.sh start

# 查看服务状态
./start-services.sh status

# 查看日志
./start-services.sh logs postgres
```

### 后端
```bash
cd backend

# 安装依赖
pip install -r requirements.txt

# 配置环境变量
cp .env.example .env
# 然后编辑 .env 填入你的 API keys:
# - DASHSCOPE_API_KEY (阿里云百炼 LLM)
# - BOCHA_API_KEY (博查搜索)

# 启动后端 (运行在 http://localhost:8000)
python app/app_main.py
```

### 前端
```bash
cd frontend

# 安装依赖
npm install --legacy-peer-deps

# 启动开发服务器 (运行在 http://localhost:5173)
npm run dev

# 生产构建
npm run build
```

### API 文档
- 后端 API 文档: http://localhost:8000/docs

## 架构

### 后端结构 (`backend/app/`)

```
app/
├── app_main.py          # FastAPI 入口
├── router/              # API 路由处理
│   ├── auth_router.py   # 认证
│   ├── chat_router.py   # 聊天
│   ├── research_router.py # 深度研究
│   ├── document_router.py # 文档上传/RAG
│   └── ...
├── service/              # 业务逻辑
│   ├── deep_research_v2/ # 多智能体研究系统
│   │   ├── agents/      # 智能体实现
│   │   │   ├── architect.py   # 总架构师 (规划)
│   │   │   ├── scout.py       # 深度侦察员 (研究)
│   │   │   ├── data_analyst.py # 数据分析师
│   │   │   ├── wizard.py       # 代码向导 (执行)
│   │   │   ├── writer.py       # 报告撰写
│   │   │   └── critic.py       # 评审专家 (对抗审核)
│   │   ├── graph.py      # LangGraph 工作流编排
│   │   └── state.py      # 研究状态管理
│   ├── chat_service.py
│   ├── document_service.py
│   └── ...
├── models/              # SQLAlchemy 模型
├── schemas/             # Pydantic 请求/响应模型
└── core/                # 核心工具 (数据库、Redis、安全)
```

### 前端结构 (`frontend/src/`)

```
src/
├── api/                 # 后端 API 客户端
├── components/          # 可复用 UI 组件
├── pages/               # 页面
│   ├── chat/            # 聊天界面
│   ├── knowledge/       # 知识库管理
│   ├── memory/           # 长期记忆
│   ├── database/         # 数据库探索
│   ├── news/             # 新闻聚合
│   └── bidding/          # 招标信息
├── layout/base/         # 主导航布局
├── router/              # React Router 配置
└── store/              # Valtio 状态管理
```

### 深度研究工作流 (LangGraph)

深度研究系统使用多智能体图工作流：

```
规划 (ChiefArchitect) → 研究 (DeepScout) → 分析 (CodeWizard)
       ↓                                              ↓
评审 (CriticMaster) ← 撰写 (LeadWriter) ← 数据分析
       ↓
修订 (LeadWriter) → (如需要循环) → 完成
```

状态流转阶段：`planning → researching → analyzing → writing → reviewing → revising → complete`

## 主要 API 接口

- `POST /auth/login` - 用户登录认证
- `POST /chat/completion` - 聊天完成 (SSE 流式)
- `POST /research/stream` - 深度研究 (SSE 流式)
- `POST /documents/upload` - 上传文档用于 RAG
- `POST /knowledge/query` - 知识库检索

## 环境变量 (后端)

`backend/.env` 必填项：
- `DASHSCOPE_API_KEY` - 阿里云百炼 API 密钥
- `BOCHA_API_KEY` - 博查搜索 API 密钥

其他服务 (PostgreSQL、Redis、Milvus) 已通过 Docker Compose 预配置。
