// Render story kolase 2x (2160x3840) ke story-kolase/_2x/. Lalu: python3 social/build_kolase.py --final
// Usage: python3 social/build_kolase.py && node social/render_kolase.js && python3 social/build_kolase.py --final
const { chromium } = require('playwright'); const path = require('path'); const fs = require('fs');
(async () => {
  const b = await chromium.launch(); const out = path.join(__dirname, 'story-kolase', '_2x'); fs.mkdirSync(out, { recursive: true });
  const p = await b.newPage({ viewport: { width: 1200, height: 2000 }, deviceScaleFactor: 2 });
  await p.goto('file://' + path.join(__dirname, 'kolase.html')); await p.waitForLoadState('networkidle'); await p.evaluate(() => document.fonts.ready);
  for (const id of await p.$$eval('.s', ss => ss.map(s => s.id))) { await p.locator('#' + id).screenshot({ path: path.join(out, id + '.png') }); console.log('saved 2x', id); }
  await b.close();
})();
