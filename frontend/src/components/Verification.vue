<template>
  <div class="verification-section">
    <div class="container">
      <div class="section-header">
        <span class="section-label">{{ $t('home.verification.label') }}</span>
        <h2 class="section-title">{{ $t('home.verification.title') }}</h2>
      </div>
      <div class="verification-grid">
        <div v-for="item in verificationItems" :key="item.name" class="verification-card">
          <div class="verification-icon">
            <component :is="item.icon" :size="48" weight="duotone" />
          </div>
          <h3 class="verification-title">{{ item.name }}</h3>
          <p class="verification-description">{{ item.description }}</p>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, computed } from 'vue';
import { useI18n } from 'vue-i18n';
import { PhCertificate, PhBuilding, PhIdentificationBadge } from '@phosphor-icons/vue';

const { t, locale } = useI18n();

const verificationItems = computed(() => [
  {
    name: locale.value === 'fr' ? t('home.verification.iso.name') : 'ISO Certification',
    icon: PhCertificate,
    description: locale.value === 'fr' ? t('home.verification.iso.description') : 'Internationally recognized quality management standards for construction excellence.'
  },
  {
    name: locale.value === 'fr' ? t('home.verification.registration.name') : 'Business Registration',
    icon: PhBuilding,
    description: locale.value === 'fr' ? t('home.verification.registration.description') : 'Officially registered and licensed civil engineering company in Cameroon.'
  },
  {
    name: locale.value === 'fr' ? t('home.verification.license.name') : 'Professional License',
    icon: PhIdentificationBadge,
    description: locale.value === 'fr' ? t('home.verification.license.description') : 'Authorized and licensed by relevant government authorities for engineering services.'
  }
]);
</script>

<style scoped>
.verification-section {
  padding: 5rem 0;
  background: white;
}

.section-header {
  text-align: center;
  margin-bottom: 3.5rem;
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
  font-size: 2.5rem;
  font-weight: 800;
  color: var(--text);
  font-family: var(--font-heading);
}

.verification-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
  gap: 2rem;
}

.verification-card {
  background: var(--page-bg);
  border-radius: var(--radius-xl);
  padding: 2.5rem;
  text-align: center;
  transition: all 0.3s ease;
  border: 2px solid transparent;
}

.verification-card:hover {
  transform: translateY(-5px);
  box-shadow: var(--shadow-lg);
  border-color: var(--primary-lighter);
  background: white;
}

.verification-icon {
  width: 90px;
  height: 90px;
  margin: 0 auto 1.5rem;
  display: flex;
  align-items: center;
  justify-content: center;
  background: white;
  border-radius: var(--radius-lg);
  color: var(--primary);
  box-shadow: var(--shadow-md);
  transition: all 0.3s ease;
}

.verification-card:hover .verification-icon {
  background: var(--primary);
  color: white;
  transform: scale(1.1);
}

.verification-title {
  margin: 0 0 1rem 0;
  color: var(--text);
  font-size: 1.35rem;
  font-weight: 700;
  font-family: var(--font-heading);
}

.verification-description {
  margin: 0;
  color: var(--text-muted);
  line-height: 1.7;
  font-size: 1rem;
}

@media (max-width: 768px) {
  .verification-section {
    padding: 3rem 0;
  }
  
  .section-title {
    font-size: 2rem;
  }
  
  .verification-grid {
    grid-template-columns: 1fr;
    gap: 1.5rem;
  }
}
</style>
