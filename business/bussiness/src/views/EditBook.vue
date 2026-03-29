<script setup lang="ts">
import { ref, onMounted } from 'vue'
import { useRouter, useRoute } from 'vue-router'

const router = useRouter()
const route = useRoute()
const loading = ref(false)
const saving = ref(false)
const bookId = route.params.id as string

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

const statuses = [
  '在售',
  '已售出',
  '下架'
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
  condition: '八成新',
  status: '在售'
})

const fetchBook = async () => {
  loading.value = true
  try {
    const token = localStorage.getItem('token')
    const headers: Record<string, string> = {
      'Content-Type': 'application/json'
    }
    
    if (token) {
      headers['Authorization'] = `Bearer ${token}`
    }
    
    const response = await fetch(`http://localhost:3000/api/book/detail/${bookId}`, { headers })
    
    if (response.ok) {
      const result = await response.json()
      const data = result.data
      formData.value = {
        title: data.title,
        author: data.author,
        ISBN: data.ISBN || '',
        image: data.image || '',
        price: data.price.toString(),
        originalPrice: data.originalPrice ? data.originalPrice.toString() : '',
        category: data.category || '',
        college: data.college || '',
        description: data.description || '',
        condition: data.condition || '八成新',
        status: data.status || '在售'
      }
    } else {
      alert('获取图书信息失败')
      router.push('/my-books')
    }
  } catch (error) {
    console.error('获取图书信息失败:', error)
    alert('获取图书信息失败')
    router.push('/my-books')
  } finally {
    loading.value = false
  }
}

const handleSubmit = async () => {
  if (!formData.value.title || !formData.value.author || !formData.value.price) {
    alert('请填写必填项')
    return
  }
  
  saving.value = true
  
  try {
    const token = localStorage.getItem('token')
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
      condition: formData.value.condition,
      status: formData.value.status
    }
    
    const response = await fetch(`http://localhost:3000/api/book/update/${bookId}`, {
      method: 'PUT',
      headers,
      body: JSON.stringify(bookData)
    })
    
    if (response.ok) {
      alert('保存成功')
      router.push('/my-books')
    } else {
      const error = await response.json()
      alert('保存失败: ' + (error.message || '未知错误'))
    }
  } catch (error) {
    console.error('保存失败:', error)
    alert('保存失败，请稍后重试')
  } finally {
    saving.value = false
  }
}

onMounted(() => {
  fetchBook()
})
</script>

<template>
  <div class="edit-book">
    <div class="header">
      <h1>编辑图书</h1>
      <button @click="router.push('/my-books')" class="back-btn">返回</button>
    </div>
    
    <div v-if="loading" class="loading">加载中...</div>
    
    <div v-else class="form-container">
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
          
          <div class="form-group">
            <label>状态</label>
            <select v-model="formData.status">
              <option v-for="status in statuses" :key="status" :value="status">
                {{ status }}
              </option>
            </select>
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
          <button type="submit" :disabled="saving" class="submit-btn">
            {{ saving ? '保存中...' : '保存' }}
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
.edit-book {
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

.loading {
  text-align: center;
  padding: 40px;
  color: #666;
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
