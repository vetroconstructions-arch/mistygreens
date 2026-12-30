import { defineConfig } from 'astro/config';
import react from '@astrojs/react';

// https://astro.build/config
export default defineConfig({
  site: 'https://www.paranjapetownship.com',
  output: 'static',
  integrations: [react()],
  build: {
    format: 'directory'
  }
});
