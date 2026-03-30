<template>
  <div class="article-detail">
    <!-- 视频背景 -->
    <div class="video-background">
      <video autoplay muted loop playsinline>
        <source src="/background.mp4" type="video/mp4">
      </video>
      <div class="video-overlay"></div>
    </div>
    
    <!-- 文章头部 -->
    <div class="article-header">
      <div class="article-meta">
        <el-breadcrumb separator="/" class="breadcrumb">
          <el-breadcrumb-item :to="{ path: '/' }">首页</el-breadcrumb-item>
          <el-breadcrumb-item :to="{ path: '/articles' }">文章</el-breadcrumb-item>
          <el-breadcrumb-item>{{ article.category }}</el-breadcrumb-item>
        </el-breadcrumb>
        
        <h1 class="article-title">{{ article.title }}</h1>
        
        <div class="article-info">
          <div class="info-item">
            <el-icon><Calendar /></el-icon>
            <span>{{ formatDate(article.created_at) }}</span>
          </div>
          <div class="info-item">
            <el-icon><View /></el-icon>
            <span>{{ article.read_count }} 次阅读</span>
          </div>
          <div class="info-item">
            <el-icon><Folder /></el-icon>
            <span>{{ article.category }}</span>
          </div>
        </div>
        
        <div class="article-tags">
          <el-tag
            v-for="tag in article.tags"
            :key="tag"
            type="info"
            size="small"
            class="tag"
          >
            {{ tag }}
          </el-tag>
        </div>
      </div>
      
      <div v-if="article.cover_image" class="article-cover">
        <el-image
          :src="article.cover_image"
          :alt="article.title"
          fit="cover"
          class="cover-image"
        />
      </div>
    </div>
    
    <!-- 文章内容 -->
    <div class="article-content">
      <div class="content-wrapper">
        <!-- Markdown 内容 -->
        <div 
          v-if="article.content_html" 
          class="markdown-content"
          v-html="article.content_html"
        ></div>
        
        <!-- 纯文本内容 -->
        <div v-else class="text-content">
          <pre>{{ article.content }}</pre>
        </div>
      </div>
    </div>
    
    <!-- 文章底部 -->
    <div class="article-footer">
      <div class="footer-actions">
        <el-button type="primary" :icon="Share" @click="shareArticle">分享</el-button>
        <el-button :icon="Star" @click="toggleFavorite">
          {{ isFavorite ? '已收藏' : '收藏' }}
        </el-button>
        
        <div class="like-section">
          <el-button 
            :icon="Like" 
            :type="isLiked ? 'primary' : 'default'"
            @click="toggleLike"
          >
            {{ article.likes || 0 }}
          </el-button>
        </div>
      </div>
      
      <div class="navigation">
        <el-button 
          v-if="prevArticle" 
          :icon="ArrowLeft" 
          @click="goToArticle(prevArticle.id)"
          class="nav-btn"
        >
          上一篇: {{ prevArticle.title }}
        </el-button>
        
        <el-button 
          v-if="nextArticle" 
          :icon="ArrowRight" 
          @click="goToArticle(nextArticle.id)"
          class="nav-btn next-btn"
        >
          下一篇: {{ nextArticle.title }}
          <el-icon class="btn-icon"><ArrowRight /></el-icon>
        </el-button>
      </div>
    </div>
    
    <!-- 评论区域 -->
    <div class="comments-section">
      <CommentList :article-id="article.id" />
    </div>
    
    <!-- 相关文章 -->
    <div v-if="relatedArticles.length > 0" class="related-articles">
      <h3 class="section-title">相关文章</h3>
      <div class="related-list">
        <div
          v-for="related in relatedArticles"
          :key="related.id"
          class="related-item"
          @click="goToArticle(related.id)"
        >
          <div class="related-cover">
            <el-image
              :src="related.cover_image"
              :alt="related.title"
              fit="cover"
              class="cover"
            />
          </div>
          <div class="related-info">
            <h4 class="related-title">{{ related.title }}</h4>
            <div class="related-meta">
              <span class="related-date">{{ formatDate(related.created_at) }}</span>
              <span class="related-views">{{ related.read_count }} 阅读</span>
            </div>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, reactive, onMounted, computed } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { ElMessage } from 'element-plus'
import { 
  Calendar, 
  View, 
  Folder, 
  Share, 
  Star, 
  Like, 
  ArrowLeft, 
  ArrowRight 
} from '@element-plus/icons-vue'
import { articleApi } from '@/utils/api'
import CommentList from '@/components/common/CommentList.vue'

interface Article {
  id: number
  title: string
  content: string
  content_html: string
  summary: string
  cover_image: string
  category: string
  tags: string[]
  read_count: number
  likes: number
  created_at: string
  updated_at: string
}

const route = useRoute()
const router = useRouter()

// 响应式数据
const article = reactive<Article>({
  id: 0,
  title: '',
  content: '',
  content_html: '',
  summary: '',
  cover_image: '',
  category: '',
  tags: [],
  read_count: 0,
  likes: 0,
  created_at: '',
  updated_at: ''
})

const relatedArticles = ref<Article[]>([])
const prevArticle = ref<Article | null>(null)
const nextArticle = ref<Article | null>(null)
const isFavorite = ref(false)
const isLiked = ref(false)

// 计算属性
const articleId = computed(() => {
  return parseInt(route.params.id as string)
})

// 方法
const loadArticle = async () => {
  try {
    const response = await articleApi.getArticle(articleId.value)
    Object.assign(article, response.data)
    
    // 设置页面标题
    document.title = `${article.title} - Prometheus`
    
    // 加载相关文章
    await loadRelatedArticles()
    
    // 加载前后文章
    await loadNavigation()
    
    // 检查收藏和点赞状态
    checkUserActions()
  } catch (error) {
    console.error('加载文章失败:', error)
    ElMessage.error('文章加载失败')
    router.push('/articles')
  }
}

const loadRelatedArticles = async () => {
  try {
    // 简单实现：获取同分类的最新文章
    const response = await articleApi.getArticles({
      category: article.category,
      per_page: 4
    })
    
    relatedArticles.value = response.data.articles
      .filter((a: Article) => a.id !== article.id)
      .slice(0, 3)
  } catch (error) {
    console.error('加载相关文章失败:', error)
  }
}

const loadNavigation = async () => {
  try {
    // 获取前后文章（简单实现）
    const response = await articleApi.getArticles({
      per_page: 10
    })
    
    const articles = response.data.articles
    const currentIndex = articles.findIndex((a: Article) => a.id === article.id)
    
    if (currentIndex > 0) {
      prevArticle.value = articles[currentIndex - 1]
    }
    
    if (currentIndex < articles.length - 1) {
      nextArticle.value = articles[currentIndex + 1]
    }
  } catch (error) {
    console.error('加载导航文章失败:', error)
  }
}

const checkUserActions = () => {
  // 模拟检查用户操作状态
  const favorites = JSON.parse(localStorage.getItem('favorites') || '[]')
  isFavorite.value = favorites.includes(article.id)
  
  const likes = JSON.parse(localStorage.getItem('likes') || '[]')
  isLiked.value = likes.includes(article.id)
}

const formatDate = (dateStr: string) => {
  const date = new Date(dateStr)
  return date.toLocaleDateString('zh-CN', {
    year: 'numeric',
    month: 'long',
    day: 'numeric'
  })
}

const shareArticle = () => {
  if (navigator.share) {
    navigator.share({
      title: article.title,
      text: article.summary,
      url: window.location.href
    })
  } else {
    // 复制链接到剪贴板
    navigator.clipboard.writeText(window.location.href)
    ElMessage.success('链接已复制到剪贴板')
  }
}

const toggleFavorite = () => {
  const favorites = JSON.parse(localStorage.getItem('favorites') || '[]')
  
  if (isFavorite.value) {
    const index = favorites.indexOf(article.id)
    favorites.splice(index, 1)
    ElMessage.success('已取消收藏')
  } else {
    favorites.push(article.id)
    ElMessage.success('收藏成功')
  }
  
  localStorage.setItem('favorites', JSON.stringify(favorites))
  isFavorite.value = !isFavorite.value
}

const toggleLike = () => {
  const likes = JSON.parse(localStorage.getItem('likes') || '[]')
  
  if (isLiked.value) {
    const index = likes.indexOf(article.id)
    likes.splice(index, 1)
    article.likes = Math.max(0, article.likes - 1)
    ElMessage.success('已取消点赞')
  } else {
    likes.push(article.id)
    article.likes += 1
    ElMessage.success('点赞成功')
  }
  
  localStorage.setItem('likes', JSON.stringify(likes))
  isLiked.value = !isLiked.value
}

const goToArticle = (id: number) => {
  router.push(`/articles/${id}`)
}

// 生命周期
onMounted(() => {
  loadArticle()
})

// 监听路由变化
import { watch } from 'vue'
watch(() => route.params.id, (newId) => {
  if (newId) {
    loadArticle()
  }
})
</script>

<style scoped>
.video-background {
  position: fixed;
  top: 0;
  left: 0;
  width: 100%;
  height: 100%;
  z-index: 0;
  pointer-events: none;
  overflow: hidden;
}

.video-background video {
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

.video-background .video-overlay {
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

.article-detail {
  max-width: 900px;
  margin: 0 auto;
  padding: 20px;
  position: relative;
  z-index: 1;
}

.article-header {
  margin-bottom: 40px;
}

.breadcrumb {
  margin-bottom: 15px;
}

.article-title {
  font-size: 2.5rem;
  font-weight: 700;
  color: var(--el-text-color-primary);
  line-height: 1.3;
  margin-bottom: 20px;
}

.article-info {
  display: flex;
  align-items: center;
  gap: 20px;
  margin-bottom: 15px;
  flex-wrap: wrap;
}

.info-item {
  display: flex;
  align-items: center;
  gap: 5px;
  color: var(--el-text-color-secondary);
  font-size: 0.9rem;
}

.article-tags {
  display: flex;
  gap: 8px;
  flex-wrap: wrap;
}

.article-cover {
  margin-top: 20px;
}

.cover-image {
  width: 100%;
  max-height: 400px;
  border-radius: 8px;
  object-fit: cover;
}

.article-content {
  margin-bottom: 40px;
}

.content-wrapper {
  line-height: 1.8;
  font-size: 1.1rem;
  color: var(--el-text-color-primary);
}

.markdown-content {
  font-family: var(--el-font-family);
}

.markdown-content :deep(h1) {
  font-size: 1.8rem;
  margin: 1.5rem 0 1rem;
  border-bottom: 1px solid var(--el-border-color-light);
  padding-bottom: 0.5rem;
}

.markdown-content :deep(h2) {
  font-size: 1.5rem;
  margin: 1.5rem 0 1rem;
}

.markdown-content :deep(h3) {
  font-size: 1.3rem;
  margin: 1.2rem 0 0.8rem;
}

.markdown-content :deep(p) {
  margin: 1rem 0;
}

.markdown-content :deep(code) {
  background: var(--el-bg-color-page);
  padding: 2px 6px;
  border-radius: 3px;
  font-family: 'Courier New', monospace;
}

.markdown-content :deep(pre) {
  background: var(--el-bg-color-page);
  padding: 1rem;
  border-radius: 6px;
  overflow-x: auto;
  margin: 1rem 0;
}

.markdown-content :deep(blockquote) {
  border-left: 4px solid var(--el-color-primary);
  padding-left: 1rem;
  margin: 1rem 0;
  color: var(--el-text-color-secondary);
}

.markdown-content :deep(table) {
  width: 100%;
  border-collapse: collapse;
  margin: 1rem 0;
}

.markdown-content :deep(th),
.markdown-content :deep(td) {
  border: 1px solid var(--el-border-color-light);
  padding: 0.5rem;
  text-align: left;
}

.markdown-content :deep(img) {
  max-width: 100%;
  height: auto;
  border-radius: 6px;
  margin: 1rem 0;
}

.text-content pre {
  white-space: pre-wrap;
  font-family: inherit;
  line-height: 1.6;
}

.article-footer {
  margin-bottom: 40px;
  padding-top: 20px;
  border-top: 1px solid var(--el-border-color-light);
}

.footer-actions {
  display: flex;
  gap: 10px;
  margin-bottom: 30px;
  flex-wrap: wrap;
}

.like-section {
  margin-left: auto;
}

.navigation {
  display: flex;
  justify-content: space-between;
  gap: 20px;
}

.nav-btn {
  max-width: 45%;
  text-align: left;
  white-space: normal;
  height: auto;
  padding: 10px 15px;
}

.next-btn {
  text-align: right;
}

.btn-icon {
  margin-left: 5px;
}

.comments-section {
  margin-bottom: 40px;
}

.related-articles {
  border-top: 1px solid var(--el-border-color-light);
  padding-top: 30px;
}

.section-title {
  font-size: 1.5rem;
  margin-bottom: 20px;
  color: var(--el-text-color-primary);
}

.related-list {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
  gap: 20px;
}

.related-item {
  background: var(--el-bg-color);
  border-radius: 8px;
  overflow: hidden;
  cursor: pointer;
  transition: transform 0.3s, box-shadow 0.3s;
}

.related-item:hover {
  transform: translateY(-2px);
  box-shadow: var(--el-box-shadow-light);
}

.related-cover {
  height: 120px;
}

.cover {
  width: 100%;
  height: 100%;
  object-fit: cover;
}

.related-info {
  padding: 15px;
}

.related-title {
  font-size: 0.95rem;
  font-weight: 600;
  margin-bottom: 8px;
  line-height: 1.4;
  display: -webkit-box;
  -webkit-line-clamp: 2;
  -webkit-box-orient: vertical;
  overflow: hidden;
}

.related-meta {
  display: flex;
  justify-content: space-between;
  font-size: 0.8rem;
  color: var(--el-text-color-secondary);
}

@media (max-width: 768px) {
  .article-detail {
    padding: 15px;
  }
  
  .article-title {
    font-size: 1.8rem;
  }
  
  .article-info {
    gap: 10px;
  }
  
  .navigation {
    flex-direction: column;
  }
  
  .nav-btn {
    max-width: 100%;
  }
  
  .related-list {
    grid-template-columns: 1fr;
  }
}
</style>