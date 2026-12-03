// Carousel "Sunset awal Desember": render 2x (2160x2700) per slide -> social/sunset-desember/_2x/
const { chromium } = require('playwright'); const path = require('path'); const fs = require('fs');
(async () => {
  const out = path.join(__dirname, 'sunset-desember', '_2x'); fs.mkdirSync(out, { recursive: true });
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1200, height: 1500 }, deviceScaleFactor: 2 });
  await p.goto('file://' + path.join(__dirname, 'sunset_desember.html')); await p.waitForLoadState('networkidle'); await p.evaluate(() => document.fonts.ready);
  console.log('fonts:', await p.evaluate(() => document.fonts.check('italic 76px "Playfair Display"') && document.fonts.check('700 20px Montserrat')));
  for (const id of await p.$$eval('.t', els => els.map(e => e.id)))
    await p.locator('#' + id).screenshot({ path: path.join(out, id + '.png') });
  await b.close();
})();
