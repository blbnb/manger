<script setup lang="ts">
import { ref } from 'vue'
import { useRouter } from 'vue-router'

const router = useRouter()
const loading = ref(false)

const colleges = [
  '计算机学院',
  '信息工程学院',
  '机械工程学院',
  '电气工程学院',
  '土木工程学院',
  '化学工程学院',
  '经济管理学院',
  '外国语学院',
  '艺术设计学院',
  '理学院',
  '文法学院',
  '马克思主义学院',
  '体育学院',
  '医学院',
  '其他'
]

const conditions = [
  '全新',
  '九成新',
  '八成新',
  '七成新',
  '六成新'
]

const formData = ref({
  title: '',
  author: '',
  ISBN: '',
  image: '',
  price: '',
  originalPrice: '',
  category: '',
  college: '',
  description: '',
  condition: '八成新'
})

const handleSubmit = async () => {
  if (!formData.value.title || !formData.value.author || !formData.value.price) {
    alert('请填写必填项')
    return
  }
  
  loading.value = true
  
  try {
    const token = localStorage.getItem('token')
    const userId = localStorage.getItem('userId')
    const headers: Record<string, string> = {
      'Content-Type': 'application/json'
    }
    
    if (token) {
      headers['Authorization'] = `Bearer ${token}`
    }
    
    const bookData = {
      title: formData.value.title,
      author: formData.value.author,
      ISBN: formData.value.ISBN || null,
      image: formData.value.image || null,
      price: parseFloat(formData.value.price),
      originalPrice: formData.value.originalPrice ? parseFloat(formData.value.originalPrice) : null,
      category: formData.value.category || null,
      college: formData.value.college || null,
      description: formData.value.description || null,
      condition: formData.value.condition
    }
    
    const response = await fetch('http://localhost:3000/api/book/publish', {
      method: 'POST',
      headers,
      body: JSON.stringify(bookData)
    })
    
    if (response.ok) {
      alert('发布成功')
      router.push('/my-books')
    } else {
      const error = await response.json()
      alert('发布失败: ' + (error.message || '未知错误'))
    }
  } catch (error) {
    console.error('发布失败:', error)
    alert('发布失败，请稍后重试')
  } finally {
    loading.value = false
  }
}
</script>

<template>
  <div class="add-book">
    <div class="header">
      <h1>发布图书</h1>
      <button @click="router.push('/my-books')" class="back-btn">返回</button>
    </div>
    
    <div class="form-container">
      <form @submit.prevent="handleSubmit">
        <div class="form-section">
          <h2>基本信息</h2>
          <div class="form-group">
            <label>图书名称 *</label>
            <input 
              v-model="formData.title" 
              type="text" 
              placeholder="请输入图书名称"
              required
            />
          </div>
          
          <div class="form-group">
            <label>作者 *</label>
            <input 
              v-model="formData.author" 
              type="text" 
              placeholder="请输入作者"
              required
            />
          </div>
          
          <div class="form-group">
            <label>ISBN</label>
            <input 
              v-model="formData.ISBN" 
              type="text" 
              placeholder="请输入ISBN"
            />
          </div>
          
          <div class="form-group">
            <label>封面图片URL</label>
            <input 
              v-model="formData.image" 
              type="text" 
              placeholder="请输入图片URL"
            />
          </div>
        </div>
        
        <div class="form-section">
          <h2>价格信息</h2>
          <div class="form-row">
            <div class="form-group half">
              <label>原价</label>
              <input 
                v-model="formData.originalPrice" 
                type="number" 
                step="0.01"
                placeholder="请输入原价"
              />
            </div>
            
            <div class="form-group half">
              <label>现价（售价）*</label>
              <input 
                v-model="formData.price" 
                type="number" 
                step="0.01"
                placeholder="请输入售价"
                required
              />
            </div>
          </div>
          
          <div class="form-group">
            <label>新旧程度</label>
            <select v-model="formData.condition">
              <option v-for="cond in conditions" :key="cond" :value="cond">
                {{ cond }}
              </option>
            </select>
          </div>
        </div>
        
        <div class="form-section">
          <h2>分类信息</h2>
          <div class="form-row">
            <div class="form-group half">
              <label>分类</label>
              <input 
                v-model="formData.category" 
                type="text" 
                placeholder="请输入分类"
              />
            </div>
            
            <div class="form-group half">
              <label>学院标签</label>
              <select v-model="formData.college">
                <option value="">请选择学院</option>
                <option v-for="college in colleges" :key="college" :value="college">
                  {{ college }}
                </option>
              </select>
            </div>
          </div>
        </div>
        
        <div class="form-section">
          <h2>详细描述</h2>
          <div class="form-group">
            <label>描述</label>
            <textarea 
              v-model="formData.description" 
              placeholder="请输入图书描述"
              rows="5"
            ></textarea>
          </div>
        </div>
        
        <div class="form-actions">
          <button type="submit" :disabled="loading" class="submit-btn">
            {{ loading ? '发布中...' : '发布图书' }}
          </button>
          <button type="button" @click="router.push('/my-books')" class="cancel-btn">
            取消
          </button>
        </div>
      </form>
    </div>
  </div>
</template>

<style scoped>
.add-book {
  padding: 20px;
  max-width: 800px;
  margin: 0 auto;
}

.header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 30px;
}

h1 {
  color: #333;
}

.back-btn {
  padding: 10px 20px;
  background: #f5576c;
  color: white;
  border: none;
  border-radius: 5px;
  cursor: pointer;
}

.form-container {
  background: white;
  padding: 30px;
  border-radius: 10px;
  box-shadow: 0 2px 10px rgba(0, 0, 0, 0.1);
}

.form-section {
  margin-bottom: 30px;
}

.form-section h2 {
  color: #333;
  margin-bottom: 20px;
  padding-bottom: 10px;
  border-bottom: 2px solid #f5576c;
}

.form-group {
  margin-bottom: 20px;
}

.form-row {
  display: flex;
  gap: 20px;
}

.form-group.half {
  flex: 1;
}

label {
  display: block;
  margin-bottom: 8px;
  color: #333;
  font-weight: 500;
}

input,
select,
textarea {
  width: 100%;
  padding: 12px;
  border: 1px solid #ddd;
  border-radius: 5px;
  font-size: 14px;
  font-family: inherit;
}

input:focus,
select:focus,
textarea:focus {
  outline: none;
  border-color: #f5576c;
}

textarea {
  resize: vertical;
}

.form-actions {
  display: flex;
  gap: 15px;
  margin-top: 30px;
}

.submit-btn {
  flex: 1;
  padding: 12px;
  background: #f5576c;
  color: white;
  border: none;
  border-radius: 5px;
  font-size: 16px;
  cursor: pointer;
  transition: background 0.3s;
}

.submit-btn:hover:not(:disabled) {
  background: #e6496a;
}

.submit-btn:disabled {
  opacity: 0.6;
  cursor: not-allowed;
}

.cancel-btn {
  flex: 1;
  padding: 12px;
  background: #6c757d;
  color: white;
  border: none;
  border-radius: 5px;
  font-size: 16px;
  cursor: pointer;
  transition: background 0.3s;
}

.cancel-btn:hover {
  background: #5a6268;
}
</style>
