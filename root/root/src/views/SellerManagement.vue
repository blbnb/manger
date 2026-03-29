<script setup lang="ts">
import { ref, onMounted } from 'vue'
import { useRouter } from 'vue-router'

interface Seller {
  user_id: number
  username: string
  phone: string
  email: string | null
  real_name: string | null
  password?: string
  register_time: string
}

const router = useRouter()
const sellers = ref<Seller[]>([])
const loading = ref(false)
const errorMessage = ref('')
const successMessage = ref('')
const showAddModal = ref(false)
const showEditModal = ref(false)
const currentSeller = ref<Seller | null>(null)

const newSeller = ref<Seller>({
  user_id: 0,
  username: '',
  phone: '',
  password: '',
  email: '',
  real_name: '',
  register_time: ''
})

const fetchSellers = async () => {
  loading.value = true
  try {
    const response = await fetch('http://localhost:8000/api/users/business/sellers', {
      headers: {
        'Authorization': `Bearer ${localStorage.getItem('token')}`
      }
    })
    if (response.ok) {
      sellers.value = await response.json()
    } else {
      errorMessage.value = '获取商家列表失败'
    }
  } catch (error) {
    errorMessage.value = '网络错误'
  } finally {
    loading.value = false
  }
}

const createSeller = async () => {
  try {
    const response = await fetch('http://localhost:8000/api/users/business/sellers', {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
        'Authorization': `Bearer ${localStorage.getItem('token')}`
      },
      body: JSON.stringify(newSeller.value)
    })
    if (response.ok) {
      successMessage.value = '商家账号创建成功'
      showAddModal.value = false
      newSeller.value = { user_id: 0, username: '', phone: '', password: '', email: '', real_name: '', register_time: '' }
      fetchSellers()
    } else {
      const error = await response.json()
      errorMessage.value = error.detail || '创建失败'
    }
  } catch (error) {
    errorMessage.value = '网络错误'
  }
}

const updateSeller = async () => {
  if (!currentSeller.value) return
  try {
    const response = await fetch(`http://localhost:8000/api/users/business/sellers/${currentSeller.value.user_id}`, {
      method: 'PUT',
      headers: {
        'Content-Type': 'application/json',
        'Authorization': `Bearer ${localStorage.getItem('token')}`
      },
      body: JSON.stringify(currentSeller.value)
    })
    if (response.ok) {
      successMessage.value = '商家账号更新成功'
      showEditModal.value = false
      fetchSellers()
    } else {
      const error = await response.json()
      errorMessage.value = error.detail || '更新失败'
    }
  } catch (error) {
    errorMessage.value = '网络错误'
  }
}

const deleteSeller = async (userId: number) => {
  if (!confirm('确定要删除该商家账号吗？')) return
  try {
    const response = await fetch(`http://localhost:8000/api/users/business/sellers/${userId}`, {
      method: 'DELETE',
      headers: {
        'Authorization': `Bearer ${localStorage.getItem('token')}`
      }
    })
    if (response.ok) {
      successMessage.value = '商家账号删除成功'
      fetchSellers()
    } else {
      errorMessage.value = '删除失败'
    }
  } catch (error) {
    errorMessage.value = '网络错误'
  }
}

const openEditModal = (seller: Seller) => {
  currentSeller.value = { ...seller }
  showEditModal.value = true
}

onMounted(() => {
  fetchSellers()
})
</script>

<template>
  <div class="seller-management">
    <div class="header">
      <h1>商家账号管理</h1>
      <button class="add-btn" @click="showAddModal = true">+ 添加商家</button>
    </div>

    <div v-if="errorMessage" class="alert alert-error">{{ errorMessage }}</div>
    <div v-if="successMessage" class="alert alert-success">{{ successMessage }}</div>

    <div class="table-container">
      <table>
        <thead>
          <tr>
            <th>ID</th>
            <th>用户名</th>
            <th>手机号</th>
            <th>邮箱</th>
            <th>真实姓名</th>
            <th>注册时间</th>
            <th>操作</th>
          </tr>
        </thead>
        <tbody>
          <tr v-for="seller in sellers" :key="seller.user_id">
            <td>{{ seller.user_id }}</td>
            <td>{{ seller.username }}</td>
            <td>{{ seller.phone }}</td>
            <td>{{ seller.email || '-' }}</td>
            <td>{{ seller.real_name || '-' }}</td>
            <td>{{ new Date(seller.register_time).toLocaleString() }}</td>
            <td>
              <button class="edit-btn" @click="openEditModal(seller)">编辑</button>
              <button class="delete-btn" @click="deleteSeller(seller.user_id)">删除</button>
            </td>
          </tr>
        </tbody>
      </table>
    </div>

    <!-- 添加商家弹窗 -->
    <div v-if="showAddModal" class="modal">
      <div class="modal-content">
        <h2>添加商家账号</h2>
        <div class="form-group">
          <label>用户名</label>
          <input v-model="newSeller.username" placeholder="请输入用户名" />
        </div>
        <div class="form-group">
          <label>手机号</label>
          <input v-model="newSeller.phone" placeholder="请输入手机号" />
        </div>
        <div class="form-group">
          <label>密码</label>
          <input v-model="newSeller.password" type="password" placeholder="请输入密码" />
        </div>
        <div class="form-group">
          <label>邮箱</label>
          <input v-model="newSeller.email" placeholder="请输入邮箱" />
        </div>
        <div class="form-group">
          <label>真实姓名</label>
          <input v-model="newSeller.real_name" placeholder="请输入真实姓名" />
        </div>
        <div class="modal-actions">
          <button class="cancel-btn" @click="showAddModal = false">取消</button>
          <button class="confirm-btn" @click="createSeller">创建</button>
        </div>
      </div>
    </div>

    <!-- 编辑商家弹窗 -->
    <div v-if="showEditModal && currentSeller" class="modal">
      <div class="modal-content">
        <h2>编辑商家账号</h2>
        <div class="form-group">
          <label>用户名</label>
          <input v-model="currentSeller.username" placeholder="请输入用户名" />
        </div>
        <div class="form-group">
          <label>手机号</label>
          <input v-model="currentSeller.phone" placeholder="请输入手机号" />
        </div>
        <div class="form-group">
          <label>密码（留空则不修改）</label>
          <input v-model="currentSeller.password" type="password" placeholder="请输入新密码" />
        </div>
        <div class="form-group">
          <label>邮箱</label>
          <input v-model="currentSeller.email" placeholder="请输入邮箱" />
        </div>
        <div class="form-group">
          <label>真实姓名</label>
          <input v-model="currentSeller.real_name" placeholder="请输入真实姓名" />
        </div>
        <div class="modal-actions">
          <button class="cancel-btn" @click="showEditModal = false">取消</button>
          <button class="confirm-btn" @click="updateSeller">保存</button>
        </div>
      </div>
    </div>
  </div>
</template>

<style scoped>
.seller-management {
  padding: 20px;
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

.add-btn {
  background: #667eea;
  color: white;
  border: none;
  padding: 10px 20px;
  border-radius: 5px;
  cursor: pointer;
  font-size: 14px;
}

.add-btn:hover {
  background: #5a67d8;
}

.alert {
  padding: 12px;
  border-radius: 5px;
  margin-bottom: 20px;
}

.alert-error {
  background: #fee;
  color: #c33;
}

.alert-success {
  background: #efe;
  color: #3c3;
}

.table-container {
  background: white;
  border-radius: 8px;
  box-shadow: 0 2px 4px rgba(0,0,0,0.1);
  overflow: hidden;
}

table {
  width: 100%;
  border-collapse: collapse;
}

th, td {
  padding: 12px;
  text-align: left;
  border-bottom: 1px solid #eee;
}

th {
  background: #f8f9fa;
  font-weight: 600;
  color: #666;
}

tr:hover {
  background: #f8f9fa;
}

.edit-btn, .delete-btn {
  padding: 6px 12px;
  border: none;
  border-radius: 4px;
  cursor: pointer;
  font-size: 12px;
  margin-right: 8px;
}

.edit-btn {
  background: #4caf50;
  color: white;
}

.delete-btn {
  background: #f44336;
  color: white;
}

.modal {
  position: fixed;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  background: rgba(0,0,0,0.5);
  display: flex;
  justify-content: center;
  align-items: center;
  z-index: 1000;
}

.modal-content {
  background: white;
  padding: 30px;
  border-radius: 8px;
  width: 100%;
  max-width: 400px;
}

.modal-content h2 {
  margin-bottom: 20px;
  color: #333;
}

.form-group {
  margin-bottom: 15px;
}

.form-group label {
  display: block;
  margin-bottom: 5px;
  color: #666;
  font-size: 14px;
}

.form-group input {
  width: 100%;
  padding: 10px;
  border: 1px solid #ddd;
  border-radius: 4px;
  font-size: 14px;
}

.modal-actions {
  display: flex;
  justify-content: flex-end;
  gap: 10px;
  margin-top: 20px;
}

.cancel-btn {
  background: #ccc;
  color: #333;
  border: none;
  padding: 10px 20px;
  border-radius: 4px;
  cursor: pointer;
}

.confirm-btn {
  background: #667eea;
  color: white;
  border: none;
  padding: 10px 20px;
  border-radius: 4px;
  cursor: pointer;
}

.confirm-btn:hover {
  background: #5a67d8;
}
</style>
