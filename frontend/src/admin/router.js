import { createRouter, createWebHistory } from 'vue-router'
import Dashboard from './views/Dashboard.vue'
import Projects from './views/Projects.vue'
import ProjectForm from './views/ProjectForm.vue'
import BlogPosts from './views/BlogPosts.vue'
import BlogPostForm from './views/BlogPostForm.vue'
import Categories from './views/Categories.vue'
import CategoryForm from './views/CategoryForm.vue'
import Users from './views/Users.vue'
import UserForm from './views/UserForm.vue'
import Profile from './views/Profile.vue'
import Login from './views/Login.vue'

// Authentication guard
const requiresAuth = (to, from, next) => {
  const token = localStorage.getItem('admin_token')
  if (token) {
    next()
  } else {
    next('/admin/login')
  }
}

// Redirect to dashboard if already authenticated
const redirectIfAuthenticated = (to, from, next) => {
  const token = localStorage.getItem('admin_token')
  if (token) {
    next('/admin')
  } else {
    next()
  }
}

const routes = [
  {
    path: '/admin/login',
    name: 'Login',
    component: Login,
    beforeEnter: redirectIfAuthenticated
  },
  {
    path: '/admin',
    name: 'Dashboard',
    component: Dashboard,
    beforeEnter: requiresAuth
  },
  {
    path: '/admin/projects',
    name: 'Projects',
    component: Projects,
    beforeEnter: requiresAuth
  },
  {
    path: '/admin/projects/new',
    name: 'NewProject',
    component: ProjectForm,
    beforeEnter: requiresAuth
  },
  {
    path: '/admin/projects/:slug/edit',
    name: 'EditProject',
    component: ProjectForm,
    beforeEnter: requiresAuth
  },
  {
    path: '/admin/blog',
    name: 'BlogPosts',
    component: BlogPosts,
    beforeEnter: requiresAuth
  },
  {
    path: '/admin/blog/new',
    name: 'NewBlogPost',
    component: BlogPostForm,
    beforeEnter: requiresAuth
  },
  {
    path: '/admin/blog/:slug/edit',
    name: 'EditBlogPost',
    component: BlogPostForm,
    beforeEnter: requiresAuth
  },
  {
    path: '/admin/categories',
    name: 'Categories',
    component: Categories,
    beforeEnter: requiresAuth
  },
  {
    path: '/admin/categories/new',
    name: 'NewCategory',
    component: CategoryForm,
    beforeEnter: requiresAuth
  },
  {
    path: '/admin/categories/:slug/edit',
    name: 'EditCategory',
    component: CategoryForm,
    beforeEnter: requiresAuth
  },
  {
    path: '/admin/users',
    name: 'Users',
    component: Users,
    beforeEnter: requiresAuth
  },
  {
    path: '/admin/users/new',
    name: 'NewUser',
    component: UserForm,
    beforeEnter: requiresAuth
  },
  {
    path: '/admin/users/:id/edit',
    name: 'EditUser',
    component: UserForm,
    beforeEnter: requiresAuth
  },
  {
    path: '/admin/profile',
    name: 'Profile',
    component: Profile,
    beforeEnter: requiresAuth
  },
  // Catch-all route - redirect any unmatched /admin/* to dashboard
  {
    path: '/admin/:pathMatch(.*)*',
    redirect: '/admin'
  }
]

const router = createRouter({
  history: createWebHistory(),
  routes
})

export default router
