import { defineStore } from 'pinia'
import { ref, watch } from 'vue'

export const useThemeStore = defineStore('theme', () => {
  const isDark = ref(true) // 默认暗色主题
  
  // 从本地存储加载主题设置
  const loadTheme = () => {
    const saved = localStorage.getItem('prometheus-theme')
    if (saved) {
      isDark.value = saved === 'dark'
    }
    applyTheme()
  }
  
  // 应用主题到DOM
  const applyTheme = () => {
    if (isDark.value) {
      document.documentElement.classList.add('dark')
      document.documentElement.classList.remove('light')
    } else {
      document.documentElement.classList.add('light')
      document.documentElement.classList.remove('dark')
    }
  }
  
  // 切换主题
  const toggleTheme = () => {
    isDark.value = !isDark.value
    localStorage.setItem('prometheus-theme', isDark.value ? 'dark' : 'light')
    applyTheme()
  }
  
  // 监听主题变化
  watch(isDark, applyTheme)
  
  // 初始化
  loadTheme()
  
  return {
    isDark,
    toggleTheme,
    loadTheme
  }
})