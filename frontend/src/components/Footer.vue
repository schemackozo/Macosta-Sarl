<template>
  <footer class="site-footer">
    <div class="footer-cta">
      <div class="container">
        <div class="cta-content">
          <h2>{{ $t('footer.cta.title') }}</h2>
          <p>{{ $t('footer.cta.description') }}</p>
          <router-link to="/contact" class="btn btn-light">
            <span>{{ $t('footer.cta.button') }}</span>
            <PhArrowRight :size="20" weight="bold" />
          </router-link>
        </div>
      </div>
    </div>
    
    <div class="footer-main">
      <div class="container footer-grid">
        <div class="footer-col">
          <div class="footer-brand">
            <img src="/src/assets/images/macosta-logo-noback.png" alt="Macosta Logo" class="footer-logo" />
            <div class="brand-text">
              <span class="company-name">MACOSTA Sarl</span>
              <span class="country">CAMEROUN</span>
            </div>
          </div>
          <p class="footer-description">
            {{ $t('footer.description') }}
          </p>
          <div class="footer-social">
            <!-- Add social icons here if needed -->
          </div>
        </div>

        <div class="footer-col">
          <h4>{{ $t('footer.quickLinks.title') }}</h4>
          <ul class="footer-links">
            <li><router-link to="/about">{{ $t('footer.quickLinks.about') }}</router-link></li>
            <li><router-link to="/projects">{{ $t('footer.quickLinks.projects') }}</router-link></li>
            <li><router-link to="/blog">{{ $t('footer.quickLinks.blog') }}</router-link></li>
            <li><router-link to="/engineering-calculator">{{ $t('footer.quickLinks.calculator') }}</router-link></li>
          </ul>
        </div>

        <div class="footer-col">
          <h4>{{ $t('footer.services.title') }}</h4>
          <ul class="footer-links">
            <li><a href="/projects?category=road">{{ $t('footer.services.road') }}</a></li>
            <li><a href="/projects?category=bridge">{{ $t('footer.services.bridge') }}</a></li>
            <li><a href="/projects?category=building">{{ $t('footer.services.building') }}</a></li>
            <li><a href="#">{{ $t('footer.services.infrastructure') }}</a></li>
            <li><a href="#">{{ $t('footer.services.environmental') }}</a></li>
          </ul>
        </div>

        <div class="footer-col">
          <h4>{{ $t('footer.contact.title') }}</h4>
          <ul class="footer-contact">
            <li>
              <PhMapPin :size="18" weight="fill" />
              <span>{{ $t('footer.contact.address') }}</span>
            </li>
            <li>
              <PhPhone :size="18" weight="fill" />
              <a href="tel:+237677661747">{{ $t('footer.contact.phone') }}</a>
            </li>
            <li>
              <PhWhatsappLogo :size="18" weight="fill" />
              <a href="https://wa.me/237696809442" target="_blank">{{ $t('footer.contact.phoneWhatsApp') }}</a>
            </li>
            <li>
              <PhEnvelope :size="18" weight="fill" />
              <a href="mailto:macosta.sarl@gmail.com">{{ $t('footer.contact.email') }}</a>
            </li>
          </ul>
        </div>
      </div>
    </div>

    <div class="footer-bottom">
      <div class="container footer-bottom-inner">
        <p>&copy; {{ year }} {{ $t('footer.legal.copyright') }}</p>
        <div class="footer-legal">
          <a href="#">{{ $t('footer.legal.privacy') }}</a>
          <span>•</span>
          <a href="#">{{ $t('footer.legal.terms') }}</a>
        </div>
      </div>
    </div>
  </footer>
</template>

<script setup>
import { ref } from 'vue';
import { PhArrowRight, PhMapPin, PhPhone, PhEnvelope, PhWhatsappLogo } from '@phosphor-icons/vue';

const year = ref(new Date().getFullYear());
</script>

<style scoped>
.site-footer {
  background: var(--gray-900);
  color: var(--gray-300);
  margin-top: 4rem;
}

.footer-cta {
  background: linear-gradient(135deg, var(--primary) 0%, var(--secondary) 100%);
  padding: 4rem 0;
  text-align: center;
  color: white;
}

.cta-content h2 {
  font-size: 2.5rem;
  font-weight: 700;
  margin-bottom: 1rem;
  font-family: var(--font-heading);
}

.cta-content p {
  font-size: 1.25rem;
  margin-bottom: 2rem;
  opacity: 0.95;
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
  box-shadow: var(--shadow-lg);
}

.btn-light {
  background: white;
  color: var(--primary);
}

.btn-light:hover {
  background: var(--page-bg);
  transform: translateY(-3px);
  box-shadow: var(--shadow-xl);
}

.footer-main {
  padding: 4rem 0 2rem;
  background: var(--gray-900);
}

.footer-grid {
  display: grid;
  grid-template-columns: 2fr 1fr 1fr 1.5fr;
  gap: 3rem;
}

.footer-col h4 {
  color: white;
  font-size: 1.1rem;
  font-weight: 700;
  margin-bottom: 1.5rem;
  font-family: var(--font-heading);
  text-transform: uppercase;
  letter-spacing: 0.5px;
}

.footer-brand {
  display: flex;
  align-items: center;
  gap: 1rem;
  margin-bottom: 1.5rem;
}

.footer-logo {
  height: 60px;
  width: auto;
}

.brand-text {
  display: flex;
  flex-direction: column;
  gap: 0.2rem;
}

.company-name {
  color: var(--primary-light);
  font-weight: 700;
  font-size: 1.1rem;
  font-family: var(--font-heading);
}

.country {
  color: #dc3545;
  font-weight: 600;
  font-size: 0.85rem;
  letter-spacing: 0.5px;
}

.footer-description {
  color: var(--gray-400);
  line-height: 1.6;
  margin-bottom: 1.5rem;
}

.footer-links {
  list-style: none;
  padding: 0;
  margin: 0;
}

.footer-links li {
  margin-bottom: 0.75rem;
}

.footer-links a {
  color: var(--gray-400);
  text-decoration: none;
  transition: color 0.3s ease;
  display: inline-block;
}

.footer-links a:hover {
  color: var(--primary-light);
  padding-left: 0.5rem;
}

.footer-contact {
  list-style: none;
  padding: 0;
  margin: 0;
}

.footer-contact li {
  display: flex;
  align-items: flex-start;
  gap: 0.75rem;
  margin-bottom: 1rem;
  color: var(--gray-400);
}

.footer-contact li svg {
  color: var(--primary-light);
  flex-shrink: 0;
  margin-top: 0.2rem;
}

.footer-contact a {
  color: var(--gray-400);
  text-decoration: none;
  transition: color 0.3s ease;
}

.footer-contact a:hover {
  color: var(--primary-light);
}

.footer-bottom {
  border-top: 1px solid rgba(255, 255, 255, 0.1);
  padding: 1.5rem 0;
  background: var(--gray-900);
}

.footer-bottom-inner {
  display: flex;
  justify-content: space-between;
  align-items: center;
  color: var(--gray-500);
  font-size: 0.9rem;
}

.footer-legal {
  display: flex;
  gap: 1rem;
  align-items: center;
}

.footer-legal a {
  color: var(--gray-500);
  text-decoration: none;
  transition: color 0.3s ease;
}

.footer-legal a:hover {
  color: var(--primary-light);
}

@media (max-width: 1024px) {
  .footer-grid {
    grid-template-columns: 1fr 1fr;
    gap: 2rem;
  }
  
  .cta-content h2 {
    font-size: 2.25rem;
  }
}

@media (max-width: 768px) {
  .footer-cta {
    padding: 2.5rem 1rem;
  }
  
  .cta-content h2 {
    font-size: 1.75rem;
  }
  
  .cta-content p {
    font-size: 1rem;
  }
  
  .btn {
    padding: 0.85rem 1.5rem;
    font-size: 0.95rem;
  }
  
  .footer-main {
    padding: 3rem 0 2rem;
  }
  
  .footer-grid {
    grid-template-columns: 1fr;
    gap: 2.5rem;
  }
  
  .footer-bottom-inner {
    flex-direction: column;
    gap: 1rem;
    text-align: center;
  }
}

@media (max-width: 480px) {
  .footer-cta {
    padding: 2rem 1rem;
  }
  
  .cta-content h2 {
    font-size: 1.5rem;
  }
  
  .footer-logo {
    height: 45px;
  }
  
  .footer-col h4 {
    font-size: 1rem;
  }
}
</style>
