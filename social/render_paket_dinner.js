// Paket Dinner "Menu Komplit" (3 story). python3 social/build_paket_dinner.py && node social/render_paket_dinner.js && python3 social/export_paket_dinner.py
const { chromium } = require('playwright'); const path = require('path'); const fs = require('fs');
(async () => {
  const out = path.join(__dirname, 'paket-dinner'); fs.mkdirSync(out, { recursive: true });
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 2 });
  await p.goto('file://' + path.join(__dirname, 'paket_dinner.html')); await p.waitForLoadState('networkidle'); await p.evaluate(() => document.fonts.ready);
  console.log('fonts:', await p.evaluate(() => document.fonts.check('italic 84px "Playfair Display"') && document.fonts.check('500 20px Montserrat')));
  for (const id of ['paket-dinner-1', 'paket-dinner-2', 'paket-dinner-3']) await p.locator('#' + id).screenshot({ path: path.join(out, id + '@2x.png') });
  await b.close();
})();
