import { defineConfig } from 'astro/config';
import { createHash } from 'node:crypto';
import { readFileSync } from 'node:fs';

const catalogVersion = createHash('sha256').update(readFileSync(new URL('./public/data/catalog.json', import.meta.url))).digest('hex').slice(0, 12);
export default defineConfig({
  site: 'https://foocker.github.io',
  base: process.env.SITE_BASE || '/openaimath',
  trailingSlash: 'always',
  output: 'static',
  server: { host: '127.0.0.1', port: 5178 },
  vite: { define: { __CATALOG_VERSION__: JSON.stringify(catalogVersion) } },
});
