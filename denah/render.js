// Render denah HTML ke PDF A4 + PNG. Usage: python3 denah/build_denah.py && node denah/render.js
const { chromium } = require('playwright'); const path = require('path'); const fs = require('fs');
(async () => {
  const b = await chromium.launch();
  for (const f of fs.readdirSync(__dirname).filter(f => /^Denah_.*\.html$/.test(f))) {
    const key = f.replace('.html', '');
    const p = await b.newPage({ viewport: { width: 900, height: 1200 }, deviceScaleFactor: 3 });
    await p.goto('file://' + path.join(__dirname, f)); await p.waitForLoadState('networkidle'); await p.evaluate(() => document.fonts.ready);
    const pages = await p.$$('.page');
    for (let i = 0; i < pages.length; i++) await pages[i].screenshot({ path: path.join(__dirname, pages.length > 1 ? `SunaRi_${key}_hal${i + 1}.png` : `SunaRi_${key}.png`) });
    const over = await p.$$eval('.page', ps => ps.map(pg => { const ft = pg.querySelector('.ft').getBoundingClientRect().top; let m = 0;
      pg.querySelectorAll('.wrap, .wrap *, table, .note').forEach(e => { const r = e.getBoundingClientRect(); if (r.height && r.bottom > m) m = r.bottom; }); return Math.round(m - ft); }));
    console.log(key, 'pages', pages.length, 'overlap px', over.join(','));
    await p.pdf({ path: path.join(__dirname, `SunaRi_${key}.pdf`), width: '210mm', height: '297mm', printBackground: true });
  }
  await b.close();
})();
