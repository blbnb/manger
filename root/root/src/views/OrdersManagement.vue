<script setup lang="ts">
import { ref, onMounted } from 'vue'
import { useRouter } from 'vue-router'

const router = useRouter()
const orders = ref<any[]>([])
const loading = ref(false)
const currentPage = ref(1)
const pageSize = ref(10)
const total = ref(0)
const selectedStatus = ref('')

const fetchOrders = async () => {
  loading.value = true
  try {
    const token = localStorage.getItem('token')
    const headers = {
      'Content-Type': 'application/json'
    }
    
    if (token) {
      headers['Authorization'] = `Bearer ${token}`
    }
    
    let url = `http://localhost:8000/api/orders/?page=${currentPage.value}&pageSize=${pageSize.value}`
    
    if (selectedStatus.value) {
      url += `&status=${encodeURIComponent(selectedStatus.value)}`
    }
    
    const response = await fetch(url, { headers })
    
    if (response.ok) {
      const data = await response.json()
      orders.value = data
      total.value = data.length
    }
  } catch (error) {
    console.error('获取订单列表失败:', error)
  } finally {
    loading.value = false
  }
}

const handleSearch = () => {
  currentPage.value = 1
  fetchOrders()
}

const handleUpdateStatus = async (orderId: string, newStatus: string) => {
  try {
    const token = localStorage.getItem('token')
    const headers = {
      'Content-Type': 'application/json'
    }
    
    if (token) {
      headers['Authorization'] = `Bearer ${token}`
    }
    
    const response = await fetch(`http://localhost:8000/api/orders/${orderId}`, {
      method: 'PUT',
      headers,
      body: JSON.stringify({ status: newStatus })
    })
    
    if (response.ok) {
      alert('状态更新成功')
      fetchOrders()
    }
  } catch (error) {
    console.error('更新状态失败:', error)
    alert('更新状态失败')
  }
}

const getStatusClass = (status: string) => {
  switch (status) {
    case 'pending':
      return 'status-pending'
    case 'paid':
      return 'status-paid'
    case 'shipped':
      return 'status-shipped'
    case 'received':
      return 'status-received'
    case 'completed':
      return 'status-completed'
    case 'cancelled':
      return 'status-cancelled'
    default:
      return ''
  }
}

const getStatusText = (status: string) => {
  switch (status) {
    case 'pending':
      return '待支付'
    case 'paid':
      return '已支付'
    case 'shipped':
      return '已发货'
    case 'received':
      return '已收货'
    case 'completed':
      return '已完成'
    case 'cancelled':
      return '已取消'
    default:
      return status
  }
}

onMounted(() => {
  fetchOrders()
})
</script>

<template>
  <div class="orders-management">
    <div class="header">
      <h1>订单管理</h1>
      <button @click="router.push('/')" class="back-btn">返回首页</button>
    </div>
    
    <div class="search-bar">
      <select v-model="selectedStatus" @change="handleSearch">
        <option value="">全部状态</option>
        <option value="pending">待支付</option>
        <option value="paid">已支付</option>
        <option value="shipped">已发货</option>
        <option value="received">已收货</option>
        <option value="completed">已完成</option>
        <option value="cancelled">已取消</option>
      </select>
      <button @click="handleSearch" class="search-btn">筛选</button>
    </div>
    
    <div v-if="loading" class="loading">加载中...</div>
    
    <div v-else class="orders-table">
      <table>
        <thead>
          <tr>
            <th>订单号</th>
            <th>买家ID</th>
            <th>卖家ID</th>
            <th>图书ID</th>
            <th>价格</th>
            <th>状态</th>
            <th>操作</th>
          </tr>
        </thead>
        <tbody>
          <tr v-for="order in orders" :key="order.id">
            <td>{{ order.orderNo }}</td>
            <td>{{ order.buyerId.substring(0, 8) }}...</td>
            <td>{{ order.sellerId.substring(0, 8) }}...</td>
            <td>{{ order.bookId.substring(0, 8) }}...</td>
            <td>¥{{ order.price }}</td>
            <td>
              <span :class="['status-badge', getStatusClass(order.status)]">
                {{ getStatusText(order.status) }}
              </span>
            </td>
            <td>
              <select 
                v-model="order.status" 
                @change="handleUpdateStatus(order.id, order.status)"
                class="status-select"
              >
                <option value="pending">待支付</option>
                <option value="paid">已支付</option>
                <option value="shipped">已发货</option>
                <option value="received">已收货</option>
                <option value="completed">已完成</option>
                <option value="cancelled">已取消</option>
              </select>
            </td>
          </tr>
        </tbody>
      </table>
      
      <div v-if="orders.length === 0" class="empty">
        暂无订单数据
      </div>
    </div>
  </div>
</template>

<style scoped>
.orders-management {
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

.orders-table {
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

.status-pending {
  background: #fff3cd;
  color: #856404;
}

.status-paid {
  background: #d1ecf1;
  color: #0c5460;
}

.status-shipped {
  background: #cce5ff;
  color: #004085;
}

.status-received {
  background: #d4edda;
  color: #155724;
}

.status-completed {
  background: #e2e3e5;
  color: #383d41;
}

.status-cancelled {
  background: #f8d7da;
  color: #721c24;
}

.status-select {
  padding: 6px 12px;
  border: 1px solid #ddd;
  border-radius: 4px;
  font-size: 12px;
  cursor: pointer;
}

.empty {
  text-align: center;
  padding: 40px;
  color: #666;
}
</style>
