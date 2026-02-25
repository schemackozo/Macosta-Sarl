<template>
  <div class="clients-section">
    <div class="container">
      <div class="section-header">
        <span class="section-label">{{ $t('team.label') }}</span>
        <h2 class="section-title">{{ $t('team.title') }}</h2>
        <div class="title-underline"></div>
      </div>
      <div class="clients-grid">
        <article v-for="(client, index) in clients" :key="client.name" class="client-card" :data-index="index">
          <div class="card-inner">
            <div class="client-image-wrapper">
              <div class="client-image">
                <img :src="client.logo" :alt="client.name" loading="lazy" />
                <div class="image-overlay">
                  <div class="overlay-gradient"></div>
                </div>
              </div>
              <div class="status-badge">
                <PhSealCheck :size="24" weight="fill" />
              </div>
            </div>
            <div class="client-info">
              <h3 class="client-name">{{ client.name }}</h3>
              <p class="client-role">{{ client.role }}</p>
              <div class="divider"></div>
              <div class="social-links">
                <a href="#" class="social-link" aria-label="LinkedIn">
                  <PhLinkedinLogo :size="20" weight="fill" />
                </a>
                <a href="#" class="social-link" aria-label="Email">
                  <PhEnvelope :size="20" weight="fill" />
                </a>
              </div>
            </div>
          </div>
        </article>
      </div>
    </div>
  </div>
</template>

<script setup>
import { computed } from 'vue';
import { useI18n } from 'vue-i18n';
import { PhSealCheck, PhLinkedinLogo, PhEnvelope } from '@phosphor-icons/vue';

const { t } = useI18n();

const clients = computed(() => [
  { 
    name: t('team.members.ceo.name'), 
    role: t('team.members.ceo.role'), 
    logo: '/src/assets/images/ewang.jpg' 
  },
  { 
    name: t('team.members.manager1.name'), 
    role: t('team.members.manager1.role'), 
    logo: '/src/assets/images/1.jpg' 
  },
  { 
    name: t('team.members.manager2.name'), 
    role: t('team.members.manager2.role'), 
    logo: '/src/assets/images/1.jpg' 
  },
]);
</script>

<style scoped>
.clients-section {
  padding: 4rem 0;
  background: linear-gradient(180deg, var(--page-bg) 0%, white 50%, var(--page-bg) 100%);
  position: relative;
  overflow: hidden;
}

.clients-section::before {
  content: '';
  position: absolute;
  top: 0;
  left: 0;
  width: 100%;
  height: 100%;
  background: radial-gradient(circle at 20% 50%, rgba(70, 130, 180, 0.05) 0%, transparent 50%);
  pointer-events: none;
}

.section-header {
  text-align: center;
  margin-bottom: 4.5rem;
  position: relative;
}

.section-label {
  display: inline-block;
  color: var(--primary);
  font-weight: 700;
  font-size: 0.9rem;
  text-transform: uppercase;
  letter-spacing: 2px;
  margin-bottom: 1rem;
  font-family: var(--font-heading);
  position: relative;
}

.section-label::before,
.section-label::after {
  content: '';
  position: absolute;
  top: 50%;
  width: 30px;
  height: 2px;
  background: var(--primary);
}

.section-label::before {
  right: calc(100% + 1rem);
}

.section-label::after {
  left: calc(100% + 1rem);
}

.section-title {
  font-size: 2.25rem;
  font-weight: 800;
  color: var(--text);
  font-family: var(--font-heading);
  margin-bottom: 0.75rem;
  line-height: 1.2;
}

.title-underline {
  width: 80px;
  height: 4px;
  background: linear-gradient(90deg, transparent, var(--primary), transparent);
  margin: 0 auto;
  border-radius: 2px;
}

.clients-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(280px, 1fr));
  gap: 1.5rem;
  max-width: 1000px;
  margin: 0 auto;
}

.client-card {
  position: relative;
  animation: fadeInUp 0.6s ease-out backwards;
}

.client-card[data-index="0"] {
  animation-delay: 0.1s;
}

.client-card[data-index="1"] {
  animation-delay: 0.2s;
}

.client-card[data-index="2"] {
  animation-delay: 0.3s;
}

@keyframes fadeInUp {
  from {
    opacity: 0;
    transform: translateY(30px);
  }
  to {
    opacity: 1;
    transform: translateY(0);
  }
}

.card-inner {
  background: white;
  border-radius: var(--radius-2xl);
  overflow: hidden;
  box-shadow: 0 10px 30px rgba(0, 0, 0, 0.08);
  transition: all 0.4s cubic-bezier(0.4, 0, 0.2, 1);
  position: relative;
  border: 1px solid rgba(70, 130, 180, 0.1);
}

.client-card:hover .card-inner {
  transform: translateY(-12px);
  box-shadow: 0 20px 40px rgba(70, 130, 180, 0.15);
  border-color: var(--primary-light);
}

.client-image-wrapper {
  position: relative;
  overflow: hidden;
}

.client-image {
  height: 280px;
  overflow: hidden;
  position: relative;
  background: linear-gradient(135deg, var(--gray-100) 0%, var(--gray-200) 100%);
}

.client-image img {
  width: 100%;
  height: 100%;
  object-fit: cover;
  object-position: center;
  transition: transform 0.6s cubic-bezier(0.4, 0, 0.2, 1);
  filter: grayscale(20%);
}

.client-card:hover .client-image img {
  transform: scale(1.08);
  filter: grayscale(0%);
}

.image-overlay {
  position: absolute;
  top: 0;
  left: 0;
  width: 100%;
  height: 100%;
  pointer-events: none;
}

.overlay-gradient {
  position: absolute;
  bottom: 0;
  left: 0;
  width: 100%;
  height: 50%;
  background: linear-gradient(to top, rgba(0, 0, 0, 0.4) 0%, transparent 100%);
  opacity: 0.7;
  transition: opacity 0.4s ease;
}

.client-card:hover .overlay-gradient {
  opacity: 0.3;
}

.status-badge {
  position: absolute;
  top: 1.25rem;
  right: 1.25rem;
  background: white;
  width: 50px;
  height: 50px;
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.15);
  color: var(--primary);
  transition: all 0.3s ease;
  z-index: 10;
}

.client-card:hover .status-badge {
  transform: rotate(15deg) scale(1.1);
  background: var(--primary);
  color: white;
}

.client-info {
  padding: 1.5rem 1.25rem;
  text-align: center;
  background: white;
  position: relative;
}

.client-name {
  margin: 0 0 0.5rem 0;
  color: var(--text);
  font-size: 1.45rem;
  font-weight: 700;
  font-family: var(--font-heading);
  line-height: 1.3;
  transition: color 0.3s ease;
}

.client-card:hover .client-name {
  color: var(--primary-dark);
}

.client-role {
  margin: 0 0 1.25rem 0;
  color: var(--primary);
  font-size: 1rem;
  font-weight: 600;
  text-transform: uppercase;
  letter-spacing: 0.75px;
  font-family: var(--font-heading);
}

.divider {
  width: 50px;
  height: 3px;
  background: linear-gradient(90deg, transparent, var(--primary-light), transparent);
  margin: 0 auto 1.25rem;
  border-radius: 2px;
  transition: all 0.3s ease;
}

.client-card:hover .divider {
  width: 80px;
  background: linear-gradient(90deg, var(--primary-dark), var(--primary), var(--primary-dark));
}

.social-links {
  display: flex;
  gap: 0.75rem;
  justify-content: center;
  align-items: center;
}

.social-link {
  display: flex;
  align-items: center;
  justify-content: center;
  width: 40px;
  height: 40px;
  border-radius: 50%;
  background: var(--page-bg);
  color: var(--text-muted);
  text-decoration: none;
  transition: all 0.3s ease;
  border: 1px solid var(--gray-200);
}

.social-link:hover {
  background: var(--primary);
  color: white;
  transform: translateY(-3px);
  box-shadow: 0 4px 12px rgba(70, 130, 180, 0.3);
  border-color: var(--primary);
}

/* Responsive Design */
@media (max-width: 1024px) {
  .clients-section {
    padding: 5rem 0;
  }
  
  .section-title {
    font-size: 2.5rem;
  }
  
  .clients-grid {
    gap: 2rem;
  }
}

@media (max-width: 768px) {
  .clients-section {
    padding: 4rem 0;
  }
  
  .section-header {
    margin-bottom: 3rem;
  }
  
  .section-label::before,
  .section-label::after {
    display: none;
  }
  
  .section-title {
    font-size: 2rem;
  }
  
  .clients-grid {
    grid-template-columns: 1fr;
    gap: 2rem;
    max-width: 450px;
  }
  
  .client-image {
    height: 350px;
  }
  
  .client-info {
    padding: 1.75rem 1.5rem;
  }
  
  .client-name {
    font-size: 1.35rem;
  }
  
  .client-role {
    font-size: 0.95rem;
  }
}

@media (max-width: 480px) {
  .clients-section {
    padding: 3rem 0;
  }
  
  .section-title {
    font-size: 1.75rem;
  }
  
  .clients-grid {
    gap: 1.75rem;
  }
  
  .client-image {
    height: 320px;
  }
  
  .status-badge {
    width: 45px;
    height: 45px;
  }
  
  .client-info {
    padding: 1.5rem 1.25rem;
  }
  
  .client-name {
    font-size: 1.25rem;
  }
  
  .social-link {
    width: 38px;
    height: 38px;
  }
}
</style>
