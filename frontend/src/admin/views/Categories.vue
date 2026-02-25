<template>
  <div class="categories-page">
    <div class="page-header">
      <div class="header-content">
        <h1>Categories</h1>
        <p>Manage project and blog categories</p>
      </div>
      <button v-if="isAdmin" class="btn btn-primary" @click="showModal = true">
        <svg xmlns="http://www.w3.org/2000/svg" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
          <line x1="12" y1="5" x2="12" y2="19"></line>
          <line x1="5" y1="12" x2="19" y2="12"></line>
        </svg>
        Add Category
      </button>
      <div v-else class="text-muted">
        <small><i class="fas fa-lock"></i> Contact admin to add categories</small>
      </div>
    </div>
    
    <div class="table-container">
      <table class="data-table">
        <thead>
          <tr>
            <th>Name</th>
            <th>Slug</th>
            <th>Description</th>
            <th>Actions</th>
          </tr>
        </thead>
        <tbody>
          <tr v-for="category in categories" :key="category.id">
            <td>
              <span class="category-name">{{ category.name }}</span>
            </td>
            <td>
              <code class="slug">{{ category.slug }}</code>
            </td>
            <td class="description">{{ category.description || '-' }}</td>
            <td>
              <div class="action-buttons">
                <button v-if="isAdmin" class="btn-icon edit" title="Edit" @click="editCategory(category)">
                  <svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                    <path d="M11 4H4a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h14a2 2 0 0 0 2-2v-7"></path>
                    <path d="M18.5 2.5a2.121 2.121 0 0 1 3 3L12 15l-4 1 1-4 9.5-9.5z"></path>
                  </svg>
                </button>
                <button v-if="isAdmin" class="btn-icon delete" title="Delete" @click="confirmDelete(category)">
                  <svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                    <polyline points="3 6 5 6 21 6"></polyline>
                    <path d="M19 6v14a2 2 0 0 1-2 2H7a2 2 0 0 1-2-2V6m3 0V4a2 2 0 0 1 2-2h4a2 2 0 0 1 2 2v2"></path>
                  </svg>
                </button>
              </div>
            </td>
          </tr>
        </tbody>
      </table>
      
      <div v-if="categories.length === 0" class="empty-state">
        <svg xmlns="http://www.w3.org/2000/svg" width="48" height="48" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1">
          <rect x="3" y="3" width="7" height="7"></rect>
          <rect x="14" y="3" width="7" height="7"></rect>
          <rect x="14" y="14" width="7" height="7"></rect>
          <rect x="3" y="14" width="7" height="7"></rect>
        </svg>
        <h3>No categories found</h3>
        <p>Start by adding your first category</p>
        <button class="btn btn-primary" @click="showModal = true">Add Category</button>
      </div>
    </div>
    
    <div v-if="showModal" class="modal-overlay" @click.self="closeModal">
      <div class="modal">
        <div class="modal-header">
          <h3>{{ editingCategory ? 'Edit Category' : 'Add Category' }}</h3>
          <button class="modal-close" @click="closeModal">&times;</button>
        </div>
        <form @submit.prevent="saveCategory">
          <div class="modal-body">
            <div class="form-group">
              <label for="name">Name</label>
              <input id="name" v-model="form.name" type="text" required placeholder="Category name">
            </div>
            <div class="form-group">
              <label for="slug">Slug</label>
              <input id="slug" v-model="form.slug" type="text" required placeholder="category-slug">
            </div>
            <div class="form-group">
              <label for="description">Description</label>
              <textarea id="description" v-model="form.description" rows="3" placeholder="Brief description"></textarea>
            </div>
          </div>
          <div class="modal-footer">
            <button type="button" class="btn btn-secondary" @click="closeModal">Cancel</button>
            <button type="submit" class="btn btn-primary">{{ editingCategory ? 'Update' : 'Create' }}</button>
          </div>
        </form>
      </div>
    </div>
    
    <div v-if="showDeleteModal" class="modal-overlay" @click.self="showDeleteModal = false">
      <div class="modal">
        <div class="modal-header">
          <h3>Delete Category</h3>
          <button class="modal-close" @click="showDeleteModal = false">&times;</button>
        </div>
        <div class="modal-body">
          <p>Are you sure you want to delete "<strong>{{ categoryToDelete?.name }}</strong>"?</p>
          <p class="warning-text">This action cannot be undone.</p>
        </div>
        <div class="modal-footer">
          <button class="btn btn-secondary" @click="showDeleteModal = false">Cancel</button>
          <button class="btn btn-danger" @click="deleteCategory">Delete</button>
        </div>
      </div>
    </div>
  </div>
</template>

<script>
import { ref, onMounted, watch } from 'vue'
import api from '../../api'

export default {
  name: 'Categories',
  setup() {
    const categories = ref([])
    const showModal = ref(false)
    const showDeleteModal = ref(false)
    const editingCategory = ref(null)
    const categoryToDelete = ref(null)
    const isAdmin = ref(false)
    
    const form = ref({
      name: '',
      slug: '',
      description: ''
    })
    
    const checkCurrentUserRole = async () => {
      try {
        const token = localStorage.getItem('admin_token')
        if (token) {
          const response = await api.get('/users/me/')
          const data = response.data
          console.log('User data:', data)
          const role = data?.profile?.role || data?.role
          const isSuperuser = data?.is_superuser
          isAdmin.value = role === 'admin' || role === 'super_user' || isSuperuser === true
          console.log('isAdmin:', isAdmin.value, 'role:', role, 'isSuperuser:', isSuperuser)
        }
      } catch (error) {
        console.error('Failed to get user role:', error)
        isAdmin.value = false
      }
    }
    
    const fetchCategories = async () => {
      try {
        const response = await api.get('/categories/')
        // Handle different response structures
        let data = response.data
        if (Array.isArray(data)) {
          // Filter out any null or undefined items and items with null ids
          categories.value = data.filter(category => category != null && category.id != null)
        } else if (data && Array.isArray(data.results)) {
          // Paginated response
          categories.value = (data.results || []).filter(category => category != null && category.id != null)
        } else {
          categories.value = []
        }
      } catch (error) {
        console.error('Failed to fetch categories:', error)
        categories.value = []
      }
    }
    
    const generateSlug = (name) => {
      return name.toLowerCase()
        .replace(/[^a-z0-9]+/g, '-')
        .replace(/(^-|-$)/g, '')
    }
    
    watch(() => form.value.name, (name) => {
      if (!editingCategory.value) {
        form.value.slug = generateSlug(name)
      }
    })
    
    const editCategory = (category) => {
      editingCategory.value = category
      form.value = { ...category }
      showModal.value = true
    }
    
    const closeModal = () => {
      showModal.value = false
      editingCategory.value = null
      form.value = { name: '', slug: '', description: '' }
    }
    
    const saveCategory = async () => {
      // Double-check admin permission
      if (!isAdmin.value) {
        showToast('You do not have permission to create categories', 'error')
        return
      }
      try {
        if (editingCategory.value) {
          const response = await api.put(`/categories/${form.value.slug}/`, form.value)
          const index = categories.value.findIndex(c => c.id === response.data.id)
          if (index !== -1) {
            categories.value[index] = response.data
          }
        } else {
          const response = await api.post('/categories/', form.value)
          categories.value.push(response.data)
        }
        closeModal()
      } catch (error) {
        console.error('Failed to save category:', error)
      }
    }
    
    const confirmDelete = (category) => {
      categoryToDelete.value = category
      showDeleteModal.value = true
    }
    
    const deleteCategory = async () => {
      // Double-check admin permission
      if (!isAdmin.value) {
        showToast('You do not have permission to delete categories', 'error')
        return
      }
      try {
        await api.delete(`/categories/${categoryToDelete.value.slug}/`)
        categories.value = categories.value.filter(c => c.id !== categoryToDelete.value.id)
        showDeleteModal.value = false
        categoryToDelete.value = null
      } catch (error) {
        console.error('Failed to delete category:', error)
      }
    }
    
    onMounted(() => {
      fetchCategories()
      checkCurrentUserRole()
    })
    
    return {
      categories,
      showModal,
      showDeleteModal,
      editingCategory,
      categoryToDelete,
      form,
      isAdmin,
      editCategory,
      closeModal,
      saveCategory,
      confirmDelete,
      deleteCategory
    }
  }
}
</script>

<style scoped>
.categories-page {
  max-width: 1000px;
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

.table-container {
  background: white;
  border-radius: var(--radius-lg);
  box-shadow: var(--shadow-sm);
  overflow: hidden;
}

.data-table {
  width: 100%;
  border-collapse: collapse;
}

.data-table th,
.data-table td {
  padding: var(--space-md);
  text-align: left;
  border-bottom: 1px solid var(--gray-100);
}

.data-table th {
  background: var(--gray-50);
  font-weight: 600;
  font-size: var(--text-sm);
  color: var(--text-light);
  text-transform: uppercase;
  letter-spacing: 0.5px;
}

.data-table tbody tr:hover {
  background: var(--gray-50);
}

.category-name {
  font-weight: 500;
}

.slug {
  font-family: var(--font-mono);
  font-size: var(--text-sm);
  background: var(--gray-100);
  padding: 2px 6px;
  border-radius: var(--radius-sm);
  color: var(--text-light);
}

.description {
  color: var(--text-muted);
  max-width: 300px;
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;
}

.action-buttons {
  display: flex;
  gap: var(--space-sm);
}

.btn-icon {
  width: 32px;
  height: 32px;
  border: none;
  border-radius: var(--radius-sm);
  cursor: pointer;
  display: flex;
  align-items: center;
  justify-content: center;
  transition: all var(--transition-fast);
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

.btn {
  display: inline-flex;
  align-items: center;
  gap: var(--space-sm);
  padding: var(--space-sm) var(--space-md);
  border-radius: var(--radius-md);
  font-weight: 500;
  cursor: pointer;
  border: none;
  font-size: var(--text-sm);
  transition: all var(--transition-fast);
}

.btn-primary {
  background: var(--primary);
  color: white;
}

.btn-primary:hover {
  background: var(--primary-dark);
}

.btn-secondary {
  background: var(--gray-100);
  color: var(--text);
}

.btn-secondary:hover {
  background: var(--gray-200);
}

.btn-danger {
  background: var(--danger);
  color: white;
}

.btn-danger:hover {
  background: #c82333;
}

.empty-state {
  text-align: center;
  padding: var(--space-3xl);
  color: var(--text-muted);
}

.empty-state svg {
  margin-bottom: var(--space-md);
}

.empty-state h3 {
  margin-bottom: var(--space-sm);
}

.empty-state p {
  margin-bottom: var(--space-lg);
}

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
  border-radius: var(--radius-lg);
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
}

.modal-close {
  background: none;
  border: none;
  font-size: var(--text-2xl);
  cursor: pointer;
  color: var(--text-muted);
}

.modal-body {
  padding: var(--space-lg);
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

.form-group input,
.form-group textarea {
  width: 100%;
  padding: var(--space-sm) var(--space-md);
  border: 1px solid var(--gray-300);
  border-radius: var(--radius-md);
  font-size: var(--text-sm);
  font-family: inherit;
}

.form-group input:focus,
.form-group textarea:focus {
  outline: none;
  border-color: var(--primary);
  box-shadow: 0 0 0 3px rgba(70, 130, 180, 0.1);
}

.modal-footer {
  display: flex;
  justify-content: flex-end;
  gap: var(--space-md);
  padding: var(--space-lg);
  border-top: 1px solid var(--gray-100);
}

.warning-text {
  color: var(--danger);
  font-size: var(--text-sm);
}

@media (max-width: 768px) {
  .page-header {
    flex-direction: column;
    align-items: flex-start;
    gap: var(--space-md);
  }
}
</style>
