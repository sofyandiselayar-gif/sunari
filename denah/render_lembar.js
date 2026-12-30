// node denah/render_lembar.js denah/tamu/<grup>_lembar  ->  PNG dan PDF A4
const { chromium } = require('playwright'); const path = require('path');
(async () => {
  const f = path.resolve(process.argv[2]); const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 794, height: 1123 }, deviceScaleFactor: 3 });
  await p.goto('file://' + f + '.html'); await p.evaluate(() => document.fonts.ready);
  await p.screenshot({ path: f + '.png' }); await p.pdf({ path: f + '.pdf', preferCSSPageSize: true, printBackground: true, pageRanges: '1' });
  await b.close();
})();
