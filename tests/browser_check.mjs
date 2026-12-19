// Usage: node tests/browser_check.mjs <base-url>. Prints JSON results.
import { createRequire } from 'module';
const require = createRequire(import.meta.url);
const { chromium } = require('playwright');

const base = process.argv[2];
const browser = await chromium.launch();
const out = { errors: [] };

async function visit(path) {
  const p = await browser.newPage();
  p.on('console', m => { if (m.type() === 'error') out.errors.push(path + ': ' + m.text()); });
  p.on('pageerror', e => out.errors.push(path + ': ' + e.message));
  await p.goto(base + path);
  await p.waitForLoadState('load');
  await p.waitForTimeout(300);
  const res = {
    url: new URL(p.url()).pathname,
    visible: await p.$$eval('section.jr-month', s => s.filter(x => !x.hidden).map(x => x.id)),
  };
  await p.close();
  return res;
}

out.forward = await visit('/awintrades/journal/#2026-12-17');
out.gap = await visit('/awintrades/journal/#2026-11-26');
out.plain = await visit('/awintrades/journal/');
out.month = await visit('/awintrades/journal/#2026-11');
await browser.close();
console.log(JSON.stringify(out));
