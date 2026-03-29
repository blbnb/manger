<script setup lang="ts">
import { ref, onMounted } from 'vue'
import { useRouter } from 'vue-router'

const router = useRouter()
const stats = ref({
  totalBooks: 0,
  totalUsers: 0,
  totalOrders: 0,
  activeBooks: 0,
  totalSellers: 0,
  businessBooks: 0,
  businessOrders: 0
})

const handleLogout = () => {
  localStorage.removeItem('isLoggedIn')
  localStorage.removeItem('token')
  router.push('/login')
}

const fetchStats = async () => {
  try {
    const token = localStorage.getItem('token')
    const headers: Record<string, string> = {
      'Content-Type': 'application/json'
    }
    
    if (token) {
      headers['Authorization'] = `Bearer ${token}`
    }
    
    const [booksRes, usersRes, ordersRes, businessStatsRes] = await Promise.all([
      fetch('http://localhost:8000/api/books/?page=1&pageSize=1', { headers }),
      fetch('http://localhost:8000/api/users/?page=1&pageSize=1', { headers }),
      fetch('http://localhost:8000/api/orders/?page=1&pageSize=1', { headers }),
      fetch('http://localhost:8000/api/users/business/stats', { headers })
    ])
    
    if (booksRes.ok) {
      const booksData = await booksRes.json()
      stats.value.totalBooks = booksData.length
      stats.value.activeBooks = booksData.filter((b: any) => b.status === '在售').length
    }
    
    if (usersRes.ok) {
      const usersData = await usersRes.json()
      stats.value.totalUsers = usersData.length
    }
    
    if (ordersRes.ok) {
      const ordersData = await ordersRes.json()
      stats.value.totalOrders = ordersData.length
    }
    
    if (businessStatsRes.ok) {
      const businessStats = await businessStatsRes.json()
      stats.value.totalSellers = businessStats.total_sellers
      stats.value.businessBooks = businessStats.total_books
      stats.value.businessOrders = businessStats.total_orders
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
      <h1>书店管理系统</h1>
      <button @click="handleLogout" class="logout-btn">退出登录</button>
    </header>
    
    <div class="stats-grid">
      <div class="stat-card">
        <div class="stat-icon">📚</div>
        <div class="stat-info">
          <h3>{{ stats.totalBooks }}</h3>
          <p>总图书数</p>
        </div>
      </div>
      
      <div class="stat-card">
        <div class="stat-icon">👥</div>
        <div class="stat-info">
          <h3>{{ stats.totalUsers }}</h3>
          <p>总用户数</p>
        </div>
      </div>
      
      <div class="stat-card">
        <div class="stat-icon">📦</div>
        <div class="stat-info">
          <h3>{{ stats.totalOrders }}</h3>
          <p>总订单数</p>
        </div>
      </div>
      
      <div class="stat-card">
        <div class="stat-icon">✅</div>
        <div class="stat-info">
          <h3>{{ stats.activeBooks }}</h3>
          <p>在售图书</p>
        </div>
      </div>
      
      <div class="stat-card business-card">
        <div class="stat-icon">🏪</div>
        <div class="stat-info">
          <h3>{{ stats.totalSellers }}</h3>
          <p>商家数量</p>
        </div>
      </div>
      
      <div class="stat-card business-card">
        <div class="stat-icon">📖</div>
        <div class="stat-info">
          <h3>{{ stats.businessBooks }}</h3>
          <p>商家图书</p>
        </div>
      </div>
      
      <div class="stat-card business-card">
        <div class="stat-icon">🛒</div>
        <div class="stat-info">
          <h3>{{ stats.businessOrders }}</h3>
          <p>商家订单</p>
        </div>
      </div>
    </div>
    
    <div class="quick-actions">
      <h2>快捷操作</h2>
      <div class="action-buttons">
        <router-link to="/books" class="action-btn">
          <span>📚</span>
          <span>图书管理</span>
        </router-link>
        <router-link to="/users" class="action-btn">
          <span>👥</span>
          <span>用户管理</span>
        </router-link>
        <router-link to="/orders" class="action-btn">
          <span>📦</span>
          <span>订单管理</span>
        </router-link>
        <router-link to="/sellers" class="action-btn seller-btn">
          <span>🏪</span>
          <span>商家管理</span>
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
  background: #667eea;
  color: white;
  transform: translateY(-2px);
}

.action-btn.seller-btn {
  background: #f0f7ff;
  border: 2px solid #667eea;
}

.action-btn.seller-btn:hover {
  background: #667eea;
  color: white;
}

.action-btn span:first-child {
  font-size: 32px;
}

.action-btn span:last-child {
  font-size: 16px;
  font-weight: 500;
}

.stat-card.business-card {
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  color: white;
}

.stat-card.business-card .stat-info p {
  color: rgba(255, 255, 255, 0.8);
}
</style>
