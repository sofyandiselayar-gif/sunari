// Render welcome_desember.html -> welcome-desember/*.png (1080x1350 @2x).
// Usage: python3 social/build_welcome_desember.py && node social/render_welcome_desember.js
const { chromium } = require('playwright'); const path = require('path'); const fs = require('fs');
(async () => {
  const b = await chromium.launch(); const out = path.join(__dirname, 'welcome-desember'); fs.mkdirSync(out, { recursive: true });
  const p = await b.newPage({ viewport: { width: 1200, height: 1500 }, deviceScaleFactor: 2 });
  await p.goto('file://' + path.join(__dirname, 'welcome_desember.html')); await p.waitForLoadState('networkidle'); await p.evaluate(() => document.fonts.ready);
  for (const id of await p.$$eval('.t', ts => ts.map(t => t.id))) await p.locator('#' + id).screenshot({ path: path.join(out, id + '.png') });
  await b.close(); console.log('ok');
})();
