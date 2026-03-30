import { ElMessage } from 'element-plus'

// API基础配置
const API_BASE_URL = import.meta.env.VITE_API_BASE_URL || 'http://localhost:8000'

// 统一的API请求函数
export const apiRequest = async (endpoint: string, options: RequestInit = {}) => {
  const url = `${API_BASE_URL}${endpoint}`
  
  const defaultOptions: RequestInit = {
    headers: {
      'Content-Type': 'application/json',
      ...options.headers,
    },
  }
  
  try {
    const response = await fetch(url, { ...defaultOptions, ...options })
    
    if (!response.ok) {
      throw new Error(`HTTP error! status: ${response.status}`)
    }
    
    const data = await response.json()
    
    if (data.code !== 200) {
      throw new Error(data.message || 'API请求失败')
    }
    
    return data
  } catch (error) {
    console.error('API请求错误:', error)
    
    if (error instanceof Error) {
      ElMessage.error(error.message || '网络请求失败')
    }
    
    throw error
  }
}

// 带认证的API请求
export const authApiRequest = async (endpoint: string, options: RequestInit = {}) => {
  const token = localStorage.getItem('prometheus-token')
  
  const authOptions: RequestInit = {
    headers: {
      'Authorization': `Bearer ${token}`,
      ...options.headers,
    },
  }
  
  return apiRequest(endpoint, { ...options, ...authOptions })
}

// 文件上传函数
export const uploadFile = async (file: File, onProgress?: (progress: number) => void) => {
  const formData = new FormData()
  formData.append('file', file)
  
  const token = localStorage.getItem('prometheus-token')
  
  try {
    const response = await fetch(`${API_BASE_URL}/api/upload/file`, {
      method: 'POST',
      headers: {
        'Authorization': `Bearer ${token}`,
      },
      body: formData,
    })
    
    if (!response.ok) {
      throw new Error(`HTTP error! status: ${response.status}`)
    }
    
    const data = await response.json()
    
    if (data.code !== 200) {
      throw new Error(data.message || '文件上传失败')
    }
    
    return data.data
  } catch (error) {
    console.error('文件上传错误:', error)
    ElMessage.error('文件上传失败')
    throw error
  }
}

// 批量文件上传
export const uploadFiles = async (files: File[], onProgress?: (progress: number) => void) => {
  const formData = new FormData()
  files.forEach(file => {
    formData.append('files', file)
  })
  
  const token = localStorage.getItem('prometheus-token')
  
  try {
    const response = await fetch(`${API_BASE_URL}/api/upload/files`, {
      method: 'POST',
      headers: {
        'Authorization': `Bearer ${token}`,
      },
      body: formData,
    })
    
    if (!response.ok) {
      throw new Error(`HTTP error! status: ${response.status}`)
    }
    
    const data = await response.json()
    
    if (data.code !== 200) {
      throw new Error(data.message || '文件上传失败')
    }
    
    return data.data
  } catch (error) {
    console.error('批量文件上传错误:', error)
    ElMessage.error('文件上传失败')
    throw error
  }
}

// 影集API
export const albumApi = {
  // 获取影集列表
  getAlbums: async () => {
    return apiRequest('/api/albums')
  },
  
  // 获取影集详情
  getAlbum: async (id: number) => {
    return apiRequest(`/api/albums/${id}`)
  },
  
  // 创建影集
  createAlbum: async (data: any) => {
    return authApiRequest('/api/albums', {
      method: 'POST',
      body: JSON.stringify(data),
    })
  },
  
  // 更新影集
  updateAlbum: async (id: number, data: any) => {
    return authApiRequest(`/api/albums/${id}`, {
      method: 'PUT',
      body: JSON.stringify(data),
    })
  },
  
  // 删除影集
  deleteAlbum: async (id: number) => {
    return authApiRequest(`/api/albums/${id}`, {
      method: 'DELETE',
    })
  },
  
  // 添加图片到影集
  addImage: async (albumId: number, data: any) => {
    return authApiRequest(`/api/albums/${albumId}/images`, {
      method: 'POST',
      body: JSON.stringify(data),
    })
  },
}

// 文章API
export const articleApi = {
  // 获取文章列表
  getArticles: async (params?: { page?: number; per_page?: number; category?: string }) => {
    const query = new URLSearchParams()
    if (params?.page) query.append('page', params.page.toString())
    if (params?.per_page) query.append('per_page', params.per_page.toString())
    if (params?.category) query.append('category', params.category)
    
    return apiRequest(`/api/articles?${query}`)
  },
  
  // 获取文章详情
  getArticle: async (id: number) => {
    return apiRequest(`/api/articles/${id}`)
  },
  
  // 创建文章
  createArticle: async (data: any) => {
    return authApiRequest('/api/articles', {
      method: 'POST',
      body: JSON.stringify(data),
    })
  },
  
  // 更新文章
  updateArticle: async (id: number, data: any) => {
    return authApiRequest(`/api/articles/${id}`, {
      method: 'PUT',
      body: JSON.stringify(data),
    })
  },
  
  // 删除文章
  deleteArticle: async (id: number) => {
    return authApiRequest(`/api/articles/${id}`, {
      method: 'DELETE',
    })
  },
  
  // 获取分类列表
  getCategories: async () => {
    return apiRequest('/api/articles/categories')
  },
  
  // 获取热门文章
  getHotArticles: async () => {
    return apiRequest('/api/articles/hot')
  },
}

// 评论API
export const commentApi = {
  // 获取评论列表
  getComments: async (params: { article_id?: number; album_id?: number; page?: number; per_page?: number }) => {
    const query = new URLSearchParams()
    if (params.article_id) query.append('article_id', params.article_id.toString())
    if (params.album_id) query.append('album_id', params.album_id.toString())
    if (params.page) query.append('page', params.page.toString())
    if (params.per_page) query.append('per_page', params.per_page.toString())
    
    return apiRequest(`/api/comments?${query}`)
  },
  
  // 提交评论
  createComment: async (data: any) => {
    return apiRequest('/api/comments', {
      method: 'POST',
      body: JSON.stringify(data),
    })
  },
  
  // 删除评论
  deleteComment: async (id: number) => {
    return authApiRequest(`/api/comments/${id}`, {
      method: 'DELETE',
    })
  },
  
  // 审核评论
  approveComment: async (id: number) => {
    return authApiRequest(`/api/comments/${id}/approve`, {
      method: 'PUT',
    })
  },
  
  // 获取待审核评论
  getPendingComments: async (params?: { page?: number; per_page?: number }) => {
    const query = new URLSearchParams()
    if (params?.page) query.append('page', params.page.toString())
    if (params?.per_page) query.append('per_page', params.per_page.toString())
    
    return authApiRequest(`/api/comments/pending?${query}`)
  },
}

// 认证API
export const authApi = {
  // 登录
  login: async (credentials: { username: string; password: string }) => {
    return apiRequest('/api/auth/login', {
      method: 'POST',
      body: JSON.stringify(credentials),
    })
  },
  
  // 注册
  register: async (userData: { username: string; email: string; password: string }) => {
    return apiRequest('/api/auth/register', {
      method: 'POST',
      body: JSON.stringify(userData),
    })
  },
  
  // 获取当前用户信息
  getCurrentUser: async () => {
    return authApiRequest('/api/auth/me')
  },
  
  // 刷新令牌
  refreshToken: async () => {
    return authApiRequest('/api/auth/refresh')
  },
}