<template>
  <section class="services-section">
    <div class="container">
      <div class="section-header">
        <span class="section-label">{{ $t('services.label') }}</span>
        <h2 class="section-title">{{ $t('services.title') }}</h2>
        <p class="section-description">
          {{ $t('services.description') }}
        </p>
      </div>
      
      <div class="services-grid">
        <div class="service-card">
          <div class="service-icon">
            <PhRoadHorizon :size="48" weight="duotone" />
          </div>
          <div class="service-content">
            <h3>{{ $t('services.road.title') }}</h3>
            <p>
              {{ $t('services.road.description') }}
            </p>
            <router-link to="/projects?category=road" class="service-link">
              <span>{{ $t('services.road.link') }}</span>
              <PhArrowRight :size="20" weight="bold" />
            </router-link>
          </div>
          <div class="service-image">
            <img src="/src/assets/images/heavy-machines-construction-workers-working-building-1-1536x1152.jpg" alt="Road Construction">
          </div>
        </div>

        <div class="service-card">
          <div class="service-icon">
            <PhBridge :size="48" weight="duotone" />
          </div>
          <div class="service-content">
            <h3>{{ $t('services.bridge.title') }}</h3>
            <p>
              {{ $t('services.bridge.description') }}
            </p>
            <router-link to="/projects?category=bridge" class="service-link">
              <span>{{ $t('services.bridge.link') }}</span>
              <PhArrowRight :size="20" weight="bold" />
            </router-link>
          </div>
          <div class="service-image">
            <img src="/src/assets/images/cantilever-bridge.jpg" alt="Bridge Construction">
          </div>
        </div>

        <div class="service-card">
          <div class="service-icon">
            <PhBuildings :size="48" weight="duotone" />
          </div>
          <div class="service-content">
            <h3>{{ $t('services.building.title') }}</h3>
            <p>
              {{ $t('services.building.description') }}
            </p>
            <router-link to="/projects?category=building" class="service-link">
              <span>{{ $t('services.building.link') }}</span>
              <PhArrowRight :size="20" weight="bold" />
            </router-link>
          </div>
          <div class="service-image">
            <img src="/src/assets/images/Trencon-Building-Projects.jpg" alt="Building Construction">
          </div>
        </div>

        <div class="service-card">
          <div class="service-icon">
            <PhTree :size="48" weight="duotone" />
          </div>
          <div class="service-content">
            <h3>{{ $t('services.environmental.title') }}</h3>
            <p>
              {{ $t('services.environmental.description') }}
            </p>
            <router-link to="/contact" class="service-link">
              <span>{{ $t('services.environmental.link') }}</span>
              <PhArrowRight :size="20" weight="bold" />
            </router-link>
          </div>
          <div class="service-image">
            <img src="/src/assets/images/header6.png" alt="Environmental Impact Studies">
          </div>
        </div>
      </div>
    </div>
  </section>
</template>

<script setup>
import { PhRoadHorizon, PhBridge, PhBuildings, PhArrowRight, PhTree } from '@phosphor-icons/vue';
</script>

<style scoped>
.services-section {
  padding: 5rem 0;
  background: var(--page-bg);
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

.services-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
  gap: 2rem;
}

@media (max-width: 768px) {
  .services-grid {
    grid-template-columns: 1fr;
  }
}

.service-card {
  background: white;
  border-radius: var(--radius-xl);
  overflow: hidden;
  box-shadow: var(--shadow-md);
  transition: all 0.4s ease;
  position: relative;
}

.service-card:hover {
  transform: translateY(-8px);
  box-shadow: var(--shadow-2xl);
}

.service-image {
  height: 220px;
  overflow: hidden;
  position: relative;
}

.service-image img {
  width: 100%;
  height: 100%;
  object-fit: cover;
  transition: transform 0.5s ease;
}

.service-card:hover .service-image img {
  transform: scale(1.1);
}

.service-icon {
  position: absolute;
  top: 1.5rem;
  right: 1.5rem;
  background: white;
  width: 80px;
  height: 80px;
  border-radius: var(--radius-lg);
  display: flex;
  align-items: center;
  justify-content: center;
  box-shadow: var(--shadow-lg);
  z-index: 10;
  color: var(--primary);
  transition: all 0.3s ease;
}

.service-card:hover .service-icon {
  background: var(--primary);
  color: white;
  transform: rotate(5deg) scale(1.05);
}

.service-content {
  padding: 2rem;
}

.service-content h3 {
  font-size: 1.5rem;
  font-weight: 700;
  color: var(--text);
  margin-bottom: 1rem;
  font-family: var(--font-heading);
  line-height: 1.3;
}

.service-content p {
  font-size: 1rem;
  color: var(--text-muted);
  line-height: 1.7;
  margin-bottom: 1.5rem;
}

.service-link {
  display: inline-flex;
  align-items: center;
  gap: 0.5rem;
  color: var(--primary);
  text-decoration: none;
  font-weight: 700;
  font-family: var(--font-heading);
  font-size: 0.95rem;
  transition: all 0.3s ease;
}

.service-link:hover {
  gap: 0.75rem;
  color: var(--primary-dark);
}

@media (max-width: 1200px) {
  .services-grid {
    grid-template-columns: repeat(auto-fit, minmax(280px, 1fr));
  }
}

@media (max-width: 1024px) {
  .services-section {
    padding: 4rem 0;
  }
  
  .section-title {
    font-size: 2.25rem;
  }
}

@media (max-width: 768px) {
  .services-section {
    padding: 3rem 0;
  }
  
  .section-title {
    font-size: 2rem;
  }
  
  .services-grid {
    gap: 1.5rem;
  }
  
  .service-content h3 {
    font-size: 1.35rem;
  }
  
  .service-content p {
    font-size: 0.95rem;
  }
}

@media (max-width: 480px) {
  .services-section {
    padding: 2.5rem 0;
  }
  
  .section-title {
    font-size: 1.75rem;
  }
  
  .service-image {
    height: 200px;
  }
  
  .service-icon {
    width: 70px;
    height: 70px;
  }
  
  .service-content {
    padding: 1.75rem;
  }
}
</style>
