<template>
  <main class="project-detail-page">
    <div v-if="loading" class="loader">
      <div class="spinner"></div>
      <p>{{ $t('projects.loadingDetails') }}</p>
    </div>

    <article v-else-if="project" class="project-detail">
      <div class="container breadcrumb-container">
        <div class="breadcrumb-nav">
          <router-link to="/projects" class="back-link">
            <PhArrowLeft :size="18" weight="bold" />
            {{ $t('projects.backToProjects') }}
          </router-link>
        </div>

        <div class="content-wrapper">
          <div class="project-content">
            <div class="project-header">
              <span class="project-status" :class="project.status">{{ formatStatus(project.status) }}</span>
              <h1>{{ displayTitle }}</h1>
              <div class="project-meta">
                <span class="meta-item">
                  <PhMapPin :size="20" weight="fill" />
                  {{ project.location }}
                </span>
                <span v-if="project.technical_partner" class="meta-item">
                  <PhBuildings :size="20" weight="fill" />
                  {{ project.technical_partner }}
                </span>
                <span v-if="project.budget" class="meta-item">
                  <PhCurrencyDollar :size="20" weight="fill" />
                  {{ formatBudget(project.budget) }}FCFA
                </span>
                <span v-if="project.funding" class="meta-item">
                  <PhWallet :size="20" weight="fill" />
                  {{ getLocalizedField(project, 'funding') }}
                </span>
              </div>
            </div>

            <div class="project-description" v-if="project.description" v-html="getLocalizedField(project, 'description')"></div>

            <div v-if="allImages.length > 0" class="project-gallery">
              <h2>{{ $t('projects.projectGallery') }}</h2>
              <div class="gallery-grid">
                <div v-for="(image, index) in allImages" :key="image.id" class="gallery-item" @click="openLightbox(index)">
                  <img :src="image.image_url" :alt="image.caption || 'Project image'" />
                  <div class="gallery-overlay">
                    <PhImage :size="32" weight="duotone" />
                  </div>
                  <p v-if="image.caption" class="image-caption">{{ image.caption }}</p>
                </div>
              </div>
            </div>
          </div>

          <aside class="project-sidebar">
            <div class="info-card">
              <h3>{{ $t('projects.projectDetails') }}</h3>
              <div class="detail-item">
                <span class="detail-label">
                  <PhCalendar :size="18" weight="fill" />
                  {{ $t('projects.startDate') }}
                </span>
                <span class="detail-value">{{ formatDate(project.start_date) }}</span>
              </div>
              <div v-if="project.end_date" class="detail-item">
                <span class="detail-label">
                  <PhCalendarCheck :size="18" weight="fill" />
                  {{ $t('projects.completionDate') }}
                </span>
                <span class="detail-value">{{ formatDate(project.end_date) }}</span>
              </div>
              <div class="detail-item">
                <span class="detail-label">
                  <PhTag :size="18" weight="fill" />
                  {{ $t('projects.category') }}
                </span>
                <span class="detail-value">{{ getLocalizedField(project.category, 'name') || 'N/A' }}</span>
              </div>
            </div>

            <div class="cta-card">
              <PhChatCircleDots :size="48" weight="duotone" class="cta-icon" />
              <h3>{{ $t('projects.interestedTitle') }}</h3>
              <p>{{ $t('projects.interestedDesc') }}</p>
              <router-link to="/contact" class="btn btn-primary">
                <span>{{ $t('projects.getInTouch') }}</span>
                <PhArrowRight :size="20" weight="bold" />
              </router-link>
            </div>
          </aside>
        </div>
      </div>
    </article>

    <div v-else class="not-found">
      <PhWarning :size="64" weight="duotone" />
      <h2>{{ $t('projects.notFoundTitle') }}</h2>
      <p>{{ $t('projects.notFoundDesc') }}</p>
      <router-link to="/projects" class="btn btn-primary">
        <PhArrowLeft :size="20" weight="bold" />
        <span>{{ $t('projects.backToProjects') }}</span>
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
import { ref, computed, onMounted, onUnmounted } from 'vue';
import { useRoute } from 'vue-router';
import { useI18n } from 'vue-i18n';
import api from '../api';
import { 
  PhArrowLeft, PhArrowRight, PhMapPin, PhBuildings, PhCurrencyDollar,
  PhCalendar, PhCalendarCheck, PhTag, PhChatCircleDots, PhWarning, PhImage, PhX, PhWallet
} from '@phosphor-icons/vue';

const route = useRoute();
const { t, locale } = useI18n();
const project = ref(null);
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

const displayTitle = computed(() => {
  if (!project.value) return 'Project';
  return getLocalizedField(project.value, 'title') || 'Project';
});

const formatStatus = (status) => {
  return status.replace('_', ' ').replace(/\b\w/g, l => l.toUpperCase());
};

const formatBudget = (budget) => {
  if (!budget) return '';
  return new Intl.NumberFormat('fr-CM', { 
    notation: 'compact', 
    maximumFractionDigits: 1
  }).format(budget);
};

const formatDate = (dateStr) => {
  if (!dateStr) return 'N/A';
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
    const res = await api.get(`/projects/${slug}/`);
    project.value = res.data;
    
    // Collect all images: featured_image + gallery images
    const images = [];
    if (project.value.featured_image_url) {
      images.push({
        id: 'featured',
        image_url: project.value.featured_image_url,
        caption: project.value.title || project.value.name
      });
    }
    if (project.value.images && project.value.images.length > 0) {
      project.value.images.forEach(img => {
        images.push(img);
      });
    }
    allImages.value = images;
    
    if (project.value && (project.value.title || project.value.name)) {
      document.title = `${project.value.title || project.value.name} - Our Projects`;
    }
  } catch (err) {
    console.error('Failed to load project', err);
    project.value = null;
  } finally {
    loading.value = false;
  }
});

onUnmounted(() => {
  window.removeEventListener('keydown', handleKeydown);
});
</script>

<style scoped>
.project-detail-page {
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
  max-height: 600px;
  overflow: hidden;
  background-color: var(--gray-100);
}

.featured-image-container .featured-image {
  width: 100%;
  height: auto;
  max-height: 600px;
  object-fit: cover;
}

.featured-image-placeholder {
  display: flex;
  align-items: center;
  justify-content: center;
  height: 400px;
  background: var(--gray-100);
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
  padding: 2rem 0;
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
  grid-template-columns: 1fr 380px;
  gap: 3rem;
  padding: 3rem 0 4rem;
}

.project-content {
  background: white;
  padding: 3rem;
  border-radius: var(--radius-xl);
  box-shadow: var(--shadow-2xl);
}

.project-header {
  margin-bottom: 2.5rem;
  padding-bottom: 2.5rem;
  border-bottom: 2px solid var(--gray-200);
}

.project-status {
  display: inline-block;
  padding: 0.5rem 1.25rem;
  background: var(--gray-200);
  color: var(--text);
  font-size: 0.8rem;
  font-weight: 700;
  text-transform: uppercase;
  letter-spacing: 0.5px;
  border-radius: var(--radius-md);
  margin-bottom: 1.5rem;
}

.project-status.completed {
  background: var(--success-light);
  color: var(--success);
}

.project-status.in_progress {
  background: var(--primary-lighter);
  color: var(--primary);
}

.project-status.planning {
  background: var(--warning-light);
  color: #856404;
}

.project-header h1 {
  font-size: 2.75rem;
  font-weight: 800;
  color: var(--text);
  margin: 0 0 1.5rem 0;
  font-family: var(--font-heading);
  line-height: 1.2;
}

.project-meta {
  display: flex;
  flex-wrap: wrap;
  gap: 1.5rem;
}

.meta-item {
  display: flex;
  align-items: center;
  gap: 0.5rem;
  color: var(--text-muted);
  font-size: 1rem;
}

.meta-item svg {
  color: var(--primary);
}

.project-description {
  font-size: 1.05rem;
  color: var(--text-muted);
  line-height: 1.8;
  margin-bottom: 3rem;
}

.project-gallery h2 {
  font-size: 1.75rem;
  font-weight: 700;
  color: var(--text);
  margin-bottom: 1.5rem;
  font-family: var(--font-heading);
}

.gallery-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(250px, 1fr));
  gap: 1.5rem;
}

.gallery-item img {
  width: 100%;
  height: 200px;
  object-fit: cover;
  border-radius: var(--radius-lg);
  box-shadow: var(--shadow-sm);
  transition: all 0.3s ease;
}

.gallery-item img:hover {
  transform: scale(1.05);
  box-shadow: var(--shadow-lg);
}

.image-caption {
  font-size: 0.85rem;
  color: var(--text-muted);
  margin-top: 0.5rem;
  text-align: center;
}

.gallery-item {
  cursor: pointer;
  position: relative;
  overflow: hidden;
  border-radius: var(--radius-lg);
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

.project-sidebar {
  display: flex;
  flex-direction: column;
  gap: 2rem;
}

.info-card {
  background: white;
  padding: 2rem;
  border-radius: var(--radius-xl);
  box-shadow: var(--shadow-lg);
}

.info-card h3 {
  font-size: 1.25rem;
  font-weight: 700;
  color: var(--text);
  margin: 0 0 1.5rem 0;
  font-family: var(--font-heading);
}

.detail-item {
  display: flex;
  flex-direction: column;
  gap: 0.5rem;
  padding: 1.25rem 0;
  border-bottom: 1px solid var(--gray-200);
}

.detail-item:last-child {
  border-bottom: none;
  padding-bottom: 0;
}

.detail-item:first-child {
  padding-top: 0;
}

.detail-label {
  display: flex;
  align-items: center;
  gap: 0.5rem;
  font-size: 0.85rem;
  font-weight: 600;
  color: var(--text-muted);
  text-transform: uppercase;
  letter-spacing: 0.5px;
}

.detail-label svg {
  color: var(--primary);
}

.detail-value {
  font-size: 1.05rem;
  color: var(--text);
  font-weight: 600;
}

.cta-card {
  background: linear-gradient(135deg, var(--primary) 0%, var(--secondary) 100%);
  padding: 2.5rem 2rem;
  border-radius: var(--radius-xl);
  text-align: center;
  color: white;
  box-shadow: var(--shadow-lg);
}

.cta-icon {
  margin-bottom: 1rem;
}

.cta-card h3 {
  font-size: 1.35rem;
  font-weight: 700;
  margin: 0 0 0.75rem 0;
  font-family: var(--font-heading);
}

.cta-card p {
  margin: 0 0 1.5rem 0;
  opacity: 0.95;
}

.btn {
  display: inline-flex;
  align-items: center;
  gap: 0.5rem;
  padding: 0.875rem 1.5rem;
  border-radius: var(--radius-lg);
  text-decoration: none;
  font-weight: 700;
  font-family: var(--font-heading);
  font-size: 0.95rem;
  transition: all 0.3s ease;
  border: none;
  cursor: pointer;
}

.btn-primary {
  background: white;
  color: var(--primary);
}

.btn-primary:hover {
  background: var(--page-bg);
  transform: translateY(-2px);
  box-shadow: var(--shadow-md);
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

@media (max-width: 1024px) {
  .content-wrapper {
    grid-template-columns: 1fr;
  }
  
  .project-sidebar {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 2rem;
  }
}

@media (max-width: 768px) {
  .featured-image {
    height: 300px;
  }
  
  .content-wrapper {
    margin-top: -40px;
  }
  
  .project-content {
    padding: 2rem 1.5rem;
  }
  
  .project-header h1 {
    font-size: 2rem;
  }
  
  .project-sidebar {
    grid-template-columns: 1fr;
  }
  
  .gallery-grid {
    grid-template-columns: 1fr;
  }
}
</style>
