<template>
  <div class="albums-view">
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
        <h1 class="page-title">📸 我的影集</h1>
        <p class="page-description">记录生活中的美好瞬间</p>
      </div>
      
      <!-- 影集网格 -->
      <div class="albums-grid">
        <div 
          v-for="album in albums" 
          :key="album.id" 
          class="album-card"
          @click="viewAlbum(album.id)"
        >
          <div class="album-cover">
            <img :src="album.coverImage || '/placeholder-image.jpg'" :alt="album.title" />
            <div class="album-overlay">
              <div class="album-stats">
                <span class="photo-count">{{ album.photoCount }} 张照片</span>
              </div>
            </div>
          </div>
          <div class="album-info">
            <h3 class="album-title">{{ album.title }}</h3>
            <p class="album-description">{{ album.description }}</p>
            <div class="album-meta">
              <span class="album-date">{{ formatDate(album.createdAt) }}</span>
            </div>
          </div>
        </div>
      </div>
      
      <!-- 空状态 -->
      <div v-if="albums.length === 0" class="empty-state">
        <div class="empty-icon">📷</div>
        <h3>还没有影集</h3>
        <p>创建你的第一个影集，开始记录美好时光</p>
        <button class="create-button" @click="createAlbum">创建影集</button>
      </div>
    </div>
    
    <!-- 创建影集模态框 -->
    <el-dialog 
      v-model="showCreateDialog" 
      title="创建新影集" 
      width="500px"
      :close-on-click-modal="false"
    >
      <el-form :model="newAlbum" label-width="80px">
        <el-form-item label="标题" required>
          <el-input v-model="newAlbum.title" placeholder="请输入影集标题" />
        </el-form-item>
        <el-form-item label="描述">
          <el-input 
            v-model="newAlbum.description" 
            type="textarea" 
            :rows="3" 
            placeholder="请输入影集描述" 
          />
        </el-form-item>
        <el-form-item label="封面">
          <el-upload
            action="#"
            :auto-upload="false"
            :show-file-list="false"
            :on-change="handleCoverChange"
          >
            <el-button type="primary">选择封面图片</el-button>
          </el-upload>
        </el-form-item>
      </el-form>
      
      <template #footer>
        <el-button @click="showCreateDialog = false">取消</el-button>
        <el-button type="primary" @click="submitAlbum" :loading="creating">
          创建
        </el-button>
      </template>
    </el-dialog>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import { ElMessage } from 'element-plus'

interface Album {
  id: string
  title: string
  description: string
  coverImage?: string
  photoCount: number
  createdAt: string
  updatedAt: string
}

const router = useRouter()

const albums = ref<Album[]>([])
const showCreateDialog = ref(false)
const creating = ref(false)

const newAlbum = ref({
  title: '',
  description: '',
  coverImage: null as File | null
})

// 模拟数据
const mockAlbums: Album[] = [
  {
    id: '1',
    title: '太空探索',
    description: '记录宇宙的壮丽景象',
    coverImage: '/api/placeholder/400/300',
    photoCount: 24,
    createdAt: '2024-01-15',
    updatedAt: '2024-01-20'
  },
  {
    id: '2',
    title: '城市风光',
    description: '现代都市的日与夜',
    coverImage: '/api/placeholder/400/300',
    photoCount: 18,
    createdAt: '2024-01-10',
    updatedAt: '2024-01-18'
  },
  {
    id: '3',
    title: '自然景观',
    description: '大自然的鬼斧神工',
    coverImage: '/api/placeholder/400/300',
    photoCount: 32,
    createdAt: '2024-01-05',
    updatedAt: '2024-01-12'
  }
]

const loadAlbums = async () => {
  try {
    // 模拟API调用
    await new Promise(resolve => setTimeout(resolve, 1000))
    albums.value = mockAlbums
  } catch (error) {
    ElMessage.error('加载影集失败')
  }
}

const viewAlbum = (albumId: string) => {
  router.push(`/albums/${albumId}`)
}

const createAlbum = () => {
  showCreateDialog.value = true
}

const handleCoverChange = (file: any) => {
  newAlbum.value.coverImage = file.raw
}

const submitAlbum = async () => {
  if (!newAlbum.value.title.trim()) {
    ElMessage.warning('请输入影集标题')
    return
  }

  creating.value = true
  
  try {
    // 模拟API调用
    await new Promise(resolve => setTimeout(resolve, 1500))
    
    const newAlbumData: Album = {
      id: Date.now().toString(),
      title: newAlbum.value.title,
      description: newAlbum.value.description,
      photoCount: 0,
      createdAt: new Date().toISOString(),
      updatedAt: new Date().toISOString()
    }
    
    albums.value.unshift(newAlbumData)
    
    ElMessage.success('影集创建成功')
    showCreateDialog.value = false
    resetForm()
  } catch (error) {
    ElMessage.error('创建影集失败')
  } finally {
    creating.value = false
  }
}

const resetForm = () => {
  newAlbum.value = {
    title: '',
    description: '',
    coverImage: null
  }
}

const formatDate = (dateString: string) => {
  return new Date(dateString).toLocaleDateString('zh-CN')
}

onMounted(() => {
  loadAlbums()
})
</script>

<style scoped lang="scss">
.albums-view {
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
  max-width: 1200px;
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

.albums-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(300px, 1fr));
  gap: 30px;
  margin-bottom: 40px;
}

.album-card {
  background: rgba(255, 255, 255, 0.1);
  backdrop-filter: blur(10px);
  border-radius: 15px;
  overflow: hidden;
  border: 1px solid rgba(255, 255, 255, 0.2);
  transition: all 0.3s ease;
  cursor: pointer;
  
  &:hover {
    transform: translateY(-5px);
    box-shadow: 0 10px 30px rgba(0, 0, 0, 0.3);
    border-color: rgba(99, 102, 241, 0.5);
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
  
  &:hover img {
    transform: scale(1.05);
  }
}

.album-overlay {
  position: absolute;
  bottom: 0;
  left: 0;
  right: 0;
  background: linear-gradient(transparent, rgba(0, 0, 0, 0.8));
  padding: 20px;
  
  .album-stats {
    color: #fff;
    font-size: 0.9rem;
  }
}

.album-info {
  padding: 20px;
  
  .album-title {
    color: #fff;
    font-size: 1.3rem;
    margin-bottom: 10px;
    font-weight: 600;
  }
  
  .album-description {
    color: rgba(255, 255, 255, 0.7);
    font-size: 0.95rem;
    margin-bottom: 15px;
    line-height: 1.4;
  }
  
  .album-meta {
    display: flex;
    justify-content: space-between;
    align-items: center;
    
    .album-date {
      color: rgba(255, 255, 255, 0.5);
      font-size: 0.85rem;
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

@media (max-width: 768px) {
  .container {
    padding: 20px 15px;
  }
  
  .page-header .page-title {
    font-size: 2rem;
  }
  
  .albums-grid {
    grid-template-columns: 1fr;
    gap: 20px;
  }
}
</style>