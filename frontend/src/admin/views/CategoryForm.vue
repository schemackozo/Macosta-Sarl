<template>
  <div class="category-form-page">
    <div class="page-header">
      <div class="header-content">
        <router-link to="/admin/categories" class="back-link">
          <svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
            <line x1="19" y1="12" x2="5" y2="12"></line>
            <polyline points="12 19 5 12 12 5"></polyline>
          </svg>
          Back to Categories
        </router-link>
        <h1>{{ isEditing ? 'Edit Category' : 'Add New Category' }}</h1>
        <p>{{ isEditing ? 'Update category details' : 'Create a new category' }}</p>
      </div>
    </div>
    
    <form @submit.prevent="saveCategory" class="form-container">
      <div v-if="error" class="error-message">{{ error }}</div>
      
      <div class="form-group">
        <label for="name">Category Name *</label>
        <input id="name" v-model="form.name" type="text" required placeholder="Enter category name">
      </div>
      
      <div class="form-group">
        <label for="slug">URL Slug</label>
        <input id="slug" v-model="form.slug" type="text" placeholder="auto-generated-from-name">
      </div>
      
      <div class="form-group">
        <label for="description">Description</label>
        <textarea id="description" v-model="form.description" rows="4" placeholder="Category description"></textarea>
      </div>
      
      <div class="form-actions">
        <router-link to="/admin/categories" class="btn btn-secondary">Cancel</router-link>
        <button type="submit" class="btn btn-primary" :disabled="saving">
          {{ saving ? 'Saving...' : (isEditing ? 'Update Category' : 'Create Category') }}
        </button>
      </div>
    </form>
  </div>
</template>

<script>
import { ref, computed, onMounted, watch } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import api from '../../api'

export default {
  name: 'CategoryForm',
  setup() {
    const route = useRoute()
    const router = useRouter()
    const isEditing = computed(() => !!route.params.slug)
    const saving = ref(false)
    const error = ref('')
    const isAdmin = ref(false)
    
    const form = ref({
      name: '',
      slug: '',
      description: ''
    })
    
    // Check admin permissions
    const checkPermissions = () => {
      const userStr = localStorage.getItem('user')
      if (userStr) {
        const user = JSON.parse(userStr)
        isAdmin.value = user.role === 'admin' || user.role === 'super_user' || user.is_superuser
      }
      
      // Redirect non-admins to categories page
      if (!isAdmin.value && !isEditing.value) {
        router.push('/admin/categories')
      }
    }
    
    // Auto-generate slug from name
    watch(() => form.value.name, (name) => {
      if (!isEditing.value) {
        form.value.slug = name
          .toLowerCase()
          .replace(/[^a-z0-9]+/g, '-')
          .replace(/(^-|-$)/g, '')
      }
    })
    
    const fetchCategory = async () => {
      try {
        const response = await api.get(`/categories/${route.params.slug}/`)
        const category = response.data
        form.value = {
          name: category.name || '',
          slug: category.slug || '',
          description: category.description || ''
        }
      } catch (err) {
        error.value = 'Failed to load category'
        console.error('Failed to fetch category:', err)
      }
    }
    
    const saveCategory = async () => {
      saving.value = true
      error.value = ''
      
      try {
        if (isEditing.value) {
          await api.put(`/categories/${route.params.slug}/`, form.value)
        } else {
          await api.post('/categories/', form.value)
        }
        
        router.push('/admin/categories')
      } catch (err) {
        error.value = err.response?.data?.detail || 'Failed to save category'
        console.error('Failed to save category:', err)
      } finally {
        saving.value = false
      }
    }
    
    onMounted(() => {
      checkPermissions()
      if (isEditing.value) {
        fetchCategory()
      }
    })
    
    return {
      form,
      isEditing,
      saving,
      error,
      isAdmin,
      saveCategory
    }
  }
}
</script>

<style scoped>
.category-form-page {
  max-width: 600px;
  margin: 0 auto;
}

.page-header {
  margin-bottom: var(--space-xl);
}

.back-link {
  display: inline-flex;
  align-items: center;
  gap: var(--space-sm);
  color: var(--text-muted);
  text-decoration: none;
  font-size: var(--text-sm);
  margin-bottom: var(--space-md);
}

.back-link:hover {
  color: var(--primary);
}

.page-header h1 {
  font-size: var(--text-3xl);
  margin-bottom: var(--space-xs);
}

.page-header p {
  color: var(--text-muted);
  margin: 0;
}

.form-container {
  background: white;
  border-radius: var(--radius-lg);
  padding: var(--space-xl);
  box-shadow: var(--shadow-sm);
}

.form-group {
  margin-bottom: var(--space-lg);
}

.form-group label {
  display: block;
  margin-bottom: var(--space-sm);
  font-weight: 500;
  color: var(--text);
}

.form-group input[type="text"],
.form-group textarea {
  width: 100%;
  padding: var(--space-md);
  border: 1px solid var(--gray-300);
  border-radius: var(--radius-md);
  font-size: var(--text-base);
  transition: all var(--transition-fast);
}

.form-group input:focus,
.form-group textarea:focus {
  outline: none;
  border-color: var(--primary);
  box-shadow: 0 0 0 3px rgba(70, 130, 180, 0.1);
}

.form-actions {
  display: flex;
  justify-content: flex-end;
  gap: var(--space-md);
  margin-top: var(--space-xl);
  padding-top: var(--space-xl);
  border-top: 1px solid var(--gray-100);
}

.btn {
  display: inline-flex;
  align-items: center;
  gap: var(--space-sm);
  padding: var(--space-md) var(--space-xl);
  border-radius: var(--radius-md);
  font-weight: 500;
  cursor: pointer;
  border: none;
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

.btn-secondary {
  background: var(--gray-100);
  color: var(--text);
}

.btn-secondary:hover {
  background: var(--gray-200);
}

.error-message {
  background: var(--danger-light);
  color: var(--danger);
  padding: var(--space-md);
  border-radius: var(--radius-md);
  margin-bottom: var(--space-lg);
}
</style>
