<template>
  <div class="contact-view">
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
        <h1 class="page-title">📞 联系我</h1>
        <p class="page-description">让我们一起探索技术的宇宙</p>
      </div>
      
      <div class="contact-content">
        <!-- 联系信息 -->
        <div class="contact-info">
          <h2 class="section-title">联系方式</h2>
          <div class="contact-methods">
            <div class="contact-method">
              <div class="method-icon">📧</div>
              <div class="method-content">
                <h3>邮箱</h3>
                <p>contact@prometheus.com</p>
                <small>通常24小时内回复</small>
              </div>
            </div>
            
            <div class="contact-method">
              <div class="method-icon">💻</div>
              <div class="method-content">
                <h3>GitHub</h3>
                <p>github.com/prometheus</p>
                <small>查看我的开源项目</small>
              </div>
            </div>
            
            <div class="contact-method">
              <div class="method-icon">🐦</div>
              <div class="method-content">
                <h3>Twitter</h3>
                <p>@prometheus_dev</p>
                <small>技术分享和日常</small>
              </div>
            </div>
            
            <div class="contact-method">
              <div class="method-icon">💼</div>
              <div class="method-content">
                <h3>LinkedIn</h3>
                <p>linkedin.com/in/prometheus</p>
                <small>职业联系</small>
              </div>
            </div>
          </div>
        </div>
        
        <!-- 联系表单 -->
        <div class="contact-form-section">
          <h2 class="section-title">发送消息</h2>
          <el-form :model="contactForm" :rules="rules" ref="formRef" class="contact-form">
            <el-form-item prop="name">
              <el-input 
                v-model="contactForm.name" 
                placeholder="您的姓名" 
                size="large"
              />
            </el-form-item>
            
            <el-form-item prop="email">
              <el-input 
                v-model="contactForm.email" 
                placeholder="邮箱地址" 
                size="large"
              />
            </el-form-item>
            
            <el-form-item prop="subject">
              <el-input 
                v-model="contactForm.subject" 
                placeholder="主题" 
                size="large"
              />
            </el-form-item>
            
            <el-form-item prop="message">
              <el-input 
                v-model="contactForm.message" 
                type="textarea" 
                :rows="6" 
                placeholder="请输入您的消息..." 
                resize="none"
              />
            </el-form-item>
            
            <el-form-item>
              <el-button 
                type="primary" 
                size="large" 
                @click="submitForm" 
                :loading="submitting"
                class="submit-btn"
              >
                发送消息
              </el-button>
            </el-form-item>
          </el-form>
        </div>
      </div>
    </div>
    
    <!-- 太空站动画 -->
    <div class="space-station">
      <div class="station-body">
        <div class="station-core"></div>
        <div class="station-rings">
          <div class="ring"></div>
          <div class="ring"></div>
          <div class="ring"></div>
        </div>
        <div class="station-dish"></div>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref } from 'vue'
import { ElMessage, type FormInstance, type FormRules } from 'element-plus'

interface ContactForm {
  name: string
  email: string
  subject: string
  message: string
}

const formRef = ref<FormInstance>()
const submitting = ref(false)

const contactForm = ref<ContactForm>({
  name: '',
  email: '',
  subject: '',
  message: ''
})

const rules: FormRules = {
  name: [
    { required: true, message: '请输入您的姓名', trigger: 'blur' },
    { min: 2, max: 20, message: '姓名长度在 2 到 20 个字符', trigger: 'blur' }
  ],
  email: [
    { required: true, message: '请输入邮箱地址', trigger: 'blur' },
    { type: 'email', message: '请输入正确的邮箱地址', trigger: 'blur' }
  ],
  subject: [
    { required: true, message: '请输入主题', trigger: 'blur' },
    { min: 5, max: 100, message: '主题长度在 5 到 100 个字符', trigger: 'blur' }
  ],
  message: [
    { required: true, message: '请输入消息内容', trigger: 'blur' },
    { min: 10, max: 1000, message: '消息长度在 10 到 1000 个字符', trigger: 'blur' }
  ]
}

const submitForm = async () => {
  if (!formRef.value) return
  
  try {
    const valid = await formRef.value.validate()
    if (!valid) return
    
    submitting.value = true
    
    // 模拟API调用
    await new Promise(resolve => setTimeout(resolve, 2000))
    
    ElMessage.success('消息发送成功！我会尽快回复您。')
    
    // 重置表单
    formRef.value.resetFields()
  } catch (error) {
    ElMessage.error('消息发送失败，请稍后重试')
  } finally {
    submitting.value = false
  }
}
</script>

<style scoped lang="scss">
.contact-view {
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
  max-width: 1200px;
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

.contact-content {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 60px;
  align-items: start;
}

.contact-info {
  .section-title {
    color: #fff;
    font-size: 1.8rem;
    margin-bottom: 30px;
    font-weight: 600;
  }
}

.contact-methods {
  display: flex;
  flex-direction: column;
  gap: 25px;
}

.contact-method {
  display: flex;
  align-items: flex-start;
  background: rgba(255, 255, 255, 0.05);
  border-radius: 12px;
  padding: 20px;
  border: 1px solid rgba(255, 255, 255, 0.1);
  transition: all 0.3s ease;
  
  &:hover {
    transform: translateY(-2px);
    border-color: rgba(99, 102, 241, 0.5);
    box-shadow: 0 8px 25px rgba(0, 0, 0, 0.2);
  }
  
  .method-icon {
    font-size: 2rem;
    margin-right: 20px;
    width: 50px;
    text-align: center;
  }
  
  .method-content {
    flex: 1;
    
    h3 {
      color: #fff;
      font-size: 1.2rem;
      margin: 0 0 5px 0;
      font-weight: 600;
    }
    
    p {
      color: rgba(255, 255, 255, 0.9);
      margin: 0 0 5px 0;
      font-size: 1rem;
    }
    
    small {
      color: rgba(255, 255, 255, 0.6);
      font-size: 0.85rem;
    }
  }
}

.contact-form-section {
  .section-title {
    color: #fff;
    font-size: 1.8rem;
    margin-bottom: 30px;
    font-weight: 600;
  }
}

.contact-form {
  .el-form-item {
    margin-bottom: 20px;
  }
  
  .submit-btn {
    width: 100%;
    background: linear-gradient(135deg, #6366f1 0%, #8b5cf6 100%);
    border: none;
    font-size: 1rem;
    font-weight: 600;
    
    &:hover {
      transform: translateY(-1px);
      box-shadow: 0 5px 15px rgba(99, 102, 241, 0.4);
    }
  }
}

:deep(.el-input) {
  .el-input__wrapper {
    background: rgba(255, 255, 255, 0.05);
    border: 1px solid rgba(255, 255, 255, 0.1);
    box-shadow: none;
    
    &:hover {
      border-color: rgba(255, 255, 255, 0.3);
    }
    
    &.is-focus {
      border-color: #6366f1;
      box-shadow: 0 0 0 1px #6366f1;
    }
    
    .el-input__inner {
      color: #fff;
      
      &::placeholder {
        color: rgba(255, 255, 255, 0.5);
      }
    }
  }
}

:deep(.el-textarea) {
  .el-textarea__inner {
    background: rgba(255, 255, 255, 0.05);
    border: 1px solid rgba(255, 255, 255, 0.1);
    color: #fff;
    
    &:focus {
      border-color: #6366f1;
      box-shadow: 0 0 0 1px #6366f1;
    }
    
    &::placeholder {
      color: rgba(255, 255, 255, 0.5);
    }
  }
}

.space-station {
  position: absolute;
  bottom: 50px;
  right: 50px;
  animation: float 8s ease-in-out infinite;
  
  .station-body {
    position: relative;
    width: 80px;
    height: 80px;
    
    .station-core {
      width: 40px;
      height: 40px;
      background: linear-gradient(135deg, #6366f1, #8b5cf6);
      border-radius: 50%;
      position: absolute;
      top: 50%;
      left: 50%;
      transform: translate(-50%, -50%);
    }
    
    .station-rings {
      position: absolute;
      top: 0;
      left: 0;
      width: 100%;
      height: 100%;
      
      .ring {
        position: absolute;
        border: 2px solid rgba(255, 255, 255, 0.3);
        border-radius: 50%;
        
        &:nth-child(1) {
          top: 5px;
          left: 5px;
          right: 5px;
          bottom: 5px;
        }
        
        &:nth-child(2) {
          top: 15px;
          left: 15px;
          right: 15px;
          bottom: 15px;
        }
        
        &:nth-child(3) {
          top: 25px;
          left: 25px;
          right: 25px;
          bottom: 25px;
        }
      }
    }
    
    .station-dish {
      position: absolute;
      top: -10px;
      right: -10px;
      width: 20px;
      height: 20px;
      background: rgba(255, 255, 255, 0.8);
      border-radius: 50%;
      animation: pulse 2s ease-in-out infinite;
    }
  }
}

@keyframes float {
  0%, 100% { transform: translateY(0) rotate(0deg); }
  50% { transform: translateY(-10px) rotate(5deg); }
}

@keyframes pulse {
  0%, 100% { opacity: 0.5; transform: scale(1); }
  50% { opacity: 1; transform: scale(1.1); }
}

@media (max-width: 768px) {
  .container {
    padding: 20px 15px;
  }
  
  .page-header .page-title {
    font-size: 2rem;
  }
  
  .contact-content {
    grid-template-columns: 1fr;
    gap: 40px;
  }
  
  .space-station {
    display: none;
  }
}
</style>