<template>
  <div id="app" class="space-theme">
    <!-- 视频背景 -->
    <div class="video-background">
      <video autoplay muted loop playsinline>
        <source src="/background.mp4" type="video/mp4">
      </video>
      <div class="video-overlay"></div>
    </div>
    
    <!-- 主内容区域 -->
    <div class="main-content">
      <!-- 导航栏 -->
      <nav class="space-nav">
        <div class="nav-container">
          <div class="logo">
            <h1 class="logo-text">🌌 Prometheus</h1>
          </div>
          <ul class="nav-menu">
            <li><router-link to="/" class="nav-link">首页</router-link></li>
            <li><router-link to="/albums" class="nav-link">影集</router-link></li>
            <li><router-link to="/articles" class="nav-link">文章</router-link></li>
            <li><router-link to="/about" class="nav-link">关于我</router-link></li>
            <li><router-link to="/contact" class="nav-link">联系</router-link></li>
          </ul>
          <div class="nav-actions">
            <el-button type="primary" @click="toggleTheme" class="theme-toggle">
              {{ isDark ? '🌙' : '☀️' }}
            </el-button>
            <el-button v-if="!isAdmin" type="text" @click="showLogin = true" class="admin-login">
              管理员登录
            </el-button>
          </div>
        </div>
      </nav>
      
      <!-- 路由内容 -->
      <main class="router-view-container">
        <router-view />
      </main>
      
      <!-- 页脚 -->
      <footer class="space-footer">
        <div class="footer-content">
          <p>&copy; 2025 Prometheus. 探索无限宇宙，记录精彩瞬间</p>
        </div>
      </footer>
    </div>
    
    <!-- 登录弹窗 -->
    <el-dialog v-model="showLogin" title="管理员登录" width="400px">
      <el-form :model="loginForm" label-width="80px">
        <el-form-item label="用户名">
          <el-input v-model="loginForm.username" placeholder="请输入用户名" />
        </el-form-item>
        <el-form-item label="密码">
          <el-input v-model="loginForm.password" type="password" placeholder="请输入密码" />
        </el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="showLogin = false">取消</el-button>
        <el-button type="primary" @click="handleLogin">登录</el-button>
      </template>
    </el-dialog>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import { ElMessage } from 'element-plus'
import { useThemeStore } from '@/stores/theme'
import { useUserStore } from '@/stores/user'

const router = useRouter()
const themeStore = useThemeStore()
const userStore = useUserStore()

const showLogin = ref(false)
const loginForm = ref({
  username: '',
  password: ''
})

const { isDark } = themeStore
const { isAdmin } = userStore

// 主题切换
const toggleTheme = () => {
  themeStore.toggleTheme()
}

// 登录处理
const handleLogin = async () => {
  if (loginForm.value.username && loginForm.value.password) {
    try {
      await userStore.login(loginForm.value.username, loginForm.value.password)
      ElMessage.success('登录成功')
      showLogin.value = false
      router.push('/admin')
    } catch (error) {
      ElMessage.error('登录失败，请检查用户名和密码')
    }
  } else {
    ElMessage.warning('请输入用户名和密码')
  }
}

onMounted(() => {
  // 初始化视频背景
  const video = document.querySelector('.video-background video') as HTMLVideoElement
  if (video) {
    video.play().catch(e => console.log('视频自动播放失败:', e))
  }
})
</script>

<style lang="scss" scoped>
.space-theme {
  min-height: 100vh;
  color: #ffffff;
  position: relative;
  overflow-x: hidden;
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
      rgba(12, 12, 29, 0.7) 0%, 
      rgba(26, 26, 46, 0.6) 50%, 
      rgba(22, 33, 62, 0.7) 100%
    );
    z-index: 1;
  }
}

.main-content {
  position: relative;
  z-index: 2;
  min-height: 100vh;
  display: flex;
  flex-direction: column;
}

.space-nav {
  background: rgba(12, 12, 29, 0.8);
  backdrop-filter: blur(10px);
  border-bottom: 1px solid rgba(255, 255, 255, 0.1);
  position: sticky;
  top: 0;
  z-index: 1000;
}

.nav-container {
  max-width: 1200px;
  margin: 0 auto;
  padding: 0 2rem;
  display: flex;
  align-items: center;
  justify-content: space-between;
  height: 70px;
}

.logo-text {
  background: linear-gradient(45deg, #667eea, #764ba2);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
  font-size: 1.8rem;
  font-weight: 700;
  margin: 0;
}

.nav-menu {
  display: flex;
  list-style: none;
  gap: 2rem;
  margin: 0;
  padding: 0;
}

.nav-link {
  color: #ffffff;
  text-decoration: none;
  font-weight: 500;
  transition: color 0.3s ease;
  
  &:hover {
    color: #667eea;
  }
  
  &.router-link-active {
    color: #667eea;
    border-bottom: 2px solid #667eea;
  }
}

.nav-actions {
  display: flex;
  gap: 1rem;
  align-items: center;
}

.theme-toggle {
  background: rgba(255, 255, 255, 0.1);
  border: 1px solid rgba(255, 255, 255, 0.2);
  color: #ffffff;
  
  &:hover {
    background: rgba(255, 255, 255, 0.2);
  }
}

.admin-login {
  color: #ffffff !important;
  
  &:hover {
    color: #667eea !important;
  }
}

.router-view-container {
  flex: 1;
  padding: 2rem 0;
}

.space-footer {
  background: rgba(12, 12, 29, 0.8);
  border-top: 1px solid rgba(255, 255, 255, 0.1);
  margin-top: auto;
}

.footer-content {
  max-width: 1200px;
  margin: 0 auto;
  padding: 2rem;
  text-align: center;
  color: rgba(255, 255, 255, 0.7);
}

// 响应式设计
@media (max-width: 768px) {
  .nav-container {
    padding: 0 1rem;
    flex-direction: column;
    height: auto;
    gap: 1rem;
    padding: 1rem;
  }
  
  .nav-menu {
    gap: 1rem;
    flex-wrap: wrap;
    justify-content: center;
  }
  
  .logo-text {
    font-size: 1.5rem;
  }
}
</style>