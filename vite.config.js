import { defineConfig } from 'vite';
import react from '@vitejs/plugin-react';

// https://vitejs.dev/config/
export default defineConfig({
  // Use a relative base path to avoid absolute file path issues
  base: './', 
  plugins: [react()],
  server: {
    open: true,
    port: 3000, 
    // Fix for 'URI malformed' on Windows/OneDrive paths
    fs: {
      allow: ['..'],
      cachedChecks: false
    },
    // Force WebSocket connection mode 
    hmr: {
      protocol: 'ws',
      host: 'localhost',
    }
  }
});