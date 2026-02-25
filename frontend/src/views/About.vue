<template>
  <main class="about-page">
    <div class="page-header">
      <div class="container">
        <span class="page-label">{{ $t('about.label') }}</span>
        <h1>{{ $t('about.title') }}</h1>
        <p class="page-description">
          {{ $t('about.description') }}
        </p>
      </div>
    </div>
    
    <div class="container">
      <section class="content-section">
        <div class="content-grid">
          <div class="content-main">
            <div class="content-block">
              <h2>
                <PhLightbulb :size="32" weight="duotone" class="section-icon" />
                {{ $t('about.expertise.title') }}
              </h2>
              <p>
                {{ $t('about.expertise.description') }}
              </p>
              <p class="highlight">
                <strong>{{ $t('about.expertise.advantage') }}:</strong> {{ $t('about.expertise.advantageText') }}
              </p>
            </div>

            <div class="content-block">
              <h2>
                <PhTarget :size="32" weight="duotone" class="section-icon" />
                {{ $t('about.approach.title') }}
              </h2>
              <p>
                {{ $t('about.approach.description') }}
              </p>
              <p class="cta-text">
                {{ $t('about.approach.cta') }}
              </p>
            </div>

            <div class="content-block">
              <h2>
                <PhGear :size="32" weight="duotone" class="section-icon" />
                {{ $t('about.servicesList.title') }}
              </h2>
              <div class="services-list">
                <div class="service-item">
                  <PhRoadHorizon :size="24" weight="duotone" class="item-icon" />
                  <div>
                    <h4>{{ $t('about.services.roads.title') }}</h4>
                    <p>{{ $t('about.services.roads.description') }}</p>
                  </div>
                </div>
                <div class="service-item">
                  <PhBridge :size="24" weight="duotone" class="item-icon" />
                  <div>
                    <h4>{{ $t('about.services.bridges.title') }}</h4>
                    <p>{{ $t('about.services.bridges.description') }}</p>
                  </div>
                </div>
                <div class="service-item">
                  <PhBuildings :size="24" weight="duotone" class="item-icon" />
                  <div>
                    <h4>{{ $t('about.services.buildings.title') }}</h4>
                    <p>{{ $t('about.services.buildings.description') }}</p>
                  </div>
                </div>
                <div class="service-item">
                  <PhClipboardText :size="24" weight="duotone" class="item-icon" />
                  <div>
                    <h4>{{ $t('about.services.management.title') }}</h4>
                    <p>{{ $t('about.services.management.description') }}</p>
                  </div>
                </div>
                <div class="service-item">
                  <PhTree :size="24" weight="duotone" class="item-icon" />
                  <div>
                    <h4>{{ $t('about.services.sustainability.title') }}</h4>
                    <p>{{ $t('about.services.sustainability.description') }}</p>
                  </div>
                </div>
                <div class="service-item">
                  <PhLeaf :size="24" weight="duotone" class="item-icon" />
                  <div>
                    <h4>{{ $t('about.services.environmental.title') }}</h4>
                    <p>{{ $t('about.services.environmental.description') }}</p>
                  </div>
                </div>
              </div>
            </div>
          </div>

          <aside class="content-sidebar">
            <div class="stats-card">
              <h3>{{ $t('about.stats.title') }}</h3>
              <div class="stat-item">
                <span class="stat-number">30+</span>
                <span class="stat-label">{{ $t('about.stats.years') }}</span>
              </div>
              <div class="stat-item">
                <span class="stat-number">500+</span>
                <span class="stat-label">{{ $t('about.stats.projects') }}</span>
              </div>
              <div class="stat-item">
                <span class="stat-number">100%</span>
                <span class="stat-label">{{ $t('about.stats.clients') }}</span>
              </div>
            </div>

            <div class="cta-card">
              <PhChatCircleDots :size="48" weight="duotone" class="cta-icon" />
              <h3>{{ $t('about.cta.title') }}</h3>
              <p>{{ $t('about.cta.description') }}</p>
              <router-link to="/contact" class="btn btn-primary">
                <span>{{ $t('about.cta.button') }}</span>
                <PhArrowRight :size="20" weight="bold" />
              </router-link>
            </div>
          </aside>
        </div>
      </section>
    </div>
  </main>
</template>

<script setup>
import { 
  PhLightbulb, PhTarget, PhGear, PhRoadHorizon, PhBridge, 
  PhBuildings, PhClipboardText, PhTree, PhChatCircleDots, PhArrowRight, PhLeaf 
} from '@phosphor-icons/vue';
</script>

<style scoped>
.about-page {
  min-height: 60vh;
}

.page-header {
  background: linear-gradient(135deg, var(--page-bg) 0%, white 100%);
  padding: 3rem 0 2rem;
  text-align: center;
  margin-bottom: 4rem;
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

.content-section {
  padding-bottom: 4rem;
}

.content-grid {
  display: grid;
  grid-template-columns: 1fr 350px;
  gap: 3rem;
  align-items: start;
}

.content-block {
  margin-bottom: 3rem;
}

.content-block h2 {
  display: flex;
  align-items: center;
  gap: 0.75rem;
  font-size: 2rem;
  font-weight: 700;
  color: var(--text);
  margin-bottom: 1.5rem;
  font-family: var(--font-heading);
}

.section-icon {
  color: var(--primary);
}

.content-block p {
  font-size: 1.05rem;
  color: var(--text-muted);
  line-height: 1.8;
  margin-bottom: 1rem;
}

.highlight {
  background: var(--page-bg);
  padding: 1.25rem;
  border-left: 4px solid var(--primary);
  border-radius: var(--radius-md);
}

.cta-text {
  font-size: 1.15rem;
  font-weight: 600;
  color: var(--primary);
  font-style: italic;
}

.services-list {
  display: flex;
  flex-direction: column;
  gap: 1.5rem;
}

.service-item {
  display: flex;
  gap: 1.25rem;
  padding: 1.5rem;
  background: var(--page-bg);
  border-radius: var(--radius-lg);
  transition: all 0.3s ease;
}

.service-item:hover {
  background: white;
  box-shadow: var(--shadow-md);
  transform: translateX(8px);
}

.item-icon {
  color: var(--primary);
  flex-shrink: 0;
  margin-top: 0.25rem;
}

.service-item h4 {
  font-size: 1.1rem;
  font-weight: 700;
  color: var(--text);
  margin: 0 0 0.5rem 0;
  font-family: var(--font-heading);
}

.service-item p {
  font-size: 0.95rem;
  color: var(--text-muted);
  line-height: 1.6;
  margin: 0;
}

.content-sidebar {
  position: sticky;
  top: 6rem;
}

.stats-card {
  background: linear-gradient(135deg, var(--primary) 0%, var(--secondary) 100%);
  padding: 2rem;
  border-radius: var(--radius-xl);
  color: white;
  margin-bottom: 2rem;
  box-shadow: var(--shadow-lg);
}

.stats-card h3 {
  font-size: 1.25rem;
  font-weight: 700;
  margin: 0 0 1.5rem 0;
  font-family: var(--font-heading);
}

.stat-item {
  display: flex;
  flex-direction: column;
  gap: 0.25rem;
  padding: 1.25rem 0;
  border-top: 1px solid rgba(255, 255, 255, 0.2);
}

.stat-item:first-child {
  border-top: none;
  padding-top: 0;
}

.stat-number {
  font-size: 2.5rem;
  font-weight: 800;
  font-family: var(--font-heading);
}

.stat-label {
  font-size: 0.9rem;
  opacity: 0.9;
}

.cta-card {
  background: white;
  padding: 2rem;
  border-radius: var(--radius-xl);
  text-align: center;
  box-shadow: var(--shadow-md);
}

.cta-icon {
  color: var(--primary);
  margin-bottom: 1rem;
}

.cta-card h3 {
  font-size: 1.35rem;
  font-weight: 700;
  color: var(--text);
  margin: 0 0 0.75rem 0;
  font-family: var(--font-heading);
}

.cta-card p {
  font-size: 0.95rem;
  color: var(--text-muted);
  margin: 0 0 1.5rem 0;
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
}

.btn-primary {
  background: var(--primary);
  color: white;
  box-shadow: var(--shadow-sm);
}

.btn-primary:hover {
  background: var(--primary-dark);
  transform: translateY(-2px);
  box-shadow: var(--shadow-md);
}

@media (max-width: 1024px) {
  .content-grid {
    grid-template-columns: 1fr;
    gap: 2rem;
  }
  
  .content-sidebar {
    position: static;
  }
}

@media (max-width: 768px) {
  .page-header {
    padding: 2rem 0 1.5rem;
  }
  
  h1 {
    font-size: 2.25rem;
  }
  
  .page-description {
    font-size: 1rem;
  }
  
  .content-block h2 {
    font-size: 1.5rem;
  }
}
</style>
