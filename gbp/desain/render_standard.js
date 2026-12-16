// Render seri kamar: node gbp/desain/render_standard.js [standard|vip-standard] -> gbp/<tipe>-bungalow/<format>/
const { chromium } = require('playwright'); const path = require('path');
const ROOM = process.argv[2] || 'standard'; const OUT = ROOM + '-bungalow';
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1200, height: 2000 } });
  await p.goto('file://' + path.join(__dirname, ROOM + '.html')); await p.waitForLoadState('networkidle');
  await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(300);
  for (const id of await p.$$eval('.tpl', e => e.map(x => x.id))) {
    const [fmt, slug] = id.split('--'); require('fs').mkdirSync(path.join(__dirname, '..', OUT, fmt), { recursive: true });
    await p.locator(`[id="${id}"]`).screenshot({ path: path.join(__dirname, '..', OUT, fmt, slug + '.jpg'), type: 'jpeg', quality: 90 });
  }
  // Booking.com berlabel: skala 2x agar hasil 2992x2244 (min. Booking.com 2048x1080)
  const p2 = await b.newPage({ viewport: { width: 1600, height: 1300 }, deviceScaleFactor: 2 });
  await p2.goto('file://' + path.join(__dirname, ROOM + '.html')); await p2.waitForLoadState('networkidle');
  await p2.evaluate(() => document.fonts.ready); await p2.waitForTimeout(300);
  for (const id of await p2.$$eval('.tpl.booking-label', e => e.map(x => x.id))) {
    const slug = id.split('--')[1];
    await p2.locator(`[id="${id}"]`).screenshot({ path: path.join(__dirname, '..', OUT, 'booking-label', slug + '.jpg'), type: 'jpeg', quality: 92 });
  }
  await b.close(); console.log('selesai');
})();
