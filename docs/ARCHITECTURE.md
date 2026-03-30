# 🏗️ Prometheus 个人网站技术架构文档

## 📋 架构概览

### 系统架构图
```
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│   前端层         │    │   网关层         │    │   应用层         │
│   Frontend      │◄──►│   Gateway       │◄──►│   Backend       │
│                 │    │                 │    │                 │
│ • React/Vue     │    │ • Nginx         │    │ • Python Flask  │
│ • TypeScript    │    │ • SSL/TLS       │    │ • REST API      │
│ • Three.js      │    │ • 负载均衡       │    │ • 业务逻辑       │
└─────────────────┘    └─────────────────┘    └─────────────────┘
                              │
                              ▼
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│   数据层         │    │   存储层         │    │   监控层         │
│   Database      │    │   Storage       │    │   Monitoring    │
│                 │    │                 │    │                 │
│ • PostgreSQL    │    │ • 云存储         │    │ • Prometheus    │
│ • Redis缓存      │    │ • CDN加速       │    │ • Grafana       │
│ • 数据备份        │    │ • 图片优化       │    │ • 日志监控       │
└─────────────────┘    └─────────────────┘    └─────────────────┘
```

## 🔧 技术栈选择

### 前台系统技术栈
```yaml
框架: Vue.js 3 + TypeScript + Vite
UI主题: 自定义太空暗色系主题
动画库:
  - Three.js (3D星空背景)
  - GSAP (交互动画)
  - Particle.js (太空粒子效果)
  - AOS (滚动动画)
特色功能:
  - 视差滚动效果
  - 鼠标悬停粒子
  - 星空主题切换
  - 响应式暗色设计
状态管理: Pinia
路由: Vue Router
```

### 后台管理系统技术栈
```yaml
框架: Vue.js 3 + TypeScript + Vite
UI组件: Element Plus (暗色主题)
编辑器:
  - Vditor (Markdown编辑器)
  - WangEditor (富文本编辑器)
功能模块:
  - 用户认证(JWT)
  - 影集管理
  - 图片批量上传
  - 文章管理
  - 数据统计
认证: JWT Token
权限: RBAC权限控制
```

### 后端技术栈
```yaml
框架: Python Flask 3.x
API文档: Swagger/OpenAPI 3.0
数据库ORM: SQLAlchemy 2.0
缓存: Redis
任务队列: Celery + Redis
认证: JWT + OAuth2
文件处理: Pillow (图片处理)
部署: Docker + Docker Compose
```

### 数据存储
```yaml
主数据库: PostgreSQL 15 (关系型数据)
缓存数据库: Redis 7.x (会话缓存、热点数据)
文件存储: 
  - 云存储: AWS S3 / 阿里云OSS
  - CDN: Cloudflare / 阿里云CDN
搜索引擎: Elasticsearch 8.x (文章搜索)
```

## 🏭 系统架构设计

### 1. 微服务架构
```python
# 服务拆分
app/
├── api-gateway/          # API网关
├── user-service/         # 用户服务
├── content-service/      # 内容管理服务
├── image-service/        # 图片处理服务
├── search-service/       # 搜索服务
└── notification-service/ # 通知服务
```

### 2. API设计规范
```python
# RESTful API设计
BASE_URL: https://api.prometheus.com/v1

端点示例:
- GET    /articles          # 获取文章列表
- POST   /articles          # 创建文章
- GET    /articles/{id}     # 获取文章详情
- PUT    /articles/{id}     # 更新文章
- DELETE /articles/{id}     # 删除文章

# 响应格式
{
    "code": 200,
    "message": "success",
    "data": {...},
    "timestamp": "2025-03-30T10:00:00Z"
}
```

### 3. 数据库设计
```sql
-- 核心表结构
-- 用户表
CREATE TABLE users (
    id UUID PRIMARY KEY,
    username VARCHAR(50) UNIQUE,
    email VARCHAR(100) UNIQUE,
    avatar_url TEXT,
    role VARCHAR(20) DEFAULT 'user', -- admin/user
    created_at TIMESTAMP
);

-- 影集表
CREATE TABLE albums (
    id UUID PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    description TEXT,
    cover_image_url TEXT,
    theme VARCHAR(50),
    is_public BOOLEAN DEFAULT true,
    sort_order INTEGER DEFAULT 0,
    created_by UUID REFERENCES users(id),
    created_at TIMESTAMP DEFAULT NOW(),
    updated_at TIMESTAMP DEFAULT NOW()
);

-- 文章表  
CREATE TABLE articles (
    id UUID PRIMARY KEY,
    title VARCHAR(200),
    content TEXT,
    content_type VARCHAR(20) DEFAULT 'markdown', -- markdown/rich_text
    cover_image_url TEXT,
    theme_settings JSONB,
    author_id UUID REFERENCES users(id),
    status VARCHAR(20), -- draft/published
    created_at TIMESTAMP
);

-- 图片表
CREATE TABLE images (
    id UUID PRIMARY KEY,
    title VARCHAR(200),
    description TEXT,
    image_url TEXT,
    album_id UUID REFERENCES albums(id),
    tags JSONB,
    exif_data JSONB,
    metadata JSONB,
    uploader_id UUID REFERENCES users(id),
    created_at TIMESTAMP
);
```

## 🐳 Docker容器化部署

### 1. Dockerfile设计
```dockerfile
# 后端Dockerfile
FROM python:3.11-slim

WORKDIR /app

# 安装系统依赖
RUN apt-get update && apt-get install -y \
    gcc \
    && rm -rf /var/lib/apt/lists/*

# 复制依赖文件
COPY requirements.txt .
RUN pip install -r requirements.txt

# 复制应用代码
COPY . .

# 暴露端口
EXPOSE 8000

# 启动命令
CMD ["gunicorn", "app:app", "-b", "0.0.0.0:8000", "--workers", "4"]
```

```dockerfile
# 前端Dockerfile
FROM node:18-alpine as builder

WORKDIR /app
COPY package*.json ./
RUN npm ci

COPY . .
RUN npm run build

FROM nginx:alpine
COPY --from=builder /app/dist /usr/share/nginx/html
COPY nginx.conf /etc/nginx/nginx.conf

EXPOSE 80
```

### 2. Docker Compose配置
```yaml
version: '3.8'

services:
  # 后端服务
  backend:
    build: ./backend
    ports:
      - "8000:8000"
    environment:
      - DATABASE_URL=postgresql://user:pass@db:5432/prometheus
      - REDIS_URL=redis://redis:6379
    depends_on:
      - db
      - redis

  # 前端服务
  frontend:
    build: ./frontend
    ports:
      - "80:80"
    depends_on:
      - backend

  # 数据库
  db:
    image: postgres:15
    environment:
      POSTGRES_DB: prometheus
      POSTGRES_USER: user
      POSTGRES_PASSWORD: pass
    volumes:
      - postgres_data:/var/lib/postgresql/data

  # Redis缓存
  redis:
    image: redis:7-alpine
    volumes:
      - redis_data:/data

volumes:
  postgres_data:
  redis_data:
```

### 3. 环境配置
```bash
# .env 文件示例
DATABASE_URL=postgresql://user:pass@localhost:5432/prometheus
REDIS_URL=redis://localhost:6379
SECRET_KEY=your-secret-key
CDN_BASE_URL=https://cdn.prometheus.com
UPLOAD_FOLDER=/app/uploads
```

## 🔒 安全架构

### 1. 认证授权
- JWT Token认证
- RBAC权限控制
- OAuth2第三方登录
- CSRF防护

### 2. 数据安全
- 数据库加密
- 传输层加密(TLS/SSL)
- 敏感信息脱敏
- 定期安全审计

### 3. 网络安全
- WAF防护
- DDoS防护
- 防火墙配置
- 安全组规则

## 📊 监控与日志

### 1. 应用监控
- Prometheus + Grafana
- 性能指标监控
- 错误率监控
- 响应时间监控

### 2. 日志管理
- ELK Stack (Elasticsearch, Logstash, Kibana)
- 结构化日志
- 日志分级
- 日志归档

### 3. 告警系统
- 关键指标告警
- 错误率告警
- 性能瓶颈告警
- 自动恢复机制

## 🚀 部署策略

### 1. 开发环境
- 本地Docker开发
- 热重载支持
- 调试工具集成

### 2. 测试环境
- 自动化测试
- 性能测试
- 安全测试

### 3. 生产环境
- 蓝绿部署
- 滚动更新
- 健康检查
- 自动扩缩容

## 🔄 CI/CD流程

```yaml
# GitHub Actions 示例
name: Deploy to Production

on:
  push:
    branches: [ main ]

jobs:
  deploy:
    runs-on: ubuntu-latest
    steps:
    - uses: actions/checkout@v2
    
    - name: Build and push Docker images
      run: |
        docker build -t prometheus-frontend ./frontend
        docker build -t prometheus-backend ./backend
        
    - name: Deploy to server
      run: |
        scp docker-compose.yml user@server:/app/
        ssh user@server "cd /app && docker-compose up -d"
```

## 📈 性能优化策略

### 1. 前端优化
- 代码分割
- 图片懒加载
- 缓存策略
- CDN加速

### 2. 后端优化
- 数据库索引优化
- 查询缓存
- 连接池优化
- 异步处理

### 3. 基础设施优化
- 负载均衡
- 自动扩缩容
- 内容分发
- 边缘计算

---

*本文档由架构师团队制定，最后更新：2025年3月30日*