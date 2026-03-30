# 🌌 Prometheus - 太空主题个人网站

> 探索无限宇宙，记录精彩瞬间

## 📋 项目简介

Prometheus 是一个基于太空主题的个人网站项目，集成了摄影作品展示、技术文章发布、评论互动等功能。项目采用现代化的技术栈，提供沉浸式的用户体验。

## 🚀 技术栈

### 前端技术
- **框架**: Vue 3 + TypeScript + Vite
- **UI组件**: Element Plus
- **状态管理**: Pinia
- **路由**: Vue Router
- **动画效果**: Three.js, GSAP, AOS
- **样式**: SCSS + 太空主题设计

### 后端技术
- **框架**: Python Flask
- **数据库**: PostgreSQL
- **缓存**: Redis
- **认证**: JWT
- **ORM**: SQLAlchemy
- **部署**: Docker + Docker Compose

### 开发工具
- **包管理**: npm / yarn
- **构建工具**: Vite
- **代码规范**: ESLint + Prettier
- **容器化**: Docker
- **CI/CD**: GitHub Actions

## 🏗️ 项目结构

```
prometheus/
├── src/                    # 前端源代码
│   ├── components/         # 公共组件
│   ├── views/             # 页面视图
│   ├── stores/            # 状态管理
│   ├── router/            # 路由配置
│   ├── styles/            # 样式文件
│   └── main.ts            # 入口文件
├── backend/               # 后端源代码
│   ├── app/               # 应用核心
│   │   ├── models/        # 数据模型
│   │   ├── routes/        # API路由
│   │   └── __init__.py    # 应用工厂
│   ├── config.py          # 配置文件
│   └── requirements.txt   # Python依赖
├── docker-compose.yml     # Docker编排
├── Dockerfile.frontend    # 前端镜像
└── README.md              # 项目文档
```

## 🚀 快速开始

### 环境要求

- Node.js 18+
- Python 3.11+
- Docker & Docker Compose
- PostgreSQL 15+
- Redis 7+

### 开发环境部署

1. **克隆项目**
   ```bash
   git clone <repository-url>
   cd prometheus
   ```

2. **配置环境变量**
   ```bash
   cp .env.example .env
   # 编辑 .env 文件，配置相应参数
   ```

3. **一键部署**
   ```bash
   chmod +x deploy.sh
   ./deploy.sh
   ```

4. **访问应用**
   - 前端: https://localhost:3000
   - 后端API: http://localhost:8000
   - 默认管理员: admin / admin123

### 手动部署（开发）

**前端开发**
```bash
cd prometheus
npm install
npm run dev
```

**后端开发**
```bash
cd backend
pip install -r requirements.txt
python app.py
```

## 📱 功能特性

### 前台展示系统
- ✅ 太空主题3D背景效果
- ✅ 影集时间轴展示
- ✅ 图片浏览和切换
- ✅ 富文本文章阅读
- ✅ 响应式设计
- ✅ 暗色主题切换

### 后台管理系统
- ✅ 管理员登录认证
- ✅ 影集创建和管理
- ✅ 图片批量上传
- ✅ 文章编辑和发布
- ✅ 评论审核管理
- ✅ 数据统计分析

### 技术特色
- 🚀 3D星空背景（Three.js）
- ✨ 粒子交互效果
- 📱 移动端完美适配
- 🔒 JWT安全认证
- 🐳 容器化部署
- 📊 性能监控

## 🔧 开发指南

### 添加新页面
1. 在 `src/views/` 创建Vue组件
2. 在 `src/router/index.ts` 添加路由
3. 更新导航菜单（如果需要）

### 添加API接口
1. 在 `backend/app/routes/` 创建路由文件
2. 定义数据模型（如果需要）
3. 在前端调用接口

### 自定义主题
修改 `src/styles/main.scss` 中的CSS变量：
```scss
:root {
  --space-primary: #667eea;    // 主色调
  --space-secondary: #764ba2;  // 辅助色
  --space-bg-dark: #0c0c1d;    // 背景色
}
```

## 🐳 生产部署

### Docker部署
```bash
# 构建镜像
docker-compose build

# 启动服务
docker-compose up -d

# 查看日志
docker-compose logs -f
```

### 环境变量配置
生产环境需要设置以下环境变量：
- `SECRET_KEY`: 应用密钥
- `JWT_SECRET_KEY`: JWT签名密钥
- `DATABASE_URL`: 数据库连接
- `REDIS_URL`: Redis连接

## 📊 性能优化

### 前端优化
- 代码分割和懒加载
- 图片压缩和懒加载
- CDN静态资源加速
- 服务端渲染（SSR）支持

### 后端优化
- 数据库索引优化
- Redis缓存热点数据
- 异步任务处理
- API响应压缩

## 🔒 安全配置

### 生产环境安全
- 使用HTTPS加密传输
- 设置强密码策略
- 定期更新依赖包
- 启用WAF防护
- 配置防火墙规则

### 数据保护
- 数据库加密存储
- 敏感信息脱敏
- 定期数据备份
- 访问权限控制

## 🤝 贡献指南

1. Fork 项目
2. 创建特性分支 (`git checkout -b feature/AmazingFeature`)
3. 提交更改 (`git commit -m 'Add some AmazingFeature'`)
4. 推送到分支 (`git push origin feature/AmazingFeature`)
5. 创建 Pull Request

## 📄 许可证

本项目采用 MIT 许可证 - 查看 [LICENSE](LICENSE) 文件了解详情

## 🙏 致谢

- [Vue.js](https://vuejs.org/) - 渐进式JavaScript框架
- [Flask](https://flask.palletsprojects.com/) - Python微框架
- [Three.js](https://threejs.org/) - 3D图形库
- [Element Plus](https://element-plus.org/) - Vue 3组件库

## 📞 联系我们

- 项目主页: [Prometheus Website](https://prometheus.example.com)
- 问题反馈: [GitHub Issues](https://github.com/yourname/prometheus/issues)
- 邮箱联系: admin@prometheus.com

---

<div align="center">

**探索无限可能，记录精彩瞬间** ✨

</div>