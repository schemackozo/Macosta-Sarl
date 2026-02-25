<template>
  <main class="projects-page">
    <div class="page-header">
      <div class="container">
        <span class="page-label">{{ $t('projects.label') }}</span>
        <h1>{{ $t('projects.title') }}</h1>
        <p class="page-description">
          {{ $t('projects.description') }}
        </p>
      </div>
    </div>
    
    <section class="projects-section">
      <div class="container">
        <ProjectList />
      </div>
    </section>
  </main>
</template>

<script setup>
import ProjectList from '../components/ProjectList.vue'
</script>

<style scoped>
.projects-page {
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
  font-size: 3rem;
  font-weight: 800;
  color: var(--text);
  margin-bottom: 1rem;
  font-family: var(--font-heading);
  line-height: 1.2;
}

.page-description {
  font-size: 1.15rem;
  color: var(--text-muted);
  max-width: 700px;
  margin: 0 auto;
  line-height: 1.6;
}

.projects-section {
  padding-bottom: 4rem;
}

@media (max-width: 1024px) {
  h1 {
    font-size: 2.5rem;
  }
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
}

@media (max-width: 480px) {
  .page-header {
    padding: 1.75rem 0 1.25rem;
  }
  
  h1 {
    font-size: 1.75rem;
  }
  
  .page-description {
    font-size: 0.95rem;
  }
}
</style>
