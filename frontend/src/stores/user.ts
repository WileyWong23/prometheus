import { defineStore } from 'pinia'
import { ref } from 'vue'
import { ElMessage } from 'element-plus'
import axios from 'axios'

export interface User {
  id: string
  username: string
  email: string
  role: 'admin' | 'user'
  avatar?: string
  createdAt: string
}

export interface LoginData {
  username: string
  password: string
}

export interface RegisterData {
  username: string
  email: string
  password: string
}

export const useUserStore = defineStore('user', () => {
  const user = ref<User | null>(null)
  const token = ref<string | null>(null)
  const isAuthenticated = ref(false)
  const isAdmin = ref(false)
  
  // 从本地存储加载用户状态
  const loadUser = () => {
    const savedToken = localStorage.getItem('prometheus-token')
    const savedUser = localStorage.getItem('prometheus-user')
    
    if (savedToken && savedUser) {
      token.value = savedToken
      user.value = JSON.parse(savedUser)
      isAuthenticated.value = true
      isAdmin.value = user.value?.role === 'admin'
    }
  }
  
  // 登录
  const login = async (credentials: LoginData): Promise<boolean> => {
    try {
      const response = await axios.post('/api/auth/login', credentials)
      
      if (response.data.success) {
        const { token: jwtToken, user: userData } = response.data
        
        user.value = {
          id: userData.id,
          username: userData.username,
          email: userData.email,
          role: userData.role,
          createdAt: userData.created_at
        }
        token.value = jwtToken
        isAuthenticated.value = true
        isAdmin.value = userData.role === 'admin'
        
        // 保存到本地存储
        localStorage.setItem('prometheus-token', jwtToken)
        localStorage.setItem('prometheus-user', JSON.stringify(user.value))
        
        // 设置axios默认授权头
        axios.defaults.headers.common['Authorization'] = `Bearer ${jwtToken}`
        
        ElMessage.success('登录成功')
        return true
      } else {
        throw new Error(response.data.message || '登录失败')
      }
    } catch (error: any) {
      const errorMessage = error.response?.data?.message || error.message || '登录失败'
      ElMessage.error('登录失败：' + errorMessage)
      return false
    }
  }
  
  // 注册
  const register = async (userData: RegisterData): Promise<boolean> => {
    try {
      const response = await axios.post('/api/auth/register', userData)
      
      if (response.data.success) {
        // 注册成功后自动登录
        return await login({
          username: userData.username,
          password: userData.password
        })
      } else {
        throw new Error(response.data.message || '注册失败')
      }
    } catch (error: any) {
      const errorMessage = error.response?.data?.message || error.message || '注册失败'
      ElMessage.error('注册失败：' + errorMessage)
      return false
    }
  }
  
  // 登出
  const logout = () => {
    user.value = null
    token.value = null
    isAuthenticated.value = false
    isAdmin.value = false
    
    localStorage.removeItem('prometheus-token')
    localStorage.removeItem('prometheus-user')
    
    ElMessage.success('已退出登录')
  }
  
  // 检查认证状态
  const checkAuth = (): boolean => {
    return isAuthenticated.value && !!token.value
  }
  
  // 初始化
  loadUser()
  
  return {
    user,
    token,
    isAuthenticated,
    isAdmin,
    login,
    register,
    logout,
    checkAuth,
    loadUser
  }
})