<template>
  <div class="about-view">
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
        <h1 class="page-title">👨‍💻 关于我</h1>
        <p class="page-description">太空探索者，技术爱好者</p>
      </div>
      
      <!-- 个人信息卡片 -->
      <div class="profile-card">
        <div class="profile-header">
          <img src="/api/placeholder/120/120" alt="头像" class="profile-avatar" />
          <div class="profile-info">
            <h2 class="profile-name">太空探索者</h2>
            <p class="profile-title">全栈开发者 & 技术博主</p>
            <div class="profile-stats">
              <div class="stat-item">
                <span class="stat-number">67</span>
                <span class="stat-label">文章</span>
              </div>
              <div class="stat-item">
                <span class="stat-number">45</span>
                <span class="stat-label">影集</span>
              </div>
              <div class="stat-item">
                <span class="stat-number">234</span>
                <span class="stat-label">粉丝</span>
              </div>
            </div>
          </div>
        </div>
        
        <div class="profile-bio">
          <h3>个人简介</h3>
          <p>热爱技术的全栈开发者，专注于前端框架和云原生技术。喜欢探索新技术，分享开发经验，记录生活中的美好瞬间。</p>
          <p>在这个数字化的宇宙中，我像一名太空探索者，不断发现新的技术星球，记录下每一次探索的轨迹。</p>
        </div>
        
        <div class="skills-section">
          <h3>技术栈</h3>
          <div class="skills-grid">
            <div class="skill-item" v-for="skill in skills" :key="skill.name">
              <span class="skill-icon">{{ skill.icon }}</span>
              <span class="skill-name">{{ skill.name }}</span>
              <div class="skill-bar">
                <div class="skill-progress" :style="{ width: skill.level + '%' }"></div>
              </div>
              <span class="skill-level">{{ skill.level }}%</span>
            </div>
          </div>
        </div>
        
        <div class="contact-section">
          <h3>联系我</h3>
          <div class="contact-links">
            <a href="mailto:contact@prometheus.com" class="contact-link">
              <span class="contact-icon">📧</span>
              <span>contact@prometheus.com</span>
            </a>
            <a href="https://github.com" class="contact-link">
              <span class="contact-icon">💻</span>
              <span>GitHub</span>
            </a>
            <a href="https://twitter.com" class="contact-link">
              <span class="contact-icon">🐦</span>
              <span>Twitter</span>
            </a>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
interface Skill {
  name: string
  icon: string
  level: number
}

const skills: Skill[] = [
  { name: 'Vue.js', icon: '⚡', level: 90 },
  { name: 'TypeScript', icon: '📘', level: 85 },
  { name: 'Python', icon: '🐍', level: 80 },
  { name: 'Node.js', icon: '🟢', level: 75 },
  { name: 'Docker', icon: '🐳', level: 70 },
  { name: 'PostgreSQL', icon: '🐘', level: 65 }
]
</script>

<style scoped lang="scss">
.about-view {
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
  max-width: 800px;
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

.profile-card {
  background: rgba(255, 255, 255, 0.1);
  backdrop-filter: blur(10px);
  border-radius: 20px;
  padding: 40px;
  border: 1px solid rgba(255, 255, 255, 0.2);
  box-shadow: 0 8px 32px rgba(0, 0, 0, 0.3);
}

.profile-header {
  display: flex;
  align-items: center;
  margin-bottom: 40px;
  
  .profile-avatar {
    width: 120px;
    height: 120px;
    border-radius: 50%;
    margin-right: 30px;
    border: 3px solid rgba(255, 255, 255, 0.2);
  }
  
  .profile-info {
    flex: 1;
    
    .profile-name {
      color: #fff;
      font-size: 2rem;
      margin: 0 0 5px 0;
      font-weight: 600;
    }
    
    .profile-title {
      color: rgba(255, 255, 255, 0.7);
      font-size: 1.1rem;
      margin: 0 0 20px 0;
    }
  }
  
  .profile-stats {
    display: flex;
    gap: 30px;
    
    .stat-item {
      text-align: center;
      
      .stat-number {
        display: block;
        color: #fff;
        font-size: 1.5rem;
        font-weight: 600;
        margin-bottom: 5px;
      }
      
      .stat-label {
        color: rgba(255, 255, 255, 0.6);
        font-size: 0.9rem;
      }
    }
  }
}

.profile-bio {
  margin-bottom: 40px;
  
  h3 {
    color: #fff;
    font-size: 1.3rem;
    margin-bottom: 15px;
    font-weight: 600;
  }
  
  p {
    color: rgba(255, 255, 255, 0.8);
    line-height: 1.6;
    margin-bottom: 15px;
  }
}

.skills-section {
  margin-bottom: 40px;
  
  h3 {
    color: #fff;
    font-size: 1.3rem;
    margin-bottom: 20px;
    font-weight: 600;
  }
}

.skills-grid {
  display: grid;
  gap: 15px;
}

.skill-item {
  display: grid;
  grid-template-columns: 30px 1fr auto;
  gap: 15px;
  align-items: center;
  
  .skill-icon {
    font-size: 1.2rem;
    text-align: center;
  }
  
  .skill-name {
    color: rgba(255, 255, 255, 0.9);
    font-weight: 500;
  }
  
  .skill-bar {
    grid-column: 2;
    height: 6px;
    background: rgba(255, 255, 255, 0.1);
    border-radius: 3px;
    overflow: hidden;
    
    .skill-progress {
      height: 100%;
      background: linear-gradient(90deg, #6366f1, #8b5cf6);
      border-radius: 3px;
      transition: width 0.3s ease;
    }
  }
  
  .skill-level {
    color: rgba(255, 255, 255, 0.6);
    font-size: 0.9rem;
  }
}

.contact-section {
  h3 {
    color: #fff;
    font-size: 1.3rem;
    margin-bottom: 20px;
    font-weight: 600;
  }
}

.contact-links {
  display: flex;
  flex-direction: column;
  gap: 15px;
}

.contact-link {
  display: flex;
  align-items: center;
  padding: 12px 16px;
  background: rgba(255, 255, 255, 0.05);
  border-radius: 8px;
  text-decoration: none;
  color: rgba(255, 255, 255, 0.8);
  transition: all 0.3s ease;
  
  &:hover {
    background: rgba(255, 255, 255, 0.1);
    color: #fff;
    transform: translateX(5px);
  }
  
  .contact-icon {
    font-size: 1.2rem;
    margin-right: 10px;
  }
}

@media (max-width: 768px) {
  .container {
    padding: 20px 15px;
  }
  
  .page-header .page-title {
    font-size: 2rem;
  }
  
  .profile-card {
    padding: 30px 20px;
  }
  
  .profile-header {
    flex-direction: column;
    text-align: center;
    
    .profile-avatar {
      margin-right: 0;
      margin-bottom: 20px;
    }
    
    .profile-stats {
      justify-content: center;
    }
  }
  
  .skills-grid {
    grid-template-columns: 1fr;
  }
  
  .skill-item {
    grid-template-columns: 30px 1fr auto;
  }
}
</style>