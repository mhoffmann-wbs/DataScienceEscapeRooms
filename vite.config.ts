/// <reference types="vitest/config" />
import { createReadStream, existsSync, readdirSync } from 'node:fs';
import { copyFile, cp, mkdir } from 'node:fs/promises';
import { createRequire } from 'node:module';
import { dirname, join, resolve } from 'node:path';
import { defineConfig, type Plugin } from 'vite';
import react from '@vitejs/plugin-react';

const BASE = '/DataScienceEscapeRooms/';

// Serves Pyodide's runtime files from our own site instead of a CDN: in dev from
// node_modules, in builds copied to dist/pyodide/. The python worker loads them from there.
// Package wheels (`npm run fetch-packages`) come from vendor/pyodide/ the same way.
function pyodideFiles(): Plugin {
  const dir = dirname(createRequire(import.meta.url).resolve('pyodide/package.json'));
  const files = ['pyodide.asm.mjs', 'pyodide.asm.wasm', 'python_stdlib.zip', 'pyodide-lock.json'];
  const vendorDir = resolve('vendor/pyodide');
  const wheels = () => (existsSync(vendorDir) ? readdirSync(vendorDir).filter((f) => f.endsWith('.whl')) : []);
  let outDir = 'dist';
  return {
    name: 'pyodide-files',
    configResolved(config) {
      outDir = resolve(config.root, config.build.outDir);
    },
    configureServer(server) {
      server.middlewares.use(`${BASE}pyodide/`, (req, res, next) => {
        const file = req.url?.split('?')[0]?.replace(/^\//, '');
        if (!file) return next();
        if (file.endsWith('.whl') && wheels().includes(file)) return void createReadStream(join(vendorDir, file)).pipe(res);
        if (!files.includes(file)) return next();
        if (file.endsWith('.wasm')) res.setHeader('Content-Type', 'application/wasm');
        if (file.endsWith('.mjs')) res.setHeader('Content-Type', 'text/javascript');
        createReadStream(join(dir, file)).pipe(res);
      });
    },
    async writeBundle() {
      await mkdir(join(outDir, 'pyodide'), { recursive: true });
      await Promise.all(files.map((f) => copyFile(join(dir, f), join(outDir, 'pyodide', f))));
      const vendored = wheels();
      if (!vendored.length) this.warn('No Pyodide package wheels in vendor/pyodide/; rooms that declare packages will not load. Run `npm run fetch-packages`.');
      await Promise.all(vendored.map((f) => copyFile(join(vendorDir, f), join(outDir, 'pyodide', f))));
    },
  };
}

// Serves the Linux guest for shell puzzles (`npm run vm:build` and `npm run vm:state` write it to
// vendor/vm/): in dev from there, in builds copied to dist/vm/. Its rootfs/ files are fetched one by
// one, only when the guest reads them.
function vmFiles(): Plugin {
  const vmDir = resolve('vendor/vm');
  let outDir = 'dist';
  return {
    name: 'vm-files',
    configResolved(config) {
      outDir = resolve(config.root, config.build.outDir);
    },
    configureServer(server) {
      server.middlewares.use(`${BASE}vm/`, (req, res, next) => {
        const file = req.url?.split('?')[0]?.replace(/^\//, '');
        if (!file || !/^(rootfs\/)?[\w.-]+$/.test(file) || !existsSync(join(vmDir, file))) return next();
        if (file.endsWith('.wasm')) res.setHeader('Content-Type', 'application/wasm');
        createReadStream(join(vmDir, file)).pipe(res);
      });
    },
    async writeBundle() {
      if (!existsSync(join(vmDir, 'state.bin.zst'))) {
        this.warn('No Linux guest in vendor/vm/; shell puzzles will not start. Run `npm run vm:build` and `npm run vm:state`.');
        return;
      }
      await cp(vmDir, join(outDir, 'vm'), { recursive: true });
    },
  };
}

export default defineConfig({
  base: BASE,
  plugins: [react(), pyodideFiles(), vmFiles()],
  worker: { format: 'es' },
  // Pyodide must not be pre-bundled: it locates its own files at runtime.
  optimizeDeps: { exclude: ['pyodide'] },
  // Phaser alone is ~1.6 MB minified; that's expected, not a regression.
  build: { chunkSizeWarningLimit: 2000 },
  test: {
    environment: 'jsdom',
    include: ['src/**/*.test.{ts,tsx}'],
  },
});
