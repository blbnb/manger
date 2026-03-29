<script setup lang="ts">
import { ref, onMounted } from 'vue'
import { useRouter } from 'vue-router'

const router = useRouter()
const users = ref<any[]>([])
const loading = ref(false)
const currentPage = ref(1)
const pageSize = ref(10)
const total = ref(0)
const searchKeyword = ref('')
const selectedLevel = ref('')

const fetchUsers = async () => {
  loading.value = true
  try {
    const token = localStorage.getItem('token')
    const headers = {
      'Content-Type': 'application/json'
    }
    
    if (token) {
      ;(headers as Record<string, string>)['Authorization'] = `Bearer ${token}`
    }
    
    let url = `http://localhost:8000/api/users/?page=${currentPage.value}&pageSize=${pageSize.value}`
    
    const response = await fetch(url, { headers })
    
    if (response.ok) {
      const data = await response.json()
      users.value = data
      total.value = data.length
    }
  } catch (error) {
    console.error('获取用户列表失败:', error)
  } finally {
    loading.value = false
  }
}

const handleSearch = () => {
  currentPage.value = 1
  fetchUsers()
}

const handleDelete = async (userId: string) => {
  if (!confirm('确定要删除这个用户吗？')) return
  
  try {
    const token = localStorage.getItem('token')
    const headers = {
      'Content-Type': 'application/json'
    }
    
    if (token) {
      ;(headers as Record<string, string>)['Authorization'] = `Bearer ${token}`
    }
    
    const response = await fetch(`http://localhost:8000/api/users/${userId}`, {
      method: 'DELETE',
      headers
    })
    
    if (response.ok) {
      alert('删除成功')
      fetchUsers()
    }
  } catch (error) {
    console.error('删除失败:', error)
    alert('删除失败')
  }
}

const getLevelClass = (level: string) => {
  switch (level) {
    case '管理员':
      return 'level-admin'
    case '商家':
      return 'level-seller'
    default:
      return 'level-user'
  }
}

onMounted(() => {
  fetchUsers()
})
</script>

<template>
  <div class="users-management">
    <div class="header">
      <h1>用户管理</h1>
      <button @click="router.push('/')" class="back-btn">返回首页</button>
    </div>
    
    <div class="search-bar">
      <input 
        v-model="searchKeyword" 
        type="text" 
        placeholder="搜索用户昵称或手机号"
        @keyup.enter="handleSearch"
      />
      <select v-model="selectedLevel" @change="handleSearch">
        <option value="">全部角色</option>
        <option value="管理员">管理员</option>
        <option value="商家">商家</option>
        <option value="普通用户">普通用户</option>
      </select>
      <button @click="handleSearch" class="search-btn">搜索</button>
    </div>
    
    <div v-if="loading" class="loading">加载中...</div>
    
    <div v-else class="users-table">
      <table>
        <thead>
          <tr>
            <th>昵称</th>
            <th>手机号</th>
            <th>学院</th>
            <th>角色</th>
            <th>积分</th>
            <th>操作</th>
          </tr>
        </thead>
        <tbody>
          <tr v-for="user in users" :key="user.user_id">
            <td>{{ user.username }}</td>
            <td>{{ user.phone || '-' }}</td>
            <td>{{ user.real_name || '-' }}</td>
            <td>
              <span :class="['level-badge', getLevelClass('普通用户')]">
                普通用户
              </span>
            </td>
            <td>0</td>
            <td>
              <button @click="handleDelete(user.user_id)" class="delete-btn">删除</button>
            </td>
          </tr>
        </tbody>
      </table>
      
      <div v-if="users.length === 0" class="empty">
        暂无用户数据
      </div>
    </div>
  </div>
</template>

<style scoped>
.users-management {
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

.users-table {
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

.level-badge {
  padding: 4px 12px;
  border-radius: 12px;
  font-size: 12px;
  font-weight: 500;
}

.level-admin {
  background: #d4edda;
  color: #155724;
}

.level-seller {
  background: #cce5ff;
  color: #004085;
}

.level-user {
  background: #e2e3e5;
  color: #383d41;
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
