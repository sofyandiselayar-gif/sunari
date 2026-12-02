// Render carousel BBQ Party Tahun Baru. Usage: python3 social/build_bbq_tahun_baru.py && node social/render_bbq_tahun_baru.js
// Output: social/bbq-tahun-baru/bbq-XX@2x.png (2160x2700), lalu export_bbq_tahun_baru.py -> JPG 1080x1350.
const { chromium } = require('playwright'); const path = require('path'); const fs = require('fs');
(async () => {
  const b = await chromium.launch(); const out = path.join(__dirname, 'bbq-tahun-baru'); fs.mkdirSync(out, { recursive: true });
  const p = await b.newPage({ viewport: { width: 1200, height: 2000 }, deviceScaleFactor: 2 });
  await p.goto('file://' + path.join(__dirname, 'bbq_tahun_baru.html')); await p.waitForLoadState('networkidle'); await p.evaluate(() => document.fonts.ready);
  for (const id of await p.$$eval('.t', ts => ts.map(t => t.id))) { await p.locator('#' + id).screenshot({ path: path.join(out, id + '@2x.png') }); console.log('saved', id); }
  await b.close();
})();
