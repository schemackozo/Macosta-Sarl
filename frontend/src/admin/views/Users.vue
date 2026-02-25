<template>
  <div class="users-page">
    <!-- Toast Notification -->
    <Transition name="fade">
      <div v-if="toast.show" :class="['toast', toast.type]">
        <i :class="toast.icon"></i>
        <span>{{ toast.message }}</span>
      </div>
    </Transition>

    <div class="page-header">
      <div class="header-content">
        <h1>Users</h1>
        <p>Manage admin users and staff members</p>
      </div>
      <router-link v-if="isAdmin" to="/admin/users/new" class="btn btn-primary">
        <i class="fas fa-plus"></i>
        Add User
      </router-link>
    </div>
    
    <div class="table-container">
      <table class="data-table">
        <thead>
          <tr>
            <th>User</th>
            <th>Email</th>
            <th>Full Name</th>
            <th>Role</th>
            <th>Super User</th>
            <th>Actions</th>
          </tr>
        </thead>
        <tbody>
          <tr v-for="user in users" :key="user.id">
            <td>
              <div class="user-cell">
                <div class="user-avatar">{{ user.username?.charAt(0).toUpperCase() }}</div>
                <span class="username">{{ user.username }}</span>
              </div>
            </td>
            <td>{{ user.email || '-' }}</td>
            <td>{{ user.first_name || user.last_name ? `${user.first_name || ''} ${user.last_name || ''}`.trim() : '-' }}</td>
            <td>
              <span :class="['role-badge', getUserRole(user)]">
                {{ formatRole(getUserRole(user)) }}
              </span>
            </td>
            <td>
              <span :class="['status-badge', user.is_superuser ? 'active' : 'inactive']">
                <i :class="user.is_superuser ? 'fas fa-check' : 'fas fa-times'"></i>
                {{ user.is_superuser ? 'Yes' : 'No' }}
              </span>
            </td>
            <td>
              <div class="action-buttons">
                <router-link v-if="isAdmin" :to="`/admin/users/${user.id}/edit`" class="btn-icon edit" title="Edit User">
                  <i class="fas fa-edit"></i>
                </router-link>
                <button v-if="isAdmin && user.id !== currentUserId" class="btn-icon delete" title="Delete User" @click="confirmDelete(user)">
                  <i class="fas fa-trash"></i>
                </button>
              </div>
            </td>
          </tr>
        </tbody>
      </table>
      
      <div v-if="users.length === 0" class="empty-state">
        <i class="fas fa-users"></i>
        <h3>No users found</h3>
        <p>Users will appear here once they are created</p>
      </div>
    </div>
    
    <!-- Delete Confirmation Modal -->
    <div v-if="showDeleteModal" class="modal-overlay" @click.self="showDeleteModal = false">
      <div class="modal">
        <div class="modal-header">
          <h3><i class="fas fa-exclamation-triangle"></i> Delete User</h3>
          <button class="modal-close" @click="showDeleteModal = false">&times;</button>
        </div>
        <div class="modal-body">
          <p>Are you sure you want to delete user "<strong>{{ userToDelete?.username }}</strong>"?</p>
          <p class="warning-text">This action cannot be undone. All data associated with this user will be permanently removed.</p>
        </div>
        <div class="modal-footer">
          <button class="btn btn-secondary" @click="showDeleteModal = false">Cancel</button>
          <button class="btn btn-danger" @click="deleteUser" :disabled="deleting">
            <i v-if="deleting" class="fas fa-spinner fa-spin"></i>
            <i v-else class="fas fa-trash"></i>
            {{ deleting ? 'Deleting...' : 'Delete User' }}
          </button>
        </div>
      </div>
    </div>
  </div>
</template>

<script>
import { ref, reactive, onMounted } from 'vue'
import api from '../../api'

export default {
  name: 'Users',
  setup() {
    const users = ref([])
    const isAdmin = ref(false)
    const currentUserId = ref(null)
    const showDeleteModal = ref(false)
    const userToDelete = ref(null)
    const deleting = ref(false)

    const toast = reactive({
      show: false,
      message: '',
      type: 'success',
      icon: 'fas fa-check-circle'
    })

    const showToast = (message, type = 'success') => {
      toast.message = message
      toast.type = type
      toast.icon = type === 'success' ? 'fas fa-check-circle' : 'fas fa-exclamation-circle'
      toast.show = true
      setTimeout(() => { toast.show = false }, 3000)
    }

    const getUserRole = (user) => {
      return user.profile?.role || 'viewer'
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
    
    const fetchUsers = async () => {
      try {
        const response = await api.get('/users/')
        let data = response.data
        if (Array.isArray(data)) {
          // Filter out null items and items with null ids
          users.value = data.filter(user => user != null && user.id != null)
        } else if (data && Array.isArray(data.results)) {
          users.value = (data.results || []).filter(user => user != null && user.id != null)
        } else {
          users.value = []
        }
      } catch (error) {
        console.error('Failed to fetch users:', error)
        showToast('Failed to load users', 'error')
        users.value = []
      }
    }
    
    const checkCurrentUserRole = async () => {
      try {
        const token = localStorage.getItem('admin_token')
        if (token) {
          const response = await api.get('/users/me/')
          const data = response.data
          const role = data?.profile?.role || data?.role
          const isSuperUser = data?.is_superuser || false
          isAdmin.value = role === 'admin' || role === 'super_user' || isSuperUser
          currentUserId.value = data?.id
        }
      } catch (error) {
        console.log('User not authenticated')
        isAdmin.value = false
      }
    }

    const confirmDelete = (user) => {
      userToDelete.value = user
      showDeleteModal.value = true
    }
    
    const deleteUser = async () => {
      if (!userToDelete.value) return
      
      deleting.value = true
      try {
        await api.delete(`/users/${userToDelete.value.id}/`)
        users.value = users.value.filter(u => u.id !== userToDelete.value.id)
        showDeleteModal.value = false
        userToDelete.value = null
        showToast('User deleted successfully!', 'success')
      } catch (error) {
        console.error('Failed to delete user:', error)
        showToast(error.response?.data?.detail || 'Failed to delete user', 'error')
      } finally {
        deleting.value = false
      }
    }

    onMounted(() => {
      fetchUsers()
      checkCurrentUserRole()
    })
    
    return {
      users,
      isAdmin,
      currentUserId,
      showDeleteModal,
      userToDelete,
      deleting,
      toast,
      getUserRole,
      formatRole,
      fetchUsers,
      confirmDelete,
      deleteUser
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
.users-page {
  max-width: 1200px;
  margin: 0 auto;
}

.page-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: var(--space-xl);
}

.page-header h1 {
  font-size: var(--text-3xl);
  margin-bottom: var(--space-xs);
}

.page-header p {
  color: var(--text-muted);
  margin: 0;
}

/* Table Container */
.table-container {
  background: white;
  border-radius: var(--radius-xl);
  box-shadow: var(--shadow-sm);
  overflow: hidden;
}

.data-table {
  width: 100%;
  border-collapse: collapse;
}

.data-table th,
.data-table td {
  padding: var(--space-md) var(--space-lg);
  text-align: left;
  border-bottom: 1px solid var(--gray-100);
}

.data-table th {
  background: var(--gray-50);
  font-weight: 600;
  font-size: 0.75rem;
  color: var(--text-muted);
  text-transform: uppercase;
  letter-spacing: 0.5px;
}

.data-table tbody tr:hover {
  background: var(--gray-50);
}

/* User Cell */
.user-cell {
  display: flex;
  align-items: center;
  gap: var(--space-sm);
}

.user-avatar {
  width: 36px;
  height: 36px;
  border-radius: 50%;
  background: linear-gradient(135deg, var(--primary), #3a7ca5);
  color: white;
  display: flex;
  align-items: center;
  justify-content: center;
  font-weight: 600;
  font-size: 0.9rem;
}

.username {
  font-weight: 500;
}

/* Role Badge */
.role-badge {
  display: inline-flex;
  align-items: center;
  gap: 4px;
  padding: 4px 10px;
  border-radius: 20px;
  font-size: 0.75rem;
  font-weight: 500;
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
  background: linear-gradient(135deg, #17a2b8, #117a8b);
  color: white;
}

.role-badge.viewer {
  background: var(--gray-100);
  color: var(--gray-600);
}

/* Status Badge */
.status-badge {
  display: inline-flex;
  align-items: center;
  gap: 4px;
  padding: 4px 10px;
  border-radius: 20px;
  font-size: 0.75rem;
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

/* Action Buttons */
.action-buttons {
  display: flex;
  gap: var(--space-sm);
}

.btn-icon {
  width: 32px;
  height: 32px;
  border: none;
  border-radius: var(--radius-md);
  cursor: pointer;
  display: flex;
  align-items: center;
  justify-content: center;
  transition: all 0.2s ease;
  text-decoration: none;
  font-size: 0.85rem;
}

.btn-icon.edit {
  background: var(--gray-100);
  color: var(--text);
}

.btn-icon.edit:hover {
  background: var(--primary);
  color: white;
}

.btn-icon.delete {
  background: var(--gray-100);
  color: var(--text);
}

.btn-icon.delete:hover {
  background: var(--danger);
  color: white;
}

/* Buttons */
.btn {
  display: inline-flex;
  align-items: center;
  gap: 8px;
  padding: var(--space-sm) var(--space-md);
  border-radius: var(--radius-md);
  font-weight: 500;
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

.btn-primary:hover {
  transform: translateY(-1px);
  box-shadow: 0 4px 12px rgba(70, 130, 180, 0.4);
}

.btn-secondary {
  background: var(--gray-100);
  color: var(--text);
}

.btn-secondary:hover {
  background: var(--gray-200);
}

.btn-danger {
  background: linear-gradient(135deg, #dc3545, #c82333);
  color: white;
}

.btn-danger:hover:not(:disabled) {
  transform: translateY(-1px);
}

.btn-danger:disabled {
  opacity: 0.6;
  cursor: not-allowed;
}

/* Empty State */
.empty-state {
  text-align: center;
  padding: var(--space-3xl);
  color: var(--text-muted);
}

.empty-state i {
  font-size: 4rem;
  margin-bottom: var(--space-md);
  color: var(--gray-300);
}

.empty-state h3 {
  margin-bottom: var(--space-sm);
  color: var(--gray-600);
}

/* Modal */
.modal-overlay {
  position: fixed;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  background: rgba(0, 0, 0, 0.5);
  display: flex;
  align-items: center;
  justify-content: center;
  z-index: 200;
}

.modal {
  background: white;
  border-radius: var(--radius-xl);
  max-width: 450px;
  width: 90%;
  box-shadow: var(--shadow-xl);
}

.modal-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: var(--space-lg);
  border-bottom: 1px solid var(--gray-100);
}

.modal-header h3 {
  margin: 0;
  display: flex;
  align-items: center;
  gap: 8px;
}

.modal-header h3 i {
  color: var(--danger);
}

.modal-close {
  background: none;
  border: none;
  font-size: var(--text-2xl);
  cursor: pointer;
  color: var(--text-muted);
}

.modal-body {
  padding: var(--space-xl);
}

.warning-text {
  color: var(--danger);
  font-size: 0.85rem;
  margin-top: var(--space-sm);
}

.modal-footer {
  display: flex;
  justify-content: flex-end;
  gap: var(--space-md);
  padding: var(--space-lg);
  border-top: 1px solid var(--gray-100);
}

@media (max-width: 768px) {
  .page-header {
    flex-direction: column;
    align-items: flex-start;
    gap: var(--space-md);
  }
  
  .data-table {
    display: block;
    overflow-x: auto;
  }
  
  .user-cell {
    flex-direction: column;
    align-items: flex-start;
    gap: var(--space-xs);
  }
}
</style>
