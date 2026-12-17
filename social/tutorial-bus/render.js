const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: +(process.argv[2] || 1) });
  await p.goto('file://' + __dirname + '/' + (process.argv[4] || 'tutorial_bus.html'), { waitUntil: 'networkidle' });
  await p.evaluate(() => document.fonts.ready);
  await p.locator('#tutorial').screenshot({ path: (process.argv[3] ? '' : __dirname + '/') + (process.argv[3] || 'tutorial_bus_malengkeri_benteng.png') });
  await b.close();
})();
