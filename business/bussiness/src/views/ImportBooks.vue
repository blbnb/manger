<script setup lang="ts">
import { ref } from 'vue'
import { useRouter } from 'vue-router'

const router = useRouter()
const file = ref<File | null>(null)
const uploading = ref(false)
const message = ref('')
const messageType = ref<'success' | 'error'>('success')
const importResult = ref<{
  imported_count: number
  skipped_count: number
  errors: string[]
} | null>(null)

const handleFileChange = (event: Event) => {
  const target = event.target as HTMLInputElement
  if (target.files && target.files.length > 0) {
    file.value = target.files[0]!
    message.value = ''
    importResult.value = null
  }
}

const handleUpload = async () => {
  if (!file.value) {
    message.value = '请选择要上传的Excel文件'
    messageType.value = 'error'
    return
  }

  if (!file.value.name.endsWith('.xlsx') && !file.value.name.endsWith('.xls')) {
    message.value = '只支持Excel文件格式(.xlsx, .xls)'
    messageType.value = 'error'
    return
  }

  const sellerId = localStorage.getItem('userId')
  if (!sellerId) {
    message.value = '请先登录'
    messageType.value = 'error'
    router.push('/login')
    return
  }

  uploading.value = true
  message.value = ''

  const formData = new FormData()
  formData.append('file', file.value)
  formData.append('seller_id', sellerId)

  try {
    const response = await fetch('http://localhost:8000/api/import/excel', {
      method: 'POST',
      body: formData
    })

    const data = await response.json()

    if (response.ok) {
      message.value = data.message || '导入成功'
      messageType.value = 'success'
      importResult.value = {
        imported_count: data.imported_count || 0,
        skipped_count: data.skipped_count || 0,
        errors: data.errors || []
      }
      file.value = null
      const fileInput = document.getElementById('file-input') as HTMLInputElement
      if (fileInput) {
        fileInput.value = ''
      }
    } else {
      message.value = data.detail || '导入失败'
      messageType.value = 'error'
    }
  } catch (error) {
    message.value = '网络错误，请稍后重试'
    messageType.value = 'error'
  } finally {
    uploading.value = false
  }
}

const goBack = () => {
  router.push('/my-books')
}
</script>

<template>
  <div class="import-container">
    <div class="import-card">
      <div class="header">
        <h1>Excel导入书籍</h1>
        <button class="back-btn" @click="goBack">返回</button>
      </div>

      <div class="upload-section">
        <div class="file-input-wrapper">
          <input
            id="file-input"
            type="file"
            accept=".xlsx,.xls"
            @change="handleFileChange"
            class="file-input"
          />
          <label for="file-input" class="file-label">
            <span class="file-icon">📁</span>
            <span class="file-text">{{ file ? file.name : '点击选择Excel文件' }}</span>
          </label>
        </div>

        <button
          class="upload-btn"
          @click="handleUpload"
          :disabled="uploading || !file"
        >
          {{ uploading ? '导入中...' : '开始导入' }}
        </button>
      </div>

      <div v-if="message" :class="['message', messageType]">
        {{ message }}
      </div>

      <div v-if="importResult" class="result-section">
        <h3>导入结果</h3>
        <div class="result-stats">
          <div class="stat-item success">
            <span class="stat-label">成功导入:</span>
            <span class="stat-value">{{ importResult.imported_count }} 本</span>
          </div>
          <div class="stat-item warning">
            <span class="stat-label">跳过:</span>
            <span class="stat-value">{{ importResult.skipped_count }} 行</span>
          </div>
        </div>
        <div v-if="importResult.errors.length > 0" class="errors-section">
          <h4>错误详情:</h4>
          <ul class="error-list">
            <li v-for="(error, index) in importResult.errors" :key="index">
              {{ error }}
            </li>
          </ul>
        </div>
      </div>

      <div class="format-guide">
        <h3>文件格式说明</h3>
        <p>Excel文件应包含以下列:</p>
        <ul>
          <li><strong>教材名称</strong> (必需) - 书籍标题</li>
          <li><strong>作者</strong> (必需) - 书籍作者</li>
          <li><strong>参考定价</strong> (必需) - 书籍价格</li>
          <li><strong>教材编码</strong> (可选) - ISBN编号</li>
          <li><strong>出版社</strong> (可选) - 出版社名称</li>
          <li><strong>备注</strong> (可选) - 书籍描述</li>
        </ul>
      </div>
    </div>
  </div>
</template>

<style scoped>
.import-container {
  padding: 20px;
  max-width: 800px;
  margin: 0 auto;
}

.import-card {
  background: white;
  border-radius: 10px;
  padding: 30px;
  box-shadow: 0 2px 10px rgba(0, 0, 0, 0.1);
}

.header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 30px;
}

.header h1 {
  margin: 0;
  color: #333;
  font-size: 24px;
}

.back-btn {
  padding: 8px 16px;
  background: #f0f0f0;
  border: none;
  border-radius: 5px;
  cursor: pointer;
  font-size: 14px;
}

.back-btn:hover {
  background: #e0e0e0;
}

.upload-section {
  margin-bottom: 20px;
}

.file-input-wrapper {
  margin-bottom: 20px;
}

.file-input {
  display: none;
}

.file-label {
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  padding: 40px;
  border: 2px dashed #ddd;
  border-radius: 10px;
  cursor: pointer;
  transition: all 0.3s;
}

.file-label:hover {
  border-color: #f5576c;
  background: #fff5f5;
}

.file-icon {
  font-size: 48px;
  margin-bottom: 10px;
}

.file-text {
  color: #666;
  font-size: 16px;
}

.upload-btn {
  width: 100%;
  padding: 15px;
  background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);
  color: white;
  border: none;
  border-radius: 5px;
  font-size: 16px;
  cursor: pointer;
  transition: transform 0.2s;
}

.upload-btn:hover:not(:disabled) {
  transform: translateY(-2px);
}

.upload-btn:disabled {
  opacity: 0.6;
  cursor: not-allowed;
}

.message {
  padding: 15px;
  border-radius: 5px;
  margin-bottom: 20px;
  text-align: center;
}

.message.success {
  background: #d4edda;
  color: #155724;
}

.message.error {
  background: #f8d7da;
  color: #721c24;
}

.result-section {
  background: #f8f9fa;
  padding: 20px;
  border-radius: 10px;
  margin-bottom: 20px;
}

.result-section h3 {
  margin: 0 0 15px 0;
  color: #333;
}

.result-stats {
  display: flex;
  gap: 20px;
  margin-bottom: 15px;
}

.stat-item {
  flex: 1;
  padding: 15px;
  background: white;
  border-radius: 5px;
  text-align: center;
}

.stat-item.success {
  border-left: 4px solid #28a745;
}

.stat-item.warning {
  border-left: 4px solid #ffc107;
}

.stat-label {
  display: block;
  color: #666;
  font-size: 14px;
  margin-bottom: 5px;
}

.stat-value {
  display: block;
  color: #333;
  font-size: 24px;
  font-weight: bold;
}

.errors-section {
  margin-top: 15px;
}

.errors-section h4 {
  margin: 0 0 10px 0;
  color: #666;
  font-size: 14px;
}

.error-list {
  margin: 0;
  padding-left: 20px;
  color: #dc3545;
  font-size: 14px;
}

.error-list li {
  margin-bottom: 5px;
}

.format-guide {
  background: #e7f3ff;
  padding: 20px;
  border-radius: 10px;
}

.format-guide h3 {
  margin: 0 0 10px 0;
  color: #0056b3;
  font-size: 16px;
}

.format-guide p {
  margin: 0 0 10px 0;
  color: #666;
}

.format-guide ul {
  margin: 0;
  padding-left: 20px;
}

.format-guide li {
  margin-bottom: 5px;
  color: #333;
  font-size: 14px;
}
</style>
