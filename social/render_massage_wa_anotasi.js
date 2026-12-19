// Render katalog WA Traditional Massage gaya anotasi + salin slide 5 (detail paket).
// Usage: python3 social/build_massage_wa.py && python3 social/build_massage_wa_anotasi.py && node social/render_massage_wa.js && node social/render_massage_wa_anotasi.js
const { chromium } = require('playwright'); const path = require('path'); const fs = require('fs');
(async () => {
  const b = await chromium.launch(); const out = path.join(__dirname, 'massage-wa-anotasi'); fs.mkdirSync(out, { recursive: true });
  const p = await b.newPage({ viewport: { width: 1200, height: 1300 } });
  await p.goto('file://' + path.join(__dirname, 'massage_wa_anotasi.html')); await p.waitForLoadState('networkidle'); await p.evaluate(() => document.fonts.ready);
  for (const id of await p.$$eval('.t', ts => ts.map(t => t.id))) { await p.locator('#' + id).screenshot({ path: path.join(out, id + '.png') }); console.log('saved', id); }
  fs.copyFileSync(path.join(__dirname, 'massage-wa', 'wa-massage-05.png'), path.join(out, 'wa-anotasi-05.png')); console.log('copied wa-anotasi-05');
  await b.close();
})();
