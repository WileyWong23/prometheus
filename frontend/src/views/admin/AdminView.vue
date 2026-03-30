<template>
  <div class="admin-view">
    <!-- 侧边栏 -->
    <div class="sidebar">
      <div class="sidebar-header">
        <h2 class="logo">🚀 Prometheus</h2>
        <p class="subtitle">管理后台</p>
      </div>
      
      <nav class="sidebar-nav">
        <router-link 
          v-for="item in menuItems" 
          :key="item.path" 
          :to="item.path"
          class="nav-item"
          active-class="active"
        >
          <span class="nav-icon">{{ item.icon }}</span>
          <span class="nav-text">{{ item.text }}</span>
        </router-link>
      </nav>
      
      <div class="sidebar-footer">
        <div class="user-info">
          <img :src="userStore.user?.avatar || '/api/placeholder/40/40'" class="user-avatar" />
          <div class="user-details">
            <span class="username">{{ userStore.user?.username }}</span>
            <span class="user-role">{{ userStore.user?.role === 'admin' ? '管理员' : '用户' }}</span>
          </div>
        </div>
        <button class="logout-btn" @click="handleLogout">
          <span>退出登录</span>
        </button>
      </div>
    </div>
    
    <!-- 主内容区 -->
    <div class="main-content">
      <div class="content-header">
        <h1 class="page-title">{{ currentPageTitle }}</h1>
        <div class="header-actions">
          <el-button type="primary" icon="Plus">新建</el-button>
        </div>
      </div>
      
      <div class="content-body">
        <router-view />
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, computed, onMounted } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { useUserStore } from '@/stores/user'
import { ElMessage } from 'element-plus'

const route = useRoute()
const router = useRouter()
const userStore = useUserStore()

const menuItems = ref([
  { path: '/admin', icon: '📊', text: '仪表板' },
  { path: '/admin/albums', icon: '📸', text: '影集管理' },
  { path: '/admin/articles', icon: '📝', text: '文章管理' },
  { path: '/admin/users', icon: '👥', text: '用户管理' },
  { path: '/admin/settings', icon: '⚙️', text: '系统设置' }
])

const currentPageTitle = computed(() => {
  const currentItem = menuItems.value.find(item => 
    route.path === item.path || route.path.startsWith(item.path + '/')
  )
  return currentItem ? currentItem.text : '管理后台'
})

const handleLogout = () => {
  userStore.logout()
  router.push('/login')
  ElMessage.success('已退出管理后台')
}

onMounted(() => {
  // 检查用户权限
  if (!userStore.isAdmin) {
    ElMessage.warning('无权限访问管理后台')
    router.push('/')
  }
})
</script>

<style scoped lang="scss">
.admin-view {
  display: flex;
  min-height: 100vh;
  background: #0f172a;
}

.sidebar {
  width: 250px;
  background: rgba(255, 255, 255, 0.05);
  backdrop-filter: blur(10px);
  border-right: 1px solid rgba(255, 255, 255, 0.1);
  display: flex;
  flex-direction: column;
}

.sidebar-header {
  padding: 30px 20px;
  border-bottom: 1px solid rgba(255, 255, 255, 0.1);
  
  .logo {
    color: #fff;
    font-size: 1.5rem;
    margin-bottom: 5px;
    font-weight: 600;
  }
  
  .subtitle {
    color: rgba(255, 255, 255, 0.6);
    font-size: 0.9rem;
  }
}

.sidebar-nav {
  flex: 1;
  padding: 20px 0;
  
  .nav-item {
    display: flex;
    align-items: center;
    padding: 12px 20px;
    color: rgba(255, 255, 255, 0.7);
    text-decoration: none;
    transition: all 0.3s ease;
    border-left: 3px solid transparent;
    
    &:hover {
      background: rgba(255, 255, 255, 0.05);
      color: #fff;
    }
    
    &.active {
      background: rgba(99, 102, 241, 0.1);
      color: #6366f1;
      border-left-color: #6366f1;
    }
    
    .nav-icon {
      font-size: 1.2rem;
      margin-right: 12px;
      width: 20px;
      text-align: center;
    }
    
    .nav-text {
      font-weight: 500;
    }
  }
}

.sidebar-footer {
  padding: 20px;
  border-top: 1px solid rgba(255, 255, 255, 0.1);
  
  .user-info {
    display: flex;
    align-items: center;
    margin-bottom: 15px;
    
    .user-avatar {
      width: 40px;
      height: 40px;
      border-radius: 50%;
      margin-right: 12px;
    }
    
    .user-details {
      .username {
        display: block;
        color: #fff;
        font-weight: 500;
        margin-bottom: 2px;
      }
      
      .user-role {
        color: rgba(255, 255, 255, 0.6);
        font-size: 0.8rem;
      }
    }
  }
  
  .logout-btn {
    width: 100%;
    background: rgba(239, 68, 68, 0.1);
    color: #ef4444;
    border: 1px solid rgba(239, 68, 68, 0.3);
    padding: 8px 16px;
    border-radius: 6px;
    cursor: pointer;
    transition: all 0.3s ease;
    
    &:hover {
      background: rgba(239, 68, 68, 0.2);
    }
  }
}

.main-content {
  flex: 1;
  display: flex;
  flex-direction: column;
  background: #0f172a;
}

.content-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 30px;
  border-bottom: 1px solid rgba(255, 255, 255, 0.1);
  
  .page-title {
    color: #fff;
    font-size: 1.8rem;
    font-weight: 600;
    margin: 0;
  }
}

.content-body {
  flex: 1;
  padding: 30px;
  overflow-y: auto;
}

@media (max-width: 768px) {
  .sidebar {
    width: 70px;
    
    .sidebar-header .logo {
      font-size: 1.2rem;
    }
    
    .nav-text, .subtitle, .user-details, .logout-btn span {
      display: none;
    }
    
    .nav-icon {
      margin-right: 0;
      font-size: 1.4rem;
    }
  }
  
  .content-header {
    padding: 20px;
    
    .page-title {
      font-size: 1.4rem;
    }
  }
  
  .content-body {
    padding: 20px;
  }
}
</style>