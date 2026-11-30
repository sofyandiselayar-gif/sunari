// Render Contract Rates ke PDF A4 + PNG. Usage: python3 contract-rates/build.py && node contract-rates/render.js
const { chromium } = require('playwright'); const path = require('path');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 900, height: 1200 }, deviceScaleFactor: 2 });
  await p.goto('file://' + path.join(__dirname, 'Contract_Rates.html'));
  await p.waitForLoadState('networkidle'); await p.evaluate(() => document.fonts.ready);
  const gap = await p.$eval('.page', pg => {
    const ft = pg.querySelector('.ft').getBoundingClientRect().top;
    const last = pg.querySelector('.close').getBoundingClientRect().bottom; return Math.round(ft - last); });
  console.log('ruang antara isi & footer (px):', gap);
  await (await p.$('.page')).screenshot({ path: path.join(__dirname, 'SunaRi_Contract_Rates_2026.png') });
  await p.pdf({ path: path.join(__dirname, 'SunaRi_Contract_Rates_2026.pdf'), width: '210mm', height: '297mm', printBackground: true });
  await b.close();
})();
