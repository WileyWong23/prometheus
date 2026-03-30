# Prometheus - 个人网站项目

一个现代化的个人网站项目，采用前后端分离架构，具有响应式设计和优雅的用户界面。

## 🌟 项目特色

- **现代化前端**: Vue 3 + TypeScript + Vite
- **高效后端**: Python Flask + SQLite数据库
- **响应式设计**: 适配桌面端和移动端
- **视频背景**: 动态视频背景提升视觉体验
- **安全认证**: JWT令牌认证系统

## 🚀 快速开始

### 环境要求

- Node.js 16+ 
- Python 3.8+
- Git

### 安装和运行

#### 前端开发

```bash
# 进入前端目录
cd frontend

# 安装依赖
npm install

# 启动开发服务器
npm run dev
```

前端服务将运行在 http://localhost:3002/

#### 后端开发

```bash
# 进入后端目录
cd backend

# 创建虚拟环境
python -m venv venv

# 激活虚拟环境
# Windows:
venv\\Scripts\\activate
# Linux/Mac:
source venv/bin/activate

# 安装依赖
pip install -r requirements.txt

# 启动后端服务
python app.py
```

后端服务将运行在 http://localhost:5000/

### 快速启动脚本

项目提供了快速启动脚本：

- **Windows**: `start-dev.bat`
- **Linux/Mac**: `start-dev.sh`

## 📁 项目结构

```
prometheus/
├── frontend/                 # 前端项目
│   ├── src/
│   │   ├── components/      # 公共组件
│   │   ├── views/           # 页面组件
│   │   ├── router/          # 路由配置
│   │   └── store/           # 状态管理
│   ├── public/              # 静态资源
│   └── package.json
├── backend/                 # 后端项目
│   ├── app.py              # Flask应用入口
│   ├── models/             # 数据模型
│   ├── routes/             # API路由
│   ├── utils/              # 工具函数
│   └── requirements.txt    # Python依赖
├── docs/                   # 项目文档
├── docker-compose.yml      # Docker配置
├── nginx.conf              # Nginx配置
└── README.md              # 项目说明
```

## 🎨 功能特性

### 前端功能
- [x] 响应式布局设计
- [x] 动态视频背景
- [x] 用户认证系统
- [x] 文章管理系统
- [x] 影集展示功能
- [x] 关于页面
- [x] 联系表单

### 后端功能
- [x] JWT认证系统
- [x] RESTful API
- [x] 数据库操作
- [x] 文件上传
- [x] 错误处理

## 🔧 技术栈

### 前端技术
- **框架**: Vue 3 + TypeScript
- **构建工具**: Vite
- **UI组件**: 原生CSS + SCSS
- **路由**: Vue Router
- **状态管理**: Pinia
- **HTTP客户端**: Axios

### 后端技术
- **框架**: Flask
- **数据库**: SQLite
- **认证**: JWT
- **ORM**: SQLAlchemy
- **CORS**: Flask-CORS

## 📱 页面展示

- **首页**: 欢迎页面，展示项目特色
- **文章**: 博客文章列表和详情
- **影集**: 图片展示和相册功能
- **关于**: 个人介绍和项目信息
- **联系**: 联系表单和社交媒体链接

## 🐳 Docker部署

项目支持Docker容器化部署：

```bash
# 构建并启动服务
docker-compose up -d

# 停止服务
docker-compose down
```

## 🔒 安全特性

- JWT令牌认证
- 密码哈希加密
- CORS跨域配置
- 输入验证和清理
- SQL注入防护

## 📄 许可证

本项目采用 MIT 许可证 - 查看 [LICENSE](LICENSE) 文件了解详情。

## 🤝 贡献

欢迎提交 Issue 和 Pull Request 来改进项目。

## 📞 联系

如有问题或建议，请联系项目维护者。

---

**Prometheus** - 点亮你的个人网站