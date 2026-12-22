const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const [html, out] = process.argv[2] === 'senja' ? ['senja.html', 'kartu-senja-A6'] : ['card.html', 'kartu-ulasan-A6'];
  const browser = await chromium.launch();
  // 105x148 mm (A6) = 397x559 px CSS; skala 3.125 = 300 dpi
  const page = await browser.newPage({ viewport: { width: 397, height: 559 }, deviceScaleFactor: 3.125 });
  await page.goto('file://' + path.join(__dirname, html), { waitUntil: 'networkidle' });
  await page.evaluate(() => document.fonts.ready);
  await page.screenshot({ path: path.join(__dirname, out + '.png') });
  await page.pdf({ path: path.join(__dirname, out + '.pdf'), width: '105mm', height: '148mm', printBackground: true });
  await browser.close();
})();
