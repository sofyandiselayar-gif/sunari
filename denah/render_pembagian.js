// node denah/render_pembagian.js denah/tamu/<grup>  ->  <grup>.png dan <grup>_hitam_putih.png (2160x2700)
const { chromium } = require('playwright'); const path = require('path');
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: +process.argv[3] || 1350 }, deviceScaleFactor: 2 });
  for (const v of ['', '_hitam_putih']) {
    const f = path.resolve(process.argv[2] + v);
    await p.goto('file://' + f + '.html'); await p.evaluate(() => document.fonts.ready); await p.screenshot({ path: f + '.png' });
  }
  await b.close();
})();
