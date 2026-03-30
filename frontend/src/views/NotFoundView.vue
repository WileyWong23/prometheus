<template>
  <div class="not-found-view">
    <!-- 视频背景 -->
    <div class="video-background">
      <video autoplay muted loop playsinline>
        <source src="/background.mp4" type="video/mp4">
      </video>
      <div class="video-overlay"></div>
    </div>
    
    <!-- 页面内容 -->
    <div class="container">
      <div class="error-content">
        <div class="error-icon">🚀</div>
        <h1 class="error-code">404</h1>
        <h2 class="error-title">页面迷失在宇宙中</h2>
        <p class="error-description">
          看起来你要找的页面已经飞向了遥远的星系。<br>
          让我们带你回到安全的轨道上。
        </p>
        
        <div class="action-buttons">
          <el-button type="primary" size="large" @click="goHome">
            <span class="button-icon">🏠</span>
            返回首页
          </el-button>
          <el-button size="large" @click="goBack">
            <span class="button-icon">↩️</span>
            返回上页
          </el-button>
        </div>
        
        <div class="astronaut">
          <div class="astronaut-body">
            <div class="helmet"></div>
            <div class="body-suit"></div>
            <div class="arms">
              <div class="arm left"></div>
              <div class="arm right"></div>
            </div>
            <div class="legs">
              <div class="leg left"></div>
              <div class="leg right"></div>
            </div>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { useRouter } from 'vue-router'

const router = useRouter()

const goHome = () => {
  router.push('/')
}

const goBack = () => {
  router.back()
}
</script>

<style scoped lang="scss">
.not-found-view {
  min-height: 100vh;
  position: relative;
  display: flex;
  align-items: center;
  justify-content: center;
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
  text-align: center;
  padding: 40px 20px;
}

.error-content {
  max-width: 600px;
  margin: 0 auto;
  position: relative;
}

.error-icon {
  font-size: 6rem;
  margin-bottom: 20px;
  animation: float 3s ease-in-out infinite;
}

.error-code {
  color: #fff;
  font-size: 8rem;
  font-weight: 700;
  margin: 0 0 10px 0;
  text-shadow: 0 4px 20px rgba(0, 0, 0, 0.3);
  background: linear-gradient(135deg, #6366f1, #8b5cf6);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
}

.error-title {
  color: #fff;
  font-size: 2.5rem;
  font-weight: 600;
  margin: 0 0 20px 0;
}

.error-description {
  color: rgba(255, 255, 255, 0.7);
  font-size: 1.2rem;
  line-height: 1.6;
  margin-bottom: 40px;
}

.action-buttons {
  display: flex;
  gap: 20px;
  justify-content: center;
  margin-bottom: 60px;
  
  .el-button {
    padding: 12px 30px;
    font-size: 1rem;
    font-weight: 500;
    
    &.el-button--primary {
      background: linear-gradient(135deg, #6366f1 0%, #8b5cf6 100%);
      border: none;
      
      &:hover {
        transform: translateY(-2px);
        box-shadow: 0 8px 25px rgba(99, 102, 241, 0.4);
      }
    }
    
    &:not(.el-button--primary) {
      background: rgba(255, 255, 255, 0.1);
      border: 1px solid rgba(255, 255, 255, 0.2);
      color: rgba(255, 255, 255, 0.9);
      
      &:hover {
        background: rgba(255, 255, 255, 0.15);
        border-color: rgba(255, 255, 255, 0.3);
        transform: translateY(-2px);
      }
    }
  }
  
  .button-icon {
    margin-right: 8px;
    font-size: 1.1rem;
  }
}

.astronaut {
  position: relative;
  height: 200px;
  
  .astronaut-body {
    position: absolute;
    top: 50%;
    left: 50%;
    transform: translate(-50%, -50%);
    animation: float-astronaut 4s ease-in-out infinite;
    
    .helmet {
      width: 60px;
      height: 60px;
      background: rgba(255, 255, 255, 0.9);
      border-radius: 50%;
      position: relative;
      margin: 0 auto;
      
      &::before {
        content: '';
        position: absolute;
        top: 15px;
        left: 15px;
        right: 15px;
        bottom: 15px;
        background: #0f0c29;
        border-radius: 50%;
      }
    }
    
    .body-suit {
      width: 80px;
      height: 60px;
      background: linear-gradient(135deg, #6366f1, #8b5cf6);
      border-radius: 10px 10px 0 0;
      margin-top: -10px;
    }
    
    .arms {
      display: flex;
      justify-content: space-between;
      margin-top: -5px;
      
      .arm {
        width: 20px;
        height: 40px;
        background: linear-gradient(135deg, #6366f1, #8b5cf6);
        border-radius: 10px;
        
        &.left {
          transform: rotate(-30deg);
          animation: wave-left 2s ease-in-out infinite;
        }
        
        &.right {
          transform: rotate(30deg);
          animation: wave-right 2s ease-in-out infinite;
        }
      }
    }
    
    .legs {
      display: flex;
      justify-content: space-around;
      margin-top: -5px;
      
      .leg {
        width: 15px;
        height: 30px;
        background: linear-gradient(135deg, #6366f1, #8b5cf6);
        border-radius: 0 0 8px 8px;
        
        &.left {
          animation: kick-left 3s ease-in-out infinite;
        }
        
        &.right {
          animation: kick-right 3s ease-in-out infinite;
        }
      }
    }
  }
}

@keyframes float {
  0%, 100% { transform: translateY(0); }
  50% { transform: translateY(-10px); }
}

@keyframes float-astronaut {
  0%, 100% { transform: translate(-50%, -50%) rotate(0deg); }
  50% { transform: translate(-50%, -60%) rotate(5deg); }
}

@keyframes wave-left {
  0%, 100% { transform: rotate(-30deg); }
  50% { transform: rotate(-45deg); }
}

@keyframes wave-right {
  0%, 100% { transform: rotate(30deg); }
  50% { transform: rotate(45deg); }
}

@keyframes kick-left {
  0%, 100% { transform: translateY(0); }
  50% { transform: translateY(-5px); }
}

@keyframes kick-right {
  0%, 100% { transform: translateY(0); }
  50% { transform: translateY(5px); }
}

@media (max-width: 768px) {
  .container {
    padding: 20px 15px;
  }
  
  .error-icon {
    font-size: 4rem;
  }
  
  .error-code {
    font-size: 5rem;
  }
  
  .error-title {
    font-size: 1.8rem;
  }
  
  .error-description {
    font-size: 1rem;
  }
  
  .action-buttons {
    flex-direction: column;
    align-items: center;
    
    .el-button {
      width: 200px;
    }
  }
  
  .astronaut {
    height: 150px;
  }
}
</style>