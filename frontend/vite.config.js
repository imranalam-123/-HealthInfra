import { defineConfig } from 'vite';
import react from '@vitejs/plugin-react';

// GitHub Pages hosts this repository under /-HealthInfra/; Render serves at the domain root.
const base = process.env.GITHUB_PAGES === 'true' ? '/-HealthInfra/' : '/';

export default defineConfig({
  plugins: [react()],
  base,
});
