<template>
  <div class="register-view">
    <!-- 星空背景 -->
    <div class="stars-background">
      <div class="stars"></div>
      <div class="stars2"></div>
      <div class="stars3"></div>
    </div>
    
    <!-- 注册表单 -->
    <RegisterForm />
    
    <!-- 行星动画 -->
    <div class="planet">
      <div class="planet-body">
        <div class="rings"></div>
        <div class="moon"></div>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import RegisterForm from '@/components/auth/RegisterForm.vue'
</script>

<style scoped lang="scss">
.register-view {
  position: relative;
  min-height: 100vh;
  overflow: hidden;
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

.stars2 {
  position: absolute;
  top: 0;
  left: 0;
  width: 100%;
  height: 100%;
  background-image: 
    radial-gradient(1px 1px at 10px 20px, #fff, transparent),
    radial-gradient(1px 1px at 50px 90px, #fff, transparent),
    radial-gradient(1px 1px at 120px 60px, #fff, transparent),
    radial-gradient(1px 1px at 180px 120px, #fff, transparent);
  background-repeat: repeat;
  background-size: 300px 150px;
  animation: stars 100s linear infinite;
}

.stars3 {
  position: absolute;
  top: 0;
  left: 0;
  width: 100%;
  height: 100%;
  background-image: 
    radial-gradient(3px 3px at 80px 50px, #fff, transparent),
    radial-gradient(3px 3px at 140px 100px, #fff, transparent),
    radial-gradient(2px 2px at 200px 70px, #fff, transparent);
  background-repeat: repeat;
  background-size: 400px 200px;
  animation: stars 150s linear infinite;
}

@keyframes stars {
  from {
    transform: translateY(0);
  }
  to {
    transform: translateY(-200px);
  }
}

.planet {
  position: absolute;
  top: 20%;
  right: 15%;
  animation: rotate 20s linear infinite;
  
  .planet-body {
    position: relative;
    width: 100px;
    height: 100px;
    background: linear-gradient(135deg, #f59e0b 0%, #d97706 100%);
    border-radius: 50%;
    box-shadow: 0 0 20px rgba(245, 158, 11, 0.5);
    
    .rings {
      position: absolute;
      top: 50%;
      left: 50%;
      transform: translate(-50%, -50%) rotateX(75deg);
      width: 140px;
      height: 140px;
      border: 8px solid rgba(255, 255, 255, 0.3);
      border-radius: 50%;
    }
    
    .moon {
      position: absolute;
      top: -30px;
      right: -30px;
      width: 30px;
      height: 30px;
      background: #d1d5db;
      border-radius: 50%;
      box-shadow: 0 0 10px rgba(255, 255, 255, 0.5);
      animation: orbit 5s linear infinite;
    }
  }
}

@keyframes rotate {
  from {
    transform: rotate(0deg);
  }
  to {
    transform: rotate(360deg);
  }
}

@keyframes orbit {
  from {
    transform: rotate(0deg) translateX(60px) rotate(0deg);
  }
  to {
    transform: rotate(360deg) translateX(60px) rotate(-360deg);
  }
}

@media (max-width: 768px) {
  .planet {
    display: none;
  }
}
</style>