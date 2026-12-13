import { defineConfig } from '@playwright/test';

const url = 'http://localhost:5173';

export default defineConfig({
  testDir: 'tests/e2e',
  use: { baseURL: url },
  projects: [
    { name: 'mobile', use: { viewport: { width: 360, height: 640 } } },
    { name: 'ordinateur', use: { viewport: { width: 1024, height: 640 } } },
  ],
  webServer: {
    command: 'npm run dev -- --port 5173 --strictPort',
    url,
    reuseExistingServer: !process.env.CI,
  },
});
