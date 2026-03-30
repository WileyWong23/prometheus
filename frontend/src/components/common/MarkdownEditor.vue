<template>
  <div class="markdown-editor">
    <div class="editor-tabs">
      <el-button
        :type="activeTab === 'edit' ? 'primary' : 'default'"
        @click="activeTab = 'edit'"
        size="small"
      >
        编辑
      </el-button>
      <el-button
        :type="activeTab === 'preview' ? 'primary' : 'default'"
        @click="activeTab = 'preview'"
        size="small"
      >
        预览
      </el-button>
      <el-button
        :type="activeTab === 'both' ? 'primary' : 'default'"
        @click="activeTab = 'both'"
        size="small"
      >
        分屏
      </el-button>
    </div>
    
    <div class="editor-content">
      <!-- 编辑模式 -->
      <div v-if="activeTab === 'edit' || activeTab === 'both'" class="editor-section">
        <el-input
          v-model="content"
          type="textarea"
          :rows="rows"
          placeholder="开始编写你的 Markdown 内容..."
          @input="handleInput"
          class="editor-textarea"
          resize="none"
        />
      </div>
      
      <!-- 预览模式 -->
      <div v-if="activeTab === 'preview' || activeTab === 'both'" class="preview-section">
        <div class="preview-content" v-html="previewHtml"></div>
      </div>
    </div>
    
    <!-- 工具栏 -->
    <div class="editor-toolbar">
      <div class="toolbar-group">
        <el-button size="small" @click="insertText('# ', '标题')" title="标题">
          <el-icon><Heading /></el-icon>
        </el-button>
        <el-button size="small" @click="insertText('**', '粗体')" title="粗体">
          <strong>B</strong>
        </el-button>
        <el-button size="small" @click="insertText('*', '斜体')" title="斜体">
          <em>I</em>
        </el-button>
        <el-button size="small" @click="insertText('`', '代码')" title="行内代码">
          <code>`</code>
        </el-button>
        <el-button size="small" @click="insertText('```\n\n```', '代码块')" title="代码块">
          <el-icon><DocumentCopy /></el-icon>
        </el-button>
      </div>
      
      <div class="toolbar-group">
        <el-button size="small" @click="insertText('- ', '列表项')" title="无序列表">
          <el-icon><List /></el-icon>
        </el-button>
        <el-button size="small" @click="insertText('1. ', '列表项')" title="有序列表">
          <el-icon><Finished /></el-icon>
        </el-button>
        <el-button size="small" @click="insertText('> ', '引用')" title="引用">
          <el-icon><ChatDotRound /></el-icon>
        </el-button>
        <el-button size="small" @click="insertLink" title="链接">
          <el-icon><Link /></el-icon>
        </el-button>
        <el-button size="small" @click="insertImage" title="图片">
          <el-icon><Picture /></el-icon>
        </el-button>
      </div>
      
      <div class="toolbar-group">
        <el-button size="small" @click="insertText('---', '分割线')" title="分割线">
          <el-icon><Minus /></el-icon>
        </el-button>
        <el-button size="small" @click="insertTable" title="表格">
          <el-icon><Grid /></el-icon>
        </el-button>
        <el-button size="small" @click="clearContent" title="清空">
          <el-icon><Delete /></el-icon>
        </el-button>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, computed, watch } from 'vue'
import { ElMessage } from 'element-plus'
import { 
  Heading, 
  DocumentCopy, 
  List, 
  Finished, 
  ChatDotRound, 
  Link, 
  Picture, 
  Minus, 
  Grid, 
  Delete 
} from '@element-plus/icons-vue'
import markdownit from 'markdown-it'

interface Props {
  modelValue?: string
  rows?: number
}

interface Emits {
  (e: 'update:modelValue', value: string): void
  (e: 'change', value: string): void
}

const props = withDefaults(defineProps<Props>(), {
  modelValue: '',
  rows: 20
})

const emit = defineEmits<Emits>()

// 响应式数据
const content = ref(props.modelValue)
const activeTab = ref<'edit' | 'preview' | 'both'>('edit')

// Markdown 解析器
const md = markdownit({
  html: true,
  linkify: true,
  typographer: true
})

// 计算属性
const previewHtml = computed(() => {
  return md.render(content.value)
})

// 方法
const handleInput = (value: string) => {
  emit('update:modelValue', value)
  emit('change', value)
}

const insertText = (symbol: string, placeholder: string = '') => {
  const textarea = document.querySelector('.editor-textarea textarea') as HTMLTextAreaElement
  if (!textarea) return
  
  const start = textarea.selectionStart
  const end = textarea.selectionEnd
  const selectedText = content.value.substring(start, end)
  
  let newText = ''
  
  if (symbol === '# ') {
    // 标题：在行首插入或替换
    const lineStart = content.value.lastIndexOf('\n', start) + 1
    const lineEnd = content.value.indexOf('\n', start)
    const lineContent = content.value.substring(lineStart, lineEnd === -1 ? content.value.length : lineEnd)
    
    if (lineContent.startsWith('#')) {
      // 已有标题，增加级别
      const match = lineContent.match(/^(#+)/)
      if (match && match[1].length < 6) {
        newText = content.value.substring(0, lineStart) + '#' + lineContent + content.value.substring(lineEnd)
      }
    } else {
      // 新标题
      newText = content.value.substring(0, lineStart) + '# ' + lineContent + content.value.substring(lineEnd)
    }
  } else if (symbol === '```\n\n```') {
    // 代码块
    if (selectedText) {
      newText = content.value.substring(0, start) + '```\n' + selectedText + '\n```' + content.value.substring(end)
    } else {
      newText = content.value.substring(0, start) + '```\n\n```' + content.value.substring(end)
    }
  } else {
    // 普通符号包装
    if (selectedText) {
      newText = content.value.substring(0, start) + symbol + selectedText + symbol + content.value.substring(end)
    } else {
      newText = content.value.substring(0, start) + symbol + placeholder + symbol + content.value.substring(end)
    }
  }
  
  content.value = newText
  handleInput(newText)
  
  // 设置光标位置
  setTimeout(() => {
    if (symbol === '```\n\n```' && !selectedText) {
      textarea.selectionStart = start + 4
      textarea.selectionEnd = start + 4
    } else if (selectedText) {
      textarea.selectionStart = start + symbol.length
      textarea.selectionEnd = end + symbol.length
    } else {
      textarea.selectionStart = start + symbol.length
      textarea.selectionEnd = start + symbol.length + placeholder.length
    }
    textarea.focus()
  }, 0)
}

const insertLink = () => {
  const textarea = document.querySelector('.editor-textarea textarea') as HTMLTextAreaElement
  if (!textarea) return
  
  const start = textarea.selectionStart
  const end = textarea.selectionEnd
  const selectedText = content.value.substring(start, end)
  
  const linkText = selectedText || '链接文本'
  const newText = content.value.substring(0, start) + `[${linkText}](https://)` + content.value.substring(end)
  
  content.value = newText
  handleInput(newText)
  
  setTimeout(() => {
    textarea.selectionStart = start + linkText.length + 3
    textarea.selectionEnd = start + linkText.length + 12
    textarea.focus()
  }, 0)
}

const insertImage = () => {
  const textarea = document.querySelector('.editor-textarea textarea') as HTMLTextAreaElement
  if (!textarea) return
  
  const start = textarea.selectionStart
  const newText = content.value.substring(0, start) + `![图片描述](图片链接)` + content.value.substring(start)
  
  content.value = newText
  handleInput(newText)
  
  setTimeout(() => {
    textarea.selectionStart = start + 7
    textarea.selectionEnd = start + 11
    textarea.focus()
  }, 0)
}

const insertTable = () => {
  const tableText = `\n| 列1 | 列2 | 列3 |\n|-----|-----|-----|\n| 内容1 | 内容2 | 内容3 |\n| 内容4 | 内容5 | 内容6 |\n`
  
  const textarea = document.querySelector('.editor-textarea textarea') as HTMLTextAreaElement
  if (!textarea) return
  
  const start = textarea.selectionStart
  const newText = content.value.substring(0, start) + tableText + content.value.substring(start)
  
  content.value = newText
  handleInput(newText)
}

const clearContent = () => {
  content.value = ''
  handleInput('')
  ElMessage.info('已清空内容')
}

// 监听外部值变化
watch(() => props.modelValue, (newValue) => {
  if (newValue !== content.value) {
    content.value = newValue
  }
})

// 暴露方法给父组件
defineExpose({
  getContent: () => content.value,
  setContent: (value: string) => {
    content.value = value
    handleInput(value)
  }
})
</script>

<style scoped>
.markdown-editor {
  border: 1px solid var(--el-border-color);
  border-radius: 6px;
  background: var(--el-bg-color);
}

.editor-tabs {
  padding: 10px 15px;
  border-bottom: 1px solid var(--el-border-color);
  background: var(--el-bg-color-page);
}

.editor-content {
  display: flex;
  min-height: 400px;
}

.editor-section {
  flex: 1;
  border-right: 1px solid var(--el-border-color);
}

.preview-section {
  flex: 1;
  overflow: auto;
}

.editor-textarea {
  width: 100%;
  height: 100%;
  border: none;
  resize: none;
  font-family: 'Courier New', monospace;
  font-size: 14px;
  line-height: 1.5;
}

:deep(.editor-textarea textarea) {
  border: none !important;
  padding: 15px;
  resize: none;
  font-family: 'Courier New', monospace;
  font-size: 14px;
  line-height: 1.5;
}

.preview-content {
  padding: 15px;
  line-height: 1.6;
  font-size: 14px;
}

.preview-content :deep(h1) {
  font-size: 1.8rem;
  margin: 1.5rem 0 1rem;
  border-bottom: 1px solid var(--el-border-color-light);
  padding-bottom: 0.5rem;
}

.preview-content :deep(h2) {
  font-size: 1.5rem;
  margin: 1.5rem 0 1rem;
}

.preview-content :deep(h3) {
  font-size: 1.3rem;
  margin: 1.2rem 0 0.8rem;
}

.preview-content :deep(p) {
  margin: 1rem 0;
}

.preview-content :deep(code) {
  background: var(--el-bg-color-page);
  padding: 2px 6px;
  border-radius: 3px;
  font-family: 'Courier New', monospace;
}

.preview-content :deep(pre) {
  background: var(--el-bg-color-page);
  padding: 1rem;
  border-radius: 6px;
  overflow-x: auto;
  margin: 1rem 0;
}

.preview-content :deep(blockquote) {
  border-left: 4px solid var(--el-color-primary);
  padding-left: 1rem;
  margin: 1rem 0;
  color: var(--el-text-color-secondary);
}

.preview-content :deep(table) {
  width: 100%;
  border-collapse: collapse;
  margin: 1rem 0;
}

.preview-content :deep(th),
.preview-content :deep(td) {
  border: 1px solid var(--el-border-color-light);
  padding: 0.5rem;
  text-align: left;
}

.preview-content :deep(img) {
  max-width: 100%;
  height: auto;
  border-radius: 6px;
  margin: 1rem 0;
}

.preview-content :deep(ul),
.preview-content :deep(ol) {
  margin: 1rem 0;
  padding-left: 2rem;
}

.preview-content :deep(li) {
  margin: 0.5rem 0;
}

.editor-toolbar {
  padding: 10px 15px;
  border-top: 1px solid var(--el-border-color);
  background: var(--el-bg-color-page);
  display: flex;
  gap: 15px;
  flex-wrap: wrap;
}

.toolbar-group {
  display: flex;
  gap: 5px;
}

:deep(.toolbar-group .el-button) {
  padding: 5px 8px;
  min-height: auto;
}

/* 响应式设计 */
@media (max-width: 768px) {
  .editor-content {
    flex-direction: column;
    min-height: 600px;
  }
  
  .editor-section {
    border-right: none;
    border-bottom: 1px solid var(--el-border-color);
    min-height: 300px;
  }
  
  .preview-section {
    min-height: 300px;
  }
  
  .editor-toolbar {
    flex-direction: column;
    gap: 10px;
  }
  
  .toolbar-group {
    justify-content: center;
  }
}
</style>