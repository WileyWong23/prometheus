<template>
  <div class="dashboard-view">
    <!-- 统计卡片 -->
    <div class="stats-grid">
      <div class="stat-card">
        <div class="stat-icon primary">📊</div>
        <div class="stat-content">
          <h3 class="stat-value">{{ stats.totalVisits }}</h3>
          <p class="stat-label">总访问量</p>
        </div>
      </div>
      
      <div class="stat-card">
        <div class="stat-icon success">👥</div>
        <div class="stat-content">
          <h3 class="stat-value">{{ stats.totalUsers }}</h3>
          <p class="stat-label">注册用户</p>
        </div>
      </div>
      
      <div class="stat-card">
        <div class="stat-icon warning">📸</div>
        <div class="stat-content">
          <h3 class="stat-value">{{ stats.totalAlbums }}</h3>
          <p class="stat-label">影集数量</p>
        </div>
      </div>
      
      <div class="stat-card">
        <div class="stat-icon danger">📝</div>
        <div class="stat-content">
          <h3 class="stat-value">{{ stats.totalArticles }}</h3>
          <p class="stat-label">文章数量</p>
        </div>
      </div>
    </div>
    
    <!-- 图表区域 -->
    <div class="charts-section">
      <div class="chart-card">
        <h3 class="chart-title">访问量趋势</h3>
        <div class="chart-container">
          <div class="placeholder-chart">
            <div class="chart-bars">
              <div 
                v-for="(item, index) in visitData" 
                :key="index"
                class="chart-bar"
                :style="{ height: item.value * 0.8 + '%' }"
              ></div>
            </div>
            <div class="chart-labels">
              <span v-for="(item, index) in visitData" :key="index">{{ item.label }}</span>
            </div>
          </div>
        </div>
      </div>
      
      <div class="chart-card">
        <h3 class="chart-title">内容分布</h3>
        <div class="chart-container">
          <div class="placeholder-pie">
            <div class="pie-chart">
              <div class="pie-slice" style="--percentage: 40; --color: #6366f1;"></div>
              <div class="pie-slice" style="--percentage: 30; --color: #10b981;"></div>
              <div class="pie-slice" style="--percentage: 20; --color: #f59e0b;"></div>
              <div class="pie-slice" style="--percentage: 10; --color: #ef4444;"></div>
            </div>
            <div class="pie-legend">
              <div class="legend-item">
                <span class="legend-color" style="background: #6366f1;"></span>
                <span>文章 (40%)</span>
              </div>
              <div class="legend-item">
                <span class="legend-color" style="background: #10b981;"></span>
                <span>影集 (30%)</span>
              </div>
              <div class="legend-item">
                <span class="legend-color" style="background: #f59e0b;"></span>
                <span>用户 (20%)</span>
              </div>
              <div class="legend-item">
                <span class="legend-color" style="background: #ef4444;"></span>
                <span>其他 (10%)</span>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
    
    <!-- 最近活动 -->
    <div class="recent-activities">
      <h3 class="section-title">最近活动</h3>
      <div class="activities-list">
        <div v-for="activity in recentActivities" :key="activity.id" class="activity-item">
          <div class="activity-icon">{{ activity.icon }}</div>
          <div class="activity-content">
            <p class="activity-text">{{ activity.text }}</p>
            <span class="activity-time">{{ activity.time }}</span>
          </div>
        </div>
      </div>
    </div>
    
    <!-- 快速操作 -->
    <div class="quick-actions">
      <h3 class="section-title">快速操作</h3>
      <div class="actions-grid">
        <button class="action-btn" @click="$router.push('/admin/articles/create')">
          <span class="action-icon">📝</span>
          <span class="action-text">写文章</span>
        </button>
        
        <button class="action-btn" @click="$router.push('/admin/albums')">
          <span class="action-icon">📸</span>
          <span class="action-text">管理影集</span>
        </button>
        
        <button class="action-btn" @click="$router.push('/admin/users')">
          <span class="action-icon">👥</span>
          <span class="action-text">用户管理</span>
        </button>
        
        <button class="action-btn" @click="$router.push('/admin/settings')">
          <span class="action-icon">⚙️</span>
          <span class="action-text">系统设置</span>
        </button>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue'

interface Stats {
  totalVisits: number
  totalUsers: number
  totalAlbums: number
  totalArticles: number
}

interface Activity {
  id: string
  icon: string
  text: string
  time: string
}

const stats = ref<Stats>({
  totalVisits: 0,
  totalUsers: 0,
  totalAlbums: 0,
  totalArticles: 0
})

const visitData = ref([
  { label: '周一', value: 120 },
  { label: '周二', value: 150 },
  { label: '周三', value: 180 },
  { label: '周四', value: 200 },
  { label: '周五', value: 170 },
  { label: '周六', value: 140 },
  { label: '周日', value: 100 }
])

const recentActivities = ref<Activity[]>([
  {
    id: '1',
    icon: '📝',
    text: '新用户 "太空探索者" 注册了账户',
    time: '2分钟前'
  },
  {
    id: '2',
    icon: '📸',
    text: '影集 "自然景观" 新增了5张照片',
    time: '1小时前'
  },
  {
    id: '3',
    icon: '💬',
    text: '文章 "Vue 3 组合式 API" 收到3条新评论',
    time: '3小时前'
  },
  {
    id: '4',
    icon: '👁️',
    text: '今日访问量达到 156 次',
    time: '5小时前'
  }
])

const loadDashboardData = async () => {
  try {
    // 模拟API调用
    await new Promise(resolve => setTimeout(resolve, 1000))
    
    stats.value = {
      totalVisits: 12456,
      totalUsers: 234,
      totalAlbums: 45,
      totalArticles: 67
    }
  } catch (error) {
    console.error('加载仪表板数据失败:', error)
  }
}

onMounted(() => {
  loadDashboardData()
})
</script>

<style scoped lang="scss">
.dashboard-view {
  padding: 0;
}

.stats-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
  gap: 20px;
  margin-bottom: 30px;
}

.stat-card {
  background: rgba(255, 255, 255, 0.05);
  border: 1px solid rgba(255, 255, 255, 0.1);
  border-radius: 12px;
  padding: 25px;
  display: flex;
  align-items: center;
  transition: all 0.3s ease;
  
  &:hover {
    transform: translateY(-2px);
    box-shadow: 0 8px 25px rgba(0, 0, 0, 0.2);
  }
  
  .stat-icon {
    font-size: 2.5rem;
    margin-right: 20px;
    width: 60px;
    height: 60px;
    border-radius: 12px;
    display: flex;
    align-items: center;
    justify-content: center;
    
    &.primary { background: rgba(99, 102, 241, 0.1); }
    &.success { background: rgba(16, 185, 129, 0.1); }
    &.warning { background: rgba(245, 158, 11, 0.1); }
    &.danger { background: rgba(239, 68, 68, 0.1); }
  }
  
  .stat-value {
    color: #fff;
    font-size: 2rem;
    font-weight: 600;
    margin: 0 0 5px 0;
  }
  
  .stat-label {
    color: rgba(255, 255, 255, 0.6);
    margin: 0;
    font-size: 0.9rem;
  }
}

.charts-section {
  display: grid;
  grid-template-columns: 2fr 1fr;
  gap: 30px;
  margin-bottom: 30px;
}

.chart-card {
  background: rgba(255, 255, 255, 0.05);
  border: 1px solid rgba(255, 255, 255, 0.1);
  border-radius: 12px;
  padding: 25px;
  
  .chart-title {
    color: #fff;
    font-size: 1.2rem;
    margin: 0 0 20px 0;
    font-weight: 600;
  }
}

.placeholder-chart {
  height: 200px;
  display: flex;
  flex-direction: column;
  
  .chart-bars {
    flex: 1;
    display: flex;
    align-items: end;
    gap: 10px;
    padding: 0 20px;
    
    .chart-bar {
      flex: 1;
      background: linear-gradient(to top, #6366f1, #8b5cf6);
      border-radius: 4px 4px 0 0;
      transition: height 0.3s ease;
    }
  }
  
  .chart-labels {
    display: flex;
    justify-content: space-between;
    padding: 0 10px;
    margin-top: 10px;
    
    span {
      color: rgba(255, 255, 255, 0.6);
      font-size: 0.8rem;
    }
  }
}

.placeholder-pie {
  display: flex;
  align-items: center;
  gap: 20px;
  
  .pie-chart {
    width: 120px;
    height: 120px;
    border-radius: 50%;
    background: conic-gradient(
      #6366f1 0% 40%,
      #10b981 40% 70%,
      #f59e0b 70% 90%,
      #ef4444 90% 100%
    );
    position: relative;
    
    &::before {
      content: '';
      position: absolute;
      top: 10px;
      left: 10px;
      right: 10px;
      bottom: 10px;
      background: #0f172a;
      border-radius: 50%;
    }
  }
  
  .pie-legend {
    flex: 1;
    
    .legend-item {
      display: flex;
      align-items: center;
      margin-bottom: 8px;
      
      .legend-color {
        width: 12px;
        height: 12px;
        border-radius: 2px;
        margin-right: 8px;
      }
      
      span {
        color: rgba(255, 255, 255, 0.8);
        font-size: 0.9rem;
      }
    }
  }
}

.recent-activities, .quick-actions {
  background: rgba(255, 255, 255, 0.05);
  border: 1px solid rgba(255, 255, 255, 0.1);
  border-radius: 12px;
  padding: 25px;
  margin-bottom: 30px;
  
  .section-title {
    color: #fff;
    font-size: 1.2rem;
    margin: 0 0 20px 0;
    font-weight: 600;
  }
}

.activities-list {
  .activity-item {
    display: flex;
    align-items: center;
    padding: 15px 0;
    border-bottom: 1px solid rgba(255, 255, 255, 0.05);
    
    &:last-child {
      border-bottom: none;
    }
    
    .activity-icon {
      font-size: 1.2rem;
      margin-right: 15px;
      width: 30px;
      text-align: center;
    }
    
    .activity-text {
      color: rgba(255, 255, 255, 0.9);
      margin: 0 0 5px 0;
      font-size: 0.95rem;
    }
    
    .activity-time {
      color: rgba(255, 255, 255, 0.5);
      font-size: 0.8rem;
    }
  }
}

.actions-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(150px, 1fr));
  gap: 15px;
}

.action-btn {
  background: rgba(255, 255, 255, 0.05);
  border: 1px solid rgba(255, 255, 255, 0.1);
  border-radius: 8px;
  padding: 20px;
  cursor: pointer;
  transition: all 0.3s ease;
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 10px;
  
  &:hover {
    background: rgba(99, 102, 241, 0.1);
    border-color: rgba(99, 102, 241, 0.3);
    transform: translateY(-2px);
  }
  
  .action-icon {
    font-size: 1.8rem;
  }
  
  .action-text {
    color: rgba(255, 255, 255, 0.9);
    font-weight: 500;
  }
}

@media (max-width: 768px) {
  .stats-grid {
    grid-template-columns: 1fr;
  }
  
  .charts-section {
    grid-template-columns: 1fr;
  }
  
  .actions-grid {
    grid-template-columns: repeat(2, 1fr);
  }
}
</style>