<template>
  <div class="admin-app" :class="{ 'sidebar-collapsed': sidebarCollapsed }">
    <AdminHeader v-if="!isLoginPage" @toggle-sidebar="toggleSidebar" />
    <div class="admin-container" v-if="!isLoginPage">
      <AdminSidebar :collapsed="sidebarCollapsed" />
      <main class="admin-content">
        <router-view />
      </main>
    </div>
    <div v-else class="login-only-view">
      <router-view />
    </div>
  </div>
</template>

<script>
import { computed } from 'vue'
import { useRoute } from 'vue-router'
import AdminHeader from './components/AdminHeader.vue'
import AdminSidebar from './components/AdminSidebar.vue'

export default {
  name: 'AdminApp',
  components: { AdminHeader, AdminSidebar },
  setup() {
    const route = useRoute()
    const isLoginPage = computed(() => route.path === '/admin/login')
    
    return {
      isLoginPage
    }
  },
  data() {
    return {
      sidebarCollapsed: false
    }
  },
  methods: {
    toggleSidebar() {
      this.sidebarCollapsed = !this.sidebarCollapsed;
    }
  }
}
</script>

<style scoped>
.admin-app {
  display: flex;
  flex-direction: column;
  min-height: 100vh;
  background: var(--page-bg);
}

.admin-container {
  display: flex;
  flex: 1;
  margin-top: 70px;
}

.admin-content {
  flex: 1;
  margin-left: 260px;
  padding: var(--space-xl);
  transition: margin-left var(--transition-base);
  min-height: calc(100vh - 70px);
}

.admin-app.sidebar-collapsed .admin-content {
  margin-left: 70px;
}

.login-only-view {
  flex: 1;
  display: flex;
  flex-direction: column;
}

@media (max-width: 1024px) {
  .admin-content {
    margin-left: 70px;
  }
  
  .admin-app.sidebar-collapsed .admin-content {
    margin-left: 70px;
  }
}

@media (max-width: 768px) {
  .admin-content {
    margin-left: 0;
    padding: var(--space-md);
  }
  
  .admin-sidebar {
    transform: translateX(-100%);
    transition: transform var(--transition-base);
    width: 260px;
  }
  
  .admin-sidebar:not(.collapsed) {
    transform: translateX(0);
  }
}
</style>
