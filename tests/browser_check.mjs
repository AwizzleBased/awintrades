// Usage: node tests/browser_check.mjs <base-url>. Prints JSON results.
import { createRequire } from 'module';
const require = createRequire(import.meta.url);
const { chromium, devices } = require('playwright');

const base = process.argv[2];
const shotsAt = process.argv.indexOf('--shots');
const shots = shotsAt > 0 ? process.argv[shotsAt + 1] : null;
const browser = await chromium.launch();
const out = { errors: [] };

async function visit(path) {
  const p = await browser.newPage();
  // Only count errors from this site, not from fonts or other hosts.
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
for (const path of ['/awintrades/', '/awintrades/about/', '/awintrades/how-i-trade/', '/awintrades/learn/', '/awintrades/community/']) await visit(path);
// Phone layout must not scroll sideways; optionally save screenshots.
const DAY = '/awintrades/journal/2026/12/17/breakout-above-resistance-high-2-held-to-target/';
out.overflow = {};
// Desktop: scrolled down to the Review, the chart is still on screen, left of the text.
{
  const dk = await browser.newPage({ viewport: { width: 1440, height: 900 } });
  await dk.goto(base + DAY); await dk.waitForLoadState('load');
  out.reading = await dk.evaluate(() => {
    const h = [...document.querySelectorAll('.jr-text h2')].pop();
    h.scrollIntoView({ block: 'center' });
    const c = document.querySelector('.jr-chart img').getBoundingClientRect(), t = h.getBoundingClientRect();
    return { chartOnScreen: c.top >= 0 && c.bottom <= innerHeight, chartLeftOfText: c.right <= t.left, chartWidth: Math.round(c.width) };
  });
  await dk.close();
}
// How I Trade: clicking a chart opens the viewer, the arrow steps to the next one.
{
  const pg = await browser.newPage({ viewport: { width: 1280, height: 900 } });
  await pg.goto(base + '/awintrades/how-i-trade/'); await pg.waitForLoadState('load');
  await pg.click('#fl2 .shots a');
  const first = await pg.$eval('#zoomImg', i => i.getAttribute('src'));
  await pg.click('#zoomNext');
  out.zoom = { open: await pg.$eval('#zoom', d => d.open), first, next: await pg.$eval('#zoomImg', i => i.getAttribute('src')) };
  await pg.close();
}
// Wide screens: the homepage uses the wide column, reading pages keep their measure.
{
  const w = await browser.newPage({ viewport: { width: 1920, height: 1080 } });
  out.wide = {};
  for (const [name, path] of [['home', '/awintrades/'], ['about', '/awintrades/about/']]) {
    await w.goto(base + path); await w.waitForLoadState('load');
    out.wide[name] = await w.evaluate(() => Math.round(document.querySelector('.jr-main').getBoundingClientRect().width));
  }
  await w.close();
}
const PAGES = [['day', DAY], ['month', '/awintrades/journal/'], ['home', '/awintrades/'], ['how', '/awintrades/how-i-trade/'],
  ['about', '/awintrades/about/'], ['learn', '/awintrades/learn/'], ['community', '/awintrades/community/']];
for (const [name, path] of PAGES) {
  const ph = await browser.newPage({ ...devices['iPhone 13'] });
  await ph.goto(base + path); await ph.waitForLoadState('load');
  out.overflow[name] = await ph.evaluate(() => document.documentElement.scrollWidth > innerWidth);
  if (shots) {
    await ph.screenshot({ path: `${shots}/${name}-phone.png`, fullPage: true });
    const dk = await browser.newPage({ viewport: { width: 1280, height: 900 } });
    await dk.goto(base + path); await dk.waitForLoadState('load'); await dk.waitForTimeout(300);
    await dk.screenshot({ path: `${shots}/${name}-desktop.png`, fullPage: true });
    await dk.close();
  }
  await ph.close();
}
await browser.close();
console.log(JSON.stringify(out));
