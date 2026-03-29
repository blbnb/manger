<script setup lang="ts">
import { ref, onMounted } from 'vue'
import { useRouter } from 'vue-router'

const router = useRouter()
const books = ref<any[]>([])
const loading = ref(false)
const currentPage = ref(1)
const pageSize = ref(10)
const total = ref(0)
const searchKeyword = ref('')
const selectedStatus = ref('')

const fetchBooks = async () => {
  loading.value = true
  try {
    const token = localStorage.getItem('token')
    const headers = {
      'Content-Type': 'application/json'
    }
    
    if (token) {
      headers['Authorization'] = `Bearer ${token}`
    }
    
    let url = `http://localhost:8000/api/books/?page=${currentPage.value}&pageSize=${pageSize.value}`
    
    if (searchKeyword.value) {
      url += `&keyword=${encodeURIComponent(searchKeyword.value)}`
    }
    
    if (selectedStatus.value) {
      url += `&status=${encodeURIComponent(selectedStatus.value)}`
    }
    
    const response = await fetch(url, { headers })
    
    if (response.ok) {
      const data = await response.json()
      books.value = data
      total.value = data.length
    }
  } catch (error) {
    console.error('获取图书列表失败:', error)
  } finally {
    loading.value = false
  }
}

const handleSearch = () => {
  currentPage.value = 1
  fetchBooks()
}

const handleDelete = async (bookId: string) => {
  if (!confirm('确定要删除这本书吗？')) return
  
  try {
    const token = localStorage.getItem('token')
    const headers = {
      'Content-Type': 'application/json'
    }
    
    if (token) {
      headers['Authorization'] = `Bearer ${token}`
    }
    
    const response = await fetch(`http://localhost:8000/api/books/${bookId}`, {
      method: 'DELETE',
      headers
    })
    
    if (response.ok) {
      alert('删除成功')
      fetchBooks()
    }
  } catch (error) {
    console.error('删除失败:', error)
    alert('删除失败')
  }
}

const getStatusClass = (status: string) => {
  switch (status) {
    case '在售':
      return 'status-available'
    case '已售出':
      return 'status-sold'
    case '下架':
      return 'status-offline'
    default:
      return ''
  }
}

onMounted(() => {
  fetchBooks()
})
</script>

<template>
  <div class="books-management">
    <div class="header">
      <h1>图书管理</h1>
      <button @click="router.push('/')" class="back-btn">返回首页</button>
    </div>
    
    <div class="search-bar">
      <input 
        v-model="searchKeyword" 
        type="text" 
        placeholder="搜索图书名称、作者或ISBN"
        @keyup.enter="handleSearch"
      />
      <select v-model="selectedStatus" @change="handleSearch">
        <option value="">全部状态</option>
        <option value="在售">在售</option>
        <option value="已售出">已售出</option>
        <option value="下架">下架</option>
      </select>
      <button @click="handleSearch" class="search-btn">搜索</button>
    </div>
    
    <div v-if="loading" class="loading">加载中...</div>
    
    <div v-else class="books-table">
      <table>
        <thead>
          <tr>
            <th>图书名称</th>
            <th>作者</th>
            <th>价格</th>
            <th>分类</th>
            <th>状态</th>
            <th>浏览量</th>
            <th>操作</th>
          </tr>
        </thead>
        <tbody>
          <tr v-for="book in books" :key="book.id">
            <td>{{ book.title }}</td>
            <td>{{ book.author }}</td>
            <td>¥{{ book.price }}</td>
            <td>{{ book.category || '-' }}</td>
            <td>
              <span :class="['status-badge', getStatusClass(book.status)]">
                {{ book.status }}
              </span>
            </td>
            <td>{{ book.viewCount }}</td>
            <td>
              <button @click="handleDelete(book.id)" class="delete-btn">删除</button>
            </td>
          </tr>
        </tbody>
      </table>
      
      <div v-if="books.length === 0" class="empty">
        暂无图书数据
      </div>
    </div>
  </div>
</template>

<style scoped>
.books-management {
  padding: 20px;
  max-width: 1400px;
  margin: 0 auto;
}

.header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 20px;
}

h1 {
  color: #333;
}

.back-btn {
  padding: 10px 20px;
  background: #667eea;
  color: white;
  border: none;
  border-radius: 5px;
  cursor: pointer;
}

.search-bar {
  display: flex;
  gap: 10px;
  margin-bottom: 20px;
  background: white;
  padding: 20px;
  border-radius: 10px;
  box-shadow: 0 2px 10px rgba(0, 0, 0, 0.1);
}

.search-bar input {
  flex: 1;
  padding: 12px;
  border: 1px solid #ddd;
  border-radius: 5px;
  font-size: 14px;
}

.search-bar select {
  padding: 12px;
  border: 1px solid #ddd;
  border-radius: 5px;
  font-size: 14px;
  min-width: 120px;
}

.search-btn {
  padding: 12px 30px;
  background: #667eea;
  color: white;
  border: none;
  border-radius: 5px;
  cursor: pointer;
  font-size: 14px;
}

.loading {
  text-align: center;
  padding: 40px;
  color: #666;
}

.books-table {
  background: white;
  border-radius: 10px;
  box-shadow: 0 2px 10px rgba(0, 0, 0, 0.1);
  overflow-x: auto;
}

table {
  width: 100%;
  border-collapse: collapse;
}

thead {
  background: #f8f9fa;
}

th {
  padding: 15px;
  text-align: left;
  font-weight: 600;
  color: #333;
  border-bottom: 2px solid #dee2e6;
}

td {
  padding: 15px;
  border-bottom: 1px solid #dee2e6;
}

tr:hover {
  background: #f8f9fa;
}

.status-badge {
  padding: 4px 12px;
  border-radius: 12px;
  font-size: 12px;
  font-weight: 500;
}

.status-available {
  background: #d4edda;
  color: #155724;
}

.status-sold {
  background: #fff3cd;
  color: #856404;
}

.status-offline {
  background: #f8d7da;
  color: #721c24;
}

.delete-btn {
  padding: 6px 12px;
  background: #ff4757;
  color: white;
  border: none;
  border-radius: 4px;
  cursor: pointer;
  font-size: 12px;
}

.delete-btn:hover {
  background: #ff6b81;
}

.empty {
  text-align: center;
  padding: 40px;
  color: #666;
}
</style>
