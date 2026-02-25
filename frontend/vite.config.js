import { defineConfig } from 'vite'
import vue from '@vitejs/plugin-vue'
import { fileURLToPath, URL } from 'node:url'

// Custom plugin to serve admin.html for /admin/* routes
export default defineConfig({
  plugins: [
    vue(),
    {
      name: 'admin-html-fallback',
      configureServer(server) {
        server.middlewares.use((req, res, next) => {
          const url = req.url || ''
          // Serve admin.html for /admin/* routes (but not for actual files or .html)
          if (url.startsWith('/admin') && !url.includes('.') && !url.endsWith('.html')) {
            req.url = '/admin.html'
          }
          next()
        })
      }
    }
  ],
  resolve: {
    alias: {
      '@': fileURLToPath(new URL('./src', import.meta.url))
    }
  },
  server: {
    port: 3000,
    open: false
  }
})
