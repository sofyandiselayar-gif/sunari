const { chromium } = require('playwright'); const path = require('path');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 559, height: 794 }, deviceScaleFactor: 3.5 });
  await p.goto('file://' + path.join(__dirname, 'qris.html')); await p.evaluate(() => document.fonts.ready);
  await p.screenshot({ path: path.join(__dirname, 'SunaRi_QRIS_A5.png') });
  await p.pdf({ path: path.join(__dirname, 'SunaRi_QRIS_A5.pdf'), preferCSSPageSize: true, printBackground: true });
  await b.close();
})();
