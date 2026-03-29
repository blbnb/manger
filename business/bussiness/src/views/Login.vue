<script setup lang="ts">
import { ref } from 'vue'
import { useRouter } from 'vue-router'

const router = useRouter()
const username = ref('')
const password = ref('')
const loading = ref(false)
const errorMessage = ref('')

const validatePhone = (phone: string): boolean => {
  const phoneRegex = /^1[3-9]\d{9}$/
  return phoneRegex.test(phone)
}

const validatePassword = (pwd: string): boolean => {
  return pwd.length >= 6
}

const handleLogin = async () => {
  loading.value = true
  errorMessage.value = ''
  
  if (!validatePhone(username.value)) {
    errorMessage.value = '请输入正确的手机号'
    loading.value = false
    return
  }
  
  if (!validatePassword(password.value)) {
    errorMessage.value = '密码长度至少6位'
    loading.value = false
    return
  }
  
  try {
    // 商家使用专用登录接口
    const response = await fetch('http://localhost:8000/api/users/seller/login', {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json'
      },
      body: JSON.stringify({
        phone: username.value,
        password: password.value
      })
    })
    
    if (response.ok) {
      const data = await response.json()
      localStorage.setItem('token', data.access_token)
      localStorage.setItem('isLoggedIn', 'true')
      localStorage.setItem('userId', data.user_id)
      localStorage.setItem('userType', data.user_type)
      router.push('/')
    } else {
      const error = await response.json()
      errorMessage.value = error.detail || '登录失败'
    }
  } catch (error) {
    errorMessage.value = '网络错误，请稍后重试'
  } finally {
    loading.value = false
  }
}
</script>

<template>
  <div class="login-container">
    <div class="login-box">
      <h1>书店商家平台</h1>
      <p class="subtitle">商家登录</p>
      
      <form @submit.prevent="handleLogin()">
        <div class="form-group">
          <label>手机号</label>
          <input 
            v-model="username" 
            type="text" 
            placeholder="请输入手机号"
            required
          />
        </div>
        
        <div class="form-group">
          <label>密码</label>
          <input 
            v-model="password" 
            type="password" 
            placeholder="请输入密码"
            required
          />
        </div>
        
        <div v-if="errorMessage" class="error-message">
          {{ errorMessage }}
        </div>
        
        <button type="submit" :disabled="loading">
          {{ loading ? '登录中...' : '登录' }}
        </button>
      </form>
      
      <p class="hint">商家账号由 Root 管理员在管理端「商家管理」中创建，不支持自助注册。</p>
    </div>
  </div>
</template>

<style scoped>
.login-container {
  display: flex;
  justify-content: center;
  align-items: center;
  min-height: 100vh;
  background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);
}

.login-box {
  background: white;
  padding: 40px;
  border-radius: 10px;
  box-shadow: 0 10px 25px rgba(0, 0, 0, 0.1);
  width: 100%;
  max-width: 400px;
}

h1 {
  text-align: center;
  color: #333;
  margin-bottom: 10px;
}

.subtitle {
  text-align: center;
  color: #666;
  margin-bottom: 30px;
}

.form-group {
  margin-bottom: 20px;
}

label {
  display: block;
  margin-bottom: 8px;
  color: #333;
  font-weight: 500;
}

input {
  width: 100%;
  padding: 12px;
  border: 1px solid #ddd;
  border-radius: 5px;
  font-size: 14px;
}

input:focus {
  outline: none;
  border-color: #f5576c;
}

.error-message {
  color: #ff4757;
  margin-bottom: 20px;
  text-align: center;
  font-size: 14px;
}

button {
  width: 100%;
  padding: 12px;
  background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);
  color: white;
  border: none;
  border-radius: 5px;
  font-size: 16px;
  cursor: pointer;
  transition: transform 0.2s;
  margin-bottom: 20px;
}

button:hover:not(:disabled) {
  transform: translateY(-2px);
}

button:disabled {
  opacity: 0.6;
  cursor: not-allowed;
}

.hint {
  text-align: center;
  color: #888;
  font-size: 12px;
  line-height: 1.5;
  margin-top: 8px;
}
</style>
