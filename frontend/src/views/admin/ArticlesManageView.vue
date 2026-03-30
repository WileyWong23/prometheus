<template>
  <div class="articles-manage-view">
    <div class="manage-header">
      <div class="header-left">
        <h2 class="page-title">📝 文章管理</h2>
        <p class="page-description">管理你的技术文章</p>
      </div>
      <div class="header-actions">
        <el-button type="primary" icon="Plus" @click="$router.push('/admin/articles/create')">
          写文章
        </el-button>
      </div>
    </div>

    <!-- 搜索和筛选 -->
    <div class="filters-section">
      <el-input
        v-model="searchKeyword"
        placeholder="搜索文章标题..."
        prefix-icon="Search"
        style="width: 300px; margin-right: 15px;"
      />
      <el-select v-model="filterCategory" placeholder="分类筛选" style="width: 150px; margin-right: 15px;">
        <el-option label="全部分类" value="" />
        <el-option label="前端开发" value="前端开发" />
        <el-option label="后端开发" value="后端开发" />
        <el-option label="TypeScript" value="TypeScript" />
        <el-option label="数据库" value="数据库" />
        <el-option label="DevOps" value="DevOps" />
      </el-select>
      <el-select v-model="filterStatus" placeholder="状态筛选" style="width: 120px;">
        <el-option label="全部" value="" />
        <el-option label="已发布" value="published" />
        <el-option label="草稿" value="draft" />
      </el-select>
    </div>

    <!-- 文章表格 -->
    <div class="table-section">
      <el-table :data="filteredArticles" style="width: 100%" v-loading="loading">
        <el-table-column prop="title" label="标题" min-width="250" show-overflow-tooltip />
        <el-table-column prop="category" label="分类" width="120">
          <template #default="{ row }">
            <el-tag :type="getCategoryTagType(row.category)">{{ row.category }}</el-tag>
          </template>
        </el-table-column>
        <el-table-column prop="status" label="状态" width="100">
          <template #default="{ row }">
            <el-tag :type="row.status === 'published' ? 'success' : 'info'">
              {{ row.status === 'published' ? '已发布' : '草稿' }}
            </el-tag>
          </template>
        </el-table-column>
        <el-table-column prop="readCount" label="阅读数" width="100" sortable />
        <el-table-column prop="commentCount" label="评论数" width="100" sortable />
        <el-table-column prop="createdAt" label="创建时间" width="180" sortable />
        <el-table-column label="操作" width="220" fixed="right">
          <template #default="{ row }">
            <el-button size="small" @click="editArticle(row)">编辑</el-button>
            <el-button size="small" type="primary" @click="viewArticle(row)">查看</el-button>
            <el-button 
              size="small" 
              :type="row.status === 'published' ? 'warning' : 'success'"
              @click="toggleArticleStatus(row)"
            >
              {{ row.status === 'published' ? '下架' : '发布' }}
            </el-button>
            <el-button size="small" type="danger" @click="deleteArticle(row)">删除</el-button>
          </template>
        </el-table-column>
      </el-table>
    </div>

    <!-- 分页 -->
    <div class="pagination-section">
      <el-pagination
        v-model:current-page="currentPage"
        v-model:page-size="pageSize"
        :total="totalArticles"
        :page-sizes="[10, 20, 50]"
        layout="total, sizes, prev, pager, next"
        background
      />
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, computed, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import { ElMessage, ElMessageBox } from 'element-plus'

interface Article {
  id: string
  title: string
  summary: string
  content: string
  category: string
  status: 'published' | 'draft'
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

const loading = ref(false)
const articles = ref<Article[]>([])
const searchKeyword = ref('')
const filterCategory = ref('')
const filterStatus = ref('')
const currentPage = ref(1)
const pageSize = ref(10)
const totalArticles = ref(0)

// 模拟数据
const mockArticles: Article[] = [
  {
    id: '1',
    title: 'Vue 3 组合式 API 最佳实践',
    summary: '深入探讨 Vue 3 组合式 API 的使用技巧和最佳实践',
    content: '文章内容...',
    category: '前端开发',
    status: 'published',
    readCount: 156,
    commentCount: 12,
    createdAt: '2024-01-20 14:30:00',
    updatedAt: '2024-01-20 14:30:00',
    author: {
      id: '1',
      name: '太空探索者',
      avatar: '/api/placeholder/40/40'
    }
  },
  {
    id: '2',
    title: 'Python Flask 构建 RESTful API',
    summary: '使用 Flask 框架快速构建高性能的 RESTful API',
    content: '文章内容...',
    category: '后端开发',
    status: 'published',
    readCount: 89,
    commentCount: 8,
    createdAt: '2024-01-18 10:15:00',
    updatedAt: '2024-01-18 10:15:00',
    author: {
      id: '1',
      name: '太空探索者',
      avatar: '/api/placeholder/40/40'
    }
  },
  {
    id: '3',
    title: 'TypeScript 类型系统深度解析',
    summary: '全面解析 TypeScript 类型系统的高级特性',
    content: '文章内容...',
    category: 'TypeScript',
    status: 'draft',
    readCount: 0,
    commentCount: 0,
    createdAt: '2024-01-15 16:45:00',
    updatedAt: '2024-01-15 16:45:00',
    author: {
      id: '1',
      name: '太空探索者',
      avatar: '/api/placeholder/40/40'
    }
  }
]

const filteredArticles = computed(() => {
  let filtered = articles.value
  
  if (searchKeyword.value) {
    filtered = filtered.filter(article => 
      article.title.toLowerCase().includes(searchKeyword.value.toLowerCase())
    )
  }
  
  if (filterCategory.value) {
    filtered = filtered.filter(article => article.category === filterCategory.value)
  }
  
  if (filterStatus.value) {
    filtered = filtered.filter(article => article.status === filterStatus.value)
  }
  
  totalArticles.value = filtered.length
  const start = (currentPage.value - 1) * pageSize.value
  const end = start + pageSize.value
  return filtered.slice(start, end)
})

const getCategoryTagType = (category: string) => {
  const types: Record<string, string> = {
    '前端开发': 'primary',
    '后端开发': 'success',
    'TypeScript': 'info',
    '数据库': 'warning',
    'DevOps': 'danger'
  }
  return types[category] || 'info'
}

const loadArticles = async () => {
  loading.value = true
  try {
    await new Promise(resolve => setTimeout(resolve, 1000))
    articles.value = mockArticles
    totalArticles.value = mockArticles.length
  } catch (error) {
    ElMessage.error('加载文章失败')
  } finally {
    loading.value = false
  }
}

const editArticle = (article: Article) => {
  router.push(`/admin/articles/edit/${article.id}`)
}

const viewArticle = (article: Article) => {
  router.push(`/articles/${article.id}`)
}

const toggleArticleStatus = async (article: Article) => {
  try {
    const newStatus = article.status === 'published' ? 'draft' : 'published'
    const action = newStatus === 'published' ? '发布' : '下架'
    
    await ElMessageBox.confirm(
      `确定要${action}文章 "${article.title}" 吗？`,
      `确认${action}`,
      { type: 'warning' }
    )
    
    // 模拟状态切换
    await new Promise(resolve => setTimeout(resolve, 500))
    const index = articles.value.findIndex(a => a.id === article.id)
    if (index !== -1) {
      articles.value[index].status = newStatus
      articles.value[index].updatedAt = new Date().toISOString()
    }
    
    ElMessage.success(`文章${action}成功`)
  } catch {
    // 用户取消操作
  }
}

const deleteArticle = async (article: Article) => {
  try {
    await ElMessageBox.confirm(
      `确定要删除文章 "${article.title}" 吗？此操作不可恢复。`,
      '确认删除',
      { type: 'warning' }
    )
    
    // 模拟删除操作
    await new Promise(resolve => setTimeout(resolve, 500))
    articles.value = articles.value.filter(a => a.id !== article.id)
    ElMessage.success('文章删除成功')
  } catch {
    // 用户取消删除
  }
}

onMounted(() => {
  loadArticles()
})
</script>

<style scoped lang="scss">
.articles-manage-view {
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

:deep(.el-tag) {
  border: none;
  font-weight: 500;
}
</style>