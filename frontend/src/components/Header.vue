<template>
  <div class="header-container" :style="{ height: headerHeight }">
    <div class="header-background" :style="headerImageStyle"></div>

    <div v-if="route.name === 'home'" class="hero-content container">
      <h1>{{ $t('header.hero.title') }}</h1>
      <p class="lead">
        {{ $t('header.hero.subtitle') }}
      </p>
      <router-link to="/projects" class="btn btn-primary">
        <span>{{ $t('header.hero.cta') }}</span>
        <PhArrowRight :size="20" weight="bold" />
      </router-link>
    </div>

    <div class="header-wrapper" ref="headerRef" :class="{ scrolled: isScrolled }">
      <div class="topbar">
        <div class="container topbar-inner">
          <div class="phone">
            <PhPhone :size="16" weight="fill" />
            <a href="tel:+237677661747">{{ $t('header.phone') }}</a>
          </div>
          <div class="top-links">
            <PhEnvelope :size="16" weight="fill" />
            <a href="mailto:macosta.sarl@gmail.com">{{ $t('header.email') }}</a>
          </div>
        </div>
      </div>
      <div class="site-header">
        <div class="container header-inner">
          <router-link to="/" class="brand">
            <img src="/src/assets/images/macosta-logo-noback.png" alt="Macosta Logo" class="brand-logo" />
            <div class="brand-text">
              <span class="company-name">MACOSTA Sarl</span>
              <span class="country">CAMEROUN</span>
            </div>
          </router-link>
          <nav class="nav">
            <router-link to="/">{{ $t('nav.home') }}</router-link>
            <router-link to="/projects">{{ $t('nav.projects') }}</router-link>
            <router-link to="/about">{{ $t('nav.about') }}</router-link>
            <router-link to="/blog">{{ $t('nav.blog') }}</router-link>
            <router-link to="/contact">{{ $t('nav.contact') }}</router-link>
            <router-link to="/engineering-calculator" class="btn-nav">{{ $t('nav.calculator') }}</router-link>
            <LanguageSwitcher />
          </nav>
          <button class="mobile-menu-btn" @click="toggleMobileMenu">
            <PhList v-if="!mobileMenuOpen" :size="28" weight="bold" />
            <PhX v-else :size="28" weight="bold" />
          </button>
        </div>
      </div>
    </div>
    
    <!-- Mobile Menu -->
    <transition name="mobile-menu">
      <div v-if="mobileMenuOpen" class="mobile-menu">
        <nav class="mobile-nav">
          <router-link to="/" @click="closeMobileMenu">{{ $t('nav.home') }}</router-link>
          <router-link to="/projects" @click="closeMobileMenu">{{ $t('nav.projects') }}</router-link>
          <router-link to="/about" @click="closeMobileMenu">{{ $t('nav.about') }}</router-link>
          <router-link to="/blog" @click="closeMobileMenu">{{ $t('nav.blog') }}</router-link>
          <router-link to="/contact" @click="closeMobileMenu">{{ $t('nav.contact') }}</router-link>
          <router-link to="/engineering-calculator" @click="closeMobileMenu">{{ $t('nav.calculator') }}</router-link>
          <div class="mobile-lang">
            <LanguageSwitcher />
          </div>
        </nav>
      </div>
    </transition>
  </div>
</template>

<script setup>
import { ref, onMounted, onUnmounted, computed } from 'vue';
import { useRoute } from 'vue-router';
import { PhArrowRight, PhPhone, PhEnvelope, PhList, PhX } from '@phosphor-icons/vue';
import LanguageSwitcher from './LanguageSwitcher.vue';

// Image imports
import homeImage from '@/assets/images/header4.jpg';
import projectsImage from '@/assets/images/header5.webp';
import aboutImage from '@/assets/images/header6.png';
import blogImage from '@/assets/images/header1.jpg';
import contactImage from '@/assets/images/header3.jpg';
import defaultImage from '@/assets/images/header2.jpg';

const route = useRoute();

const headerImage = computed(() => {
  switch (route.name) {
    case 'home':
      return homeImage;
    case 'projects':
    case 'project-detail':
      return projectsImage;
    case 'about':
      return aboutImage;
    case 'blog':
    case 'blog-detail':
      return blogImage;
    case 'contact':
      return contactImage;
    default:
      return defaultImage;
  }
});

const headerImageStyle = computed(() => ({
  backgroundImage: `url(${headerImage.value})`,
}));

const headerHeight = computed(() => {
  return route.name === 'home' ? '100vh' : '50vh';
});

const isScrolled = ref(false);
const headerRef = ref(null);
const mobileMenuOpen = ref(false);

const checkScroll = () => {
  isScrolled.value = window.scrollY > 50;
};

const toggleMobileMenu = () => {
  mobileMenuOpen.value = !mobileMenuOpen.value;
  document.body.style.overflow = mobileMenuOpen.value ? 'hidden' : '';
};

const closeMobileMenu = () => {
  mobileMenuOpen.value = false;
  document.body.style.overflow = '';
};

onMounted(() => {
  window.addEventListener('scroll', checkScroll);
  checkScroll();
});

onUnmounted(() => {
  window.removeEventListener('scroll', checkScroll);
  document.body.style.overflow = '';
});
</script>

<style scoped>
.header-container {
  position: relative;
  overflow: hidden;
  color: #fff;
  min-height: 400px;
}

.header-background {
  position: absolute;
  top: 0;
  left: 0;
  width: 100%;
  height: 100%;
  background-size: cover;
  background-position: center;
  transition: background-image 0.5s ease-in-out;
  z-index: -1;
}

.header-background::before {
  content: '';
  position: absolute;
  top: 0;
  left: 0;
  width: 100%;
  height: 100%;
  background: linear-gradient(135deg, rgba(34, 76, 152, 0.85) 0%, rgba(70, 130, 180, 0.75) 100%);
}

.header-wrapper {
  position: absolute;
  top: 0;
  left: 0;
  width: 100%;
  z-index: 100;
  transition: all 0.3s ease;
}

.header-wrapper.scrolled {
  position: fixed;
  background-color: rgba(255, 255, 255, 0.98);
  box-shadow: var(--shadow-md);
  backdrop-filter: blur(10px);
}

.topbar {
  background: transparent;
  color: rgba(255, 255, 255, 0.95);
  padding: 0.5rem 0;
  font-size: 0.85rem;
  transition: all 0.3s ease;
}

.header-wrapper.scrolled .topbar {
  padding: 0;
  height: 0;
  overflow: hidden;
  opacity: 0;
}

.topbar-inner {
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 1rem;
}

.phone,
.top-links {
  display: flex;
  align-items: center;
  gap: 0.5rem;
}

.topbar a {
  color: rgba(255, 255, 255, 0.95);
  text-decoration: none;
  transition: color 0.2s ease;
}

.topbar a:hover {
  color: #ffffff;
}

.header-wrapper.scrolled .topbar a {
  color: var(--text);
}

.site-header {
  padding: 1rem 0;
  transition: all 0.3s ease;
}

.header-wrapper.scrolled .site-header {
  padding: 0.75rem 0;
}

.header-inner {
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.brand {
  display: flex;
  align-items: center;
  gap: 1rem;
  text-decoration: none;
  transition: all 0.3s ease;
}

.brand-logo {
  height: 70px;
  width: auto;
  object-fit: contain;
  transition: all 0.3s ease;
}

.header-wrapper.scrolled .brand-logo {
  height: 50px;
}

.brand-text {
  display: flex;
  flex-direction: column;
  gap: 0.1rem;
}

.company-name {
  color: var(--primary);
  font-weight: 700;
  font-size: 1.25rem;
  font-family: var(--font-heading);
  transition: all 0.3s ease;
}

.header-wrapper.scrolled .company-name {
  font-size: 1.1rem;
}

.country {
  color: #dc3545;
  font-weight: 600;
  font-size: 0.85rem;
  letter-spacing: 0.5px;
}

.nav {
  display: flex;
  gap: 0.5rem;
  align-items: center;
}

.nav a {
  color: white;
  text-decoration: none;
  padding: 0.5rem 1rem;
  font-weight: 600;
  font-size: 0.95rem;
  font-family: var(--font-heading);
  position: relative;
  transition: all 0.3s ease;
  border-radius: var(--radius-md);
}

.header-wrapper.scrolled .nav a {
  color: var(--text);
}

.nav a:hover,
.nav a.router-link-active {
  background: var(--primary);
  color: white;
  transform: translateY(-2px);
}

.nav .btn-nav {
  background: rgba(255, 255, 255, 0.15);
  backdrop-filter: blur(10px);
  border: 1px solid rgba(255, 255, 255, 0.3);
}

.header-wrapper.scrolled .nav .btn-nav {
  background: var(--primary);
  color: white;
  border: none;
}

.mobile-menu-btn {
  display: none;
  background: none;
  border: none;
  color: white;
  cursor: pointer;
  padding: 0.5rem;
  transition: all 0.3s ease;
}

.header-wrapper.scrolled .mobile-menu-btn {
  color: var(--text);
}

.mobile-menu {
  position: fixed;
  top: 0;
  left: 0;
  width: 100%;
  height: 100vh;
  background: rgba(0, 0, 0, 0.95);
  backdrop-filter: blur(10px);
  z-index: 9999;
  padding-top: 80px;
  overflow-y: auto;
}

.mobile-nav {
  display: flex;
  flex-direction: column;
  gap: 0.5rem;
  padding: 2rem;
}

.mobile-nav a {
  color: white;
  text-decoration: none;
  padding: 1rem 1.5rem;
  font-weight: 600;
  font-size: 1.1rem;
  font-family: var(--font-heading);
  border-radius: var(--radius-md);
  transition: all 0.3s ease;
  text-align: center;
  background: rgba(255, 255, 255, 0.05);
}

.mobile-nav a:hover,
.mobile-nav a.router-link-active {
  background: var(--primary);
  color: white;
  transform: translateX(10px);
}

.mobile-lang {
  margin-top: 2rem;
  display: flex;
  justify-content: center;
}

.mobile-menu-enter-active,
.mobile-menu-leave-active {
  transition: all 0.3s ease;
}

.mobile-menu-enter-from,
.mobile-menu-leave-to {
  opacity: 0;
  transform: translateY(-20px);
}

.hero-content {
  position: absolute;
  top: 50%;
  left: 50%;
  transform: translate(-50%, -50%);
  text-align: center;
  width: 100%;
  max-width: 900px;
  padding: 0 1.5rem;
  z-index: 10;
}

.hero-content h1 {
  font-size: 3.5rem;
  font-weight: 800;
  margin-bottom: 1.5rem;
  font-family: var(--font-heading);
  line-height: 1.2;
  text-shadow: 2px 4px 8px rgba(0, 0, 0, 0.3);
}

.hero-content .lead {
  font-size: 1.35rem;
  margin-bottom: 2.5rem;
  line-height: 1.6;
  font-weight: 400;
  text-shadow: 1px 2px 4px rgba(0, 0, 0, 0.3);
  max-width: 700px;
  margin-left: auto;
  margin-right: auto;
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

.btn-primary {
  background: white;
  color: var(--primary);
}

.btn-primary:hover {
  background: var(--page-bg);
  transform: translateY(-3px);
  box-shadow: var(--shadow-xl);
}

@media (max-width: 1200px) {
  .nav a {
    font-size: 0.85rem;
    padding: 0.4rem 0.75rem;
  }
}

@media (max-width: 1024px) {
  .nav a {
    font-size: 0.8rem;
    padding: 0.35rem 0.65rem;
  }
}

@media (max-width: 900px) {
  .nav {
    display: none;
  }
  
  .mobile-menu-btn {
    display: block;
  }
}

@media (max-width: 768px) {
  .header-container {
    min-height: 300px;
  }
  
  .hero-content h1 {
    font-size: 2rem;
  }
  
  .hero-content .lead {
    font-size: 1rem;
  }
  
  .topbar-inner {
    flex-direction: column;
    gap: 0.5rem;
  }
  
  .topbar {
    font-size: 0.75rem;
  }
  
  .brand-logo {
    height: 50px;
  }
  
  .company-name {
    font-size: 1rem;
  }
  
  .country {
    font-size: 0.75rem;
  }
}

@media (max-width: 480px) {
  .hero-content h1 {
    font-size: 1.75rem;
  }
  
  .hero-content .lead {
    font-size: 0.95rem;
  }
  
  .btn {
    padding: 0.85rem 1.5rem;
    font-size: 0.95rem;
  }
}
</style>
