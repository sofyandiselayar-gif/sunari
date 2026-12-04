// Render carousel "Senja Berdua" 2x -> social/senja-berdua/_2x/*.png, lalu export_senja_berdua.py membuat JPG HD 1080x1350.
// Usage: python3 social/build_senja_berdua.py && node social/render_senja_berdua.js && python3 social/export_senja_berdua.py
const { chromium } = require('playwright'); const path = require('path'); const fs = require('fs');
(async () => {
  const b = await chromium.launch(); const out = path.join(__dirname, 'senja-berdua', '_2x'); fs.mkdirSync(out, { recursive: true });
  const p = await b.newPage({ viewport: { width: 1200, height: 2000 }, deviceScaleFactor: 2 });
  await p.goto('file://' + path.join(__dirname, 'senja_berdua.html')); await p.waitForLoadState('networkidle'); await p.evaluate(() => document.fonts.ready);
  console.log('fonts', await p.evaluate(() => [...document.fonts].filter(f => f.status === 'loaded').map(f => f.family + f.style).join(',')));
  for (const id of await p.$$eval('.t', ts => ts.map(t => t.id))) { await p.locator('#' + id).screenshot({ path: path.join(out, id + '.png') }); console.log('saved', id); }
  await b.close();
})();
