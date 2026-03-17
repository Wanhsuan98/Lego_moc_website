import { defineConfig } from 'vite'
import vue from '@vitejs/plugin-vue' // Vue 2 請用 vite-plugin-vue2
import path from 'path'

export default defineConfig({
  plugins: [vue()],
  resolve: {
    alias: {
      '@': path.resolve(__dirname, './src'),
    },
  },
})