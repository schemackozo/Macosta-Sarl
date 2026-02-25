<template>
  <div class="user-form-page">
    <!-- Toast Notification -->
    <Transition name="fade">
      <div v-if="toast.show" :class="['toast', toast.type]">
        <i :class="toast.icon"></i>
        <span>{{ toast.message }}</span>
      </div>
    </Transition>

    <div class="page-header">
      <div class="header-content">
        <h1>{{ isEditing ? 'Edit User' : 'Create New User' }}</h1>
        <p>{{ isEditing ? 'Update user information and role' : 'Add a new user to the system' }}</p>
      </div>
      <router-link to="/admin/users" class="btn btn-secondary">
        <i class="fas fa-arrow-left"></i>
        Back to Users
      </router-link>
    </div>

    <div class="form-container">
      <form @submit.prevent="saveUser" class="user-form" enctype="multipart/form-data">
        <!-- Profile Picture Section -->
        <div class="profile-picture-section">
          <div class="profile-picture-wrapper">
            <img v-if="profilePicturePreview" :src="profilePicturePreview" alt="Profile Picture" class="profile-picture-preview">
            <div v-else class="profile-picture-placeholder">
              <i class="fas fa-user"></i>
            </div>
            <label for="profile_picture" class="profile-picture-label">
              <i class="fas fa-camera"></i>
              <span>{{ profilePicture ? 'Change' : 'Upload' }} Photo</span>
            </label>
            <input 
              type="file" 
              id="profile_picture" 
              accept="image/*"
              @change="handleProfilePictureChange"
              hidden
            >
            <button v-if="profilePicture" type="button" class="remove-picture-btn" @click="removeProfilePicture">
              <i class="fas fa-times"></i>
            </button>
          </div>
        </div>

        <div class="form-section">
          <h3><i class="fas fa-user"></i> Account Information</h3>
          <div class="form-row">
            <div class="form-group">
              <label for="username"><i class="fas fa-at"></i> Username *</label>
              <div class="input-wrapper">
                <input 
                  id="username" 
                  v-model="form.username" 
                  type="text" 
                  required 
                  placeholder="Enter username"
                  :disabled="isEditing"
                >
                <i v-if="isEditing" class="fas fa-lock lock-icon"></i>
              </div>
              <span class="help-text" v-if="isEditing">Username cannot be changed</span>
            </div>
            <div class="form-group" v-if="!isEditing">
              <label for="password"><i class="fas fa-key"></i> Password *</label>
              <div class="input-wrapper">
                <input 
                  id="password" 
                  v-model="form.password" 
                  :type="showPassword ? 'text' : 'password'" 
                  required 
                  placeholder="Enter password"
                >
                <button type="button" class="toggle-password" @click="showPassword = !showPassword">
                  <i :class="showPassword ? 'fas fa-eye-slash' : 'fas fa-eye'"></i>
                </button>
              </div>
            </div>
          </div>
          <div class="form-group">
            <label for="email"><i class="fas fa-envelope"></i> Email</label>
            <div class="input-wrapper">
              <input 
                id="email" 
                v-model="form.email" 
                type="email" 
                placeholder="Enter email"
              >
            </div>
          </div>
        </div>

        <div class="form-section">
          <h3><i class="fas fa-id-card"></i> Personal Information</h3>
          <div class="form-row">
            <div class="form-group">
              <label for="first_name"><i class="fas fa-signature"></i> First Name</label>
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
              <label for="last_name"><i class="fas fa-signature"></i> Last Name</label>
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
          <div class="form-group">
            <label for="bio"><i class="fas fa-info-circle"></i> Bio</label>
            <textarea 
              id="bio" 
              v-model="form.bio" 
              rows="3" 
              placeholder="Tell us about yourself..."
            ></textarea>
          </div>
        </div>

        <div class="form-section" v-if="canManageRoles">
          <h3><i class="fas fa-shield-alt"></i> Role & Permissions</h3>
          <div class="form-group">
            <label for="role"><i class="fas fa-user-tag"></i> Role</label>
            <select id="role" v-model="form.role" required>
              <option value="admin">Admin - Full access to all features</option>
              <option value="author">Author - Can create and edit content</option>
              <option value="viewer">Viewer - Read-only access</option>
            </select>
            <div class="role-description" :class="form.role">
              <i :class="getRoleIcon(form.role)"></i>
              <span>{{ getRoleDescription(form.role) }}</span>
            </div>
          </div>
        </div>

        <div class="form-actions">
          <router-link to="/admin/users" class="btn btn-secondary">
            <i class="fas fa-times"></i> Cancel
          </router-link>
          <button type="submit" class="btn btn-primary" :disabled="saving">
            <i v-if="saving" class="fas fa-spinner fa-spin"></i>
            <i v-else :class="isEditing ? 'fas fa-save' : 'fas fa-plus'"></i>
            {{ saving ? 'Saving...' : (isEditing ? 'Update User' : 'Create User') }}
          </button>
        </div>
      </form>
    </div>
  </div>
</template>

<script>
import { ref, computed, onMounted, reactive } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import api from '../../api'

export default {
  name: 'UserForm',
  setup() {
    const route = useRoute()
    const router = useRouter()
    const isEditing = computed(() => !!route.params.id)
    const saving = ref(false)
    const isSuperUser = ref(false)
    const showPassword = ref(false)
    const profilePicture = ref(null)
    const profilePicturePreview = ref(null)

    const toast = reactive({
      show: false,
      message: '',
      type: 'success',
      icon: 'fas fa-check-circle'
    })

    const form = ref({
      username: '',
      email: '',
      password: '',
      first_name: '',
      last_name: '',
      bio: '',
      role: 'viewer'
    })

    const showToast = (message, type = 'success') => {
      toast.message = message
      toast.type = type
      toast.icon = type === 'success' ? 'fas fa-check-circle' : 'fas fa-exclamation-circle'
      toast.show = true
      setTimeout(() => { toast.show = false }, 3000)
    }

    const canManageRoles = computed(() => {
      return isSuperUser.value
    })

    const getRoleIcon = (role) => {
      const icons = {
        'admin': 'fas fa-crown',
        'author': 'fas fa-pen',
        'viewer': 'fas fa-eye'
      }
      return icons[role] || 'fas fa-user'
    }

    const getRoleDescription = (role) => {
      const descriptions = {
        'admin': 'Admins have full access to manage all content and users.',
        'author': 'Authors can create and edit content but cannot manage users.',
        'viewer': 'Viewers can only view content and cannot make changes.'
      }
      return descriptions[role] || ''
    }

    const handleProfilePictureChange = (event) => {
      const file = event.target.files[0]
      if (file) {
        profilePicture.value = file
        const reader = new FileReader()
        reader.onload = (e) => {
          profilePicturePreview.value = e.target.result
        }
        reader.readAsDataURL(file)
      }
    }

    const removeProfilePicture = () => {
      profilePicture.value = null
      profilePicturePreview.value = null
    }

    const checkCurrentUserRole = async () => {
      try {
        const token = localStorage.getItem('admin_token')
        if (token) {
          const response = await api.get('/users/me/')
          const role = response.data.profile?.role
          isSuperUser.value = role === 'admin' || role === 'super_user' || response.data.is_superuser
        }
      } catch (error) {
        isSuperUser.value = false
      }
    }

    const fetchUser = async () => {
      try {
        const response = await api.get(`/users/${route.params.id}/`)
        const user = response.data
        form.value = {
          username: user.username || '',
          email: user.email || '',
          password: '',
          first_name: user.first_name || '',
          last_name: user.last_name || '',
          bio: user.profile?.bio || '',
          role: user.profile?.role || 'viewer'
        }
        if (user.profile?.profile_picture_url) {
          profilePicturePreview.value = user.profile.profile_picture_url
        }
      } catch (error) {
        console.error('Failed to fetch user:', error)
        showToast('Failed to load user', 'error')
        router.push('/admin/users')
      }
    }

    const saveUser = async () => {
      saving.value = true
      try {
        const formData = new FormData()
        formData.append('username', form.value.username)
        formData.append('email', form.value.email)
        formData.append('first_name', form.value.first_name)
        formData.append('last_name', form.value.last_name)
        formData.append('bio', form.value.bio)
        formData.append('role', form.value.role)
        
        if (profilePicture.value) {
          formData.append('profile_picture', profilePicture.value)
        }
        
        if (!isEditing.value) {
          formData.append('password', form.value.password)
        }

        if (isEditing.value) {
          await api.put(`/users/${route.params.id}/`, formData, {
            headers: { 'Content-Type': 'multipart/form-data' }
          })
          showToast('User updated successfully!', 'success')
        } else {
          await api.post('/users/', formData, {
            headers: { 'Content-Type': 'multipart/form-data' }
          })
          showToast('User created successfully!', 'success')
        }
        setTimeout(() => {
          router.push('/admin/users')
        }, 1000)
      } catch (error) {
        console.error('Failed to save user:', error)
        const errorData = error.response?.data
        if (typeof errorData === 'object') {
          const errorMessages = Object.entries(errorData)
            .map(([key, value]) => `${key}: ${Array.isArray(value) ? value.join(', ') : value}`)
            .join('; ')
          showToast(errorMessages || 'Failed to save user', 'error')
        } else {
          showToast(errorData?.detail || 'Failed to save user', 'error')
        }
      } finally {
        saving.value = false
      }
    }

    onMounted(() => {
      checkCurrentUserRole()
      if (isEditing.value) {
        fetchUser()
      }
    })

    return {
      form,
      isEditing,
      saving,
      canManageRoles,
      showPassword,
      profilePicture,
      profilePicturePreview,
      toast,
      getRoleIcon,
      getRoleDescription,
      handleProfilePictureChange,
      removeProfilePicture,
      saveUser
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
  padding: 12px 20px;
  border-radius: 8px;
  color: white;
  font-weight: 500;
  z-index: 1000;
  animation: slideIn 0.3s ease;
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.15);
  display: flex;
  align-items: center;
  gap: 10px;
}

.toast.success {
  background: linear-gradient(135deg, #28a745, #20c997);
}

.toast.error {
  background: linear-gradient(135deg, #dc3545, #c82333);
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
.user-form-page {
  max-width: 800px;
  margin: 0 auto;
}

.page-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: var(--space-xl);
}

.page-header h1 {
  font-size: var(--text-2xl);
  margin-bottom: var(--space-xs);
}

.page-header p {
  color: var(--text-muted);
  margin: 0;
}

/* Form Container */
.form-container {
  background: white;
  border-radius: var(--radius-xl);
  box-shadow: var(--shadow-md);
  padding: var(--space-xl);
}

/* Profile Picture Section */
.profile-picture-section {
  display: flex;
  justify-content: center;
  margin-bottom: var(--space-xl);
}

.profile-picture-wrapper {
  position: relative;
  display: flex;
  flex-direction: column;
  align-items: center;
}

.profile-picture-preview,
.profile-picture-placeholder {
  width: 120px;
  height: 120px;
  border-radius: 50%;
  object-fit: cover;
  border: 4px solid white;
  box-shadow: 0 4px 15px rgba(0, 0, 0, 0.1);
}

.profile-picture-placeholder {
  background: linear-gradient(135deg, var(--primary), #3a7ca5);
  display: flex;
  align-items: center;
  justify-content: center;
  color: white;
  font-size: 3rem;
}

.profile-picture-label {
  position: absolute;
  bottom: 0;
  left: 50%;
  transform: translateX(-50%);
  background: var(--primary);
  color: white;
  padding: 6px 12px;
  border-radius: 20px;
  font-size: 0.75rem;
  cursor: pointer;
  display: flex;
  align-items: center;
  gap: 6px;
  transition: all 0.2s ease;
  white-space: nowrap;
}

.profile-picture-label:hover {
  background: var(--primary-dark);
  transform: translateX(-50%) translateY(-2px);
}

.remove-picture-btn {
  position: absolute;
  top: 0;
  right: 0;
  width: 28px;
  height: 28px;
  border-radius: 50%;
  background: var(--danger);
  color: white;
  border: 2px solid white;
  cursor: pointer;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 0.8rem;
  transition: all 0.2s ease;
}

.remove-picture-btn:hover {
  background: #c82333;
  transform: scale(1.1);
}

.form-section {
  margin-bottom: var(--space-xl);
  padding-bottom: var(--space-xl);
  border-bottom: 1px solid var(--gray-100);
}

.form-section:last-of-type {
  border-bottom: none;
  margin-bottom: var(--space-lg);
}

.form-section h3 {
  font-size: 1rem;
  font-weight: 600;
  margin-bottom: var(--space-lg);
  color: var(--gray-700);
  display: flex;
  align-items: center;
  gap: 8px;
}

.form-section h3 i {
  color: var(--primary);
}

.form-row {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: var(--space-md);
}

.form-group {
  margin-bottom: var(--space-md);
}

.form-group label {
  display: flex;
  align-items: center;
  gap: 8px;
  margin-bottom: var(--space-sm);
  font-weight: 500;
  font-size: 0.85rem;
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

.lock-icon {
  position: absolute;
  right: 12px;
  color: var(--gray-400);
  font-size: 0.85rem;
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

.form-group textarea {
  width: 100%;
  padding: var(--space-sm) var(--space-md);
  border: 2px solid var(--gray-200);
  border-radius: var(--radius-md);
  font-size: 0.9rem;
  font-family: inherit;
  resize: vertical;
  transition: all 0.2s ease;
}

.form-group textarea:focus {
  outline: none;
  border-color: var(--primary);
  box-shadow: 0 0 0 3px rgba(70, 130, 180, 0.1);
}

.form-group select {
  width: 100%;
  padding: var(--space-sm) var(--space-md);
  border: 2px solid var(--gray-200);
  border-radius: var(--radius-md);
  font-size: 0.9rem;
  background: white;
  cursor: pointer;
  transition: all 0.2s ease;
}

.form-group select:focus {
  outline: none;
  border-color: var(--primary);
  box-shadow: 0 0 0 3px rgba(70, 130, 180, 0.1);
}

.help-text {
  font-size: 0.75rem;
  color: var(--text-muted);
  margin-top: var(--space-xs);
}

.role-description {
  margin-top: var(--space-md);
  padding: var(--space-md);
  border-radius: var(--radius-md);
  font-size: 0.85rem;
  display: flex;
  align-items: center;
  gap: 8px;
}

.role-description.admin {
  background: rgba(70, 130, 180, 0.1);
  color: var(--primary);
}

.role-description.author {
  background: rgba(23, 162, 184, 0.1);
  color: #117a8b;
}

.role-description.viewer {
  background: var(--gray-100);
  color: var(--gray-600);
}

/* Form Actions */
.form-actions {
  display: flex;
  justify-content: flex-end;
  gap: var(--space-md);
  padding-top: var(--space-lg);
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
}

.btn-secondary {
  background: var(--gray-100);
  color: var(--text);
}

.btn-secondary:hover {
  background: var(--gray-200);
}

@media (max-width: 768px) {
  .page-header {
    flex-direction: column;
    align-items: flex-start;
    gap: var(--space-md);
  }
  
  .form-row {
    grid-template-columns: 1fr;
  }
}
</style>
