// Usage: node tests/browser_check.mjs <base-url>. Prints JSON results.
import { createRequire } from 'module';
const require = createRequire(import.meta.url);
const { chromium } = require('playwright');

const base = process.argv[2];
const browser = await chromium.launch();
const out = { errors: [] };

async function visit(path) {
  const p = await browser.newPage();
  // Only count errors from this site; the homepage's TradingView embed logs its own.
  p.on('console', m => { const src = (m.location() || {}).url || ''; if (m.type() === 'error' && (!src || src.startsWith(base))) out.errors.push(path + ': ' + m.text() + ' @ ' + src); });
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
for (const path of ['/awintrades/', '/awintrades/about/', '/awintrades/how-i-trade/']) await visit(path);
await browser.close();
console.log(JSON.stringify(out));
