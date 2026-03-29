<script setup lang="ts">
import { ref, onMounted } from 'vue'
import { useRouter } from 'vue-router'

const router = useRouter()
const stats = ref({
  totalBooks: 0,
  soldBooks: 0,
  availableBooks: 0,
  totalRevenue: 0
})

const handleLogout = () => {
  localStorage.removeItem('isLoggedIn')
  localStorage.removeItem('token')
  localStorage.removeItem('userId')
  router.push('/login')
}

const fetchStats = async () => {
  try {
    const token = localStorage.getItem('token')
    const userId = localStorage.getItem('userId')
    const headers: Record<string, string> = {
      'Content-Type': 'application/json'
    }
    
    if (token) {
      headers['Authorization'] = `Bearer ${token}`
    }
    
    const booksRes = await fetch(`http://localhost:8000/api/books/?seller_id=${userId}&pageSize=1000`, { headers })
    
    if (booksRes.ok) {
      const booksData = await booksRes.json()
      stats.value.totalBooks = booksData.length
      stats.value.soldBooks = booksData.filter((b: any) => b.book_status === 2).length
      stats.value.availableBooks = booksData.filter((b: any) => b.book_status === 1).length
      stats.value.totalRevenue = booksData
        .filter((b: any) => b.book_status === 2)
        .reduce((sum: number, b: any) => sum + parseFloat(b.selling_price || 0), 0)
    }
  } catch (error) {
    console.error('获取统计数据失败:', error)
  }
}

onMounted(() => {
  fetchStats()
})
</script>

<template>
  <div class="dashboard">
    <header class="header">
      <h1>书店商家平台</h1>
      <button @click="handleLogout" class="logout-btn">退出登录</button>
    </header>
    
    <div class="stats-grid">
      <div class="stat-card">
        <div class="stat-icon">📚</div>
        <div class="stat-info">
          <h3>{{ stats.totalBooks }}</h3>
          <p>我的图书</p>
        </div>
      </div>
      
      <div class="stat-card">
        <div class="stat-icon">✅</div>
        <div class="stat-info">
          <h3>{{ stats.availableBooks }}</h3>
          <p>在售中</p>
        </div>
      </div>
      
      <div class="stat-card">
        <div class="stat-icon">💰</div>
        <div class="stat-info">
          <h3>{{ stats.soldBooks }}</h3>
          <p>已售出</p>
        </div>
      </div>
      
      <div class="stat-card">
        <div class="stat-icon">💵</div>
        <div class="stat-info">
          <h3>¥{{ stats.totalRevenue.toFixed(2) }}</h3>
          <p>总收入</p>
        </div>
      </div>
    </div>
    
    <div class="quick-actions">
      <h2>快捷操作</h2>
      <div class="action-buttons">
        <router-link to="/my-books" class="action-btn">
          <span>📚</span>
          <span>我的图书</span>
        </router-link>
        <router-link to="/add-book" class="action-btn">
          <span>➕</span>
          <span>发布图书</span>
        </router-link>
        <router-link to="/import-books" class="action-btn">
          <span>📥</span>
          <span>Excel导入</span>
        </router-link>
      </div>
    </div>
  </div>
</template>

<style scoped>
.dashboard {
  padding: 20px;
  max-width: 1200px;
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

.logout-btn {
  padding: 10px 20px;
  background: #ff4757;
  color: white;
  border: none;
  border-radius: 5px;
  cursor: pointer;
  transition: background 0.3s;
}

.logout-btn:hover {
  background: #ff6b81;
}

.stats-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
  gap: 20px;
  margin-bottom: 30px;
}

.stat-card {
  background: white;
  padding: 25px;
  border-radius: 10px;
  box-shadow: 0 2px 10px rgba(0, 0, 0, 0.1);
  display: flex;
  align-items: center;
  gap: 20px;
}

.stat-icon {
  font-size: 48px;
}

.stat-info h3 {
  font-size: 32px;
  color: #333;
  margin-bottom: 5px;
}

.stat-info p {
  color: #666;
  font-size: 14px;
}

.quick-actions {
  background: white;
  padding: 25px;
  border-radius: 10px;
  box-shadow: 0 2px 10px rgba(0, 0, 0, 0.1);
}

.quick-actions h2 {
  color: #333;
  margin-bottom: 20px;
}

.action-buttons {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
  gap: 15px;
}

.action-btn {
  display: flex;
  flex-direction: column;
  align-items: center;
  padding: 20px;
  background: #f8f9fa;
  border-radius: 8px;
  text-decoration: none;
  color: #333;
  transition: all 0.3s;
  gap: 10px;
}

.action-btn:hover {
  background: #f5576c;
  color: white;
  transform: translateY(-2px);
}

.action-btn span:first-child {
  font-size: 32px;
}

.action-btn span:last-child {
  font-size: 16px;
  font-weight: 500;
}
</style>
