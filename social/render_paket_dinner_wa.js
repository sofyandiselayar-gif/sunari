// Katalog WhatsApp Paket Dinner. python3 social/build_paket_dinner_wa.py && node social/render_paket_dinner_wa.js && python3 social/export_paket_dinner_wa.py
const { chromium } = require('playwright'); const path = require('path'); const fs = require('fs');
(async () => {
  const out = path.join(__dirname, 'paket-dinner-wa'); fs.mkdirSync(out, { recursive: true });
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1200, height: 2000 }, deviceScaleFactor: 2 });
  await p.goto('file://' + path.join(__dirname, 'paket_dinner_wa.html')); await p.waitForLoadState('networkidle'); await p.evaluate(() => document.fonts.ready);
  console.log('fonts:', await p.evaluate(() => document.fonts.check('italic 34px "Playfair Display"') && document.fonts.check('700 20px Montserrat')));
  for (const id of await p.$$eval('.t', ts => ts.map(t => t.id))) await p.locator('#' + id).screenshot({ path: path.join(out, id + '@2x.png') });
  await b.close();
})();
