<template>
  <div class="blogpost-form-page">
    <div class="page-header">
      <div class="header-content">
        <router-link to="/admin/blog" class="back-link">
          <svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
            <line x1="19" y1="12" x2="5" y2="12"></line>
            <polyline points="12 19 5 12 12 5"></polyline>
          </svg>
          Back to Blog Posts
        </router-link>
        <h1>{{ isEditing ? 'Edit Blog Post' : 'Add New Blog Post' }}</h1>
        <p>{{ isEditing ? 'Update blog post details' : 'Create a new blog post' }}</p>
      </div>
    </div>
    
    <form @submit.prevent="saveBlogPost" class="form-container">
      <div v-if="error" class="error-message">{{ error }}</div>
      
      <div class="form-row">
        <div class="form-group">
          <label for="title">Title *</label>
          <input id="title" v-model="form.title" type="text" required placeholder="Enter blog post title">
        </div>
      </div>
      
      <div class="form-row">
        <div class="form-group">
          <label for="slug">URL Slug</label>
          <input id="slug" v-model="form.slug" type="text" placeholder="auto-generated-from-title">
        </div>
          
        <div class="form-group">
          <label for="category">Category</label>
          <select id="category" v-model="form.category">
            <option value="">Select category</option>
            <option v-for="cat in categories" :key="cat.id" :value="cat.id">{{ cat.name }}</option>
          </select>
        </div>
      </div>
      
      <div class="form-row">
        <div class="form-group">
          <label for="author">Author</label>
          <input id="author" v-model="form.author" type="text" placeholder="Author name">
        </div>
          
        <div class="form-group">
          <label for="image">Featured Image</label>
          <input id="image" type="file" accept="image/*" @change="handleImageUpload">
          <div v-if="form.image_url" class="image-preview-inline">
            <img :src="form.image_url" alt="Featured image">
            <button type="button" class="remove-image" @click="form.image_url = ''; form.image = null">×</button>
          </div>
        </div>
      </div>
      
      <!-- Additional Images Gallery -->
      <div class="form-group full-width">
        <label>Additional Images (Gallery)</label>
        <div class="gallery-upload">
          <input 
            ref="galleryInputRef"
            type="file" 
            accept="image/*" 
            multiple 
            @change="handleGalleryUpload" 
            class="gallery-input"
          >
          <div v-if="galleryImages.length === 0" class="gallery-placeholder" @click="triggerGalleryInput">
            <svg xmlns="http://www.w3.org/2000/svg" width="32" height="32" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
              <rect x="3" y="3" width="18" height="18" rx="2" ry="2"></rect>
              <circle cx="8.5" cy="8.5" r="1.5"></circle>
              <polyline points="21 15 16 10 5 21"></polyline>
            </svg>
            <span>Click to upload additional images</span>
          </div>
          <div v-else class="gallery-preview">
            <div v-for="(img, index) in galleryImages" :key="index" class="gallery-item">
              <img :src="img.preview" :alt="'Gallery image ' + (index + 1)">
              <button type="button" class="remove-gallery-image" @click="removeGalleryImage(index)">×</button>
            </div>
            <div class="gallery-add-more" @click="triggerGalleryInput">
              <svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                <line x1="12" y1="5" x2="12" y2="19"></line>
                <line x1="5" y1="12" x2="19" y2="12"></line>
              </svg>
            </div>
          </div>
        </div>
      </div>
      
      <!-- Existing Images -->
      <div v-if="isEditing && existingImages.length > 0" class="form-group full-width">
        <label>Existing Gallery Images</label>
        <div class="existing-gallery">
          <div v-for="img in existingImages" :key="img.id" class="gallery-item">
            <img :src="img.image_url" :alt="img.caption || 'Gallery image'">
            <button type="button" class="remove-gallery-image" @click="deleteExistingImage(img.id)" title="Delete image">×</button>
          </div>
        </div>
      </div>
      
      <div class="form-group full-width">
        <label for="content">Content *</label>
        <textarea id="content" v-model="form.content" rows="12" required placeholder="Write your blog post content here..."></textarea>
      </div>
      
      <div class="form-group full-width">
        <label class="checkbox-label">
          <input type="checkbox" v-model="form.is_published">
          Publish immediately
        </label>
      </div>
      
      <div class="form-actions">
        <router-link to="/admin/blog" class="btn btn-secondary">Cancel</router-link>
        <button type="submit" class="btn btn-primary" :disabled="saving">
          {{ saving ? 'Saving...' : (isEditing ? 'Update Post' : 'Create Post') }}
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
  name: 'BlogPostForm',
  setup() {
    const route = useRoute()
    const router = useRouter()
    const galleryInputRef = ref(null)
    const isEditing = computed(() => !!route.params.slug)
    const saving = ref(false)
    const error = ref('')
    const categories = ref([])
    const galleryImages = ref([])
    const existingImages = ref([])
    
    const form = ref({
      title: '',
      slug: '',
      category: '',
      author: '',
      image_url: '',
      image: null,
      content: '',
      is_published: true
    })
    
    // Auto-generate slug from title
    watch(() => form.value.title, (title) => {
      if (!isEditing.value) {
        form.value.slug = title
          .toLowerCase()
          .replace(/[^a-z0-9]+/g, '-')
          .replace(/(^-|-$)/g, '')
      }
    })
    
    const triggerGalleryInput = () => {
      if (galleryInputRef.value) {
        galleryInputRef.value.click()
      }
    }
    
    const fetchCategories = async () => {
      try {
        const response = await api.get('/categories/')
        categories.value = response.data.results || response.data
      } catch (err) {
        console.error('Failed to fetch categories:', err)
      }
    }
    
    const fetchBlogPost = async () => {
      try {
        const response = await api.get(`/blog-posts/${route.params.slug}/`)
        const post = response.data
        // Get first category id if categories exist
        const firstCategory = post.categories && post.categories.length > 0 ? post.categories[0].id : ''
        form.value = {
          title: post.title || '',
          slug: post.slug || '',
          category: firstCategory,
          author: post.author?.username || '',
          image_url: post.featured_image_url || '',
          content: post.content || '',
          is_published: post.is_published || true
        }
        // Load existing gallery images
        if (post.images) {
          existingImages.value = post.images
        }
      } catch (err) {
        error.value = 'Failed to load blog post'
        console.error('Failed to fetch blog post:', err)
      }
    }
    
    const handleImageUpload = (event) => {
      const file = event.target.files[0]
      if (file) {
        form.value.image = file
        form.value.image_url = URL.createObjectURL(file)
      }
    }
    
    const handleGalleryUpload = (event) => {
      const files = Array.from(event.target.files)
      files.forEach(file => {
        galleryImages.value.push({
          file: file,
          preview: URL.createObjectURL(file)
        })
      })
      // Reset input so same files can be selected again
      event.target.value = ''
    }
    
    const removeGalleryImage = (index) => {
      galleryImages.value.splice(index, 1)
    }
    
    const deleteExistingImage = async (imageId) => {
      if (confirm('Are you sure you want to delete this image?')) {
        try {
          await api.delete(`/blog-images/${imageId}/`)
          existingImages.value = existingImages.value.filter(img => img.id !== imageId)
        } catch (err) {
          console.error('Failed to delete image:', err)
          error.value = 'Failed to delete image'
        }
      }
    }
    
    const saveBlogPost = async () => {
      saving.value = true
      error.value = ''
      
      try {
        const formData = new FormData()
        Object.keys(form.value).forEach(key => {
          if (key === 'image' && form.value[key]) {
            formData.append('image', form.value[key])
          } else if (key === 'is_published') {
            formData.append('is_published', form.value[key])
          } else if (key === 'category' && form.value[key]) {
            // Backend expects 'category_ids' for ManyToMany
            formData.append('category_ids', [form.value[key]])
          } else if (key === 'author') {
            // Don't send author - backend sets it automatically
          } else if (form.value[key] !== null && form.value[key] !== '') {
            formData.append(key, form.value[key])
          }
        })
        
        let postId = null
        let blogPost = null
        
        if (isEditing.value) {
          await api.put(`/blog-posts/${route.params.slug}/`, formData, {
            headers: { 'Content-Type': 'multipart/form-data' }
          })
          postId = route.params.slug
          blogPost = { slug: route.params.slug }
        } else {
          const response = await api.post('/blog-posts/', formData, {
            headers: { 'Content-Type': 'multipart/form-data' }
          })
          postId = response.data.slug
          blogPost = response.data
        }
        
        // Upload gallery images after post is created
        if (galleryImages.value.length > 0 && postId) {
          for (const img of galleryImages.value) {
            const imageFormData = new FormData()
            imageFormData.append('image', img.file)
            // Get the blog post ID by fetching the post
            const postResponse = await api.get(`/blog-posts/${postId}/`)
            imageFormData.append('post', postResponse.data.id)
            await api.post('/blog-images/', imageFormData, {
              headers: { 'Content-Type': 'multipart/form-data' }
            })
          }
        }
        
        router.push('/admin/blog')
      } catch (err) {
        error.value = err.response?.data?.detail || 'Failed to save blog post'
        console.error('Failed to save blog post:', err)
      } finally {
        saving.value = false
      }
    }
    
    onMounted(() => {
      fetchCategories()
      if (isEditing.value) {
        fetchBlogPost()
      }
    })
    
    return {
      form,
      galleryInputRef,
      isEditing,
      categories,
      galleryImages,
      existingImages,
      saving,
      error,
      triggerGalleryInput,
      handleImageUpload,
      handleGalleryUpload,
      removeGalleryImage,
      deleteExistingImage,
      saveBlogPost
    }
  }
}
</script>

<style scoped>
.blogpost-form-page {
  max-width: 900px;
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

.form-row {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: var(--space-lg);
}

.form-group {
  margin-bottom: var(--space-lg);
}

.form-group.full-width {
  grid-column: 1 / -1;
}

.form-group label {
  display: block;
  margin-bottom: var(--space-sm);
  font-weight: 500;
  color: var(--text);
}

.form-group input[type="text"],
.form-group select,
.form-group textarea {
  width: 100%;
  padding: var(--space-md);
  border: 1px solid var(--gray-300);
  border-radius: var(--radius-md);
  font-size: var(--text-base);
  transition: all var(--transition-fast);
}

.form-group input:focus,
.form-group select:focus,
.form-group textarea:focus {
  outline: none;
  border-color: var(--primary);
  box-shadow: 0 0 0 3px rgba(70, 130, 180, 0.1);
}

.form-group input[type="file"] {
  padding: var(--space-sm);
  border: 1px dashed var(--gray-300);
  border-radius: var(--radius-md);
}

.checkbox-label {
  display: flex;
  align-items: center;
  gap: var(--space-sm);
  cursor: pointer;
}

.checkbox-label input {
  width: auto;
}

.image-preview-inline {
  margin-top: var(--space-sm);
  position: relative;
  width: 100px;
}

.image-preview-inline img {
  width: 100%;
  border-radius: var(--radius-sm);
}

.remove-image {
  position: absolute;
  top: -8px;
  right: -8px;
  width: 20px;
  height: 20px;
  border-radius: 50%;
  background: var(--danger);
  color: white;
  border: none;
  cursor: pointer;
  display: flex;
  align-items: center;
  justify-content: center;
}

/* Gallery Upload Styles */
.gallery-upload {
  border: 2px dashed var(--gray-300);
  border-radius: var(--radius-md);
  padding: var(--space-lg);
  text-align: center;
  transition: all var(--transition-fast);
}

.gallery-upload:hover {
  border-color: var(--primary);
  background: var(--gray-50);
}

.gallery-input {
  display: none;
}

.gallery-placeholder {
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: var(--space-sm);
  color: var(--text-muted);
  cursor: pointer;
}

.gallery-placeholder:hover {
  color: var(--primary);
}

.gallery-placeholder svg {
  color: var(--gray-400);
}

.gallery-preview {
  display: flex;
  flex-wrap: wrap;
  gap: var(--space-md);
  justify-content: center;
}

.gallery-item {
  position: relative;
  width: 120px;
  height: 90px;
  border-radius: var(--radius-md);
  overflow: hidden;
  box-shadow: var(--shadow-sm);
}

.gallery-item img {
  width: 100%;
  height: 100%;
  object-fit: cover;
}

.remove-gallery-image {
  position: absolute;
  top: 4px;
  right: 4px;
  width: 20px;
  height: 20px;
  border-radius: 50%;
  background: var(--danger);
  color: white;
  border: none;
  cursor: pointer;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 14px;
  line-height: 1;
}

.gallery-add-more {
  width: 120px;
  height: 90px;
  border: 2px dashed var(--gray-300);
  border-radius: var(--radius-md);
  display: flex;
  align-items: center;
  justify-content: center;
  cursor: pointer;
  transition: all var(--transition-fast);
  color: var(--gray-400);
}

.gallery-add-more:hover {
  border-color: var(--primary);
  color: var(--primary);
}

.existing-gallery {
  display: flex;
  flex-wrap: wrap;
  gap: var(--space-md);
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

@media (max-width: 768px) {
  .form-row {
    grid-template-columns: 1fr;
  }
}
</style>
