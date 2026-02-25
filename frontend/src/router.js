import { createRouter, createWebHistory } from 'vue-router'
import Home from './views/Home.vue'
import About from './views/About.vue'
import Contact from './views/Contact.vue'
import Blog from './views/Blog.vue'
import BlogDetail from './views/BlogDetail.vue'
import Projects from './views/Projects.vue'
import ProjectDetail from './views/ProjectDetail.vue'
import EngineeringCalculator from './components/EngineeringCalculator.vue'


const router = createRouter({
  history: createWebHistory(),
  routes: [
    {
      path: '/',
      name: 'home',
      component: Home
    },
    {
      path: '/about',
      name: 'about',
      component: About
    },
    {
      path: '/projects',
      name: 'projects',
      component: Projects
    },
    {
      path: '/projects/:slug',
      name: 'project-detail',
      component: ProjectDetail
    },
    {
      path: '/contact',
      name: 'contact',
      component: Contact
    },
    {
      path: '/blog',
      name: 'blog',
      component: Blog
    },
    {
      path: '/blog/:slug',
      name: 'blog-detail',
      component: BlogDetail
    },

    {
      path: '/engineering-calculator',
      name: 'engineering-calculator',
      component: EngineeringCalculator
    }
  ]
})

export default router