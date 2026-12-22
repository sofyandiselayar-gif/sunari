const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const browser = await chromium.launch();
  // 105x148 mm (A6) = 397x559 px CSS; skala 3.125 = 300 dpi
  const page = await browser.newPage({ viewport: { width: 397, height: 559 }, deviceScaleFactor: 3.125 });
  await page.goto('file://' + path.join(__dirname, 'card.html'), { waitUntil: 'networkidle' });
  await page.evaluate(() => document.fonts.ready);
  await page.screenshot({ path: path.join(__dirname, 'kartu-ulasan-A6.png') });
  await page.pdf({ path: path.join(__dirname, 'kartu-ulasan-A6.pdf'), width: '105mm', height: '148mm', printBackground: true });
  await browser.close();
})();
