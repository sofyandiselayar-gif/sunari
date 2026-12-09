// Render poster.html -> PNG. Usage: node snorkeling/render.js
const { chromium } = require('playwright'); const path = require('path');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1080, height: 1620 }, deviceScaleFactor: 2 });
  await p.goto('file://' + path.join(__dirname, 'poster.html')); await p.waitForLoadState('networkidle'); await p.evaluate(() => document.fonts.ready);
  await p.locator('#poster').screenshot({ path: path.join(__dirname, 'SunaRi_Paket_Sewa_Snorkeling.png') });
  await b.close(); console.log('ok');
})();
