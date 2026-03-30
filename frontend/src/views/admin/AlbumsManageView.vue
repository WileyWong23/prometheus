<template>
  <div class="albums-manage-view">
    <div class="manage-header">
      <div class="header-left">
        <h2 class="page-title">📸 影集管理</h2>
        <p class="page-description">管理你的照片影集</p>
      </div>
      <div class="header-actions">
        <el-button type="primary" icon="Plus" @click="showCreateDialog = true">
          新建影集
        </el-button>
      </div>
    </div>

    <!-- 搜索和筛选 -->
    <div class="filters-section">
      <el-input
        v-model="searchKeyword"
        placeholder="搜索影集名称..."
        prefix-icon="Search"
        style="width: 300px; margin-right: 15px;"
      />
      <el-select v-model="filterStatus" placeholder="状态筛选" style="width: 120px;">
        <el-option label="全部" value="" />
        <el-option label="公开" value="public" />
        <el-option label="私密" value="private" />
      </el-select>
    </div>

    <!-- 影集表格 -->
    <div class="table-section">
      <el-table :data="filteredAlbums" style="width: 100%" v-loading="loading">
        <el-table-column prop="coverImage" label="封面" width="80">
          <template #default="{ row }">
            <img :src="row.coverImage || '/api/placeholder/60/60'" class="album-cover" />
          </template>
        </el-table-column>
        <el-table-column prop="title" label="标题" min-width="200" />
        <el-table-column prop="photoCount" label="照片数" width="100" />
        <el-table-column prop="status" label="状态" width="100">
          <template #default="{ row }">
            <el-tag :type="row.status === 'public' ? 'success' : 'info'">
              {{ row.status === 'public' ? '公开' : '私密' }}
            </el-tag>
          </template>
        </el-table-column>
        <el-table-column prop="createdAt" label="创建时间" width="180" />
        <el-table-column label="操作" width="200" fixed="right">
          <template #default="{ row }">
            <el-button size="small" @click="editAlbum(row)">编辑</el-button>
            <el-button size="small" type="primary" @click="viewAlbum(row)">查看</el-button>
            <el-button size="small" type="danger" @click="deleteAlbum(row)">删除</el-button>
          </template>
        </el-table-column>
      </el-table>
    </div>

    <!-- 分页 -->
    <div class="pagination-section">
      <el-pagination
        v-model:current-page="currentPage"
        v-model:page-size="pageSize"
        :total="totalAlbums"
        :page-sizes="[10, 20, 50]"
        layout="total, sizes, prev, pager, next"
        background
      />
    </div>

    <!-- 创建/编辑影集对话框 -->
    <el-dialog 
      v-model="showCreateDialog" 
      :title="editingAlbum ? '编辑影集' : '创建影集'" 
      width="600px"
    >
      <el-form :model="albumForm" label-width="80px">
        <el-form-item label="标题" required>
          <el-input v-model="albumForm.title" placeholder="请输入影集标题" />
        </el-form-item>
        <el-form-item label="描述">
          <el-input 
            v-model="albumForm.description" 
            type="textarea" 
            :rows="3" 
            placeholder="请输入影集描述" 
          />
        </el-form-item>
        <el-form-item label="状态">
          <el-radio-group v-model="albumForm.status">
            <el-radio label="public">公开</el-radio>
            <el-radio label="private">私密</el-radio>
          </el-radio-group>
        </el-form-item>
        <el-form-item label="封面">
          <el-upload
            action="#"
            :auto-upload="false"
            :show-file-list="false"
            :on-change="handleCoverChange"
          >
            <el-button type="primary">选择封面图片</el-button>
            <template #tip>
              <div class="el-upload__tip">支持 jpg、png 格式，大小不超过 2MB</div>
            </template>
          </el-upload>
        </el-form-item>
      </el-form>
      
      <template #footer>
        <el-button @click="showCreateDialog = false">取消</el-button>
        <el-button type="primary" @click="submitAlbum" :loading="submitting">
          {{ editingAlbum ? '更新' : '创建' }}
        </el-button>
      </template>
    </el-dialog>
  </div>
</template>

<script setup lang="ts">
import { ref, computed, onMounted } from 'vue'
import { ElMessage, ElMessageBox } from 'element-plus'

interface Album {
  id: string
  title: string
  description: string
  coverImage?: string
  photoCount: number
  status: 'public' | 'private'
  createdAt: string
  updatedAt: string
}

const loading = ref(false)
const albums = ref<Album[]>([])
const searchKeyword = ref('')
const filterStatus = ref('')
const currentPage = ref(1)
const pageSize = ref(10)
const totalAlbums = ref(0)

const showCreateDialog = ref(false)
const editingAlbum = ref<Album | null>(null)
const submitting = ref(false)

const albumForm = ref({
  title: '',
  description: '',
  status: 'public' as 'public' | 'private',
  coverImage: null as File | null
})

// 模拟数据
const mockAlbums: Album[] = [
  {
    id: '1',
    title: '太空探索',
    description: '记录宇宙的壮丽景象',
    coverImage: '/api/placeholder/60/60',
    photoCount: 24,
    status: 'public',
    createdAt: '2024-01-15 10:30:00',
    updatedAt: '2024-01-20 14:25:00'
  },
  {
    id: '2',
    title: '城市风光',
    description: '现代都市的日与夜',
    coverImage: '/api/placeholder/60/60',
    photoCount: 18,
    status: 'public',
    createdAt: '2024-01-10 09:15:00',
    updatedAt: '2024-01-18 16:40:00'
  },
  {
    id: '3',
    title: '个人收藏',
    description: '私密照片集',
    coverImage: '/api/placeholder/60/60',
    photoCount: 8,
    status: 'private',
    createdAt: '2024-01-05 11:20:00',
    updatedAt: '2024-01-12 13:10:00'
  }
]

const filteredAlbums = computed(() => {
  let filtered = albums.value
  
  if (searchKeyword.value) {
    filtered = filtered.filter(album => 
      album.title.toLowerCase().includes(searchKeyword.value.toLowerCase())
    )
  }
  
  if (filterStatus.value) {
    filtered = filtered.filter(album => album.status === filterStatus.value)
  }
  
  totalAlbums.value = filtered.length
  const start = (currentPage.value - 1) * pageSize.value
  const end = start + pageSize.value
  return filtered.slice(start, end)
})

const loadAlbums = async () => {
  loading.value = true
  try {
    await new Promise(resolve => setTimeout(resolve, 1000))
    albums.value = mockAlbums
    totalAlbums.value = mockAlbums.length
  } catch (error) {
    ElMessage.error('加载影集失败')
  } finally {
    loading.value = false
  }
}

const editAlbum = (album: Album) => {
  editingAlbum.value = album
  albumForm.value = {
    title: album.title,
    description: album.description,
    status: album.status,
    coverImage: null
  }
  showCreateDialog.value = true
}

const viewAlbum = (album: Album) => {
  // 跳转到影集详情页
  console.log('查看影集:', album.id)
}

const deleteAlbum = async (album: Album) => {
  try {
    await ElMessageBox.confirm(
      `确定要删除影集 "${album.title}" 吗？此操作不可恢复。`,
      '确认删除',
      { type: 'warning' }
    )
    
    // 模拟删除操作
    await new Promise(resolve => setTimeout(resolve, 500))
    albums.value = albums.value.filter(a => a.id !== album.id)
    ElMessage.success('影集删除成功')
  } catch {
    // 用户取消删除
  }
}

const handleCoverChange = (file: any) => {
  albumForm.value.coverImage = file.raw
}

const submitAlbum = async () => {
  if (!albumForm.value.title.trim()) {
    ElMessage.warning('请输入影集标题')
    return
  }

  submitting.value = true
  
  try {
    await new Promise(resolve => setTimeout(resolve, 1000))
    
    if (editingAlbum.value) {
      // 更新影集
      const index = albums.value.findIndex(a => a.id === editingAlbum.value!.id)
      if (index !== -1) {
        albums.value[index] = {
          ...albums.value[index],
          ...albumForm.value,
          updatedAt: new Date().toISOString()
        }
      }
      ElMessage.success('影集更新成功')
    } else {
      // 创建新影集
      const newAlbum: Album = {
        id: Date.now().toString(),
        title: albumForm.value.title,
        description: albumForm.value.description,
        photoCount: 0,
        status: albumForm.value.status,
        createdAt: new Date().toISOString(),
        updatedAt: new Date().toISOString()
      }
      albums.value.unshift(newAlbum)
      ElMessage.success('影集创建成功')
    }
    
    showCreateDialog.value = false
    resetForm()
  } catch (error) {
    ElMessage.error('操作失败')
  } finally {
    submitting.value = false
  }
}

const resetForm = () => {
  albumForm.value = {
    title: '',
    description: '',
    status: 'public',
    coverImage: null
  }
  editingAlbum.value = null
}

onMounted(() => {
  loadAlbums()
})
</script>

<style scoped lang="scss">
.albums-manage-view {
  padding: 0;
}

.manage-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 30px;
  
  .page-title {
    color: #fff;
    font-size: 1.8rem;
    margin: 0 0 5px 0;
  }
  
  .page-description {
    color: rgba(255, 255, 255, 0.6);
    margin: 0;
  }
}

.filters-section {
  margin-bottom: 20px;
  display: flex;
  align-items: center;
}

.table-section {
  margin-bottom: 20px;
  
  .album-cover {
    width: 60px;
    height: 60px;
    object-fit: cover;
    border-radius: 6px;
  }
}

.pagination-section {
  display: flex;
  justify-content: flex-end;
}

:deep(.el-table) {
  background: transparent;
  
  .el-table__header {
    th {
      background: rgba(255, 255, 255, 0.05);
      color: rgba(255, 255, 255, 0.9);
      border-bottom: 1px solid rgba(255, 255, 255, 0.1);
    }
  }
  
  .el-table__body {
    tr {
      background: transparent;
      
      &:hover > td {
        background: rgba(255, 255, 255, 0.03) !important;
      }
      
      td {
        border-bottom: 1px solid rgba(255, 255, 255, 0.05);
        color: rgba(255, 255, 255, 0.8);
      }
    }
  }
}

:deep(.el-dialog) {
  .el-dialog__header {
    border-bottom: 1px solid rgba(255, 255, 255, 0.1);
    
    .el-dialog__title {
      color: #fff;
    }
  }
  
  .el-dialog__body {
    background: #1e293b;
    
    .el-form-item__label {
      color: rgba(255, 255, 255, 0.8);
    }
  }
  
  .el-dialog__footer {
    border-top: 1px solid rgba(255, 255, 255, 0.1);
    background: #1e293b;
  }
}
</style>