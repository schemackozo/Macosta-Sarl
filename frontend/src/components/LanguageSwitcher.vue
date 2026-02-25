<template>
  <div class="language-switcher">
    <button 
      class="lang-btn" 
      @click="toggleDropdown"
      :aria-label="$t('common.selectLanguage')"
    >
      <PhGlobe :size="20" weight="duotone" />
      <span class="current-lang">{{ currentLangLabel }}</span>
      <PhCaretDown :size="14" weight="bold" :class="{ 'rotated': isOpen }" />
    </button>
    
    <Transition name="fade">
      <div v-if="isOpen" class="lang-dropdown">
        <button 
          v-for="lang in languages" 
          :key="lang.code"
          class="lang-option"
          :class="{ active: locale === lang.code }"
          @click="changeLanguage(lang.code)"
        >
          <span class="lang-flag">{{ lang.flag }}</span>
          <span class="lang-name">{{ lang.name }}</span>
        </button>
      </div>
    </Transition>
  </div>
</template>

<script setup>
import { ref, computed } from 'vue';
import { useI18n } from 'vue-i18n';
import { PhGlobe, PhCaretDown } from '@phosphor-icons/vue';

const { locale } = useI18n();
const isOpen = ref(false);

const languages = [
  { code: 'en', name: 'English', flag: '🇬🇧' },
  { code: 'fr', name: 'Français', flag: '🇫🇷' }
];

const currentLangLabel = computed(() => {
  const lang = languages.find(l => l.code === locale.value);
  return lang ? lang.name : 'English';
});

const toggleDropdown = () => {
  isOpen.value = !isOpen.value;
};

const changeLanguage = (code) => {
  locale.value = code;
  localStorage.setItem('language', code);
  isOpen.value = false;
};

// Close dropdown when clicking outside
const handleClickOutside = (e) => {
  if (!e.target.closest('.language-switcher')) {
    isOpen.value = false;
  }
};

// Add listener when component mounts
if (typeof window !== 'undefined') {
  window.addEventListener('click', handleClickOutside);
}
</script>

<style scoped>
.language-switcher {
  position: relative;
  display: inline-block;
}

.lang-btn {
  display: flex;
  align-items: center;
  gap: 0.5rem;
  padding: 0.5rem 0.75rem;
  background: rgba(255, 255, 255, 0.1);
  border: 1px solid rgba(255, 255, 255, 0.2);
  border-radius: var(--radius-md);
  color: white;
  cursor: pointer;
  font-size: 0.875rem;
  transition: all 0.2s ease;
}

.header-wrapper.scrolled .lang-btn {
  background: var(--gray-100);
  border-color: var(--gray-200);
  color: var(--text);
}

.lang-btn:hover {
  background: rgba(255, 255, 255, 0.2);
}

.header-wrapper.scrolled .lang-btn:hover {
  background: var(--gray-200);
}

.current-lang {
  font-weight: 500;
}

.lang-btn svg:last-child {
  transition: transform 0.2s ease;
}

.lang-btn svg:last-child.rotated {
  transform: rotate(180deg);
}

.lang-dropdown {
  position: absolute;
  top: 100%;
  right: 0;
  margin-top: 0.5rem;
  background: white;
  border-radius: var(--radius-lg);
  box-shadow: var(--shadow-xl);
  overflow: hidden;
  z-index: 100;
  min-width: 150px;
}

.lang-option {
  display: flex;
  align-items: center;
  gap: 0.75rem;
  width: 100%;
  padding: 0.75rem 1rem;
  background: none;
  border: none;
  color: var(--text);
  cursor: pointer;
  font-size: 0.9rem;
  transition: background 0.2s ease;
  text-align: left;
}

.lang-option:hover {
  background: var(--gray-100);
}

.lang-option.active {
  background: var(--primary-lighter);
  color: var(--primary);
  font-weight: 600;
}

.lang-flag {
  font-size: 1.25rem;
}

.lang-name {
  font-weight: 500;
}

/* Transition */
.fade-enter-active,
.fade-leave-active {
  transition: opacity 0.2s ease, transform 0.2s ease;
}

.fade-enter-from,
.fade-leave-to {
  opacity: 0;
  transform: translateY(-10px);
}
</style>
