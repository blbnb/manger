<script setup lang="ts">
import { ref, onMounted } from 'vue'
import { useRouter } from 'vue-router'

const router = useRouter()
const books = ref<any[]>([])
const loading = ref(false)
const searchKeyword = ref('')
const currentPage = ref(1)
const pageSize = ref(100)
const totalBooks = ref(0)

const fetchBooks = async () => {
  loading.value = true
  try {
    const token = localStorage.getItem('token')
    const userId = localStorage.getItem('userId')
    const headers = {
      'Content-Type': 'application/json'
    }
    
    if (token) {
      headers['Authorization'] = `Bearer ${token}`
    }
    
    let url = `http://localhost:8000/api/books/?seller_id=${userId}&page=${currentPage.value}&pageSize=${pageSize.value}`
    
    if (searchKeyword.value) {
      url += `&keyword=${encodeURIComponent(searchKeyword.value)}`
    }
    
    const response = await fetch(url, { headers })
    
    if (response.ok) {
      const data = await response.json()
      books.value = data
      totalBooks.value = data.length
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

const handleEdit = (bookId: number) => {
  router.push(`/edit-book/${bookId}`)
}

const handleDelete = async (bookId: number) => {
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

const getStatusText = (status: number) => {
  switch (status) {
    case 1:
      return '在售'
    case 2:
      return '已售出'
    case 3:
      return '下架'
    default:
      return '未知'
  }
}

const getStatusClass = (status: number) => {
  switch (status) {
    case 1:
      return 'status-available'
    case 2:
      return 'status-sold'
    case 3:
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
  <div class="my-books">
    <div class="header">
      <h1>我的图书 (共 {{ books.length }} 本)</h1>
      <div class="header-actions">
        <button @click="router.push('/import-books')" class="import-btn">📥 Excel导入</button>
        <button @click="router.push('/add-book')" class="add-btn">➕ 添加图书</button>
        <button @click="router.push('/')" class="back-btn">返回首页</button>
      </div>
    </div>
    
    <div class="search-bar">
      <input 
        v-model="searchKeyword" 
        type="text" 
        placeholder="搜索图书名称、作者或ISBN"
        @keyup.enter="handleSearch"
      />
      <button @click="handleSearch" class="search-btn">搜索</button>
    </div>
    
    <div v-if="loading" class="loading">加载中...</div>
    
    <div v-else class="books-grid">
      <div v-for="book in books" :key="book.book_id" class="book-card">
        <div class="book-image">
          <img v-if="book.book_cover" :src="book.book_cover" :alt="book.book_title" />
          <div v-else class="placeholder">📚</div>
        </div>
        <div class="book-info">
          <h3>{{ book.book_title }}</h3>
          <p class="author">{{ book.author }}</p>
          <div class="price-row">
            <span class="original-price">原价: ¥{{ book.original_price }}</span>
            <span class="selling-price">¥{{ book.selling_price }}</span>
          </div>
          <div class="meta">
            <span :class="['status-badge', getStatusClass(book.book_status)]">
              {{ getStatusText(book.book_status) }}
            </span>
            <span class="views">👁️ {{ book.view_count }}</span>
          </div>
          <div class="actions">
            <button @click="handleEdit(book.book_id)" class="edit-btn">编辑</button>
            <button @click="handleDelete(book.book_id)" class="delete-btn">删除</button>
          </div>
        </div>
      </div>
      
      <div v-if="books.length === 0" class="empty">
        暂无图书数据
      </div>
    </div>
  </div>
</template>

<style scoped>
.my-books {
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

.header-actions {
  display: flex;
  gap: 10px;
}

.import-btn {
  padding: 10px 20px;
  background: #28a745;
  color: white;
  border: none;
  border-radius: 5px;
  cursor: pointer;
}

.import-btn:hover {
  background: #218838;
}

.add-btn {
  padding: 10px 20px;
  background: #667eea;
  color: white;
  border: none;
  border-radius: 5px;
  cursor: pointer;
}

.add-btn:hover {
  background: #5568d3;
}

.back-btn {
  padding: 10px 20px;
  background: #f5576c;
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

.search-btn {
  padding: 12px 30px;
  background: #f5576c;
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

.books-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(300px, 1fr));
  gap: 20px;
}

.book-card {
  background: white;
  border-radius: 10px;
  overflow: hidden;
  box-shadow: 0 2px 10px rgba(0, 0, 0, 0.1);
  transition: transform 0.3s;
}

.book-card:hover {
  transform: translateY(-5px);
}

.book-image {
  width: 100%;
  height: 200px;
  background: #f8f9fa;
  display: flex;
  align-items: center;
  justify-content: center;
  overflow: hidden;
}

.book-image img {
  width: 100%;
  height: 100%;
  object-fit: cover;
}

.placeholder {
  font-size: 64px;
  color: #ccc;
}

.book-info {
  padding: 20px;
}

.book-info h3 {
  color: #333;
  margin-bottom: 8px;
  font-size: 16px;
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;
}

.author {
  color: #666;
  font-size: 14px;
  margin-bottom: 12px;
}

.price-row {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 12px;
}

.original-price {
  color: #999;
  font-size: 14px;
  text-decoration: line-through;
}

.selling-price {
  color: #f5576c;
  font-size: 24px;
  font-weight: bold;
}

.meta {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 15px;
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

.views {
  color: #666;
  font-size: 12px;
}

.actions {
  display: flex;
  gap: 10px;
}

.edit-btn {
  flex: 1;
  padding: 8px;
  background: #667eea;
  color: white;
  border: none;
  border-radius: 5px;
  cursor: pointer;
  font-size: 14px;
}

.edit-btn:hover {
  background: #5568d3;
}

.delete-btn {
  flex: 1;
  padding: 8px;
  background: #ff4757;
  color: white;
  border: none;
  border-radius: 5px;
  cursor: pointer;
  font-size: 14px;
}

.delete-btn:hover {
  background: #ff6b81;
}

.empty {
  grid-column: 1 / -1;
  text-align: center;
  padding: 40px;
  color: #666;
}
</style>
