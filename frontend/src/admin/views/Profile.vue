<template>
  <div class="profile-page">
    <!-- Toast Notification -->
    <Transition name="fade">
      <div v-if="toast.show" :class="['toast', toast.type]">
        <span>{{ toast.message }}</span>
      </div>
    </Transition>

    <div class="page-header">
      <div class="header-content">
        <h1>My Profile</h1>
        <p>Manage your account settings and preferences</p>
      </div>
    </div>

    <div class="profile-container" v-if="user">
      <!-- Profile Sidebar -->
      <div class="profile-sidebar">
        <div class="avatar-section">
          <div class="avatar" v-if="!user.profile?.profile_picture_url">
            <span>{{ user.username?.charAt(0).toUpperCase() }}</span>
          </div>
          <img v-else :src="user.profile.profile_picture_url" :alt="user.username" class="avatar-img">
          <h3 class="username">{{ user.username }}</h3>
          <span :class="['role-badge', user.profile?.role || 'viewer']">
            <i v-if="user.profile?.role === 'admin'" class="fas fa-crown"></i>
            <i v-else-if="user.profile?.role === 'super_user'" class="fas fa-shield-alt"></i>
            <i v-else class="fas fa-user"></i>
            {{ formatRole(user.profile?.role || 'viewer') }}
          </span>
        </div>

        <div class="user-stats">
          <div class="stat-item">
            <i class="fas fa-envelope"></i>
            <span>{{ user.email || 'Not set' }}</span>
          </div>
          <div class="stat-item">
            <i class="fas fa-user-tag"></i>
            <span>{{ user.first_name || user.last_name ? `${user.first_name} ${user.last_name}` : 'Name not set' }}</span>
          </div>
          <div class="stat-item">
            <i class="fas fa-id-badge"></i>
            <span>ID: {{ user.id }}</span>
          </div>
        </div>

        <div class="sidebar-actions">
          <router-link to="/admin" class="btn btn-outline">
            <i class="fas fa-arrow-left"></i> Back to Dashboard
          </router-link>
        </div>
      </div>

      <!-- Profile Main Content -->
      <div class="profile-main">
        <!-- Personal Information Card -->
        <div class="card">
          <div class="card-header">
            <div class="card-icon">
              <i class="fas fa-user-circle"></i>
            </div>
            <div class="card-title">
              <h3>Personal Information</h3>
              <p>Update your personal details</p>
            </div>
          </div>
          <div class="card-body">
            <form @submit.prevent="updateProfile" class="profile-form">
              <div class="form-row">
                <div class="form-group">
                  <label for="username">
                    <i class="fas fa-user"></i> Username
                  </label>
                  <div class="input-wrapper">
                    <input 
                      id="username" 
                      v-model="form.username" 
                      type="text" 
                      disabled
                    >
                    <i class="fas fa-lock lock-icon"></i>
                  </div>
                  <span class="help-text">Username cannot be changed</span>
                </div>
                <div class="form-group">
                  <label for="email">
                    <i class="fas fa-envelope"></i> Email Address
                  </label>
                  <div class="input-wrapper">
                    <input 
                      id="email" 
                      v-model="form.email" 
                      type="email" 
                      placeholder="Enter your email"
                      :class="{ 'error': errors.email }"
                      @input="clearError('email')"
                    >
                  </div>
                  <span v-if="errors.email" class="error-text">{{ errors.email }}</span>
                </div>
              </div>
              <div class="form-row">
                <div class="form-group">
                  <label for="first_name">
                    <i class="fas fa-signature"></i> First Name
                  </label>
                  <div class="input-wrapper">
                    <input 
                      id="first_name" 
                      v-model="form.first_name" 
                      type="text" 
                      placeholder="First name"
                    >
                  </div>
                </div>
                <div class="form-group">
                  <label for="last_name">
                    <i class="fas fa-signature"></i> Last Name
                  </label>
                  <div class="input-wrapper">
                    <input 
                      id="last_name" 
                      v-model="form.last_name" 
                      type="text" 
                      placeholder="Last name"
                    >
                  </div>
                </div>
              </div>
              <div class="form-actions">
                <button type="submit" class="btn btn-primary" :disabled="saving">
                  <i v-if="saving" class="fas fa-spinner fa-spin"></i>
                  <i v-else class="fas fa-save"></i>
                  {{ saving ? 'Saving...' : 'Save Changes' }}
                </button>
                <span v-if="saveSuccess" class="success-indicator">
                  <i class="fas fa-check-circle"></i> Saved!
                </span>
              </div>
            </form>
          </div>
        </div>

        <!-- Security Card (Admin Only) -->
        <div class="card" v-if="isAdmin">
          <div class="card-header">
            <div class="card-icon security">
              <i class="fas fa-shield-alt"></i>
            </div>
            <div class="card-title">
              <h3>Security</h3>
              <p>Change your password</p>
            </div>
          </div>
          <div class="card-body">
            <form @submit.prevent="changePassword" class="profile-form">
              <div class="form-group">
                <label for="current_password">
                  <i class="fas fa-lock"></i> Current Password
                </label>
                <div class="input-wrapper">
                  <input 
                    id="current_password" 
                    v-model="passwordForm.current_password" 
                    :type="showPasswords.current ? 'text' : 'password'" 
                    placeholder="Enter current password"
                  >
                  <button type="button" class="toggle-password" @click="showPasswords.current = !showPasswords.current">
                    <i :class="showPasswords.current ? 'fas fa-eye-slash' : 'fas fa-eye'"></i>
                  </button>
                </div>
              </div>
              <div class="form-row">
                <div class="form-group">
                  <label for="new_password">
                    <i class="fas fa-key"></i> New Password
                  </label>
                  <div class="input-wrapper">
                    <input 
                      id="new_password" 
                      v-model="passwordForm.new_password" 
                      :type="showPasswords.new ? 'text' : 'password'" 
                      placeholder="Enter new password"
                      :class="{ 'error': passwordErrors.new }"
                      @input="validatePassword"
                    >
                    <button type="button" class="toggle-password" @click="showPasswords.new = !showPasswords.new">
                      <i :class="showPasswords.new ? 'fas fa-eye-slash' : 'fas fa-eye'"></i>
                    </button>
                  </div>
                  <div class="password-strength" v-if="passwordForm.new_password">
                    <div class="strength-bar">
                      <div class="strength-fill" :style="{ width: passwordStrength.width, background: passwordStrength.color }"></div>
                    </div>
                    <span :class="['strength-text', passwordStrength.level]">{{ passwordStrength.text }}</span>
                  </div>
                </div>
                <div class="form-group">
                  <label for="confirm_password">
                    <i class="fas fa-check-circle"></i> Confirm Password
                  </label>
                  <div class="input-wrapper">
                    <input 
                      id="confirm_password" 
                      v-model="passwordForm.confirm_password" 
                      :type="showPasswords.confirm ? 'text' : 'password'" 
                      placeholder="Confirm new password"
                      :class="{ 'error': passwordErrors.confirm }"
                      @input="clearError('confirm')"
                    >
                    <button type="button" class="toggle-password" @click="showPasswords.confirm = !showPasswords.confirm">
                      <i :class="showPasswords.confirm ? 'fas fa-eye-slash' : 'fas fa-eye'"></i>
                    </button>
                  </div>
                  <span v-if="passwordErrors.confirm" class="error-text">{{ passwordErrors.confirm }}</span>
                </div>
              </div>
              <div class="password-requirements">
                <h4><i class="fas fa-info-circle"></i> Password Requirements</h4>
                <ul>
                  <li :class="{ met: passwordForm.new_password.length >= 8 }">
                    <i :class="passwordForm.new_password.length >= 8 ? 'fas fa-check' : 'fas fa-times'"></i>
                    At least 8 characters
                  </li>
                  <li :class="{ met: /[A-Z]/.test(passwordForm.new_password) }">
                    <i :class="/[A-Z]/.test(passwordForm.new_password) ? 'fas fa-check' : 'fas fa-times'"></i>
                    One uppercase letter
                  </li>
                  <li :class="{ met: /[0-9]/.test(passwordForm.new_password) }">
                    <i :class="/[0-9]/.test(passwordForm.new_password) ? 'fas fa-check' : 'fas fa-times'"></i>
                    One number
                  </li>
                  <li :class="{ met: passwordForm.new_password === passwordForm.confirm_password && passwordForm.confirm_password.length > 0 }">
                    <i :class="passwordForm.new_password === passwordForm.confirm_password && passwordForm.confirm_password.length > 0 ? 'fas fa-check' : 'fas fa-times'"></i>
                    Passwords match
                  </li>
                </ul>
              </div>
              <div class="form-actions">
                <button type="submit" class="btn btn-primary" :disabled="passwordSaving || !isPasswordValid">
                  <i v-if="passwordSaving" class="fas fa-spinner fa-spin"></i>
                  <i v-else class="fas fa-key"></i>
                  {{ passwordSaving ? 'Changing...' : 'Change Password' }}
                </button>
              </div>
            </form>
          </div>
        </div>

        <!-- Account Info Card -->
        <div class="card info-card">
          <div class="card-header">
            <div class="card-icon info">
              <i class="fas fa-info-circle"></i>
            </div>
            <div class="card-title">
              <h3>Account Information</h3>
              <p>Your account details</p>
            </div>
          </div>
          <div class="card-body">
            <div class="info-grid">
              <div class="info-item">
                <span class="info-label">User ID</span>
                <span class="info-value">{{ user.id }}</span>
              </div>
              <div class="info-item">
                <span class="info-label">Role</span>
                <span class="info-value">
                  <span :class="['role-badge', user.profile?.role || 'viewer']">
                    {{ formatRole(user.profile?.role || 'viewer') }}
                  </span>
                </span>
              </div>
              <div class="info-item">
                <span class="info-label">Super User</span>
                <span class="info-value">
                  <span :class="['status-badge', user.is_superuser ? 'active' : 'inactive']">
                    <i :class="user.is_superuser ? 'fas fa-check' : 'fas fa-times'"></i>
                    {{ user.is_superuser ? 'Yes' : 'No' }}
                  </span>
                </span>
              </div>
              <div class="info-item">
                <span class="info-label">Last Login</span>
                <span class="info-value">N/A</span>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>

    <!-- Loading State -->
    <div v-else class="loading-container">
      <div class="loading-spinner">
        <i class="fas fa-spinner fa-spin"></i>
      </div>
      <p>Loading profile...</p>
    </div>
  </div>
</template>

<script>
import { ref, computed, onMounted, reactive } from 'vue'
import { useRouter } from 'vue-router'
import api from '../../api'

export default {
  name: 'Profile',
  setup() {
    const router = useRouter()
    const user = ref(null)
    const saving = ref(false)
    const passwordSaving = ref(false)
    const isAdmin = ref(false)
    const saveSuccess = ref(false)
    
    const errors = reactive({
      email: null
    })
    
    const passwordErrors = reactive({
      new: null,
      confirm: null
    })

    const showPasswords = reactive({
      current: false,
      new: false,
      confirm: false
    })

    const toast = reactive({
      show: false,
      message: '',
      type: 'success'
    })

    const form = ref({
      username: '',
      email: '',
      first_name: '',
      last_name: ''
    })

    const passwordForm = ref({
      current_password: '',
      new_password: '',
      confirm_password: ''
    })

    const showToast = (message, type = 'success') => {
      toast.message = message
      toast.type = type
      toast.show = true
      setTimeout(() => {
        toast.show = false
      }, 3000)
    }

    const formatRole = (role) => {
      const roleNames = {
        'super_user': 'Super User',
        'admin': 'Admin',
        'author': 'Author',
        'viewer': 'Viewer'
      }
      return roleNames[role] || role
    }

    const isPasswordValid = computed(() => {
      const pwd = passwordForm.value
      return pwd.new_password.length >= 8 &&
             /[A-Z]/.test(pwd.new_password) &&
             /[0-9]/.test(pwd.new_password) &&
             pwd.new_password === pwd.confirm_password
    })

    const passwordStrength = computed(() => {
      const pwd = passwordForm.value.new_password
      if (!pwd) return { width: '0%', color: '', text: '', level: '' }
      
      let strength = 0
      if (pwd.length >= 8) strength++
      if (pwd.length >= 12) strength++
      if (/[A-Z]/.test(pwd)) strength++
      if (/[0-9]/.test(pwd)) strength++
      if (/[^A-Za-z0-9]/.test(pwd)) strength++

      const levels = [
        { width: '20%', color: '#dc3545', text: 'Very Weak', level: 'very-weak' },
        { width: '40%', color: '#ffc107', text: 'Weak', level: 'weak' },
        { width: '60%', color: '#17a2b8', text: 'Fair', level: 'fair' },
        { width: '80%', color: '#28a745', text: 'Strong', level: 'strong' },
        { width: '100%', color: '#20c997', text: 'Very Strong', level: 'very-strong' }
      ]

      return levels[Math.min(strength, 5) - 1] || levels[0]
    })

    const clearError = (field) => {
      errors[field] = null
    }

    const validatePassword = () => {
      passwordErrors.new = null
      passwordErrors.confirm = null
      
      if (passwordForm.value.new_password.length > 0 && passwordForm.value.new_password.length < 8) {
        passwordErrors.new = 'Password must be at least 8 characters'
      }
      
      if (passwordForm.value.confirm_password.length > 0 && 
          passwordForm.value.new_password !== passwordForm.value.confirm_password) {
        passwordErrors.confirm = 'Passwords do not match'
      }
    }

    const fetchProfile = async () => {
      try {
        const response = await api.get('/users/me/')
        user.value = response.data
        form.value = {
          username: response.data.username || '',
          email: response.data.email || '',
          first_name: response.data.first_name || '',
          last_name: response.data.last_name || ''
        }
        // Check if admin
        const role = response.data.profile?.role
        const isSuperUser = response.data.is_superuser
        isAdmin.value = role === 'admin' || role === 'super_user' || isSuperUser
      } catch (error) {
        console.error('Failed to fetch profile:', error)
        showToast('Failed to load profile', 'error')
        router.push('/admin/login')
      }
    }

    const updateProfile = async () => {
      if (!form.value.email) {
        errors.email = 'Email is required'
        return
      }

      saving.value = true
      try {
        await api.put(`/users/${user.value.id}/`, {
          username: user.value.username,
          email: form.value.email,
          first_name: form.value.first_name,
          last_name: form.value.last_name
        })
        user.value.email = form.value.email
        user.value.first_name = form.value.first_name
        user.value.last_name = form.value.last_name
        saveSuccess.value = true
        showToast('Profile updated successfully!', 'success')
        setTimeout(() => { saveSuccess.value = false }, 2000)
      } catch (error) {
        console.error('Failed to update profile:', error)
        showToast(error.response?.data?.detail || 'Failed to update profile', 'error')
      } finally {
        saving.value = false
      }
    }

    const changePassword = async () => {
      if (passwordForm.value.new_password !== passwordForm.value.confirm_password) {
        passwordErrors.confirm = 'Passwords do not match'
        return
      }
      
      if (passwordForm.value.new_password.length < 8) {
        passwordErrors.new = 'Password must be at least 8 characters'
        return
      }
      
      passwordSaving.value = true
      try {
        await api.post('/auth/password/change/', {
          old_password: passwordForm.value.current_password,
          new_password: passwordForm.value.new_password
        })
        passwordForm.value = {
          current_password: '',
          new_password: '',
          confirm_password: ''
        }
        showToast('Password changed successfully!', 'success')
      } catch (error) {
        console.error('Failed to change password:', error)
        showToast(error.response?.data?.detail || 'Failed to change password', 'error')
      } finally {
        passwordSaving.value = false
      }
    }

    onMounted(() => {
      fetchProfile()
    })

    return {
      user,
      form,
      passwordForm,
      saving,
      passwordSaving,
      isAdmin,
      saveSuccess,
      errors,
      passwordErrors,
      showPasswords,
      toast,
      formatRole,
      passwordStrength,
      isPasswordValid,
      clearError,
      validatePassword,
      updateProfile,
      changePassword
    }
  }
}
</script>

<style scoped>
/* Toast Notification */
.toast {
  position: fixed;
  top: 20px;
  right: 20px;
  padding: 12px 24px;
  border-radius: 8px;
  color: white;
  font-weight: 500;
  z-index: 1000;
  animation: slideIn 0.3s ease;
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.15);
}

.toast.success {
  background: linear-gradient(135deg, #28a745, #20c997);
}

.toast.error {
  background: linear-gradient(135deg, #dc3545, #c82333);
}

.toast.info {
  background: linear-gradient(135deg, #17a2b8, #138496);
}

@keyframes slideIn {
  from {
    transform: translateX(100%);
    opacity: 0;
  }
  to {
    transform: translateX(0);
    opacity: 1;
  }
}

.fade-enter-active, .fade-leave-active {
  transition: opacity 0.3s ease;
}

.fade-enter-from, .fade-leave-to {
  opacity: 0;
}

/* Page Header */
.profile-page {
  max-width: 1100px;
  margin: 0 auto;
  padding: var(--space-xl);
}

.page-header {
  margin-bottom: var(--space-xl);
  padding-bottom: var(--space-lg);
  border-bottom: 1px solid var(--gray-200);
}

.page-header h1 {
  font-size: var(--text-2xl);
  font-weight: 700;
  color: var(--gray-800);
  margin-bottom: var(--space-xs);
}

.page-header p {
  color: var(--text-muted);
  margin: 0;
}

/* Profile Container */
.profile-container {
  display: grid;
  grid-template-columns: 280px 1fr;
  gap: var(--space-xl);
}

/* Profile Sidebar */
.profile-sidebar {
  background: white;
  border-radius: var(--radius-xl);
  box-shadow: var(--shadow-md);
  padding: var(--space-xl);
  height: fit-content;
  position: sticky;
  top: 90px;
}

.avatar-section {
  text-align: center;
  padding-bottom: var(--space-lg);
  border-bottom: 1px solid var(--gray-100);
  margin-bottom: var(--space-lg);
}

.avatar {
  width: 100px;
  height: 100px;
  border-radius: 50%;
  background: linear-gradient(135deg, var(--primary), var(--secondary));
  color: white;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 2.5rem;
  font-weight: 700;
  margin: 0 auto var(--space-md);
  box-shadow: 0 4px 15px rgba(70, 130, 180, 0.3);
}

.avatar-img {
  width: 100px;
  height: 100px;
  border-radius: 50%;
  object-fit: cover;
  box-shadow: 0 4px 15px rgba(0, 0, 0, 0.15);
  border: 3px solid white;
}

.username {
  font-size: 1.25rem;
  font-weight: 600;
  color: var(--gray-800);
  margin-bottom: var(--space-sm);
}

.role-badge {
  display: inline-flex;
  align-items: center;
  gap: 6px;
  padding: 6px 14px;
  border-radius: 20px;
  font-size: 0.8rem;
  font-weight: 600;
  text-transform: capitalize;
}

.role-badge.super_user {
  background: linear-gradient(135deg, #6f42c1, #5a32a3);
  color: white;
}

.role-badge.admin {
  background: linear-gradient(135deg, var(--primary), #3a7ca5);
  color: white;
}

.role-badge.author {
  background: linear-gradient(135deg, var(--info), #117a8b);
  color: white;
}

.role-badge.viewer {
  background: var(--gray-100);
  color: var(--gray-600);
}

.user-stats {
  margin-bottom: var(--space-lg);
}

.stat-item {
  display: flex;
  align-items: flex-start;
  gap: var(--space-sm);
  padding: var(--space-sm) 0;
  font-size: 0.875rem;
  color: var(--gray-600);
}

.stat-item i {
  color: var(--primary);
  width: 20px;
  margin-top: 2px;
}

.sidebar-actions {
  display: flex;
  flex-direction: column;
  gap: var(--space-sm);
}

/* Profile Main */
.profile-main {
  display: flex;
  flex-direction: column;
  gap: var(--space-lg);
}

/* Cards */
.card {
  background: white;
  border-radius: var(--radius-xl);
  box-shadow: var(--shadow-md);
  overflow: hidden;
}

.card-header {
  display: flex;
  align-items: center;
  gap: var(--space-md);
  padding: var(--space-lg);
  background: linear-gradient(135deg, var(--gray-50), var(--gray-100));
  border-bottom: 1px solid var(--gray-200);
}

.card-icon {
  width: 48px;
  height: 48px;
  border-radius: 12px;
  display: flex;
  align-items: center;
  justify-content: center;
  background: var(--primary);
  color: white;
  font-size: 1.25rem;
}

.card-icon.security {
  background: linear-gradient(135deg, #28a745, #20c997);
}

.card-icon.info {
  background: linear-gradient(135deg, var(--info), #138496);
}

.card-title h3 {
  font-size: 1.1rem;
  font-weight: 600;
  color: var(--gray-800);
  margin: 0 0 4px 0;
}

.card-title p {
  font-size: 0.875rem;
  color: var(--text-muted);
  margin: 0;
}

.card-body {
  padding: var(--space-xl);
}

/* Form Styles */
.profile-form {
  display: flex;
  flex-direction: column;
  gap: var(--space-md);
}

.form-row {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: var(--space-md);
}

.form-group {
  display: flex;
  flex-direction: column;
}

.form-group label {
  display: flex;
  align-items: center;
  gap: 8px;
  margin-bottom: var(--space-sm);
  font-weight: 500;
  font-size: 0.875rem;
  color: var(--gray-700);
}

.form-group label i {
  color: var(--primary);
  width: 18px;
}

.input-wrapper {
  position: relative;
  display: flex;
  align-items: center;
}

.input-wrapper input {
  width: 100%;
  padding: var(--space-sm) var(--space-md);
  padding-right: 40px;
  border: 2px solid var(--gray-200);
  border-radius: var(--radius-md);
  font-size: 0.9rem;
  transition: all 0.2s ease;
}

.input-wrapper input:focus {
  outline: none;
  border-color: var(--primary);
  box-shadow: 0 0 0 3px rgba(70, 130, 180, 0.1);
}

.input-wrapper input:disabled {
  background: var(--gray-50);
  cursor: not-allowed;
}

.input-wrapper input.error {
  border-color: #dc3545;
}

.lock-icon {
  position: absolute;
  right: 12px;
  color: var(--gray-400);
  font-size: 0.9rem;
}

.toggle-password {
  position: absolute;
  right: 8px;
  background: none;
  border: none;
  color: var(--gray-400);
  cursor: pointer;
  padding: 4px 8px;
}

.toggle-password:hover {
  color: var(--primary);
}

.help-text {
  font-size: 0.75rem;
  color: var(--text-muted);
  margin-top: var(--space-xs);
}

.error-text {
  font-size: 0.75rem;
  color: #dc3545;
  margin-top: var(--space-xs);
}

.success-indicator {
  display: flex;
  align-items: center;
  gap: 6px;
  color: #28a745;
  font-weight: 500;
  font-size: 0.9rem;
}

/* Password Strength */
.password-strength {
  margin-top: var(--space-sm);
}

.strength-bar {
  height: 4px;
  background: var(--gray-200);
  border-radius: 2px;
  overflow: hidden;
}

.strength-fill {
  height: 100%;
  transition: width 0.3s ease, background 0.3s ease;
}

.strength-text {
  font-size: 0.75rem;
  font-weight: 500;
  margin-top: 4px;
  display: block;
}

.strength-text.very-weak { color: #dc3545; }
.strength-text.weak { color: #ffc107; }
.strength-text.fair { color: #17a2b8; }
.strength-text.strong { color: #28a745; }
.strength-text.very-strong { color: #20c997; }

/* Password Requirements */
.password-requirements {
  background: var(--gray-50);
  padding: var(--space-md);
  border-radius: var(--radius-md);
  margin-top: var(--space-sm);
}

.password-requirements h4 {
  font-size: 0.8rem;
  font-weight: 600;
  color: var(--gray-600);
  margin: 0 0 var(--space-sm) 0;
  display: flex;
  align-items: center;
  gap: 6px;
}

.password-requirements ul {
  list-style: none;
  padding: 0;
  margin: 0;
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: var(--space-xs);
}

.password-requirements li {
  font-size: 0.8rem;
  color: var(--gray-500);
  display: flex;
  align-items: center;
  gap: 6px;
}

.password-requirements li i {
  width: 14px;
}

.password-requirements li.met {
  color: #28a745;
}

/* Form Actions */
.form-actions {
  display: flex;
  align-items: center;
  gap: var(--space-md);
  margin-top: var(--space-md);
  padding-top: var(--space-md);
  border-top: 1px solid var(--gray-100);
}

/* Buttons */
.btn {
  display: inline-flex;
  align-items: center;
  gap: 8px;
  padding: var(--space-sm) var(--space-lg);
  border-radius: var(--radius-md);
  font-weight: 600;
  cursor: pointer;
  border: none;
  font-size: 0.9rem;
  transition: all 0.2s ease;
  text-decoration: none;
}

.btn-primary {
  background: linear-gradient(135deg, var(--primary), #3a7ca5);
  color: white;
  box-shadow: 0 2px 8px rgba(70, 130, 180, 0.3);
}

.btn-primary:hover:not(:disabled) {
  transform: translateY(-1px);
  box-shadow: 0 4px 12px rgba(70, 130, 180, 0.4);
}

.btn-primary:disabled {
  opacity: 0.6;
  cursor: not-allowed;
  transform: none;
}

.btn-outline {
  background: transparent;
  border: 2px solid var(--gray-200);
  color: var(--gray-600);
}

.btn-outline:hover {
  border-color: var(--primary);
  color: var(--primary);
}

/* Info Card */
.info-grid {
  display: grid;
  grid-template-columns: repeat(2, 1fr);
  gap: var(--space-md);
}

.info-item {
  display: flex;
  flex-direction: column;
  gap: 4px;
}

.info-label {
  font-size: 0.75rem;
  font-weight: 500;
  color: var(--text-muted);
  text-transform: uppercase;
  letter-spacing: 0.5px;
}

.info-value {
  font-size: 0.95rem;
  color: var(--gray-800);
  font-weight: 500;
}

.status-badge {
  display: inline-flex;
  align-items: center;
  gap: 6px;
  padding: 4px 10px;
  border-radius: 20px;
  font-size: 0.8rem;
  font-weight: 500;
}

.status-badge.active {
  background: #d4edda;
  color: #155724;
}

.status-badge.inactive {
  background: var(--gray-100);
  color: var(--gray-600);
}

/* Loading State */
.loading-container {
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  padding: var(--space-3xl);
}

.loading-spinner {
  font-size: 3rem;
  color: var(--primary);
  margin-bottom: var(--space-lg);
}

.loading-container p {
  color: var(--text-muted);
}

/* Responsive */
@media (max-width: 1024px) {
  .profile-container {
    grid-template-columns: 1fr;
  }
  
  .profile-sidebar {
    position: static;
    display: flex;
    flex-wrap: wrap;
    gap: var(--space-lg);
    align-items: center;
  }
  
  .avatar-section {
    border-bottom: none;
    margin-bottom: 0;
    padding-bottom: 0;
  }
  
  .user-stats {
    flex: 1;
    margin-bottom: 0;
  }
  
  .sidebar-actions {
    width: 100%;
  }
}

@media (max-width: 768px) {
  .profile-page {
    padding: var(--space-md);
  }
  
  .form-row {
    grid-template-columns: 1fr;
  }
  
  .info-grid {
    grid-template-columns: 1fr;
  }
  
  .password-requirements ul {
    grid-template-columns: 1fr;
  }
}
</style>
