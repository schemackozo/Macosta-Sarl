<template>
  <main class="blog-detail-page">
    <div v-if="loading" class="loader">
      <div class="spinner"></div>
      <p>{{ $t('blog.loading') }}</p>
    </div>
    
    <article v-else-if="post" class="blog-detail">
      <div class="container breadcrumb-container">
        <div class="breadcrumb-nav">
          <router-link to="/blog" class="back-link">
            <PhArrowLeft :size="18" weight="bold" />
            {{ $t('blog.backToBlog') }}
          </router-link>
        </div>
        
        <div class="content-wrapper">
          <div class="article-content">
            <div class="article-header">
              <div class="article-meta">
                <span class="meta-item">
                  <PhCalendar :size="18" weight="fill" />
                  {{ formatDate(post.published_at || post.created_at) }}
                </span>
                <span class="meta-item">
                  <PhUser :size="18" weight="fill" />
                  {{ post.author?.username || post.author || $t('blog.unknown') }}
                </span>
                <span v-if="post.categories && post.categories.length" class="meta-item">
                  <PhTag :size="18" weight="fill" />
                  {{ post.categories.map(c => getLocalizedField(c, 'name')).join(', ') }}
                </span>
              </div>
              <h1>{{ getLocalizedField(post, 'title') }}</h1>
            </div>

            <!-- Image Gallery (all images including featured) -->
            <div v-if="allImages.length > 0" class="image-gallery">
              <h3 class="gallery-title">{{ $t('blog.gallery') }}</h3>
              <div class="gallery-grid">
                <div 
                  v-for="(img, index) in allImages" 
                  :key="img.id" 
                  class="gallery-item"
                  @click="openLightbox(index)"
                >
                  <img 
                    v-if="img.image_url" 
                    :src="img.image_url" 
                    :alt="img.caption || getLocalizedField(post, 'title')"
                    class="gallery-image"
                  />
                  <div class="gallery-overlay">
                    <PhImage :size="32" weight="duotone" />
                  </div>
                </div>
              </div>
            </div>

            <div class="article-body" v-if="post.content" v-html="getLocalizedField(post, 'content')"></div>
          </div>

          <aside class="article-sidebar">
            <div class="author-card">
              <div class="author-avatar">
                <img 
                  v-if="post.author?.profile?.profile_picture_url" 
                  :src="post.author.profile.profile_picture_url" 
                  :alt="post.author.username"
                  class="avatar-image"
                />
                <PhUserCircle v-else :size="48" weight="duotone" class="avatar-placeholder" />
              </div>
              <h3>{{ $t('blog.writtenBy') }}</h3>
              <p class="author-name">{{ post.author?.username || post.author || $t('blog.unknown') }}</p>
              <p class="author-bio">{{ $t('blog.civilExpert') }}</p>
            </div>

            <div v-if="post.categories && post.categories.length" class="categories-card">
              <h3>{{ $t('blog.categories') }}</h3>
              <div class="category-tags">
                <span v-for="category in post.categories" :key="category.id" class="category-tag">
                  {{ category.name }}
                </span>
              </div>
            </div>

            <div class="cta-card">
              <PhChatCircleDots :size="48" weight="duotone" class="cta-icon" />
              <h3>{{ $t('blog.haveQuestions') }}</h3>
              <p>{{ $t('blog.getInTouch') }}</p>
              <router-link to="/contact" class="btn btn-primary">
                <span>{{ $t('blog.contactUs') }}</span>
                <PhArrowRight :size="20" weight="bold" />
              </router-link>
            </div>
          </aside>
        </div>
      </div>
    </article>
    
    <div v-else class="not-found">
      <PhWarning :size="64" weight="duotone" />
      <h2>{{ $t('blog.postNotFound') }}</h2>
      <p>{{ $t('blog.postNotFoundDesc') }}</p>
      <router-link to="/blog" class="btn btn-primary">
        <PhArrowLeft :size="20" weight="bold" />
        <span>{{ $t('blog.backToBlog') }}</span>
      </router-link>
    </div>

    <!-- Lightbox Modal -->
    <Teleport to="body">
      <div v-if="lightboxOpen" class="lightbox" @click.self="closeLightbox">
        <button class="lightbox-close" @click="closeLightbox">
          <PhX :size="32" weight="bold" />
        </button>
        <button v-if="allImages.length > 1" class="lightbox-nav lightbox-prev" @click.stop="prevImage">
          <PhArrowLeft :size="40" weight="bold" />
        </button>
        <div class="lightbox-content" @click.stop>
          <img :src="allImages[lightboxIndex]?.image_url" :alt="allImages[lightboxIndex]?.caption" />
          <p v-if="allImages[lightboxIndex]?.caption" class="lightbox-caption">{{ allImages[lightboxIndex].caption }}</p>
          <div v-if="allImages.length > 1" class="lightbox-counter">{{ lightboxIndex + 1 }} / {{ allImages.length }}</div>
        </div>
        <button v-if="allImages.length > 1" class="lightbox-nav lightbox-next" @click.stop="nextImage">
          <PhArrowRight :size="40" weight="bold" />
        </button>
      </div>
    </Teleport>
  </main>
</template>

<script setup>
import { ref, onMounted, onUnmounted } from 'vue';
import { useRoute } from 'vue-router';
import { useI18n } from 'vue-i18n';
import api from '../api';
import { 
  PhArrowLeft, PhArrowRight, PhCalendar, PhUser, PhTag,
  PhUserCircle, PhChatCircleDots, PhWarning, PhImage, PhX 
} from '@phosphor-icons/vue';

const route = useRoute();
const { t, locale } = useI18n();
const post = ref(null);
const loading = ref(true);

// Get localized field based on current locale
const getLocalizedField = (obj, field) => {
  const frField = field + '_fr';
  if (locale.value === 'fr' && obj[frField]) {
    return obj[frField];
  }
  return obj[field] || '';
};

// Lightbox state
const lightboxOpen = ref(false);
const lightboxIndex = ref(0);
const allImages = ref([]);

const formatDate = (dateStr) => {
  if (!dateStr) return t('blog.recently');
  const date = new Date(dateStr);
  return date.toLocaleDateString(locale.value === 'fr' ? 'fr-FR' : 'en-US', { month: 'long', day: 'numeric', year: 'numeric' });
};

const openLightbox = (index) => {
  lightboxIndex.value = index;
  lightboxOpen.value = true;
  document.body.style.overflow = 'hidden';
};

const closeLightbox = () => {
  lightboxOpen.value = false;
  document.body.style.overflow = '';
};

const prevImage = () => {
  if (lightboxIndex.value > 0) {
    lightboxIndex.value--;
  } else {
    lightboxIndex.value = allImages.value.length - 1;
  }
};

const nextImage = () => {
  if (lightboxIndex.value < allImages.value.length - 1) {
    lightboxIndex.value++;
  } else {
    lightboxIndex.value = 0;
  }
};

const handleKeydown = (e) => {
  if (!lightboxOpen.value) return;
  if (e.key === 'Escape') closeLightbox();
  if (e.key === 'ArrowLeft') prevImage();
  if (e.key === 'ArrowRight') nextImage();
};

onMounted(async () => {
  window.addEventListener('keydown', handleKeydown);
  try {
    const slug = route.params.slug;
    const res = await api.get(`/blog-posts/${slug}/`);
    post.value = res.data;
    
    // Collect all images: featured_image + gallery images
    const images = [];
    if (post.value.featured_image_url) {
      images.push({
        id: 'featured',
        image_url: post.value.featured_image_url,
        caption: post.value.title
      });
    }
    if (post.value.images && post.value.images.length > 0) {
      post.value.images.forEach(img => {
        images.push(img);
      });
    }
    allImages.value = images;
    
    if (post.value && post.value.title) {
      document.title = `${post.value.title} - Blog`;
    }
  } catch (err) {
    console.error('Failed to load blog post', err);
    post.value = null;
  } finally {
    loading.value = false;
  }
});

onUnmounted(() => {
  window.removeEventListener('keydown', handleKeydown);
});
</script>

<style scoped>
.blog-detail-page {
  min-height: 60vh;
}

.breadcrumb-container {
  padding: 2rem 0 1rem;
}

.breadcrumb-nav {
  margin-bottom: 2rem;
}

.back-link {
  display: inline-flex;
  align-items: center;
  gap: 0.5rem;
  color: var(--text);
  text-decoration: none;
  font-weight: 600;
  font-family: var(--font-heading);
  padding: 0.75rem 1.25rem;
  background: white;
  border-radius: var(--radius-lg);
  box-shadow: var(--shadow-sm);
  transition: all 0.3s ease;
}

.back-link:hover {
  background: var(--primary);
  color: white;
  transform: translateX(-5px);
  box-shadow: var(--shadow-md);
}

.loader {
  padding: 4rem 1rem;
  text-align: center;
  color: var(--text-muted);
}

.spinner {
  width: 50px;
  height: 50px;
  border: 4px solid var(--gray-200);
  border-top-color: var(--primary);
  border-radius: 50%;
  animation: spin 1s linear infinite;
  margin: 0 auto 1rem;
}

@keyframes spin {
  to { transform: rotate(360deg); }
}

.featured-image-container {
  position: relative;
  width: 100%;
  max-height: 500px;
  overflow: hidden;
}

.featured-image {
  width: 100%;
  height: 500px;
  object-fit: cover;
  object-position: center;
}

.featured-image-placeholder {
  width: 100%;
  height: 500px;
  background: var(--gray-200);
  display: flex;
  align-items: center;
  justify-content: center;
  color: var(--gray-400);
}

.image-overlay {
  position: absolute;
  top: 0;
  left: 0;
  width: 100%;
  height: 100%;
  background: linear-gradient(to bottom, rgba(0, 0, 0, 0.1) 0%, rgba(0, 0, 0, 0.3) 100%);
  pointer-events: none;
}

.breadcrumb-wrapper {
  position: absolute;
  bottom: 0;
  left: 0;
  right: 0;
  padding: 1.5rem 0;
}

.breadcrumb {
  position: relative;
  z-index: 10;
}

.breadcrumb a {
  display: inline-flex;
  align-items: center;
  gap: 0.5rem;
  color: var(--text);
  text-decoration: none;
  font-weight: 600;
  font-family: var(--font-heading);
  padding: 0.75rem 1.25rem;
  background: rgba(255, 255, 255, 0.9);
  backdrop-filter: blur(10px);
  border-radius: var(--radius-lg);
  transition: all 0.3s ease;
}

.breadcrumb a:hover {
  background: white;
  transform: translateX(-5px);
}

.content-wrapper {
  display: grid;
  grid-template-columns: 1fr 320px;
  gap: 3rem;
  margin-top: -60px;
  position: relative;
  z-index: 20;
  padding-bottom: 4rem;
  max-width: 1200px;
  margin-left: auto;
  margin-right: auto;
}

.article-content {
  background: white;
  padding: 3rem;
  border-radius: var(--radius-xl);
  box-shadow: var(--shadow-lg);
}

.article-header {
  margin-bottom: 2rem;
  padding-bottom: 2rem;
  border-bottom: 1px solid var(--gray-200);
}

.article-meta {
  display: flex;
  flex-wrap: wrap;
  gap: 1.5rem;
  margin-bottom: 1.5rem;
}

.meta-item {
  display: flex;
  align-items: center;
  gap: 0.4rem;
  color: var(--text-muted);
  font-size: 0.9rem;
}

.meta-item svg {
  color: var(--primary);
}

.article-header h1 {
  font-size: 2.25rem;
  font-weight: 800;
  color: var(--text);
  margin: 0;
  font-family: var(--font-heading);
  line-height: 1.2;
}

/* Image Gallery Styles */
.image-gallery {
  margin-bottom: 2rem;
  padding-bottom: 2rem;
  border-bottom: 1px solid var(--gray-200);
}

.gallery-title {
  font-size: 1.1rem;
  font-weight: 700;
  color: var(--text);
  margin: 0 0 1rem 0;
  font-family: var(--font-heading);
}

.gallery-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(150px, 1fr));
  gap: 1rem;
}

.gallery-item {
  aspect-ratio: 4/3;
  border-radius: var(--radius-md);
  overflow: hidden;
  cursor: pointer;
  transition: transform 0.3s ease;
  position: relative;
}

.gallery-item:hover {
  transform: scale(1.05);
}

.gallery-item:hover .gallery-overlay {
  opacity: 1;
}

.gallery-overlay {
  position: absolute;
  top: 0;
  left: 0;
  width: 100%;
  height: 100%;
  background: rgba(0, 0, 0, 0.4);
  display: flex;
  align-items: center;
  justify-content: center;
  opacity: 0;
  transition: opacity 0.3s ease;
  color: white;
}

.gallery-image {
  width: 100%;
  height: 100%;
  object-fit: cover;
  object-position: center;
}

.article-body {
  font-size: 1.05rem;
  color: var(--text);
  line-height: 1.8;
}

.article-body :deep(h2) {
  font-size: 1.75rem;
  font-weight: 700;
  color: var(--text);
  margin: 2rem 0 1rem 0;
  font-family: var(--font-heading);
}

.article-body :deep(h3) {
  font-size: 1.35rem;
  font-weight: 700;
  color: var(--text);
  margin: 1.75rem 0 0.75rem 0;
  font-family: var(--font-heading);
}

.article-body :deep(p) {
  margin-bottom: 1.25rem;
}

.article-body :deep(ul),
.article-body :deep(ol) {
  margin: 1.25rem 0;
  padding-left: 1.75rem;
}

.article-body :deep(li) {
  margin-bottom: 0.5rem;
}

.article-body :deep(blockquote) {
  border-left: 4px solid var(--primary);
  padding-left: 1.25rem;
  margin: 1.5rem 0;
  font-style: italic;
  color: var(--text-muted);
}

.article-body :deep(img) {
  max-width: 100%;
  height: auto;
  border-radius: var(--radius-md);
  margin: 1.5rem 0;
}

.article-sidebar {
  display: flex;
  flex-direction: column;
  gap: 1.5rem;
  padding-top: 1rem;
}

.author-card,
.categories-card {
  background: white;
  padding: 2rem;
  border-radius: var(--radius-xl);
  box-shadow: var(--shadow-md);
  text-align: center;
}

.author-avatar {
  width: 80px;
  height: 80px;
  margin: 0 auto 1rem;
  border-radius: 50%;
  overflow: hidden;
  background: var(--gray-100);
  display: flex;
  align-items: center;
  justify-content: center;
}

.avatar-image {
  width: 100%;
  height: 100%;
  object-fit: cover;
}

.avatar-placeholder {
  color: var(--primary);
}

.author-card h3,
.categories-card h3 {
  font-size: 0.85rem;
  font-weight: 600;
  color: var(--text-muted);
  margin: 0 0 0.5rem 0;
  text-transform: uppercase;
  letter-spacing: 0.5px;
}

.author-name {
  font-size: 1.15rem;
  font-weight: 700;
  color: var(--text);
  margin: 0 0 0.25rem 0;
  font-family: var(--font-heading);
}

.author-bio {
  font-size: 0.9rem;
  color: var(--text-muted);
  margin: 0;
}

.category-tags {
  display: flex;
  flex-wrap: wrap;
  gap: 0.5rem;
  justify-content: center;
}

.category-tag {
  padding: 0.4rem 0.875rem;
  background: var(--primary-lighter);
  color: var(--primary);
  font-size: 0.85rem;
  font-weight: 600;
  border-radius: var(--radius-md);
}

.cta-card {
  background: linear-gradient(135deg, var(--primary) 0%, var(--secondary) 100%);
  padding: 2rem 1.5rem;
  border-radius: var(--radius-xl);
  text-align: center;
  color: white;
  box-shadow: var(--shadow-md);
}

.cta-icon {
  margin-bottom: 0.75rem;
}

.cta-card h3 {
  font-size: 1.2rem;
  font-weight: 700;
  margin: 0 0 0.5rem 0;
  font-family: var(--font-heading);
  color: white;
  text-transform: none;
  letter-spacing: normal;
}

.cta-card p {
  margin: 0 0 1.25rem 0;
  opacity: 0.95;
  font-size: 0.95rem;
}

.btn {
  display: inline-flex;
  align-items: center;
  gap: 0.5rem;
  padding: 0.75rem 1.25rem;
  border-radius: var(--radius-lg);
  text-decoration: none;
  font-weight: 700;
  font-family: var(--font-heading);
  font-size: 0.9rem;
  transition: all 0.3s ease;
}

.btn-primary {
  background: white;
  color: var(--primary);
}

.btn-primary:hover {
  background: var(--page-bg);
  transform: translateY(-2px);
  box-shadow: var(--shadow-sm);
}

.not-found {
  padding: 4rem 2rem;
  text-align: center;
  max-width: 500px;
  margin: 2rem auto;
}

.not-found svg {
  color: var(--gray-400);
  margin-bottom: 1.5rem;
}

.not-found h2 {
  font-size: 2rem;
  font-weight: 700;
  color: var(--text);
  margin: 0 0 1rem 0;
  font-family: var(--font-heading);
}

.not-found p {
  color: var(--text-muted);
  margin-bottom: 2rem;
  line-height: 1.6;
}

/* Lightbox Styles */
.lightbox {
  position: fixed;
  top: 0;
  left: 0;
  width: 100%;
  height: 100%;
  background: rgba(0, 0, 0, 0.95);
  z-index: 1000;
  display: flex;
  align-items: center;
  justify-content: center;
  animation: fadeIn 0.3s ease;
}

@keyframes fadeIn {
  from { opacity: 0; }
  to { opacity: 1; }
}

.lightbox-content {
  max-width: 90%;
  max-height: 85vh;
  display: flex;
  flex-direction: column;
  align-items: center;
}

.lightbox-content img {
  max-width: 100%;
  max-height: 75vh;
  object-fit: contain;
  border-radius: var(--radius-lg);
  box-shadow: 0 10px 40px rgba(0, 0, 0, 0.5);
}

.lightbox-caption {
  color: white;
  margin-top: 1rem;
  font-size: 1.1rem;
  text-align: center;
}

.lightbox-counter {
  color: rgba(255, 255, 255, 0.7);
  margin-top: 0.5rem;
  font-size: 0.9rem;
}

.lightbox-close {
  position: absolute;
  top: 1.5rem;
  right: 1.5rem;
  background: rgba(255, 255, 255, 0.1);
  border: none;
  color: white;
  cursor: pointer;
  padding: 0.75rem;
  border-radius: 50%;
  transition: all 0.2s ease;
  z-index: 1001;
}

.lightbox-close:hover {
  background: rgba(255, 255, 255, 0.2);
  transform: scale(1.1);
}

.lightbox-nav {
  position: absolute;
  top: 50%;
  transform: translateY(-50%);
  background: rgba(255, 255, 255, 0.1);
  border: none;
  color: white;
  cursor: pointer;
  padding: 1rem;
  border-radius: 50%;
  transition: all 0.2s ease;
  z-index: 1001;
}

.lightbox-nav:hover {
  background: var(--primary);
  transform: translateY(-50%) scale(1.1);
}

.lightbox-prev {
  left: 1.5rem;
}

.lightbox-next {
  right: 1.5rem;
}

@media (max-width: 768px) {
  .lightbox-nav {
    padding: 0.75rem;
  }
  
  .lightbox-prev {
    left: 0.5rem;
  }
  
  .lightbox-next {
    right: 0.5rem;
  }
}

@media (max-width: 1024px) {
  .content-wrapper {
    grid-template-columns: 1fr;
  }
  
  .article-sidebar {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 1.25rem;
  }
  
  .cta-card {
    grid-column: span 3;
  }
}

@media (max-width: 768px) {
  .featured-image-container {
    max-height: 350px;
  }
  
  .featured-image {
    height: 350px;
  }
  
  .featured-image-placeholder {
    height: 350px;
  }
  
  .content-wrapper {
    margin-top: -30px;
  }
  
  .article-content {
    padding: 2rem 1.5rem;
  }
  
  .article-header h1 {
    font-size: 1.75rem;
  }
  
  .article-meta {
    gap: 1rem;
  }
  
  .gallery-grid {
    grid-template-columns: repeat(2, 1fr);
    gap: 0.75rem;
  }
  
  .article-sidebar {
    grid-template-columns: 1fr;
  }
  
  .cta-card {
    grid-column: span 1;
  }
}
</style>
