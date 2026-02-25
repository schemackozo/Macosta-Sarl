<template>
  <div class="dashboard">
    <!-- Toast Notification -->
    <Transition name="fade">
      <div v-if="toast.show" :class="['toast', toast.type]">
        <i :class="toast.icon"></i>
        <span>{{ toast.message }}</span>
      </div>
    </Transition>

    <div class="page-header">
      <div class="header-content">
        <h1>Dashboard</h1>
        <p class="page-subtitle">Welcome back, <strong>{{ userName }}</strong>!</p>
      </div>
      <div class="header-actions">
        <button class="btn btn-outline" @click="refreshData" :disabled="loading">
          <i :class="loading ? 'fas fa-spinner fa-spin' : 'fas fa-sync-alt'"></i>
          {{ loading ? 'Refreshing...' : 'Refresh' }}
        </button>
      </div>
    </div>
    
    <div class="stats-grid row">
      <div class="col-sm-6 col-lg-3">
        <div class="stat-card" @click="navigateTo('/admin/projects')">
          <div class="stat-icon projects">
            <i class="fas fa-building"></i>
          </div>
          <div class="stat-content">
            <span class="stat-value">{{ stats.projects }}</span>
            <span class="stat-label">Projects</span>
          </div>
          <div class="stat-trend up" v-if="stats.projects > 0">
            <i class="fas fa-arrow-up"></i>
          </div>
        </div>
      </div>
      
      <div class="col-sm-6 col-lg-3">
        <div class="stat-card" @click="navigateTo('/admin/blog')">
          <div class="stat-icon blog">
            <i class="fas fa-newspaper"></i>
          </div>
          <div class="stat-content">
            <span class="stat-value">{{ stats.blogPosts }}</span>
            <span class="stat-label">Blog Posts</span>
          </div>
          <div class="stat-trend up" v-if="stats.blogPosts > 0">
            <i class="fas fa-arrow-up"></i>
          </div>
        </div>
      </div>
      
      <div class="col-sm-6 col-lg-3">
        <div class="stat-card" @click="navigateTo('/admin/categories')">
          <div class="stat-icon categories">
            <i class="fas fa-th-large"></i>
          </div>
          <div class="stat-content">
            <span class="stat-value">{{ stats.categories }}</span>
            <span class="stat-label">Categories</span>
          </div>
          <div class="stat-trend up" v-if="stats.categories > 0">
            <i class="fas fa-arrow-up"></i>
          </div>
        </div>
      </div>
      
      <div class="col-sm-6 col-lg-3">
        <div class="stat-card" @click="navigateTo('/admin/users')">
          <div class="stat-icon users">
            <i class="fas fa-users"></i>
          </div>
          <div class="stat-content">
            <span class="stat-value">{{ stats.users }}</span>
            <span class="stat-label">Users</span>
          </div>
          <div class="stat-trend up" v-if="stats.users > 0">
            <i class="fas fa-arrow-up"></i>
          </div>
        </div>
      </div>
    </div>
    
    <div class="dashboard-grid row">
      <div class="col-md-12 col-lg-6">
        <div class="card-header">
          <div class="card-title-group">
            <div class="card-icon">
              <i class="fas fa-building"></i>
            </div>
            <div class="card-title">
              <h3>Recent Projects</h3>
              <p>Latest construction projects</p>
            </div>
          </div>
          <router-link to="/admin/projects/new" class="btn btn-primary btn-sm">
            <i class="fas fa-plus"></i> Add
          </router-link>
        </div>
        <div class="card-content">
          <div v-if="recentProjects.length === 0" class="empty-state">
            <i class="fas fa-hard-hat"></i>
            <p>No projects yet</p>
            <router-link to="/admin/projects/new" class="btn btn-primary">Add Project</router-link>
          </div>
          <div v-else class="project-list">
            <div v-for="project in recentProjects" :key="project.id" class="project-item" @click="navigateTo(`/admin/projects/${project.slug}`)">
              <div class="project-thumb-wrapper">
                <img v-if="project.featured_image_url" :src="project.featured_image_url" :alt="project.title" class="project-thumb">
                <div v-else class="project-thumb-placeholder">
                  <i class="fas fa-image"></i>
                </div>
              </div>
              <div class="project-info">
                <h4>{{ project.title }}</h4>
                <div class="project-meta">
                  <span :class="['status-badge', project.status]">{{ formatStatus(project.status) }}</span>
                  <span class="project-date"><i class="fas fa-calendar-alt"></i> {{ formatDate(project.start_date) }}</span>
                </div>
              </div>
              <div class="project-actions">
                <i class="fas fa-chevron-right"></i>
              </div>
            </div>
          </div>
        </div>
        <div class="card-footer" v-if="recentProjects.length > 0">
          <router-link to="/admin/projects" class="view-all">View all projects <i class="fas fa-arrow-right"></i></router-link>
        </div>
      </div>
      
      <div class="col-md-12 col-lg-6">
        <div class="card-header">
          <div class="card-title-group">
            <div class="card-icon blog">
              <i class="fas fa-newspaper"></i>
            </div>
            <div class="card-title">
              <h3>Recent Blog Posts</h3>
              <p>Latest articles and updates</p>
            </div>
          </div>
          <router-link to="/admin/blog/new" class="btn btn-primary btn-sm">
            <i class="fas fa-plus"></i> Add
          </router-link>
        </div>
        <div class="card-content">
          <div v-if="recentPosts.length === 0" class="empty-state">
            <i class="fas fa-pen-fancy"></i>
            <p>No blog posts yet</p>
            <router-link to="/admin/blog/new" class="btn btn-primary">Add Post</router-link>
          </div>
          <div v-else class="post-list">
            <div v-for="post in recentPosts" :key="post.id" class="post-item" @click="navigateTo(`/admin/blog/${post.slug}/edit`)">
              <div class="post-content">
                <h4>{{ post.title }}</h4>
                <div class="post-meta">
                  <span class="post-author"><i class="fas fa-user"></i> {{ post.author?.username || 'Unknown' }}</span>
                  <span class="post-date"><i class="fas fa-calendar-alt"></i> {{ formatDate(post.created_at) }}</span>
                </div>
              </div>
              <div class="post-status">
                <span :class="['status-badge', post.is_published ? 'published' : 'draft']">
                  <i :class="post.is_published ? 'fas fa-check' : 'fas fa-edit'"></i>
                  {{ post.is_published ? 'Published' : 'Draft' }}
                </span>
                <i class="fas fa-chevron-right"></i>
              </div>
            </div>
          </div>
        </div>
        <div class="card-footer" v-if="recentPosts.length > 0">
          <router-link to="/admin/blog" class="view-all">View all posts <i class="fas fa-arrow-right"></i></router-link>
        </div>
      </div>
    </div>

    <!-- Quick Actions -->
    <div class="quick-actions">
      <h3><i class="fas fa-bolt"></i> Quick Actions</h3>
      <div class="actions-grid">
        <router-link to="/admin/projects/new" class="action-card">
          <i class="fas fa-plus-circle"></i>
          <span>New Project</span>
        </router-link>
        <router-link to="/admin/blog/new" class="action-card">
          <i class="fas fa-pen-square"></i>
          <span>New Blog Post</span>
        </router-link>
        <router-link to="/admin/categories" class="action-card">
          <i class="fas fa-folder-plus"></i>
          <span>New Category</span>
        </router-link>
        <router-link to="/admin/users/new" class="action-card" v-if="isAdmin">
          <i class="fas fa-user-plus"></i>
          <span>New User</span>
        </router-link>
      </div>
    </div>
  </div>
</template>

<script>
import { ref, reactive, onMounted, onUnmounted, computed } from 'vue'
import { useRouter } from 'vue-router'
import api from '../../api'

export default {
  name: 'Dashboard',
  setup() {
    const router = useRouter()
    const loading = ref(false)
    const userName = ref('Admin')
    const isAdmin = ref(false)
    
    const toast = reactive({
      show: false,
      message: '',
      type: 'success',
      icon: 'fas fa-check-circle'
    })

    const stats = ref({
      projects: 0,
      blogPosts: 0,
      categories: 0,
      users: 0
    })
    
    const recentProjects = ref([])
    const recentPosts = ref([])
    
    let refreshInterval = null

    const showToast = (message, type = 'success') => {
      toast.message = message
      toast.type = type
      toast.icon = type === 'success' ? 'fas fa-check-circle' : type === 'error' ? 'fas fa-exclamation-circle' : 'fas fa-info-circle'
      toast.show = true
      setTimeout(() => { toast.show = false }, 3000)
    }

    const fetchStats = async () => {
      try {
        const [projectsRes, postsRes, categoriesRes, userRes] = await Promise.all([
          api.get('/projects/'),
          api.get('/blog-posts/'),
          api.get('/categories/'),
          api.get('/users/me/')
        ])
        
        stats.value = {
          projects: projectsRes.data.count || projectsRes.data.length || 0,
          blogPosts: postsRes.data.count || postsRes.data.length || 0,
          categories: categoriesRes.data.count || categoriesRes.data.length || 0,
          users: 0
        }
        
        recentProjects.value = (projectsRes.data.results || projectsRes.data || []).slice(0, 5)
        recentPosts.value = (postsRes.data.results || postsRes.data || []).slice(0, 5)
        
        // Check admin status
        const role = userRes.data.profile?.role
        const isSuperUser = userRes.data.is_superuser
        isAdmin.value = role === 'admin' || role === 'super_user' || isSuperUser
        
        // Store user name
        userName.value = userRes.data.username || 'Admin'
        
      } catch (error) {
        console.error('Failed to fetch stats:', error)
        if (error.response?.status === 401) {
          showToast('Session expired. Please login again.', 'error')
          router.push('/admin/login')
        }
      }
    }

    const fetchUsers = async () => {
      try {
        const response = await api.get('/users/')
        stats.value.users = response.data.count || response.data.length || 0
      } catch (error) {
        console.error('Failed to fetch users:', error)
      }
    }
    
    const refreshData = async () => {
      loading.value = true
      await fetchStats()
      await fetchUsers()
      loading.value = false
      showToast('Dashboard data refreshed!', 'success')
    }
    
    const formatDate = (dateStr) => {
      if (!dateStr) return '-'
      return new Date(dateStr).toLocaleDateString('en-US', {
        year: 'numeric',
        month: 'short',
        day: 'numeric'
      })
    }
    
    const formatStatus = (status) => {
      if (!status) return '-'
      return status.replace(/_/g, ' ').replace(/\b\w/g, l => l.toUpperCase())
    }

    const navigateTo = (path) => {
      router.push(path)
    }

    onMounted(async () => {
      await fetchStats()
      await fetchUsers()
      
      // Auto-refresh every 30 seconds
      refreshInterval = setInterval(async () => {
        await fetchStats()
      }, 30000)
    })

    onUnmounted(() => {
      if (refreshInterval) {
        clearInterval(refreshInterval)
      }
    })
    
    return {
      stats,
      recentProjects,
      recentPosts,
      loading,
      userName,
      isAdmin,
      toast,
      formatDate,
      formatStatus,
      refreshData,
      navigateTo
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

/* Dashboard */
.dashboard {
  max-width: 1400px;
  margin: 0 auto;
}

.page-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: var(--space-xl);
  padding-bottom: var(--space-lg);
  border-bottom: 1px solid var(--gray-200);
}

.page-header h1 {
  font-size: var(--text-3xl);
  margin-bottom: var(--space-xs);
}

.page-subtitle {
  color: var(--text-muted);
  font-size: var(--text-base);
  margin: 0;
}

.header-actions {
  display: flex;
  gap: var(--space-md);
}

/* Stats Grid */
.stats-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(240px, 1fr));
  gap: var(--space-lg);
  margin-bottom: var(--space-2xl);
}

.stat-card {
  background: white;
  border-radius: var(--radius-xl);
  padding: var(--space-lg);
  display: flex;
  align-items: center;
  gap: var(--space-md);
  box-shadow: var(--shadow-sm);
  transition: all 0.3s ease;
  cursor: pointer;
  position: relative;
  overflow: hidden;
}

.stat-card::before {
  content: '';
  position: absolute;
  top: 0;
  left: 0;
  right: 0;
  height: 4px;
  background: var(--primary);
  transform: scaleX(0);
  transition: transform 0.3s ease;
}

.stat-card:hover {
  transform: translateY(-4px);
  box-shadow: var(--shadow-lg);
}

.stat-card:hover::before {
  transform: scaleX(1);
}

.stat-icon {
  width: 56px;
  height: 56px;
  border-radius: var(--radius-lg);
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 1.5rem;
  color: white;
}

.stat-icon.projects {
  background: linear-gradient(135deg, #4682b4, #3a6d96);
}

.stat-icon.blog {
  background: linear-gradient(135deg, #28a745, #1e7e34);
}

.stat-icon.categories {
  background: linear-gradient(135deg, #6f42c1, #5a32a3);
}

.stat-icon.users {
  background: linear-gradient(135deg, #17a2b8, #117a8b);
}

.stat-content {
  display: flex;
  flex-direction: column;
  flex: 1;
}

.stat-value {
  font-size: var(--text-3xl);
  font-weight: 700;
  color: var(--text);
  line-height: 1;
}

.stat-label {
  font-size: var(--text-sm);
  color: var(--text-muted);
  margin-top: var(--space-xs);
}

.stat-trend {
  position: absolute;
  top: var(--space-md);
  right: var(--space-md);
  width: 28px;
  height: 28px;
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 0.75rem;
}

.stat-trend.up {
  background: #d4edda;
  color: #155724;
}

/* Dashboard Grid */
.dashboard-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(400px, 1fr));
  gap: var(--space-xl);
  margin-bottom: var(--space-2xl);
}

.card {
  background: white;
  border-radius: var(--radius-xl);
  box-shadow: var(--shadow-sm);
  overflow: hidden;
  transition: box-shadow 0.3s ease;
}

.card:hover {
  box-shadow: var(--shadow-md);
}

.card-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: var(--space-lg);
  border-bottom: 1px solid var(--gray-100);
}

.card-title-group {
  display: flex;
  align-items: center;
  gap: var(--space-md);
}

.card-icon {
  width: 44px;
  height: 44px;
  border-radius: var(--radius-md);
  display: flex;
  align-items: center;
  justify-content: center;
  background: var(--primary);
  color: white;
  font-size: 1.1rem;
}

.card-icon.blog {
  background: linear-gradient(135deg, #28a745, #1e7e34);
}

.card-title h3 {
  font-size: 1.1rem;
  font-weight: 600;
  color: var(--gray-800);
  margin: 0 0 4px 0;
}

.card-title p {
  font-size: 0.8rem;
  color: var(--text-muted);
  margin: 0;
}

.btn-sm {
  padding: 6px 12px;
  font-size: 0.8rem;
}

.card-content {
  padding: var(--space-md);
}

.card-footer {
  padding: var(--space-md) var(--space-lg);
  border-top: 1px solid var(--gray-100);
  text-align: center;
}

.empty-state {
  text-align: center;
  padding: var(--space-2xl);
  color: var(--text-muted);
}

.empty-state i {
  font-size: 3rem;
  margin-bottom: var(--space-md);
  color: var(--gray-300);
}

.empty-state p {
  margin-bottom: var(--space-md);
}

/* Project List */
.project-list,
.post-list {
  display: flex;
  flex-direction: column;
  gap: var(--space-sm);
}

.project-item {
  display: flex;
  align-items: center;
  gap: var(--space-md);
  padding: var(--space-sm);
  border-radius: var(--radius-md);
  transition: all 0.2s ease;
  cursor: pointer;
}

.project-item:hover {
  background: var(--gray-50);
}

.project-thumb-wrapper {
  width: 48px;
  height: 48px;
  border-radius: var(--radius-md);
  overflow: hidden;
  flex-shrink: 0;
}

.project-thumb {
  width: 100%;
  height: 100%;
  object-fit: cover;
}

.project-thumb-placeholder {
  width: 100%;
  height: 100%;
  background: var(--gray-100);
  display: flex;
  align-items: center;
  justify-content: center;
  color: var(--gray-400);
}

.project-info {
  flex: 1;
  min-width: 0;
}

.project-info h4 {
  font-size: 0.9rem;
  font-weight: 500;
  color: var(--gray-800);
  margin: 0 0 6px 0;
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
}

.project-meta {
  display: flex;
  align-items: center;
  gap: var(--space-sm);
  flex-wrap: wrap;
}

.project-date {
  font-size: 0.75rem;
  color: var(--text-muted);
  display: flex;
  align-items: center;
  gap: 4px;
}

.project-actions {
  color: var(--gray-400);
  font-size: 0.8rem;
}

.project-item:hover .project-actions {
  color: var(--primary);
}

/* Post List */
.post-item {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: var(--space-sm);
  border-radius: var(--radius-md);
  transition: all 0.2s ease;
  cursor: pointer;
}

.post-item:hover {
  background: var(--gray-50);
}

.post-content {
  flex: 1;
  min-width: 0;
}

.post-content h4 {
  font-size: 0.9rem;
  font-weight: 500;
  color: var(--gray-800);
  margin: 0 0 6px 0;
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
}

.post-meta {
  display: flex;
  align-items: center;
  gap: var(--space-sm);
  font-size: 0.75rem;
  color: var(--text-muted);
}

.post-meta span {
  display: flex;
  align-items: center;
  gap: 4px;
}

.post-status {
  display: flex;
  align-items: center;
  gap: var(--space-sm);
  color: var(--gray-400);
  font-size: 0.8rem;
}

.post-item:hover .post-status {
  color: var(--primary);
}

/* Status Badges */
.status-badge {
  display: inline-flex;
  align-items: center;
  gap: 4px;
  padding: 3px 8px;
  border-radius: 20px;
  font-size: 0.7rem;
  font-weight: 500;
  text-transform: capitalize;
}

.status-badge.planning {
  background: var(--gray-100);
  color: var(--gray-600);
}

.status-badge.in_progress {
  background: #d1ecf1;
  color: #0c5460;
}

.status-badge.completed {
  background: #d4edda;
  color: #155724;
}

.status-badge.on_hold {
  background: #fff3cd;
  color: #856404;
}

.status-badge.published {
  background: #d4edda;
  color: #155724;
}

.status-badge.draft {
  background: var(--gray-100);
  color: var(--gray-600);
}

/* Buttons */
.btn {
  display: inline-flex;
  align-items: center;
  gap: 8px;
  padding: var(--space-sm) var(--space-md);
  border-radius: var(--radius-md);
  font-weight: 500;
  text-decoration: none;
  cursor: pointer;
  border: none;
  font-size: 0.9rem;
  transition: all 0.2s ease;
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

.btn-outline {
  background: white;
  border: 2px solid var(--gray-200);
  color: var(--gray-600);
}

.btn-outline:hover:not(:disabled) {
  border-color: var(--primary);
  color: var(--primary);
}

.btn-outline:disabled {
  opacity: 0.6;
  cursor: not-allowed;
}

.view-all {
  color: var(--primary);
  text-decoration: none;
  font-size: 0.85rem;
  font-weight: 500;
  display: inline-flex;
  align-items: center;
  gap: 6px;
}

.view-all:hover {
  text-decoration: underline;
}

/* Quick Actions */
.quick-actions {
  margin-top: var(--space-xl);
}

.quick-actions h3 {
  font-size: 1.1rem;
  font-weight: 600;
  color: var(--gray-700);
  margin-bottom: var(--space-lg);
  display: flex;
  align-items: center;
  gap: 8px;
}

.quick-actions h3 i {
  color: var(--primary);
}

.actions-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(150px, 1fr));
  gap: var(--space-md);
}

.action-card {
  background: white;
  border-radius: var(--radius-lg);
  padding: var(--space-lg);
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: var(--space-sm);
  text-decoration: none;
  color: var(--gray-700);
  box-shadow: var(--shadow-sm);
  transition: all 0.2s ease;
}

.action-card:hover {
  transform: translateY(-2px);
  box-shadow: var(--shadow-md);
  color: var(--primary);
}

.action-card i {
  font-size: 1.5rem;
  color: var(--primary);
}

.action-card span {
  font-size: 0.85rem;
  font-weight: 500;
}

@media (max-width: 768px) {
  .page-header {
    flex-direction: column;
    align-items: flex-start;
    gap: var(--space-md);
  }
  
  .dashboard-grid {
    grid-template-columns: 1fr;
  }
  
  .stats-grid {
    grid-template-columns: repeat(2, 1fr);
  }
  
  .stat-card {
    padding: var(--space-md);
  }
  
  .stat-value {
    font-size: var(--text-2xl);
  }
  
  .actions-grid {
    grid-template-columns: repeat(2, 1fr);
  }
}

@media (max-width: 480px) {
  .stats-grid {
    grid-template-columns: 1fr;
  }
}
</style>
