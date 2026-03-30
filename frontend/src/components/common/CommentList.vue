<template>
  <div class="comment-list">
    <div class="comment-header">
      <h3 class="comment-title">评论 ({{ totalComments }})</h3>
    </div>
    
    <!-- 评论表单 -->
    <div class="comment-form-section">
      <el-form :model="commentForm" :rules="commentRules" ref="formRef" class="comment-form">
        <el-form-item prop="content">
          <el-input
            v-model="commentForm.content"
            type="textarea"
            :rows="4"
            placeholder="写下你的评论..."
            maxlength="500"
            show-word-limit
          />
        </el-form-item>
        
        <div class="comment-form-footer">
          <el-form-item prop="author_name" class="author-info">
            <el-input
              v-model="commentForm.author_name"
              placeholder="你的昵称"
              style="width: 200px;"
            />
          </el-form-item>
          
          <el-form-item prop="author_email" class="author-info">
            <el-input
              v-model="commentForm.author_email"
              placeholder="邮箱（可选）"
              style="width: 200px;"
            />
          </el-form-item>
          
          <el-button
            type="primary"
            :loading="submitting"
            @click="submitComment"
            class="submit-btn"
          >
            发表评论
          </el-button>
        </div>
      </el-form>
    </div>
    
    <!-- 评论列表 -->
    <div class="comments-section" v-if="comments.length > 0">
      <div
        v-for="comment in comments"
        :key="comment.id"
        class="comment-item"
      >
        <div class="comment-avatar">
          <el-avatar :size="40" :src="comment.author_avatar">
            {{ comment.author_name.charAt(0) }}
          </el-avatar>
        </div>
        
        <div class="comment-content">
          <div class="comment-header">
            <span class="author-name">{{ comment.author_name }}</span>
            <span class="comment-time">{{ formatTime(comment.created_at) }}</span>
          </div>
          
          <div class="comment-text">{{ comment.content }}</div>
          
          <div class="comment-actions">
            <el-button
              type="text"
              size="small"
              @click="replyToComment(comment)"
              class="reply-btn"
            >
              回复
            </el-button>
          </div>
          
          <!-- 回复表单 -->
          <div v-if="replyingTo === comment.id" class="reply-form">
            <el-form :model="replyForm" :rules="commentRules" ref="replyFormRef">
              <el-form-item prop="content">
                <el-input
                  v-model="replyForm.content"
                  type="textarea"
                  :rows="3"
                  placeholder="回复评论..."
                  maxlength="300"
                  show-word-limit
                />
              </el-form-item>
              
              <div class="reply-form-footer">
                <el-form-item prop="author_name" class="author-info">
                  <el-input
                    v-model="replyForm.author_name"
                    placeholder="你的昵称"
                    style="width: 200px;"
                  />
                </el-form-item>
                
                <el-form-item prop="author_email" class="author-info">
                  <el-input
                    v-model="replyForm.author_email"
                    placeholder="邮箱（可选）"
                    style="width: 200px;"
                  />
                </el-form-item>
                
                <el-button size="small" @click="cancelReply">取消</el-button>
                <el-button
                  type="primary"
                  size="small"
                  :loading="replying"
                  @click="submitReply"
                >
                  回复
                </el-button>
              </div>
            </el-form>
          </div>
          
          <!-- 回复列表 -->
          <div v-if="comment.replies && comment.replies.length > 0" class="replies">
            <div
              v-for="reply in comment.replies"
              :key="reply.id"
              class="reply-item"
            >
              <div class="reply-avatar">
                <el-avatar :size="32" :src="reply.author_avatar">
                  {{ reply.author_name.charAt(0) }}
                </el-avatar>
              </div>
              
              <div class="reply-content">
                <div class="reply-header">
                  <span class="author-name">{{ reply.author_name }}</span>
                  <span class="reply-time">{{ formatTime(reply.created_at) }}</span>
                </div>
                
                <div class="reply-text">{{ reply.content }}</div>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
    
    <!-- 空状态 -->
    <div v-else class="empty-comments">
      <el-empty description="暂无评论，快来抢沙发吧~" />
    </div>
    
    <!-- 分页 -->
    <div class="pagination-section" v-if="totalComments > pageSize">
      <el-pagination
        v-model:current-page="currentPage"
        v-model:page-size="pageSize"
        :page-sizes="[10, 20, 50]"
        :total="totalComments"
        layout="total, sizes, prev, pager, next, jumper"
        @size-change="handleSizeChange"
        @current-change="handleCurrentChange"
      />
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, reactive, computed, onMounted, watch } from 'vue'
import { ElMessage, type FormInstance } from 'element-plus'
import { commentApi } from '@/utils/api'

interface Comment {
  id: number
  content: string
  author_name: string
  author_email: string
  author_avatar?: string
  parent_id?: number
  created_at: string
  replies?: Comment[]
}

interface Props {
  articleId?: number
  albumId?: number
}

const props = defineProps<Props>()

// 响应式数据
const comments = ref<Comment[]>([])
const totalComments = ref(0)
const currentPage = ref(1)
const pageSize = ref(20)
const submitting = ref(false)
const replying = ref(false)
const replyingTo = ref<number | null>(null)

const formRef = ref<FormInstance>()
const replyFormRef = ref<FormInstance>()

// 表单数据
const commentForm = reactive({
  content: '',
  author_name: '',
  author_email: ''
})

const replyForm = reactive({
  content: '',
  author_name: '',
  author_email: ''
})

// 表单验证规则
const commentRules = {
  content: [
    { required: true, message: '请输入评论内容', trigger: 'blur' },
    { min: 1, max: 500, message: '评论长度在 1 到 500 个字符', trigger: 'blur' }
  ],
  author_name: [
    { required: true, message: '请输入昵称', trigger: 'blur' },
    { min: 1, max: 20, message: '昵称长度在 1 到 20 个字符', trigger: 'blur' }
  ],
  author_email: [
    { type: 'email', message: '请输入正确的邮箱地址', trigger: 'blur' }
  ]
}

// 计算属性
const hasValidTarget = computed(() => {
  return !!(props.articleId || props.albumId)
})

// 方法
const formatTime = (timeStr: string) => {
  const time = new Date(timeStr)
  const now = new Date()
  const diff = now.getTime() - time.getTime()
  
  if (diff < 60000) return '刚刚'
  if (diff < 3600000) return `${Math.floor(diff / 60000)}分钟前`
  if (diff < 86400000) return `${Math.floor(diff / 3600000)}小时前`
  if (diff < 2592000000) return `${Math.floor(diff / 86400000)}天前`
  
  return time.toLocaleDateString()
}

const loadComments = async () => {
  if (!hasValidTarget.value) return
  
  try {
    const params: any = {
      page: currentPage.value,
      per_page: pageSize.value
    }
    
    if (props.articleId) params.article_id = props.articleId
    if (props.albumId) params.album_id = props.albumId
    
    const response = await commentApi.getComments(params)
    comments.value = response.data.comments
    totalComments.value = response.data.pagination.total
  } catch (error) {
    console.error('加载评论失败:', error)
  }
}

const submitComment = async () => {
  if (!formRef.value) return
  
  await formRef.value.validate(async (valid) => {
    if (!valid || !hasValidTarget.value) return
    
    submitting.value = true
    
    try {
      const data: any = {
        content: commentForm.content,
        author_name: commentForm.author_name
      }
      
      if (commentForm.author_email) {
        data.author_email = commentForm.author_email
      }
      
      if (props.articleId) data.article_id = props.articleId
      if (props.albumId) data.album_id = props.albumId
      
      await commentApi.createComment(data)
      
      ElMessage.success('评论发表成功，等待审核')
      
      // 重置表单
      formRef.value.resetFields()
      
      // 重新加载评论
      await loadComments()
    } catch (error) {
      console.error('发表评论失败:', error)
    } finally {
      submitting.value = false
    }
  })
}

const replyToComment = (comment: Comment) => {
  replyingTo.value = comment.id
  replyForm.author_name = commentForm.author_name || ''
  replyForm.author_email = commentForm.author_email || ''
}

const cancelReply = () => {
  replyingTo.value = null
  replyForm.content = ''
}

const submitReply = async () => {
  if (!replyFormRef.value || !replyingTo.value) return
  
  await replyFormRef.value.validate(async (valid) => {
    if (!valid || !hasValidTarget.value) return
    
    replying.value = true
    
    try {
      const data: any = {
        content: replyForm.content,
        author_name: replyForm.author_name,
        parent_id: replyingTo.value
      }
      
      if (replyForm.author_email) {
        data.author_email = replyForm.author_email
      }
      
      if (props.articleId) data.article_id = props.articleId
      if (props.albumId) data.album_id = props.albumId
      
      await commentApi.createComment(data)
      
      ElMessage.success('回复发表成功，等待审核')
      
      // 重置表单
      cancelReply()
      
      // 重新加载评论
      await loadComments()
    } catch (error) {
      console.error('回复评论失败:', error)
    } finally {
      replying.value = false
    }
  })
}

const handleSizeChange = (size: number) => {
  pageSize.value = size
  currentPage.value = 1
  loadComments()
}

const handleCurrentChange = (page: number) => {
  currentPage.value = page
  loadComments()
}

// 监听属性变化
watch(() => props.articleId, loadComments)
watch(() => props.albumId, loadComments)

// 生命周期
onMounted(() => {
  if (hasValidTarget.value) {
    loadComments()
  }
})
</script>

<style scoped>
.comment-list {
  max-width: 800px;
  margin: 0 auto;
}

.comment-header {
  margin-bottom: 20px;
}

.comment-title {
  color: var(--el-text-color-primary);
  font-size: 18px;
  font-weight: 600;
}

.comment-form-section {
  background: var(--el-bg-color);
  padding: 20px;
  border-radius: 8px;
  margin-bottom: 30px;
}

.comment-form-footer {
  display: flex;
  align-items: center;
  gap: 15px;
  flex-wrap: wrap;
}

.author-info {
  margin-bottom: 0;
}

.submit-btn {
  margin-left: auto;
}

.comment-item {
  display: flex;
  gap: 15px;
  padding: 20px 0;
  border-bottom: 1px solid var(--el-border-color-light);
}

.comment-item:last-child {
  border-bottom: none;
}

.comment-content {
  flex: 1;
}

.comment-header {
  display: flex;
  align-items: center;
  gap: 10px;
  margin-bottom: 8px;
}

.author-name {
  font-weight: 600;
  color: var(--el-text-color-primary);
}

.comment-time {
  font-size: 12px;
  color: var(--el-text-color-secondary);
}

.comment-text {
  color: var(--el-text-color-primary);
  line-height: 1.6;
  margin-bottom: 10px;
}

.comment-actions {
  margin-top: 8px;
}

.reply-btn {
  color: var(--el-color-primary);
}

.reply-form {
  margin-top: 15px;
  padding: 15px;
  background: var(--el-bg-color-page);
  border-radius: 6px;
}

.reply-form-footer {
  display: flex;
  align-items: center;
  gap: 10px;
  flex-wrap: wrap;
}

.replies {
  margin-top: 15px;
}

.reply-item {
  display: flex;
  gap: 10px;
  padding: 10px 0;
}

.reply-content {
  flex: 1;
}

.reply-header {
  display: flex;
  align-items: center;
  gap: 8px;
  margin-bottom: 5px;
}

.reply-time {
  font-size: 11px;
  color: var(--el-text-color-secondary);
}

.reply-text {
  color: var(--el-text-color-primary);
  line-height: 1.5;
}

.empty-comments {
  text-align: center;
  padding: 40px 0;
}

.pagination-section {
  margin-top: 30px;
  text-align: center;
}

@media (max-width: 768px) {
  .comment-form-footer {
    flex-direction: column;
    align-items: stretch;
  }
  
  .author-info {
    width: 100%;
  }
  
  .submit-btn {
    margin-left: 0;
    width: 100%;
  }
}
</style>