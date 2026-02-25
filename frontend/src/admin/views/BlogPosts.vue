<template>
  <div class="blog-page">
    <div class="page-header">
      <div class="header-content">
        <h1>Blog Posts</h1>
        <p>Manage your blog content</p>
      </div>
      <router-link to="/admin/blog/new" class="btn btn-primary">
        <svg xmlns="http://www.w3.org/2000/svg" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
          <line x1="12" y1="5" x2="12" y2="19"></line>
          <line x1="5" y1="12" x2="19" y2="12"></line>
        </svg>
        Add Post
      </router-link>
    </div>
    
    <div class="filters-bar">
      <div class="search-box">
        <svg xmlns="http://www.w3.org/2000/svg" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
          <circle cx="11" cy="11" r="8"></circle>
          <line x1="21" y1="21" x2="16.65" y2="16.65"></line>
        </svg>
        <input v-model="search" type="text" placeholder="Search posts..." @input="fetchPosts">
      </div>
      <select v-model="statusFilter" class="filter-select" @change="fetchPosts">
        <option value="">All</option>
        <option value="published">Published</option>
        <option value="draft">Draft</option>
      </select>
    </div>
    
    <div class="table-container">
      <table class="data-table">
        <thead>
          <tr>
            <th>Image</th>
            <th>Title</th>
            <th>Author</th>
            <th>Categories</th>
            <th>Status</th>
            <th>Date</th>
            <th>Actions</th>
          </tr>
        </thead>
        <tbody>
          <tr v-for="post in posts" :key="post.id">
            <td>
              <img v-if="post.featured_image_url" :src="post.featured_image_url" :alt="post.title" class="table-thumb">
              <span v-else class="no-image">-</span>
            </td>
            <td>
              <router-link :to="'/admin/blog/' + post.slug + '/edit'" class="item-link">{{ post.title }}</router-link>
            </td>
            <td>{{ post.author?.username || '-' }}</td>
            <td>
              <span v-for="cat in post.categories?.slice(0, 2)" :key="cat.id" class="category-tag">
                {{ cat.name }}
              </span>
              <span v-if="post.categories?.length > 2" class="more-tag">+{{ post.categories.length - 2 }}</span>
            </td>
            <td>
              <span :class="['status-badge', post.is_published ? 'published' : 'draft']">
                {{ post.is_published ? 'Published' : 'Draft' }}
              </span>
            </td>
            <td>{{ formatDate(post.created_at) }}</td>
            <td>
              <div class="action-buttons">
                <router-link :to="'/admin/blog/' + post.slug + '/edit'" class="btn-icon edit" title="Edit">
                  <svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                    <path d="M11 4H4a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h14a2 2 0 0 0 2-2v-7"></path>
                    <path d="M18.5 2.5a2.121 2.121 0 0 1 3 3L12 15l-4 1 1-4 9.5-9.5z"></path>
                  </svg>
                </router-link>
                <button class="btn-icon delete" title="Delete" @click="confirmDelete(post)">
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
      
      <div v-if="posts.length === 0" class="empty-state">
        <svg xmlns="http://www.w3.org/2000/svg" width="48" height="48" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1">
          <path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"></path>
          <polyline points="14 2 14 8 20 8"></polyline>
        </svg>
        <h3>No blog posts found</h3>
        <p>Start by creating your first post</p>
        <router-link to="/admin/blog/new" class="btn btn-primary">Add Post</router-link>
      </div>
    </div>
    
    <div v-if="showDeleteModal" class="modal-overlay" @click.self="showDeleteModal = false">
      <div class="modal">
        <div class="modal-header">
          <h3>Delete Post</h3>
          <button class="modal-close" @click="showDeleteModal = false">&times;</button>
        </div>
        <div class="modal-body">
          <p>Are you sure you want to delete "<strong>{{ postToDelete?.title }}</strong>"?</p>
          <p class="warning-text">This action cannot be undone.</p>
        </div>
        <div class="modal-footer">
          <button class="btn btn-secondary" @click="showDeleteModal = false">Cancel</button>
          <button class="btn btn-danger" @click="deletePost">Delete</button>
        </div>
      </div>
    </div>
  </div>
</template>

<script>
import { ref, onMounted } from 'vue'
import api from '../../api'

export default {
  name: 'BlogPosts',
  setup() {
    const posts = ref([])
    const search = ref('')
    const statusFilter = ref('')
    const showDeleteModal = ref(false)
    const postToDelete = ref(null)
    
    const fetchPosts = async () => {
      try {
        const params = new URLSearchParams()
        if (search.value) params.append('search', search.value)
        if (statusFilter.value === 'published') params.append('is_published', 'true')
        if (statusFilter.value === 'draft') params.append('is_published', 'false')
        
        const response = await api.get(`/blog-posts/?${params.toString()}`)
        posts.value = response.data.results || response.data
      } catch (error) {
        console.error('Failed to fetch posts:', error)
      }
    }
    
    const formatDate = (dateStr) => {
      if (!dateStr) return '-'
      return new Date(dateStr).toLocaleDateString('en-US', {
        year: 'numeric',
        month: 'short',
        day: 'numeric'
      })
    }
    
    const confirmDelete = (post) => {
      postToDelete.value = post
      showDeleteModal.value = true
    }
    
    const deletePost = async () => {
      try {
        await api.delete(`/blog-posts/${postToDelete.value.slug}/`)
        posts.value = posts.value.filter(p => p.id !== postToDelete.value.id)
        showDeleteModal.value = false
        postToDelete.value = null
      } catch (error) {
        console.error('Failed to delete post:', error)
      }
    }
    
    onMounted(fetchPosts)
    
    return {
      posts,
      search,
      statusFilter,
      showDeleteModal,
      postToDelete,
      fetchPosts,
      formatDate,
      confirmDelete,
      deletePost
    }
  }
}
</script>

<style scoped>
.blog-page {
  max-width: 1400px;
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

.filters-bar {
  display: flex;
  gap: var(--space-md);
  margin-bottom: var(--space-lg);
}

.search-box {
  flex: 1;
  max-width: 400px;
  position: relative;
}

.search-box svg {
  position: absolute;
  left: var(--space-md);
  top: 50%;
  transform: translateY(-50%);
  color: var(--text-muted);
}

.search-box input {
  width: 100%;
  padding: var(--space-sm) var(--space-md) var(--space-sm) 44px;
  border: 1px solid var(--gray-300);
  border-radius: var(--radius-md);
  font-size: var(--text-sm);
}

.search-box input:focus {
  outline: none;
  border-color: var(--primary);
  box-shadow: 0 0 0 3px rgba(70, 130, 180, 0.1);
}

.filter-select {
  padding: var(--space-sm) var(--space-md);
  border: 1px solid var(--gray-300);
  border-radius: var(--radius-md);
  font-size: var(--text-sm);
  background: white;
  cursor: pointer;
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

.table-thumb {
  width: 60px;
  height: 40px;
  object-fit: cover;
  border-radius: var(--radius-sm);
}

.no-image {
  color: var(--text-muted);
}

.item-link {
  color: var(--text);
  text-decoration: none;
  font-weight: 500;
}

.item-link:hover {
  color: var(--primary);
}

.category-tag {
  display: inline-block;
  background: var(--gray-100);
  color: var(--text-light);
  padding: 2px 8px;
  border-radius: var(--radius-sm);
  font-size: var(--text-xs);
  margin-right: 4px;
}

.more-tag {
  color: var(--text-muted);
  font-size: var(--text-xs);
}

.status-badge {
  display: inline-block;
  padding: 4px 10px;
  border-radius: var(--radius-sm);
  font-size: var(--text-xs);
  font-weight: 500;
}

.status-badge.published {
  background: var(--success-light);
  color: var(--success);
}

.status-badge.draft {
  background: var(--gray-100);
  color: var(--gray-600);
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
  text-decoration: none;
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
  text-decoration: none;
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
  max-width: 400px;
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

.warning-text {
  color: var(--danger);
  font-size: var(--text-sm);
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
  
  .filters-bar {
    flex-direction: column;
  }
  
  .search-box {
    max-width: 100%;
  }
  
  .data-table {
    display: block;
    overflow-x: auto;
  }
}
</style>
