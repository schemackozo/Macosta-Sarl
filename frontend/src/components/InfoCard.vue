<template>
  <div class="info-card-wrapper">
    <div class="container">
      <div class="info-card">
        <div class="card-image">
          <img src="../assets/images/ontime-construction-img1.jpg" alt="Engineering Excellence" />
          <div class="image-overlay"></div>
        </div>
        <div class="card-content">
          <span class="section-label">{{ $t('home.infoCard.label') }}</span>
          <h2>{{ $t('home.infoCard.title') }}</h2>
          <p>
            {{ $t('home.infoCard.description') }}
          </p>
          <div class="stats">
            <div class="stat">
              <PhClock :size="32" weight="fill" class="stat-icon" />
              <span class="number">30+</span>
              <span class="label">{{ $t('home.infoCard.yearsExperience') }}</span>
            </div>
            <div class="stat">
              <PhBuildings :size="32" weight="fill" class="stat-icon" />
              <span class="number">500+</span>
              <span class="label">{{ $t('home.infoCard.projectsCompleted') }}</span>
            </div>
            <div class="stat">
              <PhSealCheck :size="32" weight="fill" class="stat-icon" />
              <span class="number">100%</span>
              <span class="label">{{ $t('home.infoCard.clientSatisfaction') }}</span>
            </div>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { PhClock, PhBuildings, PhSealCheck } from '@phosphor-icons/vue';
</script>

<style scoped>
.info-card-wrapper {
  margin-top: -80px;
  position: relative;
  z-index: 10;
  padding: 0 1rem;
}

.info-card {
  width: 100%;
  background: white;
  border-radius: var(--radius-xl);
  box-shadow: var(--shadow-2xl);
  overflow: hidden;
  display: grid;
  grid-template-columns: 1fr 1.2fr;
  gap: 0;
}

.card-image {
  position: relative;
  min-height: 400px;
  overflow: hidden;
}

.card-image img {
  width: 100%;
  height: 100%;
  object-fit: cover;
  display: block;
  transition: transform 0.5s ease;
}

.card-image:hover img {
  transform: scale(1.05);
}

.image-overlay {
  position: absolute;
  top: 0;
  left: 0;
  width: 100%;
  height: 100%;
  background: linear-gradient(135deg, rgba(70, 130, 180, 0.2) 0%, rgba(34, 76, 152, 0.3) 100%);
  pointer-events: none;
}

.card-content {
  padding: 3rem;
  display: flex;
  flex-direction: column;
  justify-content: center;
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

.card-content h2 {
  font-size: 2.25rem;
  font-weight: 700;
  color: var(--text);
  margin-bottom: 1.5rem;
  font-family: var(--font-heading);
  line-height: 1.2;
}

.card-content p {
  font-size: 1.1rem;
  color: var(--text-muted);
  line-height: 1.7;
  margin-bottom: 2.5rem;
}

.stats {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 2rem;
}

.stat {
  text-align: center;
  padding: 1.5rem 1rem;
  border-radius: var(--radius-lg);
  background: var(--page-bg);
  transition: all 0.3s ease;
}

.stat:hover {
  background: linear-gradient(135deg, var(--primary-lighter) 0%, var(--page-bg) 100%);
  transform: translateY(-5px);
  box-shadow: var(--shadow-md);
}

.stat-icon {
  color: var(--primary);
  margin-bottom: 0.75rem;
}

.number {
  display: block;
  font-size: 2rem;
  font-weight: 800;
  color: var(--primary);
  font-family: var(--font-heading);
  margin-bottom: 0.25rem;
}

.label {
  display: block;
  font-size: 0.85rem;
  color: var(--text-muted);
  font-weight: 600;
  text-transform: uppercase;
  letter-spacing: 0.5px;
}

@media (max-width: 1024px) {
  .info-card {
    grid-template-columns: 1fr;
  }
  
  .card-image {
    min-height: 300px;
  }
  
  .card-content {
    padding: 2rem;
  }
  
  .stats {
    grid-template-columns: 1fr;
    gap: 1rem;
  }
}

@media (max-width: 768px) {
  .info-card-wrapper {
    margin-top: -40px;
  }
  
  .card-content h2 {
    font-size: 1.75rem;
  }
  
  .card-content {
    padding: 1.5rem;
  }
}
</style>
