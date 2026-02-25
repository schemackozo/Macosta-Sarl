<template>
  <div class="login-page">
    <div class="login-container">
      <div class="login-header">
        <img src="../../assets/images/macosta-logo-noback.png" alt="MACOSTA" class="login-logo">
        <h1>Admin Login</h1>
        <p>Enter your credentials to access the admin dashboard</p>
      </div>
      
      <form @submit.prevent="login" class="login-form">
        <div v-if="error" class="error-message">
          {{ error }}
        </div>
        
        <div class="form-group">
          <label for="username">Username</label>
          <input 
            id="username" 
            v-model="form.username" 
            type="text" 
            required 
            placeholder="Enter your username"
          >
        </div>
        
        <div class="form-group">
          <label for="password">Password</label>
          <input 
            id="password" 
            v-model="form.password" 
            type="password" 
            required 
            placeholder="Enter your password"
          >
        </div>
        
        <button type="submit" class="btn btn-primary btn-block" :disabled="loading">
          <span v-if="loading">Signing in...</span>
          <span v-else>Sign In</span>
        </button>
      </form>
      
      <div class="login-footer">
        <a href="/">Back to Website</a>
      </div>
    </div>
  </div>
</template>

<script>
import { ref } from 'vue'
import { useRouter } from 'vue-router'
import api from '../../api'

export default {
  name: 'Login',
  setup() {
    const router = useRouter()
    const form = ref({
      username: '',
      password: ''
    })
    const error = ref('')
    const loading = ref(false)
    
    const login = async () => {
      loading.value = true
      error.value = ''
      
      try {
        const response = await api.post('/auth/login/', {
          username: form.value.username,
          password: form.value.password
        })
        
        // Store the token
        localStorage.setItem('admin_token', response.data.token)
        localStorage.setItem('admin_user', JSON.stringify(response.data.user))
        
        router.push('/admin')
      } catch (err) {
        error.value = err.response?.data?.detail || 'Invalid credentials. Please try again.'
      } finally {
        loading.value = false
      }
    }
    
    return {
      form,
      error,
      loading,
      login
    }
  }
}
</script>

<style scoped>
.login-page {
  min-height: 100vh;
  display: flex;
  align-items: center;
  justify-content: center;
  background: linear-gradient(135deg, var(--primary), var(--secondary));
  padding: var(--space-lg);
}

.login-container {
  background: white;
  border-radius: var(--radius-xl);
  padding: var(--space-2xl);
  width: 100%;
  max-width: 400px;
  box-shadow: var(--shadow-2xl);
}

.login-header {
  text-align: center;
  margin-bottom: var(--space-xl);
}

.login-logo {
  height: 80px;
  margin-bottom: var(--space-md);
}

.login-header h1 {
  font-size: var(--text-2xl);
  margin-bottom: var(--space-sm);
}

.login-header p {
  color: var(--text-muted);
  margin: 0;
}

.login-form {
  margin-bottom: var(--space-lg);
}

.error-message {
  background: var(--danger-light);
  color: var(--danger);
  padding: var(--space-md);
  border-radius: var(--radius-md);
  margin-bottom: var(--space-md);
  font-size: var(--text-sm);
}

.form-group {
  margin-bottom: var(--space-md);
}

.form-group label {
  display: block;
  margin-bottom: var(--space-sm);
  font-weight: 500;
  font-size: var(--text-sm);
}

.form-group input {
  width: 100%;
  padding: var(--space-md);
  border: 1px solid var(--gray-300);
  border-radius: var(--radius-md);
  font-size: var(--text-base);
  transition: all var(--transition-fast);
}

.form-group input:focus {
  outline: none;
  border-color: var(--primary);
  box-shadow: 0 0 0 3px rgba(70, 130, 180, 0.1);
}

.btn {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  gap: var(--space-sm);
  padding: var(--space-md) var(--space-lg);
  border-radius: var(--radius-md);
  font-weight: 500;
  cursor: pointer;
  border: none;
  font-size: var(--text-base);
  transition: all var(--transition-fast);
}

.btn-primary {
  background: var(--primary);
  color: white;
}

.btn-primary:hover {
  background: var(--primary-dark);
}

.btn-primary:disabled {
  background: var(--gray-400);
  cursor: not-allowed;
}

.btn-block {
  width: 100%;
}

.login-footer {
  text-align: center;
}

.login-footer a {
  color: var(--text-muted);
  text-decoration: none;
  font-size: var(--text-sm);
}

.login-footer a:hover {
  color: var(--primary);
}
</style>
