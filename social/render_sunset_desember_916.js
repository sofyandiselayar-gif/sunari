// Render 2x (2160x3840) story + tiktok -> social/sunset-desember/_2x/<mode>-v-NN.png
const { chromium } = require('playwright'); const path = require('path'); const fs = require('fs');
(async () => {
  const out = path.join(__dirname, 'sunset-desember', '_2x'); fs.mkdirSync(out, { recursive: true });
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1200, height: 2000 }, deviceScaleFactor: 2 });
  for (const mode of ['story', 'tiktok']) {
    await p.goto('file://' + path.join(__dirname, `sunset_desember_${mode}.html`)); await p.waitForLoadState('networkidle'); await p.evaluate(() => document.fonts.ready);
    console.log(mode, 'fonts:', await p.evaluate(() => document.fonts.check('italic 92px "Playfair Display"')));
    for (const id of await p.$$eval('.t', els => els.map(e => e.id)))
      await p.locator('#' + id).screenshot({ path: path.join(out, `${mode}-${id}.png`) });
  }
  await b.close();
})();
