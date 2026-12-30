// Render denah ke PNG (2160x3840) dan PDF. Jalankan: python3 denah/build_denah.py && node denah/render.js
const { chromium } = require('playwright'); const path = require('path');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 2 });
  for (const [html, out] of [['denah', 'SunaRi_Denah_Kamar'], ['denah_hitam_putih', 'SunaRi_Denah_Kamar_Hitam_Putih']]) {
  await p.goto('file://' + path.join(__dirname, html + '.html')); await p.evaluate(() => document.fonts.ready);
  await p.screenshot({ path: path.join(__dirname, out + '.png') });
  await p.pdf({ path: path.join(__dirname, out + '.pdf'), width: '1080px', height: '1920px', printBackground: true });
  }
  await b.close();
})();
