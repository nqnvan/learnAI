import { defineConfig } from '@playwright/test';
export default defineConfig({
  testDir: './04-qa/automation',
  retries: 0,
  forbidOnly: true,
  reporter: [['list']],
  outputDir: './test-results',
  use: { trace: 'on' },
});
