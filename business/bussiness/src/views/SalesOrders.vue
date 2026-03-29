<script setup lang="ts">
import { ref, onMounted } from 'vue'
import { useRouter } from 'vue-router'

const router = useRouter()
const orders = ref<any[]>([])
const loading = ref(false)
const selectedStatus = ref('')

const fetchOrders = async () => {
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
    
    let url = `http://localhost:8000/api/orders/?sellerId=${userId}`
    
    if (selectedStatus.value) {
      url += `&status=${encodeURIComponent(selectedStatus.value)}`
    }
    
    const response = await fetch(url, { headers })
    
    if (response.ok) {
      const data = await response.json()
      orders.value = data
    }
  } catch (error) {
    console.error('获取订单列表失败:', error)
  } finally {
    loading.value = false
  }
}

const handleFilter = () => {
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
  <div class="sales-orders">
    <div class="header">
      <h1>销售订单</h1>
      <button @click="router.push('/')" class="back-btn">返回首页</button>
    </div>
    
    <div class="search-bar">
      <select v-model="selectedStatus" @change="handleFilter">
        <option value="">全部状态</option>
        <option value="pending">待支付</option>
        <option value="paid">已支付</option>
        <option value="shipped">已发货</option>
        <option value="received">已收货</option>
        <option value="completed">已完成</option>
        <option value="cancelled">已取消</option>
      </select>
      <button @click="handleFilter" class="search-btn">筛选</button>
    </div>
    
    <div v-if="loading" class="loading">加载中...</div>
    
    <div v-else class="orders-list">
      <div v-for="order in orders" :key="order.id" class="order-card">
        <div class="order-header">
          <div class="order-no">订单号: {{ order.orderNo }}</div>
          <span :class="['status-badge', getStatusClass(order.status)]">
            {{ getStatusText(order.status) }}
          </span>
        </div>
        
        <div class="order-body">
          <div class="order-info">
            <div class="info-item">
              <span class="label">买家ID:</span>
              <span class="value">{{ order.buyerId.substring(0, 8) }}...</span>
            </div>
            <div class="info-item">
              <span class="label">图书ID:</span>
              <span class="value">{{ order.bookId.substring(0, 8) }}...</span>
            </div>
            <div class="info-item">
              <span class="label">价格:</span>
              <span class="value price">¥{{ order.price }}</span>
            </div>
            <div v-if="order.contactPhone" class="info-item">
              <span class="label">联系电话:</span>
              <span class="value">{{ order.contactPhone }}</span>
            </div>
            <div v-if="order.shippingAddress" class="info-item">
              <span class="label">收货地址:</span>
              <span class="value">{{ order.shippingAddress.detailAddress }}</span>
            </div>
          </div>
          
          <div class="order-actions">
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
          </div>
        </div>
      </div>
      
      <div v-if="orders.length === 0" class="empty">
        暂无订单数据
      </div>
    </div>
  </div>
</template>

<style scoped>
.sales-orders {
  padding: 20px;
  max-width: 1200px;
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

.search-bar select {
  padding: 12px;
  border: 1px solid #ddd;
  border-radius: 5px;
  font-size: 14px;
  min-width: 120px;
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

.orders-list {
  display: flex;
  flex-direction: column;
  gap: 20px;
}

.order-card {
  background: white;
  border-radius: 10px;
  box-shadow: 0 2px 10px rgba(0, 0, 0, 0.1);
  overflow: hidden;
}

.order-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 15px 20px;
  background: #f8f9fa;
  border-bottom: 1px solid #dee2e6;
}

.order-no {
  color: #333;
  font-weight: 500;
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

.order-body {
  padding: 20px;
  display: flex;
  justify-content: space-between;
  align-items: flex-start;
  gap: 20px;
}

.order-info {
  flex: 1;
  display: flex;
  flex-direction: column;
  gap: 12px;
}

.info-item {
  display: flex;
  gap: 10px;
}

.label {
  color: #666;
  font-size: 14px;
  min-width: 80px;
}

.value {
  color: #333;
  font-size: 14px;
}

.value.price {
  color: #f5576c;
  font-weight: bold;
  font-size: 16px;
}

.order-actions {
  display: flex;
  flex-direction: column;
  gap: 10px;
}

.status-select {
  padding: 8px 12px;
  border: 1px solid #ddd;
  border-radius: 5px;
  font-size: 14px;
  cursor: pointer;
  min-width: 120px;
}

.empty {
  text-align: center;
  padding: 40px;
  color: #666;
  background: white;
  border-radius: 10px;
  box-shadow: 0 2px 10px rgba(0, 0, 0, 0.1);
}
</style>
