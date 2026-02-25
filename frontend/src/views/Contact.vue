<template>
  <main class="contact-page">
    <div class="page-header">
      <div class="container">
        <span class="page-label">{{ $t('contact.getInTouch') }}</span>
        <h1>{{ $t('contact.title') }}</h1>
        <p class="page-description">
          {{ $t('contact.description') }}
        </p>
      </div>
    </div>
    
    <section class="contact-section">
      <div class="container">
        <div class="contact-grid">
          <div class="contact-form-wrapper">
            <div class="form-header">
              <h2>{{ $t('contact.form.title') }}</h2>
              <p>{{ $t('contact.form.subtitle') }}</p>
            </div>
            <form class="contact-form" @submit.prevent="handleSubmit">
              <div class="form-row">
                <div class="form-group">
                  <label for="name">
                    <PhUser :size="18" weight="fill" />
                    {{ $t('contact.form.name') }}
                  </label>
                  <input type="text" id="name" v-model="form.name" required :placeholder="$t('contact.form.namePlaceholder')">
                </div>
                
                <div class="form-group">
                  <label for="email">
                    <PhEnvelope :size="18" weight="fill" />
                    {{ $t('contact.form.email') }}
                  </label>
                  <input type="email" id="email" v-model="form.email" required :placeholder="$t('contact.form.emailPlaceholder')">
                </div>
              </div>
              
              <div class="form-group">
                <label for="subject">
                  <PhTag :size="18" weight="fill" />
                  {{ $t('contact.form.subject') }}
                </label>
                <input type="text" id="subject" v-model="form.subject" required :placeholder="$t('contact.form.subjectPlaceholder')">
              </div>
              
              <div class="form-group">
                <label for="message">
                  <PhChatCircleDots :size="18" weight="fill" />
                  {{ $t('contact.form.message') }}
                </label>
                <textarea id="message" v-model="form.message" rows="6" required :placeholder="$t('contact.form.messagePlaceholder')"></textarea>
              </div>
              
              <button type="submit" class="btn btn-primary" :disabled="isSubmitting">
                <PhPaperPlaneRight :size="20" weight="fill" />
                <span>{{ isSubmitting ? $t('contact.form.sending') : $t('contact.form.send') }}</span>
              </button>
            </form>
          </div>
          
          <div class="contact-info-wrapper">
            <div class="info-card">
              <div class="info-icon">
                <PhMapPin :size="32" weight="duotone" />
              </div>
              <h3>{{ $t('contact.info.office') }}</h3>
              <p>{{ $t('contact.info.address') }}</p>
            </div>
            
            <div class="info-card">
              <div class="info-icon">
                <PhPhone :size="32" weight="duotone" />
              </div>
              <h3>{{ $t('contact.info.phone') }}</h3>
              <p><a href="tel:+237677661747">+237 677 66 17 47</a></p>
            </div>
            
            <div class="info-card">
              <div class="info-icon">
                <PhWhatsappLogo :size="32" weight="duotone" />
              </div>
              <h3>{{ $t('contact.info.phoneWhatsApp') }}</h3>
              <p><a href="https://wa.me/237696809442" target="_blank">+237 696 80 94 42</a></p>
            </div>
            
            <div class="info-card">
              <div class="info-icon">
                <PhEnvelope :size="32" weight="duotone" />
              </div>
              <h3>{{ $t('contact.info.email') }}</h3>
              <p><a href="mailto:macosta.sarl@gmail.com">macosta.sarl@gmail.com</a></p>
            </div>
            
            <div class="info-card">
              <div class="info-icon">
                <PhEnvelopeSimple :size="32" weight="duotone" />
              </div>
              <h3>{{ $t('contact.info.emailCEO') }}</h3>
              <p><a href="mailto:jjtama@macostasarl.com">jjtama@macostasarl.com</a></p>
            </div>
            
            <div class="info-card hours-card">
              <div class="info-icon">
                <PhClock :size="32" weight="duotone" />
              </div>
              <h3>{{ $t('contact.info.hours') }}</h3>
              <div class="hours-list">
                <div class="hours-item">
                  <span>{{ $t('contact.info.mondayFriday') }}</span>
                  <span>{{ $t('contact.info.morning') }}</span>
                </div>
                <div class="hours-item">
                  <span>{{ $t('contact.info.saturday') }}</span>
                  <span>{{ $t('contact.info.afternoon') }}</span>
                </div>
                <div class="hours-item">
                  <span>{{ $t('contact.info.sunday') }}</span>
                  <span>{{ $t('contact.info.closed') }}</span>
                </div>
              </div>
            </div>
          </div>
        </div>
      </div>
    </section>
  </main>
</template>

<script setup>
import { ref } from 'vue';
import { useI18n } from 'vue-i18n';
import { 
  PhUser, PhEnvelope, PhTag, PhChatCircleDots, PhPaperPlaneRight,
  PhMapPin, PhPhone, PhClock, PhWhatsappLogo, PhEnvelopeSimple 
} from '@phosphor-icons/vue';

const { t } = useI18n();

const form = ref({
  name: '',
  email: '',
  subject: '',
  message: ''
});

const isSubmitting = ref(false);

const handleSubmit = async () => {
  isSubmitting.value = true;
  // Simulate API call
  setTimeout(() => {
    alert(t('contact.form.success'));
    form.value = { name: '', email: '', subject: '', message: '' };
    isSubmitting.value = false;
  }, 1000);
};
</script>

<style scoped>
.contact-page {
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

.contact-section {
  padding-bottom: 4rem;
}

.contact-grid {
  display: grid;
  grid-template-columns: 1.5fr 1fr;
  gap: 3rem;
}

.contact-form-wrapper {
  background: white;
  padding: 2.5rem;
  border-radius: var(--radius-xl);
  box-shadow: var(--shadow-md);
}

.form-header {
  margin-bottom: 2rem;
}

.form-header h2 {
  font-size: 1.75rem;
  font-weight: 700;
  color: var(--text);
  margin-bottom: 0.5rem;
  font-family: var(--font-heading);
}

.form-header p {
  color: var(--text-muted);
  font-size: 0.95rem;
}

.contact-form {
  display: flex;
  flex-direction: column;
  gap: 1.5rem;
}

.form-row {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 1.5rem;
}

.form-group {
  display: flex;
  flex-direction: column;
  gap: 0.5rem;
}

label {
  display: flex;
  align-items: center;
  gap: 0.5rem;
  color: var(--text);
  font-weight: 600;
  font-size: 0.95rem;
  font-family: var(--font-heading);
}

label svg {
  color: var(--primary);
}

input,
textarea {
  width: 100%;
  padding: 0.875rem 1.25rem;
  border: 2px solid var(--gray-200);
  border-radius: var(--radius-md);
  font-size: 1rem;
  font-family: var(--font-body);
  transition: all 0.3s ease;
  background: var(--page-bg);
}

input:focus,
textarea:focus {
  outline: none;
  border-color: var(--primary);
  background: white;
  box-shadow: 0 0 0 3px var(--primary-lighter);
}

textarea {
  resize: vertical;
  min-height: 120px;
}

.btn {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  gap: 0.75rem;
  padding: 1rem 2rem;
  border: none;
  border-radius: var(--radius-lg);
  font-weight: 700;
  font-family: var(--font-heading);
  font-size: 1.05rem;
  cursor: pointer;
  transition: all 0.3s ease;
}

.btn-primary {
  background: var(--primary);
  color: white;
  box-shadow: var(--shadow-md);
}

.btn-primary:hover:not(:disabled) {
  background: var(--primary-dark);
  transform: translateY(-2px);
  box-shadow: var(--shadow-lg);
}

.btn-primary:disabled {
  opacity: 0.6;
  cursor: not-allowed;
}

.contact-info-wrapper {
  display: flex;
  flex-direction: column;
  gap: 1.5rem;
}

.info-card {
  background: var(--page-bg);
  padding: 2rem;
  border-radius: var(--radius-xl);
  transition: all 0.3s ease;
}

.info-card:hover {
  background: white;
  box-shadow: var(--shadow-md);
  transform: translateY(-3px);
}

.info-icon {
  width: 60px;
  height: 60px;
  background: white;
  border-radius: var(--radius-lg);
  display: flex;
  align-items: center;
  justify-content: center;
  color: var(--primary);
  margin-bottom: 1rem;
  box-shadow: var(--shadow-sm);
}

.info-card h3 {
  font-size: 1.15rem;
  font-weight: 700;
  color: var(--text);
  margin: 0 0 0.75rem 0;
  font-family: var(--font-heading);
}

.info-card p {
  color: var(--text-muted);
  line-height: 1.7;
  margin: 0;
}

.info-card a {
  color: var(--primary);
  text-decoration: none;
  font-weight: 600;
  transition: color 0.3s ease;
}

.info-card a:hover {
  color: var(--primary-dark);
}

.hours-card {
  background: linear-gradient(135deg, var(--primary) 0%, var(--secondary) 100%);
  color: white;
}

.hours-card .info-icon {
  background: rgba(255, 255, 255, 0.2);
  color: white;
}

.hours-card h3 {
  color: white;
}

.hours-list {
  display: flex;
  flex-direction: column;
  gap: 0.75rem;
}

.hours-item {
  display: flex;
  justify-content: space-between;
  padding: 0.5rem 0;
  border-bottom: 1px solid rgba(255, 255, 255, 0.2);
  font-size: 0.9rem;
}

.hours-item:last-child {
  border-bottom: none;
}

.hours-item span:first-child {
  opacity: 0.9;
}

.hours-item span:last-child {
  font-weight: 600;
}

@media (max-width: 1024px) {
  .contact-grid {
    grid-template-columns: 1fr;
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
  
  .contact-form-wrapper {
    padding: 1.5rem;
  }
  
  .form-row {
    grid-template-columns: 1fr;
    gap: 1.5rem;
  }
}
</style>
