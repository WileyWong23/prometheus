<template>
  <div class="image-upload">
    <el-upload
      :action="uploadUrl"
      :headers="uploadHeaders"
      :multiple="multiple"
      :limit="limit"
      :file-list="fileList"
      :on-success="handleSuccess"
      :on-error="handleError"
      :on-remove="handleRemove"
      :on-exceed="handleExceed"
      :before-upload="beforeUpload"
      list-type="picture-card"
      accept="image/*"
      class="uploader"
    >
      <el-icon><Plus /></el-icon>
      <div class="el-upload__text">
        点击上传或拖拽图片到此处<br>
        <span class="el-upload__tip">支持 JPG、PNG、GIF 格式，大小不超过 5MB</span>
      </div>
    </el-upload>
  </div>
</template>

<script setup lang="ts">
import { ref, computed } from 'vue'
import { ElMessage } from 'element-plus'
import { Plus } from '@element-plus/icons-vue'
import { uploadFile, uploadFiles } from '@/utils/api'

interface UploadFile {
  name: string
  url: string
  status?: string
  uid?: number
}

interface Props {
  modelValue?: UploadFile[]
  multiple?: boolean
  limit?: number
}

const props = withDefaults(defineProps<Props>(), {
  modelValue: () => [],
  multiple: false,
  limit: 10
})

const emit = defineEmits<{
  'update:modelValue': [files: UploadFile[]]
  'change': [files: UploadFile[]]
}>()

const fileList = ref<UploadFile[]>(props.modelValue)

const uploadUrl = computed(() => {
  return props.multiple ? '/api/upload/files' : '/api/upload/file'
})

const uploadHeaders = computed(() => {
  const token = localStorage.getItem('prometheus-token')
  return {
    'Authorization': `Bearer ${token}`
  }
})

const beforeUpload = (file: File) => {
  const isImage = file.type.startsWith('image/')
  const isLt5M = file.size / 1024 / 1024 < 5

  if (!isImage) {
    ElMessage.error('只能上传图片文件!')
    return false
  }
  
  if (!isLt5M) {
    ElMessage.error('图片大小不能超过 5MB!')
    return false
  }
  
  return true
}

const handleSuccess = (response: any, file: any) => {
  if (response.code === 200) {
    const uploadedFile = {
      name: response.data.filename || response.data.files?.[0]?.filename,
      url: response.data.url || response.data.files?.[0]?.url
    }
    
    if (props.multiple && response.data.files) {
      const newFiles = response.data.files.map((f: any) => ({
        name: f.filename,
        url: f.url
      }))
      fileList.value = [...fileList.value, ...newFiles]
    } else {
      fileList.value.push(uploadedFile)
    }
    
    emit('update:modelValue', fileList.value)
    emit('change', fileList.value)
    
    ElMessage.success('上传成功')
  } else {
    ElMessage.error(response.message || '上传失败')
  }
}

const handleError = (error: Error) => {
  console.error('Upload error:', error)
  ElMessage.error('上传失败，请重试')
}

const handleRemove = (file: any, fileList: UploadFile[]) => {
  emit('update:modelValue', fileList)
  emit('change', fileList)
}

const handleExceed = () => {
  ElMessage.warning(`最多只能上传 ${props.limit} 个文件`)
}

// 手动上传文件的方法
defineExpose({
  uploadFiles: async (files: File[]) => {
    try {
      const result = await uploadFiles(files)
      
      const newFiles = result.files.map((f: any) => ({
        name: f.filename,
        url: f.url
      }))
      
      fileList.value = [...fileList.value, ...newFiles]
      emit('update:modelValue', fileList.value)
      emit('change', fileList.value)
      
      return result
    } catch (error) {
      throw error
    }
  }
})
</script>

<style scoped>
.image-upload {
  width: 100%;
}

.uploader {
  width: 100%;
}

:deep(.el-upload) {
  border: 1px dashed var(--el-border-color);
  border-radius: 6px;
  cursor: pointer;
  position: relative;
  overflow: hidden;
  transition: var(--el-transition-duration-fast);
}

:deep(.el-upload:hover) {
  border-color: var(--el-color-primary);
}

:deep(.el-upload-list__item) {
  transition: all 0.3s;
}

:deep(.el-upload__tip) {
  font-size: 12px;
  color: var(--el-text-color-secondary);
  margin-top: 7px;
}
</style>