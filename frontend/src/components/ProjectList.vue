<template>
  <section class="projects">
    <div v-if="loading" class="loader">
      <div class="spinner"></div>
      <p>{{ $t('projects.loading') }}</p>
    </div>
    <div class="projects-grid" v-else>
      <article v-for="p in projects" :key="p.id" class="project-card">
        <div class="project-image" :style="{ backgroundImage: p.featured_image_url ? `url('${p.featured_image_url}')` : '' }">
          <div class="image-overlay"></div>
          <span class="project-status" :class="p.status">{{ formatStatus(p.status) }}</span>
        </div>
        <div class="project-content">
          <h3>{{ getLocalizedField(p, 'title') }}</h3>
          <div class="project-meta">
            <span class="meta-item">
              <PhMapPin :size="16" weight="fill" />
              {{ p.location }}
            </span>
            <span v-if="p.budget" class="meta-item budget">
              <PhCurrencyDollar :size="16" weight="fill" />
              {{ formatBudget(p.budget) }}FCFA
            </span>
          </div>
          <router-link :to="{ name: 'project-detail', params: { slug: p.slug }}" class="details-link">
            <span>{{ $t('projects.viewDetails') }}</span>
            <PhArrowRight :size="18" weight="bold" />
          </router-link>
        </div>
      </article>
    </div>
    <div v-if="!loading && !projects.length" class="empty">
      <PhFolder :size="64" weight="duotone" />
      <p>{{ $t('projects.empty') }}</p>
    </div>
    <div v-if="totalPages > 1" class="pagination">
      <button @click="prevPage" :disabled="currentPage === 1" class="page-btn">
        <PhCaretLeft :size="20" weight="bold" />
        {{ $t('common.previous') }}
      </button>
      <span class="page-info">{{ currentPage }} / {{ totalPages }}</span>
      <button @click="nextPage" :disabled="currentPage === totalPages" class="page-btn">
        {{ $t('common.next') }}
        <PhCaretRight :size="20" weight="bold" />
      </button>
    </div>
  </section>
</template>

<script setup>
import { ref, onMounted } from 'vue';
import { useI18n } from 'vue-i18n';
import api from '../api';
import { PhMapPin, PhCurrencyDollar, PhArrowRight, PhFolder, PhCaretLeft, PhCaretRight } from '@phosphor-icons/vue';

const { t, locale } = useI18n();

const projects = ref([]);
const loading = ref(false);
const currentPage = ref(1);
const totalPages = ref(1);
const pageSize = ref(12);

// Get localized field based on current locale
const getLocalizedField = (obj, field) => {
  const frField = field + '_fr';
  if (locale.value === 'fr' && obj[frField]) {
    return obj[frField];
  }
  return obj[field] || '';
};

const formatStatus = (status) => {
  const statusKey = `projects.status.${status}`;
  return t(statusKey, status.replace('_', ' ').replace(/\b\w/g, l => l.toUpperCase()));
};

const formatBudget = (budget) => {
  if (!budget) return '';
  return new Intl.NumberFormat('fr-CM', { 
    notation: 'compact', 
    maximumFractionDigits: 1,
    currency: 'XAF',
    currencyDisplay: 'symbol'
  }).format(budget) + 'FCFA';
};

const loadProjects = async (page = 1) => {
  loading.value = true;
  try {
    const res = await api.get(`/projects/?page=${page}&page_size=${pageSize.value}`);
    projects.value = res.data.results || res.data || [];
    currentPage.value = page;
    totalPages.value = Math.ceil(res.data.count / pageSize.value) || 1;
  } catch (err) {
    console.error('Failed to load projects', err);
    projects.value = [];
  } finally {
    loading.value = false;
  }
};

const nextPage = () => {
  if (currentPage.value < totalPages.value) {
    loadProjects(currentPage.value + 1);
  }
};

const prevPage = () => {
  if (currentPage.value > 1) {
    loadProjects(currentPage.value - 1);
  }
};

onMounted(async () => {
  loadProjects(1);
});
</script>

<style scoped>
.projects {
  margin-top: 0;
}

.projects-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(340px, 1fr));
  gap: 2rem;
}

.project-card {
  background: white;
  border-radius: var(--radius-xl);
  overflow: hidden;
  box-shadow: var(--shadow-md);
  transition: all 0.3s ease;
  display: flex;
  flex-direction: column;
}

.project-card:hover {
  transform: translateY(-8px);
  box-shadow: var(--shadow-2xl);
}

.project-image {
  height: 240px;
  width: 100%;
  background-size: cover;
  background-position: center;
  background-color: var(--gray-200);
  position: relative;
  overflow: hidden;
}

.project-card:hover .project-image {
  background-size: 110%;
}

.image-overlay {
  position: absolute;
  top: 0;
  left: 0;
  width: 100%;
  height: 100%;
  background: linear-gradient(to bottom, transparent 0%, rgba(0,0,0,0.3) 100%);
  transition: background 0.3s ease;
}

.project-card:hover .image-overlay {
  background: linear-gradient(to bottom, transparent 0%, rgba(0,0,0,0.2) 100%);
}

.project-status {
  position: absolute;
  top: 1rem;
  right: 1rem;
  padding: 0.5rem 1rem;
  background: white;
  color: var(--text);
  font-size: 0.75rem;
  font-weight: 700;
  text-transform: uppercase;
  letter-spacing: 0.5px;
  border-radius: var(--radius-md);
  box-shadow: var(--shadow-sm);
}

.project-status.completed {
  background: var(--success);
  color: white;
}

.project-status.in_progress {
  background: var(--primary);
  color: white;
}

.project-status.planning {
  background: var(--warning);
  color: var(--text);
}

.project-content {
  padding: 1.75rem;
  flex: 1;
  display: flex;
  flex-direction: column;
}

h3 {
  margin: 0 0 1rem 0;
  font-size: 1.35rem;
  font-weight: 700;
  color: var(--text);
  font-family: var(--font-heading);
  line-height: 1.3;
}

.project-meta {
  display: flex;
  flex-wrap: wrap;
  gap: 1rem;
  margin-bottom: 1.5rem;
  padding-bottom: 1.5rem;
  border-bottom: 1px solid var(--gray-200);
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

.budget {
  font-weight: 600;
  color: var(--text);
}

.details-link {
  display: inline-flex;
  align-items: center;
  gap: 0.5rem;
  color: var(--primary);
  text-decoration: none;
  font-weight: 700;
  font-family: var(--font-heading);
  font-size: 0.95rem;
  margin-top: auto;
  transition: all 0.3s ease;
}

.details-link:hover {
  gap: 0.75rem;
  color: var(--primary-dark);
}

.loader {
  grid-column: 1/-1;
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

.empty {
  grid-column: 1/-1;
  padding: 4rem 2rem;
  text-align: center;
  color: var(--text-muted);
  background: var(--page-bg);
  border-radius: var(--radius-xl);
}

.empty svg {
  color: var(--gray-400);
  margin-bottom: 1rem;
}

.empty p {
  font-size: 1.1rem;
  margin: 0;
}

.pagination {
  display: flex;
  justify-content: center;
  align-items: center;
  gap: 1.5rem;
  margin-top: 3rem;
  padding: 2rem 0;
}

.page-btn {
  display: flex;
  align-items: center;
  gap: 0.5rem;
  padding: 0.75rem 1.5rem;
  background: var(--primary);
  color: white;
  border: none;
  border-radius: var(--radius-md);
  font-weight: 600;
  cursor: pointer;
  transition: all 0.3s ease;
}

.page-btn:hover:not(:disabled) {
  background: var(--primary-dark);
  transform: translateY(-2px);
}

.page-btn:disabled {
  background: var(--gray-300);
  cursor: not-allowed;
}

.page-info {
  font-size: 1rem;
  font-weight: 600;
  color: var(--text);
}

@media (max-width: 1024px) {
  .projects-grid {
    grid-template-columns: repeat(2, 1fr);
    gap: 1.75rem;
  }
}

@media (max-width: 768px) {
  .projects-grid {
    grid-template-columns: 1fr;
    gap: 1.5rem;
  }
  
  .project-card h3 {
    font-size: 1.25rem;
  }
  
  .project-content {
    padding: 1.5rem;
  }
}

@media (max-width: 480px) {
  .project-image {
    height: 220px;
  }
  
  .project-content {
    padding: 1.25rem;
  }
  
  .empty {
    padding: 3rem 1.5rem;
  }
}
</style>
