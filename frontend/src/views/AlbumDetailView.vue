<template>
  <div class="album-detail">
    <!-- 视频背景 -->
    <div class="video-background">
      <video autoplay muted loop playsinline>
        <source src="/background.mp4" type="video/mp4">
      </video>
      <div class="video-overlay"></div>
    </div>
    
    <!-- 影集头部 -->
    <div class="album-header">
      <div class="album-meta">
        <el-breadcrumb separator="/" class="breadcrumb">
          <el-breadcrumb-item :to="{ path: '/' }">首页</el-breadcrumb-item>
          <el-breadcrumb-item :to="{ path: '/albums' }">影集</el-breadcrumb-item>
          <el-breadcrumb-item>{{ album.title }}</el-breadcrumb-item>
        </el-breadcrumb>
        
        <h1 class="album-title">{{ album.title }}</h1>
        
        <div class="album-info">
          <div class="info-item">
            <el-icon><Calendar /></el-icon>
            <span>{{ formatDate(album.created_at) }}</span>
          </div>
          <div class="info-item">
            <el-icon><Picture /></el-icon>
            <span>{{ album.image_count }} 张图片</span>
          </div>
        </div>
        
        <div v-if="album.description" class="album-description">
          <p>{{ album.description }}</p>
        </div>
      </div>
      
      <div v-if="album.cover_image" class="album-cover">
        <el-image
          :src="album.cover_image"
          :alt="album.title"
          fit="cover"
          class="cover-image"
        />
      </div>
    </div>
    
    <!-- 图片网格 -->
    <div class="album-content">
      <div v-if="album.images && album.images.length > 0" class="image-grid">
        <div
          v-for="(image, index) in album.images"
          :key="image.id"
          class="image-item"
          @click="openPreview(index)"
        >
          <el-image
            :src="image.url"
            :alt="image.title || '图片'"
            fit="cover"
            class="grid-image"
            :preview-src-list="previewImages"
            :initial-index="index"
            hide-on-click-modal
          />
          
          <div v-if="image.title || image.description" class="image-info">
            <div v-if="image.title" class="image-title">{{ image.title }}</div>
            <div v-if="image.description" class="image-desc">{{ image.description }}</div>
          </div>
        </div>
      </div>
      
      <!-- 空状态 -->
      <div v-else class="empty-album">
        <el-empty description="影集为空" />
      </div>
    </div>
    
    <!-- 评论区域 -->
    <div class="comments-section">
      <CommentList :album-id="album.id" />
    </div>
    
    <!-- 相关影集 -->
    <div v-if="relatedAlbums.length > 0" class="related-albums">
      <h3 class="section-title">相关影集</h3>
      <div class="related-list">
        <div
          v-for="related in relatedAlbums"
          :key="related.id"
          class="related-item"
          @click="goToAlbum(related.id)"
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
              <span class="related-count">{{ related.image_count }} 张图片</span>
              <span class="related-date">{{ formatDate(related.created_at) }}</span>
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
import { Calendar, Picture } from '@element-plus/icons-vue'
import { albumApi } from '@/utils/api'
import CommentList from '@/components/common/CommentList.vue'

interface AlbumImage {
  id: number
  filename: string
  title: string
  description: string
  url: string
  width: number
  height: number
  created_at: string
}

interface Album {
  id: number
  title: string
  description: string
  cover_image: string
  image_count: number
  images: AlbumImage[]
  created_at: string
  updated_at: string
}

const route = useRoute()
const router = useRouter()

// 响应式数据
const album = reactive<Album>({
  id: 0,
  title: '',
  description: '',
  cover_image: '',
  image_count: 0,
  images: [],
  created_at: '',
  updated_at: ''
})

const relatedAlbums = ref<Album[]>([])
const previewImages = ref<string[]>([])

// 计算属性
const albumId = computed(() => {
  return parseInt(route.params.id as string)
})

// 方法
const loadAlbum = async () => {
  try {
    const response = await albumApi.getAlbum(albumId.value)
    Object.assign(album, response.data)
    
    // 设置页面标题
    document.title = `${album.title} - Prometheus`
    
    // 设置预览图片列表
    previewImages.value = album.images.map(img => img.url)
    
    // 加载相关影集
    await loadRelatedAlbums()
  } catch (error) {
    console.error('加载影集失败:', error)
    ElMessage.error('影集加载失败')
    router.push('/albums')
  }
}

const loadRelatedAlbums = async () => {
  try {
    const response = await albumApi.getAlbums()
    
    relatedAlbums.value = response.data
      .filter((a: Album) => a.id !== album.id)
      .slice(0, 3)
  } catch (error) {
    console.error('加载相关影集失败:', error)
  }
}

const formatDate = (dateStr: string) => {
  const date = new Date(dateStr)
  return date.toLocaleDateString('zh-CN', {
    year: 'numeric',
    month: 'long',
    day: 'numeric'
  })
}

const openPreview = (index: number) => {
  // Element Plus 的图片预览组件会自动处理
  console.log('打开图片预览:', index)
}

const goToAlbum = (id: number) => {
  router.push(`/albums/${id}`)
}

// 生命周期
onMounted(() => {
  loadAlbum()
})

// 监听路由变化
import { watch } from 'vue'
watch(() => route.params.id, (newId) => {
  if (newId) {
    loadAlbum()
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

.album-detail {
  max-width: 1200px;
  margin: 0 auto;
  padding: 20px;
  position: relative;
  z-index: 1;
}

.album-header {
  margin-bottom: 40px;
}

.breadcrumb {
  margin-bottom: 15px;
}

.album-title {
  font-size: 2.2rem;
  font-weight: 700;
  color: var(--el-text-color-primary);
  line-height: 1.3;
  margin-bottom: 15px;
}

.album-info {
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

.album-description {
  color: var(--el-text-color-primary);
  line-height: 1.6;
  font-size: 1rem;
  max-width: 800px;
}

.album-cover {
  margin-top: 20px;
}

.cover-image {
  width: 100%;
  max-height: 400px;
  border-radius: 8px;
  object-fit: cover;
}

.album-content {
  margin-bottom: 40px;
}

.image-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(280px, 1fr));
  gap: 20px;
}

.image-item {
  background: var(--el-bg-color);
  border-radius: 8px;
  overflow: hidden;
  cursor: pointer;
  transition: transform 0.3s, box-shadow 0.3s;
}

.image-item:hover {
  transform: translateY(-2px);
  box-shadow: var(--el-box-shadow-light);
}

.grid-image {
  width: 100%;
  height: 200px;
  object-fit: cover;
}

.image-info {
  padding: 15px;
}

.image-title {
  font-weight: 600;
  color: var(--el-text-color-primary);
  margin-bottom: 5px;
  font-size: 0.95rem;
}

.image-desc {
  color: var(--el-text-color-secondary);
  font-size: 0.85rem;
  line-height: 1.4;
  display: -webkit-box;
  -webkit-line-clamp: 2;
  -webkit-box-orient: vertical;
  overflow: hidden;
}

.empty-album {
  text-align: center;
  padding: 60px 0;
}

.comments-section {
  margin-bottom: 40px;
}

.related-albums {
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
  grid-template-columns: repeat(auto-fit, minmax(280px, 1fr));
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
  height: 160px;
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

/* 图片预览样式 */
:deep(.el-image-viewer__wrapper) {
  z-index: 9999;
}

:deep(.el-image-viewer__mask) {
  background: rgba(0, 0, 0, 0.8);
}

:deep(.el-image-viewer__btn) {
  color: #fff;
}

:deep(.el-image-viewer__actions) {
  background: rgba(0, 0, 0, 0.3);
  border-radius: 20px;
}

@media (max-width: 768px) {
  .album-detail {
    padding: 15px;
  }
  
  .album-title {
    font-size: 1.8rem;
  }
  
  .album-info {
    gap: 10px;
  }
  
  .image-grid {
    grid-template-columns: repeat(auto-fill, minmax(150px, 1fr));
    gap: 10px;
  }
  
  .grid-image {
    height: 150px;
  }
  
  .related-list {
    grid-template-columns: 1fr;
  }
}

@media (max-width: 480px) {
  .image-grid {
    grid-template-columns: 1fr;
  }
  
  .grid-image {
    height: 200px;
  }
}
</style>