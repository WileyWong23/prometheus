<template>
  <div class="home-view">
    <!-- 英雄区域 -->
    <section class="hero-section">
      <div class="hero-content">
        <div class="hero-text">
          <h1 class="hero-title" data-aos="fade-up">
            🌌 欢迎来到 <span class="gradient-text">Prometheus</span>
          </h1>
          <p class="hero-subtitle" data-aos="fade-up" data-aos-delay="200">
            探索无限宇宙，记录精彩瞬间
          </p>
          <p class="hero-description" data-aos="fade-up" data-aos-delay="400">
            这是一个融合太空主题的个人创作空间，展示摄影作品、技术文章和生活感悟。
          </p>
          <div class="hero-actions" data-aos="fade-up" data-aos-delay="600">
            <el-button type="primary" size="large" @click="$router.push('/albums')" class="space-button">
              浏览影集
            </el-button>
            <el-button size="large" @click="$router.push('/articles')" class="space-button-outline">
              阅读文章
            </el-button>
          </div>
        </div>
        <div class="hero-visual" data-aos="fade-left" data-aos-delay="800">
          <div class="planet-animation">
            <div class="planet"></div>
            <div class="orbit"></div>
            <div class="satellite"></div>
          </div>
        </div>
      </div>
    </section>

    <!-- 特色功能区域 -->
    <section class="features-section">
      <div class="container">
        <h2 class="section-title" data-aos="fade-up">特色功能</h2>
        <div class="features-grid">
          <div class="feature-card" data-aos="fade-up" data-aos-delay="200">
            <div class="feature-icon">📸</div>
            <h3>摄影影集</h3>
            <p>按时间轴展示个人摄影作品，支持影集分类管理</p>
          </div>
          <div class="feature-card" data-aos="fade-up" data-aos-delay="400">
            <div class="feature-icon">📝</div>
            <h3>技术文章</h3>
            <p>富文本编辑器支持，暗色主题阅读体验</p>
          </div>
          <div class="feature-card" data-aos="fade-up" data-aos-delay="600">
            <div class="feature-icon">🚀</div>
            <h3>太空主题</h3>
            <p>3D星空背景，粒子交互效果，沉浸式体验</p>
          </div>
          <div class="feature-card" data-aos="fade-up" data-aos-delay="800">
            <div class="feature-icon">📱</div>
            <h3>响应式设计</h3>
            <p>完美适配桌面端和移动端，随时随地访问</p>
          </div>
        </div>
      </div>
    </section>

    <!-- 最新内容预览 -->
    <section class="preview-section">
      <div class="container">
        <div class="preview-header">
          <h2 class="section-title" data-aos="fade-up">最新内容</h2>
          <el-button type="text" @click="$router.push('/albums')" class="view-all-btn">
            查看全部 →
          </el-button>
        </div>
        
        <div class="preview-content">
          <!-- 最新影集 -->
          <div class="preview-section" data-aos="fade-up">
            <h3>最新影集</h3>
            <div class="albums-preview">
              <div v-for="album in latestAlbums" :key="album.id" class="album-card">
                <div class="album-cover">
                  <img :src="album.cover" :alt="album.name" />
                  <div class="album-overlay">
                    <el-button type="primary" @click="$router.push(`/albums/${album.id}`)">
                      查看详情
                    </el-button>
                  </div>
                </div>
                <div class="album-info">
                  <h4>{{ album.name }}</h4>
                  <p>{{ album.description }}</p>
                  <span class="album-date">{{ album.date }}</span>
                </div>
              </div>
            </div>
          </div>
          
          <!-- 最新文章 -->
          <div class="preview-section" data-aos="fade-up" data-aos-delay="200">
            <h3>最新文章</h3>
            <div class="articles-preview">
              <div v-for="article in latestArticles" :key="article.id" class="article-card">
                <div class="article-content">
                  <h4>{{ article.title }}</h4>
                  <p>{{ article.summary }}</p>
                  <div class="article-meta">
                    <span>{{ article.date }}</span>
                    <span>·</span>
                    <span>{{ article.readTime }}</span>
                  </div>
                </div>
                <el-button type="text" @click="$router.push(`/articles/${article.id}`)" class="read-more-btn">
                  阅读全文 →
                </el-button>
              </div>
            </div>
          </div>
        </div>
      </div>
    </section>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue'
import AOS from 'aos'
import 'aos/dist/aos.css'

// 模拟数据
const latestAlbums = ref([
  {
    id: '1',
    name: '星空摄影',
    description: '银河与星轨的壮丽景象',
    cover: '/api/placeholder/300/200',
    date: '2025-03-28'
  },
  {
    id: '2',
    name: '城市夜景',
    description: '都市繁华的灯光秀',
    cover: '/api/placeholder/300/200',
    date: '2025-03-25'
  },
  {
    id: '3',
    name: '自然风光',
    description: '山水之间的自然之美',
    cover: '/api/placeholder/300/200',
    date: '2025-03-20'
  }
])

const latestArticles = ref([
  {
    id: '1',
    title: 'Vue3 + TypeScript 最佳实践',
    summary: '探索现代前端开发的最佳实践和技巧',
    date: '2025-03-29',
    readTime: '5分钟阅读'
  },
  {
    id: '2',
    title: '太空摄影技术指南',
    summary: '如何拍摄出令人震撼的星空照片',
    date: '2025-03-26',
    readTime: '8分钟阅读'
  },
  {
    id: '3',
    title: '响应式设计原理',
    summary: '构建适配多设备的现代网站',
    date: '2025-03-22',
    readTime: '6分钟阅读'
  }
])

onMounted(() => {
  AOS.init({
    duration: 1000,
    once: true,
    offset: 100
  })
})
</script>

<style lang="scss" scoped>
.home-view {
  min-height: 100vh;
}

.hero-section {
  min-height: 80vh;
  display: flex;
  align-items: center;
  position: relative;
  overflow: hidden;
}

.hero-content {
  max-width: 1200px;
  margin: 0 auto;
  padding: 0 2rem;
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 4rem;
  align-items: center;
}

.hero-text {
  z-index: 2;
}

.hero-title {
  font-size: 3.5rem;
  font-weight: 700;
  margin-bottom: 1rem;
  line-height: 1.2;
}

.gradient-text {
  background: linear-gradient(45deg, var(--space-primary), var(--space-accent));
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
}

.hero-subtitle {
  font-size: 1.5rem;
  color: var(--space-text-secondary);
  margin-bottom: 1rem;
}

.hero-description {
  font-size: 1.1rem;
  color: var(--space-text-muted);
  margin-bottom: 2rem;
  line-height: 1.6;
}

.hero-actions {
  display: flex;
  gap: 1rem;
  flex-wrap: wrap;
}

.space-button-outline {
  background: transparent !important;
  border: 2px solid var(--space-primary) !important;
  color: var(--space-primary) !important;
  
  &:hover {
    background: var(--space-primary) !important;
    color: white !important;
  }
}

.hero-visual {
  display: flex;
  justify-content: center;
  align-items: center;
}

.planet-animation {
  position: relative;
  width: 300px;
  height: 300px;
}

.planet {
  width: 120px;
  height: 120px;
  background: var(--space-gradient);
  border-radius: 50%;
  position: absolute;
  top: 50%;
  left: 50%;
  transform: translate(-50%, -50%);
  animation: float 6s ease-in-out infinite;
  box-shadow: 0 0 50px var(--space-primary);
}

.orbit {
  width: 250px;
  height: 250px;
  border: 2px solid var(--space-border);
  border-radius: 50%;
  position: absolute;
  top: 50%;
  left: 50%;
  transform: translate(-50%, -50%);
  animation: spin 20s linear infinite;
}

.satellite {
  width: 20px;
  height: 20px;
  background: var(--space-accent);
  border-radius: 50%;
  position: absolute;
  top: 0;
  left: 50%;
  transform: translateX(-50%);
  animation: spin 8s linear infinite;
}

.features-section {
  padding: 6rem 0;
  background: rgba(255, 255, 255, 0.02);
}

.section-title {
  text-align: center;
  font-size: 2.5rem;
  margin-bottom: 3rem;
  background: linear-gradient(45deg, var(--space-text-primary), var(--space-primary));
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
}

.features-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(280px, 1fr));
  gap: 2rem;
}

.feature-card {
  background: var(--space-bg-medium);
  border: 1px solid var(--space-border);
  border-radius: 12px;
  padding: 2rem;
  text-align: center;
  transition: all 0.3s ease;
  
  &:hover {
    transform: translateY(-5px);
    box-shadow: 0 20px 40px var(--space-shadow);
    border-color: var(--space-primary);
  }
  
  .feature-icon {
    font-size: 3rem;
    margin-bottom: 1rem;
  }
  
  h3 {
    font-size: 1.3rem;
    margin-bottom: 1rem;
    color: var(--space-text-primary);
  }
  
  p {
    color: var(--space-text-muted);
    line-height: 1.6;
  }
}

.preview-section {
  padding: 6rem 0;
}

.preview-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 3rem;
}

.view-all-btn {
  color: var(--space-primary) !important;
  font-weight: 600;
  
  &:hover {
    color: var(--space-accent) !important;
  }
}

.preview-content {
  display: grid;
  gap: 3rem;
}

.albums-preview, .articles-preview {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
  gap: 1.5rem;
}

.album-card {
  background: var(--space-bg-medium);
  border: 1px solid var(--space-border);
  border-radius: 12px;
  overflow: hidden;
  transition: all 0.3s ease;
  
  &:hover {
    transform: translateY(-5px);
    box-shadow: 0 20px 40px var(--space-shadow);
  }
}

.album-cover {
  position: relative;
  height: 200px;
  overflow: hidden;
  
  img {
    width: 100%;
    height: 100%;
    object-fit: cover;
    transition: transform 0.3s ease;
  }
  
  .album-overlay {
    position: absolute;
    top: 0;
    left: 0;
    width: 100%;
    height: 100%;
    background: rgba(0, 0, 0, 0.7);
    display: flex;
    align-items: center;
    justify-content: center;
    opacity: 0;
    transition: opacity 0.3s ease;
  }
  
  &:hover {
    img {
      transform: scale(1.1);
    }
    
    .album-overlay {
      opacity: 1;
    }
  }
}

.album-info {
  padding: 1.5rem;
  
  h4 {
    font-size: 1.2rem;
    margin-bottom: 0.5rem;
    color: var(--space-text-primary);
  }
  
  p {
    color: var(--space-text-muted);
    margin-bottom: 0.5rem;
  }
  
  .album-date {
    color: var(--space-primary);
    font-size: 0.9rem;
  }
}

.article-card {
  background: var(--space-bg-medium);
  border: 1px solid var(--space-border);
  border-radius: 12px;
  padding: 1.5rem;
  transition: all 0.3s ease;
  
  &:hover {
    transform: translateY(-3px);
    box-shadow: 0 10px 30px var(--space-shadow);
    border-color: var(--space-primary);
  }
}

.article-content {
  h4 {
    font-size: 1.2rem;
    margin-bottom: 0.5rem;
    color: var(--space-text-primary);
  }
  
  p {
    color: var(--space-text-muted);
    margin-bottom: 1rem;
    line-height: 1.5;
  }
}

.article-meta {
  display: flex;
  gap: 0.5rem;
  color: var(--space-text-muted);
  font-size: 0.9rem;
}

.read-more-btn {
  color: var(--space-primary) !important;
  font-weight: 600;
  
  &:hover {
    color: var(--space-accent) !important;
  }
}

// 响应式设计
@media (max-width: 768px) {
  .hero-content {
    grid-template-columns: 1fr;
    gap: 2rem;
    text-align: center;
  }
  
  .hero-title {
    font-size: 2.5rem;
  }
  
  .hero-actions {
    justify-content: center;
  }
  
  .planet-animation {
    width: 200px;
    height: 200px;
  }
  
  .planet {
    width: 80px;
    height: 80px;
  }
  
  .orbit {
    width: 180px;
    height: 180px;
  }
}

@keyframes spin {
  from { transform: translate(-50%, -50%) rotate(0deg); }
  to { transform: translate(-50%, -50%) rotate(360deg); }
}
</style>