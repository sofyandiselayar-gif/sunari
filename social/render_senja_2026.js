// Render kolase Senja 2026 ke JPG (2x). Jalankan build_senja_2026.py dulu.
const { chromium } = require('playwright'); const path = require('path');
(async () => {
  const b = await chromium.launch(); const out = path.join(__dirname, 'senja-2026');
  const p = await b.newPage({ viewport: { width: 1200, height: 2000 }, deviceScaleFactor: 2 });
  await p.goto('file://' + path.join(__dirname, 'senja_2026.html')); await p.evaluate(() => document.fonts.ready);
  for (const id of await p.$$eval('.s', ts => ts.map(t => t.id))) await p.locator('#' + id).screenshot({ path: path.join(out, id + '.jpg'), type: 'jpeg', quality: 88 });
  await b.close();
})();
