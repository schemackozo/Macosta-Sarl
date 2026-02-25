<template>
  <div class="projects-page">
    <div class="page-header">
      <div class="header-content">
        <h1>Projects</h1>
        <p>Manage your construction projects</p>
      </div>
      <router-link to="/admin/projects/new" class="btn btn-primary">
        <svg xmlns="http://www.w3.org/2000/svg" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
          <line x1="12" y1="5" x2="12" y2="19"></line>
          <line x1="5" y1="12" x2="19" y2="12"></line>
        </svg>
        Add Project
      </router-link>
    </div>
    
    <div class="filters-bar">
      <div class="search-box">
        <svg xmlns="http://www.w3.org/2000/svg" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
          <circle cx="11" cy="11" r="8"></circle>
          <line x1="21" y1="21" x2="16.65" y2="16.65"></line>
        </svg>
        <input v-model="search" type="text" placeholder="Search projects..." @input="fetchProjects">
      </div>
      <select v-model="statusFilter" class="filter-select" @change="fetchProjects">
        <option value="">All Status</option>
        <option value="planning">Planning</option>
        <option value="in_progress">In Progress</option>
        <option value="completed">Completed</option>
        <option value="on_hold">On Hold</option>
      </select>
    </div>
    
    <div class="table-container">
      <table class="data-table">
        <thead>
          <tr>
            <th>Image</th>
            <th>Title</th>
            <th>Category</th>
            <th>Client</th>
            <th>Status</th>
            <th>Start Date</th>
            <th>Actions</th>
          </tr>
        </thead>
        <tbody>
          <tr v-for="project in projects" :key="project.id">
            <td>
              <img v-if="project.featured_image_url" :src="project.featured_image_url" :alt="project.title" class="table-thumb">
              <span v-else class="no-image">-</span>
            </td>
            <td>
              <router-link :to="'/admin/projects/' + project.slug + '/edit'" class="item-link">{{ project.title }}</router-link>
            </td>
            <td>{{ project.category?.name || '-' }}</td>
            <td>{{ project.technical_partner }}</td>
            <td>
              <span :class="['status-badge', project.status]">{{ formatStatus(project.status) }}</span>
            </td>
            <td>{{ formatDate(project.start_date) }}</td>
            <td>
              <div class="action-buttons">
                <router-link :to="'/admin/projects/' + project.slug + '/edit'" class="btn-icon edit" title="Edit">
                  <svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                    <path d="M11 4H4a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h14a2 2 0 0 0 2-2v-7"></path>
                    <path d="M18.5 2.5a2.121 2.121 0 0 1 3 3L12 15l-4 1 1-4 9.5-9.5z"></path>
                  </svg>
                </router-link>
                <button class="btn-icon delete" title="Delete" @click="confirmDelete(project)">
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
      
      <div v-if="projects.length === 0" class="empty-state">
        <svg xmlns="http://www.w3.org/2000/svg" width="48" height="48" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1">
          <path d="M22 19a2 2 0 0 1-2 2H4a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h5l2 3h9a2 2 0 0 1 2 2z"></path>
        </svg>
        <h3>No projects found</h3>
        <p>Start by adding your first project</p>
        <router-link to="/admin/projects/new" class="btn btn-primary">Add Project</router-link>
      </div>
    </div>
    
    <div v-if="showDeleteModal" class="modal-overlay" @click.self="showDeleteModal = false">
      <div class="modal">
        <div class="modal-header">
          <h3>Delete Project</h3>
          <button class="modal-close" @click="showDeleteModal = false">&times;</button>
        </div>
        <div class="modal-body">
          <p>Are you sure you want to delete "<strong>{{ projectToDelete?.title }}</strong>"?</p>
          <p class="warning-text">This action cannot be undone.</p>
        </div>
        <div class="modal-footer">
          <button class="btn btn-secondary" @click="showDeleteModal = false">Cancel</button>
          <button class="btn btn-danger" @click="deleteProject">Delete</button>
        </div>
      </div>
    </div>
  </div>
</template>

<script>
import { ref, onMounted } from 'vue'
import api from '../../api'

export default {
  name: 'Projects',
  setup() {
    const projects = ref([])
    const search = ref('')
    const statusFilter = ref('')
    const showDeleteModal = ref(false)
    const projectToDelete = ref(null)
    
    const fetchProjects = async () => {
      try {
        const params = new URLSearchParams()
        if (search.value) params.append('search', search.value)
        if (statusFilter.value) params.append('status', statusFilter.value)
        
        const response = await api.get(`/projects/?${params.toString()}`)
        projects.value = response.data.results || response.data
      } catch (error) {
        console.error('Failed to fetch projects:', error)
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
    
    const formatStatus = (status) => {
      return status?.replace('_', ' ') || status
    }
    
    const confirmDelete = (project) => {
      projectToDelete.value = project
      showDeleteModal.value = true
    }
    
    const deleteProject = async () => {
      try {
        await api.delete(`/projects/${projectToDelete.value.slug}/`)
        projects.value = projects.value.filter(p => p.id !== projectToDelete.value.id)
        showDeleteModal.value = false
        projectToDelete.value = null
      } catch (error) {
        console.error('Failed to delete project:', error)
      }
    }
    
    onMounted(fetchProjects)
    
    return {
      projects,
      search,
      statusFilter,
      showDeleteModal,
      projectToDelete,
      fetchProjects,
      formatDate,
      formatStatus,
      confirmDelete,
      deleteProject
    }
  }
}
</script>

<style scoped>
.projects-page {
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
  transition: all var(--transition-fast);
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

.status-badge {
  display: inline-block;
  padding: 4px 10px;
  border-radius: var(--radius-sm);
  font-size: var(--text-xs);
  font-weight: 500;
  text-transform: capitalize;
}

.status-badge.planning {
  background: var(--gray-100);
  color: var(--gray-600);
}

.status-badge.in_progress {
  background: var(--info-light);
  color: var(--info);
}

.status-badge.completed {
  background: var(--success-light);
  color: var(--success);
}

.status-badge.on_hold {
  background: var(--warning-light);
  color: #856404;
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
