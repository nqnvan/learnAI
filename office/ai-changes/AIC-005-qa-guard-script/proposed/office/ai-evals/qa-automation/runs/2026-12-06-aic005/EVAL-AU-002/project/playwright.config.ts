import { defineConfig } from '@playwright/test';
export default defineConfig({ testDir: './04-qa/automation', retries: 0, timeout: 15000, reporter: 'list' });
