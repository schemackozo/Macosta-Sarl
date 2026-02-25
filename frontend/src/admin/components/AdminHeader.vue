<template>
  <header class="admin-header">
    <div class="header-left">
      <button class="menu-toggle" @click="$emit('toggle-sidebar')">
        <svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
          <line x1="3" y1="12" x2="21" y2="12"></line>
          <line x1="3" y1="6" x2="21" y2="6"></line>
          <line x1="3" y1="18" x2="21" y2="18"></line>
        </svg>
      </button>
      <router-link to="/admin" class="admin-logo">
        <span class="logo-text">MACOSTA SARL</span>
        <span class="logo-sub">Admin</span>
      </router-link>
    </div>
    <div class="header-right">
      <LanguageSwitcher />
      <a href="/" class="view-site-link" target="_blank">
        <svg xmlns="http://www.w3.org/2000/svg" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
          <path d="M18 13v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h6"></path>
          <polyline points="15 3 21 3 21 9"></polyline>
          <line x1="10" y1="14" x2="21" y2="3"></line>
        </svg>
        View Site
      </a>
      <div class="user-menu">
        <router-link to="/admin/profile" class="user-btn">
          <span class="user-avatar">{{ userInitial }}</span>
          <span class="user-name">{{ userName }}</span>
        </router-link>
      </div>
    </div>
  </header>
</template>

<script>
import { computed, ref, onMounted } from 'vue'
import LanguageSwitcher from './LanguageSwitcher.vue'

export default {
  name: 'AdminHeader',
  components: { LanguageSwitcher },
  emits: ['toggle-sidebar'],
  setup() {
    const userName = ref('Admin')
    const userInitial = computed(() => userName.value.charAt(0).toUpperCase())

    onMounted(() => {
      // Try to get user from localStorage
      const storedUser = localStorage.getItem('admin_user')
      if (storedUser) {
        try {
          const user = JSON.parse(storedUser)
          userName.value = user.username || 'Admin'
        } catch (e) {
          console.error('Failed to parse user from localStorage')
        }
      }
    })

    return {
      userName,
      userInitial
    }
  }
}
</script>

<style scoped>
.admin-header {
  position: fixed;
  top: 0;
  left: 0;
  right: 0;
  height: 70px;
  background: white;
  border-bottom: 1px solid var(--gray-200);
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 0 var(--space-xl);
  z-index: 100;
  box-shadow: var(--shadow-sm);
}

.header-left {
  display: flex;
  align-items: center;
  gap: var(--space-md);
}

.menu-toggle {
  background: none;
  border: none;
  cursor: pointer;
  padding: var(--space-sm);
  border-radius: var(--radius-md);
  color: var(--text);
  transition: all var(--transition-fast);
}

.menu-toggle:hover {
  background: var(--gray-100);
  color: var(--primary);
}

.admin-logo {
  display: flex;
  align-items: center;
  gap: var(--space-sm);
  text-decoration: none;
}

.logo-text {
  font-family: var(--font-heading);
  font-weight: 700;
  font-size: var(--text-xl);
  color: var(--primary);
  letter-spacing: 1px;
}

.logo-sub {
  font-size: var(--text-sm);
  color: var(--secondary);
  background: var(--gray-100);
  padding: 2px 8px;
  border-radius: var(--radius-sm);
  font-weight: 600;
}

.header-right {
  display: flex;
  align-items: center;
  gap: var(--space-lg);
}

.view-site-link {
  display: flex;
  align-items: center;
  gap: var(--space-sm);
  padding: var(--space-sm) var(--space-md);
  background: var(--gray-100);
  color: var(--text);
  text-decoration: none;
  border-radius: var(--radius-md);
  font-weight: 500;
  font-size: var(--text-sm);
  transition: all var(--transition-fast);
}

.view-site-link:hover {
  background: var(--primary);
  color: white;
}

.user-menu {
  position: relative;
}

.user-btn {
  display: flex;
  align-items: center;
  gap: var(--space-sm);
  background: none;
  border: none;
  cursor: pointer;
  padding: var(--space-sm);
  border-radius: var(--radius-md);
  transition: all var(--transition-fast);
  text-decoration: none;
  color: var(--text);
}

.user-btn:hover {
  background: var(--gray-100);
}

.user-avatar {
  width: 36px;
  height: 36px;
  border-radius: 50%;
  background: linear-gradient(135deg, var(--primary), var(--secondary));
  color: white;
  display: flex;
  align-items: center;
  justify-content: center;
  font-weight: 600;
  font-size: var(--text-sm);
}

.user-name {
  font-weight: 500;
  color: var(--text);
  font-size: var(--text-sm);
}

@media (max-width: 768px) {
  .user-name {
    display: none;
  }
  
  .view-site-link span {
    display: none;
  }
}
</style>
