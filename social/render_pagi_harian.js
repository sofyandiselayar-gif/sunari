// Render story "Selamat Pagi" (2x) lalu ekspor HD 1080x1920. Usage: python3 social/build_pagi_harian.py && node social/render_pagi_harian.js
const { chromium } = require('playwright'); const path = require('path'); const fs = require('fs'); const { execFileSync } = require('child_process');
(async () => {
  const b = await chromium.launch(); const out = path.join(__dirname, 'pagi-harian'); const raw = path.join(out, '_2x'); fs.mkdirSync(raw, { recursive: true });
  const p = await b.newPage({ viewport: { width: 1200, height: 2000 }, deviceScaleFactor: 2 });
  await p.goto('file://' + path.join(__dirname, 'pagi_harian.html')); await p.waitForLoadState('networkidle'); await p.evaluate(() => document.fonts.ready);
  for (const id of await p.$$eval('.s', ts => ts.map(t => t.id))) { await p.locator('#' + id).screenshot({ path: path.join(raw, id + '.png') }); console.log('saved', id); }
  await b.close();
  execFileSync('python3', [path.join(__dirname, 'export_hd.py'), raw, out, '1080', '1920'], { stdio: 'inherit' });
})();
