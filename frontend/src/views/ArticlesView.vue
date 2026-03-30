<template>
  <div class="articles-view">
    <!-- 视频背景 -->
    <div class="video-background">
      <video autoplay muted loop playsinline>
        <source src="/background.mp4" type="video/mp4">
      </video>
      <div class="video-overlay"></div>
    </div>
    
    <!-- 页面内容 -->
    <div class="container">
      <div class="page-header">
        <h1 class="page-title">📝 技术文章</h1>
        <p class="page-description">分享技术见解和开发经验</p>
      </div>
      
      <!-- 文章列表 -->
      <div class="articles-list">
        <article 
          v-for="article in articles" 
          :key="article.id" 
          class="article-card"
          @click="viewArticle(article.id)"
        >
          <div class="article-image">
            <img :src="article.coverImage || '/api/placeholder/400/200'" :alt="article.title" />
          </div>
          <div class="article-content">
            <div class="article-meta">
              <span class="article-category" :style="{ backgroundColor: getCategoryColor(article.category) }">
                {{ article.category }}
              </span>
              <span class="article-date">{{ formatDate(article.createdAt) }}</span>
            </div>
            <h2 class="article-title">{{ article.title }}</h2>
            <p class="article-summary">{{ article.summary }}</p>
            <div class="article-footer">
              <div class="article-stats">
                <span class="read-count">👁️ {{ article.readCount }} 阅读</span>
                <span class="comment-count">💬 {{ article.commentCount }} 评论</span>
              </div>
              <div class="article-author">
                <img :src="article.author.avatar" :alt="article.author.name" class="author-avatar" />
                <span class="author-name">{{ article.author.name }}</span>
              </div>
            </div>
          </div>
        </article>
      </div>
      
      <!-- 空状态 -->
      <div v-if="articles.length === 0" class="empty-state">
        <div class="empty-icon">📄</div>
        <h3>还没有文章</h3>
        <p>写下你的第一篇技术文章，分享知识</p>
        <button class="create-button" @click="createArticle">写文章</button>
      </div>
      
      <!-- 分页 -->
      <div v-if="articles.length > 0" class="pagination">
        <el-pagination
          v-model:current-page="currentPage"
          v-model:page-size="pageSize"
          :total="totalArticles"
          :page-sizes="[6, 12, 24]"
          layout="total, sizes, prev, pager, next, jumper"
          background
        />
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted, computed } from 'vue'
import { useRouter } from 'vue-router'

interface Article {
  id: string
  title: string
  summary: string
  content: string
  coverImage?: string
  category: string
  readCount: number
  commentCount: number
  createdAt: string
  updatedAt: string
  author: {
    id: string
    name: string
    avatar: string
  }
}

const router = useRouter()

const articles = ref<Article[]>([])
const currentPage = ref(1)
const pageSize = ref(6)
const totalArticles = ref(0)

// 模拟数据
const mockArticles: Article[] = [
  {
    id: '1',
    title: 'Vue 3 组合式 API 最佳实践',
    summary: '深入探讨 Vue 3 组合式 API 的使用技巧和最佳实践，提升代码可维护性和复用性。',
    content: '文章内容...',
    coverImage: '/api/placeholder/400/200',
    category: '前端开发',
    readCount: 156,
    commentCount: 12,
    createdAt: '2024-01-20',
    updatedAt: '2024-01-20',
    author: {
      id: '1',
      name: '太空探索者',
      avatar: '/api/placeholder/40/40'
    }
  },
  {
    id: '2',
    title: 'Python Flask 构建 RESTful API',
    summary: '使用 Flask 框架快速构建高性能的 RESTful API，包含认证、验证和错误处理。',
    content: '文章内容...',
    coverImage: '/api/placeholder/400/200',
    category: '后端开发',
    readCount: 89,
    commentCount: 8,
    createdAt: '2024-01-18',
    updatedAt: '2024-01-18',
    author: {
      id: '1',
      name: '太空探索者',
      avatar: '/api/placeholder/40/40'
    }
  },
  {
    id: '3',
    title: 'TypeScript 类型系统深度解析',
    summary: '全面解析 TypeScript 类型系统的高级特性，包括泛型、条件类型和映射类型。',
    content: '文章内容...',
    coverImage: '/api/placeholder/400/200',
    category: 'TypeScript',
    readCount: 203,
    commentCount: 15,
    createdAt: '2024-01-15',
    updatedAt: '2024-01-15',
    author: {
      id: '1',
      name: '太空探索者',
      avatar: '/api/placeholder/40/40'
    }
  }
]

const loadArticles = async () => {
  try {
    // 模拟API调用
    await new Promise(resolve => setTimeout(resolve, 800))
    articles.value = mockArticles
    totalArticles.value = mockArticles.length
  } catch (error) {
    console.error('加载文章失败:', error)
  }
}

const viewArticle = (articleId: string) => {
  router.push(`/articles/${articleId}`)
}

const createArticle = () => {
  // 跳转到文章编辑页面
  router.push('/admin/articles/create')
}

const getCategoryColor = (category: string) => {
  const colors: Record<string, string> = {
    '前端开发': '#6366f1',
    '后端开发': '#10b981',
    'TypeScript': '#3178c6',
    '数据库': '#f59e0b',
    'DevOps': '#ef4444'
  }
  return colors[category] || '#6b7280'
}

const formatDate = (dateString: string) => {
  return new Date(dateString).toLocaleDateString('zh-CN')
}

// 分页后的文章列表
const paginatedArticles = computed(() => {
  const start = (currentPage.value - 1) * pageSize.value
  const end = start + pageSize.value
  return articles.value.slice(start, end)
})

onMounted(() => {
  loadArticles()
})
</script>

<style scoped lang="scss">
.articles-view {
  min-height: 100vh;
  position: relative;
}

.video-background {
  position: fixed;
  top: 0;
  left: 0;
  width: 100%;
  height: 100%;
  z-index: 0;
  pointer-events: none;
  overflow: hidden;

  video {
    position: absolute;
    top: 50%;
    left: 50%;
    min-width: 100%;
    min-height: 100%;
    width: auto;
    height: auto;
    transform: translate(-50%, -50%);
    object-fit: cover;
  }

  .video-overlay {
    position: absolute;
    top: 0;
    left: 0;
    width: 100%;
    height: 100%;
    background: linear-gradient(
      135deg, 
      rgba(15, 12, 41, 0.8) 0%, 
      rgba(48, 43, 99, 0.7) 50%, 
      rgba(36, 36, 62, 0.8) 100%
    );
    z-index: 1;
  }
}

.container {
  position: relative;
  z-index: 2;
}

.stars-background {
  position: absolute;
  top: 0;
  left: 0;
  width: 100%;
  height: 100%;
  background: linear-gradient(135deg, #0f0c29 0%, #302b63 50%, #24243e 100%);
  z-index: -1;
}

.stars {
  position: absolute;
  top: 0;
  left: 0;
  width: 100%;
  height: 100%;
  background-image: 
    radial-gradient(2px 2px at 20px 30px, #eee, transparent),
    radial-gradient(2px 2px at 40px 70px, #fff, transparent),
    radial-gradient(1px 1px at 90px 40px, #fff, transparent),
    radial-gradient(1px 1px at 130px 80px, #fff, transparent),
    radial-gradient(2px 2px at 160px 30px, #ddd, transparent);
  background-repeat: repeat;
  background-size: 200px 100px;
  animation: stars 50s linear infinite;
}

.stars2, .stars3 {
  @extend .stars;
  background-size: 300px 150px;
  animation-duration: 100s;
}

.stars3 {
  background-size: 400px 200px;
  animation-duration: 150s;
}

@keyframes stars {
  from { transform: translateY(0); }
  to { transform: translateY(-200px); }
}

.container {
  max-width: 1000px;
  margin: 0 auto;
  padding: 40px 20px;
}

.page-header {
  text-align: center;
  margin-bottom: 60px;
  
  .page-title {
    color: #fff;
    font-size: 3rem;
    margin-bottom: 10px;
    text-shadow: 0 2px 10px rgba(0, 0, 0, 0.3);
  }
  
  .page-description {
    color: rgba(255, 255, 255, 0.7);
    font-size: 1.2rem;
  }
}

.articles-list {
  display: grid;
  gap: 30px;
  margin-bottom: 40px;
}

.article-card {
  background: rgba(255, 255, 255, 0.1);
  backdrop-filter: blur(10px);
  border-radius: 15px;
  overflow: hidden;
  border: 1px solid rgba(255, 255, 255, 0.2);
  transition: all 0.3s ease;
  cursor: pointer;
  display: flex;
  
  &:hover {
    transform: translateY(-3px);
    box-shadow: 0 8px 25px rgba(0, 0, 0, 0.2);
    border-color: rgba(99, 102, 241, 0.5);
  }
  
  .article-image {
    flex: 0 0 250px;
    
    img {
      width: 100%;
      height: 100%;
      object-fit: cover;
    }
  }
  
  .article-content {
    flex: 1;
    padding: 25px;
    display: flex;
    flex-direction: column;
  }
}

.article-meta {
  display: flex;
  align-items: center;
  gap: 15px;
  margin-bottom: 15px;
  
  .article-category {
    color: white;
    padding: 4px 12px;
    border-radius: 20px;
    font-size: 0.8rem;
    font-weight: 500;
  }
  
  .article-date {
    color: rgba(255, 255, 255, 0.6);
    font-size: 0.85rem;
  }
}

.article-title {
  color: #fff;
  font-size: 1.4rem;
  font-weight: 600;
  margin-bottom: 10px;
  line-height: 1.3;
}

.article-summary {
  color: rgba(255, 255, 255, 0.7);
  line-height: 1.6;
  margin-bottom: 20px;
  flex: 1;
}

.article-footer {
  display: flex;
  justify-content: space-between;
  align-items: center;
  
  .article-stats {
    display: flex;
    gap: 20px;
    
    span {
      color: rgba(255, 255, 255, 0.6);
      font-size: 0.85rem;
    }
  }
  
  .article-author {
    display: flex;
    align-items: center;
    gap: 8px;
    
    .author-avatar {
      width: 24px;
      height: 24px;
      border-radius: 50%;
    }
    
    .author-name {
      color: rgba(255, 255, 255, 0.8);
      font-size: 0.9rem;
    }
  }
}

.empty-state {
  text-align: center;
  padding: 80px 20px;
  
  .empty-icon {
    font-size: 4rem;
    margin-bottom: 20px;
  }
  
  h3 {
    color: #fff;
    font-size: 1.5rem;
    margin-bottom: 10px;
  }
  
  p {
    color: rgba(255, 255, 255, 0.7);
    margin-bottom: 30px;
  }
  
  .create-button {
    background: linear-gradient(135deg, #6366f1 0%, #8b5cf6 100%);
    color: white;
    border: none;
    padding: 12px 30px;
    border-radius: 8px;
    font-size: 1rem;
    cursor: pointer;
    transition: all 0.3s ease;
    
    &:hover {
      transform: translateY(-2px);
      box-shadow: 0 5px 15px rgba(99, 102, 241, 0.4);
    }
  }
}

.pagination {
  display: flex;
  justify-content: center;
  margin-top: 40px;
}

@media (max-width: 768px) {
  .container {
    padding: 20px 15px;
  }
  
  .page-header .page-title {
    font-size: 2rem;
  }
  
  .article-card {
    flex-direction: column;
    
    .article-image {
      flex: none;
      height: 180px;
    }
  }
  
  .article-footer {
    flex-direction: column;
    gap: 15px;
    align-items: flex-start;
  }
}
</style>