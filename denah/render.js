// Render denah ke PNG (2160x3840) dan PDF. Jalankan: python3 denah/build_denah.py && node denah/render.js
const { chromium } = require('playwright'); const path = require('path');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 2 });
  await p.goto('file://' + path.join(__dirname, 'denah.html')); await p.evaluate(() => document.fonts.ready);
  await p.screenshot({ path: path.join(__dirname, 'SunaRi_Denah_Kamar.png') });
  await p.pdf({ path: path.join(__dirname, 'SunaRi_Denah_Kamar.pdf'), width: '1080px', height: '1920px', printBackground: true });
  await b.close();
})();
