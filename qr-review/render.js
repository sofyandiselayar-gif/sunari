const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const [html, out, w, h] = {
    senja: ['senja.html', 'kartu-senja-A6', 105, 148],
    kasir: ['kasir.html', 'meja-kasir-A4', 210, 297],
    stiker: ['stiker.html', 'stiker-dinding-bulat-20cm', 206, 206],
    payung: ['payung.html', 'poster-matahari-payung-A4', 210, 297],
    menyatu: ['menyatu.html', 'poster-senja-menyatu-A4', 210, 297],
    foto: ['foto.html', 'poster-foto-senja-A4', 210, 297],
    dinding: ['dinding.html', 'poster-dinding-A4', 210, 297],
  }[process.argv[2]] || ['card.html', 'kartu-ulasan-A6', 105, 148];
  const browser = await chromium.launch();
  // ukuran halaman dalam mm -> px CSS; skala 3.125 = 300 dpi
  const page = await browser.newPage({ viewport: { width: Math.round(w * 96 / 25.4), height: Math.round(h * 96 / 25.4) }, deviceScaleFactor: 3.125 });
  await page.goto('file://' + path.join(__dirname, html), { waitUntil: 'networkidle' });
  await page.evaluate(() => document.fonts.ready);
  await page.screenshot({ path: path.join(__dirname, out + '.png') });
  await page.pdf({ path: path.join(__dirname, out + '.pdf'), width: w + 'mm', height: h + 'mm', printBackground: true });
  await browser.close();
})();
