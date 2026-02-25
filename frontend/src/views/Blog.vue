<template>
  <main class="blog-page">
    <div class="page-header">
      <div class="container">
        <span class="page-label">{{ $t('blog.label') }}</span>
        <h1>{{ $t('blog.title') }}</h1>
        <p class="page-description">
          {{ $t('blog.description') }}
        </p>
      </div>
    </div>
    
    <section class="blog-section">
      <div class="container">
        <div v-if="loading" class="loader">
          <div class="spinner"></div>
          <p>{{ $t('blog.loading') }}</p>
        </div>
        
        <div class="blog-grid" v-else-if="posts.length">
          <article v-for="post in posts" :key="post.id" class="blog-card">
            <router-link :to="{ name: 'blog-detail', params: { slug: post.slug }}" class="card-link">
              <div class="post-image-wrapper">
                <img 
                  v-if="post.featured_image_url" 
                  :src="post.featured_image_url" 
                  :alt="getLocalizedField(post, 'title')"
                  class="post-image"
                />
                <div v-else class="post-image-placeholder">
                  <PhImage :size="40" weight="duotone" />
                </div>
                <div class="image-overlay"></div>
                <span class="status-badge" :class="post.is_published ? 'published' : 'draft'">
                  {{ post.is_published ? $t('blog.published') : $t('blog.draft') }}
                </span>
              </div>
              <div class="post-content">
                <div class="post-meta">
                  <span class="post-date">
                    <PhCalendar :size="14" weight="fill" />
                    {{ formatDate(post.published_at || post.created_at) }}
                  </span>
                  <span class="post-author">
                    <PhUser :size="14" weight="fill" />
                    {{ post.author?.username || post.author || $t('blog.unknown') }}
                  </span>
                </div>
                <h2 class="post-title">{{ getLocalizedField(post, 'title') }}</h2>
                <p class="post-excerpt">{{ getExcerpt(post) }}</p>
                <span class="read-more">
                  <span>{{ $t('blog.readMore') }}</span>
                  <PhArrowRight :size="16" weight="bold" />
                </span>
              </div>
            </router-link>
          </article>
        </div>
        
        <div v-else class="empty">
          <PhArticle :size="64" weight="duotone" />
          <p>{{ $t('blog.empty') }}</p>
        </div>
      </div>
    </section>
  </main>
</template>

<script setup>
import { ref, onMounted } from 'vue';
import { useI18n } from 'vue-i18n';
import api from '../api';
import { PhCalendar, PhUser, PhArrowRight, PhArticle, PhImage } from '@phosphor-icons/vue';

const { t, locale } = useI18n();

const posts = ref([]);
const loading = ref(false);

const getLocalizedField = (post, field) => {
  const frField = field + '_fr';
  if (locale.value === 'fr' && post[frField]) {
    return post[frField];
  }
  return post[field] || '';
};

const formatDate = (dateStr) => {
  if (!dateStr) return t('blog.recently');
  const date = new Date(dateStr);
  return date.toLocaleDateString(locale.value === 'fr' ? 'fr-FR' : 'en-US', { month: 'short', day: 'numeric', year: 'numeric' });
};

const getExcerpt = (post) => {
  const content = getLocalizedField(post, 'content');
  if (post.excerpt) return getLocalizedField(post, 'excerpt');
  if (content) {
    const text = content.replace(/<[^>]*>/g, '');
    return text.substring(0, 120) + '...';
  }
  return t('blog.readMoreAbout');
};

onMounted(async () => {
  loading.value = true;
  try {
    const res = await api.get('/blog-posts/');
    posts.value = res.data.results || res.data || [];
  } catch (err) {
    console.error('Failed to load blog posts', err);
    posts.value = [];
  } finally {
    loading.value = false;
  }
});
</script>

<style scoped>
.blog-page {
  min-height: 60vh;
}

.page-header {
  background: linear-gradient(135deg, var(--page-bg) 0%, white 100%);
  padding: 3rem 0 2rem;
  text-align: center;
  margin-bottom: 3rem;
}

.page-label {
  display: inline-block;
  color: var(--primary);
  font-weight: 700;
  font-size: 0.85rem;
  text-transform: uppercase;
  letter-spacing: 1.5px;
  margin-bottom: 1rem;
  font-family: var(--font-heading);
}

h1 {
  font-size: 2.75rem;
  font-weight: 800;
  color: var(--text);
  margin-bottom: 1rem;
  font-family: var(--font-heading);
  line-height: 1.2;
}

.page-description {
  font-size: 1.1rem;
  color: var(--text-muted);
  max-width: 600px;
  margin: 0 auto;
  line-height: 1.6;
}

.blog-section {
  padding-bottom: 4rem;
}

.blog-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(320px, 1fr));
  gap: 2rem;
}

.blog-card {
  background: white;
  border-radius: var(--radius-lg);
  overflow: hidden;
  box-shadow: var(--shadow-sm);
  transition: all 0.3s ease;
  border: 1px solid var(--gray-100);
}

.blog-card:hover {
  transform: translateY(-6px);
  box-shadow: var(--shadow-lg);
}

.card-link {
  text-decoration: none;
  color: inherit;
  display: block;
}

.post-image-wrapper {
  position: relative;
  width: 100%;
  height: 200px;
  overflow: hidden;
  background: var(--gray-100);
}

.post-image {
  width: 100%;
  height: 100%;
  object-fit: cover;
  object-position: center;
  transition: transform 0.4s ease;
}

.blog-card:hover .post-image {
  transform: scale(1.08);
}

.post-image-placeholder {
  width: 100%;
  height: 100%;
  display: flex;
  align-items: center;
  justify-content: center;
  color: var(--gray-400);
  background: var(--gray-100);
}

.image-overlay {
  position: absolute;
  top: 0;
  left: 0;
  width: 100%;
  height: 100%;
  background: linear-gradient(to bottom, transparent 60%, rgba(0,0,0,0.3) 100%);
  opacity: 0;
  transition: opacity 0.3s ease;
}

.blog-card:hover .image-overlay {
  opacity: 1;
}

.status-badge {
  position: absolute;
  top: 0.75rem;
  right: 0.75rem;
  padding: 0.25rem 0.625rem;
  border-radius: var(--radius-sm);
  font-size: 0.7rem;
  font-weight: 700;
  text-transform: uppercase;
  letter-spacing: 0.5px;
  z-index: 5;
}

.status-badge.published {
  background: var(--success);
  color: white;
}

.status-badge.draft {
  background: var(--gray-500);
  color: white;
}

.post-content {
  padding: 1.5rem;
}

.post-meta {
  display: flex;
  gap: 1rem;
  margin-bottom: 0.875rem;
  font-size: 0.8rem;
  color: var(--text-muted);
}

.post-date,
.post-author {
  display: flex;
  align-items: center;
  gap: 0.3rem;
}

.post-meta svg {
  color: var(--primary);
}

.post-title {
  font-size: 1.15rem;
  font-weight: 700;
  color: var(--text);
  margin: 0 0 0.75rem 0;
  font-family: var(--font-heading);
  line-height: 1.4;
  display: -webkit-box;
  -webkit-line-clamp: 2;
  -webkit-box-orient: vertical;
  overflow: hidden;
}

.post-excerpt {
  color: var(--text-muted);
  line-height: 1.6;
  font-size: 0.9rem;
  margin: 0 0 1rem 0;
  display: -webkit-box;
  -webkit-line-clamp: 2;
  -webkit-box-orient: vertical;
  overflow: hidden;
}

.read-more {
  display: inline-flex;
  align-items: center;
  gap: 0.4rem;
  color: var(--primary);
  font-weight: 700;
  font-family: var(--font-heading);
  font-size: 0.875rem;
  transition: all 0.3s ease;
}

.blog-card:hover .read-more {
  gap: 0.6rem;
  color: var(--primary-dark);
}

.loader {
  padding: 4rem 1rem;
  text-align: center;
  color: var(--text-muted);
}

.spinner {
  width: 40px;
  height: 40px;
  border: 3px solid var(--gray-200);
  border-top-color: var(--primary);
  border-radius: 50%;
  animation: spin 1s linear infinite;
  margin: 0 auto 1rem;
}

@keyframes spin {
  to { transform: rotate(360deg); }
}

.empty {
  padding: 4rem 2rem;
  text-align: center;
  color: var(--text-muted);
  background: var(--page-bg);
  border-radius: var(--radius-lg);
}

.empty svg {
  color: var(--gray-400);
  margin-bottom: 1rem;
}

.empty p {
  font-size: 1.05rem;
  margin: 0;
}

@media (max-width: 768px) {
  .page-header {
    padding: 2rem 0 1.5rem;
  }
  
  h1 {
    font-size: 2rem;
  }
  
  .page-description {
    font-size: 1rem;
  }
  
  .blog-grid {
    grid-template-columns: 1fr;
    gap: 1.5rem;
  }
  
  .post-image-wrapper {
    height: 180px;
  }
}
</style>
