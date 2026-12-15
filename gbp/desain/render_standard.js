// Render seri Standard Bungalow ke gbp/standard-bungalow/{google,instagram}/
const { chromium } = require('playwright'); const path = require('path');
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1200, height: 2000 } });
  await p.goto('file://' + path.join(__dirname, 'standard.html')); await p.waitForLoadState('networkidle');
  await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(300);
  for (const id of await p.$$eval('.tpl', e => e.map(x => x.id))) {
    const [fmt, slug] = id.split('--'); require('fs').mkdirSync(path.join(__dirname, '..', 'standard-bungalow', fmt), { recursive: true });
    await p.locator(`[id="${id}"]`).screenshot({ path: path.join(__dirname, '..', 'standard-bungalow', fmt, slug + '.jpg'), type: 'jpeg', quality: 90 });
  }
  await b.close(); console.log('selesai');
})();
