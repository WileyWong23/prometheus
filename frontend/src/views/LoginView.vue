<template>
  <div class="login-view">
    <!-- 视频背景 -->
    <div class="video-background">
      <video autoplay muted loop playsinline>
        <source src="/background.mp4" type="video/mp4">
      </video>
      <div class="video-overlay"></div>
    </div>
    
    <!-- 登录表单 -->
    <LoginForm />
  </div>
</template>

<script setup lang="ts">
import LoginForm from '@/components/auth/LoginForm.vue'
import { onMounted } from 'vue'

onMounted(() => {
  // 初始化视频背景
  const video = document.querySelector('.login-view .video-background video') as HTMLVideoElement
  if (video) {
    video.play().catch(e => console.log('视频自动播放失败:', e))
  }
})
</script>

<style scoped lang="scss">
.login-view {
  position: relative;
  min-height: 100vh;
  overflow: hidden;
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

@media (max-width: 768px) {
  .video-background {
    video {
      width: 100%;
      height: auto;
    }
  }
}
</style>