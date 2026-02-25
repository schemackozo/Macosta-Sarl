<template>
  <div class="home-page">
    <InfoCard />
    
    <main class="container">
      <Services />
      
      <section class="expertise-section">
        <div class="section-header">
          <span class="section-label">{{ $t('home.whyChooseUs.label') }}</span>
          <h2 class="section-title">{{ $t('home.whyChooseUs.title') }}</h2>
          <p class="section-description">
            {{ $t('home.whyChooseUs.description') }}
          </p>
        </div>
        <div class="expertise-grid">
          <div class="expertise-item">
            <div class="expertise-icon">
              <PhClock :size="40" weight="duotone" />
            </div>
            <h3>{{ $t('home.expertise.experience.title') }}</h3>
            <p>{{ $t('home.expertise.experience.description') }}</p>
          </div>
          <div class="expertise-item">
            <div class="expertise-icon">
              <PhCertificate :size="40" weight="duotone" />
            </div>
            <h3>{{ $t('home.expertise.certified.title') }}</h3>
            <p>{{ $t('home.expertise.certified.description') }}</p>
          </div>
          <div class="expertise-item">
            <div class="expertise-icon">
              <PhGear :size="40" weight="duotone" />
            </div>
            <h3>{{ $t('home.expertise.technology.title') }}</h3>
            <p>{{ $t('home.expertise.technology.description') }}</p>
          </div>
          <div class="expertise-item">
            <div class="expertise-icon">
              <PhCheckCircle :size="40" weight="duotone" />
            </div>
            <h3>{{ $t('home.expertise.onTime.title') }}</h3>
            <p>{{ $t('home.expertise.onTime.description') }}</p>
          </div>
        </div>
      </section>

      <section class="projects-section">
        <div class="section-header">
          <span class="section-label">{{ $t('home.featuredProjects.label') }}</span>
          <h2 class="section-title">{{ $t('home.featuredProjects.title') }}</h2>
          <p class="section-description">
            {{ $t('home.featuredProjects.description') }}
          </p>
        </div>
        <ProjectList />
        <div class="section-cta">
          <router-link to="/projects" class="btn btn-primary">
            <span>{{ $t('home.featuredProjects.viewAll') }}</span>
            <PhArrowRight :size="20" weight="bold" />
          </router-link>
        </div>
      </section>
    </main>

    <Verification />
    <Clients />
  </div>
</template>

<script setup>
import ProjectList from '../components/ProjectList.vue'
import Clients from '../components/Clients.vue'
import Verification from '../components/Verification.vue'
import InfoCard from '../components/InfoCard.vue'
import Services from '../components/Services.vue'
import { PhClock, PhCertificate, PhGear, PhCheckCircle, PhArrowRight } from '@phosphor-icons/vue'
</script>

<style scoped>
.home-page {
  padding-top: 0;
}

.expertise-section {
  padding: 5rem 0;
  background: white;
}

.section-header {
  text-align: center;
  max-width: 700px;
  margin: 0 auto 4rem;
}

.section-label {
  display: inline-block;
  color: var(--primary);
  font-weight: 700;
  font-size: 0.85rem;
  text-transform: uppercase;
  letter-spacing: 1.5px;
  margin-bottom: 1rem;
  font-family: var(--font-heading);
}

.section-title {
  font-size: 2.75rem;
  font-weight: 800;
  color: var(--text);
  margin-bottom: 1rem;
  font-family: var(--font-heading);
  line-height: 1.2;
}

.section-description {
  font-size: 1.15rem;
  color: var(--text-muted);
  line-height: 1.6;
}

.expertise-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
  gap: 2rem;
}

.expertise-item {
  text-align: center;
  padding: 2rem 1.5rem;
  background: var(--page-bg);
  border-radius: var(--radius-xl);
  transition: all 0.3s ease;
  border: 2px solid transparent;
}

.expertise-item:hover {
  transform: translateY(-5px);
  box-shadow: var(--shadow-lg);
  border-color: var(--primary-lighter);
  background: white;
}

.expertise-icon {
  width: 80px;
  height: 80px;
  margin: 0 auto 1.25rem;
  display: flex;
  align-items: center;
  justify-content: center;
  background: white;
  border-radius: var(--radius-lg);
  color: var(--primary);
  box-shadow: var(--shadow-sm);
  transition: all 0.3s ease;
}

.expertise-item:hover .expertise-icon {
  background: var(--primary);
  color: white;
  transform: scale(1.1);
}

.expertise-item h3 {
  font-size: 1.25rem;
  font-weight: 700;
  color: var(--text);
  margin-bottom: 0.75rem;
  font-family: var(--font-heading);
}

.expertise-item p {
  font-size: 0.95rem;
  color: var(--text-muted);
  line-height: 1.6;
  margin: 0;
}

.projects-section {
  padding: 5rem 0;
  background: var(--page-bg);
}

.section-cta {
  text-align: center;
  margin-top: 3rem;
}

.btn {
  display: inline-flex;
  align-items: center;
  gap: 0.75rem;
  padding: 1rem 2rem;
  border-radius: var(--radius-lg);
  text-decoration: none;
  font-weight: 700;
  font-family: var(--font-heading);
  font-size: 1.05rem;
  transition: all 0.3s ease;
}

.btn-primary {
  background: var(--primary);
  color: white;
  box-shadow: var(--shadow-md);
}

.btn-primary:hover {
  background: var(--primary-dark);
  transform: translateY(-3px);
  box-shadow: var(--shadow-xl);
}

@media (max-width: 1024px) {
  .expertise-section,
  .projects-section {
    padding: 4rem 0;
  }
  
  .expertise-grid {
    grid-template-columns: repeat(2, 1fr);
    gap: 2rem;
  }
  
  .section-title {
    font-size: 2.25rem;
  }
}

@media (max-width: 768px) {
  .expertise-section,
  .projects-section {
    padding: 3rem 0;
  }
  
  .section-title {
    font-size: 2rem;
  }
  
  .section-description {
    font-size: 1rem;
  }
  
  .expertise-grid {
    grid-template-columns: 1fr;
    gap: 1.5rem;
  }
  
  .expertise-item h3 {
    font-size: 1.15rem;
  }
  
  .expertise-item p {
    font-size: 0.9rem;
  }
}

@media (max-width: 480px) {
  .expertise-section,
  .projects-section {
    padding: 2.5rem 0;
  }
  
  .section-title {
    font-size: 1.75rem;
  }
  
  .expertise-icon {
    width: 70px;
    height: 70px;
  }
  
  .btn {
    padding: 0.85rem 1.5rem;
    font-size: 0.95rem;
  }
}
</style>
