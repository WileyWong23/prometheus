# 🎨 Prometheus UI视觉设计指南

## 🌌 太空主题视觉风格

### 色彩方案 (暗色系太空主题)

#### 主色调
```css
/* 深空背景色 */
--space-dark: #0A0E17;
--space-deep: #121826;
--space-mid: #1A2235;

/* 星空点缀色 */
--star-blue: #4A7BFF;
--star-purple: #8B5CF6;
--star-cyan: #06D6A0;

/* 文字颜色 */
--text-primary: #E2E8F0;
--text-secondary: #94A3B8;
--text-muted: #64748B;
```

#### 配色应用
- **背景**: `--space-dark` (主背景)
- **卡片**: `--space-deep` (内容容器)
- **强调**: `--star-blue` (主要按钮、链接)
- **辅助**: `--star-purple` (次要元素、边框)
- **成功**: `--star-cyan` (成功状态、高亮)

### 字体选择
```css
/* 主要字体 - 科技感 */
--font-primary: 'Inter', -apple-system, sans-serif;

/* 代码字体 - 技术感 */
--font-code: 'Fira Code', 'JetBrains Mono', monospace;

/* 字号层级 */
--text-xs: 0.75rem;    /* 12px */
--text-sm: 0.875rem;   /* 14px */
--text-base: 1rem;     /* 16px */
--text-lg: 1.125rem;   /* 18px */
--text-xl: 1.25rem;    /* 20px */
--text-2xl: 1.5rem;    /* 24px */
--text-3xl: 1.875rem;  /* 30px */
```

## 🚀 界面组件设计

### 导航设计
#### 时间轴影集导航
```
┌────────────────────────────────────────┐
│ 2025年3月  ████████████████░░░░ 80%    │
│ 2025年2月  ██████████░░░░░░░░░░ 50%    │
│ 2025年1月  ████████████████████ 100%   │
│ 2024年12月 ██████░░░░░░░░░░░░░░ 30%    │
└────────────────────────────────────────┘
```

**交互效果**: 
- 鼠标悬停时显示影集预览图
- 点击进入影集详情页
- 进度条显示影集完成度

### 图片浏览组件
#### 图片卡片设计
```css
.picture-card {
  background: var(--space-deep);
  border: 1px solid var(--space-mid);
  border-radius: 12px;
  transition: transform 0.3s ease, box-shadow 0.3s ease;
}

.picture-card:hover {
  transform: translateY(-4px);
  box-shadow: 0 8px 32px rgba(74, 123, 255, 0.15);
}
```

### 文章阅读界面
#### 暗色系阅读器
```css
.article-reader {
  background: linear-gradient(135deg, var(--space-dark) 0%, var(--space-deep) 100%);
  color: var(--text-primary);
  line-height: 1.8;
}

.article-reader h1, .article-reader h2, .article-reader h3 {
  color: var(--star-blue);
  border-left: 4px solid var(--star-purple);
  padding-left: 1rem;
}
```

## ⚡ 交互效果设计

### 鼠标悬停效果
```css
/* 星空粒子效果 */
.hover-particle {
  position: relative;
  overflow: hidden;
}

.hover-particle:hover::before {
  content: '';
  position: absolute;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  background: radial-gradient(circle, var(--star-blue) 1px, transparent 1px);
  background-size: 10px 10px;
  animation: twinkle 2s infinite;
}

@keyframes twinkle {
  0%, 100% { opacity: 0.3; }
  50% { opacity: 0.8; }
}
```

### 页面切换动画
```css
/* 太空舱切换效果 */
.page-transition {
  animation: spaceSlide 0.5s ease-in-out;
}

@keyframes spaceSlide {
  from {
    opacity: 0;
    transform: translateX(100px) scale(0.95);
  }
  to {
    opacity: 1;
    transform: translateX(0) scale(1);
  }
}
```

## 📱 响应式设计规范

### 断点设置
```css
/* 移动端 */
@media (max-width: 768px) {
  .container { padding: 1rem; }
  .grid { grid-template-columns: 1fr; }
}

/* 平板端 */
@media (min-width: 769px) and (max-width: 1024px) {
  .container { padding: 2rem; }
  .grid { grid-template-columns: repeat(2, 1fr); }
}

/* 桌面端 */
@media (min-width: 1025px) {
  .container { padding: 3rem; }
  .grid { grid-template-columns: repeat(3, 1fr); }
}
```

### 移动端优化
- 触摸友好的按钮大小 (最小44px)
- 手势滑动浏览图片
- 简化导航结构
- 优化加载性能

## 🎯 设计系统组件

### 按钮组件
```css
.btn-primary {
  background: linear-gradient(135deg, var(--star-blue), var(--star-purple));
  color: white;
  border: none;
  padding: 0.75rem 1.5rem;
  border-radius: 8px;
  font-weight: 600;
  transition: all 0.3s ease;
}

.btn-primary:hover {
  transform: translateY(-2px);
  box-shadow: 0 4px 16px rgba(74, 123, 255, 0.3);
}
```

### 输入框组件
```css
.input-field {
  background: var(--space-deep);
  border: 1px solid var(--space-mid);
  border-radius: 6px;
  padding: 0.75rem;
  color: var(--text-primary);
  transition: border-color 0.3s ease;
}

.input-field:focus {
  border-color: var(--star-blue);
  outline: none;
  box-shadow: 0 0 0 3px rgba(74, 123, 255, 0.1);
}
```

## 🌠 太空主题元素

### 背景图案
```css
.space-background {
  background: 
    radial-gradient(circle at 20% 80%, rgba(74, 123, 255, 0.1) 0%, transparent 50%),
    radial-gradient(circle at 80% 20%, rgba(139, 92, 246, 0.1) 0%, transparent 50%),
    var(--space-dark);
  position: relative;
}

.space-background::before {
  content: '';
  position: absolute;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  background-image: 
    radial-gradient(white, rgba(255,255,255,.2) 2px, transparent 4px);
  background-size: 100px 100px;
  background-position: 0 0;
  animation: stars 60s linear infinite;
}

@keyframes stars {
  from { background-position: 0 0; }
  to { background-position: 1000px 1000px; }
}
```

---

**设计完成时间**: 2025年3月30日  
**设计版本**: v1.0  
**下次更新**: 根据反馈调整